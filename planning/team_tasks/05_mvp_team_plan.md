# MVP Team Plan — Minimal SeatWise Before Zeroth Presentation

## Status Change

**`presentation-web` work is paused.** Nobody had started it yet, so nothing is lost.
The team is redirected to building a minimal working version of the real SeatWise
product instead, because the zeroth presentation is less than 2 weeks away and the
leader wants a real (not just planned) generalization proof to demo, and wants the
team to learn by building the actual product, not just a showcase site.

`presentation-web` can be resumed after the zeroth presentation using the existing
files in this folder (`00_presentation_website_team_plan.md` through
`04_testing_notes.md`) — they don't need to be redone.

## What "Minimal" Means Here

Not the full multi-tenant platform from
[04_technical_architecture.md](../04_technical_architecture.md) (that's a multi-week
build — Next.js, Postgres, auth, row-level security). Given the timeline and that the
team is still learning, the scope is deliberately small:

- Take the existing, working, single-college Streamlit tool
  ([exam-seating-tkm](https://github.com/muhammedrinshidvpr-coder/exam-seating-tkm)),
  already copied into [`app/`](../../app/) in this repo.
- Replace its hardcoded constants (room capacity, max groups per room, bench layout,
  roll-number format) with values read from a **institution profile** picked at the
  start of the session — no database, no login, no multi-tenant persistence yet.
- Ship with 2 profiles (`app/config.py`): the real TKM College numbers, and a second,
  different "Sample School" profile, so the demo can visibly switch between them and
  prove the same engine handles both.

This is a real, working, demonstrable version of the generalization claim — good
enough for a zeroth-review demo — without betting the whole timeline on the full
architecture rewrite.

## What's Already Built (Foundation)

So each task is a well-scoped, guided piece of learning rather than an open-ended
unknown, the shared plumbing already exists:

- `app/config.py` — the two institution profiles.
- `app/pages/0_Institution_Setup.py` — lets you pick a profile; stores it in the
  browser session.
- `app/Home.py` — updated to describe the new Step 0–4 pipeline.

Confirmed working: `python -m py_compile` on every file, and Streamlit's own
`AppTest` harness ran all 6 pages with zero exceptions.

## Task Assignment

| Member | File(s) | Branch |
|---|---|---|
| Nafih | `app/pages/1_Data_Compiler.py` — ID pattern | `nafih-mvp-regex` |
| Rahandeep | `app/pages/3_Bench_Allocator.py`, `app/pages/4_Printable_Maps.py` — bench/column layout | `rahandeep-mvp-bench-layout` |
| Nirmal | `app/pages/2_Matrix_Generator.py` — capacity/max-groups, plus full end-to-end testing of both profiles | `nirmal-mvp-matrix-capacity` |

Full instructions: `06_nafih_regex_task.md`, `07_rahandeep_bench_layout_task.md`,
`08_nirmal_matrix_capacity_task.md`.

## Work Can Happen In Parallel

Each person edits a different file (Nirmal's second file, the testing notes, is new
and only his), so there are no merge conflicts — everyone can branch and start at the
same time.

## Workflow For Everyone

```bash
git checkout -b <your-branch-name>   # see table above
cd app
pip install -r requirements.txt
streamlit run Home.py
```

Open the URL Streamlit prints. Complete only your assigned file(s), test manually,
then push and send the leader the branch/PR link (each task file has the exact
commands).

## Leader Review Order

1. Nafih and Rahandeep first — independent, no shared dependency.
2. Nirmal last — his testing notes cover the combined result of all three changes,
   so review his branch after (or rebased on top of) the other two.

## Review Checklist (Before Merging Any Branch)

- The person edited only the files their task file allowed.
- `streamlit run Home.py` still starts without errors.
- Switching the institution profile on Step 0 visibly changes behavior downstream
  (capacity, bench count, columns, ID pattern — whichever applies to that branch).
- The change is small and easy to understand.

## Final Goal For This Round

Before the zeroth presentation:

- Full pipeline (Steps 0–4) runs end-to-end for both institution profiles.
- Switching the profile on Step 0 visibly changes room capacity, max groups per room,
  bench layout, and accepted ID format everywhere downstream.
- Nirmal's testing notes confirm both profiles work with no unresolved issues.
- The demo can show, live, "same engine, two different institutions" — the actual
  generalization claim, not just a planning document.
