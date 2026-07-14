# SeatWise Kerala — Zeroth Presentation Script

Target length: **~13–14 minutes** of talking + 1–2 minutes buffer for Q&A inside a 15-minute slot.
Delivery surface: [`index.html`](index.html) — one panel per section, full-screen, navigated with
`↓`/`space` (next) or `↑` (previous), or by clicking the dots on the left rail. Practice the handoffs
below out loud at least twice as a full team before the real thing — the *transitions* between
speakers are what make it feel rehearsed, not the individual sections.

Read this alongside [`TEAM_ROLES.md`](TEAM_ROLES.md) for what each person needs to prepare *before*
presentation day, not just what to say on the day.

Placeholders to fill in before presenting, marked throughout: **Member 2 / 3 / 4** → real names.
The bar-chart numbers in Section 3 are illustrative — replace with your actual survey results.

---

## 1 · Opening — Member 1 (Presenter) — ~75s

*[Screen: Section 1. Let it sit for a beat before speaking — the headline does some of the work.]*

> Good [morning/afternoon]. We're presenting SeatWise Kerala.
>
> Here's the one-line version: one exam hall, seated once, is easy. Every exam hall in Kerala,
> every exam cycle, done by hand, is not — and that's the problem we've spent this planning phase
> on.
>
> We already have a working prototype. It's not a concept — it's a tool that's in production
> today at [our college], automating exam seating for a real exam cell. What we're proposing for
> this semester is to take that single-college tool and generalize it into a platform that any
> school, polytechnic, or university in Kerala could configure and use.
>
> Four of us are presenting. I'll open and close. [Member 2] covers the problem and the fieldwork
> we're doing to back it up. [Member 3] covers what already exists in this space and what we're
> proposing instead. [Member 4] covers how it's built, why it matters socially, and what we're
> asking this panel for.
>
> Let's start with the problem. [Member 2].

