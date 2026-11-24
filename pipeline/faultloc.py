"""Bonus: fault localization. Spectrum-based (Tarantula, Ochiai) against the model, on the same cases.

Agreed 2026-11-24:
  - bugs: real BugsInPy bugs our final suite catches (fails on buggy, passes on fixed), plus injected bugs:
    mutants our final suite kills, applied one at a time to the fixed code (known faulty line)
  - spectrum: our final generated suite, per test (pass/fail) and per line (which tests execute it)
  - ranked lines: every line of the project package executed by at least one test
  - the model sees the failing tests with their errors and the functions those failing tests execute, with line
    numbers. No spectrum scores, so the two approaches stay independent.
Metrics: Top-N (N = 1, 3, 5, 10) and EXAM = rank of the first faulty line / number of ranked lines.
Ties in a score share the average rank. The model names up to 10 lines; for EXAM the remaining ranked lines
follow in file order (the model gives no order for them).

Ground truth: real bug = lines of the buggy version that the fix removes or changes; a fix that only adds lines
counts the buggy lines just before and after the insertion. Injected bug = the line the mutant changes.

Usage (inside WSL): python3 pipeline/faultloc.py [--bugs tqdm-9,...] [--injected-per-bug 5] [--no-llm] [--force]
Writes results/faultloc/<bug>/<case>/case.json and results/faultloc/summary.json.
"""
from __future__ import annotations

import argparse
import ast
import json
import math
import random
import re
import shutil
import subprocess
import time
import warnings
import xml.etree.ElementTree as ET
from pathlib import Path

import llm
from bugsinpy import checkout, load_bug
from config import RESULTS, WORK
from envs import env_python
from runner import CONFTEST, suite_env
from targets import _norm

OUT = RESULTS / "faultloc"
TOPS = (1, 3, 5, 10)
PROMPT_BUDGET = 5200          # tokens; the 8k window keeps ~2.5k for the answer
MAX_FAIL_SHOWN = 5


# ---------------------------------------------------------------- spectrum

def spectrum(python: Path, root: Path, package: str, suite: Path, work: Path) -> dict:
    """Run the suite on `root` with per-test coverage. Returns tests (name -> passed) and lines ((file, n) -> tests)."""
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    tests = work / "tests"
    shutil.copytree(suite, tests, ignore=shutil.ignore_patterns("__pycache__", ".hypothesis", "conftest.py"))
    (tests / "conftest.py").write_text(CONFTEST)
    (work / ".coveragerc").write_text(f"[run]\ndynamic_context = test_function\nsource = {root / package}\n")
    env = suite_env(root)
    env["COVERAGE_FILE"] = str(work / ".coverage")
    subprocess.run([str(python), "-m", "coverage", "run", f"--rcfile={work / '.coveragerc'}", "-m", "pytest", "-q",
                    "-p", "no:cacheprovider", f"--junitxml={work / 'junit.xml'}", str(tests)],
                   cwd=work, env=env, capture_output=True, text=True, timeout=1800)
    subprocess.run([str(python), "-m", "coverage", "json", "--show-contexts", f"--rcfile={work / '.coveragerc'}",
                    "-o", str(work / "cov.json")], cwd=work, env=env, capture_output=True, text=True)
    # Test outcomes, one per test function (a parametrized test fails if any case fails).
    results: dict[str, bool] = {}
    messages: dict[str, str] = {}
    for tc in ET.parse(work / "junit.xml").getroot().iter("testcase"):
        base = re.sub(r"\[.*$", "", tc.get("name", ""))
        name = f"{tc.get('classname', '').removeprefix('tests.')}.{base}"   # "test_generated.test_x", as coverage names it
        bad = tc.find("failure") if tc.find("failure") is not None else tc.find("error")
        if tc.find("skipped") is not None and bad is None:
            continue
        results[name] = results.get(name, True) and bad is None
        if bad is not None and name not in messages:
            messages[name] = (bad.get("message") or "")[:300] + "\n" + (bad.text or "")[-600:]   # the error first
    cov = json.loads((work / "cov.json").read_text())
    lines: dict[tuple[str, int], set[str]] = {}
    for path, data in cov["files"].items():
        rel = str(Path(path).resolve().relative_to(root.resolve()))
        for n, ctxs in data.get("contexts", {}).items():
            names = {c for c in ctxs if c in results}                     # "" = import time, not a test
            if names:
                lines[(rel, int(n))] = names
    return {"tests": results, "messages": messages, "lines": lines}


