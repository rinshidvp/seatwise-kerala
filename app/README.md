# SeatWise Kerala — School Edition

Exam seating for Kerala schools: classrooms, classes and today's papers in;
room charts, notice board, question-paper counts, attendance sheets and a
"find my seat" page out. Same look as
[exam-seating-tkm](https://github.com/muhammedrinshidvpr-coder/exam-seating-tkm),
built for how schools actually run exams.

## Run it

```bash
cd app
pip install -r requirements.txt
streamlit run Home.py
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
- Second-language days: some students of a division write another paper
  (Hindi, Arabic, …). Type them as `Hindi: 30-36; Arabic: 37, 38`.
- The exam office prints room charts, a class-wise notice board, question
  paper counts per room, attendance sheets, an invigilator duty list, and an
  absentee statement afterwards. These are the same documents Kerala teachers'
  exam tools (Exam Pro, iExam, Easy Exam) produce.

## The six steps

| Step | Page | What it does |
|---|---|---|
| 01 | School & Rooms | School name, type, students per bench, rooms, teachers. Save/load a **school file** (JSON) so this is done once. |
| 02 | Classes | Divisions and strength (roll numbers 1…strength), roll numbers not writing; optional admission numbers per division (paste or upload a class list). |
| 03 | Today's Exam | Exam name, date, FN/AN; each division's paper and "other papers"; checks there is enough room. |
| 04 | Seating | One click to seat everyone; rule check; every room previewed. |
| 05 | Print | Room charts, notice board, room sheets (papers + attendance), question paper count, offline "Find my seat" page, Excel workbook; invigilators shared out. |
| 06 | After the Exam | Mark absentees room by room → absentee statement (HTML / Excel). |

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

## Code map

| File | Role |
|---|---|
| `Home.py` | Navigation, sidebar, Home page |
| `pages/1_…6_*.py`, `pages/Guide.py` | The pages |
| `pages/_model.py` | Rooms, classes, papers, students; parsing what teachers type |
| `pages/_school.py` | Institution types, example school, tables → objects, school file |
| `pages/_engine.py` | Seating engine and rule check |
| `pages/_outputs.py` | All printouts and the Excel workbook |
| `pages/_state.py` | What the session keeps between steps |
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
