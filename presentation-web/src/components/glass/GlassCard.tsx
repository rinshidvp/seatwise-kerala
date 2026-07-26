import type { ReactNode } from "react";

type GlassCardProps = {
  children: ReactNode;
  className?: string;
  highlight?: boolean;
};

export function GlassCard({ children, className = "", highlight = false }: GlassCardProps) {
  return (
    <div
      className={`glass-panel glass-card rounded-2xl ${highlight ? "border-white/45 bg-white/20" : ""} ${className}`}
    >
      {children}
    </div>
  );
}
