# SeatWise Kerala - Portfolio Web

A scroll-driven, motion-rich portfolio version of the SeatWise Kerala zeroth presentation. This is the LinkedIn/resume/showcase site, separate from the reliability-first live review deck in [`../presentation/`](../presentation/).

## Quick start

```bash
cd presentation-web
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Scripts

| Command | Description |
|---|---|
| `npm run dev` | Local development server |
| `npm run build` | Production build |
| `npm run start` | Serve production build |
| `npm run lint` | ESLint |

## Stack

- Next.js App Router and TypeScript
- Tailwind CSS
- Framer Motion for scroll reveals, parallax, and progress
- next-themes for light, dark, and system themes

## Content Source

All copy is ported from:

- [`../presentation/index.html`](../presentation/index.html) for headlines, stats, and data structures
- [`../presentation/SCRIPT.md`](../presentation/SCRIPT.md) for condensed narrative paragraphs

For this portfolio site, update [`src/content/sections.ts`](src/content/sections.ts). Do not edit `presentation/` unless you are changing the live review deck.

## Deploy To Vercel

1. Push the repo or connect this folder as a monorepo sub-project.
2. Set root directory to `presentation-web`.
3. Deploy. No environment variables are required.
