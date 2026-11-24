"""Which local model writes the best baseline suites? Round 0 only, same bugs, same prompts.

The model comes from the environment (LLM_BACKEND=ollama OLLAMA_MODEL=...), so run once per model:
  LLM_BACKEND=ollama OLLAMA_URL=http://172.26.176.1:11434 OLLAMA_MODEL=qwen2.5-coder:3b \
      python3 pipeline/model_trial.py --bugs tqdm-3,tqdm-9,youtube-dl-3,youtube-dl-12
Writes results/model_trial/<model>/<bug>/{test_generated.py, meta.json, measure.json}.
Measured with mutmut only (plus coverage and the real-bug check) to keep the trial short.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import time

import llm
import prompts
from bugsinpy import load_bug
from config import RESULTS, WORK
from envs import env_python
from generate import generate_suite
from measure import Workspace, measure
from targets import load_targets


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bugs", required=True)
    ap.add_argument("--tools", default="mutmut")
    a = ap.parse_args()
    tag = re.sub(r"[^\w.-]+", "_", llm.MODEL.removeprefix("ollama/"))
    rows = {f"{r['project']}-{r['bug']}": r for r in json.loads((RESULTS / "repro" / "repro.json").read_text())}
    for key in a.bugs.split(","):
        out = RESULTS / "model_trial" / tag / key
        if (out / "measure.json").exists():
            print(f"{tag} {key}: already done", flush=True)
            continue
        out.mkdir(parents=True, exist_ok=True)
        project, bug_id = key.rsplit("-", 1)
        bug, row = load_bug(project, int(bug_id)), rows[key]
        targets = load_targets(RESULTS / "suites" / key / "targets.json")
        python = env_python(project, row["python"])
        suite = WORK / "trial" / tag / key
        if suite.exists():
            shutil.rmtree(suite)
        context = prompts.context_for(bug.dir / "fixed", targets, python=row["python"])
        meta = {"bug": key, "model": llm.MODEL, "num_ctx": llm.OLLAMA_NUM_CTX, "think": llm.OLLAMA_THINK}
        t0 = time.time()
        try:
            code, log = generate_suite(context, targets, python, bug.dir / "fixed", suite, meta)
        except Exception as e:                                    # noqa: BLE001 - recorded, trial goes on
            meta.update({"status": "error", "error": repr(e)})
            code, log = None, []
        meta["gen_seconds"] = round(time.time() - t0, 1)
        (out / "meta.json").write_text(json.dumps(meta, indent=2))
        (out / "conversation.json").write_text(json.dumps(log, indent=2, ensure_ascii=False))
        if code is None or meta.get("status") != "ok":
            print(f"{tag} {key}: generation {meta.get('status')} {meta.get('error', '')}", flush=True)
            continue
        shutil.copy2(suite / "test_generated.py", out / "test_generated.py")
        ws = Workspace(key=key, src=bug.dir / "fixed", buggy=bug.dir / "buggy", targets=targets, python=python,
                       work=WORK / "trial_runs" / tag / key, progress=lambda *x, **k: None)
        m = measure(ws, suite, tuple(a.tools.split(",")))
        (out / "measure.json").write_text(json.dumps(m, indent=2))
        mm = m.get("mutmut") or {}
        print(f"{tag} {key}: tests {meta['final_passed']} pruned {len(meta['pruned'])} steps {len(meta['steps'])} "
              f"gen {meta['gen_seconds']}s | line {m['coverage']['line']['pct']}% branch {m['coverage']['branch']['pct']}% "
              f"| mutmut {mm.get('score')}% ({mm.get('killed')}/{mm.get('total')}) "
              f"| bug {'Y' if (m.get('real_bug') or {}).get('caught') else 'N'}", flush=True)


if __name__ == "__main__":
    main()
