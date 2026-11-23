#!/usr/bin/env bash
# Start the web interface inside WSL:  bash web/serve.sh   then open http://localhost:8765
cd "$(dirname "$0")/.."
exec ~/work/ltm/webenv/bin/python -m uvicorn app:app --app-dir web --host 0.0.0.0 --port 8765
