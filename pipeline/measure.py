"""Stage 3: measure one suite. Works on any code, not only BugsInPy.

For a workspace (source tree + target functions + interpreter, optionally a buggy tree):
  - real bug  : suite on fixed and on buggy; caught = passes on fixed, some test fails on buggy
  - coverage  : line + branch coverage of the target function bodies only
  - mutmut    : mutants of the target functions only; score = (killed + timeout) / (all - skipped)
  - Cosmic Ray: mutants on the target functions' lines only; score = killed / (killed + survived)

Mutant identities are stable across rounds (the code under test never changes between rounds),
so a mutant can be followed from "survived in round 0" to "killed in round 1".
"""
from __future__ import annotations

import ast
import fnmatch
import json
import re
import shutil
import subprocess
import time
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from runner import COMPAT, CONFTEST, run_suite, suite_env
from targets import Target

Progress = Callable[..., None]


def _print_progress(event: str, **data) -> None:
    print(f"  [{event}] " + " ".join(f"{k}={v}" for k, v in data.items()), flush=True)


@dataclass
class Workspace:
    key: str                      # e.g. youtube-dl-7, or a web run id
    src: Path                     # root put on PYTHONPATH (fixed / reference version)
    targets: list[Target]
    python: Path
    work: Path                    # scratch dir for this workspace (copies, mutants, sqlite)
    buggy: Path | None = None     # buggy root, for the real-bug check
    progress: Progress = field(default=_print_progress)

    @property
    def packages(self) -> list[str]:
        """Top-level package dirs (or single module files) that hold the targets."""
        return sorted({t.file.split("/")[0] for t in self.targets})


# ---------------------------------------------------------------- helpers

def _parse(path: Path) -> ast.Module:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SyntaxWarning)
        return ast.parse(path.read_text(errors="replace"))


def body_lines(src: Path, t: Target) -> tuple[int, int]:
    """First and last line of the target's body (def line, decorators and docstring excluded)."""
    tree = _parse(src / t.file)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.lineno >= t.lineno \
                and node.end_lineno == t.end_lineno:
            body = node.body
            if len(body) > 1 and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
                    and isinstance(body[0].value.value, str):
                body = body[1:]
            return body[0].lineno, node.end_lineno
    return t.lineno, t.end_lineno


