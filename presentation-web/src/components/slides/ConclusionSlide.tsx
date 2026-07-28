import { conclusion } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function ConclusionSlide() {
  return (
    <Slide id="conclusion" ariaLabel="Conclusion">
      <Reveal>
        <Eyebrow>{conclusion.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{conclusion.headline}</h2>
      </Reveal>
      <Reveal delay={0.1}>
        <p className="lede mt-5">{conclusion.lede}</p>
      </Reveal>
      {conclusion.narrative.map((para, i) => (
        <Reveal key={para} delay={0.15 + i * 0.05}>
          <p className="mt-4 max-w-[58ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <Reveal delay={0.2}>
        <div className="mt-8 flex flex-col gap-2 font-mono text-[0.95rem] font-semibold text-foreground-dim">
          {conclusion.links.map((link) => (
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
    </Slide>
  );
}
