# Local model trial (2026-11-23)

Groq was dropped (free tier capped at 200,000 tokens/day). Candidates run with Ollama 0.40.16 on the desktop
(RTX 3050 Ti Laptop GPU, 4 GB), reached through an SSH tunnel. Context 8192 tokens, temperature 0.2.

## Files

| Path | What it is |
|---|---|
| `bench.py` | Speed/fit benchmark: one generation request per model on two real prompts, no repair, no measurement |
| `prompts.json` | The two prompts used (tqdm-3: 9 target lines; youtube-dl-12: 46 target lines) |
| `bench.json` | One row per model × prompt: wall time, tokens/s, done_reason, parses, test count, full reply text |
| `<model>/<bug>/meta.json` | Pipeline trial, round 0: generation steps, repairs, pruned tests, status |
| `<model>/<bug>/conversation.json` | Every request and reply of that generation |
| `<model>/<bug>/test_generated.py` | The suite (only when generation ended ok) |
| `<model>/<bug>/measure.json` | Coverage, real-bug check, mutmut result (Cosmic Ray not run in the trial) |
| `../logs/model_trial.log` | One summary line per model × bug |
| `../../pipeline/model_trial.py`, `../../pipeline/trial.sh` | The trial scripts |

## Models tried

| Model | Where it ran | Notes recorded |
|---|---|---|
| qwen2.5-coder:3b | 2.3 GB, 100 % GPU | bench + pipeline trial on tqdm-3, tqdm-9, youtube-dl-3, youtube-dl-12 (tqdm-3 and tqdm-9 ran twice; the first youtube-dl-3/-12 attempt failed when the tunnel died) |
| qwen2.5-coder:7b | 5.4 GB, 58 % CPU / 42 % GPU | bench + pipeline trial on the same four bugs |
| qwen3.5:2b | 3.0 GB, 37 % CPU / 63 % GPU | bench only |
| qwen3:4b | 4.2 GB, 45 % CPU / 55 % GPU | bench with `think: false` (row removed after the run was stopped) and with `/no_think` in the system prompt; `qwen3_4b/tqdm-3` is an earlier pipeline attempt stopped after 20 min |
