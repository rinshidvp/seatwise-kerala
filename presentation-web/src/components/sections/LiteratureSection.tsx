import { literature } from "@/content/sections";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function LiteratureSection() {
  return (
    <section id="literature" className="section-shell" aria-label="Literature Survey">
      <div className="mx-auto w-full max-w-[1160px]">
        <Reveal>
          <Eyebrow>{literature.eyebrow}</Eyebrow>
        </Reveal>
        <Reveal delay={0.05}>
          <h2 className="display-lg text-foreground">{literature.headline}</h2>
        </Reveal>
        {literature.narrative.map((para, i) => (
          <Reveal key={para} delay={0.1 + i * 0.05}>
            <p className="mt-4 max-w-[68ch] text-[1.02rem] leading-relaxed text-foreground-dim">
              {para}
            </p>
          </Reveal>
        ))}

        <div className="mt-8 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {literature.papers.map((paper, i) => (
            <Reveal key={paper.num} delay={0.12 + i * 0.04}>
              <Card
                className="flex items-center gap-3 p-4"
                highlight={paper.highlight}
              >
                <div
                  className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-lg font-mono text-[0.9rem] font-extrabold ${
                    paper.highlight
                      ? "bg-accent text-paper-ink"
                      : "bg-black/6 text-paper-ink-dim"
                  }`}
                >
                  {paper.num}
                </div>
                <div>
                  <div className="text-[1rem] font-extrabold leading-tight text-paper-ink">
                    {paper.title}
                  </div>
                  <div className="mt-0.5 font-mono text-[0.85rem] font-bold text-paper-ink-dim">
                    {paper.year}
                  </div>
                </div>
              </Card>
            </Reveal>
          ))}
        </div>

        <Reveal delay={0.2}>
          <blockquote className="callout-block">
            Every prior approach optimizes seating for{" "}
            <em>one fixed institution</em>. None ask: what if any institution could
            configure itself into the same engine?
          </blockquote>
        </Reveal>
        <Reveal delay={0.25}>
          <p className="mt-4 font-mono text-[0.85rem] font-semibold tracking-wide text-foreground-faint">
            {literature.refs}
          </p>
        </Reveal>
      </div>
    </section>
  );
}
