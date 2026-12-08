import { useQuery } from "@tanstack/react-query";
import clsx from "clsx";
import { diffLines } from "diff";
import { useEffect, useMemo, useRef, useState } from "react";
import { useParams } from "react-router-dom";
import { api, type BugInfo, type Measure, type PossibleBug, type Round, type RunView } from "../api";
import { TrendChart } from "../components/charts";
import { CodeLines } from "../components/Code";
import { Delta, ErrorText, Eyebrow, Hint, Panel, Segmented, SelectField, Stat, StatusPill, TabPanel, Tabs, Verdict } from "../components/ui";
import { describe, useRunEvents } from "../lib/events";
import { delta, duration, pct, statusText } from "../lib/format";

export default function Run() {
  const id = decodeURIComponent(useParams().id!);
  const q = useQuery({ queryKey: ["run", id], queryFn: () => api.run(id) });
  const live = q.data ? ["queued", "running"].includes(q.data.run.status) : false;
  const refetch = q.refetch;
  const events = useRunEvents(id, live, refetch);
  const measured = (q.data?.rounds ?? []).filter(r => r.measure);
  const [pick, setPick] = useState<number | null>(null);
  const [tab, setTab] = useState("coverage");
  useEffect(() => { setPick(null); }, [id]);
  if (q.error) return <ErrorText>{String(q.error)}</ErrorText>;
  if (!q.data) return <Hint>Loading…</Hint>;
  const { run, rounds } = q.data;
  const round = pick ?? measured.at(-1)?.round ?? null;
  const cur = measured.find(r => r.round === round);
  const prev = measured.find(r => r.round === (round ?? 0) - 1);
  const tokens = Math.max(rounds.reduce((s, r) => s + (r.meta?.tokens ?? 0), 0),
    events.filter(e => e.kind === "llm_done").reduce((s, e) => s + (Number(e.tokens) || 0), 0));

  return (
    <div className="flex flex-col gap-5">
      <div>
        <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
          <h1 className="text-xl font-semibold tracking-tight">{run.name}</h1>
          <StatusPill status={run.status}>{statusText(run.status)}</StatusPill>
          {run.source === "pipeline" && <StatusPill status="">batch run</StatusPill>}
        </div>
        <div className="mt-1.5 flex flex-wrap gap-x-4 gap-y-1 text-[13px] text-ink-2">
          <span>{run.mode === "bug" ? "BugsInPy bug" : "pasted code"}</span>
          <span>targets <b className="font-mono font-semibold text-ink">{(run.target_list ?? []).map(t => t.qualname).join(", ") || "…"}</b></span>
          <span>model <b className="text-ink">{run.model ?? "–"}</b></span>
          <span>Python <b className="text-ink">{run.python ?? "–"}</b></span>
          <span>tokens <b className="tnum text-ink">{tokens.toLocaleString()}</b></span>
          {run.installed?.length ? <span>installed <b className="text-ink">{run.installed.join(", ")}</b></span> : null}
        </div>
        {run.error && <div className="mt-2"><ErrorText>{run.error}</ErrorText></div>}
      </div>

      {q.data.bug && <TheBug bug={q.data.bug} rounds={measured} />}

      <PossibleBugs bugs={rounds.find(r => r.round === 0)?.meta?.possible_bugs ?? []} />{run.mode === "code" && rounds.find(r => r.round === 0)?.meta?.status === "ok" && !(rounds.find(r => r.round === 0)?.meta?.possible_bugs ?? []).length &&
        <Hint>No test pointed at a bug in this code.</Hint>}

      {live && <Live run={q.data} events={events} />}

      {cur ? (
        <>
          <div className="grid gap-4 xl:grid-cols-[minmax(0,1fr)_minmax(0,1.05fr)]">
            <div>
              <Eyebrow className="mb-2">Round {round}{prev ? `, change from round ${prev.round}` : ""}</Eyebrow>
              <Cards cur={cur.measure!} prev={prev?.measure ?? null} />
            </div>
            <div>
              <Eyebrow className="mb-2">Across rounds</Eyebrow>
              <Panel className="p-3">
                <TrendChart onPick={setPick} data={measured.map(r => ({ round: r.round, mutmut: r.measure!.mutmut?.score,
                  cosmic_ray: r.measure!.cosmic_ray?.score, line: r.measure!.coverage.line.pct, branch: r.measure!.coverage.branch.pct }))} />
              </Panel>
            </div>
          </div>
          <Tabs value={tab} onChange={setTab}
            tabs={[["coverage", "Coverage"], ["mutants", "Mutants"], ["tests", "Tests"], ["llm", "Model"]]}
            right={<div className="flex items-center gap-1.5"><Eyebrow>Round</Eyebrow>
              {measured.map(r => (
                <button key={r.round} onClick={() => setPick(r.round)}
                  className={clsx("h-6 min-w-7 rounded border px-2 font-mono text-xs", r.round === round ? "border-ink bg-ink text-page" : "border-line bg-surface text-ink-2")}>
                  {r.round}</button>))}</div>}>
            <TabPanel value="coverage"><Coverage view={q.data} m={cur.measure!} /></TabPanel>
            <TabPanel value="mutants"><Mutants view={q.data} /></TabPanel>
            <TabPanel value="tests"><Tests cur={cur} prev={rounds.find(r => r.round === cur.round - 1) ?? null} /></TabPanel>
            <TabPanel value="llm"><Model r={cur} /><Conversation id={id} round={cur.round} /></TabPanel>
          </Tabs>
        </>
      ) : !live && <Hint>No round of this run has been measured.</Hint>}
    </div>
  );
}

