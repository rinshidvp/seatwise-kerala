"use client";

import { useEffect } from "react";
import { motion } from "framer-motion";
import { X } from "lucide-react";
import type { Seat } from "@/content/glass-demo";
import { GlassButton } from "@/components/glass/GlassButton";

type GlassSeatDetailPanelProps = {
  seat: Seat;
  onClose: () => void;
};

export function GlassSeatDetailPanel({ seat, onClose }: GlassSeatDetailPanelProps) {
  useEffect(() => {
    function handleKey(event: KeyboardEvent) {
      if (event.key === "Escape") onClose();
    }
    window.addEventListener("keydown", handleKey);
    return () => window.removeEventListener("keydown", handleKey);
  }, [onClose]);

  const student = seat.student;

  return (
    <>
      <motion.div
        className="glass-modal-scrim"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        transition={{ duration: 0.2 }}
        onClick={onClose}
      />
      <motion.div
        className="glass-modal p-4 sm:p-5"
        role="dialog"
        aria-modal="true"
        aria-label={`Seat ${seat.code} details`}
        initial={{ x: "100%" }}
        animate={{ x: 0 }}
        exit={{ x: "100%" }}
        transition={{ duration: 0.28, ease: [0.22, 1, 0.36, 1] }}
      >
        <div className="flex items-start justify-between gap-3">
          <div>
            <p className="text-[0.65rem] font-semibold uppercase tracking-wide text-white/50">Seat</p>
            <p className="text-[1.15rem] font-extrabold text-white">{seat.code}</p>
          </div>
          <GlassButton variant="icon" onClick={onClose} aria-label="Close seat details">
            <X size={14} />
          </GlassButton>
        </div>

        {student && (
          <div className="mt-4 space-y-3">
            <div>
              <p className="text-[0.98rem] font-bold text-white">{student.name}</p>
              <p className="text-[0.75rem] text-white/60">{student.regNo}</p>
              <p className="text-[0.75rem] text-white/60">{student.programme}</p>
            </div>

            {student.note && (
              <div className="rounded-xl border border-orange-300/30 bg-orange-400/15 p-3 text-[0.72rem] leading-relaxed text-white/85">
                <p className="mb-1 font-semibold uppercase tracking-wide text-orange-200">
                  Conflict avoided
                </p>
                {student.note}
              </div>
            )}

            <div className="flex flex-wrap gap-2 pt-1">
              <GlassButton>Reassign Seat</GlassButton>
              <GlassButton>Flag Conflict</GlassButton>
            </div>
          </div>
        )}
      </motion.div>
    </>
  );
}
