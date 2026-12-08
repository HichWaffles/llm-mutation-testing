"""Minimal Groq chat client (OpenAI-compatible endpoint), stdlib only.

Reads GROQ_API_KEY and GROQ_MODEL from the project's .env. Retries on 429/5xx, honouring Retry-After.
"""
from __future__ import annotations

import fcntl
import json
import os
import threading
import time
from collections import deque
from pathlib import Path
import urllib.error
import urllib.request
import zlib

from config import PROJECT_ROOT

URL = "https://api.groq.com/openai/v1/chat/completions"


def _load_env() -> None:
    env = PROJECT_ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


_load_env()
# LLM_BACKEND=groq (default) or ollama. Ollama: OLLAMA_URL, OLLAMA_MODEL, OLLAMA_NUM_CTX, OLLAMA_THINK.
BACKEND = os.environ.get("LLM_BACKEND", "groq")
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5-coder:3b")
OLLAMA_NUM_CTX = int(os.environ.get("OLLAMA_NUM_CTX", "8192"))
OLLAMA_THINK = os.environ.get("OLLAMA_THINK", "false").lower() == "true"
# A test file is 250-2,000 tokens; a model that runs on past this is looping. At ~5 tokens/s (7B partly on CPU)
# 3,000 tokens is about 10 minutes, so one bad answer can't eat half an hour.
OLLAMA_MAX_OUTPUT = int(os.environ.get("OLLAMA_MAX_OUTPUT", "3000"))
OLLAMA_MIN_OUTPUT = 1500       # a request that leaves less room than this for the answer is refused


def ollama_prompt_limit() -> int:
    """Largest prompt (estimated tokens) _ollama_chat accepts. Callers check against this same number."""
    return OLLAMA_NUM_CTX - 200 - OLLAMA_MIN_OUTPUT
MODEL = f"ollama/{OLLAMA_MODEL}" if BACKEND == "ollama" else os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")
# Groq counts prompt + max_completion_tokens against tokens-per-minute (free tier: 8000).
TPM = int(os.environ.get("GROQ_TPM", "8000"))
_window: deque[tuple[float, int]] = deque()
_lock = threading.Lock()
# Optional per-thread listener: listener.fn(kind, **data) hears about waits (the web UI shows them).
listener = threading.local()


def _notify(kind: str, **data) -> None:
    fn = getattr(listener, "fn", None)
    if fn:
        fn(kind, **data)


def estimate_tokens(messages: list[dict]) -> int:
    return int(sum(len(m["content"]) for m in messages) / 3.2) + 50   # code-heavy text: ~3.5 chars/token


LEDGER = Path.home() / "work" / "ltm" / "groq_ledger.json"   # shared by every process on this machine


def _reserve(tokens: int) -> None:
    """Block until the last 60 s of reservations (all processes) leave room for `tokens`."""
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    while True:
        with _lock, open(LEDGER.with_suffix(".lock"), "w") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            now = time.time()
            try:
                window = [e for e in json.loads(LEDGER.read_text()) if now - e[0] <= 61]
            except (FileNotFoundError, ValueError):
                window = []
            used = sum(t for _, t in window)
            if used + tokens <= TPM or not window:
                window.append([now, tokens])
                LEDGER.write_text(json.dumps(window))
                return
            wait = 61 - (now - window[0][0])
        _notify("llm_wait", reason="tokens-per-minute budget", seconds=round(max(1.0, wait)))
        time.sleep(max(1.0, wait))


