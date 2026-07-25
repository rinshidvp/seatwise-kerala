import { feasibilityOverview } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function FeasibilityOverviewSlide() {
  return (
    <Slide id="feasibility-overview" ariaLabel="Feasibility Study — Overview">
      <Reveal>
        <Eyebrow>{feasibilityOverview.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{feasibilityOverview.headline}</h2>
      </Reveal>
      {feasibilityOverview.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <div className="mt-8 grid gap-4 md:grid-cols-3">
        {feasibilityOverview.cards.map((card, i) => (
          <Reveal key={card.title} delay={0.14 + i * 0.06}>
            <Card className="flex flex-col gap-2 p-5">
              <h3 className="text-[1.05rem] font-extrabold text-paper-ink">{card.title}</h3>
              <p className="text-[0.95rem] leading-snug text-paper-ink-dim">{card.detail}</p>
            </Card>
          </Reveal>
        ))}
      </div>
    </Slide>
  );
}
