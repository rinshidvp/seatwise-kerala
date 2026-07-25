import { conclusion } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { QAHoldingState } from "@/components/ui/QAHoldingState";

export function ConclusionSlide() {
  return (
    <Slide id="conclusion" ariaLabel="Conclusion and Q and A" className="pb-24">
      <Reveal>
        <Eyebrow>{conclusion.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{conclusion.headline}</h2>
      </Reveal>
      <Reveal delay={0.1}>
        <p className="lede mt-5">{conclusion.lede}</p>
      </Reveal>
      {conclusion.narrative.map((para, i) => (
        <Reveal key={para} delay={0.15 + i * 0.05}>
          <p className="mt-4 max-w-[58ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <Reveal delay={0.2}>
        <div className="mt-8 flex flex-col gap-2 font-mono text-[0.95rem] font-semibold text-foreground-dim">
          {conclusion.links.map((link) => (
            <span key={link.label}>
              {link.label} ·{" "}
              <a
                href={link.href}
                target="_blank"
                rel="noopener noreferrer"
                className="text-accent underline decoration-accent/50 underline-offset-2"
              >
                {link.text}
              </a>
            </span>
          ))}
        </div>
      </Reveal>

      <div className="mt-10 grid items-center gap-8 lg:grid-cols-[1fr_auto]">
        <div>
          <Reveal delay={0.26}>
            <p className="text-[1.3rem] font-extrabold text-accent">{conclusion.thanks}</p>
          </Reveal>
          <div className="mt-6 grid gap-3 sm:grid-cols-2">
            {conclusion.promptChips.map((chip, i) => (
              <Reveal key={chip.short} delay={0.3 + i * 0.05}>
                <Card className="p-4">
                  <p className="text-[0.98rem] font-bold leading-snug text-paper-ink">{chip.short}</p>
                  <p className="mt-1 text-[0.82rem] leading-snug text-paper-ink-dim">{chip.full}</p>
                </Card>
              </Reveal>
            ))}
          </div>
        </div>
        <Reveal delay={0.32}>
          <QAHoldingState />
        </Reveal>
      </div>
    </Slide>
  );
}