def sbfl(spec: dict) -> dict[str, list[tuple[tuple[str, int], float]]]:
    tests = spec["tests"]
    F = sum(1 for ok in tests.values() if not ok)
    P = len(tests) - F
    out = {"tarantula": [], "ochiai": []}
    for line, names in spec["lines"].items():
        ef = sum(1 for t in names if not tests[t]); ep = len(names) - ef
        fr, pr = (ef / F if F else 0), (ep / P if P else 0)
        out["tarantula"].append((line, fr / (fr + pr) if fr + pr else 0.0))
        out["ochiai"].append((line, ef / math.sqrt(F * (ef + ep)) if F and ef + ep else 0.0))
    for k in out:
        out[k].sort(key=lambda x: (-x[1], x[0]))
    return out


def rank_of(scored: list[tuple[tuple[str, int], float]], faulty: set[tuple[str, int]]) -> float | None:
    """Average rank (1-based) of the best-scored faulty line, ties sharing the mean of their positions."""
    best = None
    for line, s in scored:
        if line in faulty:
            best = s if best is None else max(best, s)
    if best is None:
        return None
    above = sum(1 for _, s in scored if s > best)
    tied = sum(1 for _, s in scored if s == best)
    return above + (tied + 1) / 2


# ---------------------------------------------------------------- the model's ranking

def _functions(src: str):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SyntaxWarning)
        tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node


def llm_prompt(root: Path, spec: dict) -> tuple[str, dict]:
    failing = [t for t, ok in spec["tests"].items() if not ok]
    fail_lines: dict[str, set[int]] = {}
    for (f, n), names in spec["lines"].items():
        if any(t in failing for t in names):
            fail_lines.setdefault(f, set()).add(n)
    # Functions executed by failing tests (innermost function containing an executed line).
    chunks = []
    for f, ns in fail_lines.items():
        src = (root / f).read_text(errors="replace")
        text = src.splitlines()
        funcs = sorted(_functions(src), key=lambda n: n.end_lineno - n.lineno)
        seen = set()
        for n in sorted(ns):
            fn = next((x for x in funcs if x.lineno <= n <= x.end_lineno), None)
            if fn is None or (f, fn.lineno) in seen:
                continue
            seen.add((f, fn.lineno))
            start = min([fn.lineno] + [d.lineno for d in fn.decorator_list])
            hits = sum(1 for t in failing if any((f, k) in spec["lines"] and t in spec["lines"][(f, k)] for k in range(start, fn.end_lineno + 1)))
            body = "\n".join(f"{k:5d}| {text[k - 1]}" for k in range(start, fn.end_lineno + 1))
            chunks.append({"file": f, "start": start, "hits": hits, "text": f"# {f}, lines {start}-{fn.end_lineno}\n{body}"})
    chunks.sort(key=lambda c: (-c["hits"], c["file"], c["start"]))      # most failing tests first if we must cut
    fails = "\n\n".join(f"### {t}\n```\n{spec['messages'].get(t, '').strip()}\n```" for t in failing[:MAX_FAIL_SHOWN])
    head = ("The following pytest tests FAIL on the code below. Find the bug.\n\n## Failing tests\n" + fails +
            "\n\n## Code executed by the failing tests (line numbers on the left)\n```python\n")
    tail = ("```\n\nList the 10 lines most likely to contain the bug, most likely first. Use only lines shown above. "
            "Reply with only a JSON array, for example "
            '[{"file": "pkg/mod.py", "line": 120}, {"file": "pkg/mod.py", "line": 98}]')
    shown, used, cut = [], llm.estimate_tokens([{"content": head + tail}]), 0
    for c in chunks:
        t = llm.estimate_tokens([{"content": c["text"]}])
        if used + t > PROMPT_BUDGET:
            cut += 1
            continue
        shown.append(c); used += t
    shown.sort(key=lambda c: (c["file"], c["start"]))
    prompt = head + "\n\n".join(c["text"] for c in shown) + "\n" + tail
    return prompt, {"functions_shown": len(shown), "functions_cut": cut, "failing_tests": len(failing)}


