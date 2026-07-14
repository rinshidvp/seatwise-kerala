import { architecture } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { SeatDemo } from "@/components/ui/SeatDemo";
import { ArrowRight } from "lucide-react";

export function ArchitectureSection() {
  return (
    <section
      id="architecture"
      className="section-shell"
      aria-label="Architecture and How It Works"
    >
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{architecture.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-lg text-foreground">{architecture.headline}</h2>
        </Reveal>
        {architecture.narrative.map((para, i) => (
          <Reveal key={para} delay={0.1 + i * 0.05}>
            <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <Reveal delay={0.15}>
          <div className="mt-8 flex flex-wrap items-stretch gap-2">
            {architecture.phases.map((phase, i) => (
              <div key={phase.num} className="flex flex-1 min-w-[160px] items-stretch gap-2">
                <Card className="flex-1 p-4">
                  <span className="font-mono text-[0.9rem] font-extrabold text-accent-ink">
                    {phase.num}
                  </span>
                  <h4 className="mt-1 text-[1.05rem] font-extrabold text-paper-ink">
                    {phase.title}
                  </h4>
                  <small className="mt-2 block text-[0.95rem] font-semibold leading-snug text-paper-ink-dim">
                    {phase.detail}
                  </small>
                  <p className="mt-2 text-[0.9rem] leading-snug text-paper-ink-dim/90">
                    {phase.expanded}
                  </p>
                </Card>
                {i < architecture.phases.length - 1 && (
                  <ArrowRight
                    size={20}
                    className="hidden shrink-0 self-center text-foreground-faint lg:block"
                  />
                )}
              </div>
            ))}
          </div>
        </Reveal>

        <div className="mt-8 grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
          <Reveal delay={0.2}>
            <Card className="p-2">
              <SeatDemo />
            </Card>
          </Reveal>
          <div>
            <Reveal delay={0.22}>
              <p className="text-[1rem] font-semibold text-foreground-dim">
                {architecture.stackLabel}
              </p>
              <div className="mt-4 flex flex-wrap gap-2">
                {architecture.stack.map((pill) => (
                  <span
                    key={pill}
                    className="rounded-full border border-line bg-foreground/7 px-3.5 py-2 font-mono text-[0.9rem] font-bold text-foreground-dim"
                  >
                    {pill}
                  </span>
                ))}
              </div>
              <p className="mt-4 text-[0.95rem] leading-relaxed text-foreground-dim">
                {architecture.stackNote}
              </p>
            </Reveal>
            <Reveal delay={0.28}>
              <Card className="mt-5 p-4 text-[1rem] font-bold leading-snug text-paper-ink">
                {architecture.dbNote}
              </Card>
            </Reveal>
          </div>
        </div>
      </div>
    </section>
  );
}