// ------------------------------------------------------------------ possible bugs (judge agent, pasted code)

function PossibleBugs({ bugs }: { bugs: PossibleBug[] }) {
  if (!bugs.length) return null;
  return (
    <Panel className="border-crit/40 p-4">
      <Eyebrow className="mb-1">Possible bugs in your code</Eyebrow>
      <p className="mb-3 text-[13px] text-ink-2">
        {bugs.length === 1 ? "This test fails" : `These ${bugs.length} tests fail`} on your code, and the judge agent says the code is wrong, not the test.
        {" "}{bugs.length === 1 ? "It is" : "They are"} kept out of the mutation scores, which need a suite that passes.
      </p>
      <div className="flex flex-col gap-3">
        {bugs.map(b => (
          <div key={b.test} className="rounded-lg border border-line bg-surface">
            <div className="flex flex-wrap items-baseline gap-x-3 border-b border-line px-3 py-2">
              <span className="font-mono text-[13px] font-semibold">{b.test}</span>
              <span className="text-[13px] text-ink-2">{b.reason}</span>
            </div>
            <div className="grid gap-0 md:grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)]">
              <div className="overflow-auto"><CodeLines code={b.source} /></div>
              <pre className="overflow-auto whitespace-pre-wrap border-t border-line bg-surface-2 px-3 py-2 font-mono text-xs text-crit md:border-l md:border-t-0">{b.failure}</pre>
            </div>
          </div>))}
      </div>
    </Panel>
  );
}

// ------------------------------------------------------------------ live progress

function Live({ run, events }: { run: RunView; events: ReturnType<typeof useRunEvents> }) {
  const info = run.run;
  const n = info.until_no_gain ? Math.max(info.rounds ?? 0, 1) : info.rounds ?? 0;
  const plan: [string, number | null, string][] = [["prepare", null, "Prepare code and environment"], ["generate", 0, "Round 0 · model writes the baseline"], ["measure", 0, "Round 0 · measure"]];
  for (let r = 1; r <= n; r++) plan.push(["strengthen", r, `Round ${r} · feedback to the model`], ["measure", r, `Round ${r} · measure`]);
  const stages = events.filter(e => e.kind === "stage");
  const cur = stages.at(-1);
  const idx = cur ? plan.findIndex(([s, r]) => s === cur.stage && (r == null || r === cur.round)) : -1;
  const lastEv = events.at(-1);
  const wait = lastEv?.kind === "llm_wait" ? lastEv : null;
  // A model request with no answer yet: show how long it has been going and what has streamed in.
  const callIdx = events.findLastIndex(e => e.kind === "llm_call");
  const inFlight = callIdx >= 0 && !events.slice(callIdx).some(e => e.kind === "llm_done") ? events[callIdx] : null;
  const streamed = inFlight ? events.slice(callIdx).findLast(e => e.kind === "llm_progress") : undefined;
  const [now, setNow] = useState(Date.now());
  useEffect(() => { if (!wait && !inFlight) return; const t = setInterval(() => setNow(Date.now()), 1000); return () => clearInterval(t); }, [wait, inFlight]);
  const mmss = (s: number) => `${Math.floor(s / 60)} min ${String(Math.floor(s % 60)).padStart(2, "0")} s`;
  const logRef = useRef<HTMLPreElement>(null);
  useEffect(() => { logRef.current?.scrollTo(0, logRef.current.scrollHeight); }, [events.length]);
  return (
    <Panel className="grid gap-4 p-4 md:grid-cols-[250px_minmax(0,1fr)]">
      <ol className="flex flex-col gap-1.5 text-[13px]">
        {plan.map(([, , label], i) => (
          <li key={i} className={clsx("flex items-center gap-2", i < idx ? "text-ink-2" : i === idx ? "font-semibold text-ink" : "text-muted")}>
            <span className={clsx("h-2 w-2 rounded-full border", i < idx ? "border-ink-2 bg-ink-2" : i === idx ? "border-accent bg-accent" : "border-line")} />{label}
          </li>))}
      </ol>
      <div className="min-w-0">
        {info.status === "queued" && <div className="mb-2 rounded bg-surface-2 px-3 py-2 text-[13px]">Queued behind another run. Runs go one at a time: they share the GPU.</div>}
        {wait && <div className="mb-2 rounded bg-surface-2 px-3 py-2 text-[13px]">Waiting ({wait.reason}){Number(wait.seconds) > 0 && <>: about <b className="tnum">{Math.max(0, Math.round(wait.t + Number(wait.seconds) - now / 1000))}</b> s</>}.</div>}
        {inFlight && !wait && (
          <div className="mb-2 flex flex-wrap items-baseline gap-x-3 rounded bg-surface-2 px-3 py-2 text-[13px]">
            <span>Model is writing{inFlight.round != null ? ` (round ${inFlight.round})` : ""}</span>
            <b className="tnum">{mmss(Math.max(0, now / 1000 - inFlight.t))}</b>
            <span className="text-ink-2 tnum">{streamed
              ? `${Number(streamed.tokens).toLocaleString()} tokens so far · ${(Number(streamed.tokens) / Math.max(1, Number(streamed.seconds))).toFixed(1)} tokens/s`
              : "no tokens yet (reading the prompt or waiting for the GPU)"}</span>
            <span className="text-muted">answers stop at 3,000 tokens</span>
          </div>)}
        <pre ref={logRef} className="max-h-56 overflow-auto whitespace-pre-wrap font-mono text-xs leading-relaxed text-ink-2">
          {events.map(e => { const d = describe(e); return d ? `${new Date(e.t * 1000).toLocaleTimeString()}  ${d}\n` : ""; }).join("") || "Starting…"}
        </pre>
      </div>
    </Panel>
  );
}

