# Rahandeep Task: Presentation Website UI Polish

## Goal

Make small UI improvements to the presentation website header, navigation, and theme controls.

This is a small frontend task. Do not redesign the full website.

## Files You Can Edit

- `presentation-web/src/components/layout/SiteHeader.tsx`
- `presentation-web/src/components/layout/SectionNav.tsx`
- `presentation-web/src/components/ui/ThemeToggle.tsx`
- `presentation-web/src/app/globals.css`

Only edit `globals.css` if a small style fix is required.

## Steps

1. Open the project in Cursor.
2. Create your branch:

```bash
git checkout -b rahandeep-presentation-ui
```

3. Start the website:

```bash
cd presentation-web
npm run dev
```

4. Open:

```text
http://localhost:3000
```

5. Check the header on desktop.
6. Check the header on mobile using browser responsive mode.
7. Check the section navigation.
8. Check the theme toggle.

## What To Improve

Choose only small improvements:

- Better spacing in the header.
- Better active state in section navigation.
- Make theme button easier to click.
- Make mobile header look clean.
- Fix text overlap if you see it.
- Fix alignment issues if you see them.

## Important Rules

- Do not change website content.
- Do not edit `sections.ts`.
- Do not add a new UI library.
- Do not make a new landing page.
- Do not redesign colors completely.
- Keep changes small and easy to review.

## Testing

Run:

```bash
cd presentation-web
npm run lint
npm run build
```

Also check manually:

- Desktop width
- Mobile width
- Light theme
- Dark theme

## Send This Update To Leader

```text
Task completed by Rahandeep.
Files changed:
- list files here

Checks:
- npm run lint: pass/fail
- npm run build: pass/fail

Manual checked:
- desktop: yes/no
- mobile: yes/no
- theme toggle: yes/no

Notes:
- Mention anything confusing here.
```

## Push Your Work

```bash
git push -u origin rahandeep-presentation-ui
```

If you have push access, open a Pull Request into `main` and send the leader the link. If not, ask the leader to add you as a collaborator first, then push.

## Suggested Commit Message

```bash
git add presentation-web/src/components/layout/SiteHeader.tsx presentation-web/src/components/layout/SectionNav.tsx presentation-web/src/components/ui/ThemeToggle.tsx presentation-web/src/app/globals.css
git commit -m "Polish presentation website navigation UI"
```