def chat(messages: list[dict], *, temperature: float = 0.2, max_tokens: int | None = None,
         reasoning_effort: str = os.environ.get("GROQ_REASONING", "medium"), retries: int = 8, repeat_penalty: float | None = None) -> dict:
    """Return {"content", "usage", "model", "seconds", "finish_reason"}."""
    if BACKEND == "ollama":
        return _ollama_chat(messages, temperature=temperature, max_tokens=max_tokens, retries=retries,
                            repeat_penalty=repeat_penalty)
    prompt_est = estimate_tokens(messages)
    if max_tokens is None:
        max_tokens = TPM - prompt_est - 300           # everything the per-minute budget leaves
    if max_tokens < 2500:
        raise RuntimeError(f"prompt too large for the {TPM} tokens/min limit (~{prompt_est} tokens)")
    _reserve(prompt_est + max_tokens)
    body = json.dumps({"model": MODEL, "messages": messages, "temperature": temperature,
                       "max_completion_tokens": max_tokens, "reasoning_effort": reasoning_effort}).encode()
    headers = {"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}", "Content-Type": "application/json",
               "User-Agent": "llm-test-mutation/0.1"}
    t0 = time.time()
    _notify("llm_call", prompt_tokens=prompt_est)
    for attempt in range(retries):
        req = urllib.request.Request(URL, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                data = json.loads(r.read())
            msg = data["choices"][0]["message"]
            _notify("llm_done", tokens=data.get("usage", {}).get("total_tokens"), seconds=round(time.time() - t0, 1))
            return {"content": msg.get("content") or "", "usage": data.get("usage", {}),
                    "model": data.get("model", MODEL), "seconds": round(time.time() - t0, 1),
                    "finish_reason": data["choices"][0].get("finish_reason")}
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500]
            if e.code == 429 or e.code >= 500:
                wait = float(e.headers.get("retry-after") or min(60, 2 ** attempt * 2))
                print(f"  groq {e.code}, waiting {wait:.0f}s: {detail[:300]}", flush=True)
                _notify("llm_wait", reason=f"Groq {e.code}", seconds=round(wait), detail=detail[:300])
                time.sleep(wait)
                _reserve(prompt_est + max_tokens)
                continue
            raise RuntimeError(f"Groq HTTP {e.code}: {detail}") from None
        except (urllib.error.URLError, TimeoutError) as e:
            time.sleep(min(60, 2 ** attempt * 2))
            last = e
    raise RuntimeError(f"Groq failed after {retries} attempts")


# Priority between processes that share the one GPU. A high-priority caller (the website) drops a claim file
# while its request is in flight; low-priority callers (the batch run) don't start while a claim exists, and
# abandon an answer that is still streaming when one appears, then ask again once the claim is gone.
PRIORITY = os.environ.get("LTM_LLM_PRIORITY", "low")         # the web server sets llm.PRIORITY = "high"
CLAIMS = Path.home() / "work" / "ltm" / "llm_claims"


def _claims() -> list[Path]:
    live = []
    for f in CLAIMS.glob("*.claim") if CLAIMS.exists() else []:
        try:
            pid = int(f.read_text().split()[0])
            os.kill(pid, 0)                                         # owner still alive?
            if time.time() - f.stat().st_mtime < 7200:
                live.append(f)
                continue
        except (ValueError, IndexError, ProcessLookupError, PermissionError, FileNotFoundError):
            pass
        f.unlink(missing_ok=True)                                   # stale: its process is gone
    return live


def _wait_for_claims() -> None:
    first = True
    while _claims():
        if first:
            _notify("llm_wait", reason="a website run has priority", seconds=0)
            print("  llm: pausing for a website run", flush=True)
            first = False
        time.sleep(2)


LOOP_RATIO = 0.12          # zlib ratio of the last 3,000 chars; real test code measured at 0.2-0.35


class _Yield(Exception):
    """A higher-priority request appeared while this low-priority answer was streaming."""


def looping(text: str, tail_chars: int = 3000) -> bool:
    """True when the end of the answer is the model repeating itself. Seen: one list entry 165 times, the Greek
    alphabet over and over, a test string growing by "1m1s" per line. All three compress far better than code."""
    tail = text[-tail_chars:]
    if len(tail) < tail_chars:
        return False
    return len(zlib.compress(tail.encode(), 9)) / len(tail) < LOOP_RATIO


