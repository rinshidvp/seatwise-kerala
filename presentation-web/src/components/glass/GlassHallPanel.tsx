"use client";

import { useState } from "react";
import { halls, seatStatusLegend, type Seat } from "@/content/glass-demo";
import { GlassCard } from "@/components/glass/GlassCard";
import { GlassSeatGrid } from "@/components/glass/GlassSeatGrid";

type GlassHallPanelProps = {
  onSelectSeat: (seat: Seat) => void;
};

const LEGEND_DOT: Record<string, string> = {
  filled: "bg-emerald-400",
  flagged: "bg-orange-400",
  buffer: "bg-violet-400",
  blocked: "bg-red-400",
};

export function GlassHallPanel({ onSelectSeat }: GlassHallPanelProps) {
  const [activeHallId, setActiveHallId] = useState(halls[0].id);
  const activeHall = halls.find((hall) => hall.id === activeHallId) ?? halls[0];

  return (
    <GlassCard className="relative z-10 flex h-full flex-col p-3.5 sm:p-4">
      <div className="flex flex-wrap items-center justify-between gap-2.5">
        <div className="flex gap-1.5">
          {halls.map((hall) => (
            <button
              key={hall.id}
              type="button"
              onClick={() => setActiveHallId(hall.id)}
              className={`rounded-full border px-3 py-1 text-[0.68rem] font-semibold transition ${
                hall.id === activeHallId
                  ? "border-white/50 bg-white/25 text-white"
                  : "border-white/15 bg-white/5 text-white/60 hover:bg-white/10"
              }`}
            >
              {hall.name}
            </button>
          ))}
        </div>
        <div className="flex flex-wrap gap-2">
          {seatStatusLegend.map((item) => (
            <span
              key={item.status}
              className="flex items-center gap-1 text-[0.62rem] font-medium text-white/60"
            >
              <span className={`h-2 w-2 rounded-full ${LEGEND_DOT[item.status]}`} />
              {item.label}
            </span>
          ))}
        </div>
      </div>

      <div className="mt-3.5 flex-1 sm:mt-4">
        <GlassSeatGrid seats={activeHall.seats} onSelectSeat={onSelectSeat} />
      </div>
    </GlassCard>
  );
}
