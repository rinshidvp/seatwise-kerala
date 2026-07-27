import { roadmap } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function RoadmapSlide() {
  return (
    <Slide id="future" ariaLabel="Future Plans and Roadmap">
      <Reveal>
        <Eyebrow>{roadmap.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{roadmap.headline}</h2>
      </Reveal>
      {roadmap.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-3 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <Reveal delay={0.2}>
        <div className="relative mt-8">
          <div
            className="absolute top-[22px] right-[22px] left-[22px] hidden h-0.5 bg-line md:block"
            aria-hidden="true"
          />
          <div className="grid gap-5 md:grid-cols-3">
            {roadmap.phases.map((phase) => (
              <div key={phase.badge} className="flex flex-col gap-3">
                <div className="relative z-10 flex h-11 w-11 items-center justify-center rounded-full border-4 border-background bg-accent font-mono text-[1.1rem] font-extrabold text-white">
                  {phase.badge}
                </div>
                <h4 className="text-[1.1rem] font-extrabold text-foreground">{phase.title}</h4>
                <span className="font-mono text-[0.85rem] font-bold uppercase tracking-wide text-accent">
                  {phase.timeframe}
                </span>
                <p className="text-[0.98rem] leading-relaxed text-foreground-dim">{phase.detail}</p>
              </div>
            ))}
          </div>
        </div>
      </Reveal>

      <Reveal delay={0.4}>
        <p className="mt-6 max-w-[62ch] text-[0.95rem] leading-relaxed text-foreground-dim">
          {roadmap.buildNote}
        </p>
      </Reveal>
    </Slide>
  );
}
