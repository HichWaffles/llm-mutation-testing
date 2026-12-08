"""Runs started from the web interface: pasted code or a BugsInPy bug, baseline + strengthening rounds.

Everything a run produces is saved under results/web/<run id>/ so it can be reopened:
  run.json          input, settings, status
  events.jsonl      progress events (the page streams these)
  source/<file>     the code under test, for the coverage view
  round<N>/         test_*.py, meta.json (LLM side), measure.json (coverage, mutants, real bug)
Scratch (venv copies, mutants, sqlite) lives in ~/work/ltm/web/<run id>/.
"""
from __future__ import annotations

import ast
import functools
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
import traceback
import warnings
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pipeline"))

import llm                                     # noqa: E402
llm.PRIORITY = "high"          # website runs go ahead of the batch run on the shared GPU
import chunks                                  # noqa: E402
import project                                 # noqa: E402
import prompts                                 # noqa: E402
from bugsinpy import checkout, load_bug        # noqa: E402
from config import RESULTS, UV, WORK           # noqa: E402
from envs import env_python                    # noqa: E402
from generate import MAX_TARGET_LINES, generate_chunked, generate_suite   # noqa: E402
from measure import Workspace, measure         # noqa: E402
from runner import run_suite, suite_env        # noqa: E402
from strengthen import strengthen              # noqa: E402
from targets import Target, changed_fixed_lines, find_targets, load_targets  # noqa: E402
try:                                           # the agents as LangGraph graphs (pipeline/graph.py)
    import graph                               # noqa: E402
except ImportError:                            # langgraph not installed: the same steps, run in plain order
    graph = None

RUNS = RESULTS / "web"
SCRATCH = WORK / "web"
SNIPPET_PKG = "snippet"
PYTHONS = ["3.10", "3.11", "3.12", "3.13"]    # offered for pasted code (mutmut 3 needs >= 3.10)
PROMPT_LIMIT = 4500          # tokens of generation prompt; above this the 8k/min budget leaves too little answer
_queue: "queue.Queue[str]" = queue.Queue()
_lock = threading.Lock()


# ---------------------------------------------------------------- parsing pasted code

