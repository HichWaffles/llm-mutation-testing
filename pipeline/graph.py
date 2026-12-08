"""The agents as LangGraph graphs (2026-12-03).

Two graphs, both built from the pipeline's own steps:

  suite graph   (one suite, inside round 0)
      writer -> executor -> pruner -> checker -> END
                   |  ^                 |  ^
           fails   v  |  repaired code  v  |  a file that runs more of the function
                 repairer            verifier
      repairer: at most MAX_REPAIRS times; a looping answer goes back to the writer, warmer.
      checker/verifier (2026-12-04, dashboard runs): tests that pass without running the function (never called,
      not awaited, `pass`, errors swallowed by pytest.raises(Exception)) go back to the verifier, at most
      verify.MAX_VERIFY times; its file is kept only if it passes and runs more of the function.

  run graph     (one dashboard run)
      test_writer -> measure -> mutant_hunter -> measure -> ... -> bug_checker -> END
                        `--- no rounds left, no gain, or no survivors ---^

Agents (LLM): writer, repairer, verifier, mutant_hunter (also flags equivalent mutants). Tools (no LLM): executor
(pytest), pruner, checker (coverage of the function), measure (coverage, mutmut, Cosmic Ray), bug_checker. The graphs only decide the order; each node calls the
same code as before, so a run's results and files are the same as without the graph.

generate_suite_graph() has generate_suite's signature and return value; run_graph() takes the run's steps as
callables so web/jobs.py keeps its own saving and events.
"""
from __future__ import annotations

import time
from typing import Any, Callable, TypedDict

from langgraph.graph import END, StateGraph

