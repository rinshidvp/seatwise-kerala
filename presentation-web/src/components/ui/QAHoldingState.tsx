"use client";

import { motion, useReducedMotion } from "framer-motion";
import { MessageCircleQuestion } from "lucide-react";

export function QAHoldingState() {
  const reduced = useReducedMotion();

  return (
    <div className="relative flex h-48 w-48 items-center justify-center sm:h-56 sm:w-56">
      {!reduced && (
        <motion.span
          className="absolute inset-0 rounded-full border-2 border-accent/40"
          animate={{ scale: [1, 1.35], opacity: [0.6, 0] }}
          transition={{ duration: 2.2, repeat: Infinity, ease: "easeOut" }}
        />
      )}
      <div className="relative flex h-32 w-32 items-center justify-center rounded-full border border-line bg-foreground/5 text-accent-ink sm:h-36 sm:w-36">
        <MessageCircleQuestion size={44} strokeWidth={1.6} />
      </div>
    </div>
  );
}
