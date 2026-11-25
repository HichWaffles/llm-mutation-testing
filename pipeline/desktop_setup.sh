#!/usr/bin/env bash
# One-time setup on the desktop's WSL (2026-11-25): unpack the laptop's state, point the pipeline at the
# desktop's own Ollama, check the copied environments, one model call as a smoke test.
set -e
cd ~
tar -xf /mnt/d/ltm-transfer/ltm_move.tar
cp /mnt/d/ltm-transfer/desktop_*.sh ~/test-stuff/pipeline/ 2>/dev/null || true
sed -i 's#^OLLAMA_URL=.*#OLLAMA_URL=http://127.0.0.1:11434#' ~/test-stuff/.env
grep -E "^(LLM_BACKEND|OLLAMA_URL|OLLAMA_MODEL)" ~/test-stuff/.env
mkdir -p ~/work/ltm/llm_claims
echo "--- uv: $(~/.local/bin/uv --version)"
for e in ~/work/ltm/envs/*/bin/python ~/work/ltm/webenv/bin/python; do
  printf '%s: ' "$e"; "$e" -c "import sys; print(sys.version.split()[0])" 2>&1 | tail -1
done
~/work/ltm/envs/tqdm-py3.12/bin/python -c "import pytest, coverage, hypothesis, numpy; print('tqdm env ok')"
~/work/ltm/envs/youtube-dl-py3.12/bin/python -c "import pytest, coverage, hypothesis, mutmut; print('youtube-dl env ok')"
ollama list
cd ~/test-stuff/pipeline
python3 -c "
import llm, time
r = llm.chat([{'role': 'user', 'content': 'Reply with the word ok.'}], max_tokens=1500)
print('model:', llm.MODEL, '| reply:', r['content'].strip()[:40], '| seconds:', r['seconds'])"
echo "SETUP OK"