def functions_in(code: str) -> list[dict]:
    """Module-level functions and methods of module-level classes, with their line spans."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SyntaxWarning)
        tree = ast.parse(code)
    out = []
    for node in tree.body:
        subs = [(node.name, node)] if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) else \
            [(f"{node.name}.{s.name}", s) for s in node.body if isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef))] \
            if isinstance(node, ast.ClassDef) else []
        for qual, n in subs:
            start = min([n.lineno] + [d.lineno for d in n.decorator_list])
            out.append({"qualname": qual, "lineno": start, "end_lineno": n.end_lineno,
                        "lines": n.end_lineno - start + 1})
    return out


def module_name(name: str) -> str:
    name = re.sub(r"\W+", "_", name.strip().removesuffix(".py")).strip("_").lower() or "module"
    return ("m_" + name) if name[0].isdigit() else name


# ---------------------------------------------------------------- run records

def run_dir(run_id: str) -> Path:
    if not re.fullmatch(r"[\w.-]+", run_id):
        raise ValueError("bad run id")
    return RUNS / run_id


def load_run(run_id: str) -> dict:
    return json.loads((run_dir(run_id) / "run.json").read_text())


def _save_run(run: dict) -> None:
    d = run_dir(run["id"])
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / "run.json.tmp"
    tmp.write_text(json.dumps(run, indent=2))
    tmp.replace(d / "run.json")


def _event(run_id: str, kind: str, **data) -> None:
    rec = {"t": round(time.time(), 1), "kind": kind, **data}
    with _lock, open(run_dir(run_id) / "events.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")


def create_run(spec: dict) -> dict:
    """Validate the input and queue the run. spec: mode=code|bug, rounds, until_no_gain, tools, ..."""
    rounds = max(0, min(int(spec.get("rounds", 2)), 6))
    tools = [t for t in spec.get("tools", ["mutmut", "cosmic-ray"]) if t in ("mutmut", "cosmic-ray")]
    if not tools:
        raise ValueError("pick at least one mutation tool")
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    run = {"created": time.time(), "rounds": rounds, "until_no_gain": bool(spec.get("until_no_gain")),
           "max_rounds": 6, "tools": tools, "status": "queued", "model": llm.MODEL, "completed_rounds": []}

    if spec.get("mode") == "bug":
        key = spec["bug"]
        proj, bug_id = key.rsplit("-", 1)          # not "project": that name is the module used below
        rows = json.loads((RESULTS / "repro" / "repro.json").read_text())
        row = next((r for r in rows if r["project"] == proj and str(r["bug"]) == bug_id), None)
        if not row or row["status"] != "reproduced":
            raise ValueError(f"{key} is not a reproduced bug")
        run.update({"id": f"{stamp}-{key}", "mode": "bug", "bug": key, "name": key, "python": row["python"]})
    elif spec.get("mode") == "project":
        source = (spec.get("source") or "").strip()
        if not source:
            raise ValueError("enter a folder path or a Git URL")
        if not project.is_url(source) and not Path(source).expanduser().is_dir():
            raise ValueError(f"{source} is not a folder on the machine running the pipeline, nor a Git URL")
        sub = (spec.get("subdir") or "").strip().strip("/")
        python = spec.get("python") or "auto"
        if python not in PYTHONS + ["auto"]:
            raise ValueError(f"Python {python} is not offered; choose auto or one of {', '.join(PYTHONS)}")
        base = project.slug(source).rsplit("-", 1)[0]
        name = module_name(f"{base}-{sub.split('/')[-1]}" if sub else base)
        run.update({"id": f"{stamp}-{name}", "mode": "project", "name": name, "source": source, "subdir": sub,
                    "python": python})
    else:
        code = spec.get("code", "")
        if not code.strip():
            raise ValueError("paste some code")
        funcs = {f["qualname"]: f for f in functions_in(code)}
        chosen = [q for q in spec.get("targets", []) if q in funcs]
        if not chosen:
            raise ValueError("choose at least one function")
        if sum(funcs[q]["lines"] for q in chosen) > MAX_TARGET_LINES * 2:
            raise ValueError(f"the chosen functions are {sum(funcs[q]['lines'] for q in chosen)} lines; "
                             f"keep it under {MAX_TARGET_LINES * 2} (Groq free tier: 8k tokens/min)")
        python = spec.get("python") or "3.12"
        if python not in PYTHONS:
            raise ValueError(f"Python {python} is not offered; choose one of {', '.join(PYTHONS)}")
        mod = module_name(spec.get("name") or "module")
        run.update({"id": f"{stamp}-{mod}", "mode": "code", "name": mod, "python": python,
                    "module": f"{SNIPPET_PKG}.{mod}", "file": f"{SNIPPET_PKG}/{mod}.py", "code": code,
                    "targets": [{"qualname": q, "lineno": funcs[q]["lineno"], "end_lineno": funcs[q]["end_lineno"]}
                                for q in chosen]})
    _save_run(run)
    (run_dir(run["id"]) / "events.jsonl").touch()
    _event(run["id"], "queued", position=_queue.qsize() + 1)
    _queue.put(run["id"])
    return run


# ---------------------------------------------------------------- the worker

def worker() -> None:
    """One run at a time: they all share the same Groq budget anyway."""
    while True:
        run_id = _queue.get()
        try:
            _execute(run_id)
        except Exception as e:                       # noqa: BLE001 - the run records whatever went wrong
            run = load_run(run_id)
            run.update({"status": "failed", "error": f"{type(e).__name__}: {e}", "finished": time.time()})
            _save_run(run)
            _event(run_id, "failed", error=run["error"], trace=traceback.format_exc()[-2000:])
        finally:
            llm.listener.fn = None


def start_worker() -> None:
    # Runs that were in flight when the server stopped are marked, not resumed silently.
    for p in RUNS.glob("*/run.json") if RUNS.exists() else []:
        run = json.loads(p.read_text())
        if run["status"] in ("queued", "running"):
            run.update({"status": "interrupted", "error": "the server stopped during this run"})
            _save_run(run)
    threading.Thread(target=worker, daemon=True, name="runs").start()


# Import name -> pip package, where they differ. Anything not listed is installed under its import name.
PIP_NAMES = {
    "sklearn": "scikit-learn", "cv2": "opencv-python-headless", "PIL": "pillow", "yaml": "pyyaml",
    "bs4": "beautifulsoup4", "dateutil": "python-dateutil", "attr": "attrs", "dotenv": "python-dotenv",
    "Crypto": "pycryptodome", "jwt": "pyjwt", "magic": "python-magic", "docx": "python-docx",
    "pptx": "python-pptx", "serial": "pyserial", "usb": "pyusb", "OpenSSL": "pyopenssl", "google": "protobuf",
    "skimage": "scikit-image", "Levenshtein": "python-Levenshtein", "multipart": "python-multipart",
}


def third_party_imports(code: str) -> list[str]:
    """Top-level modules the code imports that are not in the standard library."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SyntaxWarning)
        tree = ast.parse(code)
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            names |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.level == 0 and n.module:
            names.add(n.module.split(".")[0])
    return sorted(names - set(sys.stdlib_module_names) - {SNIPPET_PKG, "__future__"})


def _install_imports(python: Path, code: str, say=lambda *a, **k: None) -> list[str]:
    """Install whatever the pasted code imports and the test env lacks. Returns the pip names installed."""
    wanted = third_party_imports(code)
    if not wanted:
        return []
    check = "import importlib.util,sys\nfor m in sys.argv[1:]:\n    print(m) if importlib.util.find_spec(m) is None else None"
    missing = subprocess.run([str(python), "-c", check, *wanted], capture_output=True, text=True).stdout.split()
    if not missing:
        return []
    pips = [PIP_NAMES.get(m, m) for m in missing]
    say("stage", stage="prepare", detail=f"installing what the code imports: {', '.join(pips)}")
    p = subprocess.run([str(UV), "pip", "install", "--quiet", "--python", str(python), *pips],
                       capture_output=True, text=True, timeout=1800)
    if p.returncode != 0:
        raise RuntimeError(f"could not install {', '.join(pips)}:\n{(p.stderr or p.stdout)[-1500:]}")
    return pips


