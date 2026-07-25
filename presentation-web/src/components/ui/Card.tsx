import type { ReactNode } from "react";

type CardProps = {
  children: ReactNode;
  className?: string;
  highlight?: boolean;
};

export function Card({ children, className = "", highlight = false }: CardProps) {
  return (
    <div
      className={`card-surface rounded-2xl ${highlight ? "border-accent/25 bg-accent/5" : ""} ${className}`}
    >
      {children}
    </div>
  );
}
