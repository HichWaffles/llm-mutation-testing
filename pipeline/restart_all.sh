#!/usr/bin/env bash
# Restart the night chain and the web server on the current code (2026-11-24 01:40, after the speed fixes).
cd "$(dirname "$0")/.."
pkill -f "web/[r]estart_when_idle.sh"
pkill -f "pipeline/[a]fter_night.sh"
pkill -f "pipeline/[m]easure_follow.sh"
pkill -f "pipeline/[o]vernight.sh"
pkill -f "pipeline/[g]enerate.py"
pkill -f "[u]vicorn app:app"
sleep 3
rm -f ~/work/ltm/llm_claims/*.claim
stamp=$(date '+%F %T')
echo "== $stamp restarted: warmer retry after a loop or an unchanged answer" >> results/logs/overnight.log
nohup setsid bash pipeline/overnight.sh >> results/logs/overnight.log 2>&1 < /dev/null &
sleep 2
nohup setsid bash pipeline/after_night.sh >> results/logs/faultloc.log 2>&1 < /dev/null &
sleep 20   # let generate.py start, so the follower sees it
nohup setsid bash pipeline/measure_follow.sh > /dev/null 2>&1 < /dev/null &
nohup setsid bash web/serve.sh > results/logs/web.log 2>&1 < /dev/null &
sleep 5
pgrep -af "pipeline/[o]vernight.sh|[g]enerate.py|[u]vicorn|[a]fter_night|[m]easure_follow" | cut -c1-90