// ------------------------------------------------------------------ score cards

function Cards({ cur, prev }: { cur: Measure; prev: Measure | null }) {
  const mm = cur.mutmut, cr = cur.cosmic_ray, c = cur.coverage;
  const aside = mm?.set_aside_tests ?? [];
  return (
    <>
    <div className="grid grid-cols-[repeat(auto-fill,minmax(150px,1fr))] gap-2.5">
      <Stat label="mutmut score" value={pct(mm?.score)} delta={<Delta value={delta(mm?.score, prev?.mutmut?.score)} />} note={mm ? `${mm.killed} of ${mm.total} killed` : "not run"} />
      <Stat label="Cosmic Ray score" value={pct(cr?.score)} delta={<Delta value={delta(cr?.score, prev?.cosmic_ray?.score)} />} note={cr ? `${cr.killed} of ${cr.total} killed` : "not run"} />
      <Stat label="Line coverage" value={pct(c.line.pct)} delta={<Delta value={delta(c.line.pct, prev?.coverage.line.pct)} />} note={`${c.line.covered} of ${c.line.total} lines`} />
      <Stat label="Branch coverage" value={pct(c.branch.pct)} delta={<Delta value={delta(c.branch.pct, prev?.coverage.branch.pct)} />} note={c.branch.total ? `${c.branch.covered} of ${c.branch.total} branches` : "no branches"} />
      <Stat label="Tests passing" value={cur.tests.passed} delta={<Delta value={delta(cur.tests.passed, prev?.tests.passed)} unit="" />} note="on the reference code" />
      {cur.real_bug && <Stat label="Real bug" value={<span className="text-lg"><Verdict caught={cur.real_bug.caught} /></span>}
        note={`${cur.real_bug.buggy_failed} test${cur.real_bug.buggy_failed === 1 ? "" : "s"} fail on the buggy version`} />}
    </div>
    {aside.length > 0 && (
      <p className="mt-2 text-[13px] text-ink-2">
        mutmut ran without {aside.length === 1 ? "this test" : `these ${aside.length} tests`}: {aside.map((t, i) => <span key={t}>{i > 0 && ", "}<code className="font-mono text-[12px]">{t.split("::").pop()}</code></span>)}.
        {" "}{aside.length === 1 ? "It passes" : "They pass"} on the real code but failed on mutmut's own rewritten copy of it, and mutmut won't test any mutant until every test passes there.
        {" "}Cosmic Ray and coverage still use every test.
      </p>)}
    </>
  );
}

// ------------------------------------------------------------------ coverage

