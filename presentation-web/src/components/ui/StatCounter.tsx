"use client";

import { motion, useInView, useReducedMotion } from "framer-motion";
import { useEffect, useRef, useState } from "react";

type StatCounterProps = {
  value: number;
  suffix?: string;
  className?: string;
};

export function StatCounter({ value, suffix = "", className = "" }: StatCounterProps) {
  const ref = useRef<HTMLSpanElement>(null);
  const inView = useInView(ref, { once: true, margin: "-10%" });
  const reduced = useReducedMotion();
  const [display, setDisplay] = useState(reduced ? value : 0);

  useEffect(() => {
    if (!inView) return;
    if (reduced) {
      setDisplay(value);
      return;
    }

    let start: number | null = null;
    const duration = 900;

    function step(ts: number) {
      if (start === null) start = ts;
      const progress = Math.min((ts - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      setDisplay(Math.round(value * eased));
      if (progress < 1) requestAnimationFrame(step);
    }

    requestAnimationFrame(step);
  }, [inView, reduced, value]);

  return (
    <motion.span
      ref={ref}
      className={`font-sans text-[clamp(2.4rem,4.2vw,3.3rem)] font-extrabold leading-none text-accent-ink tabular-nums ${className}`}
    >
      {display}
      {suffix}
    </motion.span>
  );
}
