# How a Kerala School Runs an Exam — and Where SeatWise Fits

Research notes behind the school edition in [`app/`](../app/). Each part of
exam work in a school is listed with what SeatWise does for it, so the team
can see what is covered, what is deliberately left to the school, and what
could come next.

## 1. The exam itself

- **Term exams are set by the state, run by each school.** The General
  Education Department publishes the timetable for the first terminal (Onam),
  second terminal (Christmas) and annual exams; every school then seats and
  invigilates its own students in its own classrooms
  ([SSLC Christmas exam 2025-26 dates][c360-sslc]).
- **An exam is a timetable of sessions, not one day.** Exams run over one or
  two weeks, in a forenoon (FN) and an afternoon (AN) session. In higher
  secondary, for example, Plus Two writes in the forenoon from 9:30 and Plus
  One in the afternoon from 1:30 (2:00 on Fridays)
  ([DHSE second terminal timetable][c360-dhse]).
- **Which students are in a session changes every session**: different
  standards, different subjects, and on language days a division splits into
  Malayalam / Hindi / Arabic / Sanskrit papers.

**In SeatWise:** Step 03 *Exam Timetable* holds every session (date + FN/AN)
and the paper of each division in it, with "other papers" for language
splits. Steps 04-06 work on one session at a time, and each session keeps its
own seating, absentees and incidents. The timetable is saved in the school
file with the rooms and classes.

## 2. Rooms and seating

- **Classrooms become exam rooms.** A room is a few columns of benches; high
  school benches seat 2 in an exam, higher secondary 3.
- **Neighbours must not be able to copy.** Schools mix standards on a bench
  (an 8th standard student next to a 9th) so that neighbours write different
  papers. Kerala PSC's own seating plan form does the same thing with
  question-booklet versions A-D, arranged so that no two neighbours have the
  same version ([Kerala PSC, Form No. 2 "Plan of Seating Arrangement"][psc-seating]).

**In SeatWise:** the engine guarantees no two students of the same paper sit
side by side, using the fewest benches (see [`app/README.md`](../app/README.md)).
A paper is one standard + one subject, so 8A and 8B writing English count as
the same paper.

## 3. Students who need a separate room

- Children with special needs (CWSN) can be given a scribe in state board
  exams. Who qualifies (a 40% disability threshold) was challenged in the Kerala
  High Court, which directed the state to revisit its guidelines
  ([LiveLaw, Aug 2022][livelaw-cwsn]). For a school the practical effect is the
  same either way: a few students sit apart, with space for a scribe, and may
  finish later than everyone else.

**In SeatWise:** Step 01 names a *separate room*; Step 02 marks the students
(roll or admission numbers) in a *Separate room* column. They sit one per
bench in that room, and no other students are put there. If there are more of
them than benches, the rest are seated normally.

## 4. Documents the exam office prints

| Document | Who uses it | SeatWise |
|---|---|---|
| Room seating chart (one sheet per room, signed) | Invigilator | Room seating charts |
| Notice board list: class → room → roll numbers | Students, the day before | Notice board |
| Door sheet: who is inside this room | Students, on the morning | Door sheets (large print) |
| Question paper count per room | Exam office, for the packets | Question paper count, room sheets |
| Attendance with signatures; absentees marked | Invigilator → office | Room sheets, then Step 06 |
| Invigilation duty list for the whole exam | Teachers, notice board | Duty chart (every session) |
| Absentee statement | Office, to the head / department | Absentee statement (HTML / Excel) |
| Malpractice / incident report | Chief superintendent | Incident log, printed with the statement |

The PSC form shows the shape of these records: one sheet per room, with seat
numbers, absentees marked by circling the register number, and signatures of
the invigilator and the Chief Superintendent ([Form No. 2][psc-seating]).

## 5. Invigilation duty

Every room needs a teacher in every session. Usually the exam convener shares
duties out by hand, trying to keep them even, not to give one teacher both
sessions of a day, and to rotate rooms. Teachers are short: even for the
higher secondary public exams, "many schools failed to depute adequate teachers
for the invigilation duty" ([Onmanorama, Mar 2023][onm-invig]).

**In SeatWise:** the teachers listed in Step 01 are shared out over the rooms
of every session, using the same rules: an even number of duties, no FN and
AN on the same day while someone else is free, and not the same room twice in
a row. Step 05 shows this session's invigilators (editable) and the duty chart
for the whole exam.

## 6. What SeatWise leaves to the school (on purpose)

- **Names and photos.** Only class labels and roll / admission numbers are
  used, so nothing personal is needed and nothing has to be stored online.
- **Question paper content, valuation, marks.** Out of scope: these belong to
  Sampoorna and the state's own systems.
- **Public (board) exams.** SSLC / HSE seating at exam centres follows the
  board's register numbers and orders; SeatWise is for the school's own exams.

## 7. Ideas not built yet

- **Question paper versions (A/B/C/D)** as in the PSC form: two versions of the
  same paper could share a bench. That would remove the empty seats that appear
  when one paper is larger than all the others together.
- **Late-finish students**: show the extra-time students per session on the
  room sheet of the separate room.
- **Hall tickets / seat slips** per student (only roll numbers, printable 8 per A4).
- **Seat history**: keep each session's plan in the school file, so a past
  incident can be traced to a seat later.

[c360-sslc]: https://school.careers360.com/boards/kerala-pareeksha-bhavan/kerala-sslc-christmas-exam-time-table-2025-26
[c360-dhse]: https://news.careers360.com/dhse-kerala-announces-plus-two-second-terminal-exam-timetable-2024
[psc-seating]: https://www.keralapsc.gov.in/sites/default/files/inline-files/plan_of_seating_arrangement.pdf
[livelaw-cwsn]: https://www.livelaw.in/amp/news-updates/pil-seeks-special-assistance-for-all-differently-abled-students-in-exams-kerala-high-court-issues-notice-to-centre-state-education-department-206249
[onm-invig]: https://onmanorama.com/career-and-campus/top-news/2023/03/14/hsc-exams-to-go-on-despite-shortage-of-invigilators-at-several-centres.html
