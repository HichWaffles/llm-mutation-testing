#!/usr/bin/env bash
# While round-0 generation runs (GPU, desktop), measure each finished suite (CPU, laptop) instead of waiting for
# all of them. measure_bug locks per bug, so the night run's own measuring step later just finds the results.
cd "$(dirname "$0")/.."
while pgrep -f "pipeline/[g]enerate.py" > /dev/null; do
  python3 -u pipeline/measure_bugs.py --round 0 --jobs 1 >> results/logs/measure_round0.log 2>&1
  sleep 60
done
echo "== $(date '+%F %T') follower done" >> results/logs/measure_round0.log
