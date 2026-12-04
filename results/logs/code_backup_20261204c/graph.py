"""The agents as LangGraph graphs (2026-12-03).

Two graphs, both built from the pipeline's own steps:

  suite graph   (one suite, inside round 0)
      writer -> executor -> pruner -> END
                   |  ^
           fails   v  |  repaired code
                 repairer            (at most MAX_REPAIRS times; a looping answer goes back to the writer, warmer)

  run graph     (one dashboard run)
      test_writer -> measure -> mutant_hunter -> measure -> ... -> bug_checker -> END
                        `--- no rounds left, no gain, or no survivors ---^

Agents (LLM): writer, repairer, mutant_hunter (also flags equivalent mutants). Tools (no LLM): executor (pytest),
pruner, measure (coverage, mutmut, Cosmic Ray), bug_checker. The graphs only decide the order; each node calls the
same code as before, so a run's results and files are the same as without the graph.

generate_suite_graph() has generate_suite's signature and return value; run_graph() takes the run's steps as
callables so web/jobs.py keeps its own saving and events.
"""
from __future__ import annotations

import time
from typing import Any, Callable, TypedDict

from langgraph.graph import END, StateGraph

import llm
import prompts
from generate import (ANTI_LOOP, COOL, MAX_REPAIRS, WARM, _too_big, _trim, extract_code, remove_tests,
                      test_names, write_suite)
from runner import run_suite

RECURSION_LIMIT = 200


# ------------------------------------------------------------------------------------------- suite graph

class SuiteState(TypedDict, total=False):
    messages: list
    first_messages: list
    code: str | None
    temp: float
    step: int
    rec: dict
    route: str


def _suite_graph(ctx: dict):
    """ctx: the call's fixed inputs (python, src, suite_dir, meta, log, progress, fname, context, repair_context)."""
    meta, log, progress = ctx["meta"], ctx["log"], ctx["progress"]

    def ask(s: SuiteState, kind: str) -> dict:
        step, messages, code, temp = s["step"], s["messages"], s.get("code"), s["temp"]
        if _too_big(messages):
            meta["steps"].append({"step": step, "kind": kind, "usage": {},
                                  "result": "request too large for the model's window; stopped asking"})
            return {"step": step + 1, "route": "pruner"}
        progress("generate", step="asking LLM" if step == 0 else f"repair {step}", agent=kind)
        resp = llm.chat(messages, temperature=temp, repeat_penalty=ANTI_LOOP if temp == WARM else None)
        log.append({"step": step, "request": messages, "reply": resp["content"], "temperature": temp, "agent": kind})
        new = extract_code(resp["content"])
        rec = {"step": step, "kind": "generate" if step == 0 else "repair", "agent": kind, "usage": resp["usage"],
               "seconds": resp["seconds"], "finish_reason": resp["finish_reason"], "temperature": temp}
        if resp.get("finish_reason") == "loop":
            temp = WARM                    # at a low temperature the same prompt walks into the same loop again
        if new is None:
            rec["result"] = "no_parseable_code"
            meta["steps"].append(rec)
            temp = WARM
            if code is None:               # nothing yet: the writer asks again from scratch
                return {"step": step + 1, "temp": temp, "route": "writer"}
            new = code                     # keep the last good file and go on repairing it
        elif new == code:
            meta["steps"].append(rec)
            if rec["temperature"] < WARM:  # same prompt, same answer: once more, warmer
                rec["result"] = "unchanged, retrying warmer"
                return {"step": step + 1, "temp": WARM, "route": "repairer"}
            rec["result"] = "unchanged"    # even warmer it changes nothing: prune and move on
            return {"step": step + 1, "temp": temp, "route": "pruner"}
        if resp.get("finish_reason") in ("length", "loop"):
            rec["salvaged"] = resp["finish_reason"]
        return {"step": step + 1, "temp": temp, "code": new, "rec": rec, "route": "executor"}

    def writer(s: SuiteState) -> dict:
        return ask(s, "writer")

    def repairer(s: SuiteState) -> dict:
        return ask(s, "repairer")

    def executor(s: SuiteState) -> dict:
        code, rec = s["code"], s["rec"]
        write_suite(ctx["suite_dir"], code, ctx["fname"])
        res = run_suite(ctx["python"], ctx["src"], ctx["suite_dir"])
        rec.update({k: res[k] for k in ("passed", "failed", "errors", "collection_error")})
        meta["steps"].append(rec)
        progress("generate", step="ran tests", passed=res["passed"], failed=res["failed"] + res["errors"], agent="executor")
        if res["exit"] == 0:
            return {"route": "pruner"}
        if res["passed"] == 0 and rec.get("finish_reason") == "loop":
            # Nothing passes and the file is what was left of a loop: a fresh file from the writer, warmer.
            rec["next"] = "fresh"
            return {"messages": s["first_messages"], "temp": WARM, "route": "writer"}
        fails = _trim(res["output"])
        rc = ctx["repair_context"]
        return {"messages": prompts.repair_messages(rc(code, fails) if rc else ctx["context"], code, fails),
                "route": "repairer"}

    def pruner(s: SuiteState) -> dict:
        code = s.get("code")
        if code is None:
            meta["status"] = "no_code"
            return {}
        suite_dir, fname = ctx["suite_dir"], ctx["fname"]
        for _ in range(3):                 # remove what still fails on the reference code
            res = run_suite(ctx["python"], ctx["src"], suite_dir)
            if res["exit"] == 0 or res["collection_error"]:
                break
            names = test_names([f for f in res["failing"] if f.split("::")[0].endswith(fname)])
            if not names:
                break
            code = remove_tests(code, names)
            meta["pruned"] += sorted(names)
            write_suite(suite_dir, code, fname)
        final = run_suite(ctx["python"], ctx["src"], suite_dir)
        meta.update({"final_passed": final["passed"], "final_failed": final["failed"] + final["errors"],
                     "seconds": round(time.time() - ctx["t0"], 1),
                     "tokens": sum(st["usage"].get("total_tokens", 0) for st in meta["steps"])})
        meta["status"] = "ok" if final["exit"] == 0 and final["passed"] > 0 else \
            "collection_error" if final["collection_error"] else "empty" if final["passed"] == 0 else "still_failing"
        return {"code": code}

    def route(s: SuiteState) -> str:
        nxt = s["route"]
        if nxt in ("writer", "repairer") and s["step"] >= 1 + MAX_REPAIRS:
            return "pruner"                # out of attempts
        return nxt

    g = StateGraph(SuiteState)
    for name, fn in (("writer", writer), ("repairer", repairer), ("executor", executor), ("pruner", pruner)):
        g.add_node(name, fn)
    g.set_entry_point("writer")
    for name in ("writer", "repairer", "executor"):
        g.add_conditional_edges(name, route, {"writer": "writer", "repairer": "repairer",
                                              "executor": "executor", "pruner": "pruner"})
    g.add_edge("pruner", END)
    return g.compile()