*[Click/press down to Section 2. Hand off eye contact to Member 2 physically, don't just talk over the transition.]*

---

## 2 · The Problem — Member 2 — ~80s

> Thank you. Exam seating is, as far as we can tell, the one exam-day task almost every
> institution in Kerala still does entirely by hand.
>
> Some numbers to frame the scale: there are over 150 engineering colleges in Kerala alone, and
> every one of them re-solves this same seating problem, independently, every single exam cycle.
> Add in the thousands of schools running SSLC and Plus Two board exams — with far less
> administrative staff than a college exam cell — and the same unmet need multiplies. And right
> now, essentially zero institutions keep a shared digital record of who sat where.
>
> That breaks down into three concrete failures. **Time** — hours of manual roster compilation and
> re-typing, repeated per exam cell, per cycle, forever. **Risk** — unconstrained adjacency between
> classmates is the single easiest way to enable malpractice, and today it's handled ad hoc, if at
> all. And **accountability** — with no digital seat record, there's no way to go back and
> investigate an incident after the fact.
>
> We didn't want to build a solution on assumption alone, so before designing anything, we went
> and asked people who actually deal with this. [Member 2 continues into Section 3 — no handoff needed.]

*[Press down to Section 3.]*

---

## 3 · Ground Reality & Our Survey — Member 2 — ~85s

> We ran a short survey — six questions, aimed at both students and exam-cell staff, across
> school, polytechnic, and college institutions, not just our own department. [State your actual
> sample size and institution mix here once collected — target is at least 40 to 60 responses
> across two or three institution types.]
>
> *[If real results are in: walk through the actual bar chart, one bar at a time, saying the real
> percentage and what it implies. If not yet collected, say so honestly: "The numbers on screen
> right now are illustrative placeholders for layout — we're finishing collection and will have
> real numbers by the next review," and move on. Do not present placeholder numbers as real data.]*
>
> *[The strip of six numbered tags on screen is shorthand, not the real wording — say the actual
> questions aloud, the slide only needs to show "we probed six areas."]* In full, we're asking: how
> seating is decided today, how often people have witnessed or suspected adjacency-enabled
> malpractice, how long staff spend preparing a plan, whether any record is kept afterward, whether
> a free shared tool would be useful, and an open-ended question about what's most annoying about
> seating logistics today.
>
> That's the ground-reality half of the problem. Now — has anyone actually tried to solve this
> before? [Member 3].

*[Press down to Section 4.]*

---

## 4 · Literature Survey — Member 3 — ~105s

> Yes — this turns out to be a studied problem. Just never studied as a *shared platform*.
>
> [The slide now shows six short technique cards plus a seventh, highlighted "SeatWise Kerala"
> card — walk the six left to right without reading them verbatim, then land on the seventh.]
>
> There's a 2021 paper that treats exam seating as an NP-complete permutation problem and solves
> it with a genetic algorithm. There's a 2023 paper — AJERD — that uses greedy graph-colouring
> over a course connection matrix, so students in the same course don't end up adjacent. There's
> centralized packing algorithms for single large exam venues. On the IEEE side, there's a system
> from 2018 that combines seating with invigilator duty allocation. And there are two platforms —
> oPESA and SmartSeat — that are the closest prior art to what we're proposing: actual web
> platforms for exam-hall seat allocation.
>
> Zoom out further and exam timetabling — the broader academic field this sits inside — is a
> well-established constraint-satisfaction and NP-hard problem class, covered by decades of survey
> literature.
>
> Here's the gap, and it's the whole thesis of this project: every single one of these — the
> genetic algorithm, the graph-colouring app, oPESA, SmartSeat — is built and deployed for *one
> fixed institution*. None of them ask the question we're building around: what if any institution
> could configure itself into the same engine?
>
> That gap is what we're proposing to fill. [Member 3 continues into Section 5.]

*[Press down to Section 5.]*

---

## 5 · Our Proposed System — Member 3 — ~90s

> So to be precise about what we're claiming: we are **not** proposing a new allocation algorithm.
> We're proposing to remove the assumption, baked into every one of those prior systems and into
> our own original prototype, that there's only ever one institution using it.
>
> Walk through the five things that currently only work for one college, and what they become:
> tenancy goes from a single college with hardcoded constants to multi-tenant, per-institution
> configuration. The roll-number format goes from one fixed regex to a per-institution
> configurable ID pattern. Room layout goes from a fixed 45-seat, 3-column hall to configurable
> capacity, columns, and benches per room. The anti-malpractice rule goes from a hardcoded
> max-3-branches rule to a configurable diversity constraint. And state goes from session memory
> and manual file hand-off to a persistent database with zero re-uploads.
>
> Here's the line we want this panel to remember: the packing algorithm never actually needed to
> know whether "grouping" meant branch, division, or class-section — that distinction never
> touched the core logic. So this isn't a rewrite. It's a platform that was already hiding inside
> an algorithm that happened to be correct from the start.
>
> [Member 3 continues into Section 6 — no handoff needed.]

*[Press down to Section 6.]*

---

## 6 · Architecture & How It Works — Member 3 — ~105s

> Concretely, here's how it runs — four phases, the same four phases already running in production
> in our current prototype, just now driven by configuration instead of constants.
>
> **Compile** takes messy roll-number files and produces one clean roster. **Pack** does greedy
> constraint packing — capacity and anti-adjacency rules enforced automatically. **Seat** does
> FIFO, column-first bench assignment inside each room. **Render** produces print-ready charts plus
> a persistent digital record.
>
> *[Gesture at the live seat-grid demo animating on screen.]* What you're watching fill in right
> now is a simulation of that packing step — capacity and anti-adjacency constraints enforced live,
> the same logic that already runs for real at [our college] today.
>
> On the stack: Next.js, PostgreSQL through Supabase, the allocation engine kept in Python since
> that's the tested, working code, Row-Level Security for tenant isolation, and Vercel for hosting.
> We picked this stack for being boring, proven, and free-tier friendly — not for novelty, because
> a KTU project and an early pilot both live or die on infrastructure cost, not infrastructure
> excitement.
>
> One hard-guarantee worth naming: a unique database constraint on room, column, and bench number
> makes a double-booked seat a database-level impossibility — not something we're just hoping the
> application code gets right.
>
> That's the how. [Member 4] — why does this matter beyond just being a well-built system?

*[Press down to Section 7.]*

---

## 7 · Social Relevance & Impact — Member 4 — ~70s

> The allocation algorithm is the technical core of this project. But the reason we think it's
> worth building at Kerala scale is what it does for the institutions that today have *no* formal
> tooling at all.
>
> For students, it's fewer malpractice opportunities and a transparent seat record that reduces
> disputes after the fact. For exam-cell staff, it's hours of manual compilation eliminated every
> cycle. For under-resourced schools specifically — a free tier gives a rural school with no
> dedicated exam controller the same rigor a large, well-resourced college already has. That's a
> real equity gap, and closing it is the point, not a side effect. And for the state system as a
> whole, a shared, standardized process makes post-incident audits possible in a way ad hoc manual
> seating never has.
>
> So — given that's the impact — what are we actually scoping for this semester versus later?

*[Press down to Section 8.]*

---

## 8 · Roadmap — Member 4 — ~90s

> [Gesture along the timeline from A to C as you name each phase — the slide only carries a letter,
> a short title, and a timeframe, so the detail below has to be said, not read off screen.]
>
> We've deliberately split this into three phases, and we want to be upfront that we know exactly
> where the line is.
>
> **Phase A, this semester** — the KTU academic MVP: the multi-tenant core, our own college fully
> live as tenant number one, and a second institution profile configured to prove the abstraction
> is real, not just claimed. **Phase B, the next two to six months** — real pilots, two to three
> institutions, ideally one school and one college, using it for an actual exam cycle. **Phase C**
> — once Phase B produces real, retained usage evidence — a registered company with paying or
> sponsored customers.
>
> And equally important: what we are *not* building this semester, on purpose. Offline and
> low-bandwidth mode. ERP or exam-board integration. A native mobile app. AI-based anomaly
> detection. Invigilator duty allocation. SMS and email notification. Every one of those is
> deferred with a documented reason in our plan — not forgotten, and not a time excuse.
>
> [Member 4 continues into Section 9 — no handoff needed.]

*[Press down to Section 9.]*

---

## 9 · Team & The Ask — Member 4 — ~75s

> Quickly on how we've split ownership: [Member 1] leads the overall narrative and presents first
> and last. [Member 2] owns the problem framing and the field research. [Member 3] owns prior art
> and the technical solution design. I'm covering architecture, social impact, and scope.
>
> But the honest framing for today is this: this is a **zeroth review**. We are not showing a
> working demo — implementation hasn't started. We're asking this panel to pressure-test the plan
> before we spend a semester building it.
>
> Specifically, we're asking for: sign-off on the problem framing — is "Kerala-wide administrative
> burden" the right scale, or should we narrow it? Feedback on whether the Core MVP list is
> realistic for one semester with four students. A sanity check on the stack choice before we
> commit real weeks to it. And guidance on what a credible second-institution pilot should
> actually look like for the report.
>
> [Member 1] — back to you to close.

*[Press down to Section 10. Physically hand back to Member 1.]*

---

## 10 · Closing — Member 1 (Presenter) — ~50s

> To bring it back to one line: one platform, every exam hall in Kerala, starting with ours.
>
> The core algorithm already works — it's in production at our own college today, right now, this
> semester. What we're proposing isn't a leap of faith on the technology. It's the discipline to
> make something that already works belong to every institution that needs it, not just the one it
> happened to be built for first.
>
> The current single-college prototype is linked on screen, and the full planning documents are in
> this repository if anyone wants to go deeper than the fifteen minutes allow.
>
> Thank you — we're happy to take questions.

*[Stay on Section 10. Do not advance further — let the closing line sit on screen through Q&A.]*

---

## Timing Cheat Sheet

| # | Section | Owner | Target |
|---|---|---|---|
| 1 | Opening | Member 1 | 75s |
| 2 | The Problem | Member 2 | 80s |
| 3 | Survey | Member 2 | 85s |
| 4 | Literature Survey | Member 3 | 105s |
| 5 | Our Approach | Member 3 | 90s |
| 6 | Architecture | Member 3 | 105s |
| 7 | Social Relevance | Member 4 | 70s |
| 8 | Roadmap | Member 4 | 90s |
| 9 | Team & Ask | Member 4 | 75s |
| 10 | Closing | Member 1 | 50s |
| | **Total** | | **~13.75 min** |

## Live-Run Notes

- Rehearse with the actual site open, actual keyboard, actual room — not a read-through at a desk.
  Section transitions (`↓` / click) are part of the choreography, not an afterthought.
- If a question interrupts mid-section (it will), whoever owns that section answers it — don't let
  it default to Member 1 just because they're "the presenter."
- Keep a laptop with the file open **and** the shareable link as backup, in case the room's
  projector setup fights the primary machine.
- `prefers-reduced-motion` is respected — if presenting on a machine with that OS setting on, the
  ambient background and seat-grid demo will render static instead of animated. Check this on the
  actual presentation machine beforehand.
