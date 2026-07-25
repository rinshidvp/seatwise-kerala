import { ArrowRightLeft } from "lucide-react";
import { Reveal } from "@/components/motion/Reveal";

type HandoffBannerProps = {
  note: string;
};

export function HandoffBanner({ note }: HandoffBannerProps) {
  return (
    <Reveal delay={0.3}>
      <div className="callout-block mt-8 flex items-center gap-3">
        <ArrowRightLeft size={22} className="shrink-0 text-accent" strokeWidth={1.8} />
        <span>{note}</span>
      </div>
    </Reveal>
  );
}
