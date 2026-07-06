# Master Plan Overview — Kerala Exam Seating Platform

> Working name used throughout this plan: **SeatWise Kerala** (placeholder — rename freely).
> Companion documents: [Social Relevance](01_social_relevance.md) · [Generalization Strategy](02_generalization_strategy.md) · [Feature Roadmap](03_feature_roadmap.md) · [Technical Architecture](04_technical_architecture.md) · [Startup Path](05_startup_path.md) · [Next Actions](06_next_actions.md)

## 1. The Core Idea

Today, the [Smart Exam Seating Allocator](../PRD.md) automates exam seating for **one college**
(TKM) through a 4-phase Streamlit pipeline: compile messy roll-number files → pack students into
rooms under capacity/anti-malpractice constraints → assign individual bench seats → render
printable classroom maps. It already eliminates hours of manual, error-prone work for a single
exam cell.

The master plan generalizes this into **one platform that any educational institution in
Kerala — schools, polytechnics, engineering colleges, universities — can sign up for and use**,
while framing the same work as:

1. **A KTU final-year "socially relevant project"** — the academic deliverable, evaluated on
   problem significance, technical depth, and social impact.
2. **A real, ongoing startup** — the same codebase, pointed at real institutions, with a business
   model behind it.

These are not competing goals. The KTU evaluation rewards exactly the kind of rigor
(multi-tenant design, configurability, real pilot usage) that also makes the product
commercially viable. Build one thing; it satisfies both.

## 2. Why This Is Socially Relevant (Kerala-Wide, Not Just KTU)

Every institution in Kerala that runs seated written exams — SSLC/Plus Two board exams,
polytechnic exams, university exams — faces the same triad of problems: **manual seating
labor**, **malpractice risk from unconstrained adjacency of classmates**, and **no audit trail**
of who sat where. This is not a KTU-specific problem or even an engineering-college-specific
problem; it is a systemic administrative burden across **thousands of schools and colleges**
in the state. See [01_social_relevance.md](01_social_relevance.md) for the full framing.

## 3. What Changes vs. the Current Build

| Dimension | Today (TKM-only tool) | Target (Kerala-wide platform) |
|---|---|---|
| Tenancy | Single college, hardcoded constants | Multi-tenant, per-institution configuration |
| Users | One exam controller, no login | Institution admin accounts, role-based access |
| Roll number format | One hardcoded regex (`B\d{2}[A-Z]+\d+`) | Per-institution configurable ID pattern |
| Room/bench layout | Fixed 45-capacity, 3-column, 15-bench hall | Configurable capacity, columns, and bench count per room |
| Anti-malpractice rule | Hardcoded max-3-branches-per-room | Configurable diversity constraint per institution type |
| State | Ephemeral `st.session_state` + file hand-off | Persistent database, no manual re-uploads between phases |
| Platform | Streamlit (single process) | Full-stack web app (see [04](04_technical_architecture.md)) |

Full detail in [02_generalization_strategy.md](02_generalization_strategy.md).

## 4. Phased Path

```
Phase A (this semester)      Phase B (pilot)              Phase C (startup)
KTU academic project    →    2–3 real institutions   →    Registered company,
Multi-tenant MVP,            (mix school + college),      paid customers,
own college as tenant #1     real usage, feedback          IEDC/KSUM support
```

Detail in [05_startup_path.md](05_startup_path.md); immediate steps in
[06_next_actions.md](06_next_actions.md).

## 5. What This Plan Does NOT Cover Yet

This is a planning document only — no code has been written or changed as part of this plan.
Architecture, schema, and stack choices in [04](04_technical_architecture.md) are
recommendations to be reviewed and approved before implementation begins.
