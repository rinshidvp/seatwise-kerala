import { Database } from "lucide-react";
import { pipeline } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { PipelineFlow } from "@/components/ui/PipelineFlow";

export function PipelineSlide() {
  return (
    <Slide id="pipeline" ariaLabel="The Process Pipeline">
      <Reveal>
        <Eyebrow>{pipeline.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="display-xl text-foreground">{pipeline.headline}</h2>
      </Reveal>
      {pipeline.narrative.map((para) => (
        <Reveal key={para} delay={0.1}>
          <p className="lede mt-3">{para}</p>
        </Reveal>
      ))}

      <Reveal delay={0.15}>
        <div className="mt-8">
          <PipelineFlow phases={pipeline.phases} />
        </div>
      </Reveal>

      <Reveal delay={0.3}>
        <div className="callout-block mt-6 flex items-start gap-3 text-[1rem]">
          <Database size={22} className="mt-0.5 shrink-0 text-accent" strokeWidth={1.8} />
          <span>{pipeline.dbNote}</span>
        </div>
      </Reveal>
    </Slide>
  );
}
