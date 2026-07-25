import { techStackFuture } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { ArchitectureDiagram } from "@/components/ui/ArchitectureDiagram";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function TechStackFutureSlide() {
  return (
    <Slide id="techstack-future" ariaLabel="System Architecture — Future Platform">
      <Reveal>
        <Eyebrow>{techStackFuture.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{techStackFuture.headline}</h2>
      </Reveal>
      {techStackFuture.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <Reveal delay={0.18}>
        <div className="mt-8">
          <ArchitectureDiagram layers={techStackFuture.architecture} />
        </div>
      </Reveal>

      <Reveal delay={0.3}>
        <p className="mt-6 max-w-[64ch] text-[0.9rem] leading-relaxed text-foreground-faint">
          {techStackFuture.futureStackNote}
        </p>
      </Reveal>
    </Slide>
  );
}
