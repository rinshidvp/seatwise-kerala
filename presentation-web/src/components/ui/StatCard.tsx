import { Card } from "@/components/ui/Card";
import { StatCounter } from "@/components/ui/StatCounter";

type StatCardProps = {
  value: number;
  suffix?: string;
  label: string;
};

export function StatCard({ value, suffix, label }: StatCardProps) {
  return (
    <Card className="p-6">
      <StatCounter value={value} suffix={suffix} className="text-[clamp(2.25rem,3.2vw,2.75rem)]" />
      <p className="mt-2 text-[1.05rem] font-semibold text-foreground-dim">{label}</p>
    </Card>
  );
}
