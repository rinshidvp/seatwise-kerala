import { GraduationCap, Users } from "lucide-react";
import { title } from "@/content/sections";
import { speakers } from "@/content/speakers";
import { Slide } from "@/components/layout/Slide";
import { ParallaxLayer } from "@/components/motion/ParallaxLayer";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { ImageFrame } from "@/components/ui/ImageFrame";

export function TitleSlide() {
  return (
    <Slide id="title" ariaLabel="Title">
      <Reveal>
        <Eyebrow>{title.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h1 className="display-xl text-foreground">{title.topic}</h1>
      </Reveal>
      <Reveal delay={0.1}>
        <p className="lede mt-3">{title.tagline}</p>
      </Reveal>
      <Reveal delay={0.14}>
        <p className="mt-4 inline-block rounded-full border border-line px-4 py-1.5 text-[0.85rem] font-medium text-foreground-dim">
          {title.subtitle}
        </p>
      </Reveal>

      <div className="mt-10 grid items-start gap-6 lg:grid-cols-[1fr_0.85fr] lg:gap-8">
        <div className="grid gap-4 sm:grid-cols-2">
          <Reveal delay={0.18}>
            <Card className="h-full p-6">
              <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-accent/10 text-accent">
                <Users size={18} strokeWidth={1.8} />
              </div>
              <p className="mt-3 text-[0.8rem] font-semibold uppercase tracking-wide text-foreground-faint">
                Team
              </p>
              <div className="mt-3 grid grid-cols-2 gap-3">
                {speakers.map((speaker) => (
                  <div key={speaker.id}>
                    <div className="text-[0.7rem] font-semibold uppercase tracking-wide text-foreground-faint">
                      {speaker.name}
                    </div>
                    <div className="mt-0.5 text-[0.95rem] font-bold text-foreground">{speaker.roll}</div>
                  </div>
                ))}
              </div>
            </Card>
          </Reveal>
          <Reveal delay={0.22}>
            <Card className="h-full p-6">
              <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-accent/10 text-accent">
                <GraduationCap size={18} strokeWidth={1.8} />
              </div>
              <p className="mt-3 text-[0.8rem] font-semibold uppercase tracking-wide text-foreground-faint">
                Guided by
              </p>
              <div className="mt-3 space-y-3">
                <div>
                  <div className="text-[0.7rem] font-semibold uppercase tracking-wide text-foreground-faint">
                    Guide
                  </div>
                  <div className="mt-0.5 text-[0.95rem] font-bold text-foreground">{title.guideName}</div>
                </div>
                <div>
                  <div className="text-[0.7rem] font-semibold uppercase tracking-wide text-foreground-faint">
                    Department
                  </div>
                  <div className="mt-0.5 text-[0.95rem] font-bold text-foreground">{title.department}</div>
                </div>
                <div>
                  <div className="text-[0.7rem] font-semibold uppercase tracking-wide text-foreground-faint">
                    College
                  </div>
                  <div className="mt-0.5 text-[0.95rem] font-bold text-foreground">{title.collegeName}</div>
                </div>
              </div>
            </Card>
          </Reveal>
        </div>
        <ParallaxLayer offset={24}>
          <Reveal delay={0.16}>
            <div className="relative isolate">
              <div
                aria-hidden
                className="absolute -inset-3 -z-10 scale-105 rounded-[2rem] bg-cover bg-center opacity-60 blur-2xl"
                style={{ backgroundImage: `url(${title.heroImage})` }}
              />
              <Card className="rounded-3xl p-4">
                <ImageFrame
                  src={title.heroImage}
                  alt="A teacher invigilating students writing an exam in an orderly seating arrangement"
                  caption={title.heroCaption}
                  aspectRatio="5 / 4"
                  imageClassName="object-[center_20%]"
                  className="[&_figcaption]:text-center"
                />
              </Card>
            </div>
          </Reveal>
        </ParallaxLayer>
      </div>
    </Slide>
  );
}
