"use client";

import { motion, useReducedMotion, type HTMLMotionProps } from "framer-motion";
import type { ReactNode } from "react";

type GlassButtonProps = Omit<HTMLMotionProps<"button">, "children"> & {
  children: ReactNode;
  variant?: "ghost" | "accent" | "icon";
  className?: string;
};

export function GlassButton({
  children,
  variant = "ghost",
  className = "",
  ...props
}: GlassButtonProps) {
  const reduced = useReducedMotion();
  const variantClass =
    variant === "accent" ? "glass-btn-accent" : variant === "icon" ? "glass-btn-icon" : "";
  const sizeClass = variant === "icon" ? "" : "px-4 py-2 text-[0.8rem]";

  return (
    <motion.button
      type="button"
      className={`glass-btn ${variantClass} ${sizeClass} ${className}`}
      whileHover={reduced ? undefined : { scale: 1.04 }}
      whileTap={reduced ? undefined : { scale: 0.97 }}
      {...props}
    >
      {children}
    </motion.button>
  );
}
