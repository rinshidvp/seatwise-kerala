"use client";

import { useReducedMotion } from "framer-motion";
import { useCallback, useEffect, useRef, useState } from "react";
import { navigation, type SlideId } from "@/content/navigation";

function isFocusedControl(el: Element | null) {
  if (!el) return false;
  return el.tagName === "BUTTON" || el.tagName === "A" || el.getAttribute("role") === "button";
}

export function useDeckNavigation() {
  const [activeId, setActiveId] = useState<SlideId>(navigation[0].id);
  const activeIndexRef = useRef(0);
  const reduced = useReducedMotion();

  useEffect(() => {
    const sections = navigation
      .map(({ id }) => document.getElementById(id))
      .filter(Boolean) as HTMLElement[];

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting && entry.intersectionRatio > 0.35) {
            const idx = navigation.findIndex(({ id }) => id === entry.target.id);
            if (idx >= 0) {
              activeIndexRef.current = idx;
              setActiveId(navigation[idx].id);
            }
          }
        });
      },
      { threshold: [0.35, 0.5, 0.65] },
    );

    sections.forEach((section) => observer.observe(section));
    return () => observer.disconnect();
  }, []);

  const goTo = useCallback(
    (id: SlideId) => {
      const target = document.getElementById(id);
      if (!target) return;

      if (reduced) {
        target.scrollIntoView({ behavior: "auto", block: "start" });
        return;
      }

      // Chromium/WebKit can interrupt a JS-driven smooth scroll partway when
      // `scroll-snap-type: mandatory` is active, landing short of the target.
      // Suspend snap for the duration of this scroll, then restore it once
      // the browser reports the scroll has settled.
      const root = document.documentElement;
      root.style.scrollSnapType = "none";
      const restore = () => {
        root.style.scrollSnapType = "";
      };

      target.scrollIntoView({ behavior: "smooth", block: "start" });

      // `restore` is idempotent, so listening for the modern event and
      // keeping a timeout safety net (for browsers without it) is fine.
      window.addEventListener("scrollend", restore, { once: true });
      window.setTimeout(restore, 700);
    },
    [reduced],
  );

  const goToIndex = useCallback(
    (index: number) => {
      const clamped = Math.max(0, Math.min(navigation.length - 1, index));
      goTo(navigation[clamped].id);
    },
    [goTo],
  );

  const goNext = useCallback(() => goToIndex(activeIndexRef.current + 1), [goToIndex]);
  const goPrev = useCallback(() => goToIndex(activeIndexRef.current - 1), [goToIndex]);

  useEffect(() => {
    function handleKeyDown(event: KeyboardEvent) {
      const active = document.activeElement;
      if (active && (active.tagName === "INPUT" || active.tagName === "TEXTAREA")) return;

      if (event.key === "ArrowDown" || event.key === "PageDown") {
        event.preventDefault();
        goNext();
      } else if (event.key === "ArrowUp" || event.key === "PageUp") {
        event.preventDefault();
        goPrev();
      } else if (event.key === " ") {
        if (isFocusedControl(active)) return;
        event.preventDefault();
        goNext();
      }
    }

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [goNext, goPrev]);

  const activeIndex = navigation.findIndex(({ id }) => id === activeId);

  return {
    activeId,
    activeIndex: activeIndex >= 0 ? activeIndex : 0,
    goNext,
    goPrev,
    goTo,
  };
}
