"""The verifier agent's checks (2026-12-04): does a passing suite actually run the code it is meant to test?

Found on the Discord bot: 16 tests for the .uwu command passed in every round while running 0 of its 19 lines.
They called the command object the wrong way (TypeError before line 1, hidden by pytest.raises(Exception)),
forgot `await`, or were a bare `pass`. The repairer never saw them, because nothing failed.

problems() lists what is wrong with one function's test file, in words the model can act on; the verifier agent
(graph.py) sends them back with HINTS and keeps a new file only if it passes and runs more of the function.
"""
from __future__ import annotations

import ast
import json
import shutil
import subprocess
from pathlib import Path

from runner import suite_env

MAX_VERIFY = 3          # verifier attempts per function (the repairer's limit is also 3)
# The verifier's answer cap (Ollama). UTRL-4B writes its reasoning as plain text before the code; under the usual
# 3,000-token cap 10 of the 41 answers for tic_tac_toe's flagged functions stopped mid-code (2026-12-07).
VERIFY_MAX_OUTPUT = 6000

HINTS = """How to make a test really run the function:
- `await` every async function or method you call; calling it without `await` runs none of its code.
- Don't wrap the call in `pytest.raises(Exception)`: that also passes when the call crashes before doing \
anything. Use `pytest.raises(SomeError)` only where the code is meant to raise that error.
- Assert on what the function returns, sends or changes; a test with no assert checks nothing.
- Anything the code awaits on a mock (`bot.add_cog`, `ctx.send`, ...) must be an `AsyncMock`: a plain `MagicMock` can't be awaited.
- Import the project's own classes and constants (e.g. `Emojis`) from the code under test. Don't redefine them in the test file: the code keeps using the real ones, so made-up values never match.
- Think briefly, then write the whole file. An answer that runs out of room before the end of the ```python block is lost.
"""


def answer_cap(messages: list[dict]) -> int | None:
    """Room for the verifier's answer: VERIFY_MAX_OUTPUT, or what the context window leaves. None off Ollama
    (the cloud backend sizes answers itself)."""
    import llm
    if llm.BACKEND != "ollama":
        return None
    return min(VERIFY_MAX_OUTPUT, llm.OLLAMA_NUM_CTX - llm.estimate_tokens(messages) - 200)


def count_tests(code: str) -> int:
    """Test functions in a file (0 if it doesn't parse)."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return 0
    return sum(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test")
               for n in ast.walk(tree))


def failed_rewrite(errors: str) -> str:
    """What the next try is told when every test of the last rewrite failed on the reference code."""
    return ("Your last rewrite was not kept: every one of its tests FAILED on the reference code, so all were "
            "dropped. Fix the causes below (wrong call, missing AsyncMock, made-up constants, ...):\n"
            f"```\n{errors.strip()}\n```")


CUT_OFF = ("Your last answer had no complete ```python block: it ran out of room before the code ended. "
           "Keep the reasoning short and return the whole file.")


def body_range(src: Path, file: str, start: int, end: int) -> tuple[int, int]:
    """The lines a test must reach: the function's body without its def line, decorators and docstring."""
    tree = ast.parse((src / file).read_text(errors="replace"))
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and \
                min([n.lineno] + [d.lineno for d in n.decorator_list]) <= start <= n.end_lineno and n.end_lineno >= end:
            body = n.body
            if len(body) > 1 and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
                    and isinstance(body[0].value.value, str):
                body = body[1:]
            return max(start, body[0].lineno), end
    return start, end


def executed(python, src: Path, suite_dir: Path, fname: str, file: str, a: int, b: int) -> tuple[int, int]:
    """(lines run, lines in total) of src/file lines a..b when only suite_dir/fname runs, under coverage."""
    work = suite_dir.parent / f".verify-{fname}"
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    env = suite_env(src)
    env["COVERAGE_FILE"] = str(work / ".coverage")
    target = (src / file).resolve()
    subprocess.run([str(python), "-m", "coverage", "run", f"--include={target}", "-m", "pytest", "-q",
                    "-p", "no:cacheprovider", fname], cwd=suite_dir, env=env, capture_output=True, text=True, timeout=900)
    subprocess.run([str(python), "-m", "coverage", "json", "-o", str(work / "cov.json")],
                   cwd=suite_dir, env=env, capture_output=True, text=True, timeout=300)
    try:
        data = json.loads((work / "cov.json").read_text())
    except (OSError, ValueError):         # no data at all: the module was never imported
        return 0, b - a + 1
    d = next((v for k, v in data.get("files", {}).items() if Path(k).resolve() == target), None)
    shutil.rmtree(work, ignore_errors=True)
    if d is None:                 # the file never imported the module: none of its lines ran (2026-12-07;
        return 0, b - a + 1       # before, "0 of 0 lines" let such a file through the checker)
    run = [l for l in d["executed_lines"] if a <= l <= b]
    miss = [l for l in d["missing_lines"] if a <= l <= b]
    return len(run), len(run) + len(miss)


