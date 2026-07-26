"use client";

import { useState } from "react";
import { AnimatePresence } from "framer-motion";
import type { Seat } from "@/content/glass-demo";
import { GlassBackdrop } from "@/components/glass/GlassBackdrop";
import { GlassNav } from "@/components/glass/GlassNav";
import { GlassStatRow } from "@/components/glass/GlassStatRow";
import { GlassHallPanel } from "@/components/glass/GlassHallPanel";
import { GlassSeatDetailPanel } from "@/components/glass/GlassSeatDetailPanel";
import "@/components/glass/glass-demo.css";

export function GlassDemoPreview() {
  const [selectedSeat, setSelectedSeat] = useState<Seat | null>(null);

  return (
    <div className="glass-demo-frame">
      <GlassBackdrop />

      <div className="relative z-10 flex h-full flex-col overflow-y-auto">
        <GlassNav />
        <GlassStatRow />
        <div className="min-h-0 flex-1 px-4 pb-4 pt-3.5 sm:px-5 sm:pb-5 sm:pt-4">
          <GlassHallPanel onSelectSeat={setSelectedSeat} />
        </div>
      </div>

      <AnimatePresence>
        {selectedSeat && (
          <GlassSeatDetailPanel seat={selectedSeat} onClose={() => setSelectedSeat(null)} />
        )}
      </AnimatePresence>
    </div>
  );
}
