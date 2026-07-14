import { roadmap } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function RoadmapSection() {
  return (
    <section id="roadmap" className="section-shell" aria-label="Roadmap">
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{roadmap.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-lg text-foreground">{roadmap.headline}</h2>
        </Reveal>
        {roadmap.narrative.map((para, i) => (
          <Reveal key={para} delay={0.1 + i * 0.05}>
            <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <Reveal delay={0.15}>
          <div className="relative mt-10">
            <div
              className="absolute top-[22px] right-[22px] left-[22px] hidden h-0.5 bg-line md:block"
              aria-hidden="true"
            />
            <div className="grid gap-6 md:grid-cols-3">
              {roadmap.phases.map((phase) => (
                <div key={phase.badge} className="flex flex-col gap-3">
                  <div className="relative z-10 flex h-11 w-11 items-center justify-center rounded-full border-4 border-background bg-accent font-mono text-[1.1rem] font-extrabold text-paper-ink">
                    {phase.badge}
                  </div>
                  <h4 className="text-[1.1rem] font-extrabold text-foreground">
                    {phase.title}
                  </h4>
                  <span className="font-mono text-[0.85rem] font-bold uppercase tracking-wide text-accent">
                    {phase.timeframe}
                  </span>
                  <p className="text-[0.98rem] leading-relaxed text-foreground-dim">
                    {phase.detail}
                  </p>
                </div>
              ))}
            </div>
          </div>
        </Reveal>

        <Reveal delay={0.22}>
          <div className="mt-10 border-t border-dashed border-line pt-6">
            <div className="mb-3 font-mono text-[0.85rem] font-bold uppercase tracking-wide text-foreground-faint">
              {roadmap.deferredLabel}
            </div>
            <div className="flex flex-wrap gap-2">
              {roadmap.deferred.map((item) => (
                <span
                  key={item.label}
                  title={item.reason}
                  className="rounded-lg border border-dashed border-line bg-foreground/4 px-3 py-2 font-mono text-[0.88rem] font-semibold text-foreground-faint"
                >
                  {item.label}
                </span>
              ))}
            </div>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
