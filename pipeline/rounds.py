"""Drive the improvement rounds for BugsInPy bugs: measure N -> strengthen -> measure N+1 ...

Default: 2 strengthening rounds after the baseline. --until-no-gain keeps going while a round kills
at least one mutant the previous round did not (both tools together), up to --max-rounds.

Usage (inside WSL): python3 pipeline/rounds.py [--bugs tqdm-9,...] [--rounds 2] [--until-no-gain --max-rounds 6]
"""
from __future__ import annotations

import argparse
import json
import shutil
from concurrent.futures import ThreadPoolExecutor

import chunks
import prompts
from bugsinpy import load_bug
from config import RESULTS, SCRATCH as WORK   # working suites (WORK unless a side experiment moves them)
from envs import env_python
from measure_bugs import measure_bug
from strengthen import strengthen
from targets import load_targets


def killed_ids(m: dict) -> set[str]:
    return {f"{tool}:{x['id']}" for tool in ("mutmut", "cosmic_ray")
            for x in (m.get(tool) or {}).get("mutants", []) if x.get("killed")}


def run_bug(key: str, rounds: int, until_no_gain: bool, max_rounds: int, tools) -> list[dict]:
    project, bug_id = key.rsplit("-", 1)
    bug = load_bug(project, int(bug_id))
    meta0 = json.loads((RESULTS / "suites" / key / "round0" / "meta.json").read_text())
    python = env_python(project, meta0["python"])
    targets = load_targets(RESULTS / "suites" / key / "targets.json")
    say = lambda ev, **d: print(f"  {key} [{ev}] " + " ".join(f"{k}={v}" for k, v in d.items()), flush=True)
    parts = chunks.parts_from_json(meta0["chunks"]) if meta0.get("chunks") else None   # long targets: tested in parts
    if parts:
        context = ""
        part_context = lambda p, budget: chunks.context(bug.dir / "fixed", p, targets, budget, python=meta0["python"])
    else:
        context = prompts.context_for(bug.dir / "fixed", targets, python=meta0["python"])
        part_context = None

    history = [measure_bug(key, 0, tools, False)]
    limit = max_rounds if until_no_gain else rounds
    for r in range(1, limit + 1):
        out = RESULTS / "suites" / key / f"round{r}"
        nxt = WORK / "suites" / key / f"round{r}"
        if not (out / "meta.json").exists():
            meta = strengthen(context=context, measure=history[-1], prev_suite=WORK / "suites" / key / f"round{r-1}",
                              next_suite=nxt, python=python, src=bug.dir / "fixed", next_round=r, progress=say,
                              parts=parts, part_context=part_context)
            meta.update({"bug": key, "python": meta0["python"]})
            out.mkdir(parents=True, exist_ok=True)
            (out / "conversation.json").write_text(json.dumps(meta.pop("_log", []), indent=2, ensure_ascii=False))
            for f in nxt.glob("test_*.py"):          # keep a copy of the round's suite with the results
                shutil.copy2(f, out / f.name)
            (out / "meta.json").write_text(json.dumps(meta, indent=2))
            if meta["status"] == "no_survivors":
                break
        history.append(measure_bug(key, r, tools, False))
        new_kills = killed_ids(history[-1]) - killed_ids(history[-2])
        say("round", round=r, new_kills=len(new_kills))
        if r >= rounds and until_no_gain and not new_kills:
            break
    return history


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bugs")
    ap.add_argument("--rounds", type=int, default=2)
    ap.add_argument("--until-no-gain", action="store_true")
    ap.add_argument("--max-rounds", type=int, default=6)
    ap.add_argument("--tools", default="mutmut,cosmic-ray")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    keys = a.bugs.split(",") if a.bugs else sorted(
        p.parent.parent.name for p in (RESULTS / "suites").glob("*/round0/meta.json")
        if json.loads(p.read_text()).get("status") == "ok")

    def one(k):
        try:
            h = run_bug(k, a.rounds, a.until_no_gain, a.max_rounds, a.tools.split(","))
            row = " -> ".join(f"r{i}: cov {m['coverage']['line']['pct']}%/{m['coverage']['branch']['pct']}% "
                              f"mm {(m.get('mutmut') or {}).get('score')}% cr {(m.get('cosmic_ray') or {}).get('score')}% "
                              f"bug {'Y' if (m.get('real_bug') or {}).get('caught') else 'N'}" for i, m in enumerate(h))
            print(f"{k}: {row}", flush=True)
        except Exception as e:
            print(f"{k}: ERROR {e!r}", flush=True)

    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        list(ex.map(one, keys))


if __name__ == "__main__":
    main()
