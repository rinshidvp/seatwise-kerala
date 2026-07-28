import { motivation } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { BarChart } from "@/components/ui/BarChart";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { Table } from "@/components/ui/Table";
import { Building2, GraduationCap, Users } from "lucide-react";

const whoIcons = [Users, GraduationCap, Building2];

export function MotivationSlide() {
  return (
    <Slide id="motivation" ariaLabel="Motivation and Ground Reality">
      <Reveal>
        <Eyebrow>{motivation.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{motivation.headline}</h2>
      </Reveal>
      {motivation.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-3 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <div className="mt-5 grid gap-3 lg:grid-cols-2">
        <Reveal delay={0.15}>
          <Card className="flex h-full flex-col p-3.5">
            <h3 className="mb-3 text-[1.05rem] font-extrabold text-paper-ink">
              {motivation.whoAsked.title}
            </h3>
            <ul className="flex flex-col gap-2">
              {motivation.whoAsked.groups.map((group, i) => {
                const Icon = whoIcons[i];
                return (
                  <li key={group} className="flex items-center gap-3 text-[1rem] font-bold text-paper-ink">
                    <Icon size={20} className="text-accent-ink" strokeWidth={1.7} />
                    {group}
                  </li>
                );
              })}
            </ul>
            <div className="mt-auto border-t border-black/10 pt-3">
              <span className="font-sans text-[1.75rem] font-extrabold text-accent-ink">
                {motivation.whoAsked.target}
              </span>
              <p className="mt-1 text-[0.9rem] font-semibold text-paper-ink-dim">
                {motivation.whoAsked.targetLabel}
              </p>
            </div>
          </Card>
        </Reveal>

        <Reveal delay={0.2}>
          <Card className="p-3.5">
            <h3 className="mb-1.5 text-[1.05rem] font-extrabold text-paper-ink">
              {motivation.earlySignal.title}
            </h3>
            <BarChart items={motivation.earlySignal.bars} />
            <span className="mt-3 inline-block rounded-md border border-positive/30 bg-positive/10 px-2.5 py-1 font-mono text-[0.75rem] font-bold uppercase tracking-wide text-positive-ink">
              {motivation.earlySignal.disclaimer}
            </span>
          </Card>
        </Reveal>
      </div>

      <Reveal delay={0.25}>
        <Table
          className="mt-4"
          headers={["#", "Question"]}
          rows={motivation.questions.map((q) => [q.num, q.full])}
        />
      </Reveal>
    </Slide>
  );
}
