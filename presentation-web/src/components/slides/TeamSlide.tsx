import { team } from "@/content/sections";
import { speakers } from "@/content/speakers";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { ImageFrame } from "@/components/ui/ImageFrame";

export function TeamSlide() {
  return (
    <Slide id="team" ariaLabel="Meet the Team">
      <Reveal>
        <Eyebrow>{team.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{team.headline}</h2>
      </Reveal>
      <Reveal delay={0.1}>
        <p className="lede mt-4">{team.narrative}</p>
      </Reveal>

      <div className="mt-10 grid items-start gap-8 lg:grid-cols-[1.2fr_0.8fr]">
        <Reveal delay={0.14}>
          <ImageFrame
            src={team.groupPhoto}
            alt="The SeatWise Kerala team"
            caption="Team SeatWise Kerala"
            aspectRatio="16 / 9"
          />
        </Reveal>

        <Card className="divide-y divide-line p-1.5">
          {speakers.map((speaker, i) => (
            <Reveal key={speaker.id} delay={0.2 + i * 0.06}>
              <div className="flex items-start justify-between gap-2 px-3 py-2.5">
                <div>
                  <span className="text-[0.98rem] font-extrabold text-paper-ink">{speaker.name}</span>
                  <div className="font-mono text-[0.78rem] font-bold text-paper-ink-dim">{speaker.role}</div>
                  <p className="mt-0.5 text-[0.82rem] leading-snug text-paper-ink-dim/90">{speaker.focus}</p>
                </div>
                <span className="font-mono text-[0.72rem] font-bold text-accent-ink">{i + 1}</span>
              </div>
            </Reveal>
          ))}
        </Card>
      </div>
    </Slide>
  );
}
