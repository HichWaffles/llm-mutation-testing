#!/usr/bin/env bash
# 2026-11-24 00:40: finish the 7B trial (youtube-dl-3, -12), then the overnight run. Detached:
#   nohup setsid bash pipeline/resume_night.sh >> results/logs/overnight.log 2>&1 < /dev/null &
cd "$(dirname "$0")/.."
echo "== $(date '+%F %T') 7B trial: youtube-dl-3, youtube-dl-12"
OLLAMA_MODEL=qwen2.5-coder:7b python3 -u pipeline/model_trial.py --bugs youtube-dl-3,youtube-dl-12 >> results/logs/model_trial.log 2>&1
exec bash pipeline/overnight.sh
