import { qa } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { QAHoldingState } from "@/components/ui/QAHoldingState";

export function QASlide() {
  return (
    <Slide id="qa" ariaLabel="Questions and Answers" className="pb-24">
      <Reveal>
        <Eyebrow>{qa.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{qa.headline}</h2>
      </Reveal>

      <div className="mt-10 grid items-center gap-8 lg:grid-cols-[1fr_auto]">
        <div className="grid gap-3 sm:grid-cols-2">
          {qa.promptChips.map((chip, i) => (
            <Reveal key={chip.short} delay={0.1 + i * 0.05}>
              <Card className="p-4">
                <p className="text-[0.98rem] font-bold leading-snug text-paper-ink">{chip.short}</p>
                <p className="mt-1 text-[0.82rem] leading-snug text-paper-ink-dim">{chip.full}</p>
              </Card>
            </Reveal>
          ))}
        </div>
        <Reveal delay={0.3}>
          <QAHoldingState />
        </Reveal>
      </div>
    </Slide>
  );
}
