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
import json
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
import prompts                                 # noqa: E402
from bugsinpy import checkout, load_bug        # noqa: E402
from config import RESULTS, UV, WORK           # noqa: E402
from envs import env_python                    # noqa: E402
from generate import MAX_TARGET_LINES, generate_suite   # noqa: E402
from measure import Workspace, measure         # noqa: E402
from runner import suite_env                   # noqa: E402
from strengthen import strengthen              # noqa: E402
from targets import Target, changed_fixed_lines, find_targets, load_targets  # noqa: E402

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
        project, bug_id = key.rsplit("-", 1)
        rows = json.loads((RESULTS / "repro" / "repro.json").read_text())
        row = next((r for r in rows if r["project"] == project and str(r["bug"]) == bug_id), None)
        if not row or row["status"] != "reproduced":
            raise ValueError(f"{key} is not a reproduced bug")
        run.update({"id": f"{stamp}-{key}", "mode": "bug", "bug": key, "name": key, "python": row["python"]})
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


def _workspace(run: dict, say=lambda *a, **k: None) -> tuple[Path, Path | None, list[Target], Path]:
    """(src root, buggy root or None, targets, python) for a run, preparing files as needed."""
    scratch = SCRATCH / run["id"]
    out = run_dir(run["id"])
    if run["mode"] == "bug":
        project, bug_id = run["bug"].rsplit("-", 1)
        bug = load_bug(project, int(bug_id))
        for version in ("fixed", "buggy"):
            if not (bug.dir / version).exists():
                checkout(bug, version)
        tfile = RESULTS / "suites" / run["bug"] / "targets.json"
        targets = load_targets(tfile) if tfile.exists() else find_targets(bug)
        src, buggy = bug.dir / "fixed", bug.dir / "buggy"
        python = env_python(project, run["python"])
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

    context = prompts.context_for(src, targets, python=run["python"])
    est = llm.estimate_tokens([{"content": prompts.SYSTEM}, {"content": prompts.generate_prompt(context, targets)}])
    if est > PROMPT_LIMIT:
        raise RuntimeError(f"the prompt would be ~{est} tokens; the free tier's 8k tokens/min leaves too little "
                           "for the answer. Choose fewer or shorter functions.")
    tools = tuple(run["tools"])
    suites = SCRATCH / run_id / "suites"
    out = run_dir(run_id)

    def measure_round(r: int) -> dict:
        say("stage", stage="measure", round=r, detail="coverage, real bug and mutation testing")
        ws = Workspace(key=run_id, src=src, buggy=buggy, targets=targets, python=python,
                       work=SCRATCH / run_id / "runs" / f"round{r}",
                       progress=lambda ev, **d: say("progress", round=r, tool=ev, **d))
        m = measure(ws, suites / f"round{r}", tools)
        (out / f"round{r}" / "measure.json").write_text(json.dumps(m, indent=2))
        run["completed_rounds"].append(r)
        _save_run(run)
        say("round_done", round=r, line=m["coverage"]["line"]["pct"], branch=m["coverage"]["branch"]["pct"],
            mutmut=(m.get("mutmut") or {}).get("score"), cosmic_ray=(m.get("cosmic_ray") or {}).get("score"),
            caught=(m.get("real_bug") or {}).get("caught"))
        return m

    # Round 0: the LLM writes the baseline suite.
    say("stage", stage="generate", round=0, detail="the LLM writes the baseline suite")
    meta = {"round": 0, "model": llm.MODEL, "targets": [f"{t.module}:{t.qualname}" for t in targets]}
    code, log = generate_suite(context, targets, python, src, suites / "round0", meta,
                               progress=lambda ev, **d: say("progress", round=0, tool=ev, **d))
    r0 = out / "round0"
    r0.mkdir(parents=True, exist_ok=True)
    (r0 / "meta.json").write_text(json.dumps(meta, indent=2))
    (r0 / "conversation.json").write_text(json.dumps(log, indent=2, ensure_ascii=False))
    if code is None or meta.get("status") != "ok":
        raise RuntimeError(f"baseline generation ended with status {meta.get('status')}")
    shutil.copy2(suites / "round0" / "test_generated.py", r0 / "test_generated.py")
    history = [measure_round(0)]

    limit = run["max_rounds"] if run["until_no_gain"] else run["rounds"]
    for r in range(1, limit + 1):
        say("stage", stage="strengthen", round=r, detail="surviving mutants go back to the LLM")
        meta = strengthen(context=context, measure=history[-1], prev_suite=suites / f"round{r-1}",
                          next_suite=suites / f"round{r}", python=python, src=src, next_round=r,
                          progress=lambda ev, **d: say("progress", round=r, tool=ev, **d))
        d = out / f"round{r}"
        d.mkdir(parents=True, exist_ok=True)
        for f in (suites / f"round{r}").glob("test_*.py"):
            shutil.copy2(f, d / f.name)
        (d / "conversation.json").write_text(json.dumps(meta.pop("_log", []), indent=2, ensure_ascii=False))
        (d / "meta.json").write_text(json.dumps(meta, indent=2))
        if meta["status"] == "no_survivors":
            say("stage", stage="stop", round=r, detail="no surviving mutants left")
            shutil.rmtree(d)
            break
        history.append(measure_round(r))
        gained = _killed(history[-1]) - _killed(history[-2])
        if r >= run["rounds"] and run["until_no_gain"] and not gained:
            say("stage", stage="stop", round=r, detail="this round killed no new mutant")
            break

    run.update({"status": "done", "finished": time.time()})
    _save_run(run)
    say("done")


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
    return {"run": run, "rounds": [{"round": n, **_round_files(p)} for n, p in rounds],
            "sources": {str(f.relative_to(src)): f.read_text(errors="replace")
                        for f in sorted(src.rglob("*.py"))} if src.exists() else {}}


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
        rows.append({"id": run["id"], "source": "web", "name": run["name"],
                     "project": run["bug"].rsplit("-", 1)[0] if run["mode"] == "bug" else "pasted code",
                     "python": run.get("python"), "status": meta0.get("status") or run["status"],
                     "error": run.get("error"), "model": run.get("model"),
                     "targets": [f"{t['module']}:{t['qualname']}" for t in tl],
                     "target_lines": sum(t["end_lineno"] - t["lineno"] + 1 for t in tl) or None,
                     "rounds": _rounds_in(p.parent), "created": run.get("created")})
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
