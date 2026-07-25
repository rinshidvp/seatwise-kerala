import type { ReactNode } from "react";

type TableProps = {
  headers: string[];
  rows: ReactNode[][];
  className?: string;
};

export function Table({ headers, rows, className = "" }: TableProps) {
  return (
    <div className={`card-surface overflow-x-auto rounded-2xl ${className}`}>
      <table className="w-full border-collapse text-left">
        <thead>
          <tr>
            {headers.map((header) => (
              <th
                key={header}
                className="border-b border-line bg-foreground/5 px-4 py-2.5 font-mono text-[0.75rem] font-bold uppercase tracking-wide text-accent-ink"
              >
                {header}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, i) => (
            <tr key={i}>
              {row.map((cell, j) => (
                <td
                  key={j}
                  className="border-b border-line/70 px-4 py-2.5 text-[0.9rem] leading-snug text-paper-ink [tr:last-child_&]:border-0"
                >
                  {cell}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
