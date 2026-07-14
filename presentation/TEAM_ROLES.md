# Team Prep Plan — Zeroth Presentation

Four owners, each responsible for their section of [`index.html`](index.html) and the matching
part of [`SCRIPT.md`](SCRIPT.md) — both the on-screen content and the harder job of being able to
defend it under questioning. Replace "Member 2 / 3 / 4" below and in the other two files with real
names before presentation day (search both files for "Member " to find every occurrence).

Reading order for context before doing any of this: [`../planning/00_overview.md`](../planning/00_overview.md)
through [`06_next_actions.md`](../planning/06_next_actions.md) — everything below is derived from
those documents, not invented separately.

---

## Member 1 — Presenter & Systems Lead

**Owns on screen:** Section 1 (Opening) and Section 10 (Closing). Runs live navigation throughout —
by convention in the script, each section owner presses `↓` at the end of their own part to hand off,
but confirm as a team who actually holds the keyboard/clicker.

**Prep before the day:**
- Run the full team through the script out loud, timed, at least twice — the goal is smooth
  handoffs, not individually polished sections. A team that's rehearsed transitions sounds
  rehearsed; one that hasn't sounds like four separate mini-talks stitched together.
- Know every other section well enough to bridge a gap if a teammate freezes or a question knocks
  someone off track mid-section — you're the safety net, not just the bookends.
- Prepare for meta-questions evaluators tend to ask the person who opened: *why this team, why
  this problem, why now, what's already built vs. still planned.* The honest answer to that last
  one is on screen in Section 9 — this is a zeroth review, nothing is built yet beyond the
  original single-college prototype. Don't let anyone on the team accidentally imply otherwise.
- Day-of logistics: confirm the presenting laptop, screen resolution/aspect ratio against the
  actual projector, and a backup plan if the primary machine has trouble (a second laptop with the
  same `index.html`, or the shareable link, per [`../README.md`](../README.md)-style redundancy).
  The site is a single self-contained HTML file — copy it to a USB drive too; it needs no internet
  connection and no build step, it just needs a modern browser.

**Own in Q&A:** overall scope and vision, why a zeroth review instead of a demo, team logistics and
division of labour.

---

## Member 2 — Problem & Field Research

**Owns on screen:** Section 2 (The Problem) and Section 3 (Ground Reality & Our Survey).

**Prep before the day — this is the most time-sensitive role, start immediately:**
- **Write and distribute the survey this week.** The site's Section 3 only shows six short tags
  (the slide is deliberately terse) — the full six questions are spelled out in
  [`SCRIPT.md` §3](SCRIPT.md); turn those into a real Google Form (or similar), and get it in front of students *and*
  exam-cell staff across at least two or three institution types (school, polytechnic, college),
  not just your own department. Target 40–60 responses before the next review — that's the
  threshold the script assumes when it says the sample is "defensible."
- **Replace the placeholder chart before presenting.** The bar values in `index.html` (search for
  `bar-fill` and the `Illustrative — replace with real results` tag) are dummy numbers for layout
  only. Swap them for your real percentages once the form closes. If real data isn't ready in
  time, say so on stage rather than presenting placeholders as findings — the script's Section 3
  notes include the honest fallback line for exactly this situation.
- **Have a source ready for the two headline stats** in Section 2 ("150+ engineering colleges,"
  "thousands of schools") — these are public-facing numbers said out loud to an evaluation panel,
  so know where they'd come from if challenged (AICTE/KTU-affiliated college counts, DHSE school
  numbers) even though the site doesn't cite them inline.
