import { thankYou, title } from "@/content/sections";
import { speakers } from "@/content/speakers";
import { Slide } from "@/components/layout/Slide";
import { ParallaxLayer } from "@/components/motion/ParallaxLayer";
import { Reveal } from "@/components/motion/Reveal";

export function ThankYouSlide() {
  return (
    <Slide id="thankyou" ariaLabel="Thank You" className="relative">
      <div aria-hidden className="pointer-events-none absolute inset-0 -z-10 overflow-hidden">
        <ParallaxLayer offset={20}>
          <div className="absolute -top-28 -right-20 h-[26rem] w-[26rem] rounded-full bg-accent/10 blur-3xl" />
        </ParallaxLayer>
        <ParallaxLayer offset={-16}>
          <div className="absolute -bottom-32 -left-20 h-[22rem] w-[22rem] rounded-full bg-accent-2/10 blur-3xl" />
        </ParallaxLayer>
      </div>

      <div className="flex flex-col items-center py-6 text-center">
        <Reveal>
          <span className="eyebrow">{thankYou.eyebrow}</span>
        </Reveal>
        <Reveal delay={0.06}>
          <h1 className="display-xl text-foreground">{thankYou.headline}</h1>
        </Reveal>
        <Reveal delay={0.12}>
          <p className="lede mx-auto mt-4 max-w-[48ch]">{thankYou.message}</p>
        </Reveal>

        <Reveal delay={0.18}>
          <div className="mt-3 flex items-center gap-2">
            <span className="h-1.5 w-1.5 rounded-full bg-accent" />
            <span className="h-1.5 w-8 rounded-full bg-accent/40" />
            <span className="h-1.5 w-1.5 rounded-full bg-accent" />
          </div>
        </Reveal>

        <Reveal delay={0.24}>
          <div className="mt-10 flex flex-wrap justify-center gap-x-7 gap-y-6">
            {speakers.map((speaker) => (
              <div key={speaker.id} className="flex w-24 flex-col items-center gap-2">
                <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-accent text-[0.8rem] font-bold text-white">
                  {speaker.initials}
                </span>
                <div className="flex h-8 items-center text-[0.78rem] font-semibold leading-snug text-foreground">
                  {speaker.name}
                </div>
                <div className="font-mono text-[0.68rem] text-foreground-faint">{speaker.roll}</div>
              </div>
            ))}
          </div>
        </Reveal>

        <Reveal delay={0.3}>
          <p className="mt-8 text-[0.85rem] text-foreground-dim">
            Guided by <span className="font-semibold text-foreground">{title.guideName}</span>
            {" · "}
            {title.department}
            {" · "}
            {title.collegeName}
          </p>
        </Reveal>

        <Reveal delay={0.36}>
          <div className="mt-8 flex flex-wrap items-center justify-center gap-3">
            {thankYou.links.map((link) => (
              <a
                key={link.label}
                href={link.href}
                target="_blank"
                rel="noopener noreferrer"
                className="rounded-full border border-line px-4 py-1.5 font-mono text-[0.82rem] font-semibold text-accent underline decoration-accent/40 underline-offset-2 transition-colors hover:bg-accent/5"
              >
                {link.text}
              </a>
            ))}
          </div>
        </Reveal>
      </div>
    </Slide>
  );
}
