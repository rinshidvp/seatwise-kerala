# SeatWise Kerala (working name)

A multi-tenant exam seating allocation platform for schools, polytechnics, colleges, and
universities in Kerala — generalized from a single-college prototype into a configurable
platform any institution can use.

This is the KTU "socially relevant project" build, developed by a 4-member team, and the base
for a possible post-graduation startup.

## Origin

This project generalizes the [Smart Exam Seating Allocator](https://github.com/muhammedrinshidvpr-coder/exam-seating-tkm)
(a Streamlit prototype, not yet in production use) into a configurable, multi-institution
platform. See that repo for the original single-college implementation this one is built from.

## Planning

Full master plan lives in [`planning/`](planning/) — start at
[`planning/00_overview.md`](planning/00_overview.md).

## Status

**School edition: complete and tested.** [`app/`](app/) is a working Streamlit product for school
exam seating — rooms, classes and today's papers in; room charts, notice board, question-paper
counts, attendance sheets, an offline "find my seat" page and an absentee statement out. It
also covers higher secondary (3 per bench) and colleges through the institution type. The full
multi-tenant platform (accounts, database) in
[`planning/06_next_actions.md`](planning/06_next_actions.md) remains the longer-term plan; today
a school keeps its setup in a downloadable "school file".

## The Product

[`app/`](app/) — see [`app/README.md`](app/README.md) to run it. Six steps (School & Rooms →
Classes → Today's Exam → Seating → Print → After the Exam), an 11-slide built-in guide, and an
"example school" to try it in one click. The seating engine guarantees no two students writing
the same paper sit side by side, using the fewest benches; it is tested on hundreds of random
schools. The step-by-step team task files in [`planning/team_tasks/`](planning/team_tasks/)
describe the earlier zeroth-review MVP and are kept for history.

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
