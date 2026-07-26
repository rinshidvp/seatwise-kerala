"use client";

import { useState } from "react";
import Image from "next/image";
import { ImagePlus } from "lucide-react";

type ImageFrameProps = {
  src?: string;
  alt: string;
  caption?: string;
  aspectRatio?: string;
  className?: string;
  imageClassName?: string;
};

export function ImageFrame({
  src,
  alt,
  caption,
  aspectRatio = "4 / 3",
  className = "",
  imageClassName = "",
}: ImageFrameProps) {
  const [errored, setErrored] = useState(false);
  const showImage = Boolean(src) && !errored;

  return (
    <figure className={className}>
      <div
        className="relative w-full overflow-hidden rounded-xl border border-line bg-foreground/5"
        style={{ aspectRatio }}
      >
        {showImage ? (
          <Image
            src={src!}
            alt={alt}
            fill
            sizes="(min-width: 1024px) 40vw, 90vw"
            className={`object-cover ${imageClassName}`}
            onError={() => setErrored(true)}
          />
        ) : (
          <div className="flex h-full flex-col items-center justify-center gap-2 border-2 border-dashed border-line text-foreground-faint">
            <ImagePlus size={28} strokeWidth={1.6} />
            <span className="font-mono text-[0.7rem] font-bold uppercase tracking-wide">Image coming soon</span>
          </div>
        )}
      </div>
      {caption && <figcaption className="mt-2 text-[0.85rem] text-paper-ink-dim">{caption}</figcaption>}
    </figure>
  );
}
