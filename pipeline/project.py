"""A whole project as the system under test (agreed 2026-12-02; first one: python-discord/sir-lancebot).

Input: a folder on this machine or a Git URL (cloned under WORK/projects/<slug>), plus an optional subfolder.
  1. snapshot  the HEAD commit is copied out (git archive), so the run never sees uncommitted edits
  2. scan      every module-level function and method of a module-level class in the subfolder's .py files
               (tests, docs, migrations and empty stubs left out); long ones are split into parts later
  3. env       one uv venv per project and Python version, with the project's own dependencies
  4. history   real bugs from the project's own past: commits whose subject says they fix something and
               that touch the subfolder. Each is reverted onto HEAD; caught = the final suite passes on HEAD
               and fails with that fix reverted. A fix that doesn't revert cleanly, or touches none of the
               tested functions, is listed with the reason and not counted.
"""
from __future__ import annotations

import ast
import difflib
import hashlib
import io
import json
import re
import shutil
import subprocess
import tarfile
import warnings
from pathlib import Path

from targets import Target

SKIP_DIRS = {".git", "__pycache__", "tests", "test", "testing", "docs", "doc", "migrations", "build", "dist",
             "venv", ".venv", "env", ".tox", "node_modules", "site-packages"}
FIX_RE = re.compile(r"\b(fix(e[sd]|ing)?|bug(s|fix)?|hotfix|regression|crash(es|ed)?)\b", re.I)
MAX_FIX_COMMITS = 40


# ---------------------------------------------------------------- where the code comes from

def is_url(source: str) -> bool:
    return bool(re.match(r"^(https?://|git@)[\w.@:/~+-]+$", source.strip()))


def slug(source: str) -> str:
    s = source.strip().rstrip("/").removesuffix(".git")
    s = re.sub(r"^(https?://|git@)", "", s).replace(":", "/")
    name = "-".join(s.split("/")[-2:]) if is_url(source) else Path(s).name
    name = re.sub(r"[^\w.-]+", "-", name).strip("-").lower() or "project"
    return f"{name}-{hashlib.sha1(source.strip().encode()).hexdigest()[:6]}"


def git(*args: str, cwd: Path, check: bool = True, data: bytes | None = None) -> str:
    p = subprocess.run(["git", *args], cwd=cwd, input=data, capture_output=True, timeout=900)
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {p.stderr.decode(errors='replace')[-800:]}")
    return p.stdout.decode(errors="replace")


