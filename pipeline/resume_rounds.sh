#!/usr/bin/env bash
# 2026-11-24 19:00: WSL restarted and killed the night chain during rounds 1-2. Resume: rounds (finished bugs
# are skipped), then fault localization. Detached:
#   nohup setsid bash pipeline/resume_rounds.sh >> results/logs/overnight.log 2>&1 < /dev/null &
cd "$(dirname "$0")/.."
echo "== $(date '+%F %T') rounds 1-2 (resumed after the WSL restart)"
python3 -u pipeline/rounds.py --rounds 2 --jobs 1 >> results/logs/rounds.log 2>&1
echo "== $(date '+%F %T') fault localization: real bugs + 5 injected per bug"
python3 -u pipeline/faultloc.py --injected-per-bug 5 >> results/logs/faultloc.log 2>&1
echo "== $(date '+%F %T') done"
