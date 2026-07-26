"use client";

import { motion } from "framer-motion";
import { DoorOpen, ShieldCheck, Users } from "lucide-react";
import { glassStats } from "@/content/glass-demo";
import { GlassStatTile } from "@/components/glass/GlassStatTile";
import { staggerContainer } from "@/components/motion/Reveal";

const icons = [Users, ShieldCheck, DoorOpen];

export function GlassStatRow() {
  return (
    <motion.div
      className="relative z-10 grid grid-cols-3 gap-2 px-4 pt-4 sm:gap-3 sm:px-5"
      variants={staggerContainer}
      initial="hidden"
      animate="show"
    >
      {glassStats.map((stat, i) => (
        <GlassStatTile
          key={stat.id}
          icon={icons[i]}
          value={stat.value}
          suffix={stat.suffix}
          label={stat.label}
        />
      ))}
    </motion.div>
  );
}
