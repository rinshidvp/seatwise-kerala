"use client";

import { navigation } from "@/content/navigation";
import type { SectionId } from "@/content/navigation";
import { useEffect, useState } from "react";

export function SectionNav() {
  const [active, setActive] = useState<SectionId>(navigation[0].id);

  useEffect(() => {
    const sectionIds = new Set<string>(navigation.map(({ id }) => id));
    const sections = navigation
      .map(({ id }) => document.getElementById(id))
      .filter(Boolean) as HTMLElement[];

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting && entry.intersectionRatio > 0.35) {
            const id = entry.target.id;
            if (sectionIds.has(id)) {
              setActive(id as SectionId);
            }
          }
        });
      },
      { threshold: [0.35, 0.5, 0.65] },
    );

    sections.forEach((section) => observer.observe(section));
    return () => observer.disconnect();
  }, []);

  return (
    <>
      <nav
        className="fixed left-[clamp(0.6rem,2vw,1.8rem)] top-1/2 z-30 hidden -translate-y-1/2 flex-col gap-2 md:flex"
        aria-label="Presentation sections"
      >
        {navigation.map(({ id, label }) => (
          <a
            key={id}
            href={`#${id}`}
            aria-label={`Jump to ${label}`}
            className="group flex items-center gap-2.5"
          >
            <span
              className={`h-2.5 w-2.5 rounded-full border transition-all ${
                active === id
                  ? "border-accent bg-accent shadow-[0_0_0_4px_rgba(234,182,62,0.2)]"
                  : "border-foreground/30 bg-foreground/20"
              }`}
            />
            <span className="pointer-events-none translate-x-[-6px] rounded-md border border-line bg-foreground/8 px-2 py-1 font-mono text-[0.75rem] opacity-0 transition group-hover:translate-x-0 group-hover:opacity-100 group-focus-visible:translate-x-0 group-focus-visible:opacity-100">
              {label}
            </span>
          </a>
        ))}
      </nav>

      <nav
        className="fixed bottom-4 left-1/2 z-30 flex -translate-x-1/2 gap-1.5 rounded-full border border-line bg-background/80 px-3 py-2 backdrop-blur md:hidden"
        aria-label="Section progress"
      >
        {navigation.map(({ id, label }) => (
          <a
            key={id}
            href={`#${id}`}
            aria-label={label}
            className={`h-2 w-2 rounded-full transition ${
              active === id ? "bg-accent" : "bg-foreground/25"
            }`}
          />
        ))}
      </nav>
    </>
  );
}
