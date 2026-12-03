# The experiment as a Snakemake workflow: one job per bug and step, each step's output is the next step's input.
#
#   snakemake -n                          what would run (dry run)
#   snakemake --cores 1                   run everything still missing (one GPU: one job at a time)
#   snakemake --cores 1 --config bugs=tqdm-9,youtube-dl-1
#   snakemake --dag | dot -Tsvg > dag.svg the graph
#
# Each rule calls the pipeline's own script for one bug. A rule's output is the file that script writes, so
# finished work is never redone, and a stopped run resumes where it stopped. Results land in results/suites/<bug>/
# exactly as before, so the dashboard reads them unchanged.
#
#   generate        round0/meta.json      the model writes the first suite (long functions in parts)
#   measure_round0  round0/measure.json   coverage, mutmut, Cosmic Ray, real bug
#   rounds          workflow/<bug>.rounds 2 feedback rounds: survivors back to the model, each round measured
#   faultloc        faultloc/summary.json fault localization over every bug with a measured final round
import json
import os
from pathlib import Path

RESULTS = Path(os.environ.get("LTM_RESULTS", "results"))
SUITES = RESULTS / "suites"
ROUNDS = int(config.get("rounds", 2))
TOOLS = config.get("tools", "mutmut,cosmic-ray")

REPRO = [r for r in json.loads((RESULTS / "repro" / "repro.json").read_text()) if r["status"] == "reproduced"]
ALL_BUGS = sorted(f"{r['project']}-{r['bug']}" for r in REPRO)
BUGS = config["bugs"].split(",") if config.get("bugs") else ALL_BUGS


def round0_ok(bug: str) -> bool:
    meta = SUITES / bug / "round0" / "meta.json"
    return meta.exists() and json.loads(meta.read_text()).get("status") == "ok"


rule all:
    input:
        str(RESULTS / "faultloc" / "summary.json")


rule generate:
    output:
        str(SUITES / "{bug}" / "round0" / "meta.json")
    log:
        str(RESULTS / "logs" / "workflow" / "{bug}.generate.log")
    resources:
        gpu=1
    shell:
        "python3 -u pipeline/generate.py --bugs {wildcards.bug} --jobs 1 > {log} 2>&1"


# A bug whose first suite never passed (status not "ok") has nothing to measure: the step records that and
# moves on, as the old chain did by skipping such bugs.
rule measure_round0:
    input:
        str(SUITES / "{bug}" / "round0" / "meta.json")
    output:
        str(RESULTS / "workflow" / "{bug}.measure0")
    log:
        str(RESULTS / "logs" / "workflow" / "{bug}.measure0.log")
    run:
        if round0_ok(wildcards.bug):
            shell("python3 -u pipeline/measure_bugs.py --round 0 --bugs {wildcards.bug} --tools {TOOLS} --jobs 1 > {log} 2>&1")
        else:
            shell("echo 'round 0 has no passing suite: not measured' > {log}")
        Path(output[0]).write_text("done\n")


rule rounds:
    input:
        str(RESULTS / "workflow" / "{bug}.measure0")
    output:
        str(RESULTS / "workflow" / "{bug}.rounds")
    log:
        str(RESULTS / "logs" / "workflow" / "{bug}.rounds.log")
    resources:
        gpu=1
    run:
        if round0_ok(wildcards.bug):
            shell("python3 -u pipeline/rounds.py --bugs {wildcards.bug} --rounds {ROUNDS} --tools {TOOLS} --jobs 1 > {log} 2>&1")
        else:
            shell("echo 'round 0 has no passing suite: no feedback rounds' > {log}")
        Path(output[0]).write_text("done\n")


# Fault localization writes one summary over every bug, so it runs once, after every bug's rounds.
rule faultloc:
    input:
        expand(str(RESULTS / "workflow" / "{bug}.rounds"), bug=BUGS)
    output:
        str(RESULTS / "faultloc" / "summary.json")
    log:
        str(RESULTS / "logs" / "workflow" / "faultloc.log")
    resources:
        gpu=1
    shell:
        "python3 -u pipeline/faultloc.py --injected-per-bug 5 > {log} 2>&1"
