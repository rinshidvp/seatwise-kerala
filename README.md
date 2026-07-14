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

Materials for the KTU zeroth review live in [`presentation/`](presentation/) — a self-contained
website built as an actual slide deck (not a scrolling web page), plus the full script and a
per-member prep plan. Start at [`presentation/README.md`](presentation/README.md). This is the
deliverable actually used in front of the review panel.

## Project Showcase Website

[`presentation-web/`](presentation-web/) is a separate Next.js scrolling website used as a general
project showcase (not the zeroth-review slide deck above, and not the product in `app/`). Work on
it is **paused** in favor of `app/` until after the zeroth presentation — see
[`planning/team_tasks/00_presentation_website_team_plan.md`](planning/team_tasks/00_presentation_website_team_plan.md).

## Team

4 members — add names/roles here.
