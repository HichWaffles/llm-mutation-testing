"""Stage 4: send surviving mutants to the LLM and add the tests it writes (round N -> round N+1).

  1. survivors of round N from mutmut and Cosmic Ray, deduplicated on the changed lines, plus the lines and
     branches the suite never runs (CoverUp-style; LTM_FEED_COVERAGE=false sends mutants only)
  2. batches sized to the tokens-per-minute budget; each batch -> one new file test_roundN+1_bK.py
  3. a new file must parse and pass on the fixed code; failing tests get one repair, then are removed
  4. round N+1 suite = round N files + the new files (nothing is ever removed from earlier rounds)

Works on any Workspace-like input: the caller passes the code context, suite dirs and interpreter.
"""
from __future__ import annotations

import ast
import json
import os
import re
import shutil
import time
from pathlib import Path

import llm
import prompts
from generate import ANTI_LOOP, COOL, WARM, extract_code
from runner import CONFTEST, remove_tests, run_suite, test_names

FEED_COVERAGE = os.environ.get("LTM_FEED_COVERAGE", "true").lower() == "true"   # agreed 2026-11-24
MAX_PER_BATCH = 10       # more mutants in one request means an answer too long for the output cap
PROMPT_BUDGET = 3800     # tokens of prompt per batch; the rest of the 8k/min goes to the answer
MAX_OUTPUT = 3000


def _changed_lines(diff: str) -> str:
    keep = [l.rstrip() for l in diff.splitlines()
            if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    return "\n".join(keep)


def survivors_of(measure: dict) -> list[dict]:
    """Survivors from both tools, merged when they make the same textual change."""
    by_change: dict[str, dict] = {}
    for tool in ("mutmut", "cosmic_ray"):
        for m in (measure.get(tool) or {}).get("mutants", []):
            if m.get("killed") or m["status"] in ("skipped", "not checked", "incompetent"):
                continue
            change = _changed_lines(m.get("diff", ""))
            if not change:
                continue
            key = re.sub(r"\s+", " ", change)
            entry = by_change.setdefault(key, {"diff": change, "function": m.get("function"), "ids": {}})
            entry["ids"].setdefault(tool, []).append(m["id"])
    out = list(by_change.values())
    for i, s in enumerate(out, 1):
        s["sid"] = f"M{i}"
    return out


def _header_and_names(suite_dir: Path) -> tuple[str, list[str]]:
    header, names = "", []
    for f in sorted(suite_dir.glob("test_*.py")):
        src = f.read_text()
        tree = ast.parse(src)
        if not header:
            imports = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]
            header = "\n".join(ast.get_source_segment(src, n) for n in imports)
        for n in tree.body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test"):
                names.append(n.name)
            elif isinstance(n, ast.ClassDef):
                names += [f"{n.name}.{s.name}" for s in n.body if isinstance(s, ast.FunctionDef) and s.name.startswith("test")]
    return header, names


def _batches(context: str, header: str, names: list[str], survivors: list[dict], gaps: str = "") -> list[list[dict]]:
    """Survivors split to fit the prompt budget. The first batch also carries the coverage gaps."""
    batches, cur = [], []
    for s in survivors:
        trial = cur + [s]
        g = gaps if not batches else ""
        if cur and (len(trial) > MAX_PER_BATCH or
                    llm.estimate_tokens(prompts.strengthen_messages(context, header, names, trial, g)) > PROMPT_BUDGET):
            batches.append(cur)
            cur = [s]
        else:
            cur = trial
    if cur:
        batches.append(cur)
    return batches


