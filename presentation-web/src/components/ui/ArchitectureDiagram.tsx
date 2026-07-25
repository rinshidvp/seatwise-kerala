import { ArrowRight } from "lucide-react";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";

type Layer = {
  layer: string;
  choice: string;
  why: string;
};

type ArchitectureDiagramProps = {
  layers: Layer[];
};

export function ArchitectureDiagram({ layers }: ArchitectureDiagramProps) {
  return (
    <div className="flex flex-col items-stretch gap-2 lg:flex-row">
      {layers.map((item, i) => (
        <Reveal
          key={item.layer}
          delay={0.1 + i * 0.06}
          className="flex flex-col items-stretch gap-2 lg:min-w-[150px] lg:flex-1 lg:flex-row"
        >
          <Card className="flex-1 p-4">
            <span className="font-mono text-[0.7rem] font-bold uppercase tracking-wide text-foreground-faint">
              {item.layer}
            </span>
            <h3 className="mt-1 text-[1.02rem] font-extrabold leading-tight text-foreground">
              {item.choice}
            </h3>
            <p className="mt-2 text-[0.82rem] leading-snug text-foreground-dim/90">{item.why}</p>
          </Card>
          {i < layers.length - 1 && (
            <div className="flex shrink-0 items-center justify-center py-1 lg:py-0">
              <ArrowRight size={18} className="rotate-90 text-foreground-faint lg:rotate-0" />
            </div>
          )}
        </Reveal>
      ))}
    </div>
  );
}
