import { surveyEvidence } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Card } from "@/components/ui/Card";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { ImageFrame } from "@/components/ui/ImageFrame";
import { StatCard } from "@/components/ui/StatCard";
import { Video } from "lucide-react";

export function SurveyEvidenceSlide() {
  return (
    <Slide id="survey-evidence" ariaLabel="Survey, In the Field">
      <Reveal>
        <Eyebrow>{surveyEvidence.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{surveyEvidence.headline}</h2>
      </Reveal>
      {surveyEvidence.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-3 max-w-[62ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <div className="mt-5 grid gap-4 md:grid-cols-2">
        {surveyEvidence.stats.map((stat, i) => (
          <Reveal key={stat.label} delay={0.14 + i * 0.06}>
            <StatCard value={stat.value} suffix={stat.suffix} label={stat.label} />
          </Reveal>
        ))}
      </div>

      <Reveal delay={0.2}>
        <span className="mt-2 inline-block rounded-md border border-risk/30 bg-risk/10 px-2.5 py-1 font-mono text-[0.72rem] font-bold uppercase tracking-wide text-risk-ink">
          {surveyEvidence.statsDisclaimer}
        </span>
      </Reveal>

      <Reveal delay={0.24}>
        <div className="mt-5 flex items-center gap-2 font-mono text-[0.8rem] font-bold uppercase tracking-wide text-accent">
          <Video size={16} strokeWidth={2} />
          Real conversations, not just a form link
        </div>
      </Reveal>

      <div className="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-4">
        {surveyEvidence.photos.map((photo, i) => (
          <Reveal key={photo.src} delay={0.3 + i * 0.06}>
            <Card className="p-2">
              <ImageFrame src={photo.src} alt={photo.caption} caption={photo.caption} aspectRatio="4 / 3" />
            </Card>
          </Reveal>
        ))}
      </div>

      <Reveal delay={0.55}>
        <blockquote className="callout-block mt-4">{surveyEvidence.callout}</blockquote>
      </Reveal>
    </Slide>
  );
}
