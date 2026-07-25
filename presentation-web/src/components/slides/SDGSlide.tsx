import { sdg } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function SDGSlide() {
  return (
    <Slide id="sdg" ariaLabel="Sustainable Development Goals">
      <Reveal>
        <Eyebrow>{sdg.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{sdg.headline}</h2>
      </Reveal>
      {sdg.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <div className="mt-8 grid gap-4 md:grid-cols-2">
        {sdg.goals.map((goal, i) => (
          <Reveal key={goal.num} delay={0.14 + i * 0.08}>
            <Card highlight className="p-6">
              <span className="font-mono text-[0.85rem] font-extrabold uppercase tracking-wide text-accent-ink">
                {goal.num}
              </span>
              <h3 className="mt-2 text-[1.25rem] font-extrabold text-paper-ink">{goal.title}</h3>
              <p className="mt-3 text-[0.98rem] leading-relaxed text-paper-ink-dim">{goal.detail}</p>
            </Card>
          </Reveal>
        ))}
      </div>

      <Reveal delay={0.3}>
        <blockquote className="callout-block mt-6">{sdg.callout}</blockquote>
      </Reveal>
    </Slide>
  );
}
