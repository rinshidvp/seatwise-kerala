# Technical Architecture Redesign

> Part of the [Master Plan](00_overview.md). Cross-ref: [Generalization Strategy](02_generalization_strategy.md).

## 1. Decision: Migrate Off Streamlit

**Recommendation: migrate to a proper full-stack web app (Next.js frontend + a backend API +
a relational database + real auth). Do not try to stretch Streamlit into a multi-tenant SaaS.**

Justification: Streamlit was the right choice for the current single-college prototype —
`st.session_state` and file hand-off are fine when there's one operator and no persistence
requirement. But multi-tenancy, user accounts, per-institution config, and persistent seating
history are fundamentally at odds with Streamlit's single-process, session-per-browser-tab
model. Bending Streamlit to do this (custom auth, a hand-rolled multi-tenant session layer)
would cost more effort than adopting a framework built for exactly this — and the resulting
app would still look and feel like an internal tool, which hurts both the KTU demo and any
future pilot credibility. Given solo/limited-time student constraints, the honest tradeoff is:
pay a moderate one-time migration cost now, in exchange for not fighting the wrong tool for the
rest of the project.

## 2. Recommended Stack

| Layer | Choice | Why |
|---|---|---|
| Frontend | Next.js (React) + Tailwind CSS | Huge ecosystem, easy to build admin dashboards and public-facing seat-lookup pages in the same codebase, free-tier friendly hosting. |
| Backend | Next.js API routes (or a separate FastAPI service if you want to keep the allocation engine in Python) | See §4 below — recommend keeping the allocation engine in Python and calling it from Next.js as a service, to preserve the existing tested logic. |
| Database | PostgreSQL (managed, e.g. Supabase or Neon free tier) | Relational model fits the Institution → Room → Exam → Student → SeatAssignment schema in [02](02_generalization_strategy.md) directly; both offer generous free tiers for a student/pilot-scale project. |
| Auth | Supabase Auth or NextAuth.js | Avoid hand-rolling auth; both support email/password and are free at this scale. |
| File/PDF export | `openpyxl`/`reportlab` (Python) or `react-pdf` (JS) | Keep chart/PDF rendering wherever the allocation engine ends up. |
| Hosting | Vercel (frontend) + Supabase/Neon (DB) + Render/Fly.io (Python service, if kept separate) | All have free tiers sufficient for a KTU project and early pilots; upgrade path exists without re-architecting when paying customers appear. |

## 3. Database Schema Outline

Directly implements the entity list in
[02_generalization_strategy.md §2](02_generalization_strategy.md#2-multi-tenant-data-model).
Key implementation notes:

- Every table except `Institution` itself carries an `institution_id` foreign key.
- Enforce tenant isolation at the database layer, not just in application code — Postgres
  **Row-Level Security (RLS)** policies keyed on `institution_id` are a cheap, strong guarantee
  that a bug in one API route can never leak another institution's students. This is
  significantly safer than relying on every query to remember a `WHERE institution_id = ?`
  clause, and is worth the modest setup cost even for a student project.
- `SeatAssignment` should have a unique constraint on `(seating_plan_id, room_id, column,
  bench_number)` to make double-booking a seat a database-level impossibility, not just an
  application-logic hope — this mirrors the "zero rooms exceeding capacity" hard-constraint
  philosophy already in the current [PRD.md](../PRD.md).

## 4. Porting the Existing Allocation Logic

The current logic is the most valuable, already-tested part of the system — preserve it, don't
rewrite it from scratch:

| Current logic | Port strategy |
|---|---|
| Roll number regex extraction (Phase 0) | Keep as a Python function; parameterize the regex from `institution.id_pattern` instead of the hardcoded pattern. |
| Greedy packing with capacity + max-groups constraint (Phase 1) | Keep the algorithm as-is; parameterize `capacity` and `max_groups_per_room` from the room/institution config instead of constants `45` and `3`. |
| FIFO column-first bench assignment (Phase 2) | Keep as-is; parameterize column count and benches-per-column from `room.columns`/`room.benches_per_column` instead of the fixed 3×15. |
| Printable HTML/PDF rendering (Phase 3) | Rewrite the *rendering* layer in the new frontend (React component or PDF library) but reuse the same underlying seat-assignment data structure. |

**Concrete mechanism:** wrap Phases 0–2's logic as a small, well-tested Python module (e.g.
`allocation_engine/`) exposed either as (a) a FastAPI microservice called by the Next.js
backend, or (b) a script invoked via a serverless function — either way, the core algorithm
code changes minimally, mostly replacing hardcoded constants with function parameters read from
the database. This is low-risk, high-reuse, and directly demonstrates continuity between the
"existing system" and "proposed system" sections of the KTU report.

## 5. Deployment Plan (Free-Tier, Scales Later)

1. **Now (KTU project):** Vercel (frontend, free) + Supabase (Postgres + Auth, free tier) +
   allocation engine as a Vercel serverless function or small Render free-tier service.
2. **Pilot phase:** Same stack; free tiers comfortably handle a handful of institutions and
   occasional exam-cycle traffic spikes (usage is inherently bursty — a few days per semester —
   which suits serverless/free-tier billing well).
3. **Startup phase:** Upgrade to paid tiers of the same providers (no re-architecture needed) or
   move to dedicated infrastructure once institution count and data volume justify it.

## 6. What This Explicitly Defers

Offline/low-bandwidth support (flagged as future scope in
[03_feature_roadmap.md](03_feature_roadmap.md)) is deliberately not part of this architecture —
a full offline-first design (local-first sync, conflict resolution) is a substantial
undertaking and should only be attempted once there's a real rural-school pilot that needs it.
