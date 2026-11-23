"""Stage 1: which BugsInPy bugs reproduce in our environments?

Reproduced = the bug's own run_test.sh FAILS on buggy and PASSES on fixed.
For each bug we try the interpreters in config.PYTHONS in order and keep the first that reproduces.

Usage (inside WSL):  python3 pipeline/repro.py [project ...] [--bugs 1,2,3]
Writes results/repro/repro.json, results/repro/repro.md and one log per run.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from bugsinpy import Bug, bug_ids, checkout, load_bug
from config import PILOT_PROJECTS, PYTHONS, RESULTS, TEST_TIMEOUT_S
from envs import env_python

OUT = RESULTS / "repro"
COMPAT = Path(__file__).resolve().parent / "compat"   # sitecustomize shims for removed stdlib names


def run_tests(bug: Bug, version: str, python, log_name: str) -> dict:
    """Run every line of run_test.sh with our interpreter. Passes only if all lines exit 0."""
    src = bug.dir / version
    env = dict(os.environ, PYTHONPATH=f"{src}:{COMPAT}", PYTHONDONTWRITEBYTECODE="1")
    log, codes, t0 = [], [], time.time()
    for cmd in bug.run_test:
        argv = re.sub(r"^python3?\s+", "", cmd).split()   # "python3 -m pytest x" -> ["-m","pytest","x"]
        try:
            p = subprocess.run([str(python), *argv], cwd=src, env=env, capture_output=True,
                               text=True, timeout=TEST_TIMEOUT_S)
            codes.append(p.returncode)
            log.append(f"$ {cmd}\n[exit {p.returncode}]\n{p.stdout}\n{p.stderr}")
        except subprocess.TimeoutExpired:
            codes.append("timeout")
            log.append(f"$ {cmd}\n[timeout after {TEST_TIMEOUT_S}s]")
    (OUT / "logs").mkdir(parents=True, exist_ok=True)
    (OUT / "logs" / log_name).write_text("\n".join(log))
    text = "\n".join(log)
    if all(c == 0 for c in codes):
        failure, missing = None, []
    else:
        failure = "assertion" if re.search(r"AssertionError|^FAIL:", text, flags=re.M) else "exception"
        # Names the test needed but could not find (import of / attribute on project code).
        missing = sorted(set(re.findall(r"cannot import name '(\w+)'|has no attribute '(\w+)'", text)))
        missing = sorted({a or b for a, b in missing})
    return {"passed": failure is None, "failure": failure, "missing_names": missing, "exit_codes": codes,
            "seconds": round(time.time() - t0, 1), "log": f"logs/{log_name}"}


def _defines(root, files, name: str) -> bool:
    pat = re.compile(rf"^\s*(def|class)\s+{name}\b|^\s*{name}\s*=", re.M)
    return any(pat.search((root / f).read_text(errors="replace")) for f in files if (root / f).exists())


def added_by_fix(bug: Bug, names: list[str]) -> list[str]:
    """Names that the fixed commit defines in the patched files but the buggy commit does not."""
    return [n for n in names
            if _defines(bug.dir / "fixed", bug.patched_files, n)
            and not _defines(bug.dir / "buggy", bug.patched_files, n)]


def classify(bug: Bug, buggy: dict, fixed: dict) -> str:
    if not buggy["passed"] and fixed["passed"]:
        if added_by_fix(bug, buggy["missing_names"]):
            return "missing_api"     # the fix added the function under test; not a behaviour bug
        return "reproduced"          # assertion failure, or the buggy code raised
    if buggy["passed"] and fixed["passed"]:
        return "buggy_passes"        # the test does not expose the bug in this environment
    if not fixed["passed"] and not buggy["passed"]:
        return "both_fail"           # environment problem (imports, Python version, ...)
    return "fixed_fails_only"        # odd: inverted


def reproduce(project: str, bug_id: int) -> dict:
    bug = load_bug(project, bug_id)
    for v in ("buggy", "fixed"):
        checkout(bug, v)
    row = {"project": project, "bug": bug_id, "bugsinpy_python": bug.python_version,
           "patched_files": bug.patched_files, "tests": bug.run_test, "attempts": []}

    def attempt(py):
        python = env_python(project, py)
        b = run_tests(bug, "buggy", python, f"{bug.key}-py{py}-buggy.log")
        f = run_tests(bug, "fixed", python, f"{bug.key}-py{py}-fixed.log")
        return {"python": py, "buggy": b, "fixed": f, "status": classify(bug, b, f)}

    for py in PYTHONS:
        a = attempt(py)
        row["attempts"].append(a)
        if a["status"] in ("reproduced", "missing_api"):   # a newer Python won't change either verdict
            break
    last = row["attempts"][-1]
    row["status"], row["python"] = last["status"], last["python"]
    return row


def write_report(new_rows: list[dict]) -> None:
    """Merge this run's rows into repro.json (a rerun of a bug replaces its old row), then render."""
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "repro.json"
    old = json.loads(path.read_text()) if path.exists() else []
    merged = {(r["project"], r["bug"]): r for r in old}
    merged.update({(r["project"], r["bug"]): r for r in new_rows})
    rows = sorted(merged.values(), key=lambda r: (r["project"], r["bug"]))
    path.write_text(json.dumps(rows, indent=2))
    lines = ["# Bug reproduction", "",
             "- reproduced: BugsInPy's own test fails on buggy (assertion, or the buggy code raises) and passes on fixed.",
             "- missing_api: buggy fails only because the fix added the function the test calls. Excluded.",
             "- both_fail: the test fails on both versions (environment problem). Excluded.",
             "- buggy_passes: the test passes on both versions. Excluded.",
             f"Interpreters tried in order: {', '.join(PYTHONS)}.", ""]
    for project in sorted({r["project"] for r in rows}):
        pr = [r for r in rows if r["project"] == project]
        n = sum(r["status"] == "reproduced" for r in pr)
        lines += [f"## {project}: {n} / {len(pr)} reproduced", "",
                  "| bug | status | python | buggy exit | fixed exit | patched files | log |",
                  "|---|---|---|---|---|---|---|"]
        for r in sorted(pr, key=lambda r: r["bug"]):
            a = r["attempts"][-1]
            lines.append(f"| {r['bug']} | {r['status']} | {r['python']} | {a['buggy']['exit_codes']} | "
                         f"{a['fixed']['exit_codes']} | {' '.join(r['patched_files'])} | "
                         f"[buggy]({a['buggy']['log']}) [fixed]({a['fixed']['log']}) |")
        lines.append("")
    (OUT / "repro.md").write_text("\n".join(lines))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("projects", nargs="*", default=PILOT_PROJECTS)
    ap.add_argument("--bugs", help="comma-separated bug ids (default: all)")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()

    # Environments and clones first, one at a time (uv and git don't like racing on the same dir).
    todo = []
    for project in args.projects:
        ids = [int(x) for x in args.bugs.split(",")] if args.bugs else bug_ids(project)
        for py in PYTHONS:
            env_python(project, py)
        todo += [(project, i) for i in ids]

    # Worktree creation touches the shared repo, so it runs per project serially inside reproduce();
    # bugs of different projects can run side by side.
    rows = []
    by_project = {p: [t for t in todo if t[0] == p] for p in args.projects}
    def run_project(items):
        out = []
        for project, i in items:
            try:
                r = reproduce(project, i)
            except Exception as e:  # keep going; record why
                r = {"project": project, "bug": i, "status": "error", "error": repr(e), "attempts": [],
                     "python": None, "patched_files": []}
            print(f"{project}-{i}: {r['status']} ({r.get('python')})", flush=True)
            out.append(r)
        return out
    with ThreadPoolExecutor(max_workers=max(1, min(args.jobs, len(by_project)))) as ex:
        for out in ex.map(run_project, by_project.values()):
            rows += out
    write_report(rows)
    print(f"wrote {OUT / 'repro.md'}")


if __name__ == "__main__":
    main()
