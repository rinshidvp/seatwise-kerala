import { closing } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function ClosingSection() {
  return (
    <section id="closing" className="section-shell pb-24" aria-label="Closing">
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{closing.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-xl text-foreground">{closing.headline}</h2>
        </Reveal>
        <Reveal delay={0.1}>
          <p className="lede mt-5">{closing.lede}</p>
        </Reveal>
        {closing.narrative.map((para, i) => (
          <Reveal key={para} delay={0.15 + i * 0.05}>
            <p className="mt-4 max-w-[58ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <Reveal delay={0.2}>
          <div className="mt-8 flex flex-col gap-2 font-mono text-[0.95rem] font-semibold text-foreground-dim">
            {closing.links.map((link) => (
              <span key={link.label}>
                {link.label} ·{" "}
                <a
                  href={link.href}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-accent underline decoration-accent/50 underline-offset-2"
                >
                  {link.text}
                </a>
              </span>
            ))}
          </div>
        </Reveal>
        <Reveal delay={0.28}>
          <p className="mt-8 text-[1.3rem] font-extrabold text-accent">
            {closing.thanks}
          </p>
        </Reveal>
      </div>
    </section>
  );
}
