# Nafih Task: Presentation Website Content

## Goal

Clean and complete the text content in the presentation website.

This is a small content task. Do not change layout, design, CSS, or animation.

## Files You Can Edit

- `README.md`
- `presentation-web/src/content/sections.ts`

Do not edit other files unless the leader asks.

## Steps

1. Open the project in Cursor.
2. Create your branch:

```bash
git checkout -b nafih-presentation-content
```

3. Open `README.md`.
4. Find the `Team` section.
5. Add the real team member names:

```text
Nafih
Rahandeep
Nirmal
Leader name
```

Ask the leader for the fourth name if needed.

6. Open `presentation-web/src/content/sections.ts`.
7. In the `opening.team` list, replace placeholder-style names like `Narrative & Delivery`, `Problem & Fieldwork`, etc. with real member names if the leader confirms the roles.
8. Read the website text inside `sections.ts`.
9. Fix only simple spelling, grammar, or unclear wording.
10. Do not remove important project meaning.

## Important Rules

- Do not change React components.
- Do not change CSS.
- Do not change package files.
- Do not rewrite the whole content.
- Keep the project message the same.
- If you are unsure about a sentence, leave a comment for the leader instead of guessing.

## Testing

Run:

```bash
cd presentation-web
npm run lint
npm run build
```

If both pass, your task is complete.

## Push Your Work

```bash
git add README.md presentation-web/src/content/sections.ts
git commit -m "Update presentation website content"
git push -u origin nafih-presentation-content
```

If you have push access, open a Pull Request into `main` and send the leader the link. If not, ask the leader to add you as a collaborator first, then push.

## Send This Update To Leader

```text
Task completed by Nafih.
Files changed:
- README.md
- presentation-web/src/content/sections.ts

Checks:
- npm run lint: pass/fail
- npm run build: pass/fail

Notes:
- Mention anything confusing here.
```

## Suggested Commit Message

```bash
git add README.md presentation-web/src/content/sections.ts
git commit -m "Update presentation website content"
```