- Pull two or three real quotes or anecdotes out of the open-text survey question ("what's the
  most annoying part of seating logistics today?") — a concrete quote lands harder than a
  percentage.

**Own in Q&A:** survey methodology, sample size and institution mix, malpractice specifics, why
these particular six questions.

---

## Member 3 — Prior Art & Solution Design

**Owns on screen:** Section 4 (Literature Survey), Section 5 (Our Approach), Section 6
(Architecture) — the heaviest content load of the four, budget prep time accordingly.

**Prep before the day:**
- Actually read the abstracts (ideally more) of the papers cited in Section 4 — the Springer 2021
  genetic-algorithm paper, the AJERD 2023 graph-colouring paper, the IEEE seating-and-duty-
  allocation paper, and oPESA/SmartSeat. Citing a title is not the same as being able to explain
  its method in one sentence if an evaluator asks a follow-up.
- **The slide itself only shows short year-tags now** (full titles were cut for legibility) — you
  are the source of record for the full citations if an evaluator asks for one by name:
  - "Exam Seating Allocation to Prevent Malpractice Using Genetic Multi-Optimization Algorithm,"
    Springer, 2021.
  - Graph-colouring seating arrangement application, *AJERD*, 2023.
  - Centralized seating-plan packing algorithm, ResearchGate.
  - "Automatic Exam Seating & Teacher Duty Allocation System," IEEE Xplore 8473145, 2018; and
    "Automated Seating Arrangement for Conducting Examination," IEEE Xplore 10894025.
  - oPESA — Online Platform for Automatic Exam-Hall Seat Allocation, *IJETMR*; SmartSeat, *IJMSMT*,
    2024.
  - "A Survey of Solution Methodologies for Exam Timetabling Problems," 2024; "A Survey of
    Automated Timetabling," *Artificial Intelligence Review*.
- Be ready to explain, in your own words, *why* the existing algorithm generalizes almost for
  free — this is the core engineering claim of the whole project (see
  [`../planning/02_generalization_strategy.md §3`](../planning/02_generalization_strategy.md)).
  The one-line version is on screen ("the packing algorithm never needed to know whether grouping
  meant branch, division, or class-section") — know the reasoning behind it, not just the line.
- Know the mapping from the four pipeline phases (Compile → Pack → Seat → Render) to the actual
  existing prototype files — `data_compiler.py`, `1_Matrix_Generator.py`, `2_Bench_Allocator.py` —
  so you can answer "what exactly are you reusing vs. rewriting" concretely (see
  [`../planning/04_technical_architecture.md §4`](../planning/04_technical_architecture.md)).
- Be ready to defend the stack choice (Next.js + PostgreSQL/Supabase + a Python allocation
  service + Row-Level Security + Vercel) against the obvious alternative suggestions — "why not
  keep Streamlit," "why a separate Python service instead of rewriting the engine in JS," "why
  Postgres and not Firebase." The reasoning is in
  [`../planning/04_technical_architecture.md §1`](../planning/04_technical_architecture.md).
- Rehearse the timing of Section 6 specifically: advance into it a beat before you start talking,
  so the seat-grid demo is already mid-animation when you gesture at it — a static grid at the
  start of the section is a weaker visual than one already mid-fill.

**Own in Q&A:** technical architecture defense, algorithmic complexity (why greedy/heuristic and
not exact optimization — NP-hardness is the honest answer), depth of the literature review.

---

## Member 4 — Impact, Roadmap & The Ask

**Owns on screen:** Section 7 (Social Relevance), Section 8 (Roadmap), Section 9 (Team & The Ask).

**Prep before the day:**
- Know the stakeholder impact table cold — students, exam-cell staff, under-resourced schools, the
  state system — and be ready to expand on any one of them if asked (source:
  [`../planning/01_social_relevance.md §3`](../planning/01_social_relevance.md)).
- Prepare the answer to the question this scope invites: **"why schools *and* colleges — isn't
  this really just a college exam-cell problem?"** The prepared answer (don't improvise this one)
  is that the core engineering contribution is identical regardless of institution type, schools
  are evidence the abstraction is real rather than scope creep, and the primary implemented pilot
  stays the home college — schools are validated through the data model, not equally deep. Full
  reasoning in [`../planning/01_social_relevance.md §5`](../planning/01_social_relevance.md).
- For every item in the "deferred, on purpose" chip list in Section 8 (offline mode, ERP
  integration, native app, AI anomaly detection, invigilator duty, notifications), know the
  one-sentence reason it's deferred, not just that it is — see
  [`../planning/03_feature_roadmap.md`](../planning/03_feature_roadmap.md) and
  [`04_technical_architecture.md §6`](../planning/04_technical_architecture.md). "We didn't get to
  it" is a weak answer; "here's specifically why it's Phase B/C, not Phase A" is a strong one.
- Rehearse the four asks in Section 9 so they land as genuine requests for guidance, not a
  courtesy close — evaluators respond better to a team that clearly wants specific feedback than
  one performing humility.
- Have a one-line, non-oversold answer ready for the inevitable "so is this a startup?" question —
  yes, Phase C, contingent on Phase B pilot evidence, IEDC first then KSUM (see
  [`../planning/05_startup_path.md`](../planning/05_startup_path.md)) — without letting the
  academic review turn into a pitch deck.

**Own in Q&A:** social relevance defense, scope-cut justification, roadmap realism, business-model
questions if they come up.

---

## Shared Prep — Everyone, Before the Day

1. **Two full timed run-throughs**, on the actual site, with the actual handoffs — not a
   read-aloud at a desk. Section transitions are choreography; treat them as part of the material.
2. **Replace every placeholder.** Team names in `index.html` only need replacing in Section 1's
   "meet the team" cards — the per-section "· Member N" tags were removed from every other slide by
   design, so there's nothing to rename there. Still replace `Member 1–4` throughout `SCRIPT.md` and
   this file, plus the survey chart data and the GitHub link in Section 10 if it should point
   elsewhere.
3. **Anticipate the cross-cutting questions** that don't belong to one section — draft a one-line
   answer as a team for each, sourced from the plan rather than improvised:
   - *"Why not just keep improving the Streamlit tool?"* → [`04_technical_architecture.md §1`](../planning/04_technical_architecture.md)
   - *"How is this different from a college ERP's seating module?"* → the literature-survey gap in Section 4: existing tools are single-institution, this is a shared platform.
   - *"What about student data privacy, especially for minors in schools?"* → [`05_startup_path.md §5`](../planning/05_startup_path.md) — minimum necessary data, no third-party sharing, hard requirement before any school pilot.
   - *"What happens if this is really a solo-founder project wearing a team hat?"* → be honest and specific about each member's actual ownership area; the role split above should make this a non-issue if it's genuinely true.
4. **Bring a backup.** The site needs no server and no internet — a USB copy of `index.html` and a
   second laptop are enough insurance against one machine or one projector misbehaving.
5. Check `prefers-reduced-motion` isn't accidentally enabled on the presenting OS if you're relying
   on the ambient background drift and the live seat-grid demo for effect — some OS-level
   accessibility settings turn it off silently.
