# Planning

The master plan from July 2026 for a Kerala-wide exam seating platform. Start at
[00_overview.md](00_overview.md).

| File | About |
|---|---|
| [00_overview.md](00_overview.md) | The idea, why it matters, the phased path |
| [01_social_relevance.md](01_social_relevance.md) | Problem statement and objectives in KTU report language |
| [02_generalization_strategy.md](02_generalization_strategy.md) | From one college to any institution; multi-tenant data model |
| [03_feature_roadmap.md](03_feature_roadmap.md) | Features tagged [KTU] or [Startup] |
| [04_technical_architecture.md](04_technical_architecture.md) | The longer-term stack (Next.js + Postgres) |
| [05_startup_path.md](05_startup_path.md) | Business model, go-to-market, risks |
| [06_next_actions.md](06_next_actions.md) | The July build order (written before the school edition existed) |
| [archive/](archive/README.md) | Old team task sheets, kept for history |

## Where the roadmap stands (October 2026)

The school edition in [`app/`](../app/) is a working product without accounts or
a database: a school keeps its setup and exam timetable in a downloadable school
file. Against [03_feature_roadmap.md](03_feature_roadmap.md):

| Roadmap feature | Status |
|---|---|
| Institution config (type, ID labels, students per bench) | Done - High School, Higher Secondary, College / Polytechnic |
| Room inventory, reusable across exams | Done - in the school file |
| Roll / admission number input and extraction | Done - roll ranges, "not writing", admission numbers from any class list |
| Allocation engine | Done - new engine: different papers side by side, fewest benches, tested on random schools |
| Printable seating charts | Done - HTML for printing (no PDF), plus Excel |
| Persistent storage | Partly - the school file instead of a database |
| Invigilator duty allocation | Done - duty chart over every session of the exam |
| Absentee marking tied to seat | Done - per room, per session, absentee statement |
| Malpractice incident logging | Done (minimal) - incident log per session, printed with the statement |
| Student "find my seat" lookup | Done (lite) - one offline HTML page to share |
| Separate room for CWSN / scribe students | Done - not in the original roadmap; see [docs](../docs/school-exam-practice.md) |
| Accounts, multi-tenant database, hall-ticket SMS | Not started - startup phase |

Research on how schools run exams, and what could come next, is in
[`docs/school-exam-practice.md`](../docs/school-exam-practice.md).
