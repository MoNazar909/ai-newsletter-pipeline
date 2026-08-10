---
description: Fold the trending tools bullets and quiz images into draft 1 to produce draft 2
argument-hint: [date]
---

# Step 10 — Newsletter draft 2

## Date for this run

Argument passed to this command: $ARGUMENTS

- If it contains a date (any reasonable format — "25 july", "2026-07-24",
  "07/24", etc.), resolve it to `YYYY-MM-DD` and proceed immediately, no
  confirmation needed.
- If no argument was given, resolve today's date from session context, tell
  the user the date you're about to use for this run, and wait for them to
  confirm before continuing.
- Use this resolved date (called `<date>` below) everywhere this step would
  otherwise use today's date.

## Inputs

- **Draft 1**: `data/05_draft1/<date>_newsletter-draft-1.md`. Stop and tell
  the user if it doesn't exist.
- **Trending tools doc**: `data/06_trending_tools/<date>/<date>_trending-tools.md`.
  Stop and tell the user if it doesn't exist.
- **Quiz images**: `data/07_quiz_images/<date>/<date>_original.png` and
  `data/07_quiz_images/<date>/<date>_ai-generated.png`. Stop and tell the
  user if either is missing.
- **Structure guide**: `data/reference/newsletter-structure.md` — read it to
  confirm exactly where the Trending AI Tools section (section 3) and the
  Movie poster quiz section (section 5) sit, and what their empty
  placeholders look like in draft 1.

## What this step does

Draft 1 already has the full shape of the issue, including a "Trending AI
Tools" section heading and a "Movie poster quiz" section heading, each
holding an empty placeholder — the structure doc marks both as filled by a
later step. This step fills those two placeholders. Nothing else in draft 1
changes.

## What to do

1. Read draft 1, the trending tools doc, and the structure doc.
2. Find the Trending AI Tools placeholder in draft 1. Replace it with the 4
   bullets from the trending tools doc, taken as-is and in the same order:
   `{emoji} **{Tool name}** — {description}`, one per line. Do not carry over
   the trending tools doc's References section — the draft only needs the
   four bullets, no links.
3. Find the Movie poster quiz placeholder in draft 1. Replace it with both
   images from `data/07_quiz_images/<date>/`, each clearly labeled which is
   which:
   - the original poster, labeled "Original"
   - the AI-generated poster, labeled "AI-generated"
   This is a working draft, not the reader-facing reveal — label them
   plainly so whoever reviews the draft can tell them apart. A later step
   owns any suspense/reveal mechanism for the published version.
4. Leave everything else in draft 1 untouched — intro, featured stories, the
   everything-else section, and the still-empty Rating/Footer placeholders
   (those stay empty for a later step).
5. Save the result to `data/10_draft2/` as `<date>_newsletter-draft-2.md`.

Stop after saving — do not auto-run step 11.
