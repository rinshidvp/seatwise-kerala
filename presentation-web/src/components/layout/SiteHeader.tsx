"use client";

import { navigation } from "@/content/navigation";
import { ThemeToggle } from "@/components/ui/ThemeToggle";
import { useEffect, useState } from "react";

function pad(n: number) {
  return n < 10 ? `0${n}` : `${n}`;
}

export function SiteHeader() {
  const [activeIndex, setActiveIndex] = useState(0);

  useEffect(() => {
    const sections = navigation
      .map(({ id }) => document.getElementById(id))
      .filter(Boolean) as HTMLElement[];

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting && entry.intersectionRatio > 0.35) {
            const idx = navigation.findIndex(({ id }) => id === entry.target.id);
            if (idx >= 0) setActiveIndex(idx);
          }
        });
      },
      { threshold: [0.35, 0.5] },
    );

    sections.forEach((section) => observer.observe(section));
    return () => observer.disconnect();
  }, []);

  return (
    <header className="pointer-events-none fixed top-0 left-0 right-0 z-40 flex items-center justify-between border-b border-line/70 bg-background/75 px-[clamp(0.9rem,3vw,2.6rem)] py-3 backdrop-blur-md sm:py-4">
      <a
        href="#opening"
        className="pointer-events-auto flex shrink-0 items-center gap-2 text-[0.95rem] font-extrabold tracking-tight text-foreground sm:text-[1.05rem]"
      >
        <span className="grid grid-cols-2 grid-rows-2 gap-[3px]" aria-hidden="true">
          <span className="h-[7px] w-[7px] rounded-sm bg-accent" />
          <span className="h-[7px] w-[7px] rounded-sm bg-foreground/35" />
          <span className="h-[7px] w-[7px] rounded-sm bg-foreground/35" />
          <span className="h-[7px] w-[7px] rounded-sm bg-accent" />
        </span>
        SeatWise <span className="text-accent">Kerala</span>
      </a>
      <div className="flex items-center gap-2 sm:gap-3">
        <div className="pointer-events-auto rounded-full border border-line bg-foreground/6 px-2.5 py-1.5 font-mono text-[0.75rem] font-bold tabular-nums text-foreground-dim sm:px-3 sm:text-[0.85rem]">
          {pad(activeIndex + 1)} / {pad(navigation.length)}
        </div>
        <ThemeToggle />
      </div>
    </header>
  );
}
