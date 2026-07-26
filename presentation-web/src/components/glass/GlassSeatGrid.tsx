import type { Seat } from "@/content/glass-demo";
import { GlassSeatTile } from "@/components/glass/GlassSeatTile";

type GlassSeatGridProps = {
  seats: Seat[];
  onSelectSeat: (seat: Seat) => void;
};

export function GlassSeatGrid({ seats, onSelectSeat }: GlassSeatGridProps) {
  return (
    <div className="glass-seat-grid grid grid-cols-6 gap-1.5 sm:gap-2">
      {seats.map((seat) => (
        <GlassSeatTile key={seat.id} seat={seat} onSelect={onSelectSeat} />
      ))}
    </div>
  );
}
