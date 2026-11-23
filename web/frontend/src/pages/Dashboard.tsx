import { useQuery } from "@tanstack/react-query";
import {
  createColumnHelper, flexRender, getCoreRowModel, getSortedRowModel, useReactTable, type SortingState,
} from "@tanstack/react-table";
import clsx from "clsx";
import { ArrowDown, ArrowUp, RefreshCw } from "lucide-react";
import { useEffect, useMemo, useState, type ReactNode } from "react";
import { useNavigate } from "react-router-dom";
import { api, type DashRound, type DashRow } from "../api";
import { AgreementScatter, CostBars, TrendChart, type AgreePoint, type CostRow, type TrendPoint } from "../components/charts";
import { Button, Delta, ErrorText, Hint, Panel, SelectField, Segmented, Stat, TabPanel, Tabs, Verdict } from "../components/ui";
import { delta, duration, pct, statusText } from "../lib/format";
import FaultLoc from "./FaultLoc";

const first = (r: DashRow) => r.rounds.find(x => x.measured);
const last = (r: DashRow) => [...r.rounds].reverse().find(x => x.measured);
const maxRound = (r: DashRow) => last(r)?.round ?? -1;

type Stage = "untestable" | "done" | "running" | "partial" | "waiting";
interface Progress { planned: number; running: string | null }
function stage(r: DashRow, p: Progress): Stage {
  if (!first(r)) return "untestable";
  if (r.source === "web" || maxRound(r) >= p.planned) return "done";
  if (r.name === p.running) return "running";
  return maxRound(r) > 0 ? "partial" : "waiting";
}

interface Filters { source: "overnight" | "web" | "both"; project: string; bug: "all" | "caught" | "missed" | "nosuite"; size: string }
const DEFAULT: Filters = { source: "overnight", project: "all", bug: "all", size: "all" };

function useStored<T>(key: string, init: T): [T, (v: T) => void] {
  const [v, setV] = useState<T>(() => {
    try { return { ...init, ...JSON.parse(localStorage.getItem(key) || "{}") }; } catch { return init; }
  });
  useEffect(() => { try { localStorage.setItem(key, JSON.stringify(v)); } catch { /* private window */ } }, [key, v]);
  return [v, setV];
}

function applyFilters(rows: DashRow[], f: Filters) {
  return rows.filter(r => {
    if (f.source !== "both" && r.source !== f.source) return false;
    if (f.project !== "all" && r.project !== f.project) return false;
    const L = last(r);
    if (f.bug === "caught" && !L?.caught) return false;
    if (f.bug === "missed" && L?.caught !== false) return false;
    if (f.bug === "nosuite" && first(r)) return false;
    if (f.size !== "all") {
      if (r.target_lines == null) return false;
      const [a, b] = f.size.split("-").map(Number);
      if (r.target_lines < a || (b && r.target_lines > b)) return false;
    }
    return true;
  });
}

export default function Dashboard() {
  const { data, error, isFetching, refetch } = useQuery({ queryKey: ["dashboard"], queryFn: api.dashboard, refetchInterval: 60_000 });
  const [f, setF] = useStored<Filters>("dash.filters", DEFAULT);
  const [tab, setTab] = useState("table");
  const rows = useMemo(() => (data ? applyFilters(data.rows, f) : []), [data, f]);
  if (error) return <ErrorText>{String(error)}</ErrorText>;
  if (!data) return <Hint>Loading results…</Hint>;
  const projects = [...new Set(data.rows.filter(r => f.source === "both" || r.source === f.source).map(r => r.project))].sort();
  const lim = data.limit_lines;
  const prog: Progress = { planned: data.planned_rounds ?? 2, running: data.in_progress ?? null };

  const storyRows = data.rows.filter(r => f.source === "both" || r.source === f.source);

  return (
    <div className="flex flex-col gap-8">
      <div className="flex flex-col gap-3">
        <div className="flex flex-wrap items-baseline gap-x-4 gap-y-1">
          <h1 className="text-xl font-semibold tracking-tight">Results</h1>
          <span className="text-[13px] text-muted">updated {new Date(data.generated * 1000).toLocaleTimeString()}</span>
          <Button small onClick={() => refetch()} disabled={isFetching}><RefreshCw size={13} className={clsx(isFetching && "animate-spin")} />Refresh</Button>
        </div>
        <RunProgress rows={storyRows} prog={prog} />
        <HowItWorks planned={prog.planned} />
      </div>

      <section className="flex flex-col gap-3">
        <h2 className="text-[17px] font-semibold tracking-tight">Did sending back what the tests missed help?</h2>
        <Story rows={storyRows} prog={prog} />
      </section>

      <section className="flex flex-col gap-4">
        <div className="flex flex-wrap items-baseline gap-x-3">
          <h2 className="text-[17px] font-semibold tracking-tight">Every bug</h2>
          <span className="text-[13px] text-muted">{rows.length} of {data.rows.length} shown</span>
        </div>
      <div className="flex flex-wrap gap-4">
        <SelectField label="Source" value={f.source} onChange={v => setF({ ...f, source: v, project: "all" })}
          options={[["overnight", "Batch run (BugsInPy)"], ["web", "Website runs"], ["both", "Both"]]} />
        <SelectField label="Project" value={f.project} onChange={v => setF({ ...f, project: v })}
          options={[["all", "All"], ...projects.map(p => [p, p] as [string, string])]} />
        <SelectField label="Real bug" value={f.bug} onChange={v => setF({ ...f, bug: v })}
          options={[["all", "All"], ["caught", "Caught now"], ["missed", "Missed now"], ["nosuite", "Couldn't be tested"]]} />
        <SelectField label="Target size" value={f.size} onChange={v => setF({ ...f, size: v })}
          options={[["all", "Any"], ["1-20", "1–20 lines"], ["21-50", "21–50 lines"], [`51-${lim}`, `51–${lim} lines`], [`${lim + 1}-`, `over ${lim} lines`]]} />
      </div>

      <Tabs value={tab} onChange={setTab}
        tabs={[["table", "Start vs after, per bug"], ["agree", "Do the two mutation tools agree?"], ["cost", "Time spent"], ["fail", "Where it fails"], ["faultloc", "Bonus: finding the bug"]]}>
        <TabPanel value="table"><BeforeAfter rows={rows} prog={prog} /></TabPanel>
        <TabPanel value="agree"><Agreement rows={rows} /></TabPanel>
        <TabPanel value="cost"><Cost rows={rows} /></TabPanel>
        <TabPanel value="fail"><Failures rows={rows} /></TabPanel>
        <TabPanel value="faultloc"><FaultLoc project={f.project} /></TabPanel>
      </Tabs>
      </section>
    </div>
  );
}

