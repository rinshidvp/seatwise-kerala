"use client";

import { motion, useInView, useReducedMotion } from "framer-motion";
import { useEffect, useRef, useState } from "react";
import type { LucideIcon } from "lucide-react";
import { GlassCard } from "@/components/glass/GlassCard";
import { staggerItem } from "@/components/motion/Reveal";

type GlassStatTileProps = {
  icon: LucideIcon;
  value: number;
  suffix?: string;
  label: string;
};

export function GlassStatTile({ icon: Icon, value, suffix = "", label }: GlassStatTileProps) {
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
    const duration = 800;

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
    <motion.div variants={staggerItem}>
      <GlassCard className="flex items-center gap-2.5 p-3 sm:gap-3 sm:p-4">
        <span className="grid h-7 w-7 shrink-0 place-items-center rounded-full bg-white/15 text-white sm:h-8 sm:w-8">
          <Icon size={15} strokeWidth={1.8} />
        </span>
        <div className="min-w-0">
          <span
            ref={ref}
            className="block text-[1.15rem] font-extrabold leading-none tabular-nums text-white sm:text-[1.4rem]"
          >
            {display}
            {suffix}
          </span>
          <p className="mt-1 truncate text-[0.62rem] font-semibold text-white/65 sm:text-[0.7rem]">{label}</p>
        </div>
      </GlassCard>
    </motion.div>
  );
}
