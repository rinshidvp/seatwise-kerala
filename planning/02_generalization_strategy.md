# Generalization Strategy — Single College → Any Institution in Kerala

> Part of the [Master Plan](00_overview.md). Cross-ref: [Technical Architecture](04_technical_architecture.md).

## 1. Hardcoded Assumptions in the Current Build

From the current [TRD.md](../TRD.md) and [architecture.md](../architecture.md), these values
are baked into code and must become per-institution **data**, not constants:


| Hardcoded today                                          | Where                                       | Must become                                                                                                                                                                                                                       |
| -------------------------------------------------------- | ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Room capacity = 45                                       | Phase 1 (Matrix Generator)                  | `rooms.capacity` — per-room field, set by institution admin                                                                                                                                                                       |
| Max 3 distinct branches/groups per room                  | Phase 1                                     | `institution.max_groups_per_room` — configurable diversity constraint (schools may want max 1–2 sections per room; large colleges may tolerate more)                                                                              |
| Bench layout: 3 columns (Left/Middle/Right) × 15 benches | Phase 2/3 (Bench Allocator, Printable Maps) | `rooms.columns`, `rooms.benches_per_column` — per-room geometry, since school classrooms, labs, and lecture halls all differ physically                                                                                           |
| Roll number regex `B\d{2}[A-Z]+\d+`                      | Phase 0 (Data Compiler)                     | `institution.id_pattern` — a regex or format string chosen per institution (KTU roll numbers vs. school admission numbers vs. polytechnic register numbers all look different)                                                    |
| "Branch/Division" vocabulary                             | Throughout                                  | `institution.grouping_label` — the same structural concept (a group of students who shouldn't sit together) renamed per institution type: "Branch/Division" (college), "Class/Section" (school), "Department/Batch" (polytechnic) |
| Filename = branch name convention (Phase 0)              | Phase 0                                     | Explicit metadata form fields at upload time, not filename parsing — removes a fragile convention that doesn't generalize                                                                                                         |


**Principle:** everything that differs between institutions must live in a database row, editable
through an admin UI, never in a Python constant or file-naming convention.

## 2. Multi-Tenant Data Model

Proposed core entities (see [04_technical_architecture.md](04_technical_architecture.md) for the
concrete schema/DDL):

```
Institution (tenant root)
 ├─ id, name, type (school | polytechnic | college | university), district
 ├─ id_pattern (regex/template for student ID validation)
 ├─ grouping_label ("Branch/Division" | "Class/Section" | ...)
 └─ max_groups_per_room (anti-collusion constraint, default configurable)

Department/Class  (belongs to Institution)
 ├─ id, institution_id, name, level (e.g. "S3 CSE", "Class 10 - A")

Room  (belongs to Institution)
 ├─ id, institution_id, name/number, capacity, columns, benches_per_column

Exam  (belongs to Institution)
 ├─ id, institution_id, name, date, session
 └─ status (draft | allocated | published)

Student  (belongs to Institution, scoped per Exam via enrollment)
 ├─ id, institution_id, student_ref (ID matched by id_pattern), department_id, name

SeatingPlan  (belongs to Exam)
 ├─ id, exam_id, room_id, generated_at, algorithm_version

SeatAssignment  (belongs to SeatingPlan)
 ├─ id, seating_plan_id, student_id, room_id, column, bench_number
```

**Isolation rule:** every query is scoped by `institution_id`. No cross-tenant joins are ever
permitted at the application layer — enforce this with a single shared query helper/middleware
rather than remembering to add the filter in every handler (see
[04_technical_architecture.md](04_technical_architecture.md) for the row-level-security option).

## 3. How Institution Types Differ — and How the Engine Absorbs the Difference


| Aspect                          | School (K–12)                                                                                   | Polytechnic        | Engineering College (current TKM baseline) | University                                         |
| ------------------------------- | ----------------------------------------------------------------------------------------------- | ------------------ | ------------------------------------------ | -------------------------------------------------- |
| Student identifier              | Admission number (institution-local, often just digits)                                         | Register number    | KTU roll number (`B\d{2}[A-Z]+\d+`)        | Varies by affiliated college                       |
| Grouping unit                   | Class + Section (e.g. "10-A")                                                                   | Department + Batch | Branch + Division                          | Multiple affiliated colleges, each with own scheme |
| Typical room                    | General classroom, less standardized bench geometry                                             | Lab or classroom   | Lecture hall, 3-col × 15-bench standard    | Mixed                                              |
| Anti-collusion need             | Very high (same-section students know each other well; often only 1 section per room tolerated) | Moderate           | Moderate (current max-3 rule)              | Varies                                             |
| Digital literacy of admin staff | Lower on average, esp. rural schools                                                            | Moderate           | Higher                                     | Higher                                             |


**Design consequence:** the allocation algorithm's *interface* (a list of students each tagged
with one "grouping" value, a set of rooms each with a capacity, and a max-groups-per-room
constraint) is already general enough to cover all four rows — this is confirmed by the fact
that the current greedy-packing logic never actually needs to know whether "grouping" means
branch, division, or class-section. The generalization work is **removing hardcoded values and
vocabulary**, not rewriting the algorithm. That is a strong claim to make explicitly in the KTU
report: the core CS contribution (the packing/anti-adjacency algorithm) was already
institution-agnostic in design; only the surrounding system needed to catch up.

## 4. Configuration, Not Code — What This Looks Like in Practice

- Institution admin, on first login, fills a short setup form: institution type, ID pattern
(with a live regex tester against a sample ID), grouping label, default max-groups-per-room.
- Room inventory is entered once (or CSV-imported) per institution: name, capacity, column count,
benches per column — reusable across every future exam at that institution.
- The Phase 0→3 pipeline logic stays conceptually identical; it just reads these values from the
institution's config row instead of from hardcoded constants, and persists results to the
database instead of round-tripping through downloaded/re-uploaded files.

## 5. What Does NOT Need to Generalize (Scope Discipline)

To avoid overbuilding: exam scheduling/timetabling itself, hall-ticket generation, and
attendance/results systems are **out of scope** for the core engine — this platform owns seating
allocation only, and can integrate with existing school/college systems for those adjacent
concerns later (see [03_feature_roadmap.md](03_feature_roadmap.md), V2/long-term tiers).