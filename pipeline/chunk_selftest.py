"""Offline check of chunked generation and strengthening with a fake model (no GPU, no Ollama).

Run from a copy of the repo: python3 pipeline/chunk_selftest.py [--bugs tqdm-2,...]
Writes only under a temporary folder; reads the bug checkouts and test environments in ~/work/ltm.
Checks: parts cover each function exactly; every request fits the model's window; repairs and pruning work;
round 0 files are saved per part; strengthening sends each mutant and gap with its part.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chunks          # noqa: E402
import generate        # noqa: E402
import llm             # noqa: E402
import strengthen      # noqa: E402
from bugsinpy import load_bug          # noqa: E402
from config import RESULTS as LIVE     # noqa: E402
from envs import env_python            # noqa: E402
from targets import find_targets       # noqa: E402

CALLS: list[dict] = []


def fake_chat(messages, *, temperature=0.2, max_tokens=None, reasoning_effort="medium", retries=8, repeat_penalty=None):
    prompt = messages[-1]["content"]
    est = llm.estimate_tokens(messages)
    names = re.findall(r"`([\w.]+)\.(\w+)`", prompt)
    mod = names[0][0] if names else "os"
    repair = "Some of these tests fail" in prompt
    k = len(CALLS)
    CALLS.append({"tokens": est, "repair": repair, "strengthen": "MUTANT" in prompt or "Coverage gaps" in prompt})
    body = (f"import importlib\n\n\ndef test_loads_{k}():\n    assert importlib.import_module({mod!r}) is not None\n")
    if not repair:
        body += f"\n\ndef test_wrong_{k}():\n    assert 1 == 2\n"
    return {"content": f"```python\n{body}```", "usage": {"total_tokens": est + 60}, "seconds": 0.0, "finish_reason": "stop"}


def check_cover(parts, targets):
    for t in targets:
        mine = [p for p in parts if p.qualname == t.qualname and p.file == t.file]
        assert mine[0].start == t.lineno and mine[-1].end == t.end_lineno, (t, mine)
        for a, b in zip(mine, mine[1:]):
            assert b.start == a.end + 1, (a, b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bugs", default="")
    ap.add_argument("--show", default="", help="print the generation prompt of this bug's part 2")
    a = ap.parse_args()
    llm.chat = fake_chat
    rows = [r for r in json.loads((LIVE / "repro" / "repro.json").read_text()) if r["status"] == "reproduced"]
    big = []
    for r in rows:
        key = f"{r['project']}-{r['bug']}"
        m = LIVE / "suites" / key / "round0" / "meta.json"
        if a.bugs:                     # named bugs are tested whatever their status (e.g. youtube-dl-2, "error")
            if key in a.bugs.split(","):
                big.append(r)
        elif m.exists() and json.loads(m.read_text()).get("status") == "too_large":
            big.append(r)
    tmp = Path(tempfile.mkdtemp(prefix="ltm-chunktest-"))
    generate.WORK = tmp / "work"
    print(f"{len(big)} long-target bugs; scratch {tmp}")
    worst = 0
    for r in big:
        key = f"{r['project']}-{r['bug']}"
        bug = load_bug(r["project"], r["bug"])
        targets = find_targets(bug)
        root = bug.dir / "fixed"
        parts = chunks.plan(root, targets, generate.MAX_TARGET_LINES)
        check_cover(parts, targets)
        sizes = [p.end - p.start + 1 for p in parts]
        ctx_tok = [chunks.tokens(chunks.context(root, p, targets, chunks.GEN_BUDGET, python=r["python"])) for p in parts]
        outline = sum("# Outline" in chunks.context(root, p, targets, chunks.GEN_BUDGET) for p in parts)
        print(f"{key}: {sum(t.end_lineno - t.lineno + 1 for t in targets)} lines -> {len(parts)} parts {sizes}; "
              f"context tokens {ctx_tok}; outline used in {outline}")
        if a.show == key and len(parts) > 1:
            p = parts[1]
            ctx = chunks.context(root, p, targets, chunks.GEN_BUDGET, python=r["python"])
            print("=" * 30, "prompt of", p.label(), "\n" + chunks.generate_prompt(p, ctx, ["test_a", "test_b"]) + "\n" + "=" * 30)

        # Round 0 with the fake model.
        CALLS.clear()
        out = tmp / "results" / key
        meta = {"bug": key, "steps": [], "pruned": []}
        python = env_python(r["project"], r["python"])
        suite = tmp / "work" / "suites" / key / "round0"
        generate.generate_chunked(root, targets, python, r["python"], suite, meta)
        log = meta.pop("_log")
        generate._save(out, meta, None, log, suite)
        saved = sorted(f.name for f in (out / "round0").glob("test_*.py"))
        worst = max([worst] + [c["tokens"] for c in CALLS])
        print(f"   round 0: status={meta['status']} parts_ok={meta['parts_ok']}/{len(parts)} passed={meta['final_passed']} "
              f"pruned={len(meta['pruned'])} requests={len(CALLS)} (repairs {sum(c['repair'] for c in CALLS)}) "
              f"largest request {max(c['tokens'] for c in CALLS)} tokens; files {saved}")
        stopped = [s for pm in meta["parts"] for s in pm.get("steps", []) if "too large" in str(s.get("result"))]
        print(f"   requests stopped as too large: {len(stopped)}")
        assert meta["status"] == "ok" and meta["parts_ok"] == len(parts) and len(saved) == len(parts)
        assert not stopped
        assert all(n.startswith("test_wrong") for n in meta["pruned"]) or not meta["pruned"]

        # Round 1 with a made-up measurement: one surviving mutant per part (a real line of it) and a gap per part.
        src_lines = {p.file: (root / p.file).read_text(errors="replace").splitlines() for p in parts}
        mutants, missing = [], {}
        for p in parts:
            line = next(n for n in range(p.end, p.start - 1, -1) if src_lines[p.file][n - 1].strip()
                        and not src_lines[p.file][n - 1].strip().startswith(("#", "else", "try", "finally", ")", "]", "}")))
            text = src_lines[p.file][line - 1]
            mutants.append({"id": f"m{p.index}", "status": "survived", "killed": False, "function": f"x_{p.qualname.split('.')[-1]}__mutmut_{p.index}",
                            "diff": f"-{text}\n+{text} # mutated"})
            missing.setdefault(p.file, []).append(line)
        measure = {"mutmut": {"mutants": mutants}, "cosmic_ray": {"mutants": []},
                   "coverage": {"per_file": {f: {"missing": ls, "missing_branches": []} for f, ls in missing.items()}}}
        CALLS.clear()
        nxt = tmp / "work" / "suites" / key / "round1"
        m1 = strengthen.strengthen(context="", measure=measure, prev_suite=suite, next_suite=nxt, python=python, src=root,
                                   next_round=1, parts=parts,
                                   part_context=lambda p, b: chunks.context(root, p, targets, b, python=r["python"]))
        per_part = {}
        for b in m1["batches"]:
            per_part.setdefault(b.get("part"), []).append(b["survivors"])
        right = all(f"M{p.index}" in sum(per_part.get(p.index, []), []) for p in parts)
        worst = max([worst] + [c["tokens"] for c in CALLS])
        print(f"   round 1: status={m1['status']} batches={len(m1['batches'])} mutant per part right={right} "
              f"largest request {max(c['tokens'] for c in CALLS)} tokens")
        assert m1["status"] == "ok" and right
    limit = llm.ollama_prompt_limit()          # the same number the real model call refuses above
    print(f"largest request overall: {worst} tokens (limit {limit}) -> {'OK' if worst <= limit else 'TOO BIG'}")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