// ------------------------------------------------------------------ how it works

function HowItWorks({ planned }: { planned: number }) {
  const [open, setOpen] = useState(() => { try { return localStorage.getItem("dash.how") !== "closed"; } catch { return true; } });
  const toggle = () => { const v = !open; setOpen(v); try { localStorage.setItem("dash.how", v ? "open" : "closed"); } catch { /* private window */ } };
  const steps: [string, ReactNode][] = [
    ["The model writes tests", <>A local model (qwen2.5-coder 7B) reads one function from a real project and writes pytest tests for it.</>],
    ["We measure them", <><b className="font-semibold">Coverage</b>: which lines and if/else sides the tests run.{" "}
      <b className="font-semibold">Mutants</b>: we plant small fake bugs (<code className="font-mono text-[12px]">&lt;</code> becomes{" "}
      <code className="font-mono text-[12px]">&lt;=</code>, <code className="font-mono text-[12px]">+</code> becomes <code className="font-mono text-[12px]">-</code>…)
      and count how many make a test fail. Two tools do this: mutmut and Cosmic Ray.</>],
    ["We send back what was missed", <>The fake bugs no test noticed, and the lines no test ran, go back to the model with a request to add tests.</>],
    [`Repeat, ${planned} rounds`, <>Then the <b className="font-semibold">real bug</b> check: the suite is run on the buggy version from BugsInPy.
      If a test fails there and passes on the fixed version, the bug is caught.</>],
  ];
  return (
    <Panel className="px-4 py-3">
      <button type="button" onClick={toggle} className="flex w-full items-center justify-between text-left text-[13.5px] font-semibold">
        How this works <span className="text-xs font-normal text-muted">{open ? "hide" : "show"}</span>
      </button>
      {open && <ol className="mt-3 grid gap-4 md:grid-cols-4">
        {steps.map(([t, d], i) => (
          <li key={t} className="text-[13px] leading-relaxed">
            <div className="mb-1 font-semibold"><span className="tnum mr-1.5 text-muted">{i + 1}</span>{t}</div>
            <div className="text-ink-2">{d}</div>
          </li>))}
      </ol>}
    </Panel>
  );
}

// ------------------------------------------------------------------ headline numbers

function BugList({ rows }: { rows: DashRow[] }) {
  const navigate = useNavigate();
  return <>{rows.map((r, i) => (
    <span key={r.name}>{i > 0 && ", "}
      <button type="button" className="font-semibold underline decoration-line underline-offset-2 hover:decoration-ink"
        onClick={() => r.id && navigate(`/run/${encodeURIComponent(r.id)}`)}>{r.name}</button></span>))}</>;
}