def llm_rank(root: Path, spec: dict) -> dict:
    prompt, info = llm_prompt(root, spec)
    sys_msg = "You are an expert Python debugger. You locate bugs precisely and answer in the exact format asked."
    resp = llm.chat([{"role": "system", "content": sys_msg}, {"role": "user", "content": prompt}], temperature=0.0)
    text = resp["content"]
    picks: list[tuple[str, int]] = []
    m = re.search(r"\[.*\]", text, flags=re.S)
    try:
        for d in json.loads(m.group(0)) if m else []:
            picks.append((str(d["file"]).lstrip("./"), int(d["line"])))
    except (ValueError, KeyError, TypeError):
        picks = [(f, int(n)) for f, n in re.findall(r"([\w/.-]+\.py)\D{1,12}(\d+)", text)]
    dedup = list(dict.fromkeys(picks))[:10]
    return {"picks": dedup, "reply": text, "usage": resp["usage"], "seconds": resp["seconds"], **info}


def llm_metrics(picks: list[tuple[str, int]], faulty: set[tuple[str, int]], scope: list[tuple[str, int]]) -> dict:
    in_scope = set(scope)
    order = [p for p in picks if p in in_scope]
    order += [l for l in sorted(scope) if l not in set(order)]            # the rest, in file order
    rank = next((i + 1 for i, l in enumerate(order) if l in faulty), None)
    named = next((i + 1 for i, l in enumerate(picks) if l in faulty), None)
    return {"rank": rank, "named_rank": named}


def metrics(rank: float | None, n_scope: int) -> dict:
    return {"rank": rank, **{f"top{n}": rank is not None and rank <= n for n in TOPS},
            "exam": round(rank / n_scope, 4) if rank and n_scope else None}


# ---------------------------------------------------------------- cases

def changed_buggy_lines(patch: str) -> set[tuple[str, int]]:
    """Buggy-side lines the fix removes/changes; for insert-only blocks, the lines around the insertion.
    Blocks that only change whitespace or comments are ignored (same rule as the target finder)."""
    out: set[tuple[str, int]] = set()
    cur, old_n = None, 0
    block_lines: set[tuple[str, int]] = set()
    removed: list[str] = []
    added: list[str] = []

    def flush():
        if (removed or added) and sorted(map(_norm, removed)) != sorted(map(_norm, added)):
            out.update(block_lines)
        block_lines.clear(); removed.clear(); added.clear()

    for raw in patch.splitlines():
        if m := re.match(r"^diff --git a/(\S+) b/", raw):
            flush(); cur = m.group(1); continue
        if m := re.match(r"^@@ -(\d+)(?:,\d+)? \+\d+(?:,\d+)? @@", raw):
            flush(); old_n = int(m.group(1)); continue
        if cur is None or raw.startswith(("---", "+++")) or "/test" in f"/{cur}" or not cur.endswith(".py"):
            continue
        if raw.startswith("-"):
            block_lines.add((cur, old_n)); removed.append(raw[1:]); old_n += 1
        elif raw.startswith("+"):
            if not removed and not added:                    # pure insertion so far: blame the lines around it
                block_lines.update({(cur, max(1, old_n - 1)), (cur, old_n)})
            added.append(raw[1:])
        else:
            flush(); old_n += 1
    flush()
    return out


