import { feasibilityDeployment } from "@/content/sections";
import { Slide } from "@/components/layout/Slide";
import { Reveal } from "@/components/motion/Reveal";
import { Eyebrow } from "@/components/ui/Eyebrow";
import { StackPills } from "@/components/ui/StackPills";

export function FeasibilityDeploymentSlide() {
  return (
    <Slide id="feasibility-deployment" ariaLabel="Feasibility Study — Deployment">
      <Reveal>
        <Eyebrow>{feasibilityDeployment.eyebrow}</Eyebrow>
      </Reveal>
      <Reveal delay={0.05}>
        <h2 className="section-heading text-foreground">{feasibilityDeployment.headline}</h2>
      </Reveal>
      {feasibilityDeployment.narrative.map((para, i) => (
        <Reveal key={para} delay={0.1 + i * 0.05}>
          <p className="mt-4 max-w-[64ch] text-[1.02rem] leading-relaxed text-foreground-dim">
            {para}
          </p>
        </Reveal>
      ))}

      <Reveal delay={0.2}>
        <div className="mt-8">
          <p className="mb-3 text-[0.9rem] font-semibold text-foreground-dim">
            {feasibilityDeployment.deploymentLabel}
          </p>
          <StackPills items={feasibilityDeployment.deploymentStack} />
        </div>
      </Reveal>
    </Slide>
  );
}
