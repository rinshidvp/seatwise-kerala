import { impact } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { Building2, GraduationCap, ShieldCheck, Users } from "lucide-react";

const icons = [Users, GraduationCap, Building2, ShieldCheck];

export function ImpactSection() {
  return (
    <section
      id="impact"
      className="section-shell"
      aria-label="Social Relevance and Impact"
    >
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{impact.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-lg text-foreground">{impact.headline}</h2>
        </Reveal>
        {impact.narrative.map((para, i) => (
          <Reveal key={para} delay={0.1 + i * 0.05}>
            <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <div className="mt-8 grid gap-4 md:grid-cols-2">
          {impact.cards.map((card, i) => {
            const Icon = icons[i];
            return (
              <Reveal key={card.title} delay={0.12 + i * 0.06}>
                <Card className="flex items-start gap-4 p-5">
                  <Icon
                    size={26}
                    className={
                      card.variant === "positive"
                        ? "shrink-0 text-positive-ink"
                        : "shrink-0 text-accent-ink"
                    }
                    strokeWidth={1.7}
                  />
                  <div>
                    <h4 className="text-[1.05rem] font-extrabold text-paper-ink">
                      {card.title}
                    </h4>
                    <p className="mt-2 text-[1rem] font-semibold text-paper-ink-dim">
                      {card.description}
                    </p>
                    <p className="mt-2 text-[0.95rem] leading-snug text-paper-ink-dim/90">
                      {card.detail}
                    </p>
                  </div>
                </Card>
              </Reveal>
            );
          })}
        </div>
      </div>
    </section>
  );
}
