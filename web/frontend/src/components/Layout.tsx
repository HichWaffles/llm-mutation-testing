import { useQuery } from "@tanstack/react-query";
import clsx from "clsx";
import { NavLink, Outlet, useParams } from "react-router-dom";
import { api, type RunListItem } from "../api";

function roundsText(rounds: number[]) {
  const n = Math.max(-1, ...rounds);
  if (n < 0) return "not measured";
  if (n === 0) return "first suite";
  return `${n} ${n === 1 ? "round" : "rounds"}`;
}

function RunLink({ r, active }: { r: RunListItem; active: boolean }) {
  const right = r.status === "done" || r.status === "generated" ? roundsText(r.rounds) : r.status;
  return (
    <li>
      <NavLink to={`/run/${encodeURIComponent(r.id)}`}
        className={clsx("flex justify-between gap-2 rounded px-2 py-1 text-[13px] text-ink hover:bg-surface-2", active && "bg-surface-2 font-semibold")}>
        <span className="truncate">{r.name}</span>
        <span className="whitespace-nowrap text-xs text-muted">{right}</span>
      </NavLink>
    </li>
  );
}

export default function Layout() {
  const { data: runs = [] } = useQuery({ queryKey: ["runs"], queryFn: api.runs, refetchInterval: 30_000 });
  const { id } = useParams();
  const web = runs.filter(r => r.source === "web");
  const broken = (r: RunListItem) => r.status === "failed" || r.status === "interrupted";
  const webOk = web.filter(r => !broken(r)), webBroken = web.filter(broken);
  const pipe = runs.filter(r => r.source === "pipeline").sort((a, b) => a.name.localeCompare(b.name, undefined, { numeric: true }));
  const nav = ({ isActive }: { isActive: boolean }) =>
    clsx("rounded px-2 py-1.5 text-[13.5px]", isActive ? "bg-surface-2 font-semibold text-ink" : "text-ink-2 hover:text-ink");
  return (
    <div className="flex min-h-full flex-col">
      <header className="flex flex-wrap items-baseline gap-x-4 gap-y-1 border-b border-line px-6 py-3">
        <NavLink to="/" className="text-[15px] font-semibold tracking-tight text-ink">Mutation Bench</NavLink>
        <span className="text-[13px] text-muted">A language model writes unit tests; we measure them, send back what they missed, and let it try again</span>
      </header>
      <div className="grid flex-1 grid-cols-1 md:grid-cols-[232px_minmax(0,1fr)]">
        <aside className="flex flex-col gap-5 border-b border-line p-4 md:border-r md:border-b-0">
          <nav className="flex flex-col gap-0.5">
            <NavLink to="/" end className={nav}>Results</NavLink>
            <NavLink to="/new" className={nav}>Try your own code</NavLink>
          </nav>
          <section>
            <div className="eyebrow mb-1.5 px-2">Real bugs · BugsInPy</div>
            <ul className="max-h-48 overflow-auto md:max-h-none">
              {pipe.length ? pipe.map(r => <RunLink key={r.id} r={r} active={r.id === id} />) : <li className="px-2 text-[13px] text-muted">No suites yet</li>}
            </ul>
          </section>
          <section>
            <div className="eyebrow mb-1.5 px-2">Your runs</div>
            <ul className="max-h-48 overflow-auto md:max-h-none">
              {webOk.length ? webOk.map(r => <RunLink key={r.id} r={r} active={r.id === id} />) : <li className="px-2 text-[13px] text-muted">None yet</li>}
            </ul>
            {webBroken.length > 0 && (
              <details className="mt-1">
                <summary className="cursor-pointer px-2 text-xs text-muted">{webBroken.length} failed or stopped</summary>
                <ul>{webBroken.map(r => <RunLink key={r.id} r={r} active={r.id === id} />)}</ul>
              </details>
            )}
          </section>
        </aside>
        <main className="min-w-0 px-4 pt-5 pb-16 md:px-7">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