def fetch(source: str, workdir: Path, say=lambda *a, **k: None) -> Path:
    """The folder to work on: a local folder as it is, a Git URL cloned (or brought up to date)."""
    source = source.strip()
    if is_url(source):
        dest = workdir / slug(source)
        if (dest / ".git").exists():
            say("stage", stage="prepare", detail="updating the clone")
            git("fetch", "--quiet", "origin", cwd=dest)
            git("reset", "--quiet", "--hard", "FETCH_HEAD", cwd=dest)
        else:
            say("stage", stage="prepare", detail=f"cloning {source}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            git("clone", "--quiet", source, str(dest), cwd=dest.parent)
        return dest
    p = Path(source).expanduser()
    if not p.is_dir():
        raise ValueError(f"{source} is not a folder on this machine")
    return p.resolve()


def locate(folder: Path, subdir: str = "") -> dict:
    """Repo root, what to test (relative to the root, '/'-separated; several folders or .py files separated by
    commas, e.g. 'bot/exts/fun/uwu.py,bot/exts/fun/tic_tac_toe.py') and the HEAD commit."""
    subs = [s.strip().strip("/").replace("\\", "/") for s in (subdir or "").split(",") if s.strip().strip("/")]
    for s in subs:
        if any(part in ("..", "") for part in s.split("/")):
            raise ValueError(f"{s}: use plain relative paths")
        if not (folder / s).exists():
            raise ValueError(f"{s} is not inside {folder}")
        if (folder / s).is_file() and not s.endswith(".py"):
            raise ValueError(f"{s} is not a Python file")
    top = git("rev-parse", "--show-toplevel", cwd=folder, check=False).strip()
    if top:
        root = Path(top).resolve()
        sha = git("rev-parse", "HEAD", cwd=root).strip()
    else:
        root, sha = folder.resolve(), None
    rel = [(folder / s).resolve().relative_to(root).as_posix() for s in subs] or \
          ([] if folder.resolve() == root else [folder.resolve().relative_to(root).as_posix()])
    return {"root": str(root), "scope": ",".join(rel), "sha": sha}


def scope_paths(scope: str) -> list[str]:
    return [s for s in (scope or "").split(",") if s]


def snapshot(root: Path, sha: str | None, dest: Path) -> Path:
    """The code as committed at `sha` (or the folder as it is, when it isn't a Git repo)."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    if sha:
        raw = subprocess.run(["git", "archive", "--format=tar", sha], cwd=root, capture_output=True,
                             check=True, timeout=900).stdout
        with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
            if hasattr(tarfile, "data_filter"):
                tar.extractall(dest, filter="data")      # refuses absolute paths and links leaving dest
            else:                                        # older Python: same checks by hand
                for m in tar.getmembers():
                    if m.name.startswith(("/", "\\")) or ".." in Path(m.name).parts or m.issym() or m.islnk():
                        raise RuntimeError(f"unsafe path in the archive: {m.name}")
                tar.extractall(dest)
    else:
        shutil.copytree(root, dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns(*SKIP_DIRS - {"tests", "test"}))
    return dest


# ---------------------------------------------------------------- what gets tested

def _is_stub(fn) -> bool:
    body = list(fn.body)
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
            and isinstance(body[0].value.value, str):
        body = body[1:]
    if not body:
        return True
    if len(body) == 1:
        s = body[0]
        if isinstance(s, ast.Pass) or (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant) and s.value.value is ...):
            return True
        if isinstance(s, ast.Raise) and "NotImplementedError" in ast.dump(s):
            return True
    return False


def module_of(file: str) -> str:
    mod = file.removesuffix(".py").replace("/", ".")
    return mod.removesuffix(".__init__")


def source_files(src: Path, scope: str) -> list[str]:
    candidates = []
    for s in scope_paths(scope) or [""]:
        base = src / s if s else src
        candidates += [base] if base.is_file() else sorted(base.rglob("*.py"))
    out = []
    for p in sorted(set(candidates)):
        rel = p.relative_to(src).as_posix()
        parts = rel.split("/")
        if any(d in SKIP_DIRS for d in parts[:-1]):
            continue
        name = parts[-1]
        if name.startswith("test_") or name.endswith("_test.py") or name in ("conftest.py", "setup.py", "noxfile.py"):
            continue
        if not all(re.fullmatch(r"[A-Za-z_]\w*", x) for x in [*parts[:-1], name[:-3]]):
            continue                                  # not importable as a module path
        out.append(rel)
    return out


def scan(src: Path, scope: str) -> tuple[list[Target], list[dict]]:
    """Every function worth a test under `scope`: (targets, files left out with the reason)."""
    targets, skipped = [], []
    for rel in source_files(src, scope):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", SyntaxWarning)
                tree = ast.parse((src / rel).read_text(errors="replace"))
        except SyntaxError as e:
            skipped.append({"file": rel, "reason": f"syntax error on line {e.lineno}"})
            continue
        for node in tree.body:
            subs = [(node.name, node)] if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) else \
                [(f"{node.name}.{s.name}", s) for s in node.body if isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef))] \
                if isinstance(node, ast.ClassDef) else []
            for qual, fn in subs:
                if _is_stub(fn):
                    continue
                start = min([fn.lineno] + [d.lineno for d in fn.decorator_list])
                targets.append(Target(rel, module_of(rel), qual, start, fn.end_lineno))
    return targets, skipped


# ---------------------------------------------------------------- environment

def python_version(root: Path, default: str = "3.12") -> str:
    """The Python the project asks for in pyproject.toml (requires-python), within 3.10-3.13."""
    py = root / "pyproject.toml"
    if not py.exists():
        return default
    m = re.search(r"requires-python\s*=\s*[\"']([^\"']+)", py.read_text(errors="replace"))
    if not m:
        return default
    spec = m.group(1)
    if (e := re.search(r"==\s*3\.(\d+)", spec)):
        minor = int(e.group(1))
    elif (lo := re.search(r">=?\s*3\.(\d+)", spec)):
        minor = max(int(lo.group(1)), 12)
        if (hi := re.search(r"<\s*3\.(\d+)", spec)):
            minor = min(minor, int(hi.group(1)) - 1)
    else:
        return default
    return f"3.{min(max(minor, 10), 13)}"


def dependency_args(root: Path) -> list[str]:
    """uv pip install arguments for the project's own dependencies."""
    args = []
    pp = root / "pyproject.toml"
    if pp.exists() and re.search(r"(?m)^\s*dependencies\s*=", pp.read_text(errors="replace")):
        args += ["-r", str(pp)]
    for name in ("requirements.txt", "requirements/base.txt", "requirements/prod.txt"):
        if (root / name).exists():
            args += ["-r", str(root / name)]
    return args


def deps_key(root: Path) -> str:
    h = hashlib.sha1()
    for name in ("pyproject.toml", "requirements.txt", "requirements/base.txt", "requirements/prod.txt"):
        if (root / name).exists():
            h.update(name.encode() + (root / name).read_bytes())
    return h.hexdigest()


# ---------------------------------------------------------------- real bugs from the project's history

LABELS = Path(__file__).resolve().parent / "labels"


def load_labels(source: str, root: Path | None = None) -> dict | None:
    """Hand-made bug labels for a project (pipeline/labels/<name>.json), matched on its repo name in the source
    URL or the clone's origin. None when the project has none: then commit messages decide (FIX_RE)."""
    origin = git("remote", "get-url", "origin", cwd=root, check=False).strip() if root else ""
    for p in sorted(LABELS.glob("*.json")) if LABELS.exists() else []:
        lab = json.loads(p.read_text(encoding="utf-8"))
        repo = lab.get("repo", "").lower()
        if repo and (repo in source.lower() or repo in origin.lower()):
            return lab
    return None


def _history_paths(root: Path, sha: str, files: list[str]) -> dict[str, dict[str, str]]:
    """commit -> {path of the file in that commit: its path at HEAD}, following renames (tic_tac_toe.py lived in
    bot/exts/evergreen before 2021-09)."""
    out: dict[str, dict[str, str]] = {}
    for f in files:
        log = git("log", "--follow", "--name-only", "--format=\x1e%H", sha, "--", f, cwd=root)
        for block in log.split("\x1e")[1:]:
            lines = [l for l in block.strip().splitlines() if l.strip()]
            if len(lines) >= 2:
                out.setdefault(lines[0], {})[lines[-1]] = f
    return out


def fix_commits(root: Path, sha: str, scope: str, limit: int = MAX_FIX_COMMITS, labels: dict | None = None) -> list[dict]:
    """Bug-fix commits up to `sha` that touch the .py files in `scope`, newest first. With labels, exactly the
    commits labelled as bugs (and why); without, non-merge commits whose subject says they fix something."""
    current = source_files(root, scope)
    paths = _history_paths(root, sha, current)
    wanted = None
    if labels is not None:
        wanted = {b["sha"]: b.get("why", "") for b in labels.get("bugs", [])}
    log = git("log", "--no-merges", "--format=%H%x1f%ad%x1f%s", "--date=short", sha, "--",
              *sorted({old for m in paths.values() for old in m}), cwd=root) if paths else ""
    out = []
    for line in log.splitlines():
        h, date, subject = line.split("\x1f", 2)
        if h not in paths:
            continue
        why = None
        if wanted is not None:
            why = next((w for s, w in wanted.items() if h.startswith(s)), None)
            if why is None:
                continue
        elif not FIX_RE.search(subject):
            continue
        port = next((b.get("port") for b in (labels or {}).get("bugs", []) if h.startswith(b["sha"])), None)
        out.append({"sha": h, "short": h[:10], "date": date, "subject": subject,
                    "files": sorted(set(paths[h].values())), "paths": paths[h], **({"why": why} if why else {}),
                    **({"port": port} if port else {})})
        if len(out) >= limit:
            break
    return out


def revert_onto(root: Path, head_src: Path, commit: dict, dest: Path) -> tuple[bool, str]:
    """Copy of the HEAD snapshot with `commit` reverted (only its .py files in scope, renamed to where they are
    now). (ok, reason when not ok)."""
    mapping = commit.get("paths") or {f: f for f in commit["files"]}
    patch = git("show", "--format=", "--binary", commit["sha"], "--", *mapping, cwd=root)
    if not patch.strip():
        return False, "the commit has no change to revert"
    fixed_lines = []
    for line in patch.splitlines(keepends=True):
        if line.startswith(("diff --git ", "--- a/", "+++ b/")):
            for old, new in mapping.items():
                line = line.replace(f"a/{old}", f"a/{new}").replace(f"b/{old}", f"b/{new}")
        fixed_lines.append(line)
    patch = "".join(fixed_lines).encode()
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(head_src, dest)
    p = subprocess.run(["git", "apply", "-R", "--whitespace=nowarn", "-"], cwd=dest, input=patch,
                       capture_output=True, timeout=300)
    if p.returncode == 0:
        commit["how"] = "reverted"
        return True, ""
    first = (p.stderr.decode(errors="replace").strip().splitlines() or ["git apply failed"])[0]
    # The lines around the fix changed since: put the old bug back by the hand-written edit in the labels, if any.
    for edit in commit.get("port") or []:
        f = dest / edit["file"]
        text = f.read_text(encoding="utf-8") if f.exists() else ""
        if text.count(edit["old"]) != 1:
            shutil.rmtree(dest, ignore_errors=True)
            return False, f"doesn't revert cleanly onto HEAD ({first}) and its hand port no longer matches {edit['file']}"
        f.write_text(text.replace(edit["old"], edit["new"]), encoding="utf-8")
    if commit.get("port"):
        commit["how"] = "ported by hand"
        return True, ""
    shutil.rmtree(dest, ignore_errors=True)
    return False, f"doesn't revert cleanly onto HEAD ({first})"


def touched_targets(head_src: Path, reverted: Path, files: list[str], targets: list[Target]) -> dict[str, list[int]]:
    """HEAD line numbers the revert changes, per file, kept only where they fall inside a tested function."""
    out: dict[str, list[int]] = {}
    for f in files:
        a = (head_src / f).read_text(errors="replace").splitlines() if (head_src / f).exists() else []
        b = (reverted / f).read_text(errors="replace").splitlines() if (reverted / f).exists() else []
        lines = set()
        for tag, i1, i2, _, _ in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag == "equal":
                continue
            lines |= set(range(i1 + 1, i2 + 1)) if i2 > i1 else {i1 if i1 else 1}   # an insertion: the line before
        spans = [(t.lineno, t.end_lineno) for t in targets if t.file == f]
        inside = sorted(n for n in lines if any(s <= n <= e for s, e in spans))
        if inside:
            out[f] = inside
    return out


def functions_at(targets: list[Target], lines: dict[str, list[int]]) -> list[str]:
    return sorted({t.qualname for t in targets for f, ls in lines.items()
                   if t.file == f and any(t.lineno <= n <= t.end_lineno for n in ls)})


def changed_lines(head_src: Path, reverted: Path, files: list[str]) -> dict[str, set[int]]:
    """HEAD line numbers the revert changes, per file (an insertion counts as the line before it)."""
    out: dict[str, set[int]] = {}
    for f in files:
        a = (head_src / f).read_text(errors="replace").splitlines() if (head_src / f).exists() else []
        b = (reverted / f).read_text(errors="replace").splitlines() if (reverted / f).exists() else []
        for tag, i1, i2, _, _ in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag != "equal":
                out.setdefault(f, set()).update(range(i1 + 1, i2 + 1) if i2 > i1 else {max(i1, 1)})
    return out


def functions_via_constants(head_src: Path, lines: dict[str, set[int]], targets: list[Target]) -> list[str]:
    """A fix to a module-level constant (a regex, a lookup table) counts against the tested functions that use
    it, as targets.py does for BugsInPy."""
    out = set()
    for f, ls in lines.items():
        try:
            tree = ast.parse((head_src / f).read_text(errors="replace"))
        except (SyntaxError, FileNotFoundError):
            continue
        names = set()
        for node in tree.body:
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and any(node.lineno <= n <= node.end_lineno for n in ls):
                for tgt in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                    names |= {n.id for n in ast.walk(tgt) if isinstance(n, ast.Name)}
        if not names:
            continue
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                used = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
                if used & names:
                    start = min([node.lineno] + [d.lineno for d in node.decorator_list])
                    out |= {t.qualname for t in targets if t.file == f and t.lineno == start}
    return sorted(out)
