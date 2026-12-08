// Types and fetchers for the FastAPI backend (web/app.py, web/jobs.py).

export type Status = string;

export interface Target { file: string; module: string; qualname: string; lineno: number; end_lineno: number }

export interface Mutant {
  id: string; status: string; killed: boolean; function?: string; diff?: string;
  line?: number; operator?: string;
}
export interface ToolResult { total: number; killed: number; survived: number; score: number | null; mutants: Mutant[]; by_status: Record<string, number>; seconds: number; set_aside_tests?: string[] }
export interface FileCoverage { covered: number[]; missing: number[]; partial: number[]; ranges: [number, number][]; missing_branches: [number, number][] }
export interface Measure {
  key: string;
  tests: { passed: number; failed: number };
  real_bug: { caught: boolean; buggy_failed: number; buggy_passed: number; fixed_failed: number; buggy_failing_tests: string[] } | null;
  coverage: { line: { covered: number; total: number; pct: number | null }; branch: { covered: number; total: number; pct: number | null }; per_file: Record<string, FileCoverage> };
  mutmut?: ToolResult; cosmic_ray?: ToolResult; seconds: number;
}
export interface Step { kind?: string; step?: number; result?: string; passed?: number; failed?: number; errors?: number; seconds?: number; usage?: { prompt_tokens?: number; completion_tokens?: number; total_tokens?: number } }
export interface Survivor { sid: string; diff: string; function?: string; ids: Record<string, string[]> }
export interface Batch { file: string; survivors: string[]; status?: string; tests_added?: number; pruned?: string[]; steps: Step[] }
export interface PossibleBug { test: string; source: string; failure: string; reason: string }
export interface RoundMeta {
  round: number; model?: string; status?: string; tokens?: number; seconds?: number;
  steps?: Step[]; pruned?: string[]; possible_bugs?: PossibleBug[];
  survivors_sent?: number; survivors?: Survivor[]; batches?: Batch[]; equivalent?: { sid: string; reason: string }[];
  tests_added?: number; feedback?: string[]; coverage_gaps_sent?: string;
}
export interface Round { round: number; tests: Record<string, string>; meta: RoundMeta | null; measure: Measure | null }
export interface RunInfo {
  id: string; name: string; mode: "code" | "bug"; status: Status; source?: "pipeline"; bug?: string;
  model?: string; python?: string; rounds?: number; until_no_gain?: boolean; error?: string;
  target_list?: Target[]; tools?: string[]; installed?: string[];
}
export interface BugInfo {
  patch: string; files: string[]; github: string; buggy_commit: string; fixed_commit: string; fix_url: string;
  test_files: string[]; run_test: string[]; fixed_lines: Record<string, number[]>;
  chunks: { qualname: string; start: number; end: number; index: number; of: number }[] | null;
}
export interface RunView { run: RunInfo; rounds: Round[]; sources: Record<string, string>; bug?: BugInfo }
export interface Exchange { label: string; request: { role: string; content: string }[]; reply: string; temperature?: number; finish_reason?: string | null }
export interface RunListItem { id: string; name: string; mode: string; status: Status; source: "web" | "pipeline"; rounds: number[]; created: number }

export interface DashRound {
  round: number; measured?: boolean; llm_calls: number; llm_seconds: number; tokens: number; pruned: number; equivalent: number;
  tests_added?: number | null; tests?: number; line?: number | null; branch?: number | null;
  mutmut?: number | null; mm_killed?: number; mm_total?: number; cosmic_ray?: number | null; cr_killed?: number; cr_total?: number;
  caught?: boolean | null; alive?: number; measure_seconds?: number;
}
export interface DashRow {
  id: string | null; source: "overnight" | "web"; name: string; project: string; bug?: number; python?: string;
  status: Status; error?: string | null; model?: string | null; targets: string[]; target_lines: number | null; rounds: DashRound[];
}
export interface Dashboard { rows: DashRow[]; limit_lines: number; generated: number; planned_rounds: number; in_progress: string | null }

export interface FaultMethod { rank: number | null; exam: number | null; top1: boolean; top3: boolean; top5: boolean; top10: boolean;
  named_rank?: number | null; picks?: [string, number][]; top_lines?: [string, number, number][] }
export interface FaultCase {
  bug: string; case: string; kind: "real" | "injected"; status: string; round: number; tests?: number; failing: number;
  scope_lines?: number; faulty?: [string, number][]; error?: string;
  mutant: { tool: string; function: string; diff: string } | null;
  tarantula?: FaultMethod; ochiai?: FaultMethod; llm?: FaultMethod;
}

export interface BugChoice { key: string; project: string; bug: number; python: string; targets: string[] | null; lines: number | null; fits: boolean }
export interface FunctionInfo { qualname: string; lineno: number; end_lineno: number; lines: number }

export interface RunEvent { t: number; kind: string; round?: number; stage?: string; detail?: string; tool?: string; step?: string;
  reason?: string; seconds?: number; tokens?: number; prompt_tokens?: number; error?: string; [k: string]: unknown }

async function call<T>(path: string, init?: RequestInit): Promise<T> {
  const r = await fetch(path, init);
  const body = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error((body as { detail?: string }).detail || r.statusText);
  return body as T;
}
const post = <T,>(path: string, data: unknown) =>
  call<T>(path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) });

export const api = {
  dashboard: () => call<Dashboard>("/api/dashboard"),
  faultloc: () => call<FaultCase[]>("/api/faultloc"),
  runs: () => call<RunListItem[]>("/api/runs"),
  run: (id: string) => call<RunView>(`/api/runs/${encodeURIComponent(id)}`),
  bugs: () => call<BugChoice[]>("/api/bugs"),
  parse: (code: string) => post<{ functions: FunctionInfo[] }>("/api/parse", { code }),
  start: (spec: Record<string, unknown>) => post<RunInfo>("/api/runs", spec),
  eventsUrl: (id: string) => `/api/runs/${encodeURIComponent(id)}/events`,
  conversation: (id: string, round: number) => call<Exchange[]>(`/api/runs/${encodeURIComponent(id)}/conversation/${round}`),
};