def _copy_tree(ws: Workspace, dest: Path, suite_dir: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for p in ws.packages:
        s = ws.src / p
        (shutil.copytree if s.is_dir() else shutil.copy2)(s, dest / p)
    (dest / "tests").mkdir()
    for f in sorted(suite_dir.glob("test_*.py")):          # round 0 file + one file per strengthening batch
        shutil.copy2(f, dest / "tests" / f.name)
    (dest / "tests" / "conftest.py").write_text(CONFTEST)


# ---------------------------------------------------------------- real bug

def real_bug(ws: Workspace, suite_dir: Path) -> dict | None:
    if ws.buggy is None:
        return None
    ws.progress("real_bug", step="running suite on fixed and buggy")
    f = run_suite(ws.python, ws.src, suite_dir)
    b = run_suite(ws.python, ws.buggy, suite_dir)
    caught = f["exit"] == 0 and (b["failed"] + b["errors"] > 0 or b["exit"] not in (0,))
    return {"fixed_passed": f["passed"], "fixed_failed": f["failed"] + f["errors"],
            "buggy_passed": b["passed"], "buggy_failed": b["failed"] + b["errors"],
            "buggy_failing_tests": b["failing"], "caught": caught,
            "buggy_output_tail": b["output"][-4000:]}


# ---------------------------------------------------------------- coverage

def coverage(ws: Workspace, suite_dir: Path) -> dict:
    ws.progress("coverage", step="running suite under coverage")
    out = ws.work / "coverage"
    out.mkdir(parents=True, exist_ok=True)
    files = sorted({t.file for t in ws.targets})
    include = ",".join(str((ws.src / f).resolve()) for f in files)
    env = suite_env(ws.src)
    env["COVERAGE_FILE"] = str(out / ".coverage")
    subprocess.run([str(ws.python), "-m", "coverage", "run", "--branch", f"--include={include}",
                    "-m", "pytest", "-q", "-p", "no:cacheprovider", str(suite_dir)],
                   cwd=suite_dir, env=env, capture_output=True, text=True, timeout=900)
    subprocess.run([str(ws.python), "-m", "coverage", "json", "-o", str(out / "cov.json")],
                   cwd=suite_dir, env=env, capture_output=True, text=True)
    data = json.loads((out / "cov.json").read_text()) if (out / "cov.json").exists() else {"files": {}}
    by_path = {str(Path(k).resolve()): v for k, v in data["files"].items()}

    line_cov = line_tot = br_cov = br_tot = 0
    per_file, per_target = {}, []
    for f in files:
        d = by_path.get(str((ws.src / f).resolve()), {"executed_lines": [], "missing_lines": [],
                                                      "executed_branches": [], "missing_branches": []})
        ranges = [body_lines(ws.src, t) for t in ws.targets if t.file == f]
        inr = lambda l: any(a <= l <= b for a, b in ranges)
        ex = sorted(l for l in d["executed_lines"] if inr(l))
        mi = sorted(l for l in d["missing_lines"] if inr(l))
        exb = [b for b in d.get("executed_branches", []) if inr(b[0])]
        mib = [b for b in d.get("missing_branches", []) if inr(b[0])]
        partial = sorted({b[0] for b in mib} & set(ex))
        line_cov += len(ex); line_tot += len(ex) + len(mi)
        br_cov += len(exb); br_tot += len(exb) + len(mib)
        per_file[f] = {"covered": ex, "missing": mi, "partial": partial, "ranges": ranges,
                       "missing_branches": mib}
        for t in ws.targets:
            if t.file != f:
                continue
            a, b = body_lines(ws.src, t)
            te, tm = [l for l in ex if a <= l <= b], [l for l in mi if a <= l <= b]
            per_target.append({"target": t.qualname, "covered": len(te), "total": len(te) + len(tm)})
    pct = lambda a, b: round(100 * a / b, 1) if b else None
    return {"line": {"covered": line_cov, "total": line_tot, "pct": pct(line_cov, line_tot)},
            "branch": {"covered": br_cov, "total": br_tot, "pct": pct(br_cov, br_tot)},
            "per_target": per_target, "per_file": per_file}


# ---------------------------------------------------------------- mutmut

MUTMUT_KILLED = {"killed", "timeout", "caught by type check", "segfault"}


def mutmut_patterns(t: Target) -> str:
    module = t.file[:-3].replace("/", ".")
    module = module.replace(".__init__", "") if module.endswith(".__init__") else module
    if "." in t.qualname:
        cls, name = t.qualname.split(".", 1)
        mangled = f"xǁ{cls}ǁ{name}"
    else:
        mangled = f"x_{t.qualname}"
    return f"{module}.{mangled}__mutmut_*"


# mutmut first runs the suite on its own rewritten copy of the code (every function goes through a
# "trampoline"). A test can pass on the real code and still fail there (2026-11-26, youtube-dl-15: a
# Hypothesis test of js_to_json failed on '00' only inside mutmut), and then mutmut refuses to test any
# mutant. Such tests are set aside for mutmut only (named in the result), and mutmut is run again.
_MUTMUT_CLEAN_FAILED = ("failed to collect stats. runner returned", "Failed to run clean test")
_MUTMUT_MAX_SET_ASIDE = 10


def _mutmut_failing_tests(output: str) -> list[str]:
    if not any(s in output for s in _MUTMUT_CLEAN_FAILED):
        return []
    return sorted({m.group(1) for m in re.finditer(r"^(?:FAILED|ERROR) (tests/\S+?::\S+)", output, re.M)})


def _mutmut_cfg(ws: Workspace, files: list[str], set_aside: list[str]) -> str:
    # mutmut runs pytest several times in one process; code that keeps a handle on the captured
    # stderr from an earlier session (tqdm bars) then writes to a closed file. No capture avoids it.
    args = ["-s"] + [a for t in set_aside for a in ("--deselect", t)]
    cfg = ["[mutmut]", "source_paths=" + "\n    ".join(ws.packages),
           "only_mutate=" + "\n    ".join(files), "pytest_add_cli_args_test_selection=tests/",
           "pytest_add_cli_args=" + "\n    ".join(args)]
    return "\n".join(cfg) + "\n"


def run_mutmut(ws: Workspace, suite_dir: Path, mutmut_bin: Path) -> dict:
    d = ws.work / "mutmut"
    files = sorted({t.file for t in ws.targets})
    patterns = [mutmut_patterns(t) for t in ws.targets]
    env = suite_env(d)
    env["PYTHONPATH"] = str(COMPAT)          # mutmut puts mutants/ first on sys.path itself
    ws.progress("mutmut", step="generating and running mutants", patterns=len(patterns))
    t0 = time.time()
    set_aside: list[str] = []
    logs = []
    while True:
        _copy_tree(ws, d, suite_dir)                 # fresh copy: no mutants/ or stats left from a failed try
        (d / "setup.cfg").write_text(_mutmut_cfg(ws, files, set_aside))
        run = subprocess.run([str(mutmut_bin), "run", *patterns], cwd=d, env=env, capture_output=True,
                             text=True, timeout=7200)
        logs.append(run.stdout + run.stderr)
        new = [t for t in _mutmut_failing_tests(logs[-1]) if t not in set_aside]
        if run.returncode == 0 or not new or len(set_aside) + len(new) > _MUTMUT_MAX_SET_ASIDE:
            break
        set_aside += new
        ws.progress("mutmut", step="tests fail only on mutmut's copy; setting them aside and retrying",
                    tests=",".join(new))
    (d / "run.log").write_text("\n\n======== next try ========\n\n".join(logs))
    res = subprocess.run([str(mutmut_bin), "results", "--all", "true"], cwd=d, env=env,
                         capture_output=True, text=True)
    mutants = []
    for line in res.stdout.splitlines():
        m = re.match(r"\s*(\S+__mutmut_\d+): (.+)$", line)
        if m and any(fnmatch.fnmatchcase(m.group(1), p) for p in patterns):
            mutants.append({"id": m.group(1), "status": m.group(2).strip()})
    for mu in mutants:
        mu["function"] = _mutmut_function(mu["id"])
        mu["killed"] = mu["status"] in MUTMUT_KILLED
        if not mu["killed"] or len(mutants) <= 400:           # diffs: always for survivors
            s = subprocess.run([str(mutmut_bin), "show", mu["id"]], cwd=d, env=env, capture_output=True, text=True)
            mu["diff"] = "\n".join(s.stdout.splitlines()[1:]).strip()
    counted = [m for m in mutants if m["status"] not in ("skipped", "not checked")]
    killed = sum(m["killed"] for m in counted)
    summary = _count(mutants)
    ws.progress("mutmut", step="done", mutants=len(mutants), killed=killed, seconds=round(time.time() - t0))
    return {"total": len(counted), "killed": killed, "survived": len(counted) - killed,
            "score": round(100 * killed / len(counted), 1) if counted else None,
            "by_status": summary, "seconds": round(time.time() - t0, 1), "mutants": mutants,
            "returncode": run.returncode, "set_aside_tests": set_aside}


def _mutmut_function(mid: str) -> str:
    name = mid.partition("__mutmut_")[0].rsplit(".", 1)[-1]
    if "ǁ" in name:
        _, cls, fn = name.split("ǁ")
        return f"{cls}.{fn}"
    return name[2:]


def _count(mutants: list[dict]) -> dict:
    out: dict[str, int] = {}
    for m in mutants:
        out[m["status"]] = out.get(m["status"], 0) + 1
    return out


# ---------------------------------------------------------------- Cosmic Ray

_CR_SKIP = '''
import json, sys
from cosmic_ray.work_db import use_db, WorkDB
from cosmic_ray.work_item import WorkResult, WorkerOutcome
ranges = json.loads(sys.argv[2])          # {file: [[a, b], ...]}
with use_db(sys.argv[1], WorkDB.Mode.open) as db:
    items = list(db.pending_work_items)
    def keep(w):
        return all(any(a <= m.start_pos[0] <= b for a, b in ranges.get(str(m.module_path), [])) for m in w.mutations)
    skip = [w.job_id for w in items if not keep(w)]
    db.set_multiple_results(skip, WorkResult(worker_outcome=WorkerOutcome.SKIPPED))
    print(len(items) - len(skip))
'''


def run_cosmic_ray(ws: Workspace, suite_dir: Path, bin_dir: Path, baseline_seconds: float) -> dict:
    d = ws.work / "cosmic-ray"
    _copy_tree(ws, d, suite_dir)
    files = sorted({t.file for t in ws.targets})
    ranges = {f: [[t.lineno, t.end_lineno] for t in ws.targets if t.file == f] for f in files}
    env = suite_env(d)
    timeout = round(max(30.0, baseline_seconds * 10 + 10), 1)
    cfg = (f'[cosmic-ray]\nmodule-path = {json.dumps(files)}\ntimeout = {timeout}\nexcluded-modules = []\n'
           f'test-command = "{bin_dir / "python"} -m pytest -x -q -p no:cacheprovider tests"\n'
           '[cosmic-ray.distributor]\nname = "local"\n')
    (d / "cr.toml").write_text(cfg)
    (d / "skip.py").write_text(_CR_SKIP)
    t0 = time.time()
    ws.progress("cosmic_ray", step="init")
    subprocess.run([str(bin_dir / "cosmic-ray"), "init", "cr.toml", "s.sqlite"], cwd=d, env=env,
                   capture_output=True, text=True, check=True, timeout=1800)
    kept = subprocess.run([str(bin_dir / "python"), "skip.py", "s.sqlite", json.dumps(ranges)], cwd=d, env=env,
                          capture_output=True, text=True, check=True).stdout.strip()
    ws.progress("cosmic_ray", step="running mutants", mutants=kept)
    ex = subprocess.run([str(bin_dir / "cosmic-ray"), "exec", "cr.toml", "s.sqlite"], cwd=d, env=env,
                        capture_output=True, text=True, timeout=14400)
    (d / "exec.log").write_text(ex.stdout + ex.stderr)
    dump = subprocess.run([str(bin_dir / "cosmic-ray"), "dump", "s.sqlite"], cwd=d, env=env,
                          capture_output=True, text=True)
    mutants = []
    for line in dump.stdout.splitlines():
        item, result = json.loads(line)
        if result is None or result.get("worker_outcome") == "skipped":
            continue
        m = item["mutations"][0]
        status = result.get("test_outcome") or result.get("worker_outcome")
        mutants.append({
            "id": f"{m['module_path']}:{m['start_pos'][0]}:{m['start_pos'][1]}:{m['operator_name']}:{m['occurrence']}",
            "function": m.get("definition_name"), "line": m["start_pos"][0], "operator": m["operator_name"],
            "status": status, "killed": status == "killed", "diff": (result.get("diff") or "").strip()})
    counted = [m for m in mutants if m["status"] in ("killed", "survived")]
    killed = sum(m["killed"] for m in counted)
    ws.progress("cosmic_ray", step="done", mutants=len(mutants), killed=killed, seconds=round(time.time() - t0))
    return {"total": len(counted), "killed": killed, "survived": len(counted) - killed,
            "score": round(100 * killed / len(counted), 1) if counted else None,
            "by_status": _count(mutants), "seconds": round(time.time() - t0, 1), "mutants": mutants}


# ---------------------------------------------------------------- all together

def measure(ws: Workspace, suite_dir: Path, tools=("mutmut", "cosmic-ray")) -> dict:
    bin_dir = ws.python.parent
    t0 = time.time()
    base = run_suite(ws.python, ws.src, suite_dir)
    result = {"key": ws.key, "tests": {"passed": base["passed"], "failed": base["failed"] + base["errors"]},
              "targets": [f"{t.file}:{t.qualname}" for t in ws.targets]}
    result["real_bug"] = real_bug(ws, suite_dir)
    result["coverage"] = coverage(ws, suite_dir)
    baseline_s = time.time() - t0
    if "mutmut" in tools:
        result["mutmut"] = run_mutmut(ws, suite_dir, bin_dir / "mutmut")
    if "cosmic-ray" in tools:
        result["cosmic_ray"] = run_cosmic_ray(ws, suite_dir, bin_dir, baseline_s)
    result["seconds"] = round(time.time() - t0, 1)
    return result
