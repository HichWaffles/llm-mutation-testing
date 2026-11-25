#!/usr/bin/env bash
# Launcher for the supervisor queue job "ltm" (D:\scafo-audit\supervisor\jobs.tsv): start the chain detached
# and return at once. Also keeps the web interface up (port 8780) for viewing the results.
cd "$(dirname "$0")/.."
mkdir -p results/logs
pgrep -f "pipeline/[d]esktop_chain.sh" > /dev/null || \
  nohup setsid bash pipeline/desktop_chain.sh > /dev/null 2>&1 < /dev/null &
pgrep -f "[u]vicorn app:app" > /dev/null || \
  nohup setsid ~/work/ltm/webenv/bin/python -m uvicorn app:app --app-dir web --host 0.0.0.0 --port 8780 \
    > results/logs/web.log 2>&1 < /dev/null &
exit 0