import judge
import llm
import prompts
import verify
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
    vtries: int            # verifier attempts so far
    vran: int              # lines of the function the kept file runs
    vproblems: list
    vfails: str | None     # why the verifier's last file was not kept, for its next try (2026-12-07)
    best: str              # the file where the most tests ran (pasted code: the pruner falls back to it)
    best_n: int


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
        changed = {}
        if ctx.get("judge") and res["exit"] != 0 and not res["collection_error"]:
            # Pasted code: the judge sees failing tests BEFORE the repairer, which would otherwise rewrite or
            # delete the tests that expose a bug. Tests it says found a bug are set aside; the rest get repaired.
            names = sorted(test_names([f for f in res["failing"] if f.split("::")[0].endswith(ctx["fname"])]))
            found = judge.review(ctx["context"], code, names, res["output"], meta=meta, log=log,
                                 step=s["step"], progress=progress, too_big=_too_big)
            if found:
                code = remove_tests(code, {f["test"] for f in found})
                write_suite(ctx["suite_dir"], code, ctx["fname"])
                res = run_suite(ctx["python"], ctx["src"], ctx["suite_dir"])
                changed = {"code": code}
        ran_n = res["passed"] + res["failed"]
        best = {"best": code, "best_n": ran_n} if not res["collection_error"] and ran_n >= s.get("best_n", 1) else {}
        best.update(changed)
        if res["exit"] == 0:
            return {"route": "pruner", **best}
        if res["passed"] == 0 and rec.get("finish_reason") == "loop":
            # Nothing passes and the file is what was left of a loop: a fresh file from the writer, warmer.
            rec["next"] = "fresh"
            return {"messages": s["first_messages"], "temp": WARM, "route": "writer", **best}
        fails = _trim(res["output"])
        rc = ctx["repair_context"]
        repair = judge.repair_messages if ctx.get("judge") else prompts.repair_messages
        return {"messages": repair(rc(code, fails) if rc else ctx["context"], code, fails),
                "route": "repairer", **best}

    def pruner(s: SuiteState) -> dict:
        code = s.get("code")
        if code is None:
            meta["status"] = "no_code"
            return {"route": "checker" if ctx.get("verify") else "end"}
        suite_dir, fname = ctx["suite_dir"], ctx["fname"]
        if ctx.get("judge"):               # pasted code: a failing test may have found a bug (judge.py)
            res = run_suite(ctx["python"], ctx["src"], suite_dir)
            if (res["collection_error"] or res["passed"] + res["failed"] == 0) and s.get("best") \
                    and s["best"] != code:     # a later repair broke the file: back to the best one that ran
                code = s["best"]
                meta["steps"].append({"step": s["step"], "kind": "revert", "agent": "pruner",
                                      "result": f"back to the file where {s['best_n']} tests ran", "usage": {}})
                write_suite(suite_dir, code, fname)
                res = run_suite(ctx["python"], ctx["src"], suite_dir)
            if res["exit"] != 0 and not res["collection_error"]:
                names = sorted(test_names([f for f in res["failing"] if f.split("::")[0].endswith(fname)]))
                found = judge.review(ctx["context"], code, names, res["output"], meta=meta, log=log,
                                     step=s["step"], progress=progress, too_big=_too_big)
                if found:
                    code = remove_tests(code, {f["test"] for f in found})
                    write_suite(suite_dir, code, fname)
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
        return {"code": code, "route": "checker" if ctx.get("verify") else "end"}

    def checker(s: SuiteState) -> dict:
        """Tool: did the passing tests run the function? Problems go to the verifier while tries are left."""
        v, tries, code = ctx["verify"], s.get("vtries", 0), s.get("code")
        ok = meta.get("status") == "ok"
        ran, total = verify.executed(ctx["python"], ctx["src"], ctx["suite_dir"], ctx["fname"], v["file"], v["a"], v["b"]) \
            if ok else (0, 0)
        probs = verify.problems(meta.get("status"), code, v["func"], v["is_async"], ran, total, v["a"], v["b"])
        if probs and s.get("vfails"):
            probs = probs + [s["vfails"]]
        meta.setdefault("verify", []).append({"try": tries, "ran": ran, "total": total, "problems": probs})
        progress("generate", step=f"checked: {ran} of {total} lines run", agent="checker")
        if not probs or tries >= verify.MAX_VERIFY:
            return {"vran": ran, "route": "end"}
        return {"vran": ran, "vproblems": probs, "route": "verifier"}

    def verifier(s: SuiteState) -> dict:
        """Agent: rewrites a test file that passes without testing the function; kept only if it runs more of it."""
        v, tries = ctx["verify"], s.get("vtries", 0) + 1
        prev = s.get("code")
        old = prev if meta.get("status") == "ok" else None
        rc = ctx["repair_context"]
        text = rc(old or "", "\n".join(s["vproblems"])) if rc else ctx["context"]
        messages = verify.verify_messages(ctx.get("system", prompts.SYSTEM), text, old, s["vproblems"], v["hints"])
        rec = {"step": s["step"], "kind": "verify", "agent": "verifier", "try": tries}
        if _too_big(messages):
            meta["steps"].append({**rec, "usage": {}, "result": "request too large for the model's window; stopped"})
            return {"vtries": verify.MAX_VERIFY, "step": s["step"] + 1}
        temp = COOL if tries == 1 else WARM
        progress("generate", step=f"verify {tries}", agent="verifier")
        resp = llm.chat(messages, temperature=temp, max_tokens=verify.answer_cap(messages),
                        repeat_penalty=ANTI_LOOP if temp == WARM else None)
        log.append({"step": s["step"], "request": messages, "reply": resp["content"], "temperature": temp, "agent": "verifier"})
        rec.update({"usage": resp["usage"], "seconds": resp["seconds"], "finish_reason": resp["finish_reason"],
                    "temperature": temp})
        new = extract_code(resp["content"])
        out = {"vtries": tries, "step": s["step"] + 1, "vfails": None}
        if new is None:
            meta["steps"].append({**rec, "result": "no_parseable_code"})
            return {**out, "vfails": verify.CUT_OFF}
        suite_dir, fname = ctx["suite_dir"], ctx["fname"]
        write_suite(suite_dir, new, fname)
        errors = None
        for _ in range(3):                 # its failing tests are dropped, as the pruner does
            res = run_suite(ctx["python"], ctx["src"], suite_dir)
            if res["exit"] == 0 or res["collection_error"]:
                break
            errors = errors or _trim(res["output"])
            names = test_names([f for f in res["failing"] if f.split("::")[0].endswith(fname)])
            if not names:
                break
            new = remove_tests(new, names)
            rec.setdefault("pruned", []).extend(sorted(names))
            write_suite(suite_dir, new, fname)
        res = run_suite(ctx["python"], ctx["src"], suite_dir)
        passes = res["exit"] == 0 and res["passed"] > 0
        ran, total = verify.executed(ctx["python"], ctx["src"], suite_dir, fname, v["file"], v["a"], v["b"]) \
            if passes else (0, 0)
        rec.update({"passed": res["passed"], "failed": res["failed"] + res["errors"], "ran": ran, "total": total})
        if passes and ran > s.get("vran", 0):
            rec["result"] = "kept"
            meta["steps"].append(rec)
            meta.update({"status": "ok", "final_passed": res["passed"], "final_failed": res["failed"] + res["errors"],
                         "tokens": sum(st["usage"].get("total_tokens", 0) for st in meta["steps"]),
                         "seconds": round(time.time() - ctx["t0"], 1)})
            return {**out, "code": new}
        left = verify.count_tests(new)
        rec["tests_left"] = left
        # Before 2026-12-07 a file whose tests all failed and were dropped was logged as "runs 0 lines".
        rec["result"] = "not kept: " + ("all its tests failed on the reference code and were dropped" if not left else
                                        "it fails" if not passes else f"runs {ran} lines, no more than before")
        if errors and (not passes or not left):
            out["vfails"] = verify.failed_rewrite(errors)
        elif res["collection_error"]:
            out["vfails"] = verify.failed_rewrite(_trim(res["output"]))
        meta["steps"].append(rec)
        if prev is not None:               # back to the file the checker looked at
            write_suite(suite_dir, prev, fname)
        return out

    def route(s: SuiteState) -> str:
        nxt = s["route"]
        if nxt in ("writer", "repairer") and s["step"] >= 1 + MAX_REPAIRS:
            return "pruner"                # out of attempts
        return nxt

    g = StateGraph(SuiteState)
    for name, fn in (("writer", writer), ("repairer", repairer), ("executor", executor), ("pruner", pruner),
                     ("checker", checker), ("verifier", verifier)):
        g.add_node(name, fn)
    g.set_entry_point("writer")
    for name in ("writer", "repairer", "executor"):
        g.add_conditional_edges(name, route, {"writer": "writer", "repairer": "repairer",
                                              "executor": "executor", "pruner": "pruner"})
    g.add_conditional_edges("pruner", lambda s: s.get("route", "end"), {"checker": "checker", "end": END})
    g.add_conditional_edges("checker", lambda s: s["route"], {"verifier": "verifier", "end": END})
    g.add_edge("verifier", "checker")
    return g.compile()


