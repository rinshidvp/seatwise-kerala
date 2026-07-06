# Social Relevance Framing

> Part of the [Master Plan](00_overview.md).

## 1. Problem Statement (Societal Framing)

**Current, narrow framing (from [PRD.md](../PRD.md)):** "TKM College's exam cell manually
compiles roll numbers and assigns seating, which is slow and error-prone."

**Reframed, societal-level problem statement for the KTU report:**

> Every academic institution in Kerala — from SSLC and Plus Two board exam centers to
> polytechnics, engineering colleges, and universities — must periodically seat thousands of
> students for written examinations in a way that (a) fits fixed physical room capacity, (b)
> minimizes adjacency between students who could collude (same class/branch/division), and (c)
> produces an auditable record of who sat where. Today this is done manually, per institution,
> with no shared tooling, no standardization, and no digital audit trail. The result is
> avoidable clerical error, uneven anti-malpractice rigor between institutions (richer/larger
> colleges do this better than under-resourced rural schools), wasted staff hours during every
> single exam cycle, and no way to retroactively investigate a malpractice incident by seat
> assignment. This is a systemic, recurring administrative burden affecting **every one of
> Kerala's ~150+ engineering colleges and thousands of schools**, not a problem specific to one
> institution.

Use this paragraph (or a close variant) as the opening of the KTU project report's "Problem
Statement" section — it elevates the same technical work from "a tool for my college" to "a
public-sector-scale administrative inefficiency."

## 2. Objectives (KTU Report Language)

1. Design and implement a configurable, multi-tenant exam-seating engine that any Kerala
   educational institution can onboard without code changes.
2. Guarantee hard physical-capacity compliance and a configurable anti-collusion adjacency
   constraint, replacing ad-hoc manual judgment with a deterministic, auditable algorithm.
3. Produce print-ready, standardized seating charts and a persistent digital record linking
   every student to a room/bench/seat for a given exam session.
4. Demonstrate the platform's institution-agnostic design through at least one pilot deployment
   outside the home institution (a second college, or a school), validating that
   generalization — not just automation — was achieved.
5. Quantify time and error reduction versus the manual baseline process at each pilot site.

## 3. Social Impact Justification

| Stakeholder | Impact |
|---|---|
| Students | Reduced malpractice opportunity → fairer exams; transparent seat records reduce disputes. |
| Teachers / exam cell staff | Hours of manual compilation and re-typing eliminated per exam cycle, freeing staff for higher-value academic work. |
| Under-resourced schools | Institutions without a dedicated, experienced exam controller gain the same rigor as well-resourced colleges — a free/low-cost tier closes a real equity gap. |
| Institutions collectively | A shared, standardized process makes malpractice investigations and audits possible after the fact, which ad-hoc manual seating never supported. |
| State education system | Aggregated (anonymized) usage across many institutions could eventually inform state-level policy on exam hall standards — a long-term, secondary benefit worth naming as future scope, not a promised deliverable. |

This is the argument to lead with in the report's "Social Relevance" section: the innovation is
not the seating algorithm alone (that's the technical core) — it's making that rigor available,
free or cheap, to institutions that today have no formal tooling at all.

## 4. KTU Project Report Conventions to Follow

- **Structure:** Abstract → Introduction/Problem Statement → Literature Survey → Existing
  System & Limitations → Proposed System → System Requirements (Functional/Non-functional) →
  System Design (architecture, ER/data-flow diagrams) → Implementation → Testing → Results →
  Social Relevance / Conclusion → Future Scope → References.
- **Literature survey angle:** Since "exam seating allocation" has limited direct academic
  literature, broaden the survey to adjacent, well-published problem classes: constraint
  satisfaction / bin-packing algorithms, exam timetabling research (a well-established academic
  subfield), and existing commercial/campus ERP seating modules (cite what exists, note their
  single-institution limitation — this is your competitive gap).
  survey.
- **Feasibility study framing:** Cover technical feasibility (stack maturity — see
  [04_technical_architecture.md](04_technical_architecture.md)), economic feasibility
  (near-zero infra cost at pilot scale via free tiers), and operational feasibility (low
  training burden — same file-upload UX exam cells already use).
- **Existing System & Limitations section:** This is where the *current TKM-only Streamlit
  tool* belongs — present it explicitly as "Phase 1 prototype, built and used in production,
  now being generalized," which is a strong credibility signal (you're not proposing something
  untested, you're scaling something that already works).

## 5. Justifying "Schools + Colleges" Without Diluting Engineering Rigor

A reasonable evaluator concern: "why schools, isn't this a college exam-cell problem?" Address
it directly in the report:

- The **core engineering contribution** (constraint-based allocation algorithm, multi-tenant
  system design, configurable rule engine) is identical regardless of institution type — schools
  are simply additional tenants proving the abstraction is real, not a scope dilution.
- Frame school support as **evidence of good software engineering** (proper separation of
  business rules from code — see [02_generalization_strategy.md](02_generalization_strategy.md))
  rather than as an added feature demanding extra work.
- Keep the **primary implemented pilot as your own college** (fully working, in production);
  mention school/polytechnic support as **validated through the configurable data model and, if
  time allows, a second lightweight pilot**, not as an equally deep deployment. This keeps the
  KTU submission credible and scoped to what one student can actually demonstrate in a semester.
