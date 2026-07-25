"use client";

import { useDeckNav } from "@/components/providers/DeckNavProvider";
import { navigation } from "@/content/navigation";

export function SectionNav() {
  const { activeId, goTo } = useDeckNav();

  return (
    <>
      <nav
        className="fixed left-[clamp(0.6rem,2vw,1.8rem)] top-1/2 z-30 hidden -translate-y-1/2 flex-col gap-2 md:flex"
        aria-label="Presentation slides"
      >
        {navigation.map(({ id, label }) => (
          <a
            key={id}
            href={`#${id}`}
            aria-label={`Jump to ${label}`}
            aria-current={activeId === id ? "step" : undefined}
            className="group flex items-center gap-2.5"
            onClick={(event) => {
              event.preventDefault();
              goTo(id);
            }}
          >
            <span
              className={`h-2.5 w-2.5 rounded-full border transition-all duration-200 ${
                activeId === id
                  ? "scale-110 border-accent bg-accent shadow-[0_0_0_4px_rgba(234,88,12,0.18)]"
                  : "border-foreground/25 bg-foreground/15"
              }`}
            />
            <span
              className={`pointer-events-none translate-x-[-6px] rounded-md border px-2 py-1 text-[0.75rem] font-medium transition ${
                activeId === id
                  ? "translate-x-0 border-accent/40 bg-accent/10 text-foreground opacity-100"
                  : "border-line bg-foreground/8 opacity-0 group-hover:translate-x-0 group-hover:opacity-100 group-focus-visible:translate-x-0 group-focus-visible:opacity-100"
              }`}
            >
              {label}
            </span>
          </a>
        ))}
      </nav>

      <nav
        className="fixed bottom-4 left-1/2 z-30 flex -translate-x-1/2 gap-1.5 rounded-full border border-line bg-background/80 px-3 py-2 backdrop-blur md:hidden"
        aria-label="Slide progress"
      >
        {navigation.map(({ id, label }) => (
          <a
            key={id}
            href={`#${id}`}
            aria-label={label}
            aria-current={activeId === id ? "step" : undefined}
            onClick={(event) => {
              event.preventDefault();
              goTo(id);
            }}
            className={`rounded-full transition-all duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent focus-visible:ring-offset-2 focus-visible:ring-offset-background ${
              activeId === id ? "h-2 w-5 bg-accent" : "h-2 w-2 bg-foreground/25"
            }`}
          />
        ))}
      </nav>
    </>
  );
}
