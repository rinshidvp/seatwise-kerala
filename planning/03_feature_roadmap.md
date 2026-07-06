# Feature Roadmap

> Part of the [Master Plan](00_overview.md). Cross-ref: [Generalization Strategy](02_generalization_strategy.md).

Each feature is tagged **[KTU]** (realistic within a one-semester academic project) or
**[Startup]** (defer to post-graduation/pilot phase — either too time-consuming, needs real
customers to validate, or isn't needed to prove the academic thesis).

## 1. Core MVP — replaces the current Streamlit tool, properly, for one institution

| Feature | Tag | Notes |
|---|---|---|
| Institution + admin account signup/login | **[KTU]** | Minimum: email+password auth, one admin role. |
| Institution config (ID pattern, grouping label, max-groups-per-room) | **[KTU]** | Directly implements [02](02_generalization_strategy.md). |
| Room inventory management (CRUD, CSV import) | **[KTU]** | Capacity/columns/benches per room, reusable across exams. |
| Roll-number/ID upload + extraction (generalized Phase 0) | **[KTU]** | Same regex-extraction idea, now driven by institution's configured pattern. |
| Allocation engine (generalized Phase 1+2: pack + seat) | **[KTU]** | Port existing greedy-packing + FIFO bench logic; this is the algorithmic core and should be preserved almost as-is. |
| Printable/exportable seating charts (generalized Phase 3) | **[KTU]** | PDF export in addition to current HTML print view. |
| Persistent storage (no manual file hand-off between phases) | **[KTU]** | This alone is a big usability upgrade over the current file-passing pipeline. |

## 2. V2 Differentiators — what makes this valuable across many institutions, not just a digitized version of the old tool

| Feature | Tag | Notes |
|---|---|---|
| Self-service institution onboarding (no manual setup by you) | **[Startup]** | Needed once you have more than a handful of pilot institutions. |
| Invigilator duty allocation (assign staff to rooms, avoid conflicts) | **[Startup]** | Natural adjacent problem to seating; strong upsell feature. |
| Absentee/attendance marking tied to seat | **[Startup]** | Requires exam-day workflow (staff mark absentees against the seat chart); valuable but needs real pilot feedback to design well. |
| Malpractice incident logging against seat/roll number | **[Startup]** | High social-relevance value (ties directly back to [01](01_social_relevance.md)'s audit-trail argument) — consider a *minimal* version **[KTU]** if time allows, since it strengthens the report's impact narrative. |
| Student-facing "find my seat" lookup (by roll/admission number) | **[KTU]-lite / Startup-full** | A simple public lookup page is cheap to build and is a great demo feature for evaluation; a polished, branded version is a startup-phase investment. |
| Hall-ticket / seat notification (email/SMS) | **[Startup]** | Needs a messaging provider account and cost model — defer until there's a paying or institutionally-sponsored pilot. |
| Exam-cell analytics dashboard (room utilization, historical trends) | **[Startup]** | Valuable once there's more than one exam cycle of data. |
| Integration with school/college ERP or SSLC/board systems | **[Startup]** | Needs partnership access to third-party systems — out of reach for a solo student project. |
| Offline/low-bandwidth mode for rural schools | **[Startup]** | Important for the "any school in Kerala" equity argument, but is a significant engineering investment (see [04](04_technical_architecture.md) tradeoffs) — worth naming explicitly as *future scope* in the KTU report rather than attempting it now. |

## 3. Long-Term / Vision Features

| Feature | Tag | Notes |
|---|---|---|
| Support beyond Kerala (other states' university boards) | **[Startup]** | Only after Kerala market is proven; id_pattern/grouping abstraction already supports this. |
| Native mobile app (student seat lookup, invigilator app) | **[Startup]** | Web-responsive is sufficient at MVP/pilot stage. |
| QR-code based seat verification (scan at hall entrance) | **[Startup]** | Nice anti-fraud feature; needs printed-material redesign. |
| AI-based anomaly detection in seating/attendance patterns | **[Startup]** | Genuinely interesting long-term differentiator, but needs volume of real data to be more than a gimmick — do not attempt without real usage history. |

## 4. Recommendation on Scope for the KTU Submission

Build the **Core MVP** fully and well, generalized across at least two institution "profiles"
in the data model (your own college fully piloted; a second profile — ideally a real school or
a second college — configured and lightly tested even if not fully live). Add the **minimal
malpractice-log** and **student seat-lookup** features from the V2 tier if time remains — both
are cheap and disproportionately strengthen the social-relevance and technical-depth story.
Everything else in V2/long-term belongs in the report's "Future Scope" section, not the
implementation.
