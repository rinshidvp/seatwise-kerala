"use client";

import { motion, useInView, useReducedMotion } from "framer-motion";
import { useRef } from "react";

type BarItem = {
  label: string;
  value: number;
  suffix?: string;
};

type BarChartProps = {
  items: BarItem[];
};

export function BarChart({ items }: BarChartProps) {
  const ref = useRef<HTMLDivElement>(null);
  const inView = useInView(ref, { once: true, margin: "-10%" });
  const reduced = useReducedMotion();

  return (
    <div ref={ref} className="mt-4 flex flex-col gap-3.5">
      {items.map((item) => (
        <div key={item.label} className="grid grid-cols-[1fr_auto] gap-1">
          <span className="text-[0.98rem] font-semibold text-paper-ink-dim">
            {item.label}
          </span>
          <span className="font-mono text-[0.95rem] font-bold text-accent-ink tabular-nums text-right">
            {item.value}
            {item.suffix ?? "%"}
          </span>
          <div className="col-span-2 h-2.5 overflow-hidden rounded-full bg-black/8">
            <motion.div
              className="h-full rounded-full bg-positive-ink"
              initial={{ width: 0 }}
              animate={{
                width: inView || reduced ? `${item.value}%` : 0,
              }}
              transition={{
                duration: reduced ? 0 : 0.8,
                ease: [0.22, 1, 0.36, 1],
              }}
            />
          </div>
        </div>
      ))}
    </div>
  );
}
