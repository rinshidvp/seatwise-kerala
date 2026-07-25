import { ArrowRight } from "lucide-react";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";

type Phase = {
  num: string;
  title: string;
  subtitle: string;
  detail: string;
  expanded: string;
};

type PipelineFlowProps = {
  phases: Phase[];
};

export function PipelineFlow({ phases }: PipelineFlowProps) {
  return (
    <div className="flex flex-col items-stretch gap-2 lg:flex-row">
      {phases.map((phase, i) => (
        <Reveal
          key={phase.num}
          delay={0.1 + i * 0.08}
          className="flex flex-col items-stretch gap-2 lg:min-w-[180px] lg:flex-1 lg:flex-row"
        >
          <Card className="flex-1 p-6">
            <span className="flex h-9 w-9 items-center justify-center rounded-full bg-accent text-[0.9rem] font-bold text-white">
              {phase.num}
            </span>
            <h3 className="mt-3 text-[1.3rem] font-extrabold text-foreground">{phase.title}</h3>
            <span className="mt-1 block text-[0.8rem] font-semibold uppercase tracking-wide text-foreground-dim">
              {phase.subtitle}
            </span>
            <p className="mt-3 text-[0.95rem] font-semibold text-foreground-dim">{phase.detail}</p>
            <p className="mt-2 text-[0.9rem] leading-snug text-foreground-dim/90">{phase.expanded}</p>
          </Card>
          {i < phases.length - 1 && (
            <div className="flex shrink-0 items-center justify-center py-1 lg:py-0">
              <ArrowRight size={20} className="rotate-90 text-foreground-faint lg:rotate-0" />
            </div>
          )}
        </Reveal>
      ))}
    </div>
  );
}
