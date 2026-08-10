---
description: Fold the trending tools bullets and article image URLs into draft 1 to produce draft 2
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
- **Article image URLs**: `data/09_image_urls/<date>/<date>_article-image-urls.md`.
  If it doesn't exist, pause and ask the user how to proceed (e.g. run step 9
  first, or continue leaving the featured stories' Image URL fields as
  `PLACEHOLDER`) rather than assuming — don't stop silently and don't guess a
  URL.
- **Structure guide**: the **highest-versioned** file matching
  `data/reference/newsletter-structure-v*.md` (compare version numbers
  numerically, not alphabetically; earlier versions are history) — read it to
  confirm exactly where the Trending AI Tools section sits and what its empty
  placeholder looks like in draft 1.

## What this step does

Draft 1 already has the full shape of the issue, including a "Trending AI
Tools" section heading holding an empty placeholder — the structure doc marks
it as filled by a later step — and each featured story's Image URL field set
to `PLACEHOLDER`, since step 5 runs before article images exist. This step
fills both. Nothing else in draft 1 changes.

## What to do

1. Read draft 1, the trending tools doc, the article image URLs doc, and the
   structure doc.
2. Find the Trending AI Tools placeholder in draft 1. Replace it with the 4
   bullets from the trending tools doc, in the same order, combining each
   bullet with its matching link from the References section so the tool
   name itself is the hyperlink:
   `{emoji} **[{Tool name}]({url})** — {description}`, one per line. Match
   tool names between the bullets and the References section exactly (they
   use the same names) before writing the link in.
3. For each of the 4 featured stories, match it to its entry in the article
   image URLs doc by position (both lists follow step 4's story order,
   1–4) and, as a sanity check, by title. If a title doesn't match its
   position, STOP and ask the user rather than guessing which image belongs
   to which story. Replace that story's `PLACEHOLDER` Image URL with the
   matched `secure_url`.
4. Leave everything else in draft 1 untouched — intro, the story text itself,
   and the everything-else section.
5. Save the result to `data/10_draft2/` as `<date>_newsletter-draft-2.md`.

Stop after saving — draft 2 is the last step in the pipeline.
