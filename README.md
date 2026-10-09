# SeatWise Kerala (working name)

A multi-tenant exam seating allocation platform for schools, polytechnics, colleges, and
universities in Kerala — generalized from a single-college prototype into a configurable
platform any institution can use.

This is the KTU "socially relevant project" build, developed by a 4-member team, and the base
for a possible post-graduation startup.

## Status

**School edition: complete and tested.** [`app/`](app/) is a working Streamlit product for school
exams. Rooms, classes and the exam timetable go in. Out come, for every session:

- room charts
- notice board
- door sheets
- question-paper counts
- attendance sheets
- an offline "find my seat" page
- an absentee statement with an incident log

Around the seating it also covers:

- an invigilation duty chart for the whole exam
- a separate room for CWSN / scribe students

It also works for higher secondary (3 per bench) and colleges through the institution
type. A school keeps its setup in a downloadable "school file"; the full multi-tenant platform
(accounts, database) in [`planning/`](planning/README.md) remains the longer-term plan.

## The Product

[`app/`](app/) - see [`app/README.md`](app/README.md) to run it. Six steps: School & Rooms →
Classes → Exam Timetable → Seating → Print → After the Exam. There is an 11-slide built-in
guide, and an "example school" to try it in one click. The seating engine guarantees no two
students writing the same paper sit side by side, using the fewest benches; it is tested on
hundreds of random schools.

## Repository Layout

| Folder | What's in it |
|---|---|
| [`app/`](app/) | The product: Streamlit app, seating engine, tests ([README](app/README.md)) |
| [`docs/`](docs/README.md) | How Kerala schools run exams and what SeatWise does for each part (with sources); how the app is tested |
| [`planning/`](planning/README.md) | The master plan and where the roadmap stands; old team task sheets in [`planning/archive/`](planning/archive/README.md) |
| [`presentation-web/`](presentation-web/) | Next.js showcase site, deployed to Vercel (see below) |
| [`presentation/`](presentation/) | The original self-contained zeroth-review slide deck, script and roles |
| [`.github/workflows/`](.github/workflows/ci.yml) | CI: runs the app's tests on every push and pull request |

## Origin

This project generalizes the [Smart Exam Seating Allocator](https://github.com/muhammedrinshidvpr-coder/exam-seating-tkm)
(a Streamlit app for one college) into a product any school can use. The look and the
guide come from that repo; the seating engine, the school model and the exam workflow are new.

## Zeroth Presentation

The live KTU zeroth-review presentation is available at
[presentation-web-six.vercel.app](https://presentation-web-six.vercel.app).

The local [`presentation/`](presentation/) folder retains the original self-contained slide deck,
script, and per-member prep plan.

## Project Showcase Website

[`presentation-web/`](presentation-web/) is the Next.js project deployed as the live presentation
above. It remains separate from the product in `app/`.

## Team

4 members — Nafih, Rahandeep, Nirmal, and the project lead.
