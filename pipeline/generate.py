"""Stage 2: the LLM writes a baseline suite (round 0) for each reproduced bug.

Loop per bug (the LLM judges, code checks):
  1. prompt with the fixed code of the target functions -> test file
  2. it must parse; it must pass on the FIXED version (the fixed code is the oracle)
  3. failing tests go back to the LLM with pytest's output (up to MAX_REPAIRS times)
  4. whatever still fails after that is removed, and the removal is recorded

Usage (inside WSL): python3 pipeline/generate.py [--bugs youtube-dl-1,tqdm-9] [--jobs 3] [--force]
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import shutil
import time
from concurrent.futures import ThreadPoolExecutor

import chunks
import llm
import prompts
from bugsinpy import checkout, load_bug
from config import RESULTS, SCRATCH as WORK   # working suites (WORK unless a side experiment moves them)
from envs import env_python
from runner import remove_tests, run_suite, test_names, write_suite
from targets import save_targets

MAX_REPAIRS = 3
MAX_TARGET_LINES = 80   # pilot: total lines of target code per bug (Groq free tier: 8k tokens/min)
MAX_OUTPUT = 3000   # chars of pytest output sent back to the LLM (tokens-per-minute budget)
COOL, WARM = 0.2, 0.6   # normal temperature; the one for a retry after a loop or an unchanged answer
ANTI_LOOP = 1.25        # Ollama repeat_penalty for those retries (default 1.1 over 64 tokens did not stop loops)


def extract_code(text: str) -> str | None:
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, flags=re.S)
    for cand in sorted(blocks, key=len, reverse=True) + [text]:
        try:
            ast.parse(cand)
            return cand.strip() + "\n"
        except SyntaxError:
            continue
    return salvage(text)


def salvage(text: str) -> str | None:
    """An answer cut off (output cap, or stopped while looping) has an opening ``` and no closing one. Keep the
    longest prefix that parses and still has a test: drop lines from the end one at a time."""
    m = re.search(r"```(?:python|py)?\s*\n", text)
    if not m or "```" in text[m.end():]:
        return None
    lines = text[m.end():].splitlines()
    for cut in range(len(lines) - 1, 0, -1):
        cand = "\n".join(lines[:cut]).rstrip()
        if not re.search(r"^\s*(?:async\s+)?def test", cand, flags=re.M):
            return None                                      # nothing testable left
        try:
            ast.parse(cand)
            return cand + "\n"
        except SyntaxError:
            continue
    return None


