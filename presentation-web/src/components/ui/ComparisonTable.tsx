type ComparisonRow = {
  label: string;
  before: string;
  after: string;
};

type ComparisonTableProps = {
  beforeLabel: string;
  afterLabel: string;
  rows: ComparisonRow[];
  className?: string;
};

export function ComparisonTable({ beforeLabel, afterLabel, rows, className = "" }: ComparisonTableProps) {
  return (
    <div className={`card-surface overflow-x-auto rounded-2xl ${className}`}>
      <table className="w-full border-collapse text-left">
        <thead>
          <tr>
            <th className="border-b border-line px-4 py-2.5 font-mono text-[0.75rem] font-bold uppercase tracking-wide text-foreground-dim">
              &nbsp;
            </th>
            <th className="border-b border-line bg-risk/8 px-4 py-2.5 font-mono text-[0.75rem] font-bold uppercase tracking-wide text-risk-ink">
              {beforeLabel}
            </th>
            <th className="border-b border-line bg-positive/8 px-4 py-2.5 font-mono text-[0.75rem] font-bold uppercase tracking-wide text-positive-ink">
              {afterLabel}
            </th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.label}>
              <td className="border-b border-line/70 px-4 py-2.5 text-[0.9rem] font-bold text-paper-ink [tr:last-child_&]:border-0">
                {row.label}
              </td>
              <td className="border-b border-line/70 bg-risk/4 px-4 py-2.5 text-[0.88rem] leading-snug text-paper-ink-dim [tr:last-child_&]:border-0">
                {row.before}
              </td>
              <td className="border-b border-line/70 bg-positive/4 px-4 py-2.5 text-[0.88rem] font-semibold leading-snug text-paper-ink [tr:last-child_&]:border-0">
                {row.after}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
