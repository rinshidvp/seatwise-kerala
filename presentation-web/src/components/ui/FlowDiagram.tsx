import { ArrowRight } from "lucide-react";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";

type FlowItem = {
  label: string;
  caption: string;
};

type FlowDiagramProps = {
  items: FlowItem[];
};

export function FlowDiagram({ items }: FlowDiagramProps) {
  return (
    <div className="flex flex-col items-stretch gap-2 lg:flex-row">
      {items.map((item, i) => (
        <Reveal
          key={item.label}
          delay={0.1 + i * 0.06}
          className="flex flex-col items-stretch gap-2 lg:min-w-[130px] lg:flex-1 lg:flex-row"
        >
          <Card className="flex-1 p-4">
            <h3 className="font-mono text-[0.88rem] font-bold text-paper-ink">{item.label}</h3>
            <p className="mt-1.5 text-[0.8rem] leading-snug text-foreground-dim/90">{item.caption}</p>
          </Card>
          {i < items.length - 1 && (
            <div className="flex shrink-0 items-center justify-center py-1 lg:py-0">
              <ArrowRight size={16} className="rotate-90 text-foreground-faint lg:rotate-0" />
            </div>
          )}
        </Reveal>
      ))}
    </div>
  );
}