function Coverage({ view, m }: { view: RunView; m: Measure }) {
  const crAlive = useMemo(() => {
    const out: Record<string, Record<number, string[]>> = {};
    for (const x of m.cosmic_ray?.mutants ?? []) if (!x.killed && x.status === "survived" && x.line)
      ((out[x.id.split(":")[0]] ||= {})[x.line] ||= []).push(x.operator ?? "");
    return out;
  }, [m]);
  const key = (cls: string, label: string) => <span className="inline-flex items-center gap-1.5"><i className={clsx("inline-block h-3 w-3 rounded-sm border border-line", cls)} />{label}</span>;
  return (
    <div className="flex flex-col gap-4">
      <div className="flex flex-wrap gap-x-4 gap-y-1 text-[12.5px] text-ink-2">
        {key("bg-[var(--hit)]", "covered")}{key("bg-[var(--part)]", "a branch not taken")}{key("bg-[var(--miss)]", "never run")}
        <span className="inline-flex items-center gap-1.5"><span className="rounded bg-crit px-1 text-[11px] font-bold text-white">2</span>Cosmic Ray mutants alive on the line</span>
        {view.bug && <span className="inline-flex items-center gap-1.5"><i className="inline-block h-3 w-[3px] bg-crit" />line the bug fix changed</span>}
        <span className="text-muted">Only target functions are measured; other lines are greyed.</span>
      </div>
      {Object.entries(view.sources).map(([file, text]) => {
        const pf = m.coverage.per_file[file] ?? { covered: [], missing: [], partial: [], ranges: [], missing_branches: [] };
        const cov = new Set(pf.covered), miss = new Set(pf.missing), part = new Set(pf.partial);
        const tl = (view.run.target_list ?? []).filter(t => t.file === file);
        const fixed = new Set(view.bug?.fixed_lines[file] ?? []);
        const n = text.split("\n").length;
        const only = new Set<number>();
        tl.forEach(t => { for (let l = Math.max(1, t.lineno - 2); l <= Math.min(n, t.end_lineno + 1); l++) only.add(l); });
        const inT = (l: number) => tl.some(t => l >= t.lineno && l <= t.end_lineno);
        const mb = pf.missing_branches.map(([a, b]) => `${a}→${b < 0 ? "exit" : b}`);
        return (
          <Panel key={file} className="overflow-auto">
            <div className="flex flex-wrap gap-3 border-b border-line px-3 py-2 font-mono text-xs text-ink-2">
              <span>{file}</span>{mb.length > 0 && <span>branches not taken: {mb.join(", ")}</span>}
            </div>
            <CodeLines code={text} only={only}
              lineClass={l => clsx(part.has(l) ? "bg-[var(--part)]" : cov.has(l) ? "bg-[var(--hit)]" : miss.has(l) ? "bg-[var(--miss)]" : inT(l) ? undefined : "opacity-45",
                fixed.has(l) && "shadow-[inset_3px_0_0_var(--crit)]") || undefined}
              gutter={l => { const s = crAlive[file]?.[l]; return s ? <span title={s.join(", ")} className="cursor-help rounded bg-crit px-1 text-[11px] font-bold text-white">{s.length}</span> : null; }} />
          </Panel>
        );
      })}
    </div>
  );
}

// ------------------------------------------------------------------ mutant tracker

type Fate = "k0" | "later" | "alive" | "eq";
interface Tracked { tool: string; id: string; fn?: string; line?: number; op?: string; diff?: string; per: Record<number, boolean>; fate: Fate; killedAt?: number; eq?: { round: number; reason: string } }

function track(view: RunView): { rounds: number[]; list: Tracked[] } {
  const measured = view.rounds.filter(r => r.measure);
  const all = new Map<string, Tracked>();
  for (const r of measured) for (const [tool, k] of [["mutmut", "mutmut"], ["Cosmic Ray", "cosmic_ray"]] as const)
    for (const x of r.measure![k]?.mutants ?? []) {
      if (["skipped", "not checked", "incompetent"].includes(x.status)) continue;
      const key = `${tool}|${x.id}`;
      const e = all.get(key) ?? { tool, id: x.id, fn: x.function, line: x.line, op: x.operator, diff: x.diff, per: {}, fate: "alive" as Fate };
      e.per[r.round] = x.killed; e.diff ||= x.diff;
      all.set(key, e);
    }
  for (const r of view.rounds) for (const q of r.meta?.equivalent ?? []) {
    const s = r.meta?.survivors?.find(s => s.sid === q.sid);
    for (const [k, ids] of Object.entries(s?.ids ?? {}))
      ids.forEach(id => { const e = all.get(`${k === "mutmut" ? "mutmut" : "Cosmic Ray"}|${id}`); if (e) e.eq = { round: r.round, reason: q.reason }; });
  }
  const rounds = measured.map(r => r.round);
  for (const e of all.values()) {
    e.killedAt = rounds.find(r => e.per[r]);
    e.fate = e.killedAt === 0 ? "k0" : e.killedAt != null ? "later" : e.eq ? "eq" : "alive";
  }
  return { rounds, list: [...all.values()] };
}

