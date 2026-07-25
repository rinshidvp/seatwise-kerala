import { feasibilityComparison } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { ComparisonTable } from "@/components/ui/ComparisonTable";
import { Eyebrow } from "@/components/ui/Eyebrow";

export function FeasibilityComparisonSlide() {
  return (
    <Slide id="feasibility-comparison" ariaLabel="Feasibility Study — Comparison">
      <Reveal>
        <Eyebrow>{feasibilityComparison.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{feasibilityComparison.headline}</h2>
      </Reveal>
      {feasibilityComparison.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <Reveal delay={0.18}>
        <ComparisonTable
          className="mt-8"
          beforeLabel={feasibilityComparison.comparison.beforeLabel}
          afterLabel={feasibilityComparison.comparison.afterLabel}
          rows={feasibilityComparison.comparison.rows}
        />
      </Reveal>
    </Slide>
  );
}
