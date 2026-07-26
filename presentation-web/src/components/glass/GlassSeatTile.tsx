"use client";

import { motion, useReducedMotion } from "framer-motion";
import type { Seat } from "@/content/glass-demo";

type GlassSeatTileProps = {
  seat: Seat;
  onSelect: (seat: Seat) => void;
};

const INERT_LABEL: Record<string, string> = {
  buffer: "spacing buffer, not assignable",
  blocked: "excluded seat",
};

export function GlassSeatTile({ seat, onSelect }: GlassSeatTileProps) {
  const reduced = useReducedMotion();
  const interactive = seat.status === "filled" || seat.status === "flagged";

  if (!interactive) {
    return (
      <div
        className="glass-seat"
        data-status={seat.status}
        data-interactive="false"
        title={`Seat ${seat.code} — ${INERT_LABEL[seat.status]}`}
        aria-label={`Seat ${seat.code}, ${INERT_LABEL[seat.status]}`}
      >
        {seat.code}
      </div>
    );
  }

  return (
    <motion.button
      type="button"
      className="glass-seat"
      data-status={seat.status}
      data-interactive="true"
      onClick={() => onSelect(seat)}
      aria-label={`Seat ${seat.code} — view allocation details`}
      whileHover={reduced ? undefined : { scale: 1.08 }}
      whileTap={reduced ? undefined : { scale: 0.94 }}
    >
      {seat.code}
    </motion.button>
  );
}
