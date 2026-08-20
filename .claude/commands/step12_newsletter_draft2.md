---
description: Fold the trending tools bullets and article/guide image URLs into draft 1 to produce draft 2
argument-hint: [date]
---

# Step 12 — Newsletter draft 2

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
- **Trending tools doc**: `data/08_trending_tools/<date>/<date>_trending-tools.md`.
  Stop and tell the user if it doesn't exist.
- **Article image URLs**: `data/11_image_urls/<date>/<date>_article-image-urls.md`.
  If it doesn't exist, pause and ask the user how to proceed (e.g. run step 11
  first, or continue leaving the featured stories' Image URL fields as
  `PLACEHOLDER`) rather than assuming — don't stop silently and don't guess a
  URL.
- **Guide image URL** (optional): `data/11_image_urls/<date>/<date>_guide-image-url.md`.
  Only relevant if step 6 has already inserted the Guide slot's headline and
  body into draft 1 — if it hasn't (draft 1's Guide slot is still the bare
  `GUIDE` / `PLACEHOLDER` pair), there's nothing for this step to do there,
  regardless of whether this doc exists. If step 6 has run but this doc
  hasn't been produced yet, leave the Guide slot's image field as
  `PLACEHOLDER` rather than waiting on it.
- **Structure guide**: the **highest-versioned** file matching
  `data/reference/newsletter-structure-v*.md` (compare version numbers
  numerically, not alphabetically; earlier versions are history) — read it to
  confirm exactly where the Trending AI Tools section sits and what its empty
  placeholder looks like in draft 1.

## What this step does

Draft 1 already has the full shape of the issue, including a "Trending AI
Tools" section heading holding an empty placeholder and each featured
story's Image URL field set to `PLACEHOLDER`, since step 5 runs before any
of that content exists. This step fills both, plus the Guide slot's image
field if step 6 has already inserted that slot's text content. Nothing else
in draft 1 changes.

## What to do

1. Read draft 1, the trending tools doc, the article image URLs doc, the
   structure doc, and — if it exists — the guide image URL doc.
2. Find the Trending AI Tools placeholder in draft 1. Replace it with the 4
   bullets from the trending tools doc, in the same order, combining each
   bullet with its matching link from the References section so the tool
   name itself is the hyperlink:
   `{emoji} **[{Tool name}]({url})** — {description}`, one per line. Match
   tool names between the bullets and the References section exactly (they
   use the same names) before writing the link in.
3. For each of the 3 featured stories, match it to its entry in the article
   image URLs doc by position (both lists follow step 4's story order,
   1–3) and, as a sanity check, by title. If a title doesn't match its
   position, STOP and ask the user rather than guessing which image belongs
   to which story. Replace that story's `PLACEHOLDER` Image URL with the
   matched `secure_url`.
4. **Check the Guide slot's current state in draft 1.** If it's still the
   bare `GUIDE` / `PLACEHOLDER` pair, step 6 hasn't run for this date yet —
   leave it exactly as is, and note that in your chat reply. If it already
   has a headline and body (step 6 has run), and its image field is still
   `PLACEHOLDER`, and the guide image URL doc exists, replace that one
   `PLACEHOLDER` with the matched `secure_url`. If the guide image URL doc
   doesn't exist yet, leave that field as `PLACEHOLDER` and note it in your
   chat reply rather than waiting on it.
5. Leave everything else in draft 1 untouched — intro, the story text itself,
   the Watch slot, and the everything-else section.
6. Save the result to `data/12_draft2/` as `<date>_newsletter-draft-2.md`.

Stop after saving — draft 2 is the last step in the pipeline.
