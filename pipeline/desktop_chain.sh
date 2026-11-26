#!/usr/bin/env bash
# The rest of the experiment on the desktop (moved there 2026-11-25): rounds 1-2 for every bug with a round-0
# suite; then (since 2026-11-26) round 0 for the long targets, tested in parts (pipeline/chunks.py), and their
# rounds; then fault localization. Every step skips what is already done, so a relaunch resumes where it stopped.
# Started by desktop_launch.sh (the SCAFO supervisor's launcher for the queue job "ltm").
cd "$(dirname "$0")/.."
LOG=results/logs/desktop_run.log
echo "== $(date '+%F %T') rounds 1-2" >> $LOG
python3 -u pipeline/rounds.py --rounds 2 --jobs 1 >> results/logs/rounds.log 2>&1
echo "== $(date '+%F %T') round 0 for long targets, one request per part" >> $LOG
python3 -u pipeline/generate.py --jobs 1 >> results/logs/round0_long.log 2>&1
echo "== $(date '+%F %T') rounds 1-2 for long targets" >> $LOG
python3 -u pipeline/rounds.py --rounds 2 --jobs 1 >> results/logs/rounds.log 2>&1
echo "== $(date '+%F %T') fault localization: real bugs + 5 injected per bug" >> $LOG
python3 -u pipeline/faultloc.py --injected-per-bug 5 >> results/logs/faultloc.log 2>&1
echo "== $(date '+%F %T') LTM ALL DONE" >> $LOG
