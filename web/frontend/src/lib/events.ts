import { useEffect, useRef, useState } from "react";
import { api, type RunEvent } from "../api";

/** Server-sent progress events of a run while it is queued or running. Calls onChange when the page should refetch.
 *
 * The stream is opened once per run: onChange is read through a ref, so a refetch (which gives the caller a new
 * callback) never reopens it. Reopening would replay every event from the start and refetch again, in a loop. */
export function useRunEvents(id: string, live: boolean, onChange: () => void) {
  const [events, setEvents] = useState<RunEvent[]>([]);
  const changed = useRef(onChange);
  changed.current = onChange;
  useEffect(() => {
    if (!live) return;
    setEvents([]);                       // the stream starts from the first event: never append to an old list
    const es = new EventSource(api.eventsUrl(id));
    let timer: number | undefined;
    const refresh = () => { window.clearTimeout(timer); timer = window.setTimeout(() => changed.current(), 300); };
    es.onmessage = e => {
      const ev = JSON.parse(e.data) as RunEvent;
      setEvents(prev => [...prev, ev]);
      if (ev.kind === "stage" || ev.kind === "round_done") refresh();
    };
    es.addEventListener("end", () => { es.close(); refresh(); });
    return () => { es.close(); window.clearTimeout(timer); };
  }, [id, live]);
  return events;
}

export function describe(e: RunEvent): string | null {
  const r = e.round != null ? `r${e.round} ` : "";
  const pct = (v: unknown) => (v == null ? "–" : `${v} %`);
  switch (e.kind) {
    case "queued": return "queued";
    case "stage": return `${r}${e.stage}: ${e.detail ?? ""}`;
    case "llm_call": return `${r}model request (~${e.prompt_tokens} prompt tokens)`;
    case "llm_done": return `${r}model answered: ${e.tokens} tokens in ${e.seconds} s`;
    case "llm_wait": return `waiting ${e.seconds} s: ${e.reason}`;
    case "progress": {
      const { kind: _k, t: _t, round: _r, tool, step, ...rest } = e;
      return `${r}${tool}: ${step ?? ""} ${Object.entries(rest).map(([k, v]) => `${k}=${v}`).join(" ")}`;
    }
    case "round_done": return `${r}measured: line ${pct(e.line)}, branch ${pct(e.branch)}, mutmut ${pct(e.mutmut)}, Cosmic Ray ${pct(e.cosmic_ray)}`;
    case "possible_bugs": return `${r}judge: ${e.count} failing test${e.count === 1 ? "" : "s"} point at a bug in the code`;
    case "done": return "done";
    case "failed": return `failed: ${e.error}`;
  }
  return null;
}
