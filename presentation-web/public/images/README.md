# Image assets

Drop real images in here — the deck already has placeholder UI that renders a dashed
"image coming soon" state until a file exists at the expected path, so nothing breaks
in the meantime.

## `hero/`

Used by the Title slide (`TitleSlide.tsx`).

- `exam-hall.jpg` — the hero image next to the title/team cards. Portrait-ish, ~4:5
  aspect ratio, compressed to under ~300KB. See the presentation plan / chat history for
  an AI image-generation prompt (male invigilator + students writing an exam, calm and
  orderly, matching the deck's clean white/orange editorial look).

## `demo/`

Used by the Live Demo slide (`LiveDemoSlide.tsx`).

- `before.png` — screenshot of a messy, unheadered Excel/CSV roster (the Data Compiler's input).
  Use anonymized/fake roll numbers, not real student data.
- `after.png` — screenshot of one room's generated printable seating chart (the Printable Maps
  output).

Recommended: ~4:3 or 16:10 aspect ratio, compressed to under ~200KB each (try squoosh.app).
Once both files exist, remove the "Illustrative mockup" disclaimer in
`src/content/sections.ts` (`demo.disclaimer`).

## `team/`

Used by `TeamSlide.tsx`.

- `group.png` — the full team group photo, shown large on the left side of the Team slide.
  Landscape, close to 16:9, ideally under ~500KB (currently ~2MB — fine since `next/image`
  re-encodes/resizes it on the fly, but worth compressing at the source if you touch it again).
- Individual speaker headshots are optional and not currently used: if added later, one photo
  per speaker with filename matching the speaker `id` in `src/content/speakers.ts` (e.g.
  `s1.jpg`, `s2.jpg`, ...), square, at least 200x200px.

## `decorative/`

Optional — purely decorative background art (e.g. an AI-generated abstract graphic), not
tied to any specific data or claim. See the presentation plan for prompt suggestions.