def _trim(out: str) -> str:
    return out if len(out) <= MAX_OUTPUT else out[:MAX_OUTPUT // 2] + "\n...\n" + out[-MAX_OUTPUT // 2:]


def generate_round0(project: str, bug_id: int, python_version: str, force: bool = False) -> dict:
    bug = load_bug(project, bug_id)
    out_dir = RESULTS / "suites" / bug.key
    meta_path = out_dir / "round0" / "meta.json"
    if meta_path.exists() and not force:
        old = json.loads(meta_path.read_text())
        if old.get("status") not in ("error", "too_large"):    # too_large: long targets are chunked since 2026-11-26
            return old
    if not (bug.dir / "fixed").exists():
        checkout(bug, "fixed")
    out_dir.mkdir(parents=True, exist_ok=True)
    targets = save_targets(bug, out_dir / "targets.json")
    meta = {"bug": bug.key, "round": 0, "model": llm.MODEL, "python": python_version,
            "targets": [f"{t.module}:{t.qualname}" for t in targets], "steps": [], "pruned": []}
    if not targets:
        meta["status"] = "no_target"
        return _save(out_dir, meta, None, [])
    size = sum(t.end_lineno - t.lineno + 1 for t in targets)
    meta["target_lines"] = size

    python = env_python(project, python_version)
    suite_dir = WORK / "suites" / bug.key / "round0"
    if size > MAX_TARGET_LINES:
        generate_chunked(bug.dir / "fixed", targets, python, python_version, suite_dir, meta)
        return _save(out_dir, meta, None, meta.pop("_log"), suite_dir)
    context = prompts.context_for(bug.dir / "fixed", targets, python=python_version)
    code, log = generate_suite(context, targets, python, bug.dir / "fixed", suite_dir, meta)
    return _save(out_dir, meta, code, log)


def generate_chunked(src, targets, python, python_version: str, suite_dir, meta: dict,
                     progress=lambda *a, **k: None, note: str = "", suite_fn=None) -> None:
    """Long targets: one request per part (chunks.py), each part's tests in test_generated_p<k>.py.
    A part whose file ends up broken or empty is removed so it can't break the parts after it.
    `note` is added to every request's code context (project runs: how to test async Discord code)."""
    if suite_dir.exists():
        shutil.rmtree(suite_dir)
    parts = chunks.plan(src, targets, MAX_TARGET_LINES)
    meta["chunks"] = chunks.parts_to_json(parts)
    meta["parts"], log, t0 = [], [], time.time()
    meta.setdefault("steps", []); meta.setdefault("pruned", [])   # project runs' meta (web/jobs.py) starts without them
    for p in parts:
        fname = f"test_generated_p{p.index}.py"
        ctx = chunks.context(src, p, targets, chunks.GEN_BUDGET, python=python_version) + note
        done =[n for f in sorted(suite_dir.glob("test_*.py")) for n in _test_names_in(f.read_text())] if suite_dir.exists() else []
        pm = {"part": p.index, "of": p.of, "qualname": p.qualname, "lines": [p.start, p.end], "file": fname}
        progress("generate", step=f"part {p.index} of {p.of}")
        code, plog = (suite_fn or generate_suite)(      # suite_fn: graph.generate_suite_graph for dashboard runs
            ctx, [t for t in targets if t.qualname == p.qualname], python, src, suite_dir, pm, progress=progress,
            user_prompt=chunks.generate_prompt(p, ctx, done), fname=fname,
            repair_context=lambda code, fails, p=p: chunks.context(src, p, targets, chunks.repair_budget(code, fails),
                                                                    python=python_version) + note)
        log.append({"part": p.index, "log": plog})
        if pm["status"] != "ok":
            (suite_dir / fname).unlink(missing_ok=True)
        meta["parts"].append(pm)
        meta["steps"] += [{**s, "part": p.index} for s in pm["steps"]]
        meta["pruned"] += pm["pruned"]
    final = run_suite(python, src, suite_dir) if any(suite_dir.glob("test_*.py")) else \
        {"exit": 5, "passed": 0, "failed": 0, "errors": 0, "collection_error": False}
    meta.update({"final_passed": final["passed"], "final_failed": final["failed"] + final["errors"],
                 "seconds": round(time.time() - t0, 1), "parts_ok": sum(pm["status"] == "ok" for pm in meta["parts"]),
                 "tokens": sum(s["usage"].get("total_tokens", 0) for s in meta["steps"]), "_log": log})
    meta["status"] = "ok" if final["exit"] == 0 and final["passed"] > 0 else \
        "collection_error" if final["collection_error"] else "empty" if final["passed"] == 0 else "still_failing"


def _test_names_in(code: str) -> list[str]:
    try:
        return [n.name for n in ast.parse(code).body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test")]
    except SyntaxError:
        return []


def _too_big(messages) -> bool:
    """A request the local model's window can't hold with room for an answer (Ollama only; Groq's is larger)."""
    # Same limit as llm._ollama_chat (2026-11-27: this said NUM_CTX - 1200 while the chat refused above
    # NUM_CTX - 1700, so youtube-dl-2's 6,888-token repair passed here and then failed the whole bug).
    return llm.BACKEND == "ollama" and llm.estimate_tokens(messages) > llm.ollama_prompt_limit()


def generate_suite(context: str, targets, python, src, suite_dir, meta: dict,
                   progress=lambda *a, **k: None, *, user_prompt: str | None = None, fname: str = "test_generated.py",
                   repair_context=None) -> tuple[str | None, list]:
    """Generate -> run on the reference code -> repair -> prune. Fills meta; returns (code, log).

    Independent of BugsInPy: the web interface calls this for pasted code too. Chunked targets pass their own
    prompt, file name and a repair_context(code, failures) that shrinks the code view to fit the window.
    """
    meta.setdefault("steps", []); meta.setdefault("pruned", [])
    messages = [{"role": "system", "content": prompts.SYSTEM},
                {"role": "user", "content": user_prompt or prompts.generate_prompt(context, targets)}]
    first_messages = messages
    log = []                       # every request and reply, for the record
    code, t0 = None, time.time()
    temp = COOL

    for step in range(1 + MAX_REPAIRS):
        if _too_big(messages):
            meta["steps"].append({"step": step, "kind": "generate" if step == 0 else "repair", "usage": {},
                                  "result": "request too large for the model's window; stopped asking"})
            break
        progress("generate", step="asking LLM" if step == 0 else f"repair {step}")
        resp = llm.chat(messages, temperature=temp, repeat_penalty=ANTI_LOOP if temp == WARM else None)
        log.append({"step": step, "request": messages, "reply": resp["content"], "temperature": temp})
        new = extract_code(resp["content"])
        rec = {"step": step, "kind": "generate" if step == 0 else "repair", "usage": resp["usage"],
               "seconds": resp["seconds"], "finish_reason": resp["finish_reason"], "temperature": temp}
        if resp.get("finish_reason") == "loop":
            temp = WARM            # at a low temperature the same prompt walks into the same loop again
        if new is None:
            rec["result"] = "no_parseable_code"
            meta["steps"].append(rec)
            temp = WARM
            if code is None:       # nothing yet: ask again from scratch
                continue
            new = code             # keep the last good file and go on repairing it
        elif new == code:
            meta["steps"].append(rec)
            if rec["temperature"] < WARM:          # same prompt, same answer: try once more, warmer
                rec["result"] = "unchanged, retrying warmer"
                temp = WARM
                continue
            rec["result"] = "unchanged"            # even warmer it changes nothing: prune and move on
            break
        if resp.get("finish_reason") in ("length", "loop"):
            rec["salvaged"] = resp["finish_reason"]
        code = new
        write_suite(suite_dir, code, fname)
        res = run_suite(python, src, suite_dir)
        rec.update({k: res[k] for k in ("passed", "failed", "errors", "collection_error")})
        meta["steps"].append(rec)
        progress("generate", step="ran tests", passed=res["passed"], failed=res["failed"] + res["errors"])
        if res["exit"] == 0:
            break
        if res["passed"] == 0 and resp.get("finish_reason") == "loop":
            # Nothing passes and the file is what was left of a loop: showing it again only anchors the model to
            # copy it and loop again. Ask for a new file from the original prompt, warmer. (Ordinary errors are
            # repaired as usual: a complete file with one missing import is worth keeping.)
            messages, temp = first_messages, WARM
            rec["next"] = "fresh"
        else:
            fails = _trim(res["output"])
            messages = prompts.repair_messages(repair_context(code, fails) if repair_context else context, code, fails)

    if code is None:
        meta["status"] = "no_code"
        return None, log

    # Remove what still fails on the reference code. Collection errors can't be pruned test by test.
    for _ in range(3):
        res = run_suite(python, src, suite_dir)
        if res["exit"] == 0 or res["collection_error"]:
            break
        names = test_names([f for f in res["failing"] if f.split("::")[0].endswith(fname)])
        if not names:
            break
        code = remove_tests(code, names)
        meta["pruned"] += sorted(names)
        write_suite(suite_dir, code, fname)
    final = run_suite(python, src, suite_dir)
    meta.update({"final_passed": final["passed"], "final_failed": final["failed"] + final["errors"],
                 "seconds": round(time.time() - t0, 1),
                 "tokens": sum(s["usage"].get("total_tokens", 0) for s in meta["steps"])})
    meta["status"] = "ok" if final["exit"] == 0 and final["passed"] > 0 else \
        "collection_error" if final["collection_error"] else "empty" if final["passed"] == 0 else "still_failing"
    return code, log


def _save(out_dir, meta, code, messages, suite_dir=None) -> dict:
    d = out_dir / "round0"
    d.mkdir(parents=True, exist_ok=True)
    for old in d.glob("test_*.py"):
        old.unlink()
    if code is not None:
        (d / "test_generated.py").write_text(code)
    for f in sorted(suite_dir.glob("test_*.py")) if suite_dir and suite_dir.exists() else []:
        shutil.copy2(f, d / f.name)                  # chunked: one file per part
    (d / "conversation.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False))
    (d / "meta.json").write_text(json.dumps(meta, indent=2))
    return meta


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bugs", help="comma-separated keys like youtube-dl-1,tqdm-9 (default: all reproduced)")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--force", action="store_true", help="regenerate even if a suite exists")
    args = ap.parse_args()
    rows = [r for r in json.loads((RESULTS / "repro" / "repro.json").read_text()) if r["status"] == "reproduced"]
    if args.bugs:
        want = set(args.bugs.split(","))
        rows = [r for r in rows if f"{r['project']}-{r['bug']}" in want]
    for py in sorted({(r["project"], r["python"]) for r in rows}):
        env_python(*py)

    def one(r):
        key = f"{r['project']}-{r['bug']}"
        try:
            m = generate_round0(r["project"], r["bug"], r["python"], args.force)
        except Exception as e:
            m = {"bug": key, "round": 0, "status": "error", "error": repr(e)}
            d = RESULTS / "suites" / key / "round0"
            d.mkdir(parents=True, exist_ok=True)
            (d / "meta.json").write_text(json.dumps(m, indent=2))   # visible now, retried on next run
        print(f"{key}: {m['status']} passed={m.get('final_passed')} pruned={len(m.get('pruned', []))} "
              f"steps={len(m.get('steps', []))} tokens={m.get('tokens')}", flush=True)
        return m

    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        metas = list(ex.map(one, rows))
    (RESULTS / "suites").mkdir(parents=True, exist_ok=True)
    (RESULTS / "suites" / "round0_summary.json").write_text(json.dumps(metas, indent=2))


if __name__ == "__main__":
    main()
