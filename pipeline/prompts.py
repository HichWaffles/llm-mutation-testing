"""Prompts. The LLM sees only the FIXED code of the target functions plus the helpers they call.

It never sees the bug patch, the buggy version, BugsInPy's test, or the project's own tests.
"""
from __future__ import annotations

import ast
import warnings

from targets import Target

SYSTEM = """You are an expert Python test engineer. You write pytest test suites that pin down the \
exact behaviour of existing code, so that any change to that behaviour makes a test fail.

Rules:
- The code you are given is the reference implementation. Every test must PASS on it exactly as written.
- Import the code under test from its module path as given. Do not copy or re-implement it.
- Cover normal inputs, edge cases, boundary values, error paths (pytest.raises) and every branch you can see.
- Assert exact return values. Avoid weak checks such as `is not None` or `isinstance` alone.
- Write many small test functions, one behaviour each, with at most 5 asserts. For a table of cases use \
@pytest.mark.parametrize with at most 15 cases. Never extend a pattern mechanically (growing strings, long lists).
- Where a function has a natural general property (round trip, idempotence, monotonicity, output always \
valid JSON, never raises on a class of inputs, ...), add Hypothesis property tests with @given. Do not \
use @settings; a profile is configured for you.
- No network, no sleeping, no writing outside pytest's tmp_path. No print statements.
- Environment: the Python version stated with the code, with pytest, hypothesis and the third-party packages the module under test imports (for example numpy or pandas) installed. Do not install anything.
- Reply with exactly one ```python code block containing the complete test file, and nothing else."""


def _read(file_path) -> tuple[str, ast.Module]:
    src = file_path.read_text(errors="replace")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SyntaxWarning)
        return src, ast.parse(src)


def _segment(lines: list[str], start: int, end: int) -> str:
    return "\n".join(lines[start - 1:end])


def context_for(root, targets: list[Target], max_helper_lines: int = 400, python: str | None = None) -> str:
    """Target source, plus module-level helpers/constants the targets reference (one level)."""
    parts = [f"The tests run on Python {python}." + chr(10)] if python else []
    for file in sorted({t.file for t in targets}):
        src, tree = _read(root / file)
        lines = src.splitlines()
        mine = [t for t in targets if t.file == file]
        module = mine[0].module
        parts.append(f"## Module `{module}` (file {file})\n")

        # Target functions; for methods, show the class header and __init__ signature first.
        names_used: set[str] = set()
        for t in mine:
            if "." in t.qualname:
                cls_name = t.qualname.split(".")[0]
                cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == cls_name)
                header = lines[cls.lineno - 1]
                init = next((n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "__init__"), None)
                init_sig = ""
                if init and f"{cls_name}.__init__" != t.qualname:
                    body_start = init.body[0].lineno
                    init_sig = "\n    # __init__ signature (body omitted):\n" + _segment(lines, init.lineno, body_start - 1)
                parts.append(f"### Target: `{t.qualname}` (method of class `{cls_name}`)\n```python\n{header}{init_sig}\n    ...\n"
                             f"{_segment(lines, t.lineno, t.end_lineno)}\n```\n")
            else:
                parts.append(f"### Target: `{t.qualname}`\n```python\n{_segment(lines, t.lineno, t.end_lineno)}\n```\n")
            for n in ast.walk(tree):
                if getattr(n, "lineno", 0) >= t.lineno and getattr(n, "end_lineno", 0) <= t.end_lineno and isinstance(n, ast.Name):
                    names_used.add(n.id)

        # Helpers: module-level defs/assignments referenced by the targets.
        target_names = {t.qualname.split(".")[0] for t in mine}
        helpers, budget = [], max_helper_lines
        for node in tree.body:
            name = None
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                name = node.name
            elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                name = node.targets[0].id
            if not name or name not in names_used or name in target_names:
                continue
            seg = _segment(lines, node.lineno, node.end_lineno)
            if isinstance(node, ast.ClassDef) and seg.count("\n") > 40:
                seg = lines[node.lineno - 1] + "\n    ...  # class body omitted"
            n_lines = seg.count("\n") + 1
            if n_lines > budget:
                continue
            budget -= n_lines
            helpers.append(seg)
        if helpers:
            parts.append("### Helpers and constants these targets use (for context, not the focus)\n```python\n"
                         + "\n\n".join(helpers) + "\n```\n")
    return "\n".join(parts)