def _ollama_chat(messages: list[dict], *, temperature: float, max_tokens: int | None, retries: int,
                 repeat_penalty: float | None = None) -> dict:
    """Local model through Ollama's native API (it, unlike /v1, takes num_ctx). Streams the answer so a
    low-priority request can give way to a website run mid-answer."""
    prompt_est = estimate_tokens(messages)
    if max_tokens is None:
        max_tokens = min(OLLAMA_MAX_OUTPUT, OLLAMA_NUM_CTX - prompt_est - 200)   # capped by what the window leaves
    if max_tokens < OLLAMA_MIN_OUTPUT:
        raise RuntimeError(f"prompt too large for a {OLLAMA_NUM_CTX}-token context (~{prompt_est} tokens)")
    high = PRIORITY == "high"
    body = json.dumps({"model": OLLAMA_MODEL, "messages": messages, "stream": True, "think": OLLAMA_THINK,
                       "keep_alive": "30m",
                       "options": {"temperature": temperature, "num_ctx": OLLAMA_NUM_CTX,
                                   "num_predict": max_tokens,
                                   # only on retries after a loop: push away from repeating the last 256 tokens
                                   **({"repeat_penalty": repeat_penalty, "repeat_last_n": 256} if repeat_penalty else {})}}).encode()
    t0 = time.time()
    _notify("llm_call", prompt_tokens=prompt_est)
    claim = None
    if high:
        CLAIMS.mkdir(parents=True, exist_ok=True)
        claim = CLAIMS / f"{os.getpid()}-{threading.get_ident()}-{time.time_ns()}.claim"
        claim.write_text(str(os.getpid()))
    last, attempt, yields, offline = None, 0, 0, 0
    try:
        while attempt < retries:
            if not high:
                _wait_for_claims()
            req = urllib.request.Request(f"{OLLAMA_URL}/api/chat", data=body,
                                         headers={"Content-Type": "application/json"}, method="POST")
            try:
                parts, final, checked, told, looped = [], None, time.time(), time.time(), False
                with urllib.request.urlopen(req, timeout=3600) as r:   # longer than any capped answer
                    for line in r:
                        if not line.strip():
                            continue
                        chunk = json.loads(line)
                        parts.append((chunk.get("message") or {}).get("content") or "")
                        if chunk.get("done"):
                            final = chunk
                            break
                        if len(parts) % 40 == 0 and looping("".join(parts)):
                            looped = True                           # stop paying for the loop; keep what came before
                            break
                        if time.time() - told > 10:                 # keep a watching page alive
                            told = time.time()
                            _notify("llm_progress", tokens=len(parts), seconds=round(told - t0))
                        if not high and time.time() - checked > 1:
                            checked = time.time()
                            if _claims():
                                raise _Yield()                      # closing the stream stops the generation
                if looped:
                    final = {"done_reason": "loop", "eval_count": len(parts), "prompt_eval_count": prompt_est}
                    print(f"  llm: answer was looping; stopped after {len(parts)} tokens", flush=True)
                if final is None:
                    raise ConnectionError("stream ended without a final message")
                usage = {"prompt_tokens": final.get("prompt_eval_count", 0), "completion_tokens": final.get("eval_count", 0)}
                usage["total_tokens"] = usage["prompt_tokens"] + usage["completion_tokens"]
                usage["eval_seconds"] = round(final.get("eval_duration", 0) / 1e9, 1)
                if yields:
                    usage["yielded"] = yields
                _notify("llm_done", tokens=usage["total_tokens"], seconds=round(time.time() - t0, 1))
                return {"content": "".join(parts), "usage": usage, "model": MODEL, "seconds": round(time.time() - t0, 1),
                        "finish_reason": final.get("done_reason")}
            except _Yield:
                yields += 1                                         # not a failure: don't count it as an attempt
                print(f"  llm: gave way to a website run after {sum(map(len, parts))} chars; will ask again", flush=True)
                continue
            except urllib.error.HTTPError as e:
                last = RuntimeError(f"Ollama HTTP {e.code}: {e.read().decode(errors='replace')[:300]}")
                attempt += 1
            except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as e:
                last = e                                    # server or tunnel away (network change, restart):
                offline += 1                                # wait for it, up to an hour, instead of failing the bug
                if offline > 60:
                    attempt = retries
            wait = 60 if offline else min(60, 2 ** attempt * 2)
            _notify("llm_wait", reason=f"Ollama unreachable ({last})", seconds=wait)
            time.sleep(wait)
    finally:
        if claim:
            claim.unlink(missing_ok=True)
    raise RuntimeError(f"Ollama failed after {retries} attempts: {last}")
