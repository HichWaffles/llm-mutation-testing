"""Judge agent: pasted code may have a bug of its own.

With pasted code there is no known-good version. A test that still fails after the repairs is either wrong, or it
has found a bug. The judge reads the code, each failing test and its pytest output, and says which. Tests it says
found a bug leave the suite (mutation testing needs a suite that passes on the code) and are listed on the run page
as possible bugs, with the input, what the test expected, what the code returned and the judge's reason.

For pasted code the writer is also told the code may be wrong, and the repairer may fix only tests that are wrong:
it must not change an expected value just to match what the code returns.
"""
from __future__ import annotations

import ast
import json
import re

import llm
import prompts

MAX_JUDGED = 8          # failing tests sent in one request
BLOCK_CHARS = 1200      # pytest output kept per test

SYSTEM = prompts.SYSTEM.replace(
    "You write pytest test suites that pin down the exact behaviour of existing code, so that any change to that "
    "behaviour makes a test fail.",
    "You write pytest test suites that check code does what it is meant to do, so that a bug makes a test fail. "
    "Never write a test that expects a wrong answer, even if the code gives it.").replace(
    "- The code you are given is the reference implementation. Every test must PASS on it exactly as written.",
    "- The code you are given may contain bugs. Test what each function is meant to do, as its name, docstring "
    "and the problem it solves make clear. Work out each expected value by hand from that meaning, not by "
    "tracing the code line by line.\n"
    "- Vary every argument across your cases. Do not hold one at 0, 1 or -1 in every case: a wrong formula "
    "often still gives the right answer there.")

JUDGE_SYSTEM = """You are an expert Python reviewer. You decide whether a failing test is wrong or has found a \
real bug in the code it tests. You work out the correct answer yourself from what the function is meant to do."""


def repair_messages(context: str, code: str, failures: str) -> list[dict]:
    user = (f"{context}\n## Current test file\n```python\n{code}```\n\n"
            "Some of these tests fail on the code above. A failing test is either wrong (bad import, wrong call, "
            "wrong exception type, an expected value worked out wrongly) or it has found a bug in the code. "
            "pytest output:\n\n```\n" + failures + "\n```\n\n"
            "Fix the tests that are wrong. If a test expects what the function is meant to return, leave it "
            "exactly as it is: never change an expected value just to match what the code returns. "
            "Keep all passing tests unchanged. Return the complete test file in one ```python block.")
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]


def test_source(code: str, name: str) -> str:
    """Source of test `name` ('test_x' or 'TestX::test_x'), decorators included."""
    tree = ast.parse(code)
    lines = code.splitlines()
    want = name.split("::")
    nodes = tree.body
    for part in want[:-1]:
        nodes = next((n.body for n in nodes if isinstance(n, ast.ClassDef) and n.name == part), [])
    for n in nodes:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == want[-1]:
            start = min([d.lineno for d in n.decorator_list] + [n.lineno])
            return "\n".join(lines[start - 1:n.end_lineno])
    return ""


def failure_blocks(output: str) -> dict[str, str]:
    """pytest --tb=short output -> {test name: its failure text}; parametrized cases are joined."""
    out: dict[str, list[str]] = {}
    cur = None
    for line in output.splitlines():
        m = re.match(r"^_{3,} (\S.*?) _{3,}$", line)
        if m:
            cur = re.sub(r"\[.*$", "", m.group(1)).replace(".", "::")
            out.setdefault(cur, [])
            continue
        if re.match(r"^={3,}", line):
            cur = None
            continue
        if cur:
            out[cur].append(line)
    return {k: "\n".join(v).strip()[:BLOCK_CHARS] for k, v in out.items()}


def short_failure(block: str) -> str:
    """The assertion lines (pytest's `E ...`), for the run page."""
    e = [ln[1:].strip() for ln in block.splitlines() if ln.startswith("E ") and "Use -v to get" not in ln]
    return "\n".join(e[:6]) or block[-400:]


def judge_messages(context: str, cases: list[tuple[str, str, str]]) -> list[dict]:
    parts = [context, "## Failing tests"]
    for name, src, block in cases:
        parts.append(f"### {name}\n```python\n{src}\n```\npytest says:\n```\n{block}\n```")
    parts.append(
        "Each test above fails on the code. For each one, decide: is the TEST wrong, or does the CODE have a bug "
        "(it does not do what the function is meant to do)? Work out the right answer for the test's input "
        "yourself, from what the function is meant to do.\n"
        "Reply with one JSON object per test, one per line, and nothing else:\n"
        '{"test": "<test name>", "verdict": "bug" or "test", "reason": "<one sentence>"}')
    return [{"role": "system", "content": JUDGE_SYSTEM}, {"role": "user", "content": "\n\n".join(parts)}]


def parse_verdicts(text: str) -> dict[str, dict]:
    out = {}
    for m in re.finditer(r"\{[^{}]*\}", text):
        try:
            d = json.loads(m.group(0))
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("test") and d.get("verdict") in ("bug", "test"):
            name = re.sub(r"\[.*$", "", str(d["test"]).strip().strip("`"))
            out[name] = d
            out.setdefault(name.split("::")[-1], d)
    return out


def review(context: str, code: str, names: list[str], output: str, *, meta: dict, log: list, step: int,
           progress, too_big) -> list[dict]:
    """Ask the judge about the failing tests. Returns the possible bugs (also added to meta['possible_bugs'])."""
    blocks = failure_blocks(output)
    done = set(meta.setdefault("judged", []))      # each test is judged once
    names = [n for n in names if n not in done]
    cases = [(n, test_source(code, n), blocks.get(n, "")) for n in names[:MAX_JUDGED]]
    cases = [c for c in cases if c[1]]
    if not cases:
        return []
    meta["judged"] += [c[0] for c in cases]
    messages = judge_messages(context, cases)
    rec = {"step": step, "kind": "judge", "agent": "judge", "judged": [c[0] for c in cases]}
    if too_big(messages):
        meta["steps"].append({**rec, "usage": {}, "result": "request too large for the model's window; not judged"})
        return []
    progress("generate", step=f"judge: {len(cases)} failing tests", agent="judge")
    resp = llm.chat(messages, temperature=0.2)      # default cap: Groq refuses caps under 2,500 tokens
    log.append({"step": step, "request": messages, "reply": resp["content"], "temperature": 0.2, "agent": "judge"})
    verdicts = parse_verdicts(resp["content"])
    found = []
    for name, src, block in cases:
        v = verdicts.get(name) or verdicts.get(name.split("::")[-1])
        if v and v["verdict"] == "bug":
            found.append({"test": name, "source": src, "failure": short_failure(block),
                          "reason": str(v.get("reason", "")).strip()})
    rec.update({"usage": resp["usage"], "seconds": resp["seconds"], "finish_reason": resp["finish_reason"],
                "verdicts": {n: (verdicts.get(n) or {}).get("verdict") for n, _, _ in cases},
                "result": f"{len(found)} of {len(cases)} failing tests point at a bug in the code"})
    meta["steps"].append(rec)
    meta.setdefault("possible_bugs", []).extend(found)
    progress("generate", step=f"judge: {len(found)} possible bugs", agent="judge")
    return found