# ---------------------------------------------------------------- a whole project (folder or Git URL)

PROJECTS = WORK / "projects"           # clones of Git URLs
ASYNC_NOTE = ("\nIf the function is `async`, write `async def test_...` tests (pytest-asyncio runs them). "
              "Build Discord objects (context, message, member, channel, bot) with unittest.mock.MagicMock / AsyncMock "
              "and assert on what the function returns or sends; never connect to Discord or the network.\n")
# The verifier agent's extra instructions for project runs (2026-12-04): how to really call a discord.py command.
DISCORD_HINTS = """- A method under `@commands.command` (discord.py) is a Command object, not a plain method. Build the cog \
yourself (`cog = MyCog(MagicMock())`) and call the function inside the command: \
`await MyCog.my_command.callback(cog, ctx, ...)`.
- Make `ctx = MagicMock()` with `ctx.send = AsyncMock()`, then check what was sent with `ctx.send.await_args`.
- Replace what the command awaits from discord (converters such as `clean_content(...).convert`, helpers from \
other modules) with `unittest.mock.patch("<module under test>.<name>", ...)` and `AsyncMock(return_value=...)`.
"""


def scan_project(source: str, subdir: str = "") -> dict:
    """What a project run would test, before starting it: counts, the functions, fix commits, Python."""
    folder = project.fetch(source, PROJECTS)
    loc = project.locate(folder, subdir)
    root = Path(loc["root"])
    targets, skipped = project.scan(root, loc["scope"])
    sizes = [t.end_lineno - t.lineno + 1 for t in targets]
    parts = chunks.plan(root, targets, MAX_TARGET_LINES) if targets else []
    fixes = project.fix_commits(root, loc["sha"], loc["scope"], labels=project.load_labels(source, root)) if loc["sha"] else []
    return {**loc, "python": project.python_version(root), "files": len({t.file for t in targets}),
            "functions": len(targets), "lines": sum(sizes), "long_functions": sum(s > chunks.CHUNK_LINES + chunks.MIN_PART for s in sizes),
            "requests_round0": len(parts), "fix_commits": len(fixes), "skipped_files": skipped,
            "dependencies": [Path(a).name for a in project.dependency_args(root) if a != "-r"],
            "list": [{"file": t.file, "qualname": t.qualname, "lines": t.end_lineno - t.lineno + 1} for t in targets[:400]]}


def _project_env(run: dict, src: Path, say) -> Path:
    """The project's own venv: our base packages + its dependencies + pytest-asyncio. Reinstalled when its
    dependency files change."""
    python = env_python(f"proj-{project.slug(run['source'])}", run["python"])
    marker = python.parent.parent / ".project-deps"
    key = project.deps_key(src) + ":pytest-asyncio"
    if not marker.exists() or marker.read_text() != key:
        say("stage", stage="prepare", detail="installing the project's dependencies")
        args = project.dependency_args(src)
        p = subprocess.run([str(UV), "pip", "install", "--quiet", "--python", str(python), "pytest-asyncio", *args],
                           capture_output=True, text=True, timeout=3600)
        if p.returncode != 0:
            raise RuntimeError("could not install the project's dependencies:\n" + (p.stderr or p.stdout)[-1500:])
        marker.write_text(key)
    return python


def _project_workspace(run: dict, scratch: Path, say) -> tuple[Path, list[Target], Path]:
    folder = project.fetch(run["source"], PROJECTS, say)
    loc = project.locate(folder, run.get("subdir", ""))
    run.update(loc)
    # Settings the project insists on at import time (e.g. a bot token); fake values from its labels file.
    # The pytest, mutmut and Cosmic Ray subprocesses inherit them through os.environ.
    labels = project.load_labels(run["source"], Path(loc["root"])) or {}
    for k, v in labels.get("env", {}).items():
        os.environ.setdefault(k, v)
    run["env_set"] = sorted(labels.get("env", {}))
    say("stage", stage="prepare", detail=f"copying commit {(loc['sha'] or 'working folder')[:10]}")
    src = project.snapshot(Path(loc["root"]), loc["sha"], scratch / "src")
    targets, skipped = project.scan(src, loc["scope"])
    run["skipped_files"] = skipped
    if run["python"] == "auto":
        run["python"] = project.python_version(src)
    python = _project_env(run, src, say)
    # A module that can't even be imported (needs a token, a database...) can't be tested: left out, with why.
    failures = {}
    for mod in sorted({t.module for t in targets}):
        p = subprocess.run([str(python), "-c", f"import {mod}"], cwd=src, env=suite_env(src), capture_output=True,
                           text=True, timeout=120)
        if p.returncode != 0:
            failures[mod] = (p.stderr or p.stdout).strip().splitlines()[-1:][0][:300] if (p.stderr or p.stdout).strip() else "import failed"
    run["import_failures"] = failures
    targets = [t for t in targets if t.module not in failures]
    say("stage", stage="prepare", detail=f"{len(targets)} functions in {len({t.file for t in targets})} files to test"
        + (f"; {len(failures)} modules don't import and are left out" if failures else ""))
    return src, targets, python