def _is_noop(body: list) -> bool:
    """`pass`, `...` and comments/docstrings only."""
    return all(isinstance(s, ast.Pass) or (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant)) for s in body)


def _broad_raises(node) -> bool:
    for w in ast.walk(node):
        if isinstance(w, (ast.With, ast.AsyncWith)):
            for item in w.items:
                c = item.context_expr
                if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == "raises" and c.args \
                        and isinstance(c.args[0], (ast.Name, ast.Attribute)) \
                        and (getattr(c.args[0], "id", None) or getattr(c.args[0], "attr", None)) in ("Exception", "BaseException"):
                    return True
    return False


def _checks_something(node) -> bool:
    for w in ast.walk(node):
        if isinstance(w, ast.Assert):
            return True
        if isinstance(w, ast.Call) and isinstance(w.func, ast.Attribute) and \
                (w.func.attr.startswith("assert") or w.func.attr == "raises"):
            return True
    return False


def _unawaited_calls(node, name: str) -> bool:
    """A call to `name` (as f(...) or x.f(...)) that is not awaited, inside an async test."""
    awaited = {id(w.value) for w in ast.walk(node) if isinstance(w, ast.Await)}
    for w in ast.walk(node):
        if isinstance(w, ast.Call) and id(w) not in awaited:
            f = w.func
            if (isinstance(f, ast.Name) and f.id == name) or (isinstance(f, ast.Attribute) and f.attr == name):
                return True
    return False


def static_issues(code: str, func: str, is_async: bool) -> list[str]:
    """Tests in `code` that can pass without testing `func` (its plain name, e.g. 'uwu_command')."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return []
    tests = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test")]
    out = []
    for t in tests:
        if _is_noop(t.body):
            out.append(f"`{t.name}` does nothing: its body is only `pass` or comments.")
        elif _broad_raises(t):
            out.append(f"`{t.name}` wraps the call in `pytest.raises(Exception)`, so it also passes when the call "
                       "crashes before running anything.")
        elif is_async and _unawaited_calls(t, func):
            out.append(f"`{t.name}` calls `{func}` without `await`, so none of its code runs.")
        elif not _checks_something(t):
            out.append(f"`{t.name}` has no assert: it checks nothing.")
    return out


def problems(status: str, code: str | None, func: str, is_async: bool, ran: int, total: int,
             a: int, b: int) -> list[str]:
    """What the verifier sends back. Empty = the function's tests are fine."""
    if status != "ok" or not code:
        return [f"No test for `{func}` passes yet: write tests that call it for real (lines {a}-{b})."]
    out = []
    if total and ran == 0:
        out.append(f"The tests pass, but none of lines {a}-{b} of `{func}` ran: the function is never really called.")
    elif total and ran < total and ran / total < 0.3:
        out.append(f"Only {ran} of the {total} lines of `{func}` (lines {a}-{b}) ran.")
    if out:                                    # name the tests that explain it
        out += static_issues(code, func, is_async)[:8]
    return out


def verify_messages(system: str, context: str, code: str | None, issues: list[str], hints: str) -> list[dict]:
    current = f"## Current test file\n```python\n{code}```\n\n" if code else ""
    user = (f"{context}\n{current}"
            "These tests do not really test the function under test:\n" + "\n".join(f"- {i}" for i in issues) +
            f"\n\n{hints}\n"
            "Rewrite the test file so every test calls the function for real and asserts on what it does. "
            "Every test must PASS on the reference code above. Keep the tests that already work. "
            "Return the complete test file in one ```python block.")
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]
