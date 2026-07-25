import { impact, roadmap } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { Building2, GraduationCap, ShieldCheck, Users } from "lucide-react";

const icons = [Users, GraduationCap, Building2, ShieldCheck];

export function FutureImpactSlide() {
  return (
    <Slide id="future" ariaLabel="Future Plans and Social Impact">
      <Reveal>
        <Eyebrow>{impact.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{impact.headline}</h2>
      </Reveal>
      {impact.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-3 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <div className="mt-5 grid gap-3 md:grid-cols-2">
        {impact.cards.map((card, i) => {
          const Icon = icons[i];
          return (
            <Reveal key={card.title} delay={0.12 + i * 0.06}>
              <Card className="flex items-start gap-3 p-4">
                <Icon
                  size={26}
                  className={card.variant === "positive" ? "shrink-0 text-positive-ink" : "shrink-0 text-accent-ink"}
                  strokeWidth={1.7}
                />
                <div>
                  <h4 className="text-[1.05rem] font-extrabold text-paper-ink">{card.title}</h4>
                  <p className="mt-2 text-[1rem] font-semibold text-paper-ink-dim">{card.description}</p>
                  <p className="mt-2 text-[0.95rem] leading-snug text-paper-ink-dim/90">{card.detail}</p>
                </div>
              </Card>
            </Reveal>
          );
        })}
      </div>

      <Reveal delay={0.3}>
        <h3 className="mt-6 text-[1.2rem] font-extrabold text-foreground">{roadmap.headline}</h3>
      </Reveal>

      <Reveal delay={0.34}>
        <div className="relative mt-5">
          <div
            className="absolute top-[22px] right-[22px] left-[22px] hidden h-0.5 bg-line md:block"
            aria-hidden="true"
          />
          <div className="grid gap-5 md:grid-cols-3">
            {roadmap.phases.map((phase) => (
              <div key={phase.badge} className="flex flex-col gap-3">
                <div className="relative z-10 flex h-11 w-11 items-center justify-center rounded-full border-4 border-background bg-accent font-mono text-[1.1rem] font-extrabold text-white">
                  {phase.badge}
                </div>
                <h4 className="text-[1.1rem] font-extrabold text-foreground">{phase.title}</h4>
                <span className="font-mono text-[0.85rem] font-bold uppercase tracking-wide text-accent">
                  {phase.timeframe}
                </span>
                <p className="text-[0.98rem] leading-relaxed text-foreground-dim">{phase.detail}</p>
              </div>
            ))}
          </div>
        </div>
      </Reveal>

      <Reveal delay={0.4}>
        <p className="mt-5 max-w-[62ch] text-[0.95rem] leading-relaxed text-foreground-dim">
          {roadmap.buildNote}
        </p>
      </Reveal>
    </Slide>
  );
}