def _workspace(run: dict, say=lambda *a, **k: None) -> tuple[Path, Path | None, list[Target], Path]:
    """(src root, buggy root or None, targets, python) for a run, preparing files as needed."""
    scratch = SCRATCH / run["id"]
    out = run_dir(run["id"])
    if run["mode"] == "project":
        src, targets, python = _project_workspace(run, scratch, say)
        buggy = None
    elif run["mode"] == "bug":
        proj, bug_id = run["bug"].rsplit("-", 1)
        bug = load_bug(proj, int(bug_id))
        for version in ("fixed", "buggy"):
            if not (bug.dir / version).exists():
                checkout(bug, version)
        tfile = RESULTS / "suites" / run["bug"] / "targets.json"
        targets = load_targets(tfile) if tfile.exists() else find_targets(bug)
        src, buggy = bug.dir / "fixed", bug.dir / "buggy"
        python = env_python(proj, run["python"])
    else:
        src, buggy = scratch / "src", None
        (src / SNIPPET_PKG).mkdir(parents=True, exist_ok=True)
        (src / SNIPPET_PKG / "__init__.py").write_text("")
        (src / run["file"]).write_text(run["code"])
        targets = [Target(run["file"], run["module"], t["qualname"], t["lineno"], t["end_lineno"])
                   for t in run["targets"]]
        python = env_python("web", run["python"])
        run["installed"] = _install_imports(python, run["code"], say)
    # The source the page shades: only the files holding targets.
    for f in sorted({t.file for t in targets}):
        dest = out / "source" / f
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / f, dest)
    run["target_list"] = [asdict(t) for t in targets]
    return src, buggy, targets, python


