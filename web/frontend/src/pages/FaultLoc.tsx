import { useQuery } from "@tanstack/react-query";
import { useMemo, useState } from "react";
import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { api } from "../api";
import { Legend } from "../components/charts";
import { ErrorText, Hint, Panel, Segmented } from "../components/ui";

const METHODS = [["tarantula", "Tarantula", "var(--s1)"], ["ochiai", "Ochiai", "var(--s2)"], ["llm", "Model", "var(--s3)"]] as const;
type Method = (typeof METHODS)[number][0];
const TOPS = [1, 3, 5, 10] as const;

const median = (xs: number[]) => {
  if (!xs.length) return null;
  const s = [...xs].sort((a, b) => a - b), m = Math.floor(s.length / 2);
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
};
const pctOf = (n: number, d: number) => (d ? `${Math.round((100 * n) / d)} %` : "–");

export default function FaultLoc({ project }: { project: string }) {
  const { data, error } = useQuery({ queryKey: ["faultloc"], queryFn: api.faultloc, refetchInterval: 60_000 });
  const [kind, setKind] = useState<"all" | "real" | "injected">("all");
  const [zoom, setZoom] = useState<"20" | "100">("20");
  const cases = useMemo(() => (data ?? []).filter(c => c.status === "ok"
    && (kind === "all" || c.kind === kind) && (project === "all" || c.bug.replace(/-\d+$/, "") === project)), [data, kind, project]);
  if (error) return <ErrorText>{String(error)}</ErrorText>;
  if (!data) return <Hint>Loading…</Hint>;
  if (!data.length) return (
    <Hint>No fault localization results yet. They are computed after the overnight run: for each real bug the final suite
      catches, and for 5 mutants per bug that it kills, Tarantula, Ochiai and the model each rank the lines the tests run.</Hint>);

  const present = METHODS.filter(([m]) => cases.some(c => c[m]));
  const maxX = Number(zoom);
  const curve = Array.from({ length: 41 }, (_, i) => {
    const x = (maxX * i) / 40;
    const row: Record<string, number> = { x };
    for (const [m] of present) {
      const withM = cases.filter(c => c[m]);
      row[m] = withM.length ? (100 * withM.filter(c => c[m]!.exam != null && c[m]!.exam! * 100 <= x).length) / withM.length : 0;
    }
    return row;
  });
  const skipped = (data ?? []).filter(c => c.status !== "ok" && (kind === "all" || c.kind === kind));

  return (
    <div className="flex flex-col gap-5">
      <div className="flex flex-wrap items-end gap-4">
        <Segmented value={kind} onChange={setKind} options={[["all", "All bugs"], ["real", "Real (BugsInPy)"], ["injected", "Injected (mutants)"]]} />
        <span className="text-[13px] text-muted">{cases.length} cases{skipped.length ? ` · ${skipped.length} without a failing test or with an error` : ""}</span>
      </div>

      <Panel className="overflow-auto">
        <table className="w-full text-[13px]">
          <thead><tr>
            <th className="eyebrow border-b border-line px-3 py-2 text-left">Method</th>
            {TOPS.map(n => <th key={n} className="eyebrow border-b border-line px-3 py-2 text-right">Top-{n}</th>)}
            <th className="eyebrow border-b border-line px-3 py-2 text-right">EXAM mean</th>
            <th className="eyebrow border-b border-line px-3 py-2 text-right">EXAM median</th>
            <th className="eyebrow border-b border-line px-3 py-2 text-right">Faulty line never ranked</th>
          </tr></thead>
          <tbody>{present.map(([m, label, color]) => {
            const cs = cases.filter(c => c[m]);
            const ex = cs.map(c => c[m]!.exam).filter((v): v is number => v != null);
            return (
              <tr key={m} className="border-b border-line last:border-0">
                <td className="whitespace-nowrap px-3 py-2 font-semibold"><i className="mr-2 inline-block h-2.5 w-2.5 rounded-sm" style={{ background: color }} />{label}</td>
                {TOPS.map(n => { const k = cs.filter(c => c[m]![`top${n}` as const]).length;
                  return <td key={n} className="px-3 py-2 text-right tnum"><b className="font-semibold">{pctOf(k, cs.length)}</b> <span className="text-muted">{k}/{cs.length}</span></td>; })}
                <td className="px-3 py-2 text-right tnum">{ex.length ? `${(100 * ex.reduce((a, b) => a + b, 0) / ex.length).toFixed(1)} %` : "–"}</td>
                <td className="px-3 py-2 text-right tnum">{ex.length ? `${(100 * median(ex)!).toFixed(1)} %` : "–"}</td>
                <td className="px-3 py-2 text-right tnum">{cs.length - ex.length}</td>
              </tr>);
          })}</tbody>
        </table>
      </Panel>
      <Hint className="-mt-3">Top-N: the faulty line is among the first N lines the method ranks (ties share their average rank).
        EXAM: the share of the ranked lines a developer reads, in the method's order, before reaching the faulty line; lower is better.
        The model names up to 10 lines; for EXAM the other lines follow in file order.</Hint>

      <section>
        <div className="mb-1 flex flex-wrap items-end justify-between gap-2">
          <div><h2 className="text-[15px] font-semibold">Bugs found against code read</h2>
            <Hint>For each share of the ranked lines read (x), the share of bugs whose faulty line has been reached (y). Higher and further left is better.</Hint></div>
          <Segmented value={zoom} onChange={setZoom} options={[["20", "First 20 %"], ["100", "All lines"]]} />
        </div>
        <Panel className="p-3">
          <Legend items={present.map(([, l, c]) => [l, c])} />
          <ResponsiveContainer width="100%" height={260}>
            <LineChart data={curve} margin={{ top: 8, right: 16, bottom: 18, left: -8 }}>
              <CartesianGrid stroke="var(--grid)" vertical={false} />
              <XAxis dataKey="x" type="number" domain={[0, maxX]} tickFormatter={v => `${v} %`} stroke="var(--axis)" tick={{ fill: "var(--muted)", fontSize: 11 }} tickLine={false} axisLine={false}
                label={{ value: "ranked lines read", position: "insideBottom", offset: -10, fill: "var(--ink-2)", fontSize: 12 }} />
              <YAxis domain={[0, 100]} tickFormatter={v => `${v} %`} stroke="var(--axis)" tick={{ fill: "var(--muted)", fontSize: 11 }} tickLine={false} axisLine={false} width={52} />
              <Tooltip cursor={{ stroke: "var(--axis)" }} content={({ active, payload, label }) => active && payload?.length ? (
                <div className="rounded-md border border-line bg-surface px-3 py-2 text-[12.5px] shadow-[0_4px_14px_rgba(0,0,0,0.08)]">
                  <div className="mb-1 font-semibold">{Number(label).toFixed(1)} % of lines read</div>
                  {payload.map(p => <div key={String(p.dataKey)} className="flex justify-between gap-4 tnum"><span className="text-ink-2">{p.name}</span><span>{Math.round(Number(p.value))} % of bugs</span></div>)}
                </div>) : null} />
              {present.map(([m, l, c]) => <Line key={m} dataKey={m} name={l} type="stepAfter" stroke={c} strokeWidth={2} dot={false} isAnimationActive={false} />)}
            </LineChart>
          </ResponsiveContainer>
        </Panel>
      </section>

      <section>
        <h2 className="mb-2 text-[15px] font-semibold">Cases</h2>
        <Panel className="max-h-[60vh] overflow-auto">
          <table className="w-full text-[13px]">
            <thead className="sticky top-0 bg-surface"><tr>
              {["Bug", "Case", "Faulty line", "Lines ranked", "Tarantula", "Ochiai", "Model"].map((h, i) =>
                <th key={h} className={`eyebrow border-b border-line px-3 py-2 ${i >= 3 ? "text-right" : "text-left"}`}>{h}</th>)}
            </tr></thead>
            <tbody>{cases.map(c => (
              <tr key={c.bug + c.case} className="border-b border-line align-top last:border-0">
                <td className="px-3 py-1.5 font-semibold">{c.bug}</td>
                <td className="px-3 py-1.5">{c.kind === "real" ? "real bug" : <span title={c.mutant?.diff ?? ""}>{c.mutant?.tool === "cosmic_ray" ? "Cosmic Ray" : "mutmut"} mutant</span>}</td>
                <td className="px-3 py-1.5 font-mono text-xs">{(c.faulty ?? []).map(([f, n]) => `${f.split("/").pop()}:${n}`).join(", ")}</td>
                <td className="px-3 py-1.5 text-right tnum">{c.scope_lines}</td>
                {(["tarantula", "ochiai", "llm"] as Method[]).map(m => (
                  <td key={m} className="px-3 py-1.5 text-right tnum" title={m === "llm" && c.llm ? `named: ${(c.llm.picks ?? []).map(p => p[1]).join(", ")}` : undefined}>
                    {c[m] ? (c[m]!.rank == null ? <span className="text-muted">not ranked</span> : <>{c[m]!.rank}<span className="ml-1 text-xs text-muted">{(100 * (c[m]!.exam ?? 0)).toFixed(1)} %</span></>) : <span className="text-muted">–</span>}
                  </td>))}
              </tr>))}</tbody>
          </table>
        </Panel>
      </section>
    </div>
  );
}
