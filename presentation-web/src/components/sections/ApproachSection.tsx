import { approach } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { ArrowRight } from "lucide-react";

export function ApproachSection() {
  return (
    <section id="approach" className="section-shell" aria-label="Our Proposed System">
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{approach.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-lg text-foreground">{approach.headline}</h2>
        </Reveal>
        {approach.narrative.map((para, i) => (
          <Reveal key={para} delay={0.1 + i * 0.05}>
            <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <div className="mt-8 flex flex-col gap-3">
          {approach.pairs.map((pair, i) => (
            <Reveal key={pair.label} delay={0.12 + i * 0.05}>
              <Card className="grid items-center gap-3 p-4 md:grid-cols-[150px_1fr_auto_1fr]">
                <h4 className="font-mono text-[0.85rem] font-extrabold uppercase tracking-wide text-paper-ink-dim">
                  {pair.label}
                </h4>
                <span className="text-[0.98rem] font-semibold text-paper-ink-dim line-through decoration-risk/60 decoration-[1.5px]">
                  {pair.before}
                </span>
                <ArrowRight size={18} className="hidden text-accent-ink md:block" />
                <span className="text-[1.02rem] font-bold text-paper-ink">
                  {pair.after}
                </span>
              </Card>
            </Reveal>
          ))}
        </div>

        <Reveal delay={0.25}>
          <blockquote className="callout-block">
            The packing algorithm never needed to know whether{" "}
            <em>grouping</em> meant branch, division, or class-section. Not a rewrite
            — a platform hiding inside an already-correct algorithm.
          </blockquote>
        </Reveal>
      </div>
    </section>
  );
}