function changed(diff?: string) {
  const ls = (diff ?? "").split("\n").filter(l => /^[-+](?![-+]{2})/.test(l));
  if (!ls.length) return <span className="text-muted">no diff recorded</span>;
  return ls.map((l, i) => <div key={i} className={l[0] === "-" ? "bg-[var(--miss)]" : "bg-[var(--hit)]"}>{l[0]} {l.slice(1).trim()}</div>);
}

function Mutants({ view }: { view: RunView }) {
  const { rounds, list } = useMemo(() => track(view), [view]);
  const [fate, setFate] = useState<"all" | Fate>("all");
  const [tool, setTool] = useState("all");
  const inTool = list.filter(e => tool === "all" || e.tool === tool);
  const count = (f: "all" | Fate) => inTool.filter(e => f === "all" || e.fate === f).length;
  const order: Record<Fate, number> = { later: 0, alive: 1, eq: 2, k0: 3 };
  const rows = inTool.filter(e => fate === "all" || e.fate === fate).sort((a, b) => order[a.fate] - order[b.fate] || (a.line ?? 0) - (b.line ?? 0));
  const label = (e: Tracked) => e.fate === "k0" ? "baseline" : e.fate === "later" ? `killed in round ${e.killedAt}` : e.fate === "eq" ? "≈ claimed equivalent" : "alive";
  return (
    <div className="flex flex-col gap-3">
      <div className="flex flex-wrap items-end gap-4">
        <Segmented value={fate} onChange={setFate} options={([["all", "All"], ["later", "Killed by a later round"], ["alive", "Still alive"], ["eq", "Claimed equivalent"], ["k0", "Killed by the baseline"]] as ["all" | Fate, string][])
          .map(([k, l]) => [k, <>{l} <span className="text-muted tnum">{count(k)}</span></>])} />
        <SelectField label="Tool" value={tool} onChange={setTool} options={[["all", "Both tools"], ["mutmut", "mutmut"], ["Cosmic Ray", "Cosmic Ray"]]} />
      </div>
      <Hint>One square per round: green killed, red survived. An equivalence claim is the model's opinion and stays counted as alive.</Hint>
      <Panel className="max-h-[70vh] overflow-auto">
        <table className="w-full min-w-[760px] border-collapse text-[13px]">
          <thead className="sticky top-0 bg-surface"><tr>{["Tool", "Where", "Change", "Rounds", "Outcome"].map(h => <th key={h} className="eyebrow border-b border-line px-3 py-2 text-left">{h}</th>)}</tr></thead>
          <tbody>
            {rows.map(e => (
              <tr key={e.tool + e.id} className="border-b border-line align-top last:border-0">
                <td className="whitespace-nowrap px-3 py-2">{e.tool}</td>
                <td className="w-40 px-3 py-2 font-mono text-xs break-all">{e.fn}{e.line ? <div className="text-muted">line {e.line} · {e.op}</div> : null}</td>
                <td className="min-w-[300px] px-3 py-2 font-mono text-xs">{changed(e.diff)}</td>
                <td className="whitespace-nowrap px-3 py-2"><span className="inline-flex gap-1">{rounds.map(r => (
                  <span key={r} title={`round ${r}`} className={clsx("inline-flex h-[18px] w-[18px] items-center justify-center rounded text-[11px] font-bold text-white",
                    e.per[r] === true ? "bg-good" : e.per[r] === false ? "bg-crit" : "bg-surface-2 text-muted")}>{e.per[r] === true ? "✓" : e.per[r] === false ? "✕" : "·"}</span>))}</span></td>
                <td className="px-3 py-2"><span className={clsx("whitespace-nowrap font-semibold", e.fate === "later" && "text-good-ink", e.fate === "alive" && "text-crit", e.fate === "k0" && "font-normal text-ink-2")}>{label(e)}</span>
                  {e.eq && <div className="mt-1 text-xs text-ink-2">Round {e.eq.round}: {e.eq.reason}</div>}</td>
              </tr>))}
            {!rows.length && <tr><td colSpan={5} className="px-3 py-6 text-center text-muted">No mutant in this group.</td></tr>}
          </tbody>
        </table>
      </Panel>
    </div>
  );
}

// ------------------------------------------------------------------ tests (diff against the previous round)