def _execute(run_id: str) -> None:
    run = load_run(run_id)
    run.update({"status": "running", "started": time.time()})
    _save_run(run)
    say = lambda kind, **d: _event(run_id, kind, **d)
    llm.listener.fn = lambda kind, **d: say(kind, **d)

    say("stage", stage="prepare", detail="setting up the code and a Python environment")
    src, buggy, targets, python = _workspace(run, say)
    _save_run(run)
    if not targets:
        raise RuntimeError("no target function found")
    if run["mode"] == "code":
        p = subprocess.run([str(python), "-c", f"import {run['module']}"], env=suite_env(src),
                           capture_output=True, text=True, timeout=60)
        if p.returncode != 0:
            raise RuntimeError("the pasted code does not import:\n" + (p.stderr or p.stdout)[-1500:])

    is_project = run["mode"] == "project"
    if is_project:
        context = ""                                 # every request carries its own part's code instead
    else:
        context = prompts.context_for(src, targets, python=run["python"])
        est = llm.estimate_tokens([{"content": prompts.SYSTEM}, {"content": prompts.generate_prompt(context, targets)}])
        if est > PROMPT_LIMIT:
            raise RuntimeError(f"the prompt would be ~{est} tokens; the free tier's 8k tokens/min leaves too little "
                               "for the answer. Choose fewer or shorter functions.")
    tools = tuple(run["tools"])
    suites = SCRATCH / run_id / "suites"
    out = run_dir(run_id)

    per_round_history: dict[int, dict] = {}

    def measure_round(r: int) -> dict:
        say("stage", stage="measure", round=r, detail="coverage, real bug and mutation testing")
        ws = Workspace(key=run_id, src=src, buggy=buggy, targets=targets, python=python,
                       work=SCRATCH / run_id / "runs" / f"round{r}",
                       progress=lambda ev, **d: say("progress", round=r, tool=ev, **d))
        m = measure(ws, suites / f"round{r}", tools)
        (out / f"round{r}" / "measure.json").write_text(json.dumps(m, indent=2))
        # A project's real bugs are checked after every round, like a BugsInPy bug, so the gain shows round by round.
        if is_project and run.get("sha"):
            per_round_history[r] = _check_history(run, src, targets, python, suites / f"round{r}", say, rnd=r)
        run["completed_rounds"].append(r)
        _save_run(run)
        say("round_done", round=r, line=m["coverage"]["line"]["pct"], branch=m["coverage"]["branch"]["pct"],
            mutmut=(m.get("mutmut") or {}).get("score"), cosmic_ray=(m.get("cosmic_ray") or {}).get("score"),
            caught=(m.get("real_bug") or {}).get("caught"),
            history_caught=(per_round_history.get(r) or {}).get("caught"))
        return m

    plan = {"parts": None, "part_context": None}
    # Dashboard runs add the checker + verifier agents to each suite (one function per request in project runs).
    # Pasted code may itself be wrong: the judge agent sorts failing tests into wrong tests and possible bugs.
    suite_fn = functools.partial(graph.generate_suite_graph, verify_tests=True,
                                 hints=DISCORD_HINTS if is_project else "",
                                 judge_bugs=run["mode"] == "code") if graph else generate_suite

    def write_round0() -> None:
        """Agents writer + repairer: the baseline suite (round 0)."""
        meta = {"round": 0, "model": llm.MODEL, "targets": [f"{t.module}:{t.qualname}" for t in targets]}
        r0 = out / "round0"
        r0.mkdir(parents=True, exist_ok=True)
        if is_project:
            # Every function is its own request (long ones in parts): a whole folder never fits one request.
            say("stage", stage="generate", round=0, detail=f"the model writes tests for {len(targets)} functions, one request each")
            generate_chunked(src, targets, python, run["python"], suites / "round0", meta,
                             progress=lambda ev, **d: say("progress", round=0, tool=ev, **d), note=ASYNC_NOTE,
                             suite_fn=suite_fn)
            log = meta.pop("_log", [])
            plan["parts"] = chunks.parts_from_json(meta["chunks"])
            plan["part_context"] = lambda p, budget: chunks.context(src, p, targets, budget, python=run["python"]) + ASYNC_NOTE
            code = True if meta.get("status") == "ok" else None
        else:
            say("stage", stage="generate", round=0, detail="the LLM writes the baseline suite")
            code, log = suite_fn(context, targets, python, src, suites / "round0", meta,
                                 progress=lambda ev, **d: say("progress", round=0, tool=ev, **d))
        (r0 / "meta.json").write_text(json.dumps(meta, indent=2))
        (r0 / "conversation.json").write_text(json.dumps(log, indent=2, ensure_ascii=False))
        if meta.get("possible_bugs"):
            say("possible_bugs", round=0, count=len(meta["possible_bugs"]),
                tests=[b["test"] for b in meta["possible_bugs"]])
        if code is None or meta.get("status") != "ok":
            raise RuntimeError(f"baseline generation ended with status {meta.get('status')}")
        for f in (suites / "round0").glob("test_*.py"):
            shutil.copy2(f, r0 / f.name)

    def hunt(r: int, last: dict) -> dict:
        """Agent mutant hunter: round r = round r-1 + tests aimed at its surviving mutants."""
        say("stage", stage="strengthen", round=r, detail="surviving mutants go back to the LLM")
        meta = strengthen(context=context, measure=last, prev_suite=suites / f"round{r-1}",
                          next_suite=suites / f"round{r}", python=python, src=src, next_round=r,
                          progress=lambda ev, **d: say("progress", round=r, tool=ev, **d),
                          parts=plan["parts"], part_context=plan["part_context"])
        d = out / f"round{r}"
        d.mkdir(parents=True, exist_ok=True)
        for f in (suites / f"round{r}").glob("test_*.py"):
            shutil.copy2(f, d / f.name)
        (d / "conversation.json").write_text(json.dumps(meta.pop("_log", []), indent=2, ensure_ascii=False))
        (d / "meta.json").write_text(json.dumps(meta, indent=2))
        if meta["status"] == "no_survivors":
            shutil.rmtree(d)
        return meta

    def check_bugs() -> None:
        """Tool bug checker: the project's own bug fixes, checked after each round; history.json sums them up."""
        if is_project and per_round_history:
            hist = merge_history(run_id, per_round_history)
            say("history_done", caught=hist["caught"], checked=hist["checked"],
                skipped=len(hist["fixes"]) - hist["checked"], by_round=[b["caught"] for b in hist["by_round"]])

    if graph:
        run["graph"] = "langgraph"
        graph.run_graph(write_round0=write_round0, measure=measure_round, hunt=hunt, check_bugs=check_bugs,
                        killed=_killed, rounds=run["rounds"], max_rounds=run["max_rounds"],
                        until_no_gain=run["until_no_gain"], say=say)
    else:                                        # same steps, same order, without LangGraph
        write_round0()
        history = [measure_round(0)]
        limit = run["max_rounds"] if run["until_no_gain"] else run["rounds"]
        for r in range(1, limit + 1):
            if hunt(r, history[-1])["status"] == "no_survivors":
                say("stage", stage="stop", round=r, detail="no surviving mutants left")
                break
            history.append(measure_round(r))
            if r >= run["rounds"] and run["until_no_gain"] and not (_killed(history[-1]) - _killed(history[-2])):
                say("stage", stage="stop", round=r, detail="this round killed no new mutant")
                break
        check_bugs()

    run.update({"status": "done", "finished": time.time()})
    _save_run(run)
    say("done")


