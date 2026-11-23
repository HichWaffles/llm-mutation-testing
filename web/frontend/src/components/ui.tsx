import * as RTabs from "@radix-ui/react-tabs";
import clsx from "clsx";
import { Check, X } from "lucide-react";
import type { ReactNode } from "react";

export function Panel({ children, className }: { children: ReactNode; className?: string }) {
  return <div className={clsx("rounded-lg border border-line bg-surface", className)}>{children}</div>;
}

export function Eyebrow({ children, className }: { children: ReactNode; className?: string }) {
  return <div className={clsx("eyebrow", className)}>{children}</div>;
}

/** Signed change with direction marker; colour carries meaning only together with the sign. */
export function Delta({ value, unit = " pts", invert = false }: { value: number | null; unit?: string; invert?: boolean }) {
  if (value == null) return <span className="text-muted">&nbsp;</span>;
  if (value === 0) return <span className="text-muted">no change</span>;
  const good = invert ? value < 0 : value > 0;
  return (
    <span className={clsx("tnum", good ? "text-good-ink" : "text-crit")}>
      {value > 0 ? "▲ +" : "▼ −"}{Math.abs(value)}{unit}
    </span>
  );
}

export function Stat({ label, value, delta, note }: { label: string; value: ReactNode; delta?: ReactNode; note?: ReactNode }) {
  return (
    <Panel className="px-4 py-3">
      <Eyebrow>{label}</Eyebrow>
      <div className="tnum mt-0.5 text-[26px] font-semibold leading-tight tracking-tight">{value}</div>
      <div className="text-[12.5px]">{delta ?? <span>&nbsp;</span>}</div>
      {note && <div className="mt-0.5 text-xs text-ink-2">{note}</div>}
    </Panel>
  );
}

export function Verdict({ caught, label = true }: { caught: boolean | null | undefined; label?: boolean }) {
  if (caught == null) return <span className="text-muted">–</span>;
  return (
    <span className="inline-flex items-center gap-1.5">
      <span className={clsx("inline-flex h-[18px] w-[18px] items-center justify-center rounded text-white", caught ? "bg-good" : "bg-crit")}>
        {caught ? <Check size={12} strokeWidth={3} /> : <X size={12} strokeWidth={3} />}
      </span>
      {label && <span>{caught ? "caught" : "missed"}</span>}
    </span>
  );
}

const STATUS_DOT: Record<string, string> = {
  done: "bg-good", ok: "bg-good", running: "bg-accent animate-pulse motion-reduce:animate-none", queued: "bg-warn",
  failed: "bg-crit", interrupted: "bg-crit", error: "bg-crit",
};
export function StatusPill({ status, children }: { status: string; children?: ReactNode }) {
  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-line px-2 py-px text-xs font-medium text-ink-2">
      <span className={clsx("h-[7px] w-[7px] rounded-full", STATUS_DOT[status] ?? "bg-muted")} />
      {children ?? status}
    </span>
  );
}

export function Segmented<T extends string>({ value, options, onChange }: { value: T; options: [T, ReactNode][]; onChange: (v: T) => void }) {
  return (
    <div className="inline-flex rounded-md border border-line bg-surface p-0.5">
      {options.map(([v, label]) => (
        <button key={v} type="button" onClick={() => onChange(v)}
          className={clsx("rounded px-3 py-1 text-[13px]", v === value ? "bg-surface-2 font-semibold text-ink" : "text-ink-2 hover:text-ink")}>
          {label}
        </button>
      ))}
    </div>
  );
}

export function SelectField<T extends string>({ label, value, options, onChange }: { label: string; value: T; options: [T, string][]; onChange: (v: T) => void }) {
  return (
    <label className="flex flex-col gap-1">
      <Eyebrow>{label}</Eyebrow>
      <select value={value} onChange={e => onChange(e.target.value as T)}
        className="h-8 min-w-36 rounded-md border border-line bg-surface px-2 text-[13px] text-ink">
        {options.map(([v, t]) => <option key={v} value={v}>{t}</option>)}
      </select>
    </label>
  );
}

export function Tabs({ value, onChange, tabs, right, children }:
  { value: string; onChange: (v: string) => void; tabs: [string, string][]; right?: ReactNode; children: ReactNode }) {
  return (
    <RTabs.Root value={value} onValueChange={onChange}>
      <div className="flex flex-wrap items-end gap-2 border-b border-line">
        <RTabs.List className="flex gap-1">
          {tabs.map(([k, l]) => (
            <RTabs.Trigger key={k} value={k}
              className="-mb-px border-b-2 border-transparent px-3 py-2 text-[13.5px] text-ink-2 hover:text-ink data-[state=active]:border-ink data-[state=active]:font-semibold data-[state=active]:text-ink">
              {l}
            </RTabs.Trigger>
          ))}
        </RTabs.List>
        <div className="ml-auto pb-1.5">{right}</div>
      </div>
      <div className="pt-4">{children}</div>
    </RTabs.Root>
  );
}
export const TabPanel = RTabs.Content;

export function Button({ children, onClick, primary, disabled, small, type = "button" }:
  { children: ReactNode; onClick?: () => void; primary?: boolean; disabled?: boolean; small?: boolean; type?: "button" | "submit" }) {
  return (
    <button type={type} onClick={onClick} disabled={disabled}
      className={clsx("inline-flex items-center justify-center gap-1.5 rounded-md border font-medium disabled:cursor-not-allowed disabled:opacity-45",
        small ? "h-7 px-2.5 text-[12.5px]" : "h-9 px-4 text-[13.5px]",
        primary ? "border-ink bg-ink text-page hover:opacity-90" : "border-line bg-surface text-ink hover:bg-surface-2")}>
      {children}
    </button>
  );
}

export function Hint({ children, className }: { children: ReactNode; className?: string }) {
  return <p className={clsx("text-[13px] text-muted", className)}>{children}</p>;
}

export function ErrorText({ children }: { children: ReactNode }) {
  return <pre className="whitespace-pre-wrap font-mono text-[12.5px] text-crit">{children}</pre>;
}
