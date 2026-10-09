# Nirmal Task: Testing And Setup Documentation

## Goal

Make sure the presentation website runs correctly and document the setup clearly.

This is a testing and documentation task. Do not change website design or content.

## Files You Can Edit

- `presentation-web/README.md`
- `planning/team_tasks/04_testing_notes.md`

If `04_testing_notes.md` does not exist, create it.

## Steps

1. Open the project in Cursor.
2. Create your branch:

```bash
git checkout -b nirmal-presentation-testing
```

3. Go to the website folder:

```bash
cd presentation-web
```

4. Install dependencies:

```bash
npm install
```

5. Run the website:

```bash
npm run dev
```

6. Open:

```text
http://localhost:3000
```

7. Stop the dev server after checking.
8. Run:

```bash
npm run lint
npm run build
```

## Documentation Work

1. Open `presentation-web/README.md`.
2. Check if the setup steps are clear.
3. Improve only the setup/testing instructions if needed.
4. Create or update `planning/team_tasks/04_testing_notes.md`.
5. Write the test result in this format:

```md
# Presentation Website Testing Notes

## Tested By

Nirmal

## Commands Tested

- npm install
- npm run dev
- npm run lint
- npm run build

## Result

- npm install:
- npm run dev:
- npm run lint:
- npm run build:

## Issues Found

- Write issues here, or write "No issues found."

## Notes For Leader

- Write anything the leader should check.
```

## Important Rules

- Do not edit React components.
- Do not edit `sections.ts`.
- Do not change visual design.
- Do not delete package files.
- Only document what you tested.

## Push Your Work

```bash
git add presentation-web/README.md planning/team_tasks/04_testing_notes.md
git commit -m "Document presentation website setup and testing"
git push -u origin nirmal-presentation-testing
```

If you have push access, open a Pull Request into `main` and send the leader the link. If not, ask the leader to add you as a collaborator first, then push.

## Send This Update To Leader

```text
Task completed by Nirmal.
Files changed:
- presentation-web/README.md
- planning/team_tasks/04_testing_notes.md

Checks:
- npm install: pass/fail
- npm run dev: pass/fail
- npm run lint: pass/fail
- npm run build: pass/fail

Notes:
- Mention any errors clearly.
```

## Suggested Commit Message

```bash
git add presentation-web/README.md planning/team_tasks/04_testing_notes.md
git commit -m "Document presentation website setup and testing"
```

