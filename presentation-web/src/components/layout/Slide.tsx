import type { ReactNode } from "react";
import type { SlideId } from "@/content/navigation";
import { getSpeaker, slideMeta } from "@/content/speakers";
import { HandoffBanner } from "@/components/ui/HandoffBanner";
import { SpeakerBadge } from "@/components/ui/SpeakerBadge";

type SlideProps = {
  id: SlideId;
  ariaLabel: string;
  children: ReactNode;
  className?: string;
};

export function Slide({ id, ariaLabel, children, className = "" }: SlideProps) {
  const meta = slideMeta[id];
  const speaker = getSpeaker(meta.speaker);

  return (
    <section id={id} className="slide-shell" aria-label={ariaLabel}>
      <SpeakerBadge speaker={speaker} variant="corner" />
      <div className="slide-shell-inner">
        <div className={`mx-auto my-auto w-full shrink-0 max-w-[1160px] ${className}`}>
          {children}
          {meta.handoff && <HandoffBanner note={meta.handoff} />}
        </div>
      </div>
    </section>
  );
}
