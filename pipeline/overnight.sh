#!/usr/bin/env bash
# Overnight run with the local model (settings in .env): round 0 for every reproduced bug, measure it,
# then 2 strengthening rounds. Run detached inside WSL:
#   nohup setsid bash pipeline/overnight.sh >> results/logs/overnight.log 2>&1 < /dev/null &
cd "$(dirname "$0")/.."
stamp() { echo "== $(date '+%F %T') $*"; }

stamp "waiting for the model trial to finish"
while pgrep -f "pipeline/trial.sh" > /dev/null; do sleep 30; done

# The Groq suites stay on disk under another name; this run starts from nothing.
if [ -d results/suites ] && [ ! -d results/suites_groq ]; then
  stamp "keeping the Groq suites in results/suites_groq"
  mv results/suites results/suites_groq
  [ -d ~/work/ltm/suites ] && mv ~/work/ltm/suites ~/work/ltm/suites_groq
  [ -d ~/work/ltm/runs ] && mv ~/work/ltm/runs ~/work/ltm/runs_groq
fi

stamp "round 0: generation (one bug at a time: one GPU)"
python3 -u pipeline/generate.py --jobs 1 > results/logs/round0.log 2>&1
stamp "round 0: measurement"
python3 -u pipeline/measure_bugs.py --round 0 --jobs 2 > results/logs/measure_round0.log 2>&1
stamp "rounds 1-2"
python3 -u pipeline/rounds.py --rounds 2 --jobs 1 > results/logs/rounds.log 2>&1
stamp "done"
