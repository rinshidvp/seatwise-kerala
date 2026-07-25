const DESK_PATTERN = [
  "y", "m", "c", "d",
  "m", "d", "y", "c",
  "c", "y", "d", "m",
] as const;

type DeskGridProps = {
  caption: string;
};

export function DeskGrid({ caption }: DeskGridProps) {
  return (
    <figure>
      <div className="grid grid-cols-4 gap-2">
        {DESK_PATTERN.map((type, i) => (
          <div key={i} className={`desk desk-${type}`} />
        ))}
      </div>
      <figcaption className="mt-3 text-[0.85rem] font-semibold uppercase tracking-wide text-paper-ink-dim">
        {caption}
      </figcaption>
    </figure>
  );
}
