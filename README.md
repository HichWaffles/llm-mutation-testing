# LLM-written unit tests with mutation feedback

Hichem Hamza, Hadil Kharroubi

A small language model writes pytest tests for a Python function. Mutation testing then plants small fake
bugs (mutants) in the code and checks which ones the tests notice. The mutants that survive, and the lines
no test runs, go back to the model, which writes more tests. After two such rounds we check whether the
tests catch **real** bugs.

```
code ──► writer ──► repairer ──► measure (coverage, mutmut, Cosmic Ray) ──► real-bug check
                                    │                    ▲
                                    ▼                    │
                         surviving mutants ──► mutant hunter (2 rounds)
```

## Results

| | Round 0 | Round 1 | Round 2 |
|---|---|---|---|
| BugsInPy bugs caught (of 40) | 17 | 22 | 24 |
| Mean mutmut score | 53.4 % | 75.7 % | 78.6 % |
| Mean Cosmic Ray score | 54.3 % | 75.4 % | 77.2 % |

BugsInPy run: qwen2.5-coder 7B through Ollama. On the Discord bot (UTRL-4B), the tests caught 5 of 11 real
past bugs: 4 of 7 in `uwu.py` and 1 of 4 in `tic_tac_toe.py`.

## How a bug counts as caught

The same tests are run on two versions of the code; the only difference between them is the bug.

- **BugsInPy** (benchmark): each bug comes as a buggy and a fixed version of the project. Caught means the
  tests all pass on the fixed version and at least one fails on the buggy version.
- **python-discord/sir-lancebot** (system under test): each past bug-fix commit is undone on today's code,
  which puts the bug back. Caught means the tests pass on today's code and fail with the bug put back.

The model only ever sees the fixed code, never the bug or the project's own test for it.

## The agents

One model plays every role; each role is a different prompt. The roles are wired as LangGraph graphs
(`pipeline/graph.py`).

| Agent | Job |
|---|---|
| Writer | writes the first test file for a function |
| Repairer | fixes tests that fail on the correct code (up to 3 tries); tests that still fail are dropped |
| Verifier | rewrites tests that pass without really running the function |
| Mutant hunter | gets the surviving mutants and the uncovered lines, writes tests aimed at them |
| Judge | for pasted code with no reference version: decides whether a failing test is wrong or found a bug |

Running the tests, measuring and checking real bugs is plain code, not the model.

## Layout

| Path | What it holds |
|---|---|
| `pipeline/bugsinpy.py`, `repro.py` | BugsInPy checkouts; which bugs reproduce in our environments |
| `pipeline/envs.py`, `config.py` | per-project virtual environments (uv), paths and settings |
| `pipeline/targets.py`, `chunks.py` | the function under test for each bug; long functions split into parts |
| `pipeline/llm.py`, `prompts.py` | model calls (Groq or Ollama) and every prompt |
| `pipeline/generate.py` | round 0: the first test file, repaired until it passes on the correct code |
| `pipeline/measure.py`, `measure_bugs.py` | line and branch coverage, mutmut, Cosmic Ray, real-bug check |
| `pipeline/strengthen.py`, `rounds.py` | rounds 1 and 2: survivors back to the model, each round measured |
| `pipeline/verify.py`, `judge.py` | the verifier's checks; the judge |
| `pipeline/graph.py` | the agents as LangGraph graphs |
| `pipeline/project.py`, `labels/` | a whole repository as the system under test; its labelled bug-fix commits |
| `pipeline/faultloc.py` | fault localization (Tarantula, Ochiai) compared with the model |
| `Snakefile` | the BugsInPy experiment as a workflow, one job per bug and step |
| `web/` | FastAPI server and React dashboard: start runs, follow them live, compare rounds |
| `results/` | every test file, measurement and log from the runs above |

## Running

Everything runs on Linux or inside WSL. You need Python 3.10+, [uv](https://docs.astral.sh/uv/), Snakemake,
and BugsInPy cloned to `~/work/BugsInPy`. Environments, checkouts and mutation runs go under `~/work/ltm`.

```bash
python3 pipeline/repro.py                      # which bugs reproduce
snakemake --cores 1                            # round 0, measurement, 2 feedback rounds, fault localization
snakemake --cores 1 --config bugs=tqdm-9       # a single bug
```

Dashboard (needs Node.js once to build the front end):

```bash
cd web/frontend && npm install && npm run build && cd ../..
bash web/serve.sh                              # http://localhost:8765
```

The model is chosen with environment variables; a `.env` file in the project root is read if present.

| Variable | Default | Meaning |
|---|---|---|
| `LLM_BACKEND` | `groq` | `groq` or `ollama` |
| `GROQ_API_KEY`, `GROQ_MODEL` | –, `openai/gpt-oss-120b` | model on Groq |
| `OLLAMA_URL`, `OLLAMA_MODEL` | `http://127.0.0.1:11434`, `qwen2.5-coder:3b` | local model |
| `OLLAMA_NUM_CTX` | `8192` | context window, used to size requests |
| `LTM_FEED_COVERAGE` | `true` | also send uncovered lines and branches in the feedback rounds |

## Where the results are

- `results/suites/<bug>/round<N>/`: that round's test files, `meta.json` (how they were written) and
  `measure.json` (coverage, both mutation scores, surviving mutants, real bug caught or not).
- `results/suites_groq/`: an earlier BugsInPy run with gpt-oss-120b on Groq.
- `results/model_bench/`: four small models compared on the same bugs.
- `results/web/`: the dashboard's runs, including those on sir-lancebot.
- `results/faultloc/`: fault localization results.
- `results/logs/`: logs of every run.
