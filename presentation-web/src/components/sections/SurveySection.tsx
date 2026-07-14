import { survey } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { BarChart } from "@/components/ui/BarChart";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { Building2, GraduationCap, Users } from "lucide-react";

const whoIcons = [Users, GraduationCap, Building2];

export function SurveySection() {
  return (
    <section id="survey" className="section-shell" aria-label="Ground Reality and Survey">
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{survey.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-lg text-foreground">{survey.headline}</h2>
        </Reveal>
        {survey.narrative.map((para, i) => (
          <Reveal key={para} delay={0.1 + i * 0.05}>
            <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <div className="mt-8 grid gap-4 lg:grid-cols-2">
          <Reveal delay={0.15}>
            <Card className="flex h-full flex-col p-5">
              <h3 className="mb-4 text-[1.1rem] font-extrabold text-paper-ink">
                {survey.whoAsked.title}
              </h3>
              <ul className="flex flex-col gap-3">
                {survey.whoAsked.groups.map((group, i) => {
                  const Icon = whoIcons[i];
                  return (
                    <li
                      key={group}
                      className="flex items-center gap-3 text-[1.02rem] font-bold text-paper-ink"
                    >
                      <Icon size={22} className="text-accent-ink" strokeWidth={1.7} />
                      {group}
                    </li>
                  );
                })}
              </ul>
              <div className="mt-auto border-t border-black/10 pt-4">
                <span className="font-sans text-[2rem] font-extrabold text-accent-ink">
                  {survey.whoAsked.target}
                </span>
                <p className="mt-1 text-[0.95rem] font-semibold text-paper-ink-dim">
                  {survey.whoAsked.targetLabel}
                </p>
              </div>
            </Card>
          </Reveal>

          <Reveal delay={0.2}>
            <Card className="p-5">
              <h3 className="mb-2 text-[1.1rem] font-extrabold text-paper-ink">
                {survey.earlySignal.title}
              </h3>
              <BarChart items={survey.earlySignal.bars} />
              <span className="mt-4 inline-block rounded-md border border-risk/30 bg-risk/10 px-2.5 py-1 font-mono text-[0.75rem] font-bold uppercase tracking-wide text-risk-ink">
                {survey.earlySignal.disclaimer}
              </span>
            </Card>
          </Reveal>
        </div>

        <div className="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6">
          {survey.questions.map((q, i) => (
            <Reveal key={q.num} delay={0.1 + i * 0.04}>
              <Card className="p-4 text-center">
                <div className="mx-auto mb-2 flex h-8 w-8 items-center justify-center rounded-full bg-accent font-mono text-[0.85rem] font-extrabold text-paper-ink">
                  {q.num}
                </div>
                <p className="text-[0.92rem] font-bold leading-snug text-paper-ink">
                  {q.short}
                </p>
                <p className="mt-2 text-[0.8rem] leading-snug text-paper-ink-dim">
                  {q.full}
                </p>
              </Card>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}