def apply_mutant(root: Path, dest: Path, package: str, mutant: dict, targets: list[dict]) -> tuple[str, int] | None:
    """Copy the package to dest and apply the mutant's change by text inside its function. Returns the faulty line."""
    lines = [l for l in (mutant.get("diff") or "").splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    old = [l[1:] for l in lines if l[0] == "-"]; new = [l[1:] for l in lines if l[0] == "+"]
    if not old:
        return None
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(root / package, dest / package)
    fn = (mutant.get("function") or "").split(".")[-1]
    for t in targets:
        if fn and t["qualname"].split(".")[-1] != fn:
            continue
        path = dest / t["file"]
        text = path.read_text(errors="replace").splitlines()
        for i in range(t["lineno"] - 1, min(len(text), t["end_lineno"]) - len(old) + 1):
            if [x.strip() for x in text[i:i + len(old)]] == [x.strip() for x in old]:
                indent = re.match(r"\s*", text[i]).group(0)
                text[i:i + len(old)] = [indent + x.strip() for x in new] if new else []
                path.write_text("\n".join(text) + "\n")
                return (t["file"], i + 1)
    return None


def final_round(key: str) -> int | None:
    rs = sorted(int(p.parent.name[5:]) for p in (RESULTS / "suites" / key).glob("round*/measure.json"))
    return rs[-1] if rs else None


def run_case(case_dir: Path, python: Path, root: Path, package: str, suite: Path, faulty: set, use_llm: bool) -> dict:
    spec = spectrum(python, root, package, suite, WORK / "faultloc" / case_dir.relative_to(OUT))
    failing = [t for t, ok in spec["tests"].items() if not ok]
    scope = sorted(spec["lines"])
    faulty_run = {l for l in faulty if l in spec["lines"]}
    res = {"tests": len(spec["tests"]), "failing": failing, "scope_lines": len(scope),
           "faulty": sorted(faulty), "faulty_executed": sorted(faulty_run)}
    if not failing:
        res["status"] = "no_failing_test"
        return res
    sc = sbfl(spec)
    for k in ("tarantula", "ochiai"):
        res[k] = metrics(rank_of(sc[k], faulty), len(scope))
        res[k]["top_lines"] = [[f, n, round(s, 4)] for (f, n), s in sc[k][:10]]
    if use_llm:
        lr = llm_rank(root, spec)
        lm = llm_metrics(lr["picks"], faulty, scope)
        res["llm"] = {**metrics(lm["rank"], len(scope)), "named_rank": lm["named_rank"], "picks": lr["picks"],
                      "model": llm.MODEL, "functions_shown": lr["functions_shown"], "functions_cut": lr["functions_cut"],
                      "tokens": lr["usage"].get("total_tokens"), "seconds": lr["seconds"]}
        (case_dir / "llm_reply.txt").write_text(lr["reply"])
    res["status"] = "ok"
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bugs")
    ap.add_argument("--injected-per-bug", type=int, default=5)
    ap.add_argument("--no-llm", action="store_true")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    keys = a.bugs.split(",") if a.bugs else sorted(p.name for p in (RESULTS / "suites").iterdir() if final_round(p.name) is not None)
    summary = []
    for key in keys:
        r = final_round(key)
        if r is None:
            continue
        project, bug_id = key.rsplit("-", 1)
        bug = load_bug(project, int(bug_id))
        meta0 = json.loads((RESULTS / "suites" / key / "round0" / "meta.json").read_text())
        python = env_python(project, meta0["python"])
        measure = json.loads((RESULTS / "suites" / key / f"round{r}" / "measure.json").read_text())
        targets = json.loads((RESULTS / "suites" / key / "targets.json").read_text())
        package = targets[0]["file"].split("/")[0]
        suite = WORK / "suites" / key / f"round{r}"
        cases = []
        if (measure.get("real_bug") or {}).get("caught"):
            if not (bug.dir / "buggy").exists():
                checkout(bug, "buggy")
            cases.append(("real", bug.dir / "buggy", changed_buggy_lines(bug.patch), None))
        killed = [dict(m, tool=t) for t in ("mutmut", "cosmic_ray") for m in (measure.get(t) or {}).get("mutants", [])
                  if m.get("status") == "killed" and m.get("diff")]
        random.Random(f"{key}-faultloc").shuffle(killed)              # same sample every time
        for m in killed[:a.injected_per_bug]:
            slug = re.sub(r"[^\w.-]+", "_", m["id"])[-60:]
            cases.append((f"mut-{m['tool']}-{slug}", None, None, m))
        for name, root, faulty, mutant in cases:
            case_dir = OUT / key / name
            if (case_dir / "case.json").exists() and not a.force:
                summary.append(json.loads((case_dir / "case.json").read_text()))
                continue
            case_dir.mkdir(parents=True, exist_ok=True)
            t0 = time.time()
            try:
                if mutant is not None:
                    root = WORK / "faultloc_src" / key / name
                    line = apply_mutant(bug.dir / "fixed", root, package, mutant, targets)
                    if line is None:
                        continue
                    faulty = {line}
                res = run_case(case_dir, python, root, package, suite, faulty, not a.no_llm)
            except Exception as e:                                       # noqa: BLE001 - recorded, others go on
                res = {"status": "error", "error": repr(e)}
            res.update({"bug": key, "case": name, "kind": "real" if mutant is None else "injected", "round": r,
                        "mutant": {k: mutant.get(k) for k in ("tool", "id", "function", "diff")} if mutant else None,
                        "seconds": round(time.time() - t0, 1)})
            (case_dir / "case.json").write_text(json.dumps(res, indent=2))
            summary.append(res)
            short = " ".join(f"{k} {res[k]['rank']}" for k in ("tarantula", "ochiai", "llm") if k in res)
            print(f"{key} {name}: {res['status']} {short}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