function RunProgress({ rows, prog }: { rows: DashRow[]; prog: Progress }) {
  const batch = rows.filter(r => r.source === "overnight");
  const testable = batch.filter(r => first(r));
  if (!testable.length) return null;
  const st = batch.map(r => stage(r, prog));
  const count = (s: Stage) => st.filter(x => x === s).length;
  const parts: [Stage, string][] = [["done", "bg-good"], ["running", "bg-accent"], ["partial", "bg-accent/50"], ["waiting", "bg-line"]];
  const finished = count("done") === testable.length;
  return (
    <Panel className="px-4 py-3">
      <div className="text-[13.5px]">
        {finished ? <><b className="font-semibold">Batch run finished:</b> all {testable.length} testable bugs have had their {prog.planned} rounds.</> : <>
          <b className="font-semibold">Batch run in progress:</b> {count("done")} of {testable.length} bugs have had their {prog.planned} rounds
          {prog.running && batch.some(r => r.name === prog.running) && <>; working on <b className="font-semibold">{prog.running}</b> now</>}
          {count("waiting") > 0 && <>; {count("waiting")} waiting</>}.</>}
        {count("untestable") > 0 && <span className="text-muted"> {count("untestable")} more couldn't be tested (listed at the bottom).</span>}
      </div>
      <div className="mt-2 flex h-1.5 overflow-hidden rounded-full bg-surface-2" aria-hidden>
        {parts.map(([s, c]) => count(s) > 0 && <div key={s} className={c} style={{ width: `${(100 * count(s)) / testable.length}%` }} />)}
      </div>
    </Panel>
  );
}

type MetricKey = "mutmut" | "cosmic_ray" | "line" | "branch";
const METRICS: [MetricKey, string, string][] = [
  ["mutmut", "Fake bugs caught (mutmut)", "of the planted fake bugs made a test fail"],
  ["cosmic_ray", "Fake bugs caught (Cosmic Ray)", "of the planted fake bugs made a test fail"],
  ["line", "Lines run", "of the function's lines ran during the tests"],
  ["branch", "If/else sides run", "of the if/else sides were taken during the tests"],
];

function Story({ rows, prog }: { rows: DashRow[]; prog: Progress }) {
  const navigate = useNavigate();
  const [k, setK] = useState<MetricKey>("mutmut");
  const testable = rows.filter(r => first(r));
  const done = testable.filter(r => maxRound(r) > 0 && stage(r, prog) === "done");   // every planned round measured
  const partway = testable.filter(r => maxRound(r) > 0 && stage(r, prog) !== "done");
  if (!testable.length) return <Hint>Nothing measured yet.</Hint>;
  if (!done.length) return <Hint>No bug has finished its feedback rounds yet; this fills in as the run goes.</Hint>;

  const R = Array.from({ length: prog.planned + 1 }, (_, i) => i);
  const avg = (xs: number[]) => xs.reduce((s, x) => s + x, 0) / xs.length;
  // Value after round i; a bug that stopped early (nothing left to improve) keeps its last value.
  const at = <K extends keyof DashRound>(r: DashRow, i: number, key: K) => {
    let v: DashRound[K] | undefined;
    for (const x of r.rounds) if (x.measured && x.round <= i && x[key] != null) v = x[key];
    return v;
  };
  const avgAt = (key: MetricKey, i: number) => {
    const vs = done.map(r => at(r, i, key)).filter((v): v is number => typeof v === "number");
    return vs.length ? avg(vs) : null;
  };
  const caughtAt = (i: number) => done.filter(r => at(r, i, "caught") === true);
  const testsAt = (i: number) => done.reduce((s, r) => s + ((at(r, i, "tests") as number | undefined) ?? 0), 0);
  const trend: TrendPoint[] = R.map(i => ({ round: i, mutmut: avgAt("mutmut", i), cosmic_ray: avgAt("cosmic_ray", i), line: avgAt("line", i), branch: avgAt("branch", i) }));
  const withBug = done.filter(r => last(r)!.caught != null);
  const roundName = (i: number) => (i === 0 ? "start" : `after round ${i}`);
  const short = (i: number) => (i === 0 ? "start" : `round ${i}`);
  const arrows = (vals: ReactNode[]) => vals.map((v, i) => <span key={i}>{i > 0 && " → "}<b className="font-semibold">{v}</b></span>);
  const allBug = testable.filter(r => last(r)!.caught != null);
  const gained = allBug.filter(r => !first(r)!.caught && last(r)!.caught);
  const lost = allBug.filter(r => first(r)!.caught && !last(r)!.caught);
  const label = METRICS.find(m => m[0] === k)!;
  const shown = done.map(r => ({ r, vs: R.map(i => at(r, i, k)).filter((v): v is number => typeof v === "number") }))
    .filter(x => x.vs.length)
    .sort((x, y) => (y.vs[y.vs.length - 1] - y.vs[0]) - (x.vs[x.vs.length - 1] - x.vs[0]) || x.r.name.localeCompare(y.r.name, undefined, { numeric: true }));
  const dot = (i: number) => (i === 0 ? "border-2 border-muted bg-surface" : i === prog.planned ? "bg-good" : "bg-good/45");
  const th = "eyebrow border-b border-line px-3 py-2 text-right align-bottom whitespace-nowrap";
  const waiting = testable.length - done.length - partway.length;

  return (
    <div className="flex flex-col gap-4">
      <p className="max-w-3xl text-[15px] leading-relaxed">
        {done.length} {done.length === 1 ? "bug has" : "bugs have"} finished all {prog.planned} feedback rounds.
        The share of planted fake bugs their tests caught (mutmut) went {arrows(R.map(i => pct(avgAt("mutmut", i))))} ({R.map(short).join(" → ")}).
        {withBug.length > 0 && <> The real bug was caught in {arrows(R.map(i => caughtAt(i).length))} of {withBug.length}.</>}
        {partway.length > 0 && <span className="text-muted"> {partway.map(r => r.name).join(", ")} {partway.length === 1 ? "is" : "are"} part-way and left out until finished.</span>}
        {waiting > 0 && <span className="text-muted"> {waiting} more {waiting === 1 ? "is" : "are"} waiting.</span>}
      </p>

      <div className="grid gap-4 xl:grid-cols-[minmax(0,1fr)_minmax(0,1fr)]">
        <Panel className="px-4 py-4">
          <div className="mb-2 text-[13.5px]"><b className="font-semibold">Average after each round</b><span className="text-muted"> · {done.length} finished bugs</span></div>
          <TrendChart data={trend} />
        </Panel>
        <Panel className="overflow-auto">
          <div className="px-4 pt-4 pb-2 text-[13.5px]"><b className="font-semibold">What each round added</b><span className="text-muted"> · change in the average, in points</span></div>
          <table className="w-full text-[13px]">
            <thead><tr><th className={clsx(th, "text-left")}>&nbsp;</th><th className={th}>Fake bugs<br />mutmut</th><th className={th}>Fake bugs<br />Cosmic Ray</th>
              <th className={th}>Lines<br />run</th><th className={th}>If/else<br />sides</th><th className={th}>Tests<br />added</th></tr></thead>
            <tbody>
              {R.slice(1).map(i => (
                <tr key={i} className="border-b border-line last:border-0">
                  <td className="px-3 py-2 font-semibold whitespace-nowrap">Round {i}</td>
                  {METRICS.map(([key]) => {
                    const a = avgAt(key, i - 1), b = avgAt(key, i);
                    return <td key={key} className="px-3 py-2 text-right"><Delta value={a != null && b != null ? delta(b, a) : null} unit="" /></td>;
                  })}
                  <td className="px-3 py-2 text-right tnum">+{testsAt(i) - testsAt(i - 1)}</td>
                </tr>))}
            </tbody>
          </table>
          {R.slice(1).some(i => caughtAt(i).length !== caughtAt(i - 1).length) && (
            <div className="border-t border-line px-3 py-2 text-[12.5px] text-ink-2">
              {R.slice(1).map(i => {
                const now = caughtAt(i).filter(r => !caughtAt(i - 1).includes(r));
                return now.length ? <div key={i}>Real bug newly caught in round {i}: <BugList rows={now} /></div> : null;
              })}
            </div>)}
        </Panel>
      </div>

      <div className="grid grid-cols-[repeat(auto-fill,minmax(168px,1fr))] gap-2.5">
        {METRICS.map(([key, title]) => {
          const a = avgAt(key, 0), b = avgAt(key, prog.planned);
          return <Stat key={key} label={title} value={pct(b)} delta={a != null && b != null ? <Delta value={delta(b, a)} /> : undefined}
            note={R.slice(0, -1).map(i => `${short(i)} ${pct(avgAt(key, i))}`).join(" · ")} />;
        })}
        {withBug.length > 0 && <Stat label="Real bugs caught" value={`${caughtAt(prog.planned).length} of ${withBug.length}`}
          delta={<Delta value={caughtAt(prog.planned).length - caughtAt(0).length} unit="" />}
          note={R.slice(0, -1).map(i => `${short(i)} ${caughtAt(i).length}`).join(" · ")} />}
      </div>

      <Panel className="px-4 py-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="text-[13.5px]"><b className="font-semibold">Per bug, round by round</b>
            <span className="text-muted"> · share {label[2]}</span></div>
          <Segmented value={k} onChange={setK} options={METRICS.map(([key, t]) => [key, t.replace("Fake bugs caught ", "Fake bugs ")] as [MetricKey, string])} />
        </div>
        <div className="mt-3 flex flex-wrap items-center gap-4 text-xs text-muted">
          {R.map(i => <span key={i} className="inline-flex items-center gap-1.5"><span className={clsx("h-2.5 w-2.5 rounded-full", dot(i))} />{roundName(i)}</span>)}
        </div>
        <ul className="mt-2">
          {shown.map(({ r, vs }) => {
            const a = vs[0], b = vs[vs.length - 1], lo = Math.min(...vs), hi = Math.max(...vs), d = delta(b, a) ?? 0;
            return (
              <li key={r.name}>
                <button type="button" onClick={() => r.id && navigate(`/run/${encodeURIComponent(r.id)}`)}
                  className="grid w-full grid-cols-[110px_minmax(0,1fr)_150px] items-center gap-3 rounded px-1 py-1.5 text-left hover:bg-surface-2 sm:grid-cols-[150px_minmax(0,1fr)_170px]">
                  <span className="truncate text-[13px] font-semibold">{r.name}</span>
                  <span className="relative h-4">
                    <span className="absolute inset-x-0 top-1/2 h-px -translate-y-1/2 bg-line" />
                    <span className={clsx("absolute top-1/2 h-[3px] -translate-y-1/2 rounded", d >= 0 ? "bg-good/50" : "bg-crit/50")}
                      style={{ left: `${lo}%`, width: `${hi - lo}%` }} />
                    {vs.map((v, i) => <span key={i} title={`${roundName(i)}: ${pct(v)}`}
                      className={clsx("absolute top-1/2 h-2.5 w-2.5 -translate-x-1/2 -translate-y-1/2 rounded-full", dot(i))} style={{ left: `${v}%` }} />)}
                  </span>
                  <span className="tnum text-right text-[13px] whitespace-nowrap">
                    {vs.map((v, i) => <span key={i}>{i > 0 && <span className="mx-0.5 text-muted">→</span>}
                      <span className={i === vs.length - 1 ? "font-semibold" : "text-muted"}>{Math.round(v)}</span></span>)}%
                    <span className={clsx("ml-1.5 inline-block w-9 text-xs", d > 0 ? "text-good-ink" : d < 0 ? "text-crit" : "text-muted")}>{d > 0 ? `+${Math.round(d)}` : d < 0 ? `−${Math.round(-d)}` : "same"}</span>
                  </span>
                </button>
              </li>);
          })}
        </ul>
        <div className="mt-1 grid grid-cols-[110px_minmax(0,1fr)_150px] gap-3 px-1 text-[11px] text-muted sm:grid-cols-[150px_minmax(0,1fr)_170px]">
          <span /><span className="flex justify-between"><span>0%</span><span>50%</span><span>100%</span></span><span />
        </div>
      </Panel>

      {allBug.length > 0 && (
        <Panel className="px-4 py-3 text-[13.5px]">
          <b className="font-semibold">Real bugs, counting all {allBug.length} testable bugs:</b> caught {allBug.filter(r => first(r)!.caught).length} at
          the start, {allBug.filter(r => last(r)!.caught).length} now.
          {gained.length > 0 && <> Caught only after the rounds: <BugList rows={gained} />.</>}
          {lost.length > 0 && <> Caught at the start but not any more: <BugList rows={lost} />.</>}
          <div className="mt-1 text-xs text-muted">A real bug is caught when a test fails on the buggy version and passes on the fixed one.</div>
        </Panel>
      )}
    </div>
  );
}

// ------------------------------------------------------------------ before / after table

/** The value after each measured round: start → round 1 → round 2, then the total change. */
function Rounds({ r, k, unit = "%" }: { r: DashRow; k: "line" | "branch" | "mutmut" | "cosmic_ray" | "tests"; unit?: string }) {
  const vs = r.rounds.filter(x => x.measured).map(x => x[k]).filter((v): v is number => typeof v === "number");
  if (!vs.length) return <span className="text-muted">–</span>;
  const d = delta(vs[vs.length - 1], vs[0]);
  if (!d && vs.every(v => v === vs[0])) return <span className="tnum">{vs[0]}{unit}</span>;
  return (
    <span className="tnum whitespace-nowrap">
      {vs.map((v, i) => <span key={i}>{i > 0 && <span className="mx-0.5 text-muted">→</span>}
        <span className={i === vs.length - 1 ? "font-semibold" : "text-muted"}>{v}</span></span>)}{unit}
      {!!d && <span className={clsx("ml-1.5 text-xs", d > 0 ? "text-good-ink" : "text-crit")}>{d > 0 ? "+" : "−"}{Math.abs(d)}</span>}
    </span>
  );
}

const col = createColumnHelper<DashRow>();
const lastVal = (k: keyof DashRound) => (r: DashRow) => { const v = last(r)?.[k]; return typeof v === "number" ? v : typeof v === "boolean" ? +v : -1; };

const STAGE_TEXT: Record<Stage, string> = { untestable: "–", done: "done", running: "in progress", partial: "part-way", waiting: "waiting" };

function Head({ title, sub }: { title: string; sub: string }) {
  return <span className="inline-flex flex-col"><span>{title}</span>
    <span className="mt-0.5 font-sans text-[11px] font-normal normal-case tracking-normal text-muted">{sub}</span></span>;
}

function BeforeAfter({ rows, prog }: { rows: DashRow[]; prog: Progress }) {
  const navigate = useNavigate();
  const [sorting, setSorting] = useState<SortingState>([]);
  const testable = useMemo(() => rows.filter(r => first(r)), [rows]);
  const setAside = rows.filter(r => !first(r));
  const metric = (k: "line" | "branch" | "mutmut" | "cosmic_ray", title: string, sub: string) =>
    col.accessor(lastVal(k), { id: k, header: () => <Head title={title} sub={sub} />, sortUndefined: "last",
      cell: c => <Rounds r={c.row.original} k={k} /> });
  const stageOrder: Stage[] = ["done", "running", "partial", "waiting", "untestable"];
  const columns = [
    col.accessor(r => `${r.project} ${String(r.bug ?? 0).padStart(4, "0")} ${r.name}`, { id: "name", header: () => <Head title="Bug" sub="function under test" />,
      cell: c => <div><span className="font-semibold">{c.row.original.name}</span>
        <div className="max-w-64 truncate font-mono text-xs text-muted">{c.row.original.targets.map(t => t.split(":")[1]).join(", ")}</div></div> }),
    col.accessor(r => r.target_lines ?? -1, { id: "lines", header: () => <Head title="Lines" sub="function size" />,
      cell: c => <span className="tnum">{c.row.original.target_lines ?? "–"}</span> }),
    metric("line", "Lines run", "line coverage"), metric("branch", "If/else sides", "branch coverage"),
    metric("mutmut", "Fake bugs · mutmut", "caught"), metric("cosmic_ray", "Fake bugs · Cosmic Ray", "caught"),
    col.accessor(lastVal("caught"), { id: "caught", header: () => <Head title="Real bug" sub="caught?" />, cell: c => {
      const vs = c.row.original.rounds.filter(x => x.measured).map(x => x.caught);
      if (vs.every(v => v === vs[0])) return <Verdict caught={vs[0]} />;
      return <span className="inline-flex items-center gap-1">{vs.map((v, i) => <span key={i} className="inline-flex items-center gap-1">
        {i > 0 && <span className="text-muted">→</span>}<Verdict caught={v} label={i === vs.length - 1} /></span>)}</span>;
    } }),
    col.accessor(lastVal("tests"), { id: "tests", header: () => <Head title="Tests" sub="test functions" />,
      cell: c => <Rounds r={c.row.original} k="tests" unit="" /> }),
    col.accessor(r => stageOrder.indexOf(stage(r, prog)), { id: "rounds", header: () => <Head title="Rounds" sub={`of ${prog.planned}`} />,
      cell: c => {
        const r = c.row.original, s = stage(r, prog);
        if (r.source === "web") return <span className="text-xs text-ink-2">{maxRound(r)} done</span>;
        return <span className={clsx("text-xs", s === "done" ? "text-ink-2" : s === "running" ? "font-semibold text-ink" : "text-muted")}>
          {s === "partial" ? `${maxRound(r)} of ${prog.planned}` : STAGE_TEXT[s]}</span>;
      } }),
  ];
  const table = useReactTable({ data: testable, columns, state: { sorting }, onSortingChange: setSorting,
    getCoreRowModel: getCoreRowModel(), getSortedRowModel: getSortedRowModel() });
  const groups = Object.entries(setAside.reduce<Record<string, DashRow[]>>((g, r) => ((g[r.status] ||= []).push(r), g), {}))
    .sort((a, b) => b[1].length - a[1].length);

  return (
    <div>
      <Hint className="mb-2">Each cell shows the value <b className="font-semibold text-ink-2">at the start → after round 1 → after round 2</b>, then the total change in points.
        A single number means it didn't change (or the bug's rounds haven't run yet; see the last column). Click a column to sort, a row to see its tests and mutants.</Hint>
      <Panel className="overflow-auto">
        <table className="w-full border-collapse text-[13px]">
          <thead className="sticky top-0 bg-surface">
            {table.getHeaderGroups().map(hg => (
              <tr key={hg.id}>{hg.headers.map(h => (
                <th key={h.id} onClick={h.column.getToggleSortingHandler()}
                  className={clsx("eyebrow cursor-pointer select-none border-b border-line px-3 py-2 align-bottom text-left whitespace-nowrap hover:text-ink", h.id !== "name" && "text-right")}>
                  {flexRender(h.column.columnDef.header, h.getContext())}
                  {h.column.getIsSorted() === "asc" && <ArrowUp size={11} className="ml-1 inline" />}
                  {h.column.getIsSorted() === "desc" && <ArrowDown size={11} className="ml-1 inline" />}
                </th>
              ))}</tr>
            ))}
          </thead>
          <tbody>
            {table.getRowModel().rows.map(row => {
              const r = row.original;
              return (
                <tr key={row.id} onClick={() => r.id && navigate(`/run/${encodeURIComponent(r.id)}`)}
                  className={clsx("border-b border-line last:border-0", r.id && "cursor-pointer hover:bg-surface-2")}>
                  {row.getVisibleCells().map(c => (
                    <td key={c.id} className={clsx("px-3 py-2 align-top", c.column.id !== "name" && "text-right")}>
                      {flexRender(c.column.columnDef.cell, c.getContext())}
                    </td>
                  ))}
                </tr>
              );
            })}
            {!testable.length && <tr><td colSpan={9} className="px-3 py-6 text-center text-muted">
              {setAside.length ? "No testable bug matches these filters; the ones that couldn't be tested are listed below." : "Nothing matches these filters."}</td></tr>}
          </tbody>
        </table>
      </Panel>

      {setAside.length > 0 && (
        <details className="group mt-4" open={!testable.length}>
          <summary className="cursor-pointer select-none text-[13.5px] font-semibold">
            Couldn't be tested in this pilot <span className="font-normal text-muted">{setAside.length}</span>
          </summary>
          <Panel className="mt-2"><table className="w-full text-[13px]"><tbody>
            {groups.map(([st, rs]) => (
              <tr key={st} className="border-b border-line last:border-0">
                <td className="w-64 px-3 py-2 align-top"><div className="font-semibold">{statusText(st)}</div>
                  <div className="text-xs text-muted">{SET_ASIDE_WHY[st] ?? `${rs.length} ${rs.length === 1 ? "bug" : "bugs"}`}</div></td>
                <td className="px-3 py-2"><div className="flex flex-wrap gap-1.5">{rs.map(r => (
                  <span key={r.name} title={r.error ?? r.targets.map(t => t.split(":")[1]).join(", ")} className="rounded border border-line px-1.5 py-0.5 text-xs">
                    {r.name}{r.target_lines ? <span className="ml-1 text-muted">{r.target_lines} lines</span> : null}
                  </span>))}</div></td>
              </tr>))}
          </tbody></table></Panel>
        </details>
      )}
    </div>
  );
}

const SET_ASIDE_WHY: Record<string, string> = {
  too_large: "The function is too long for the 7B model in one request; would need splitting.",
  empty: "Every test the model wrote failed on the fixed code, so there was nothing to measure.",
  no_target: "The fix doesn't change a function we can test.",
};

// ------------------------------------------------------------------ tool agreement

function Agreement({ rows }: { rows: DashRow[] }) {
  const navigate = useNavigate();
  const [which, setWhich] = useState<"first" | "last">("last");
  const pts: AgreePoint[] = rows.flatMap(r => {
    const m = which === "first" ? first(r) : last(r);
    if (!m || m.mutmut == null || m.cosmic_ray == null) return [];
    return [{ name: r.name, mutmut: m.mutmut, cosmic_ray: m.cosmic_ray, id: r.id, far: Math.abs(m.mutmut - m.cosmic_ray) >= 15,
      mm: `${pct(m.mutmut)} (${m.mm_killed}/${m.mm_total})`, cr: `${pct(m.cosmic_ray)} (${m.cr_killed}/${m.cr_total})` }];
  });
  const gaps = pts.map(p => Math.abs(p.mutmut - p.cosmic_ray));
  return (
    <div className="grid gap-4 lg:grid-cols-[minmax(0,1fr)_280px]">
      <div>
        <Segmented value={which} onChange={setWhich} options={[["first", "Round 0"], ["last", "Last round"]]} />
        <AgreementScatter data={pts} onPick={p => p.id && navigate(`/run/${encodeURIComponent(p.id)}`)} />
      </div>
      <Panel className="h-fit p-4">
        <div className="eyebrow">How far apart</div>
        <dl className="mt-2 grid grid-cols-[1fr_auto] gap-x-4 gap-y-1 text-[13px] tnum">
          <dt className="text-muted">Bugs plotted</dt><dd>{pts.length}</dd>
          <dt className="text-muted">Within 5 points</dt><dd>{gaps.filter(g => g <= 5).length}</dd>
          <dt className="text-muted">15 points or more apart</dt><dd>{gaps.filter(g => g >= 15).length}</dd>
          <dt className="text-muted">Largest gap</dt><dd>{gaps.length ? `${Math.round(Math.max(...gaps))} pts` : "–"}</dd>
        </dl>
        {pts.some(p => p.far) && <>
          <div className="eyebrow mt-4 mb-1">15 points or more apart</div>
          <ul className="text-[13px]">{pts.filter(p => p.far).sort((a, b) => Math.abs(b.mutmut - b.cosmic_ray) - Math.abs(a.mutmut - a.cosmic_ray)).map(p => (
            <li key={p.name}><button className="flex w-full justify-between gap-3 rounded px-1 py-0.5 text-left hover:bg-surface-2" onClick={() => p.id && navigate(`/run/${encodeURIComponent(p.id)}`)}>
              <span className="font-semibold">{p.name}</span><span className="tnum text-ink-2">{Math.round(p.mutmut)} vs {Math.round(p.cosmic_ray)}</span></button></li>))}</ul></>}
        <Hint className="mt-3">Each dot is one bug, scored by both tools on the same suite. Dots off the dashed line are where the
          tools disagree; hollow dots are 15 points or more apart (mutmut vs Cosmic Ray above). Click a dot to open the run.</Hint>
      </Panel>
    </div>
  );
}

// ------------------------------------------------------------------ cost

function Cost({ rows }: { rows: DashRow[] }) {
  const navigate = useNavigate();
  const data: CostRow[] = rows.map(r => ({
    name: r.name, id: r.id,
    model: r.rounds.reduce((s, x) => s + (x.llm_seconds || 0), 0),
    measuring: r.rounds.reduce((s, x) => s + (x.measure_seconds || 0), 0),
    calls: r.rounds.reduce((s, x) => s + (x.llm_calls || 0), 0),
    tokens: r.rounds.reduce((s, x) => s + (x.tokens || 0), 0),
  })).filter(x => x.model + x.measuring > 0).sort((a, b) => b.model + b.measuring - (a.model + a.measuring));
  const t = data.reduce((s, x) => ({ model: s.model + x.model, measuring: s.measuring + x.measuring, calls: s.calls + x.calls, tokens: s.tokens + x.tokens }),
    { model: 0, measuring: 0, calls: 0, tokens: 0 });
  return (
    <div className="flex flex-col gap-4">
      <div className="grid grid-cols-[repeat(auto-fill,minmax(168px,1fr))] gap-2.5">
        <Stat label="Model time" value={duration(t.model)} note={`${t.calls} calls, waiting included`} />
        <Stat label="Measuring time" value={duration(t.measuring)} note="coverage, real bug, both mutation tools" />
        <Stat label="Tokens" value={t.tokens.toLocaleString()} note="prompt + answer" />
      </div>
      {data.length ? <CostBars data={data} onPick={r => r.id && navigate(`/run/${encodeURIComponent(r.id)}`)} /> : <Hint>No timings yet.</Hint>}
    </div>
  );
}

// ------------------------------------------------------------------ failures

function Failures({ rows }: { rows: DashRow[] }) {
  const navigate = useNavigate();
  const none = rows.filter(r => !first(r));
  const groups = Object.entries(none.reduce<Record<string, DashRow[]>>((g, r) => ((g[r.status] ||= []).push(r), g), {}))
    .sort((a, b) => b[1].length - a[1].length);
  const weak = rows.filter(r => first(r)).map(r => ({
    r, alive: last(r)!.alive ?? 0, missed: last(r)!.caught === false,
    pruned: r.rounds.reduce((s, x) => s + (x.pruned || 0), 0), eq: r.rounds.reduce((s, x) => s + (x.equivalent || 0), 0),
  })).filter(x => x.alive || x.pruned || x.eq || x.missed).sort((a, b) => b.alive - a.alive);
  const th = "eyebrow border-b border-line px-3 py-2 text-left";
  return (
    <div className="flex flex-col gap-6">
      <section>
        <h2 className="mb-2 text-[15px] font-semibold">No usable suite <span className="font-normal text-muted">{none.length}</span></h2>
        {groups.length ? (
          <Panel><table className="w-full text-[13px]"><tbody>
            {groups.map(([st, rs]) => (
              <tr key={st} className="border-b border-line last:border-0">
                <td className="w-56 px-3 py-2 align-top"><div className="font-semibold">{statusText(st)}</div><div className="text-xs text-muted">{rs.length} {rs.length === 1 ? "entry" : "entries"}</div></td>
                <td className="px-3 py-2"><div className="flex flex-wrap gap-1.5">{rs.map(r => (
                  <span key={r.name} title={r.error ?? undefined} className="rounded border border-line px-1.5 py-0.5 text-xs">
                    {r.name}{r.target_lines ? <span className="ml-1 text-muted">{r.target_lines} lines</span> : null}
                  </span>))}</div></td>
              </tr>))}
          </tbody></table></Panel>
        ) : <Hint>Every entry here has a measured suite.</Hint>}
      </section>
      <section>
        <h2 className="mb-2 text-[15px] font-semibold">Weak spots in the suites that exist</h2>
        <Panel className="overflow-auto"><table className="w-full text-[13px]">
          <thead><tr><th className={th}>Bug</th><th className={clsx(th, "text-right")}>Mutants alive at the end</th>
            <th className={clsx(th, "text-right")}>Tests removed</th><th className={clsx(th, "text-right")}>Equivalence claims</th><th className={th}>Real bug</th></tr></thead>
          <tbody>{weak.map(x => (
            <tr key={x.r.name} onClick={() => x.r.id && navigate(`/run/${encodeURIComponent(x.r.id)}`)} className="cursor-pointer border-b border-line last:border-0 hover:bg-surface-2">
              <td className="px-3 py-2 font-semibold">{x.r.name}</td><td className="px-3 py-2 text-right tnum">{x.alive}</td>
              <td className="px-3 py-2 text-right tnum">{x.pruned}</td><td className="px-3 py-2 text-right tnum">{x.eq}</td>
              <td className="px-3 py-2"><Verdict caught={last(x.r)!.caught} /></td></tr>))}
            {!weak.length && <tr><td colSpan={5} className="px-3 py-6 text-center text-muted">Nothing to report.</td></tr>}
          </tbody></table></Panel>
        <Hint className="mt-2">Tests removed: written by the model but failing on the fixed code. Equivalence claims are the model's opinion
          that a mutant can't be detected; those mutants still count as alive.</Hint>
      </section>
    </div>
  );
}
