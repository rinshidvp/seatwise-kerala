"use client";

import { useInView, useReducedMotion } from "framer-motion";
import { useCallback, useEffect, useRef, useState } from "react";

const COLS = 10;
const ROWS = 5;
const TOTAL = COLS * ROWS;
const GROUPS = ["g1", "g2", "g3", "g4"] as const;

type Group = (typeof GROUPS)[number];

function fillStep(idx: number, grid: (Group | null)[]) {
  const col = idx % COLS;
  const leftGroup = col > 0 ? grid[idx - 1] : null;
  const topGroup = idx >= COLS ? grid[idx - COLS] : null;
  let choice = GROUPS[Math.floor(Math.random() * GROUPS.length)];
  let tries = 0;
  while ((choice === leftGroup || choice === topGroup) && tries < 8) {
    choice = GROUPS[Math.floor(Math.random() * GROUPS.length)];
    tries++;
  }
  const next = [...grid];
  next[idx] = choice;
  return next;
}

function buildFullGrid() {
  let grid: (Group | null)[] = Array(TOTAL).fill(null);
  for (let i = 0; i < TOTAL; i++) {
    grid = fillStep(i, grid);
  }
  return grid;
}

export function SeatDemo() {
  const ref = useRef<HTMLDivElement>(null);
  const inView = useInView(ref, { margin: "-20%" });
  const reduced = useReducedMotion();
  const [cells, setCells] = useState<(Group | null)[]>(Array(TOTAL).fill(null));
  const stepRef = useRef(0);
  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null);

  const stopDemo = useCallback(() => {
    if (timerRef.current) {
      clearInterval(timerRef.current);
      timerRef.current = null;
    }
  }, []);

  const startDemo = useCallback(() => {
    stopDemo();
    stepRef.current = 0;
    setCells(Array(TOTAL).fill(null));

    timerRef.current = setInterval(() => {
      if (stepRef.current >= TOTAL) {
        stopDemo();
        setTimeout(() => startDemo(), 1700);
        return;
      }
      setCells((prev) => {
        const next = fillStep(stepRef.current, prev);
        stepRef.current += 1;
        return next;
      });
    }, 55);
  }, [stopDemo]);

  useEffect(() => {
    if (!inView) {
      stopDemo();
      return;
    }

    if (reduced) {
      setCells(buildFullGrid());
      return;
    }

    startDemo();
    return stopDemo;
  }, [inView, reduced, startDemo, stopDemo]);

  return (
    <div ref={ref}>
      <div className="grid grid-cols-8 gap-1 p-4 sm:grid-cols-10">
        {cells.map((group, i) => (
          <div
            key={i}
            className={`aspect-square rounded-[5px] bg-black/6 transition-all duration-200 ${
              group ? `seat-${group} scale-105` : ""
            }`}
          />
        ))}
      </div>
      <p className="mt-3 font-mono text-[0.95rem] font-semibold text-foreground-faint">
        Simulated allocation, live
      </p>
    </div>
  );
}