def _check_history(run: dict, src: Path, targets: list[Target], python: Path, suite: Path, say,
                   rnd: int | None = None) -> dict:
    """Real bugs from the project's own past (agreed 2026-12-02): each fix commit is reverted onto HEAD;
    caught = the suite passes on HEAD and fails with the fix reverted. Saved as round<rnd>/history.json
    (history.json when rnd is None)."""
    root = Path(run["root"])
    labels = project.load_labels(run["source"], root)
    fixes = project.fix_commits(root, run["sha"], run["scope"], labels=labels)
    say("stage", stage="history", round=rnd,
        detail=f"checking the {'final suite' if rnd is None else f'round {rnd} suite'} against {len(fixes)} bug fixes from the history"
        + (" (labelled by hand)" if labels else " (commits whose message says fix)"))
    head = run_suite(python, src, suite)
    rows = []
    for i, f in enumerate(fixes, 1):
        dest = SCRATCH / run["id"] / "history" / f"{f['short']}-r{rnd}"
        ok, why = project.revert_onto(root, src, f, dest)
        row = {k: f[k] for k in ("sha", "short", "date", "subject", "files", "why", "how") if k in f}
        if not ok:
            rows.append({**row, "status": "skipped", "reason": why})
            continue
        lines = project.touched_targets(src, dest, f["files"], targets)
        functions = sorted(set(project.functions_at(targets, lines))
                           | set(project.functions_via_constants(src, project.changed_lines(src, dest, f["files"]), targets)))
        if not functions:
            rows.append({**row, "status": "skipped", "reason": "the fix touches none of the tested functions"})
            shutil.rmtree(dest, ignore_errors=True)
            continue
        res = run_suite(python, dest, suite)
        caught = head["exit"] == 0 and (res["failed"] + res["errors"] > 0 or res["exit"] not in (0,))
        rows.append({**row, "status": "caught" if caught else "missed", "functions": functions,
                     "lines": lines, "failing_tests": res["failing"][:30], "output_tail": res["output"][-3000:]})
        shutil.rmtree(dest, ignore_errors=True)
        say("progress", round=rnd, tool="history", step=f"{i} of {len(fixes)}", commit=f["short"], status=rows[-1]["status"])
    m = re.match(r"https://github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?/?$", run["source"])
    hist = {"sha": run["sha"], "head_passed": head["passed"], "head_failed": head["failed"] + head["errors"],
            "commit_url": f"https://github.com/{m.group(1)}/commit/" if m else None, "fixes": rows,
            "labelled": (labels or {}).get("labelled"),
            "caught": sum(r["status"] == "caught" for r in rows), "checked": sum(r["status"] in ("caught", "missed") for r in rows)}
    if rnd is not None:
        hist["round"] = rnd
    dest = run_dir(run["id"]) / (f"round{rnd}" if rnd is not None else "") / "history.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(hist, indent=2))
    if rnd is None:
        say("history_done", caught=hist["caught"], checked=hist["checked"], skipped=len(rows) - hist["checked"])
    return hist


def merge_history(run_id: str, per_round: dict[int, dict]) -> dict:
    """history.json = the last round's check, plus the count caught after each round and, per fix, the first
    round whose suite caught it."""
    last = per_round[max(per_round)]
    first: dict[str, int] = {}
    for r in sorted(per_round):
        for f in per_round[r]["fixes"]:
            if f["status"] == "caught":
                first.setdefault(f["sha"], r)
    hist = {**last, "fixes": [dict(f) for f in last["fixes"]],
            "by_round": [{"round": r, "caught": h["caught"], "checked": h["checked"],
                          "caught_shorts": [f["short"] for f in h["fixes"] if f["status"] == "caught"]}
                         for r, h in sorted(per_round.items())]}
    hist.pop("round", None)
    for f in hist["fixes"]:
        if f["sha"] in first:
            f["first_caught_round"] = first[f["sha"]]
    (run_dir(run_id) / "history.json").write_text(json.dumps(hist, indent=2))
    return hist


def _killed(m: dict) -> set[str]:
    return {f"{tool}:{x['id']}" for tool in ("mutmut", "cosmic_ray")
            for x in (m.get(tool) or {}).get("mutants", []) if x.get("killed")}


# ---------------------------------------------------------------- reading runs back

def _round_files(d: Path) -> dict:
    r = {"tests": {f.name: f.read_text() for f in sorted(d.glob("test_*.py"))}}
    for name in ("meta", "measure"):
        p = d / f"{name}.json"
        r[name] = json.loads(p.read_text()) if p.exists() else None
    return r


def run_view(run_id: str) -> dict:
    """Everything the run page needs, in one document."""
    d = run_dir(run_id)
    run = load_run(run_id)
    run.pop("code", None)
    rounds = sorted((int(p.name[5:]), p) for p in d.glob("round*") if p.name[5:].isdigit())
    src = d / "source"
    hist = d / "history.json"
    return {"run": run, "rounds": [{"round": n, **_round_files(p)} for n, p in rounds],
            "sources": {f.relative_to(src).as_posix(): f.read_text(errors="replace")
                        for f in sorted(src.rglob("*.py"))} if src.exists() else {},
            "history": json.loads(hist.read_text()) if hist.exists() else None}


def pipeline_view(key: str) -> dict:
    """The batch pipeline's results for a BugsInPy bug, in the same shape as a web run."""
    base = RESULTS / "suites" / key
    if not re.fullmatch(r"[\w.-]+", key) or not (base / "round0" / "meta.json").exists():
        raise FileNotFoundError(key)
    targets = load_targets(base / "targets.json")
    project, bug_id = key.rsplit("-", 1)
    fixed = load_bug(project, int(bug_id)).dir / "fixed"
    rounds = sorted((int(p.name[5:]), p) for p in base.glob("round*") if p.name[5:].isdigit())
    meta0 = json.loads((base / "round0" / "meta.json").read_text())
    run = {"id": f"pipeline:{key}", "mode": "bug", "bug": key, "name": key, "source": "pipeline",
           "status": "done", "model": meta0.get("model"), "python": meta0.get("python"),
           "target_list": [asdict(t) for t in targets], "tools": ["mutmut", "cosmic-ray"]}
    sources = {}
    for f in sorted({t.file for t in targets}):
        if (fixed / f).exists():
            sources[f] = (fixed / f).read_text(errors="replace")
    bug = load_bug(project, int(bug_id))
    info = {"patch": bug.patch, "files": bug.patched_files, "github": bug.github_url,
            "buggy_commit": bug.buggy_commit, "fixed_commit": bug.fixed_commit,
            "fix_url": f"{bug.github_url}/commit/{bug.fixed_commit}", "test_files": bug.test_files,
            "run_test": bug.run_test,
            "fixed_lines": {f: sorted(ls) for f, ls in changed_fixed_lines(bug.patch).items()},
            "chunks": meta0.get("chunks")}
    return {"run": run, "rounds": [{"round": n, **_round_files(p)} for n, p in rounds
                                   if (p / "meta.json").exists()], "sources": sources, "bug": info}


