"""Run one project run without the web server (2026-12-02: the Discord bot on Kaggle's GPUs).

Does exactly what the dashboard's "Folder or Git repo" mode does (jobs.create_run + jobs._execute) and writes the
normal results/web/<run id>/ folder, which can be copied into the desktop's results/web/ to appear on the dashboard.
The model comes from OLLAMA_MODEL / OLLAMA_URL as usual.

Usage: python3 web/run_project_headless.py <source> <subdir> [--rounds 2] [--python auto]
"""
from __future__ import annotations

import argparse
import sys
import time
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import jobs  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("source")
ap.add_argument("subdir")
ap.add_argument("--rounds", type=int, default=2)
ap.add_argument("--python", default="auto")
a = ap.parse_args()
run = jobs.create_run({"mode": "project", "source": a.source, "subdir": a.subdir, "python": a.python,
                       "rounds": a.rounds, "tools": ["mutmut", "cosmic-ray"]})
print("run id", run["id"], flush=True)
try:
    jobs._execute(run["id"])
except Exception as e:                                   # noqa: BLE001 - recorded like the web worker does
    r = jobs.load_run(run["id"])
    r.update({"status": "failed", "error": f"{type(e).__name__}: {e}", "finished": time.time()})
    jobs._save_run(r)
    jobs._event(run["id"], "failed", error=r["error"], trace=traceback.format_exc()[-2000:])
    print("FAILED", r["error"], flush=True)
print("status", jobs.load_run(run["id"])["status"], flush=True)
