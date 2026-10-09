# Presentation Website Team Plan

**PAUSED (2026-07-14):** the team has been redirected to building a minimal working
version of the real SeatWise product before the zeroth presentation. See
[`05_mvp_team_plan.md`](05_mvp_team_plan.md) for the current priority. Nobody had
started this plan yet, so nothing here is lost — resume it after the zeroth
presentation using the files below as-is.

This plan is for starting with the `presentation-web` website first. The goal is not to build the full SeatWise product yet. The goal is to transform the presentation website into a cleaner, more complete project showcase while giving each member a small Cursor task.

**Note:** `presentation-web` is a separate thing from `presentation/` (the actual KTU zeroth-review slide deck). `presentation-web` is a training ground / general project showcase, not the review deliverable.

## Before Assigning Any Task (Leader Only)

`presentation-web` currently only exists on the leader's machine — it has not been committed or pushed yet. Teammates cannot open it in Cursor until it's on GitHub. Before sending any task file to anyone:

```bash
git add presentation-web README.md planning/team_tasks
git commit -m "Add presentation website and team task plan"
git push
```

Confirm it shows up at `https://github.com/muhammedrinshidvpr-coder/seatwise-kerala` before telling anyone to start.

## Why Start Here

- It is already built with Next.js.
- Everyone can see their work in the browser.
- The risk is low because this is only the presentation website.
- It helps the team learn Cursor, Git, React components, and project structure before touching backend/database work.

## Main Rule

Each member should work from their own Markdown task file only.

Do not give everyone the full project plan at first. Give each person only their own file:

- Nafih: `01_nafih_content_task.md`
- Rahandeep: `02_rahandeep_ui_task.md`
- Nirmal: `03_nirmal_testing_docs_task.md`

You should keep this file as the leader plan.

## Workflow For Everyone

1. Open the project folder in Cursor.
2. Open the assigned task file.
3. Create a new branch:

```bash
git checkout -b name-presentation-task
```

Example:

```bash
git checkout -b nafih-presentation-content
```

4. Go to the website folder:

```bash
cd presentation-web
```

5. Install dependencies if needed:

```bash
npm install
```

6. Run the website:

```bash
npm run dev
```

7. Open:

```text
http://localhost:3000
```

8. Complete only the assigned task.
9. Run checks:

```bash
npm run lint
npm run build
```

10. Push the branch and tell the leader:

```bash
git add <only the files your task file lists>
git commit -m "your message"
git push -u origin <your-branch-name>
```

If you have push access to the GitHub repo, open a Pull Request into `main` and send the leader the PR link. If you don't have push access yet, ask the leader to add you as a collaborator on `https://github.com/muhammedrinshidvpr-coder/seatwise-kerala` first.

## Branch Names

| Member    | Branch                        |
|-----------|--------------------------------|
| Nafih     | `nafih-presentation-content`   |
| Rahandeep | `rahandeep-presentation-ui`    |
| Nirmal    | `nirmal-presentation-testing`  |

## Work Can Happen In Parallel

Nafih, Rahandeep, and Nirmal each edit a different set of files (no overlaps), so they don't need to wait for each other to start — everyone can branch and work at the same time. The order below is only for the **leader's review/merge order**, not the work order.

## Leader Review Order

1. Nirmal first: confirm the project runs and document setup.
2. Nafih second: update content and team names.
3. Rahandeep third: polish UI after content is stable.
4. Leader last: review all branches and merge.

## Review Checklist (Before Merging Any Branch)

- The person edited only the files their task file allowed.
- The website still runs (`npm run dev`).
- `npm run lint` passes.
- `npm run build` passes.
- The change is small and easy to understand.
- No unnecessary redesign happened.

## What You Should Tell The Team

"We are starting with the presentation website only. Do not touch backend, database, or allocation algorithm now. Read your own task file, make a small clean change, test it, then send me the branch or commit."

## Final Goal For This Round

By the end of this round, the presentation website should:

- Show real team member names.
- Have cleaner content.
- Have better header/navigation polish.
- Have documented setup and testing notes.
- Build successfully without errors.