def conversation(run_id: str, rnd: int) -> list[dict]:
    """Every request to the model in one round and its full reply, oldest first, in one shape for all rounds:
    {label, request: [messages], reply, temperature, finish_reason}. Round 0 of a long target has one log per part."""
    if run_id.startswith("pipeline:"):
        key = run_id.split(":", 1)[1]
        if not re.fullmatch(r"[\w.-]+", key):
            raise ValueError("bad id")
        d = RESULTS / "suites" / key / f"round{rnd}"
    else:
        d = run_dir(run_id) / f"round{rnd}"
    p = d / "conversation.json"
    if not p.exists():
        raise FileNotFoundError(p)
    raw = json.loads(p.read_text())
    out = []
    for e in raw:
        if "log" in e:                                   # chunked round 0: [{part, log: [...]}]
            out += [{**x, "label": f"part {e['part']} · {'write' if x.get('step', 0) == 0 else 'repair ' + str(x['step'])}"} for x in e["log"]]
        elif "batch" in e:                               # strengthening round
            out.append({**e, "label": f"request {e['batch']}" + (f" (part {e['part']})" if e.get("part") else "")
                        + f" · {e.get('kind', 'write')}"})
        else:                                            # round 0
            out.append({**e, "label": "write" if e.get("step", 0) == 0 else f"repair {e['step']}"})
    return [{k: x.get(k) for k in ("label", "request", "reply", "temperature", "finish_reason")} for x in out]


def list_runs() -> list[dict]:
    out = []
    for p in sorted(RUNS.glob("*/run.json"), reverse=True) if RUNS.exists() else []:
        r = json.loads(p.read_text())
        out.append({"id": r["id"], "name": r["name"], "mode": r["mode"], "status": r["status"],
                    "created": r["created"], "source": "web", "rounds": r.get("completed_rounds", [])})
    for p in sorted((RESULTS / "suites").glob("*/round0/meta.json")):
        meta = json.loads(p.read_text())
        if meta.get("status") != "ok":
            continue
        key = p.parent.parent.name
        done = sorted(int(q.parent.name[5:]) for q in p.parent.parent.glob("round*/measure.json"))
        out.append({"id": f"pipeline:{key}", "name": key, "mode": "bug", "status": "done" if done else "generated",
                    "source": "pipeline", "rounds": done, "created": p.stat().st_mtime})
    return out


def bug_choices() -> list[dict]:
    rows = json.loads((RESULTS / "repro" / "repro.json").read_text())
    out = []
    for r in rows:
        if r["status"] != "reproduced":
            continue
        key = f"{r['project']}-{r['bug']}"
        tfile = RESULTS / "suites" / key / "targets.json"
        targets = json.loads(tfile.read_text()) if tfile.exists() else None
        size = sum(t["end_lineno"] - t["lineno"] + 1 for t in targets) if targets else None
        out.append({"key": key, "project": r["project"], "bug": r["bug"], "python": r["python"],
                    "targets": [f"{t['module']}:{t['qualname']}" for t in targets] if targets else None,
                    "lines": size, "fits": size is not None and 0 < size <= MAX_TARGET_LINES})
    return sorted(out, key=lambda x: (x["project"], x["bug"]))


# ---------------------------------------------------------------- dashboard

def _round_row(n: int, meta: dict | None, m: dict | None) -> dict:
    """One round's numbers for the dashboard (None where not measured)."""
    meta, row = meta or {}, {"round": n}
    steps = meta.get("steps", []) if n == 0 else [s for b in meta.get("batches", []) for s in b.get("steps", [])]
    row.update({"llm_calls": len(steps), "llm_seconds": round(sum(s.get("seconds") or 0 for s in steps), 1),
                "tokens": meta.get("tokens") or sum((s.get("usage") or {}).get("total_tokens", 0) for s in steps),
                "pruned": len(meta.get("pruned", [])) if n == 0 else sum(len(b.get("pruned", [])) for b in meta.get("batches", [])),
                "equivalent": len(meta.get("equivalent", [])), "tests_added": meta.get("tests_added"),
                "feedback": meta.get("feedback")})
    if not m:
        return row
    mm, cr, rb, cov = m.get("mutmut") or {}, m.get("cosmic_ray") or {}, m.get("real_bug") or {}, m["coverage"]
    alive = sum(1 for t in ("mutmut", "cosmic_ray") for x in (m.get(t) or {}).get("mutants", [])
                if not x.get("killed") and x["status"] in ("survived", "no tests", "suspicious"))
    row.update({"measured": True, "tests": m["tests"]["passed"], "line": cov["line"]["pct"], "branch": cov["branch"]["pct"],
                "mutmut": mm.get("score"), "mm_killed": mm.get("killed"), "mm_total": mm.get("total"),
                "cosmic_ray": cr.get("score"), "cr_killed": cr.get("killed"), "cr_total": cr.get("total"),
                "caught": rb.get("caught") if rb else None, "alive": alive, "measure_seconds": m.get("seconds")})
    return row


