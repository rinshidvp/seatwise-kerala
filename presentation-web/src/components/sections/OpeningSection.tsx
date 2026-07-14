import { opening } from "@/content/sections";
import { ParallaxLayer } from "@/components/motion/ParallaxLayer";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { DeskGrid } from "@/components/ui/DeskGrid";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function OpeningSection() {
  return (
    <section id="opening" className="section-shell" aria-label="Opening">
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{opening.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h1 className="display-xl text-foreground">
            {opening.headline[0]}
            <br />
            {opening.headline[1]}
          </h1>
        </Reveal>

        <div className="mt-8 grid items-center gap-8 lg:grid-cols-[1.15fr_0.85fr] lg:gap-10">
          <div>
            <Reveal delay={0.1}>
              <p className="lede">{opening.lede}</p>
            </Reveal>
            {opening.narrative.map((para, i) => (
              <Reveal key={para} delay={0.15 + i * 0.05}>
                <p className="mt-4 max-w-[52ch] text-[1.02rem] leading-relaxed text-foreground-dim">
                  {para}
                </p>
              </Reveal>
            ))}
            <Reveal delay={0.25}>
              <p className="mt-6 font-mono text-[0.9rem] tracking-wide text-foreground-faint">
                {opening.meta}
              </p>
            </Reveal>
          </div>
          <ParallaxLayer offset={24}>
            <Reveal delay={0.12}>
              <Card className="p-5">
                <DeskGrid />
              </Card>
            </Reveal>
          </ParallaxLayer>
        </div>

        <div className="mt-10 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {opening.team.map((member, i) => (
            <Reveal key={member.num} delay={0.1 + i * 0.06}>
              <Card className="p-4">
                <div className="mb-2 flex h-7 w-7 items-center justify-center rounded-full bg-paper-ink font-mono text-[0.85rem] font-extrabold text-paper-2">
                  {member.num}
                </div>
                <div className="font-mono text-[0.85rem] font-bold uppercase tracking-wide text-accent-ink">
                  {member.role}
                </div>
                <div className="mt-1 text-[1.1rem] font-extrabold">{member.name}</div>
                <p className="mt-2 text-[0.95rem] leading-snug text-paper-ink-dim">
                  {member.focus}
                </p>
              </Card>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}