def generate_prompt(context: str, targets: list[Target]) -> str:
    names = ", ".join(f"`{t.module}.{t.qualname}`" for t in targets)
    return (f"Write a pytest test file for {names}.\n\n{context}\n"
            "Return the complete test file in one ```python block.")


STRENGTHEN_RULES = """Each change listed below is a MUTANT: a small modification of the code above that the \
current test suite does NOT detect (all existing tests still pass on it).

Write NEW pytest tests that each PASS on the original code shown above and FAIL on one or more of the mutants. \
Target the exact behaviour each mutant changes: boundary values, the other side of a condition, a specific \
return value, an exception that should or should not be raised.

If you are convinced a mutant cannot be detected by any test (it does not change observable behaviour), do \
not write a test for it. Instead add a comment line `# EQUIVALENT: <mutant id>: <one-line reason>`.

Reply with exactly one ```python block: a complete, standalone test file with its own imports. It must not \
repeat the existing tests listed below."""


COVERAGE_RULES = """The section "Coverage gaps" lists code of the functions above that the current suite never \
runs. Also write NEW tests that run those lines and take those branches, each with exact assertions on the \
result: a test that runs the code without checking what it returns does not count."""

GAPS_ONLY_RULES = """Every mutant is already detected, but the current suite never runs the code listed under \
"Coverage gaps". Write NEW pytest tests that PASS on the original code shown above and run those lines and \
take those branches, each with exact assertions on the result.

Reply with exactly one ```python block: a complete, standalone test file with its own imports. It must not \
repeat the existing tests listed below."""


def coverage_gaps(src_root, measure: dict, max_items: int = 60, only=None) -> str:
    """What the suite never runs in the target functions, CoverUp-style: each line number with its source
    text, branches as `from->to` ('exit' = leaves the function). Empty when coverage is complete.
    only(file, line) -> bool keeps just some lines (a branch by its 'from' line): one part of a chunked target."""
    parts = []
    for file, pf in sorted((measure.get("coverage") or {}).get("per_file", {}).items()):
        missing, branches = pf.get("missing", []), pf.get("missing_branches", [])
        if only:
            missing = [n for n in missing if only(file, n)]
            branches = [(a, b) for a, b in branches if only(file, a)]
        if not missing and not branches:
            continue
        src = (src_root / file).read_text(errors="replace").splitlines()
        text = lambda n: src[n - 1].strip() if 0 < n <= len(src) else ""
        out = [f"File {file}:"]
        if missing:
            out.append("Lines no test runs:")
            out += [f"  {n}: {text(n)}" for n in missing[:max_items]]
            if len(missing) > max_items:
                out.append(f"  ... and {len(missing) - max_items} more lines")
        if branches:
            out.append("Branches no test takes (from line -> to line; 'exit' = the function returns there):")
            out += [f"  {a}->{'exit' if b < 0 else b}    line {a}: {text(a)}" for a, b in branches[:max_items]]
            if len(branches) > max_items:
                out.append(f"  ... and {len(branches) - max_items} more branches")
        parts.append("\n".join(out))
    return "\n\n".join(parts)


def strengthen_messages(context: str, existing_header: str, existing_tests: list[str],
                        survivors: list[dict], gaps: str = "") -> list[dict]:
    lines = [context, "## Existing test file header (imports you can reuse)\n```python\n" + existing_header + "\n```",
             "## Existing tests (names only)\n" + ", ".join(existing_tests)]
    if survivors:
        lines.append("## Surviving mutants")
        for s in survivors:
            lines.append(f"### mutant {s['sid']} (in `{s['function']}`)\n```diff\n{s['diff']}\n```")
    if gaps:
        lines.append("## Coverage gaps\n```\n" + gaps + "\n```")
    if survivors:
        lines.append(STRENGTHEN_RULES)
        if gaps:
            lines.append(COVERAGE_RULES)
    else:
        lines.append(GAPS_ONLY_RULES)
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": "\n\n".join(lines)}]


def repair_messages(context: str, code: str, failures: str) -> list[dict]:
    """A fresh, compact conversation: code under test + current test file + failures.

    Not the growing chat history, which would blow the tokens-per-minute budget.
    """
    user = (f"{context}\n## Current test file\n```python\n{code}```\n\n"
            "Some of these tests fail when run against the reference implementation above, so the tests "
            "are wrong (the code is the ground truth). pytest output:\n\n```\n" + failures + "\n```\n\n"
            "Fix or remove the failing tests. Keep all passing tests unchanged. "
            "Return the complete corrected test file in one ```python block.")
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]
