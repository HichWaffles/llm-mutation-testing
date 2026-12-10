# LLM-written unit tests with mutation feedback

Hichem Hamza, Hadil Kharroubi

A language model writes a pytest suite for a Python function. Mutation testing (mutmut and Cosmic Ray) finds
the mutants the suite does not kill; those survivors, together with the lines and branches no test runs, go
back to the model, which writes more tests. This runs for two rounds. After every round the suite is checked
against real bugs:

- **BugsInPy** (benchmark): each bug comes as a buggy and a fixed version of the project. A bug counts as
  caught when the suite passes on the fixed code and fails on the buggy code.
- **python-discord/sir-lancebot** (system under test): each past bug-fix commit is reverted onto today's code.
  The bug counts as caught when the suite passes on today's code and fails with the fix reverted.

## Layout

| Path | What it holds |
|---|---|
| `pipeline/bugsinpy.py`, `repro.py` | BugsInPy checkouts; which bugs reproduce in our environments |
| `pipeline/envs.py`, `config.py` | per-project virtual environments (uv), paths and settings |
| `pipeline/targets.py`, `chunks.py` | the function under test for each bug; long targets split into parts |
| `pipeline/llm.py`, `prompts.py` | model calls (Groq or Ollama) and every prompt |
| `pipeline/generate.py` | round 0: the first suite, repaired until it passes on the reference code |
| `pipeline/measure.py`, `measure_bugs.py` | line and branch coverage, mutmut, Cosmic Ray, real-bug check |
| `pipeline/strengthen.py`, `rounds.py` | rounds 1..N: survivors back to the model, each round measured |
| `pipeline/verify.py`, `judge.py` | checks that passing tests really run the function; judge for pasted code |
| `pipeline/graph.py` | the agents (writer, repairer, verifier, mutant hunter, judge) as LangGraph graphs |
| `pipeline/project.py`, `labels/` | a whole repository as the system under test; its labelled bug-fix commits |
| `pipeline/faultloc.py` | fault localization (Tarantula, Ochiai) compared with the model |
| `Snakefile` | the BugsInPy experiment as a workflow, one job per bug and step |
| `web/` | FastAPI server and React dashboard: start runs, follow them, compare rounds |
| `results/` | every suite, measurement and log from the runs reported in the presentation |

## Running

Everything runs inside Linux or WSL. BugsInPy is expected at `~/work/BugsInPy`; environments, checkouts and
mutation runs go under `~/work/ltm`.

```bash
python3 pipeline/repro.py                      # which bugs reproduce
snakemake --cores 1                            # round 0, measurement, 2 feedback rounds, fault localization
snakemake --cores 1 --config bugs=tqdm-9       # a single bug
bash web/serve.sh                              # dashboard on http://localhost:8765
```

The model is chosen with environment variables (a `.env` file is read if present):

| Variable | Default | Meaning |
|---|---|---|
| `LLM_BACKEND` | `groq` | `groq` or `ollama` |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | model on Groq (needs `GROQ_API_KEY`) |
| `OLLAMA_URL`, `OLLAMA_MODEL` | `http://127.0.0.1:11434`, `qwen2.5-coder:3b` | local model |
| `OLLAMA_NUM_CTX` | `8192` | context window used to size requests |
| `LTM_FEED_COVERAGE` | `true` | also send uncovered lines and branches in the feedback rounds |

## Results

`results/suites/<bug>/round<N>/` holds each round's tests (`*.py`), `meta.json` (how they were written) and
`measure.json` (coverage, both mutation scores, surviving mutants, real bug caught or not). The reported
BugsInPy run used qwen2.5-coder 7B through Ollama; `results/suites_groq/` is an earlier run with gpt-oss-120b,
`results/model_bench/` compares four local models, and `results/web/` holds the dashboard's runs,
including those on sir-lancebot.
