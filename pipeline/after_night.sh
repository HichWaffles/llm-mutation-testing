#!/usr/bin/env bash
# Fault localization (bonus) once the overnight run is over: it needs the final suites and the GPU.
#   nohup setsid bash pipeline/after_night.sh >> results/logs/faultloc.log 2>&1 < /dev/null &
cd "$(dirname "$0")/.."
echo "== $(date '+%F %T') waiting for the overnight run"
while pgrep -f "pipeline/[r]esume_night.sh|pipeline/[o]vernight.sh" > /dev/null; do sleep 60; done
echo "== $(date '+%F %T') fault localization: real bugs + 5 injected per bug"
python3 -u pipeline/faultloc.py --injected-per-bug 5
echo "== $(date '+%F %T') done"
