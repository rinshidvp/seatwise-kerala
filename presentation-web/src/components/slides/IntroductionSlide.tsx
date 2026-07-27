import { introduction } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { ImageFrame } from "@/components/ui/ImageFrame";

export function IntroductionSlide() {
  return (
    <Slide id="introduction" ariaLabel="Introduction">
      <div className="grid items-center gap-8 lg:grid-cols-[1.05fr_0.95fr]">
        <div>
          <Reveal>
            <Eyebrow>{introduction.eyebrow}</Eyebrow>
          </Reveal>
          <Reveal delay={0.05}>
            <h1 className="display-xl text-foreground">
              {introduction.headline[0]}
              <br />
              {introduction.headline[1]}
            </h1>
          </Reveal>
          <Reveal delay={0.1}>
            <p className="lede mt-6">{introduction.lede}</p>
          </Reveal>
          <Reveal delay={0.15}>
            <ul className="mt-5 flex max-w-[62ch] flex-col gap-2.5">
              {introduction.points.map((point) => (
                <li
                  key={point}
                  className="flex items-start gap-2.5 text-[1.02rem] leading-relaxed text-foreground-dim"
                >
                  <span className="mt-[0.6em] h-1.5 w-1.5 shrink-0 rounded-full bg-accent-ink" />
                  {point}
                </li>
              ))}
            </ul>
          </Reveal>
          <Reveal delay={0.25}>
            <p className="mt-6 font-mono text-[0.9rem] tracking-wide text-foreground-faint">
              {introduction.meta}
            </p>
          </Reveal>
        </div>

        <Reveal delay={0.2}>
          <ImageFrame
            src={introduction.visual}
            alt="A teacher overwhelmed by manual seating paperwork, then relaxed after using SeatWise"
            aspectRatio="3 / 2"
          />
        </Reveal>
      </div>
    </Slide>
  );
}
