import { techStackCurrent } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { FlowDiagram } from "@/components/ui/FlowDiagram";

export function TechStackCurrentSlide() {
  return (
    <Slide id="techstack-current" ariaLabel="System Architecture — Current Stack">
      <Reveal>
        <Eyebrow>{techStackCurrent.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{techStackCurrent.headline}</h2>
      </Reveal>
      {techStackCurrent.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <Reveal delay={0.18}>
        <div className="mt-8">
          <p className="mb-3 text-[0.9rem] font-semibold text-foreground-dim">
            {techStackCurrent.currentStackLabel}
          </p>
          <FlowDiagram items={techStackCurrent.currentStack} />
        </div>
      </Reveal>
    </Slide>
  );
}
