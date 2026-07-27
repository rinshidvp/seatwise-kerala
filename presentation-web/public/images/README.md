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

- `before.jpg` — photo of a messy, unheadered Excel/CSV roster workflow (the Data Compiler's
  input), anonymized/fake roll numbers only.
- `after.jpg` — photo/mockup of a clean, generated printable seating chart (the Printable
  Maps output).

Recommended: ~16:9 aspect ratio (matches `ImageFrame`'s `aspectRatio="16 / 9"` on this
slide), compressed to under ~200KB each (try squoosh.app).

## `team/`

Used by `TeamSlide.tsx`.

- `group.png` — the full team group photo, shown large on the left side of the Team slide.
  Landscape, close to 16:9, ideally under ~500KB (currently ~2MB — fine since `next/image`
  re-encodes/resizes it on the fly, but worth compressing at the source if you touch it again).
- Individual speaker headshots are optional and not currently used: if added later, one photo
  per speaker with filename matching the speaker `id` in `src/content/speakers.ts` (e.g.
  `s1.jpg`, `s2.jpg`, ...), square, at least 200x200px.

## `survey/`

Used by the Survey Evidence slide (`SurveyEvidenceSlide.tsx`).

- `photo-1.jpg` … `photo-4.jpg` — the 4 real photos from actually running the field survey
  (students/staff filling it out, in-person conversations, etc.). Shown in a 2×2 grid, so a
  consistent aspect ratio (~4:3) keeps the grid even. Compress each under ~300KB (try
  squoosh.app). Once dropped in, update each photo's `caption` in `src/content/sections.ts`
  (`surveyEvidence.photos`) to describe what it actually shows, and fill in the `TODO` stat
  values/narrative in the same block with the real response count and percentages.

## `decorative/`

Optional — purely decorative background art (e.g. an AI-generated abstract graphic), not
tied to any specific data or claim. See the presentation plan for prompt suggestions.
