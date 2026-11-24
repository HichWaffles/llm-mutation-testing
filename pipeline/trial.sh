cd /mnt/c/Users/Hich/Documents/test-stuff
export LLM_BACKEND=ollama OLLAMA_URL=http://172.26.176.1:11434
for m in qwen2.5-coder:3b qwen2.5-coder:7b; do
  OLLAMA_MODEL=$m python3 -u pipeline/model_trial.py --bugs tqdm-3,tqdm-9,youtube-dl-3,youtube-dl-12
  curl -s $OLLAMA_URL/api/generate -d "{\"model\":\"$m\",\"keep_alive\":0}" > /dev/null
done
echo TRIAL-DONE
