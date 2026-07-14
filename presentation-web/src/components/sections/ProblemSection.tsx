import { problem } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { StatCounter } from "@/components/ui/StatCounter";
import { AlertTriangle, Clock, FileText } from "lucide-react";

const icons = {
  Time: Clock,
  Risk: AlertTriangle,
  Accountability: FileText,
};

export function ProblemSection() {
  return (
    <section id="problem" className="section-shell" aria-label="The Problem">
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{problem.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-lg text-foreground">{problem.headline}</h2>
        </Reveal>
        {problem.narrative.map((para, i) => (
          <Reveal key={para} delay={0.1 + i * 0.05}>
            <p className="mt-4 max-w-[60ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <div className="mt-8 grid gap-4 md:grid-cols-3">
          {problem.stats.map((stat, i) => (
            <Reveal key={stat.label} delay={0.15 + i * 0.06}>
              <Card className="p-6">
                <StatCounter value={stat.value} suffix={stat.suffix} />
                <p className="mt-2 text-[1.05rem] font-semibold text-paper-ink-dim">
                  {stat.label}
                </p>
              </Card>
            </Reveal>
          ))}
        </div>

        <div className="mt-4 grid gap-4 md:grid-cols-3">
          {problem.trio.map((item, i) => {
            const Icon = icons[item.title as keyof typeof icons];
            return (
              <Reveal key={item.title} delay={0.2 + i * 0.06}>
                <Card className="flex flex-col gap-3 p-5">
                  <Icon
                    size={26}
                    className={
                      item.variant === "risk" ? "text-risk-ink" : "text-accent-ink"
                    }
                    strokeWidth={1.7}
                  />
                  <h3 className="text-[1.05rem] font-extrabold text-paper-ink">
                    {item.title}
                  </h3>
                  <p className="text-[1rem] font-semibold text-paper-ink-dim">
                    {item.description}
                  </p>
                  <p className="text-[0.95rem] leading-snug text-paper-ink-dim/90">
                    {item.detail}
                  </p>
                </Card>
              </Reveal>
            );
          })}
        </div>
      </div>
    </section>
  );
}