def _rounds_in(base: Path) -> list[dict]:
    out = []
    for n in sorted(int(p.name[5:]) for p in base.glob("round*") if p.name[5:].isdigit()):
        d = base / f"round{n}"
        load = lambda f: json.loads((d / f).read_text()) if (d / f).exists() else None
        out.append(_round_row(n, load("meta.json"), load("measure.json")))
    return out


def dashboard() -> dict:
    """Every reproduced bug of the batch run (with or without a suite) and every web run."""
    rows = []
    repro = [r for r in json.loads((RESULTS / "repro" / "repro.json").read_text()) if r["status"] == "reproduced"]
    for r in repro:
        key = f"{r['project']}-{r['bug']}"
        base = RESULTS / "suites" / key
        meta0 = json.loads((base / "round0" / "meta.json").read_text()) if (base / "round0" / "meta.json").exists() else {}
        tfile = base / "targets.json"
        targets = json.loads(tfile.read_text()) if tfile.exists() else []
        rounds = _rounds_in(base) if meta0 else []
        rows.append({"id": f"pipeline:{key}" if meta0.get("status") == "ok" else None, "source": "overnight",
                     "name": key, "project": r["project"], "bug": r["bug"], "python": r["python"],
                     "status": meta0.get("status", "not run yet"), "error": meta0.get("error"),
                     "model": meta0.get("model"), "targets": [f"{t['module']}:{t['qualname']}" for t in targets],
                     "target_lines": meta0.get("target_lines") or (sum(t["end_lineno"] - t["lineno"] + 1 for t in targets) or None),
                     "rounds": rounds})
    for p in sorted(RUNS.glob("*/run.json")) if RUNS.exists() else []:
        run = json.loads(p.read_text())
        tl = run.get("target_list") or []
        meta0 = json.loads((p.parent / "round0" / "meta.json").read_text()) if (p.parent / "round0" / "meta.json").exists() else {}
        rounds = _rounds_in(p.parent)
        if run["status"] in ("failed", "interrupted", "cancelled") and not rounds:
            continue                     # runs that never measured a round: still open at /run/<id>, not listed here
        if run["mode"] == "bug":
            proj = run["bug"].rsplit("-", 1)[0]
        elif run["mode"] == "project":
            proj = (run.get("source") or "project").rstrip("/").rsplit("/", 1)[-1].removesuffix(".git")
        else:
            proj = "pasted code"
        rows.append({"id": run["id"], "source": "web", "name": run["name"],
                     "project": proj,
                     "python": run.get("python"), "status": meta0.get("status") or run["status"],
                     "error": run.get("error"), "model": run.get("model"),
                     "targets": [f"{t['module']}:{t['qualname']}" for t in tl],
                     "target_lines": sum(t["end_lineno"] - t["lineno"] + 1 for t in tl) or None,
                     "rounds": rounds, "created": run.get("created")})
    return {"rows": rows, "limit_lines": MAX_TARGET_LINES, "generated": time.time(),
            "planned_rounds": PLANNED_ROUNDS, "in_progress": _batch_in_progress()}


PLANNED_ROUNDS = 2          # pipeline/desktop_chain.sh runs rounds.py --rounds 2


def _batch_in_progress() -> str | None:
    """The bug rounds.py is strengthening right now, from the tail of its log; None when it isn't running."""
    if subprocess.run(["pgrep", "-f", "pipeline/[r]ounds.py"], capture_output=True).returncode != 0:
        return None
    log = RESULTS / "logs" / "rounds.log"
    try:
        lines = log.read_text(errors="replace").splitlines()[-400:]
    except OSError:
        return None
    for line in reversed(lines):
        if re.match(r"^\S+: r0:", line):            # summary line: the last bug finished, the next hasn't logged yet
            return None
        m = re.match(r"^  (\S+) \[", line)
        if m:
            return m.group(1)
    return None


# ---------------------------------------------------------------- fault localization (bonus)

def faultloc_cases() -> list[dict]:
    """Every finished case of pipeline/faultloc.py, read live so partial results show while it runs."""
    out = []
    for p in sorted((RESULTS / "faultloc").glob("*/*/case.json")):
        c = json.loads(p.read_text())
        slim = {k: c.get(k) for k in ("bug", "case", "kind", "status", "round", "tests", "scope_lines", "faulty", "error")}
        slim["failing"] = len(c.get("failing") or [])
        slim["mutant"] = {k: (c.get("mutant") or {}).get(k) for k in ("tool", "function", "diff")} if c.get("mutant") else None
        for m in ("tarantula", "ochiai", "llm"):
            if c.get(m):
                slim[m] = {k: c[m].get(k) for k in ("rank", "exam", "top1", "top3", "top5", "top10", "named_rank", "picks", "top_lines")}
        out.append(slim)
    return out
