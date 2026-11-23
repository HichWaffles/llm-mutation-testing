"""Measure the suites of BugsInPy bugs for a given round.

Usage (inside WSL): python3 pipeline/measure_bugs.py --round 0 [--bugs youtube-dl-7,tqdm-9] [--tools mutmut,cosmic-ray] [--force]
Writes results/suites/<bug>/round<N>/measure.json.
"""
from __future__ import annotations

import argparse
import fcntl
import json
from concurrent.futures import ThreadPoolExecutor

from bugsinpy import load_bug
from config import RESULTS, SCRATCH as WORK   # working suites and runs (WORK unless a side experiment moves them)
from envs import env_python
from measure import Workspace, measure
from targets import load_targets


def measure_bug(key: str, rnd: int, tools, force: bool) -> dict:
    """One process at a time per bug and round (a follower may measure while the night run's own step starts):
    the second one waits for the lock, then finds measure.json and returns it."""
    out = RESULTS / "suites" / key / f"round{rnd}"
    lock = WORK / "runs" / key / f"round{rnd}.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with open(lock, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        if (out / "measure.json").exists() and not force:
            return json.loads((out / "measure.json").read_text())
        return _measure_bug(key, rnd, tools, out)


def _measure_bug(key: str, rnd: int, tools, out) -> dict:
    meta = json.loads((out / "meta.json").read_text())
    project, bug_id = key.rsplit("-", 1)
    bug = load_bug(project, int(bug_id))
    ws = Workspace(key=key, src=bug.dir / "fixed", buggy=bug.dir / "buggy",
                   targets=load_targets(RESULTS / "suites" / key / "targets.json"),
                   python=env_python(project, meta["python"]),
                   work=WORK / "runs" / key / f"round{rnd}",
                   progress=lambda ev, **d: print(f"  {key} [{ev}] " + " ".join(f"{k}={v}" for k, v in d.items()), flush=True))
    res = measure(ws, WORK / "suites" / key / f"round{rnd}", tools)
    if (out / "measure.json").exists():          # a single-tool rerun keeps the other tool's result
        old = json.loads((out / "measure.json").read_text())
        for k in ("mutmut", "cosmic_ray"):
            if k not in res and k in old:
                res[k] = old[k]
    (out / "measure.json").write_text(json.dumps(res, indent=2))
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--round", type=int, default=0)
    ap.add_argument("--bugs")
    ap.add_argument("--tools", default="mutmut,cosmic-ray")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    keys = a.bugs.split(",") if a.bugs else sorted(
        p.parent.parent.name for p in (RESULTS / "suites").glob(f"*/round{a.round}/meta.json")
        if json.loads(p.read_text()).get("status") == "ok")

    def one(k):
        try:
            r = measure_bug(k, a.round, a.tools.split(","), a.force)
            c, mm, cr, rb = r["coverage"], r.get("mutmut") or {}, r.get("cosmic_ray") or {}, r.get("real_bug") or {}
            print(f"{k}: line {c['line']['pct']}% branch {c['branch']['pct']}% | mutmut {mm.get('score')}% "
                  f"({mm.get('killed')}/{mm.get('total')}) | cosmic-ray {cr.get('score')}% ({cr.get('killed')}/{cr.get('total')}) "
                  f"| real bug caught: {rb.get('caught')}", flush=True)
        except Exception as e:
            print(f"{k}: ERROR {e!r}", flush=True)

    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        list(ex.map(one, keys))


if __name__ == "__main__":
    main()
