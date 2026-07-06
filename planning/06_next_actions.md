# Next Actions — What to Build First, This Week

> Part of the [Master Plan](00_overview.md). This is the only file meant to be acted on
> immediately; everything else is context for decisions made here.

## This Week

1. **Decide and confirm the stack** from [04_technical_architecture.md](04_technical_architecture.md)
   (Next.js + Postgres via Supabase/Neon) — this unblocks everything else.
2. **Stand up the database schema** from
   [02_generalization_strategy.md §2](02_generalization_strategy.md#2-multi-tenant-data-model):
   `Institution`, `Department`, `Room`, `Exam`, `Student`, `SeatingPlan`, `SeatAssignment` tables,
   with `institution_id` scoping on every table and RLS policies enabled.
3. **Extract the existing allocation logic into a standalone, parameterized module** — take the
   Phase 0–2 code from [pages/data_compiler.py](../pages/data_compiler.py),
   [pages/1_Matrix_Generator.py](../pages/1_Matrix_Generator.py), and
   [pages/2_Bench_Allocator.py](../pages/2_Bench_Allocator.py), and refactor the hardcoded
   `45`, `3`, `3×15`, and regex constants into function parameters, per
   [04_technical_architecture.md §4](04_technical_architecture.md#4-porting-the-existing-allocation-logic).
   Do this **before** building any new UI — it's the highest-value, lowest-risk piece of reuse.
4. **Seed your own college as tenant #1** using the real room inventory and roll-number pattern
   already documented in [PRD.md](../PRD.md)/[TRD.md](../TRD.md) — this gives you a working,
   demonstrable end-to-end path immediately.
5. **Build the minimal admin UI**: login, institution config form, room CRUD, exam creation,
   upload → allocate → view/export chart — the Core MVP list in
   [03_feature_roadmap.md §1](03_feature_roadmap.md#1-core-mvp--replaces-the-current-streamlit-tool-properly-for-one-institution).

## Soon After (Before Report Writing Begins)

6. **Configure a second institution profile** (a school or a second college) in the same system
   to validate the multi-tenant claim — even a lightly-tested configuration is enough evidence
   for the KTU report's generalization claim, per
   [01_social_relevance.md §5](01_social_relevance.md#5-justifying-schools--colleges-without-diluting-engineering-rigor).
7. **Add the minimal seat-lookup and malpractice-log features** if time allows, per the
   recommendation in
   [03_feature_roadmap.md §4](03_feature_roadmap.md#4-recommendation-on-scope-for-the-ktu-submission).
8. **Start drafting the KTU report** using the structure and problem-statement language in
   [01_social_relevance.md](01_social_relevance.md) — do this in parallel with implementation,
   not after, since the "Existing System" section can be written now from the current
   PRD/TRD/architecture docs.

## Do Not Start Yet

- Anything tagged **[Startup]** in [03_feature_roadmap.md](03_feature_roadmap.md).
- Registering a company or approaching KSUM — wait for Phase B pilot evidence per
  [05_startup_path.md §1](05_startup_path.md#1-phased-roadmap).
- Offline/low-bandwidth support — explicitly deferred in
  [04_technical_architecture.md §6](04_technical_architecture.md#6-what-this-explicitly-defers).

## Stop Point

This plan is approved for review, not for autonomous implementation. Read through all files in
`planning/`, then tell me which of the "This Week" items to start on first, or request changes
to the plan itself before any implementation begins.
