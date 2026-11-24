"""Speed + fit per model on two real generation prompts. Usage: python bench.py prompts.json out.json model..."""
import ast, json, re, sys, time, urllib.request
URL = "http://127.0.0.1:11434"
def post(path, body, timeout=2400):
    req = urllib.request.Request(URL + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())
prompts = json.load(open(sys.argv[1])); out_path = sys.argv[2]
try: results = json.load(open(out_path))
except Exception: results = []
for model in sys.argv[3:]:
    for key, msgs in prompts.items():
        if any(r["model"] == model and r["bug"] == key for r in results): continue
        t0 = time.time()
        name = model.removesuffix("+nothink")
        if model.endswith("+nothink"):
            msgs = [dict(msgs[0], content=msgs[0]["content"] + chr(10) + "/no_think")] + msgs[1:]
        try:
            d = post("/api/chat", {"model": name, "messages": msgs, "stream": False, "think": False, "keep_alive": "5m",
                                   "options": {"temperature": 0.2, "num_ctx": 8192, "num_predict": 4096}})
        except Exception as e:
            results.append({"model": model, "bug": key, "error": repr(e)}); continue
        ps = [m for m in post("/api/ps", {}, 30).get("models", []) if m["name"].startswith(model.split(":")[0])] if False else None
        txt = d["message"]["content"]
        blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", txt, flags=re.S)
        code = max(blocks, key=len) if blocks else ""
        try: ast.parse(code); parses = bool(code)
        except SyntaxError: parses = False
        r = {"model": model, "bug": key, "wall_s": round(time.time() - t0, 1),
             "load_s": round(d.get("load_duration", 0) / 1e9, 1),
             "prompt_tokens": d.get("prompt_eval_count"), "prompt_tok_s": round(d.get("prompt_eval_count", 0) / max(1e-9, d.get("prompt_eval_duration", 1) / 1e9), 1),
             "out_tokens": d.get("eval_count"), "out_tok_s": round(d.get("eval_count", 0) / max(1e-9, d.get("eval_duration", 1) / 1e9), 1),
             "done_reason": d.get("done_reason"), "parses": parses, "tests": len(re.findall(r"^\s*def test", code, flags=re.M)), "text": txt}
        results.append(r)
        json.dump(results, open(out_path, "w"), indent=1)
        print({k: v for k, v in r.items() if k != "text"}, flush=True)
    import subprocess
    print(subprocess.run(["ssh", "-o", "BatchMode=yes", "Hich@192.168.1.253", "ollama ps"], capture_output=True, text=True).stdout, flush=True)
    post("/api/generate", {"model": model.removesuffix("+nothink"), "keep_alive": 0}, 60)
