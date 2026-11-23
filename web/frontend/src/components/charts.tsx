import {
  Bar, BarChart, CartesianGrid, Label, Line, LineChart, ReferenceLine, ResponsiveContainer,
  Scatter, ScatterChart, Tooltip, XAxis, YAxis, ZAxis,
} from "recharts";
import type { ReactNode } from "react";
import { duration, pct } from "../lib/format";

// Shared styling: recessive grid and axes, text in ink tokens, series in the categorical slots (fixed order).
const AXIS = { stroke: "var(--axis)", tick: { fill: "var(--muted)", fontSize: 11 }, tickLine: false, axisLine: false } as const;
const GRID = { stroke: "var(--grid)", vertical: false } as const;

function TipBox({ title, rows }: { title: ReactNode; rows: [ReactNode, ReactNode, string?][] }) {
  return (
    <div className="min-w-44 rounded-md border border-line bg-surface px-3 py-2 text-[12.5px] shadow-[0_4px_14px_rgba(0,0,0,0.08)]">
      <div className="mb-1 font-semibold">{title}</div>
      {rows.map(([k, v, color], i) => (
        <div key={i} className="flex justify-between gap-4 tnum">
          <span className="text-ink-2">{color && <i className="mr-1.5 inline-block h-2 w-2 rounded-sm" style={{ background: color }} />}{k}</span>
          <span>{v}</span>
        </div>
      ))}
    </div>
  );
}

export function Legend({ items, box = false }: { items: [string, string][]; box?: boolean }) {
  return (
    <div className="mb-1.5 flex flex-wrap gap-x-4 gap-y-1 text-[12.5px] text-ink-2">
      {items.map(([name, color]) => (
        <span key={name} className="inline-flex items-center gap-1.5"><i className={box ? "inline-block h-2.5 w-2.5 rounded-sm" : "inline-block h-0.5 w-3.5 rounded"} style={{ background: color }} />{name}</span>
      ))}
    </div>
  );
}

// ------------------------------------------------------------------ scores across rounds

export interface TrendPoint { round: number; mutmut?: number | null; cosmic_ray?: number | null; line?: number | null; branch?: number | null }
const TREND: [keyof TrendPoint, string, string][] = [
  ["mutmut", "mutmut", "var(--s1)"], ["cosmic_ray", "Cosmic Ray", "var(--s2)"],
  ["line", "Line coverage", "var(--s3)"], ["branch", "Branch coverage", "var(--s4)"],
];

