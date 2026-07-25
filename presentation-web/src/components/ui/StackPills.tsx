type StackPillsProps = {
  items: readonly string[];
};

export function StackPills({ items }: StackPillsProps) {
  return (
    <div className="flex flex-wrap gap-2">
      {items.map((item) => (
        <span
          key={item}
          className="rounded-full border border-line bg-foreground/7 px-3.5 py-2 font-mono text-[0.9rem] font-bold text-foreground-dim"
        >
          {item}
        </span>
      ))}
    </div>
  );
}