def _verify_target(targets, src, meta: dict, hints: str) -> dict | None:
    """What the checker measures: one function (or one part of a long one), its body lines, async or not."""
    if len(targets) != 1:
        return None                        # the verifier works per function (project runs ask one per request)
    t = targets[0]
    start, end = meta.get("lines") or (t.lineno, t.end_lineno)
    a, b = verify.body_range(src, t.file, start, end)
    import ast
    tree = ast.parse((src / t.file).read_text(errors="replace"))
    is_async = any(isinstance(n, ast.AsyncFunctionDef) and n.lineno <= t.end_lineno and n.end_lineno == t.end_lineno
                   for n in ast.walk(tree))
    return {"file": t.file, "func": t.qualname.split(".")[-1], "a": a, "b": b, "is_async": is_async,
            "hints": verify.HINTS + hints}


def generate_suite_graph(context: str, targets, python, src, suite_dir, meta: dict,
                         progress=lambda *a, **k: None, *, user_prompt: str | None = None,
                         fname: str = "test_generated.py", repair_context=None,
                         verify_tests: bool = False, hints: str = "", judge_bugs: bool = False) -> tuple[str | None, list]:
    """generate.generate_suite, run as the suite graph. Same arguments, same meta, same (code, log).
    verify_tests=True adds the checker and verifier after the pruner (hints: extra calling instructions).
    judge_bugs=True (pasted code): the code may be wrong; the judge sorts failing tests into wrong tests and
    possible bugs (meta['possible_bugs'])."""
    meta.setdefault("steps", []); meta.setdefault("pruned", [])
    meta["graph"] = "langgraph"
    system = judge.SYSTEM if judge_bugs else prompts.SYSTEM
    first = [{"role": "system", "content": system},
             {"role": "user", "content": user_prompt or prompts.generate_prompt(context, targets)}]
    log: list = []
    ctx = {"meta": meta, "log": log, "progress": progress, "python": python, "src": src, "suite_dir": suite_dir,
           "fname": fname, "context": context, "repair_context": repair_context, "t0": time.time(),
           "judge": judge_bugs, "system": system,
           "verify": _verify_target(targets, src, meta, hints) if verify_tests else None}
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
    suite = _suite_graph({"meta": {}, "log": [], "progress": noop, "verify": None}).get_graph().draw_mermaid()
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
