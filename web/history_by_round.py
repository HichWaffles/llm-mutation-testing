"""Real bugs caught round by round, for project runs made before the check ran after every round (2026-12-04).

Those runs checked the project's past bug fixes once, on the final suite (history.json). The suites of the
earlier rounds are saved (results/web/<run>/round<N>/test_*.py, each round holding the whole suite so far), so
this script runs the same check on them. Nothing existing is replaced:
  round<N>/history.json      the check on round N's suite (new file, earlier rounds only)
  round<last>/history_recheck.json   the final suite checked again here, to see this machine agrees with the run
  history.json               keeps every field; gains by_round and each fix's first_caught_round
                             (the original is kept as history.final_only.json)

    ~/work/ltm/webenv/bin/python web/history_by_round.py <run id> [<run id> ...]
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import jobs                                                  # noqa: E402
from runner import CONFTEST                                  # noqa: E402


def suite_copy(round_dir: Path, dest: Path) -> Path:
    """The round's tests as the run measured them: its test files plus the runner's conftest."""
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True)
    for f in round_dir.glob("test_*.py"):
        shutil.copy2(f, dest / f.name)
    (dest / "conftest.py").write_text(CONFTEST)
    return dest


def main(run_id: str) -> None:
    out = jobs.run_dir(run_id)
    final = json.loads((out / "history.json").read_text())
    if final.get("by_round"):
        print(run_id, "already has by_round; nothing to do")
        return
    run = jobs.load_run(run_id)                   # changed in memory only: run.json is not written
    say = lambda kind, **d: print(" ", kind, {k: v for k, v in d.items() if k in ("stage", "detail", "step", "commit", "status")}, flush=True)
    scratch = jobs.SCRATCH / f"{run_id}-byround"
    src, targets, python = jobs._project_workspace(run, scratch, say)
    rounds = sorted(run["completed_rounds"])
    last = rounds[-1]
    per_round: dict[int, dict] = {}
    for r in rounds:
        suite = suite_copy(out / f"round{r}", scratch / "suites" / f"round{r}")
        h = jobs._check_history(run, src, targets, python, suite, say, rnd=r)
        if r == last:
            # Rerun only as a check: the run's own result stays the round's result.
            (out / f"round{r}" / "history.json").rename(out / f"round{r}" / "history_recheck.json")
            same = {f["sha"]: f["status"] for f in h["fixes"]} == {f["sha"]: f["status"] for f in final["fixes"]}
            print(f"{run_id} round {r} recheck: caught {h['caught']} of {h['checked']} here, "
                  f"{final['caught']} of {final['checked']} in the run: {'SAME' if same else 'DIFFERENT'}")
            per_round[r] = {**final, "round": r}
        else:
            per_round[r] = h
            print(f"{run_id} round {r}: caught {h['caught']} of {h['checked']}")
    shutil.copy2(out / "history.json", out / "history.final_only.json")
    hist = jobs.merge_history(run_id, per_round)
    print(run_id, "by round:", " -> ".join(str(b["caught"]) for b in hist["by_round"]), "of", hist["checked"])


if __name__ == "__main__":
    for rid in sys.argv[1:]:
        main(rid)
