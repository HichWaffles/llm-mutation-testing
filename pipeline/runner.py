"""Run a generated suite against a buggy or fixed checkout and parse pytest's result."""
from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

COMPAT = Path(__file__).resolve().parent / "compat"

# Deterministic Hypothesis for every run, so mutation scores don't wobble between runs.
CONFTEST = '''from hypothesis import HealthCheck, settings
settings.register_profile("ltm", derandomize=True, deadline=None, max_examples=50,
                          database=None, suppress_health_check=list(HealthCheck))
settings.load_profile("ltm")

# Async code under test (2026-12-02, Discord bots): `async def test_...` runs under pytest-asyncio when the env
# has it (project runs install it). Without the plugin nothing changes.
try:
    import inspect as _inspect
    import pytest as _pytest
    import pytest_asyncio as _pytest_asyncio  # noqa: F401
except ImportError:
    pass
else:
    def pytest_collection_modifyitems(items):
        for item in items:
            if _inspect.iscoroutinefunction(getattr(item, "function", None)):
                item.add_marker(_pytest.mark.asyncio)
'''


def suite_env(src: Path) -> dict:
    return dict(os.environ, PYTHONPATH=f"{src}:{COMPAT}", PYTHONDONTWRITEBYTECODE="1")


def write_suite(suite_dir: Path, code: str, fname: str = "test_generated.py") -> Path:
    suite_dir.mkdir(parents=True, exist_ok=True)
    (suite_dir / "conftest.py").write_text(CONFTEST)
    path = suite_dir / fname
    path.write_text(code)
    return path


def run_suite(python: Path, src: Path, suite_dir: Path, timeout: int = 600, extra: list[str] | None = None) -> dict:
    cmd = [str(python), "-m", "pytest", "-q", "-rfE", "--tb=short", "-p", "no:cacheprovider",
           *(extra or []), str(suite_dir)]
    try:
        p = subprocess.run(cmd, cwd=suite_dir, env=suite_env(src), capture_output=True, text=True, timeout=timeout)
        out, code = p.stdout + p.stderr, p.returncode
    except subprocess.TimeoutExpired as e:
        out, code = f"TIMEOUT after {timeout}s\n{(e.stdout or b'')[-3000:]!r}", "timeout"
    count = lambda w: int(m.group(1)) if (m := re.search(rf"(\d+) {w}", out)) else 0
    failing = re.findall(r"^(?:FAILED|ERROR) (\S+?)(?: - |$)", out, flags=re.M)
    collection_error = code == 2 or "error during collection" in out or "ERROR collecting" in out \
        or any("::" not in f for f in failing)
    return {"exit": code, "passed": count("passed"), "failed": count("failed"), "errors": count(r"errors?"),
            "failing": sorted(set(failing)), "collection_error": collection_error, "output": out}


def test_names(nodeids: list[str]) -> set[str]:
    """test_generated.py::TestX::test_y[1] -> 'TestX::test_y'; module-level -> 'test_y'."""
    names = set()
    for n in nodeids:
        parts = n.split("::")[1:]
        if parts:
            parts[-1] = re.sub(r"\[.*$", "", parts[-1])
            names.add("::".join(parts))
    return names


def remove_tests(code: str, names: set[str]) -> str:
    """Delete the given test functions (decorators included) from the source text."""
    import ast
    tree = ast.parse(code)
    spans = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name in names:
            spans.append(node)
        elif isinstance(node, ast.ClassDef):
            for sub in node.body:
                if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)) and f"{node.name}::{sub.name}" in names:
                    spans.append(sub)
    lines = code.splitlines()
    for node in sorted(spans, key=lambda n: n.lineno, reverse=True):
        start = min([node.lineno] + [d.lineno for d in node.decorator_list])
        del lines[start - 1:node.end_lineno]
    return "\n".join(lines) + "\n"
