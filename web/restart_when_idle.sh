#!/usr/bin/env bash
# Restart the web server once no website run is queued or running (so a restart never interrupts one).
cd "$(dirname "$0")/.."
while grep -lqE '"status": "(running|queued)"' results/web/*/run.json 2>/dev/null; do sleep 30; done
pkill -f "[u]vicorn app:app"; sleep 2
exec bash web/serve.sh > results/logs/web.log 2>&1 < /dev/null