function Tests({ cur, prev }: { cur: Round; prev: Round | null }) {
  const before = prev?.tests ?? {};
  const pruned = cur.round === 0 ? cur.meta?.pruned ?? [] : (cur.meta?.batches ?? []).flatMap(b => b.pruned ?? []);
  const countTests = (c: string) => (c.match(/^\s*(?:async\s+)?def test\w*/gm) ?? []).length;
  return (
    <div className="flex flex-col gap-3">
      <Hint>{cur.round === 0 ? "The baseline suite the model wrote, after repairs." : `What round ${cur.round} added to round ${cur.round - 1}. Earlier files stay as they were.`}
        {(cur.meta?.possible_bugs ?? []).length > 0 && <> Taken out because they point at a bug in the code (see Possible bugs): <span className="font-mono">{cur.meta!.possible_bugs!.map(b => b.test).join(", ")}</span>.</>}
        {pruned.length > 0 && <> Removed because they failed on the reference code: <span className="font-mono">{pruned.join(", ")}</span>.</>}</Hint>
      {Object.entries(cur.tests).map(([name, code]) => {
        const old = before[name];
        if (old === code) return (
          <details key={name} className="rounded-lg border border-line bg-surface">
            <summary className="cursor-pointer px-3 py-2 font-mono text-[12.5px]">{name} <span className="ml-2 font-sans text-muted">unchanged · {countTests(code)} tests</span></summary>
            <div className="overflow-auto border-t border-line"><CodeLines code={code} /></div>
          </details>);
        const parts = old == null ? [{ value: code, added: true, removed: false }] : diffLines(old, code);
        let n = 0;
        const added = parts.filter(p => p.added).reduce((s, p) => s + p.value.split("\n").filter(Boolean).length, 0);
        return (
          <details key={name} open className="rounded-lg border border-line bg-surface">
            <summary className="cursor-pointer px-3 py-2 font-mono text-[12.5px]">{name}
              <span className="ml-2 font-sans font-semibold text-good-ink">{old == null ? "new file" : "changed"} · +{added} lines</span>
              <span className="ml-2 font-sans text-muted">{countTests(code)} tests</span></summary>
            <div className="overflow-auto border-t border-line font-mono text-[12.5px] leading-[1.55]">
              {parts.flatMap((p, i) => p.value.replace(/\n$/, "").split("\n").map((l, j) => {
                if (!p.removed) n++;
                return <div key={`${i}-${j}`} className={clsx("flex", old != null && p.added && "bg-[var(--hit)]", p.removed && "bg-[var(--miss)]")}>
                  <span className="w-12 shrink-0 select-none pr-2 text-right text-muted">{p.removed ? "" : n}</span>
                  <span className="whitespace-pre px-2">{old != null ? (p.added ? "+ " : p.removed ? "- " : "  ") : ""}{l}</span></div>;
              }))}
            </div>
          </details>);
      })}
    </div>
  );
}

// ------------------------------------------------------------------ the real bug (BugsInPy)

function PatchView({ patch }: { patch: string }) {
  const lines = patch.replace(/\n$/, "").split("\n");
  return (
    <pre className="max-h-[420px] overflow-auto rounded-md border border-line bg-surface font-mono text-[12px] leading-[1.55]">
      {lines.map((l, i) => {
        const kind = l.startsWith("+++") || l.startsWith("---") || l.startsWith("diff ") || l.startsWith("index ") ? "meta"
          : l.startsWith("@@") ? "hunk" : l.startsWith("+") ? "add" : l.startsWith("-") ? "del" : "ctx";
        return <div key={i} className={clsx("px-3 whitespace-pre", kind === "add" && "bg-good/15", kind === "del" && "bg-crit/15",
          kind === "hunk" && "bg-surface-2 text-muted", kind === "meta" && "font-semibold text-ink-2")}>{l || " "}</div>;
      })}
    </pre>
  );
}

