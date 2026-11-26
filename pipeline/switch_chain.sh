#!/usr/bin/env bash
# One-off (2026-11-26): the running desktop_chain.sh is the old version (bash keeps reading the file it started
# with). Wait until rounds.py finishes the bug it is on, then stop the old chain and start the new one, which
# resumes from the next bug. Nothing finished is lost; at most a few seconds of the next bug.
cd "$(dirname "$0")/.."
LOG=results/logs/desktop_run.log
start=$(grep -c "^[a-z-]*-[0-9]*: " results/logs/rounds.log)
echo "== $(date '+%F %T') switch: waiting for the current bug to finish ($start bugs logged)" >> $LOG
while [ "$(grep -c "^[a-z-]*-[0-9]*: " results/logs/rounds.log)" -le "$start" ]; do
  pgrep -f "pipeline/[r]ounds.py" > /dev/null || break          # rounds already over: switch now
  sleep 15
done
pkill -f "pipeline/[d]esktop_chain.sh"
pkill -f "pipeline/[r]ounds.py"
sleep 3
echo "== $(date '+%F %T') switch: old chain stopped, starting the new one" >> $LOG
bash pipeline/desktop_launch.sh
