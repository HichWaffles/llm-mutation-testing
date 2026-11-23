export const pct = (v: number | null | undefined) =>
  v == null ? "–" : `${(Math.round(v * 10) / 10).toString()} %`;

export const num = (v: number | null | undefined) => (v == null ? "–" : v.toLocaleString());

export const duration = (s: number | null | undefined) => {
  if (s == null) return "–";
  if (s < 90) return `${Math.round(s)} s`;
  if (s < 5400) return `${Math.round(s / 60)} min`;
  return `${(s / 3600).toFixed(1)} h`;
};

export const delta = (cur: number | null | undefined, prev: number | null | undefined) =>
  cur == null || prev == null ? null : Math.round((cur - prev) * 10) / 10;

export const STATUS_TEXT: Record<string, string> = {
  ok: "Suite ready",
  too_large: "Target over the line limit",
  empty: "No test passed on the fixed code",
  collection_error: "Test file would not load",
  no_code: "Model never returned usable code",
  still_failing: "Tests still failing",
  no_target: "No target function",
  error: "Run failed",
  "not run yet": "Not run yet",
  running: "Running",
  queued: "Queued",
  failed: "Run failed",
  interrupted: "Interrupted",
  done: "Done",
  generated: "Not measured yet",
};
export const statusText = (s: string) => STATUS_TEXT[s] ?? s;
