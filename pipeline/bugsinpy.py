"""Read BugsInPy metadata and materialise buggy/fixed checkouts.

BugsInPy's own definition (framework/bin/bugsinpy-checkout):
  fixed = fixed_commit_id
  buggy = buggy_commit_id + the test files listed in bug.info, taken from fixed_commit_id
We follow it exactly so our "reproduced" means the same as theirs.
"""
from __future__ import annotations

import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from config import BUGSINPY, WORK


@dataclass
class Bug:
    project: str
    bug_id: int
    python_version: str
    buggy_commit: str
    fixed_commit: str
    test_files: list[str]
    run_test: list[str]          # one shell command per line
    patch: str                   # contents of bug_patch.txt
    github_url: str
    patched_files: list[str] = field(default_factory=list)

    @property
    def key(self) -> str:
        return f"{self.project}-{self.bug_id}"

    @property
    def dir(self) -> Path:
        return WORK / "bugs" / self.project / str(self.bug_id)


def _kv(text: str) -> dict[str, str]:
    out = {}
    for line in text.splitlines():
        m = re.match(r'\s*([A-Za-z_]+)\s*=\s*"(.*)"', line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def load_bug(project: str, bug_id: int) -> Bug:
    pdir = BUGSINPY / "projects" / project
    bdir = pdir / "bugs" / str(bug_id)
    info = _kv((bdir / "bug.info").read_text())
    proj = _kv((pdir / "project.info").read_text())
    patch = (bdir / "bug_patch.txt").read_text(errors="replace")
    run_test = [l.strip() for l in (bdir / "run_test.sh").read_text().splitlines() if l.strip()]
    patched = re.findall(r"^diff --git a/(\S+) b/", patch, flags=re.M)
    return Bug(
        project=project,
        bug_id=bug_id,
        python_version=info.get("python_version", ""),
        buggy_commit=info["buggy_commit_id"],
        fixed_commit=info["fixed_commit_id"],
        test_files=[t for t in info.get("test_file", "").split(";") if t],
        run_test=run_test,
        patch=patch,
        github_url=proj["github_url"].rstrip("/"),
        patched_files=patched,
    )


def bug_ids(project: str) -> list[int]:
    return sorted(int(p.name) for p in (BUGSINPY / "projects" / project / "bugs").iterdir() if p.name.isdigit())


def _git(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def project_repo(bug: Bug) -> Path:
    repo = WORK / "repos" / bug.project
    if not (repo / ".git").exists():
        repo.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--quiet", bug.github_url, str(repo)], check=True)
    return repo


def checkout(bug: Bug, version: str) -> Path:
    """Return a clean worktree for 'buggy' or 'fixed'. Recreated every call."""
    assert version in ("buggy", "fixed")
    repo = project_repo(bug)
    dest = bug.dir / version
    if dest.exists():
        subprocess.run(["git", "worktree", "remove", "--force", str(dest)], cwd=repo, capture_output=True)
        shutil.rmtree(dest, ignore_errors=True)
    _git("worktree", "prune", cwd=repo)
    dest.parent.mkdir(parents=True, exist_ok=True)
    commit = bug.fixed_commit if version == "fixed" else bug.buggy_commit
    _git("worktree", "add", "--detach", "--force", str(dest), commit, cwd=repo)
    if version == "buggy":
        for tf in bug.test_files:
            content = subprocess.run(["git", "show", f"{bug.fixed_commit}:{tf}"], cwd=repo,
                                     check=True, capture_output=True).stdout
            target = dest / tf
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
    return dest
