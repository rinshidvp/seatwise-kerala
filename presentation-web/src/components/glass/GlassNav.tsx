import { Sparkles } from "lucide-react";
import { GlassButton } from "@/components/glass/GlassButton";

export function GlassNav() {
  return (
    <div className="glass-nav relative z-10 flex items-center justify-between px-4 py-3 sm:px-5">
      <div className="flex items-center gap-2">
        <span className="grid grid-cols-2 grid-rows-2 gap-[3px]" aria-hidden="true">
          <span className="h-[6px] w-[6px] rounded-sm bg-white" />
          <span className="h-[6px] w-[6px] rounded-sm bg-white/30" />
          <span className="h-[6px] w-[6px] rounded-sm bg-white/30" />
          <span className="h-[6px] w-[6px] rounded-sm bg-white" />
        </span>
        <span className="text-[0.8rem] font-bold tracking-tight text-white sm:text-[0.9rem]">
          SeatWise <span className="text-white/55">— Hall View</span>
        </span>
      </div>
      <div className="flex items-center gap-2">
        <span className="hidden items-center gap-1 rounded-full border border-white/25 bg-white/10 px-2.5 py-1 text-[0.65rem] font-semibold uppercase tracking-wide text-white/80 sm:flex">
          <Sparkles size={12} /> Concept
        </span>
        <GlassButton variant="accent" className="hidden sm:inline-flex">
          Generate Plan
        </GlassButton>
      </div>
    </div>
  );
}
