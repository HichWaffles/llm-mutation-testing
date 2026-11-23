import { Highlight, themes } from "prism-react-renderer";
import clsx from "clsx";
import { useMemo, type ReactNode } from "react";

/** Python source with line numbers. `lineClass`/`gutter` decorate each line (1-based); `only` limits which lines show. */
export function CodeLines({ code, lineClass, gutter, only, prefix }: {
  code: string; lineClass?: (n: number) => string | undefined; gutter?: (n: number) => ReactNode;
  only?: Set<number>; prefix?: (n: number) => ReactNode;
}) {
  const dark = useMemo(() => window.matchMedia?.("(prefers-color-scheme: dark)").matches, []);
  return (
    <Highlight code={code.replace(/\n$/, "")} language="python" theme={dark ? themes.vsDark : themes.github}>
      {({ tokens, getTokenProps }) => {
        const rows: ReactNode[] = [];
        let prev = 0;
        tokens.forEach((line, i) => {
          const n = i + 1;
          if (only && !only.has(n)) return;
          if (only && n > prev + 1) rows.push(
            <tr key={`gap${n}`}><td colSpan={3} className="bg-surface-2 px-3 py-0.5 text-xs italic text-muted">⋯ {n - prev - 1} lines</td></tr>);
          prev = n;
          rows.push(
            <tr key={n} className={lineClass?.(n)}>
              <td className="w-px select-none px-2 text-right text-muted">{n}</td>
              {gutter && <td className="w-px select-none px-1">{gutter(n)}</td>}
              <td className="whitespace-pre px-3">
                {prefix?.(n)}
                {line.map((t, k) => { const p = getTokenProps({ token: t }); return <span key={k} className={p.className} style={{ ...p.style, background: "none" }}>{p.children}</span>; })}
              </td>
            </tr>);
        });
        return <table className={clsx("w-full border-collapse font-mono text-[12.5px] leading-[1.55]")}><tbody>{rows}</tbody></table>;
      }}
    </Highlight>
  );
}