def generate_suite_graph(context: str, targets, python, src, suite_dir, meta: dict,
                         progress=lambda *a, **k: None, *, user_prompt: str | None = None,
                         fname: str = "test_generated.py", repair_context=None) -> tuple[str | None, list]:
    """generate.generate_suite, run as the suite graph. Same arguments, same meta, same (code, log)."""
    meta.setdefault("steps", []); meta.setdefault("pruned", [])
    meta["graph"] = "langgraph"
    first = [{"role": "system", "content": prompts.SYSTEM},
             {"role": "user", "content": user_prompt or prompts.generate_prompt(context, targets)}]
    log: list = []
    ctx = {"meta": meta, "log": log, "progress": progress, "python": python, "src": src, "suite_dir": suite_dir,
           "fname": fname, "context": context, "repair_context": repair_context, "t0": time.time()}
    out = _suite_graph(ctx).invoke({"messages": first, "first_messages": first, "code": None, "temp": COOL, "step": 0},
                                   {"recursion_limit": RECURSION_LIMIT})
    return (out.get("code") if meta.get("status") != "no_code" else None), log


# --------------------------------------------------------------------------------------------- run graph

class RunState(TypedDict, total=False):
    round: int
    history: list
    stop: str


def run_graph(*, write_round0: Callable[[], None], measure: Callable[[int], dict],
              hunt: Callable[[int, dict], dict], check_bugs: Callable[[], None], killed: Callable[[dict], set],
              rounds: int, max_rounds: int, until_no_gain: bool, say: Callable[..., Any]) -> dict:
    """One dashboard run. hunt(r, last_measure) builds and saves round r and returns its meta."""
    limit = max_rounds if until_no_gain else rounds

    def test_writer(s: RunState) -> dict:
        write_round0()
        return {"round": 0, "history": []}

    def measure_node(s: RunState) -> dict:
        return {"history": s["history"] + [measure(s["round"])]}

    def mutant_hunter(s: RunState) -> dict:
        r = s["round"] + 1
        meta = hunt(r, s["history"][-1])
        if meta.get("status") == "no_survivors":
            say("stage", stage="stop", round=r, detail="no surviving mutants left")
            return {"round": r, "stop": "no_survivors"}
        return {"round": r}

    def bug_checker(s: RunState) -> dict:
        check_bugs()
        return {}

    def after_measure(s: RunState) -> str:
        r, h = s["round"], s["history"]
        if r >= limit:
            return "bug_checker"
        if r >= 1 and r >= rounds and until_no_gain and not (killed(h[-1]) - killed(h[-2])):
            say("stage", stage="stop", round=r, detail="this round killed no new mutant")
            return "bug_checker"
        return "mutant_hunter"

    g = StateGraph(RunState)
    for name, fn in (("test_writer", test_writer), ("measure", measure_node), ("mutant_hunter", mutant_hunter),
                     ("bug_checker", bug_checker)):
        g.add_node(name, fn)
    g.set_entry_point("test_writer")
    g.add_edge("test_writer", "measure")
    g.add_conditional_edges("measure", after_measure, {"mutant_hunter": "mutant_hunter", "bug_checker": "bug_checker"})
    g.add_conditional_edges("mutant_hunter", lambda s: "bug_checker" if s.get("stop") else "measure",
                            {"measure": "measure", "bug_checker": "bug_checker"})
    g.add_edge("bug_checker", END)
    return g.compile().invoke({}, {"recursion_limit": RECURSION_LIMIT})


def mermaid() -> str:
    """Both graphs as Mermaid text, for the slides and the dashboard."""
    noop = lambda *a, **k: None
    suite = _suite_graph({"meta": {}, "log": [], "progress": noop}).get_graph().draw_mermaid()
    g = StateGraph(RunState)
    for n in ("test_writer", "measure", "mutant_hunter", "bug_checker"):
        g.add_node(n, lambda s: {})
    g.set_entry_point("test_writer")
    g.add_edge("test_writer", "measure")
    g.add_conditional_edges("measure", lambda s: "", {"mutant_hunter": "mutant_hunter", "bug_checker": "bug_checker"})
    g.add_conditional_edges("mutant_hunter", lambda s: "", {"measure": "measure", "bug_checker": "bug_checker"})
    g.add_edge("bug_checker", END)
    return suite + "\n\n" + g.compile().get_graph().draw_mermaid()


if __name__ == "__main__":
    print(mermaid())
