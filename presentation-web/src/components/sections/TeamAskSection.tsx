import { teamAsk } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function TeamAskSection() {
  return (
    <section id="team-ask" className="section-shell" aria-label="Team and The Ask">
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{teamAsk.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-lg text-foreground">{teamAsk.headline}</h2>
        </Reveal>
        {teamAsk.narrative.map((para, i) => (
          <Reveal key={para} delay={0.1 + i * 0.05}>
            <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <div className="mt-8 grid gap-3 sm:grid-cols-2">
          {teamAsk.roles.map((role, i) => (
            <Reveal key={role.member} delay={0.12 + i * 0.05}>
              <div className="rounded-xl border border-line bg-foreground/4 px-4 py-3">
                <span className="font-extrabold text-foreground">{role.member}</span>
                <span className="text-foreground-dim"> - {role.owns}</span>
              </div>
            </Reveal>
          ))}
        </div>

        <div className="mt-8 grid gap-4 md:grid-cols-2">
          {teamAsk.asks.map((ask, i) => (
            <Reveal key={ask.short} delay={0.15 + i * 0.06}>
              <Card className="flex h-full items-center p-6">
                <div>
                  <p className="text-[1.15rem] font-extrabold leading-snug text-paper-ink">
                    {ask.short}
                  </p>
                  <p className="mt-2 text-[0.95rem] leading-relaxed text-paper-ink-dim">
                    {ask.full}
                  </p>
                </div>
              </Card>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}
