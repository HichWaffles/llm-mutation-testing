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
import time
from concurrent.futures import ThreadPoolExecutor

import llm
import prompts
from bugsinpy import checkout, load_bug
from config import RESULTS, WORK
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
        if old.get("status") != "error":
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
    if size > MAX_TARGET_LINES:
        meta["status"] = "too_large"     # deferred: needs chunked prompts under the 8k tokens/min limit
        return _save(out_dir, meta, None, [])

    python = env_python(project, python_version)
    suite_dir = WORK / "suites" / bug.key / "round0"
    context = prompts.context_for(bug.dir / "fixed", targets, python=python_version)
    code, log = generate_suite(context, targets, python, bug.dir / "fixed", suite_dir, meta)
    return _save(out_dir, meta, code, log)


def generate_suite(context: str, targets, python, src, suite_dir, meta: dict,
                   progress=lambda *a, **k: None) -> tuple[str | None, list]:
    """Generate -> run on the reference code -> repair -> prune. Fills meta; returns (code, log).

    Independent of BugsInPy: the web interface calls this for pasted code too.
    """
    meta.setdefault("steps", []); meta.setdefault("pruned", [])
    messages = [{"role": "system", "content": prompts.SYSTEM},
                {"role": "user", "content": prompts.generate_prompt(context, targets)}]
    first_messages = messages
    log = []                       # every request and reply, for the record
    code, t0 = None, time.time()
    temp = COOL

    for step in range(1 + MAX_REPAIRS):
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
        write_suite(suite_dir, code)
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
            messages = prompts.repair_messages(context, code, _trim(res["output"]))

    if code is None:
        meta["status"] = "no_code"
        return None, log

    # Remove what still fails on the reference code. Collection errors can't be pruned test by test.
    for _ in range(3):
        res = run_suite(python, src, suite_dir)
        if res["exit"] == 0 or res["collection_error"]:
            break
        names = test_names(res["failing"])
        if not names:
            break
        code = remove_tests(code, names)
        meta["pruned"] += sorted(names)
        write_suite(suite_dir, code)
    final = run_suite(python, src, suite_dir)
    meta.update({"final_passed": final["passed"], "final_failed": final["failed"] + final["errors"],
                 "seconds": round(time.time() - t0, 1),
                 "tokens": sum(s["usage"].get("total_tokens", 0) for s in meta["steps"])})
    meta["status"] = "ok" if final["exit"] == 0 and final["passed"] > 0 else \
        "collection_error" if final["collection_error"] else "empty" if final["passed"] == 0 else "still_failing"
    return code, log


def _save(out_dir, meta, code, messages) -> dict:
    d = out_dir / "round0"
    d.mkdir(parents=True, exist_ok=True)
    if code is not None:
        (d / "test_generated.py").write_text(code)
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
