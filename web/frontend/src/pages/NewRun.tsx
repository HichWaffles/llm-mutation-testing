import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import clsx from "clsx";
import { useEffect, useMemo, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { api, type FunctionInfo } from "../api";
import { Button, ErrorText, Eyebrow, Hint, Panel, Segmented, SelectField } from "../components/ui";

const LIMIT = 160;
const PYTHONS: [string, string][] = [["3.10", "3.10"], ["3.11", "3.11"], ["3.12", "3.12"], ["3.13", "3.13"]];
const EXAMPLE = `def parse_duration(text):
    """'1h30m', '45s', '2m5s' -> seconds. Returns None for anything else."""
    if not text:
        return None
    total, number = 0, ""
    units = {"h": 3600, "m": 60, "s": 1}
    for ch in text.strip().lower():
        if ch.isdigit():
            number += ch
        elif ch in units and number:
            total += int(number) * units[ch]
            number = ""
        else:
            return None
    if number:
        return None
    return total


def clamp(value, low, high):
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))
`;

function useDebounced<T>(v: T, ms: number) {
  const [d, setD] = useState(v);
  useEffect(() => { const t = setTimeout(() => setD(v), ms); return () => clearTimeout(t); }, [v, ms]);
  return d;
}

export default function NewRun() {
  const navigate = useNavigate();
  const qc = useQueryClient();
  const [mode, setMode] = useState<"code" | "bug">("code");
  const [code, setCode] = useState("");
  const [name, setName] = useState("");
  const [python, setPython] = useState("3.12");
  const [chosen, setChosen] = useState<Set<string>>(new Set());
  const [bug, setBug] = useState<string | null>(null);
  const [rounds, setRounds] = useState(2);
  const [untilNoGain, setUntilNoGain] = useState(false);
  const [tools, setTools] = useState(new Set(["mutmut", "cosmic-ray"]));

  const debounced = useDebounced(code, 400);
  const parsed = useQuery({ queryKey: ["parse", debounced], queryFn: () => api.parse(debounced), enabled: mode === "code" && !!debounced.trim(), retry: false });
  const fns: FunctionInfo[] = parsed.data?.functions ?? [];
  useEffect(() => {   // first parse: pick every function except __init__
    if (fns.length && chosen.size === 0) setChosen(new Set(fns.filter(f => !f.qualname.endsWith("__init__")).map(f => f.qualname)));
  }, [fns]);   // eslint-disable-line react-hooks/exhaustive-deps
  const total = fns.filter(f => chosen.has(f.qualname)).reduce((s, f) => s + f.lines, 0);
  const bugs = useQuery({ queryKey: ["bugs"], queryFn: api.bugs, enabled: mode === "bug" });
  const runs = useQuery({ queryKey: ["runs"], queryFn: api.runs });
  const withResults = useMemo(() => new Set((runs.data ?? []).filter(r => r.source === "pipeline").map(r => r.name)), [runs.data]);

  const start = useMutation({
    mutationFn: () => api.start(mode === "code"
      ? { mode, code, name: name || "module", targets: [...chosen], python, rounds, until_no_gain: untilNoGain, tools: [...tools] }
      : { mode, bug, rounds, until_no_gain: untilNoGain, tools: [...tools] }),
    onSuccess: run => { qc.invalidateQueries({ queryKey: ["runs"] }); navigate(`/run/${encodeURIComponent(run.id)}`); },
  });
  const toggle = <T,>(s: Set<T>, v: T) => { const n = new Set(s); n.has(v) ? n.delete(v) : n.add(v); return n; };

  return (
    <div className="flex flex-col gap-4">
      <div>
        <h1 className="text-xl font-semibold tracking-tight">New run</h1>
        <Hint className="mt-1 max-w-3xl">The model writes a test suite for the functions you pick. The suite is measured by coverage and two mutation
          tools, and what it misses goes back to the model. Every round is kept so you can compare them.</Hint>
      </div>
      <div><Segmented value={mode} onChange={setMode} options={[["code", "Paste code"], ["bug", "BugsInPy bug"]]} /></div>
      <div className="grid gap-6 xl:grid-cols-[minmax(0,1fr)_300px]">
        <div className="flex flex-col gap-4">
          {mode === "code" ? (
            <>
              <div className="grid grid-cols-[minmax(0,1fr)_120px] gap-3">
                <label className="flex flex-col gap-1"><Eyebrow>Module name</Eyebrow>
                  <input value={name} onChange={e => setName(e.target.value)} placeholder="durations"
                    className="h-8 rounded-md border border-line bg-surface px-2.5 text-[13px]" /></label>
                <SelectField label="Python" value={python} onChange={setPython} options={PYTHONS} />
              </div>
              <label className="flex flex-col gap-1">
                <span className="flex items-end justify-between"><Eyebrow>Code under test</Eyebrow>
                  <Button small onClick={() => { setCode(EXAMPLE); setName(n => n || "durations"); setChosen(new Set()); }}>Load an example</Button></span>
                <textarea value={code} spellCheck={false} onChange={e => setCode(e.target.value)}
                  onKeyDown={e => { if (e.key === "Tab") { e.preventDefault(); const t = e.currentTarget; t.setRangeText("    ", t.selectionStart, t.selectionEnd, "end"); setCode(t.value); } }}
                  placeholder="Paste a Python module. Packages it imports (numpy, pandas, ...) are installed for the run."
                  className="min-h-[380px] resize-y rounded-md border border-line bg-surface p-3 font-mono text-[12.5px] leading-[1.55] whitespace-pre" />
              </label>
              <Panel className="p-4">
                <Eyebrow className="mb-2">Functions to test</Eyebrow>
                {parsed.error ? <ErrorText>{String((parsed.error as Error).message)}</ErrorText>
                  : !fns.length ? <Hint>Functions appear here once the code parses.</Hint> : (
                    <>
                      <ul className="max-h-72 overflow-auto">{fns.map(f => (
                        <li key={f.qualname}><label className="flex items-center gap-2 py-1 font-mono text-[12.5px]">
                          <input type="checkbox" checked={chosen.has(f.qualname)} onChange={() => setChosen(s => toggle(s, f.qualname))} />
                          {f.qualname}<span className="ml-auto text-muted">{f.lines} lines</span></label></li>))}</ul>
                      <div className="mt-2 h-1 overflow-hidden rounded bg-surface-2">
                        <div className={clsx("h-full", total > LIMIT ? "bg-crit" : "bg-accent")} style={{ width: `${Math.min(100, 100 * total / LIMIT)}%` }} /></div>
                      <Hint className="mt-1">{total} of {LIMIT} lines. Mutation scores count only mutants inside the chosen functions.</Hint>
                    </>)}
              </Panel>
            </>
          ) : (
            <>
              <Hint>The suite is written against the fixed version and also checked on the real bug: it must pass on the fixed version and fail on the buggy one. Each bug runs on the Python version it was reproduced with.</Hint>
              <Panel className="max-h-[480px] overflow-auto">
                {bugs.isLoading && <Hint className="p-3">Loading bugs…</Hint>}
                {(bugs.data ?? []).map(b => {
                  const why = b.lines == null ? "targets not computed yet" : b.lines === 0 ? "no target function" : b.fits ? `${b.lines} lines` : `${b.lines} lines, over the 80-line limit`;
                  return (
                    <label key={b.key} className={clsx("grid grid-cols-[18px_128px_minmax(0,1fr)_auto] items-baseline gap-2 border-b border-line px-3 py-1.5 text-[13px] last:border-0", !b.fits && "text-muted")}>
                      <input type="radio" name="bug" disabled={!b.fits} checked={bug === b.key} onChange={() => setBug(b.key)} />
                      <span>{b.key}{withResults.has(b.key) && <Link className="ml-1.5 text-accent" to={`/run/${encodeURIComponent(`pipeline:${b.key}`)}`}>results</Link>}</span>
                      <span className="truncate font-mono text-xs text-ink-2" title={(b.targets ?? []).join(", ")}>{(b.targets ?? []).map(t => t.split(":")[1]).join(", ")}</span>
                      <span className="text-xs text-muted">{why} · Py {b.python}</span>
                    </label>);
                })}
              </Panel>
            </>
          )}
        </div>
        <aside>
          <Panel className="flex flex-col gap-3 p-4">
            <label className="flex flex-col gap-1"><Eyebrow>Feedback rounds after the baseline</Eyebrow>
              <input type="number" min={0} max={6} value={rounds} onChange={e => setRounds(+e.target.value)} className="h-8 w-24 rounded-md border border-line bg-surface px-2.5 text-[13px]" /></label>
            <label className="flex items-start gap-2 text-[13px]"><input type="checkbox" className="mt-1" checked={untilNoGain} onChange={e => setUntilNoGain(e.target.checked)} />
              Keep going while a round kills new mutants (up to 6)</label>
            <div><Eyebrow className="mb-1">Mutation tools</Eyebrow>
              {[["mutmut", "mutmut"], ["cosmic-ray", "Cosmic Ray"]].map(([k, l]) => (
                <label key={k} className="flex items-center gap-2 py-0.5 text-[13px]"><input type="checkbox" checked={tools.has(k)} onChange={() => setTools(s => toggle(s, k))} />{l}</label>))}
            </div>
            <Button primary disabled={start.isPending || (mode === "code" ? !chosen.size || total > LIMIT : !bug) || !tools.size} onClick={() => start.mutate()}>Start run</Button>
            {start.error && <ErrorText>{(start.error as Error).message}</ErrorText>}
            <Hint>The model runs on the desktop's GPU, one run at a time.</Hint>
          </Panel>
        </aside>
      </div>
    </div>
  );
}
