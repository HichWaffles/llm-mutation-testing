"""Which functions does a bug live in?

Targets are the module- or class-level functions of the FIXED version that contain a line the
fix changed. If the fix changed a module-level constant (e.g. a regex), the targets are the
functions that use that constant. Targets define:
  - what the LLM is asked to test,
  - which lines count for coverage,
  - which mutants count for the mutation score.
"""
from __future__ import annotations

import ast
import json
import re
import warnings
from dataclasses import asdict, dataclass

from bugsinpy import Bug


@dataclass
class Target:
    file: str          # repo-relative path, e.g. youtube_dl/utils.py
    module: str        # import path, e.g. youtube_dl.utils
    qualname: str      # func or Class.method
    lineno: int        # first line (decorators included) in the fixed version
    end_lineno: int


def _norm(code: str) -> str:
    """Code with comments and all whitespace removed, to spot cosmetic-only edits."""
    return re.sub(r"\s+", "", code.split("#", 1)[0])


def changed_fixed_lines(patch: str) -> dict[str, set[int]]:
    """Line numbers in the fixed version (the '+' side) that each file's fix touched.

    A change block (consecutive -/+ lines) that only alters whitespace or comments is ignored.
    """
    out: dict[str, set[int]] = {}
    cur, line = None, 0
    block_lines: set[int] = set()
    removed: list[str] = []
    added: list[str] = []

    def flush():
        if cur is not None and (removed or added):
            if sorted(map(_norm, removed)) != sorted(map(_norm, added)):
                out[cur].update(block_lines)
        block_lines.clear(); removed.clear(); added.clear()

    for raw in patch.splitlines():
        m = re.match(r"^diff --git a/(\S+) b/", raw)
        if m:
            flush()
            cur = m.group(1)
            out.setdefault(cur, set())
            continue
        m = re.match(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", raw)
        if m:
            flush()
            line = int(m.group(1))
            continue
        if cur is None or raw.startswith(("+++", "---")):
            continue
        if raw.startswith("+"):
            block_lines.add(line); added.append(raw[1:])
            line += 1
        elif raw.startswith("-"):
            block_lines.add(line); removed.append(raw[1:])   # deletion: the fixed line it sits before
        else:
            flush()
            line += 1
    flush()
    return out


def _functions(tree: ast.Module):
    """(qualname, node) for module-level functions and methods of module-level classes."""
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node.name, node
        elif isinstance(node, ast.ClassDef):
            for sub in node.body:
                if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    yield f"{node.name}.{sub.name}", sub


def _start(node) -> int:
    return min([node.lineno] + [d.lineno for d in node.decorator_list])


def find_targets(bug: Bug) -> list[Target]:
    targets: dict[tuple[str, str], Target] = {}
    for file, lines in changed_fixed_lines(bug.patch).items():
        if not file.endswith(".py") or "/test" in f"/{file}":
            continue
        src = (bug.dir / "fixed" / file).read_text(errors="replace")
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)   # old code: "\d" in plain strings
            tree = ast.parse(src)
        module = file[:-3].replace("/", ".").removesuffix(".__init__")
        funcs = list(_functions(tree))
        loose = set(lines)
        for qual, node in funcs:
            hit = {l for l in lines if _start(node) <= l <= node.end_lineno}
            if hit:
                targets[(file, qual)] = Target(file, module, qual, _start(node), node.end_lineno)
                loose -= hit
        # Changes outside any function: module-level assignments -> functions that use the name.
        names = set()
        for node in tree.body:
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and any(node.lineno <= l <= node.end_lineno for l in loose):
                tgts = node.targets if isinstance(node, ast.Assign) else [node.target]
                names |= {t.id for t in tgts if isinstance(t, ast.Name)}
        for qual, node in funcs:
            used = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
            if used & names:
                targets[(file, qual)] = Target(file, module, qual, _start(node), node.end_lineno)
    found = list(targets.values())
    # Site extractors need the network. When a fix also touched a helper elsewhere, the helper is
    # what the bug's own test exercises, so keep only that. A bug in an extractor alone keeps it.
    core = [t for t in found if not _is_site_code(t.module)]
    return core or found


def _is_site_code(module: str) -> bool:
    return any(p in module.split(".") for p in ("extractor", "postprocessor", "downloader")) \
        and not module.endswith("extractor.common")


def save_targets(bug: Bug, path) -> list[Target]:
    t = find_targets(bug)
    path.write_text(json.dumps([asdict(x) for x in t], indent=2))
    return t


def load_targets(path) -> list[Target]:
    return [Target(**d) for d in json.loads(path.read_text())]