def _trim(out: str) -> str:
    return out if len(out) <= MAX_OUTPUT else out[:MAX_OUTPUT // 2] + "\n...\n" + out[-MAX_OUTPUT // 2:]


def strengthen(*, context: str, measure: dict, prev_suite: Path, next_suite: Path, python: Path, src: Path,
               next_round: int, progress=lambda *a, **k: None) -> dict:
    """Build round `next_round` in next_suite from prev_suite + new tests. Returns the round's meta."""
    if next_suite.exists():
        shutil.rmtree(next_suite)
    shutil.copytree(prev_suite, next_suite, ignore=shutil.ignore_patterns("__pycache__", ".hypothesis"))
    (next_suite / "conftest.py").write_text(CONFTEST)

    survivors = survivors_of(measure)
    gaps = prompts.coverage_gaps(src, measure) if FEED_COVERAGE else ""
    meta = {"round": next_round, "model": llm.MODEL, "survivors_sent": len(survivors), "batches": [],
            "equivalent": [], "survivors": survivors, "feedback": ["mutants"] + (["coverage"] if FEED_COVERAGE else []),
            "coverage_gaps_sent": gaps}
    if not survivors and not gaps:
        meta["status"] = "no_survivors"          # nothing left to point the model at
        return meta
    header, names = _header_and_names(prev_suite)
    batches = _batches(context, header, names, survivors, gaps) or [[]]
    progress("strengthen", step="start", survivors=len(survivors), batches=len(batches))
    t0 = time.time()

    for bi, batch in enumerate(batches, 1):
        fname = f"test_round{next_round}_b{bi}.py"
        rec = {"file": fname, "survivors": [s["sid"] for s in batch], "steps": [], "pruned": []}
        messages = prompts.strengthen_messages(context, header, names, batch, gaps if bi == 1 else "")
        code, temp = None, COOL
        for step in range(2):                     # write once, repair once
            resp = llm.chat(messages, temperature=temp, repeat_penalty=ANTI_LOOP if temp == WARM else None)
            rec["steps"].append({"usage": resp["usage"], "seconds": resp["seconds"], "temperature": temp,
                                 "finish_reason": resp.get("finish_reason")})
            new = extract_code(resp["content"])
            if resp.get("finish_reason") == "loop" or new is None or new == code:
                temp = WARM                             # same prompt at low temperature = same answer again
            if new is None:
                continue
            if new == code:
                break                                   # the repair changed nothing: prune instead of asking again
            code = new
            for sid, reason in re.findall(r"#\s*EQUIVALENT:\s*(M\d+)\s*:\s*(.+)", code):
                meta["equivalent"].append({"sid": sid, "reason": reason.strip()})
            (next_suite / fname).write_text(code)
            res = run_suite(python, src, next_suite)
            if res["exit"] == 0:
                break
            messages = prompts.repair_messages(context, code, _trim(res["output"]))
        if code is None:
            rec["status"] = "no_code"
            meta["batches"].append(rec)
            continue
        # Prune what still fails on the fixed code; only this batch's file is touched.
        for _ in range(3):
            res = run_suite(python, src, next_suite)
            if res["exit"] == 0:
                break
            mine = [f for f in res["failing"] if f.split("::")[0].endswith(fname)]
            if res["collection_error"] or not mine:
                (next_suite / fname).unlink(missing_ok=True)     # a broken file never enters the suite
                rec["status"] = "dropped"
                break
            names_bad = test_names(mine)
            code = remove_tests(code, names_bad)
            rec["pruned"] += sorted(names_bad)
            (next_suite / fname).write_text(code)
        if (next_suite / fname).exists():
            tree = ast.parse((next_suite / fname).read_text())
            rec["tests_added"] = sum(1 for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith("test"))
            rec.setdefault("status", "ok")
        meta["batches"].append(rec)
        progress("strengthen", step="batch", batch=bi, of=len(batches), status=rec.get("status"),
                 added=rec.get("tests_added", 0))

    final = run_suite(python, src, next_suite)
    meta.update({"final_passed": final["passed"], "final_failed": final["failed"] + final["errors"],
                 "tests_added": sum(b.get("tests_added", 0) for b in meta["batches"]),
                 "tokens": sum(s["usage"].get("total_tokens", 0) for b in meta["batches"] for s in b["steps"]),
                 "seconds": round(time.time() - t0, 1),
                 "status": "ok" if final["exit"] == 0 else "still_failing"})
    return meta
