# Testing

```bash
cd app
pip install -r requirements-dev.txt
pytest -q          # ~615 tests, about 10 seconds
```

CI ([`.github/workflows/ci.yml`](../.github/workflows/ci.yml)) runs the same on
every push and pull request, on Python 3.12 and 3.13.

## What is tested

| File | Tests | What it checks |
|---|---|---|
| `tests/test_engine.py` | ~510 | The seating rules on fixed cases **and on hundreds of random schools**: never two of the same paper side by side, everyone seated exactly once, no room over capacity, the fewest benches on 2-seat benches; the separate room (CWSN / scribe) |
| `tests/test_duty.py` | ~55 | Invigilation duties over many sessions: every room covered when there are enough teachers, duties even (differ by at most one), nobody in two rooms at once, FN + AN on the same day avoided, rooms rotate |
| `tests/test_school.py` | ~17 | Reading what teachers type (roll ranges, "not writing", other papers, separate room), admission numbers from messy class lists, the school file (including the timetable and older files without it) |
| `tests/test_outputs.py` | ~11 | Every printout: paper counts add up, notice board, room sheets, door sheets, duty chart, incident log, seat finder, Excel workbook |
| `tests/test_app.py` | ~13 | The real app through Streamlit's `AppTest`: every page opens on an empty school; the example school goes through all six steps; each session keeps its own seating; adding a session copies papers |
| `tests/test_guide.py` | 5 | The guide: every button or field named on a slide really exists on that page |

## Before a release: click through once

The tests can't see layout. Before merging, open the app (`streamlit run app/Home.py` from the repository root)
on a laptop and on a phone (or the browser's phone view, 360 px wide) and check:

1. **Home → "or try it with an example school"** lands on Step 04.
2. Step 03 lists 4 sessions, each with "Rooms needed".
3. Step 04: **Generate seating** → 350 / 350 seated, the rule check shows ✅ on
   the first two lines, and Room 116 holds only 10A-5 (the separate room).
4. Change the session at the top to *Tue 13-10 · AN*, generate → 235 / 235.
5. Step 05: 7 documents + Excel download; open the room charts and the duty
   chart and press Ctrl + P - each room on its own A4 page.
6. Step 06: mark an absentee, add an incident, download the statement.
7. **How it works**: go through all 11 slides with Next - no slide should need
   scrolling, on the phone too.
