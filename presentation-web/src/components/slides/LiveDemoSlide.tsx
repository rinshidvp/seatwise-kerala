import { demo } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { ImageFrame } from "@/components/ui/ImageFrame";
import { GlassDemoPreview } from "@/components/glass/GlassDemoPreview";
import { ArrowRight } from "lucide-react";

export function LiveDemoSlide() {
  return (
    <Slide id="demo" ariaLabel="Live Outputs and Demo">
      <Reveal>
        <Eyebrow>{demo.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{demo.headline}</h2>
      </Reveal>
      {demo.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <div className="mt-8 grid items-center gap-4 lg:grid-cols-[1fr_auto_1fr]">
        <Reveal delay={0.15}>
          <Card className="p-4">
            <p className="mb-3 font-mono text-[0.85rem] font-bold uppercase tracking-wide text-risk-ink">
              {demo.beforeLabel}
            </p>
            <ImageFrame src={demo.beforeImage} alt="Messy, unheadered Excel roster input" />
            <p className="mt-3 text-[0.85rem] text-paper-ink-dim">{demo.beforeCaption}</p>
          </Card>
        </Reveal>

        <ArrowRight size={28} className="mx-auto hidden text-foreground-faint lg:block" />

        <Reveal delay={0.22}>
          <Card className="p-4">
            <p className="mb-3 font-mono text-[0.85rem] font-bold uppercase tracking-wide text-positive-ink">
              {demo.afterLabel}
            </p>
            <ImageFrame src={demo.afterImage} alt="Printable seating chart output" />
            <p className="mt-3 text-[0.85rem] text-paper-ink-dim">{demo.afterCaption}</p>
          </Card>
        </Reveal>
      </div>

      <Reveal delay={0.28}>
        <p className="mt-10 font-mono text-[0.8rem] font-bold uppercase tracking-wide text-accent">
          {demo.glassConceptLabel}
        </p>
        <p className="mt-2 max-w-[62ch] text-[0.95rem] leading-relaxed text-foreground-dim">
          {demo.glassConceptCaption}
        </p>
      </Reveal>

      <Reveal delay={0.34}>
        <div className="mt-4">
          <GlassDemoPreview />
        </div>
      </Reveal>

      <Reveal delay={0.4}>
        <p className="mt-6 font-mono text-[0.8rem] font-semibold uppercase tracking-wide text-foreground-faint">
          {demo.disclaimer}
        </p>
      </Reveal>
    </Slide>
  );
}
