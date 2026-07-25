import { objectives } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function ObjectivesSlide() {
  return (
    <Slide id="objectives" ariaLabel="Objectives">
      <Reveal>
        <Eyebrow>{objectives.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{objectives.headline}</h2>
      </Reveal>
      {objectives.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <div className="mt-8 grid gap-4 sm:grid-cols-2">
        {objectives.items.map((item, i) => (
          <Reveal key={item.num} delay={0.12 + i * 0.06}>
            <Card className="flex gap-4 p-5">
              <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-accent font-mono text-[0.9rem] font-extrabold text-white">
                {item.num}
              </span>
              <div>
                <h3 className="text-[1.05rem] font-extrabold text-paper-ink">{item.title}</h3>
                <p className="mt-2 text-[0.95rem] leading-snug text-paper-ink-dim">{item.detail}</p>
              </div>
            </Card>
          </Reveal>
        ))}
      </div>
    </Slide>
  );
}
