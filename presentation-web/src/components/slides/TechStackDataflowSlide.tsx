import { techStackDataflow } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { FlowDiagram } from "@/components/ui/FlowDiagram";

export function TechStackDataflowSlide() {
  const items = techStackDataflow.dataFlow.map((step, i) => ({
    label: `0${i + 1}`,
    caption: step,
  }));

  return (
    <Slide id="techstack-dataflow" ariaLabel="System Architecture — Data Flow">
      <Reveal>
        <Eyebrow>{techStackDataflow.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{techStackDataflow.headline}</h2>
      </Reveal>
      {techStackDataflow.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <Reveal delay={0.18}>
        <div className="mt-8">
          <FlowDiagram items={items} />
        </div>
      </Reveal>
    </Slide>
  );
}