function TheBug({ bug, rounds }: { bug: BugInfo; rounds: Round[] }) {
  const where = Object.entries(bug.fixed_lines).map(([f, ls]) => `${f} line${ls.length === 1 ? "" : "s"} ${ls.length > 6 ? `${ls[0]}–${ls[ls.length - 1]}` : ls.join(", ")}`);
  const verdicts = rounds.map(r => r.measure?.real_bug).filter(Boolean);
  const catcher = rounds.find(r => r.measure?.real_bug?.caught);
  return (
    <Panel className="p-4">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <h2 className="text-[15px] font-semibold">The bug</h2>
        <a href={bug.fix_url} target="_blank" rel="noreferrer" className="text-[13px] text-ink-2 underline underline-offset-2 hover:text-ink">
          the fix on GitHub ({bug.fixed_commit.slice(0, 7)})</a>
      </div>
      <dl className="mt-2 grid grid-cols-[auto_minmax(0,1fr)] gap-x-5 gap-y-1 text-[13px]">
        <dt className="text-muted">Where</dt><dd className="font-mono text-[12.5px]">{where.join("; ") || bug.files.join(", ")}</dd>
        <dt className="text-muted">Our tests</dt>
        <dd>{verdicts.length ? rounds.filter(r => r.measure?.real_bug).map((r, i) => (
          <span key={r.round}>{i > 0 && <span className="mx-1.5 text-muted">→</span>}
            <span className="text-muted">{r.round === 0 ? "start" : `round ${r.round}`}</span>{" "}
            <Verdict caught={r.measure!.real_bug!.caught} /></span>)) : "not measured yet"}</dd>
        {catcher && <><dt className="text-muted">Caught by</dt>
          <dd className="font-mono text-[12px]">{catcher.measure!.real_bug!.buggy_failing_tests.slice(0, 6).join(", ")}
            {catcher.measure!.real_bug!.buggy_failing_tests.length > 6 && <span className="font-sans text-muted"> and {catcher.measure!.real_bug!.buggy_failing_tests.length - 6} more</span>}
            <span className="ml-1 font-sans text-muted">(first round that caught it: these fail on the buggy version)</span></dd></>}
        <dt className="text-muted">BugsInPy's test</dt><dd className="font-mono text-[12px]">{bug.test_files.join(", ") || "–"}</dd>
        {bug.chunks && <><dt className="text-muted">Tested in parts</dt>
          <dd>{bug.chunks.length} parts: {bug.chunks.map(c => `${c.qualname} ${c.start}–${c.end}`).join(", ")}</dd></>}
      </dl>
      <details className="mt-3">
        <summary className="cursor-pointer text-[13px] font-semibold">What the fix changed <span className="font-normal text-muted">(red: buggy version, green: fixed version)</span></summary>
        <div className="mt-2"><PatchView patch={bug.patch} /></div>
        <Hint className="mt-2">The model never sees this. It only gets the fixed code, writes tests that pass on it, and we then run those tests on the buggy version.</Hint>
      </details>
    </Panel>
  );
}

// ------------------------------------------------------------------ the conversation with the model

function Conversation({ id, round }: { id: string; round: number }) {
  const q = useQuery({ queryKey: ["conversation", id, round], queryFn: () => api.conversation(id, round), retry: false });
  return (
    <section className="mt-6">
      <h3 className="mb-1.5 text-[13.5px] font-semibold">Conversation with the model</h3>
      <Hint className="mb-2">Each request sent this round and the model's full answer. The model (qwen2.5-coder) doesn't reason before answering:
        its answer is the test file, plus comments where it decided a mutant can't be caught.</Hint>
      {q.isLoading ? <Hint>Loading…</Hint> : q.error ? (
        <Hint>Not saved for this round. Conversations of feedback rounds are kept from 26 November on; earlier rounds kept only the tests
          they produced (see the Tests tab).</Hint>
      ) : (
        <div className="flex flex-col gap-2">
          {(q.data ?? []).map((x, i) => {
            const user = x.request.filter(m => m.role === "user").at(-1)?.content ?? "";
            const system = x.request.find(m => m.role === "system")?.content;
            return (
              <details key={i} className="rounded-md border border-line bg-surface">
                <summary className="flex cursor-pointer flex-wrap items-baseline gap-x-3 px-3 py-2 text-[13px]">
                  <b className="font-semibold">{x.label}</b>
                  <span className="text-xs text-muted">temperature {x.temperature ?? "–"}{x.finish_reason && x.finish_reason !== "stop" ? ` · answer ${x.finish_reason === "loop" ? "stopped: it was repeating itself" : x.finish_reason === "length" ? "cut at the length limit" : x.finish_reason}` : ""}</span>
                </summary>
                <div className="grid gap-3 border-t border-line p-3 lg:grid-cols-2">
                  <div className="min-w-0">
                    <Eyebrow className="mb-1">Sent to the model</Eyebrow>
                    {system && <details className="mb-1.5"><summary className="cursor-pointer text-xs text-muted">system prompt (same every time)</summary>
                      <pre className="mt-1 max-h-60 overflow-auto rounded bg-surface-2 p-2 font-mono text-[11.5px] whitespace-pre-wrap">{system}</pre></details>}
                    <pre className="max-h-[480px] overflow-auto rounded bg-surface-2 p-2 font-mono text-[11.5px] whitespace-pre-wrap">{user}</pre>
                  </div>
                  <div className="min-w-0">
                    <Eyebrow className="mb-1">The model's answer</Eyebrow>
                    <pre className="max-h-[480px] overflow-auto rounded bg-surface-2 p-2 font-mono text-[11.5px] whitespace-pre-wrap">{x.reply}</pre>
                  </div>
                </div>
              </details>);
          })}
        </div>
      )}
    </section>
  );
}