export function TrendChart({ data, onPick }: { data: TrendPoint[]; onPick?: (round: number) => void }) {
  const series = TREND.filter(([k]) => data.some(d => d[k] != null));
  const lows = data.flatMap(d => series.map(([k]) => d[k] as number | null | undefined)).filter((v): v is number => v != null);
  const lo = Math.max(0, Math.floor((Math.min(100, ...lows) - 5) / 10) * 10);
  return (
    <div>
      <Legend items={series.map(([, n, c]) => [n, c])} />
      <ResponsiveContainer width="100%" height={200}>
        <LineChart data={data} margin={{ top: 8, right: 16, bottom: 0, left: -12 }}
          onClick={e => { const r = (e as { activeLabel?: number | string })?.activeLabel; if (onPick && r != null) onPick(Number(r)); }}>
          <CartesianGrid {...GRID} />
          <XAxis dataKey="round" {...AXIS} tickFormatter={r => (Number(r) === 0 ? "start" : `after round ${r}`)} padding={{ left: 24, right: 24 }} />
          <YAxis domain={[lo, 100]} {...AXIS} width={44} tickFormatter={v => `${v}`} />
          <Tooltip cursor={{ stroke: "var(--axis)" }} content={({ active, payload, label }) =>
            active && payload?.length ? <TipBox title={Number(label) === 0 ? "Start" : `After round ${label}`} rows={payload.map(p => [p.name, pct(p.value as number), p.color as string])} /> : null} />
          {series.map(([k, name, color]) => (
            <Line key={k} dataKey={k} name={name} stroke={color} strokeWidth={2} isAnimationActive={false} connectNulls
              dot={{ r: 4, fill: color, stroke: "var(--surface)", strokeWidth: 2 }} activeDot={{ r: 5 }} />
          ))}
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

// ------------------------------------------------------------------ mutmut vs Cosmic Ray

export interface AgreePoint { name: string; mutmut: number; cosmic_ray: number; mm: string; cr: string; id: string | null; far: boolean }

export function AgreementScatter({ data, onPick }: { data: AgreePoint[]; onPick: (p: AgreePoint) => void }) {
  // Zoom to the data (scores cluster high); far-apart bugs get a hollow marker, named in the side panel.
  const min = Math.min(100, ...data.flatMap(d => [d.mutmut, d.cosmic_ray])) - 5;
  const step = 100 - min <= 50 ? 10 : 20;
  const lo = Math.max(0, Math.floor(min / step) * step);
  const ticks = Array.from({ length: (100 - lo) / step + 1 }, (_, i) => lo + i * step);
  const pick = (d: unknown) => onPick((d as { payload: AgreePoint }).payload);
  const style = { cursor: "pointer" };
  return (
    <ResponsiveContainer width="100%" height={400}>
      <ScatterChart margin={{ top: 12, right: 24, bottom: 24, left: 4 }}>
        <CartesianGrid stroke="var(--grid)" />
        <XAxis type="number" dataKey="mutmut" domain={[lo, 100]} ticks={ticks} {...AXIS}>
          <Label value="mutmut score (%)" position="bottom" offset={6} fill="var(--ink-2)" fontSize={12} />
        </XAxis>
        <YAxis type="number" dataKey="cosmic_ray" domain={[lo, 100]} ticks={ticks} {...AXIS} width={52}>
          <Label value="Cosmic Ray score (%)" angle={-90} position="insideLeft" offset={6} fill="var(--ink-2)" fontSize={12} style={{ textAnchor: "middle" }} />
        </YAxis>
        <ZAxis range={[70, 70]} />
        <ReferenceLine segment={[{ x: lo, y: lo }, { x: 100, y: 100 }]} stroke="var(--axis)" strokeDasharray="4 4" />
        <Tooltip cursor={false} content={({ active, payload }) => {
          const p = active && payload?.[0]?.payload as AgreePoint | undefined;
          return p ? <TipBox title={p.name} rows={[["mutmut", p.mm], ["Cosmic Ray", p.cr], ["gap", `${Math.round(Math.abs(p.mutmut - p.cosmic_ray))} pts`]]} /> : null;
        }} />
        <Scatter data={data.filter(d => !d.far)} fill="var(--s1)" stroke="var(--surface)" strokeWidth={2} isAnimationActive={false} onClick={pick} style={style} />
        <Scatter data={data.filter(d => d.far)} fill="var(--surface)" stroke="var(--s1)" strokeWidth={2.5} isAnimationActive={false} onClick={pick} style={style} />
      </ScatterChart>
    </ResponsiveContainer>
  );
}

// ------------------------------------------------------------------ time per bug

export interface CostRow { name: string; model: number; measuring: number; calls: number; tokens: number; id: string | null }

export function CostBars({ data, onPick }: { data: CostRow[]; onPick: (r: CostRow) => void }) {
  return (
    <div>
      <Legend box items={[["Model (writing and repairing tests)", "var(--s1)"], ["Measuring (coverage, real bug, mutation tools)", "var(--s2)"]]} />
      <ResponsiveContainer width="100%" height={Math.max(120, data.length * 26 + 30)}>
        <BarChart data={data} layout="vertical" margin={{ top: 4, right: 16, bottom: 4, left: 8 }} barCategoryGap={6}>
          <CartesianGrid stroke="var(--grid)" horizontal={false} />
          <XAxis type="number" {...AXIS} tickFormatter={s => duration(s)} />
          <YAxis type="category" dataKey="name" {...AXIS} width={112} tick={{ fill: "var(--ink-2)", fontSize: 12 }} />
          <Tooltip cursor={{ fill: "var(--surface-2)" }} content={({ active, payload }) => {
            const r = active && payload?.[0]?.payload as CostRow | undefined;
            return r ? <TipBox title={r.name} rows={[["Model", `${duration(r.model)} · ${r.calls} calls`, "var(--s1)"],
              ["Measuring", duration(r.measuring), "var(--s2)"], ["Tokens", r.tokens.toLocaleString()]]} /> : null;
          }} />
          <Bar dataKey="model" stackId="t" fill="var(--s1)" isAnimationActive={false} onClick={(d: unknown) => onPick((d as { payload: CostRow }).payload)} style={{ cursor: "pointer" }} />
          <Bar dataKey="measuring" stackId="t" fill="var(--s2)" radius={[0, 3, 3, 0]} isAnimationActive={false} onClick={(d: unknown) => onPick((d as { payload: CostRow }).payload)} style={{ cursor: "pointer" }} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
