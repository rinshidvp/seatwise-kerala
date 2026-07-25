"use client";

import { ChevronDown, ChevronUp } from "lucide-react";
import { useDeckNav } from "@/components/providers/DeckNavProvider";
import { navigation } from "@/content/navigation";

export function SlideNavButtons() {
  const { activeIndex, goNext, goPrev } = useDeckNav();
  const isFirst = activeIndex === 0;
  const isLast = activeIndex === navigation.length - 1;

  const buttonClass =
    "pointer-events-auto flex h-11 w-11 items-center justify-center rounded-full border border-line bg-background/80 text-foreground-dim backdrop-blur transition-colors hover:bg-foreground/10 hover:text-foreground disabled:cursor-not-allowed disabled:opacity-30 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent focus-visible:ring-offset-2 focus-visible:ring-offset-background active:scale-95";

  return (
    <div className="pointer-events-none fixed right-4 bottom-4 z-30 hidden flex-col gap-2 sm:right-6 sm:bottom-6 md:flex">
      <button type="button" aria-label="Previous slide" disabled={isFirst} onClick={goPrev} className={buttonClass}>
        <ChevronUp size={18} />
      </button>
      <button type="button" aria-label="Next slide" disabled={isLast} onClick={goNext} className={buttonClass}>
        <ChevronDown size={18} />
      </button>
    </div>
  );
}
