# SeatWise Kerala (working name)

A multi-tenant exam seating allocation platform for schools, polytechnics, colleges, and
universities in Kerala — generalized from a working single-college prototype into a
configurable platform any institution can use.

This is the KTU "socially relevant project" build, developed by a 4-member team, and the base
for a possible post-graduation startup.

## Origin

This project generalizes the [Smart Exam Seating Allocator](https://github.com/muhammedrinshidvpr-coder/exam-seating-tkm)
(Streamlit prototype, in production use at TKM College) into a configurable, multi-institution
platform. See that repo for the original single-college implementation this one is built from.

## Planning

Full master plan lives in [`planning/`](planning/) — start at
[`planning/00_overview.md`](planning/00_overview.md).

## Status

Building a minimal, config-driven version of the product (see [`app/`](app/) below) ahead of the
zeroth presentation. The full multi-tenant rewrite in
[`planning/06_next_actions.md`](planning/06_next_actions.md) is still the longer-term plan.

## The Product

[`app/`](app/) is the real product code — the original single-college Streamlit tool, being made
config-driven (institution profile instead of hardcoded constants) as a minimal proof of the
generalization claim. See [`app/README.md`](app/README.md) to run it, and
[`planning/team_tasks/05_mvp_team_plan.md`](planning/team_tasks/05_mvp_team_plan.md) for the
current team task split.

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
