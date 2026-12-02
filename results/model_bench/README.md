# Model benchmark

Started 2026-12-02 08:18:04. Same pipeline for every model; only `OLLAMA_MODEL` changes. Round 0 + 2 strengthening rounds, mutmut + Cosmic Ray, real-bug check (BugsInPy).

Bugs finished by every model: 8 of 8 (youtube-dl-23, tqdm-9, youtube-dl-12, youtube-dl-24, youtube-dl-41, tqdm-3, youtube-dl-29, youtube-dl-25).

## Where things are

| Path | What |
|---|---|
| `setup.json` | models (folder name, Ollama tag), bugs, rounds, start time |
| `bench.log` | one line per start/finish, smoke tests, pulls |
| `summary.json`, `summary.csv` | the numbers below, per model and per (model, bug) |
| `<model>/smoke.json` | one tiny request before the run: did the model answer with a test |
| `<model>/runs/<bug>.json` | timing and exit codes of round 0 and the rounds for that bug |
| `<model>/logs/<bug>.<step>.log` | console output of generate.py / rounds.py |
| `<model>/suites/<bug>/round<N>/` | tests, `meta.json` (model side), `measure.json` (scores), `conversation.json` |

## Per model (bugs with a usable first suite; `all` = a bug with no suite counts as 0)

| Model | Bugs run | First suite OK | mutmut r0 → r1 → r2 | mutmut r2 (all) | Cosmic Ray r0 → r2 | Lines r0 → r2 | Real bugs r0 → r1 → r2 | Min/bug | Model min/bug | Looping | Unparseable |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen2.5-coder-7b | 8 | 3 | 29.8 → 79.9 → 82.0 | 30.7 | 53.9 → 80.4 | 52.2 → 84.2 | 1 → 3 → 3 | 16.6 | 4.8 | 15/106 | 4 |
| reasonflux-coder-7b | 8 | 2 | 27.8 → 65.5 → 70.1 | 17.5 | 51.3 → 81.2 | 83.3 → 83.3 | 1 → 2 → 2 | 5.5 | 3.4 | 3/57 | 7 |
| reasonflux-coder-4b | 8 | 6 | 44.0 → 63.7 → 71.3 | 53.5 | 31.7 → 81.6 | 49.0 → 91.2 | 1 → 5 → 5 | 37.6 | 21.0 | 10/221 | 24 |
| utrl-4b | 8 | 8 | 49.1 → 75.4 → 82.5 | 82.5 | 59.5 → 83.2 | 82.1 → 96.2 | 4 → 7 → 7 | 41.5 | 21.9 | 8/194 | 9 |

## Per bug: mutmut after round 2 (first suite status when not ok)

| Bug | qwen2.5-coder-7b | reasonflux-coder-7b | reasonflux-coder-4b | utrl-4b |
|---|---|---|---|---|
| youtube-dl-23 | collection_error | collection_error | 64.4 · real bug caught | 91.1 · real bug caught |
| tqdm-9 | empty | empty | 78.0 · real bug caught | 62.0 · real bug caught |
| youtube-dl-12 | 78.1 · real bug caught | collection_error | 72.8 · real bug caught | 83.3 · real bug caught |
| youtube-dl-24 | 76.9 · real bug caught | empty | 74.6 · real bug caught | 75.4 · real bug caught |
| youtube-dl-41 | still_failing | 49.3 · real bug caught | empty | 78.7 · real bug caught |
| tqdm-3 | 90.9 · real bug caught | 90.9 · real bug caught | empty | 100.0 · real bug caught |
| youtube-dl-29 | collection_error | collection_error | 55.3 · real bug caught | 85.3 · real bug caught |
| youtube-dl-25 | collection_error | collection_error | 82.8 | 83.9 |
