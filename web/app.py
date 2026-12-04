"""Web interface: paste code (or pick a BugsInPy bug), watch the rounds run, compare them.

Front end: React app in web/frontend (npm run build -> dist/). Run inside WSL:
  bash web/serve.sh   (= ~/work/ltm/webenv/bin/python -m uvicorn app:app --app-dir web --host 0.0.0.0 --port 8765)
"""
from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import jobs

DIST = Path(__file__).resolve().parent / "frontend" / "dist"   # built React app (npm run build)
app = FastAPI(title="LLM tests × mutation testing")
app.mount("/assets", StaticFiles(directory=DIST / "assets", check_dir=False), name="assets")


@app.on_event("startup")
def _start() -> None:
    if os.environ.get("LTM_NO_WORKER") != "1":     # a read-only second instance must not touch running jobs
        jobs.start_worker()


@app.get("/")
def index():
    if not (DIST / "index.html").exists():
        raise HTTPException(503, "the front end is not built: run npm run build in web/frontend")
    return FileResponse(DIST / "index.html", headers={"Cache-Control": "no-cache"})


class Code(BaseModel):
    code: str


class ProjectSource(BaseModel):
    source: str
    subdir: str = ""


class RunSpec(BaseModel):
    mode: str = "code"
    name: str | None = None
    code: str | None = None
    targets: list[str] = []
    bug: str | None = None
    source: str | None = None        # mode=project: a folder on the pipeline machine or a Git URL
    subdir: str = ""
    rounds: int = 2
    until_no_gain: bool = False
    tools: list[str] = ["mutmut", "cosmic-ray"]
    python: str = "3.12"


@app.post("/api/parse")
def parse(body: Code):
    try:
        return {"functions": jobs.functions_in(body.code)}
    except SyntaxError as e:
        raise HTTPException(400, f"syntax error on line {e.lineno}: {e.msg}")


@app.post("/api/scan")
def scan(body: ProjectSource):
    """What a project run would test (clones a Git URL first, so it can take a while)."""
    try:
        return jobs.scan_project(body.source, body.subdir)
    except (ValueError, RuntimeError) as e:
        raise HTTPException(400, str(e))


@app.get("/api/bugs")
def bugs():
    return jobs.bug_choices()


@app.get("/api/dashboard")
def dashboard():
    return jobs.dashboard()


@app.get("/api/faultloc")
def faultloc():
    return jobs.faultloc_cases()


@app.get("/api/runs")
def runs():
    return jobs.list_runs()


@app.post("/api/runs")
def new_run(spec: RunSpec):
    try:
        return jobs.create_run(spec.model_dump())
    except (ValueError, SyntaxError) as e:
        raise HTTPException(400, str(e))


@app.get("/api/runs/{run_id}")
def get_run(run_id: str):
    try:
        if run_id.startswith("pipeline:"):
            return jobs.pipeline_view(run_id.split(":", 1)[1])
        return jobs.run_view(run_id)
    except (FileNotFoundError, ValueError):
        raise HTTPException(404, "no such run")


@app.get("/api/runs/{run_id}/conversation/{rnd}")
def get_conversation(run_id: str, rnd: int):
    try:
        return jobs.conversation(run_id, rnd)
    except (FileNotFoundError, ValueError):
        raise HTTPException(404, "no conversation saved for this round")


@app.get("/api/runs/{run_id}/events")
async def events(run_id: str, since: int = 0):
    """Server-sent events: every line of events.jsonl from `since`, then new ones as they arrive."""
    try:
        path = jobs.run_dir(run_id) / "events.jsonl"
    except ValueError:
        raise HTTPException(404, "no such run")
    if not path.exists():
        raise HTTPException(404, "no such run")

    async def stream():
        sent = since
        idle = 0
        while True:
            lines = path.read_text().splitlines()
            for i in range(sent, len(lines)):
                yield f"id: {i + 1}\ndata: {lines[i]}\n\n"
            sent = max(sent, len(lines))
            status = jobs.load_run(run_id)["status"]
            if status not in ("queued", "running"):
                yield f"event: end\ndata: {json.dumps({'status': status})}\n\n"
                return
            idle += 1
            if idle % 15 == 0:
                yield ": keep-alive\n\n"
            await asyncio.sleep(1)

    return StreamingResponse(stream(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})
