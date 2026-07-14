import type { ReactNode } from "react";

type CardProps = {
  children: ReactNode;
  className?: string;
  highlight?: boolean;
};

export function Card({ children, className = "", highlight = false }: CardProps) {
  return (
    <div
      className={`card-surface rounded-xl ${highlight ? "border-accent/25 bg-gradient-to-br from-[#fff8e6] to-[#fbecc4]" : ""} ${className}`}
    >
      {children}
    </div>
  );
}
