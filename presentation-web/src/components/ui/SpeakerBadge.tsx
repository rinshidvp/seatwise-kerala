import type { speakers } from "@/content/speakers";

type Speaker = (typeof speakers)[number];

type SpeakerBadgeProps = {
  speaker: Speaker;
  variant?: "corner" | "header";
};

export function SpeakerBadge({ speaker, variant = "corner" }: SpeakerBadgeProps) {
  if (variant === "header") {
    return (
      <span className="text-[0.75rem] font-semibold text-foreground-dim">
        {speaker.name} <span className="text-foreground-faint">·</span> {speaker.role}
      </span>
    );
  }

  return (
    <div className="pointer-events-none absolute top-[clamp(4.5rem,8vw,5.5rem)] right-[clamp(1rem,4vw,2.5rem)] z-10 hidden items-center gap-2 rounded-full border border-line bg-background/80 px-3 py-1.5 backdrop-blur md:flex">
      <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-accent text-[0.65rem] font-bold text-white">
        {speaker.initials}
      </span>
      <span className="text-[0.75rem] font-semibold uppercase tracking-wide text-foreground-dim">
        {speaker.role}
      </span>
    </div>
  );
}
