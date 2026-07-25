"use client";

import { useDeckNav } from "@/components/providers/DeckNavProvider";
import { navigation } from "@/content/navigation";
import { getSpeaker, slideMeta } from "@/content/speakers";

function pad(n: number) {
  return n < 10 ? `0${n}` : `${n}`;
}

export function SiteHeader() {
  const { activeId, activeIndex } = useDeckNav();
  const speaker = getSpeaker(slideMeta[activeId].speaker);

  return (
    <header className="pointer-events-none fixed top-0 left-0 right-0 z-40 flex items-center justify-between border-b border-line/70 bg-background/75 px-[clamp(0.9rem,3vw,2.6rem)] py-3 backdrop-blur-md sm:py-4">
      <a
        href={`#${navigation[0].id}`}
        className="pointer-events-auto flex shrink-0 items-center gap-2 text-[0.95rem] font-bold tracking-tight text-foreground sm:text-[1.05rem]"
      >
        <span className="grid grid-cols-2 grid-rows-2 gap-[3px]" aria-hidden="true">
          <span className="h-[7px] w-[7px] rounded-sm bg-accent" />
          <span className="h-[7px] w-[7px] rounded-sm bg-foreground/25" />
          <span className="h-[7px] w-[7px] rounded-sm bg-foreground/25" />
          <span className="h-[7px] w-[7px] rounded-sm bg-accent" />
        </span>
        SeatWise <span className="text-accent">Kerala</span>
      </a>
      <div className="flex items-center gap-2 sm:gap-3">
        <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-accent text-[0.7rem] font-bold text-white" title={`${speaker.name} · ${speaker.role}`}>
          {speaker.initials}
        </span>
        <span className="hidden text-[0.75rem] font-semibold text-foreground-dim md:inline">
          {speaker.name} <span className="text-foreground-faint">·</span> {speaker.role}
        </span>
        <div className="pointer-events-auto rounded-full border border-line bg-foreground/[0.03] px-2.5 py-1.5 text-[0.75rem] font-semibold tabular-nums text-foreground-dim sm:px-3 sm:text-[0.85rem]">
          {pad(activeIndex + 1)} / {pad(navigation.length)}
        </div>
      </div>
    </header>
  );
}