// ------------------------------------------------------------------ what the model did this round

function Model({ r }: { r: Round }) {
  const m = r.meta ?? { round: r.round };
  const th = "eyebrow border-b border-line px-3 py-2 text-left";
  return (
    <div className="flex flex-col gap-5 text-[13px]">
      <dl className="grid w-fit grid-cols-[auto_auto] gap-x-6 gap-y-1">
        <dt className="text-muted">Status</dt><dd>{m.status ?? "–"}</dd>
        <dt className="text-muted">Model</dt><dd>{m.model ?? "–"}</dd>
        <dt className="text-muted">Tokens</dt><dd className="tnum">{(m.tokens ?? 0).toLocaleString()}</dd>
        {m.seconds != null && <><dt className="text-muted">Time</dt><dd>{duration(m.seconds)}</dd></>}
        {m.feedback && <><dt className="text-muted">Fed back</dt><dd>{m.feedback.includes("coverage") ? "surviving mutants and coverage gaps" : "surviving mutants"}</dd></>}
      </dl>
      {r.round === 0 ? (
        <Panel className="overflow-auto"><table className="w-full">
          <thead><tr><th className={th}>Step</th><th className={th}>Tokens in / out</th><th className={clsx(th, "text-right")}>Passed</th><th className={clsx(th, "text-right")}>Failed</th><th className={clsx(th, "text-right")}>Time</th></tr></thead>
          <tbody>{(m.steps ?? []).map((s, i) => (
            <tr key={i} className="border-b border-line last:border-0"><td className="px-3 py-1.5">{s.kind}{s.result ? ` (${s.result})` : ""}</td>
              <td className="px-3 py-1.5 tnum">{(s.usage?.prompt_tokens ?? 0).toLocaleString()} / {(s.usage?.completion_tokens ?? 0).toLocaleString()}</td>
              <td className="px-3 py-1.5 text-right tnum">{s.passed ?? "–"}</td><td className="px-3 py-1.5 text-right tnum">{(s.failed ?? 0) + (s.errors ?? 0)}</td>
              <td className="px-3 py-1.5 text-right tnum">{duration(s.seconds)}</td></tr>))}</tbody></table></Panel>
      ) : (
        <>
          <Hint>{m.survivors_sent ?? 0} surviving mutants (both tools, duplicates merged) sent in {(m.batches ?? []).length} batch(es).</Hint>
          <Panel className="overflow-auto"><table className="w-full">
            <thead><tr><th className={th}>File</th><th className={th}>Mutants sent</th><th className={th}>Status</th><th className={clsx(th, "text-right")}>Tests added</th><th className={th}>Removed</th></tr></thead>
            <tbody>{(m.batches ?? []).map(b => (
              <tr key={b.file} className="border-b border-line last:border-0"><td className="px-3 py-1.5 font-mono text-xs">{b.file}</td>
                <td className="px-3 py-1.5 font-mono text-xs">{b.survivors.join(" ") || "coverage only"}</td><td className="px-3 py-1.5">{b.status}</td>
                <td className="px-3 py-1.5 text-right tnum">{b.tests_added ?? 0}</td><td className="px-3 py-1.5 font-mono text-xs">{(b.pruned ?? []).join(", ") || "–"}</td></tr>))}</tbody></table></Panel>
          {m.coverage_gaps_sent && <section><h3 className="mb-1.5 font-semibold">Coverage gaps sent</h3>
            <Panel className="p-3"><pre className="whitespace-pre-wrap font-mono text-xs">{m.coverage_gaps_sent}</pre></Panel></section>}
          {(m.equivalent ?? []).length > 0 && <section><h3 className="mb-1.5 font-semibold">Equivalence claims</h3>
            <Hint className="mb-2">The model wrote no test for these and said they can't be detected. Check them by hand; the scores keep them as survivors.</Hint>
            <Panel className="overflow-auto"><table className="w-full"><tbody>{m.equivalent!.map(q => {
              const s = m.survivors?.find(s => s.sid === q.sid);
              return <tr key={q.sid} className="border-b border-line align-top last:border-0"><td className="px-3 py-2 font-mono text-xs">{q.sid}</td>
                <td className="w-1/2 px-3 py-2 font-mono text-xs">{changed(s?.diff)}</td><td className="px-3 py-2">{q.reason}</td></tr>;
            })}</tbody></table></Panel></section>}
        </>
      )}
    </div>
  );
}
