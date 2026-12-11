# SeatWise Kerala — School Edition

Exam seating for Kerala schools: classrooms, classes and the exam timetable in;
room charts, notice board, door sheets, question-paper counts, attendance
sheets, an invigilation duty chart and a "find my seat" page out. Same look as
[exam-seating-tkm](https://github.com/rinshidvp/exam-seating-tkm),
built for how schools actually run exams.

## Run it

From the repository root (the theme in `.streamlit/config.toml` is read from there,
the same way Streamlit Community Cloud runs it):

```bash
pip install -r app/requirements.txt
streamlit run app/Home.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`). To try it
without typing anything: **Home → "or try it with an example school"**.

## How schools seat an exam (what the app follows)

- Classrooms become exam rooms. A room is described as bench columns ×
  benches per column (most classrooms: 2 columns).
- High schools seat **2 per bench**, higher secondary **3**; single desks are
  supported too.
- The one rule: **two students writing the same paper never sit side by
  side.** A paper is one standard + one subject, so 8A and 8B writing English
  are the same paper, while 8th, 9th and 10th standard freely share benches.
- An exam is a **timetable of sessions** (date + FN / AN), and who writes
  what changes every session. Each session is seated on its own.
- Second-language days: some students of a division write another paper
  (Hindi, Arabic, …). Type them as `Hindi: 30-36; Arabic: 37, 38`.
- CWSN / scribe students sit in a **separate room**, one per bench, with space
  for the scribe.
- The exam office prints room charts, a class-wise notice board, door sheets,
  question paper counts per room, attendance sheets, an invigilation duty chart
  for the whole exam, and an absentee statement (with any incidents) afterwards. These are the same documents Kerala teachers'
  exam tools (Exam Pro, iExam, Easy Exam) produce.

## The six steps

| Step | Page | What it does |
|---|---|---|
| 01 | School & Rooms | School name, type, students per bench, rooms, separate room, teachers. Save/load a **school file** (JSON or Excel) - rooms, classes, teachers and the timetable - so this is done once. |
| 02 | Classes | Divisions and strength (roll numbers 1…strength), roll numbers not writing, students for the separate room; optional admission numbers per division (paste or upload a class list). |
| 03 | Exam Timetable | Exam name; every session (date, FN/AN) with each division's paper and "other papers"; rooms needed for each session. |
| 04 | Seating | Pick the session; one click to seat everyone; rule check; every room previewed. Each session keeps its own seating. |
| 05 | Print | Room charts, notice board, door sheets, room sheets (papers + attendance), question paper count, offline "Find my seat" page, duty chart for the whole exam, Excel workbook. |
| 06 | After the Exam | Per session: absentees room by room, incident (malpractice) log → absentee statement (HTML / Excel). |

Step 01 can save or load JSON school files and SeatWise Excel workbooks (`.xlsx`). Use **Download Excel school file** to create a compatible workbook; its Rooms, Classes, Teachers, Admission IDs and Exam Sessions sheets can be edited before uploading it again.

Plus **Home** and an 11-slide **How it works** guide (Back / Next, arrow keys);
every step links to its own slide.

## The seating engine (`pages/_engine.py`)

Benches are filled room by room, column by column, front to back. Each seat
takes the paper with the most students still waiting, among papers different
from the neighbour on the left. A seat is left empty only when every waiting
student writes the neighbour's paper (one paper bigger than all the others
together), so they sit spaced out instead of side by side. Softer wishes —
a different paper in front, classmates apart — are used only when they cost
no seats.

Tested on 500 random schools: never two of the same paper side by side,
everyone seated exactly once, no room over capacity, and on 2-seat benches
always the minimum number of benches.

Students marked for the separate room are seated first, one per bench on the
first seat of that room; everyone else is seated in the other rooms
(`allocate_school`).

## Invigilation duties (`pages/_duty.py`)

The teachers from Step 01 are shared out over the rooms of every session in
the timetable: duties differ by at most one between teachers, nobody gets the
FN and AN of the same day while someone else is free, and nobody gets the same
room twice in a row when it can be avoided.

## Code map

| File | Role |
|---|---|
| `Home.py` | Navigation, sidebar, Home page |
| `pages/1_…6_*.py`, `pages/Guide.py` | The pages |
| `pages/_model.py` | Rooms, classes, papers, students; parsing what teachers type |
| `pages/_school.py` | Institution types, example school and timetable, tables → objects, school file |
| `pages/_engine.py` | Seating engine, separate room and rule check |
| `pages/_duty.py` | Invigilation duties over all sessions |
| `pages/_xlsx_text.py` | Admission numbers from an uploaded class list (picks the right column) |
| `pages/_outputs.py` | All printouts and the Excel workbook |
| `pages/_state.py` | What the session keeps between steps: school, timetable, a plan per session |
| `pages/_guide_*.py`, `pages/_home_art.py`, `pages/_theme.py` | Guide, Home picture, theme (from exam-seating-tkm) |

## Privacy

Only class labels and roll / admission numbers are used — no names. Nothing
is stored online; the school file is a download kept by the school.

## Tests

```bash
cd app
pip install -r requirements-dev.txt
pytest -q
```

What each test file covers, and the click-through to do before a release:
[`docs/testing.md`](../docs/testing.md).
