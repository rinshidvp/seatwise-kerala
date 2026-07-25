"use client";

import { useState } from "react";
import Image from "next/image";
import { ImagePlus } from "lucide-react";

type PhotoPlaceholderProps = {
  initials: string;
  size?: number;
  photoSrc?: string;
  alt?: string;
};

export function PhotoPlaceholder({ initials, size = 88, photoSrc, alt }: PhotoPlaceholderProps) {
  const [errored, setErrored] = useState(false);

  if (photoSrc && !errored) {
    return (
      <div
        className="relative shrink-0 overflow-hidden rounded-full border border-line"
        style={{ width: size, height: size }}
      >
        <Image
          src={photoSrc}
          alt={alt ?? initials}
          fill
          sizes={`${size}px`}
          className="object-cover"
          onError={() => setErrored(true)}
        />
      </div>
    );
  }

  return (
    <div
      className="flex flex-col items-center justify-center gap-1 rounded-full border-2 border-dashed border-line bg-foreground/5 text-foreground-faint"
      style={{ width: size, height: size }}
    >
      <ImagePlus size={20} strokeWidth={1.6} />
      <span className="font-mono text-[0.7rem] font-bold uppercase tracking-wide">{initials}</span>
    </div>
  );
}
