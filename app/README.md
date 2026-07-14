# SeatWise — Minimal Multi-Institution Prototype

This is the real product, ported from the working single-college prototype
([exam-seating-tkm](https://github.com/muhammedrinshidvpr-coder/exam-seating-tkm))
and made config-driven instead of hardcoded to one college, as a minimal proof
of the generalization claim for the KTU zeroth presentation.

No database or login yet — an institution profile is picked per browser
session (Step 0) and every later step reads its rules from that choice
instead of a constant baked into the code. See [`config.py`](config.py) for
the two profiles.

## Setup

```bash
cd app
pip install -r requirements.txt
streamlit run Home.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`).

## Pipeline

1. **Step 0 — Institution Setup** (`pages/0_Institution_Setup.py`): pick a profile.
2. **Step 1 — Data Compiler** (`pages/1_Data_Compiler.py`): extract clean IDs from messy uploads.
3. **Step 2 — Matrix Generator** (`pages/2_Matrix_Generator.py`): pack students into rooms under capacity/anti-malpractice constraints.
4. **Step 3 — Bench Allocator** (`pages/3_Bench_Allocator.py`): assign individual bench seats.
5. **Step 4 — Printable Maps** (`pages/4_Printable_Maps.py`): render printable classroom diagrams.

## Status

`config.py` and Step 0 are built. Steps 1–4 still have the original hardcoded
constants (`45`, `3`, `15`, the KTU roll-number regex) — replacing those with
`get_active_profile()` values is the current team task, see
[`planning/team_tasks/`](../planning/team_tasks/).
