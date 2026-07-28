import { ClipboardList, Clock, ShieldAlert } from "lucide-react";
import { problem } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { StatCard } from "@/components/ui/StatCard";

const icons = {
  Time: Clock,
  Risk: ShieldAlert,
  Accountability: ClipboardList,
};

export function ProblemSlide() {
  return (
    <Slide id="problem" ariaLabel="Problem Statement">
      <Reveal>
        <Eyebrow>{problem.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{problem.headline}</h2>
      </Reveal>
      <Reveal delay={0.1}>
        <ul className="mt-3 flex max-w-[62ch] flex-col gap-1.5">
          {problem.narrative.map((point) => (
            <li
              key={point}
              className="flex items-start gap-2.5 text-[1rem] leading-snug text-foreground-dim"
            >
              <span className="mt-[0.55em] h-1.5 w-1.5 shrink-0 rounded-full bg-accent-ink" />
              {point}
            </li>
          ))}
        </ul>
      </Reveal>

      <div className="mt-6 grid gap-4 md:grid-cols-3">
        {problem.stats.map((stat, i) => (
          <Reveal key={stat.label} delay={0.15 + i * 0.06}>
            <StatCard value={stat.value} suffix={stat.suffix} label={stat.label} />
          </Reveal>
        ))}
      </div>

      <div className="mt-4 grid gap-4 md:grid-cols-3">
        {problem.trio.map((item, i) => {
          const Icon = icons[item.title as keyof typeof icons];
          const isRisk = item.variant === "risk";
          return (
            <Reveal key={item.title} delay={0.24 + i * 0.06}>
              <Card className="flex h-full flex-col gap-2 p-5">
                <div
                  className={`flex h-9 w-9 items-center justify-center rounded-xl ${
                    isRisk ? "bg-risk/10 text-risk" : "bg-accent/10 text-accent"
                  }`}
                >
                  <Icon size={19} strokeWidth={1.8} />
                </div>
                <h3 className="text-[1rem] font-bold text-foreground">{item.title}</h3>
                <p className="text-[0.95rem] font-semibold text-foreground-dim">{item.description}</p>
                <p className="text-[0.85rem] leading-snug text-foreground-dim/90">{item.detail}</p>
              </Card>
            </Reveal>
          );
        })}
      </div>
    </Slide>
  );
}
