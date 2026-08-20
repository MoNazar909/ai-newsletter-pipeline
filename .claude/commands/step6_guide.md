---
description: Write the Guide slot's newsletter copy and insert it into draft 1
argument-hint: [date]
---

# Step 6 — Guide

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
  the user if it doesn't exist — this step edits that file, so step 5 has to
  have run first.
- **Guide source folder**: `data/06_guide/<date>/`. Before this step runs,
  the user drops in three files, no fixed naming convention — find them by
  type, not by exact filename:
  - **one `.md` file** — the full guide's content. This is the source
    material, not a draft to lightly trim.
  - **one image file** (png/jpg/jpeg/webp) — the picture to use for this
    slot in the newsletter.
  - **one `.txt` file** — contains the URL the headline should link to,
    nothing else.
  Other files may be present too (e.g. a PDF version of the same guide) —
  ignore anything that isn't one of the three types above. If any of the
  three is missing, or there's more than one candidate for a given type,
  stop and tell the user exactly what's wrong rather than guessing which
  file is meant.
- **Voice guide**: the **highest-versioned** file matching
  `data/reference/informed-minds-ai-writing-system-v*.md` — same file, same
  resolution rule step 5 uses. Compare version numbers numerically; earlier
  versions are history, never read one.
- **Structure guide**: the **highest-versioned** file matching
  `data/reference/newsletter-structure-v*.md` — read the "Guide slot"
  section for the exact shape this step produces. Stop and ask if no
  versioned file of either kind exists.

## What this step does

Writes the Guide slot's copy, then edits draft 1 in place: replaces the bare
`GUIDE` / `PLACEHOLDER` slot the structure guide's "Guide slot" section
describes with the real eyebrow, headline, image placeholder, and body, and
updates the Guide's line in the "On today's mind" preview to match. Draft 1
is the file that ends up changed — this step doesn't produce a separate
newsletter-facing file of its own. It also saves a plain copy of the guide
copy and a standard-named copy of the image to `data/06_guide/<date>/`, as a
record and for the image-hosting step to find — but those are secondary; the
edit to draft 1 is the point.

The image itself isn't hosted yet at this point in the pipeline (that's a
later step), so the image field stays `PLACEHOLDER` even after this step
edits draft 1 — only the image-hosting and draft-2 steps can turn that into
a real URL.

## The source is raw material, not a draft

The dropped-in `.md` is a complete, standalone piece — a full guide, meant to
stand on its own outside the newsletter. It is not a rough draft of the
Guide slot's copy, and lightly trimming it is not the job. Its facts and
substance are yours to draw on; its sentences are not.

The test: if the body paragraph you write could be pasted back into the
source guide without anyone noticing, you edited when you should have
written. Everything in the paragraph still has to be true to the source —
no invented figures, no claims the source doesn't support — but the voice,
the sentence shapes, and the selection of what to say are the voice guide's,
built fresh for this slot.

## What to do

1. Read draft 1, the three guide-source input files, the voice guide, and
   the structure guide's "Guide slot" section.
2. Check draft 1's current Guide slot. If it's still the bare
   `GUIDE` / `PLACEHOLDER` pair, this is a first run for this date — continue.
   If it already has a headline and body there, this step has already run
   for this date. Stop and ask the user whether to overwrite the existing
   guide section before doing anything else — don't silently redo it.
3. Identify the single most useful, concrete takeaway in the guide — the
   one thing a reader would most want to walk away with, the thing the
   ~50–70 word body has room to actually deliver instead of gesturing at
   everything the full guide covers. Most of the source will not make it
   in, and that's correct — see the voice guide's own "choose fewer things"
   principle.
4. Write the headline: 7–12 words, sentence case, present tense, describing
   the takeaway directly — a concrete outcome or benefit, never a
   description of the slot ("Cut onboarding time in half with Loom and
   ChatGPT," not "A guide for faster onboarding"). Draw on the source
   guide's own title for material, but write an original headline in the
   newsletter's style rather than reusing it as-is. Hyperlink it to the URL
   from the `.txt` file.
5. Write the body: one unlabeled paragraph, ~50–70 words, carrying that one
   takeaway, grounded in what the source actually says. No bold sub-label —
   this slot doesn't get `The brief:` / `The details:` / `Why it matters:`.
   It should read as a complete, useful thought on its own, not a teaser
   that only makes sense once you've read the full guide.
6. In draft 1, replace the `GUIDE` / `PLACEHOLDER` pair with:

   ```
   GUIDE

   [{Headline}]({url from the .txt file})

   PLACEHOLDER

   {~50–70 word body paragraph}
   ```

7. In draft 1's "On today's mind" list, find the Guide's line — the
   `PLACEHOLDER` bullet immediately after Story 1's headline bullet — and
   replace it with the headline text, verbatim, unlinked (matching how a
   story's headline is reused there per the structure guide).
8. Save draft 1 back to `data/05_draft1/<date>_newsletter-draft-1.md`,
   overwriting it. Leave every other part of draft 1 exactly as it was.
9. Copy the image file to `<date>_guide-image.{ext}` (matching the
   original's extension) in `data/06_guide/<date>/`, leaving the original
   file as the user dropped it in.
10. Save a plain-text record of the headline and body to
    `data/06_guide/<date>/<date>_guide-copy.md` — useful if draft 1 ever
    needs to be regenerated from scratch and this guide section reapplied.
11. Show the user the headline and body in your chat reply and ask whether
    they're happy with it before stopping. If not, ask how they'd like to
    proceed (different takeaway, different headline angle) rather than
    assuming a fix.

Stop after this — do not auto-run step 7, and do not touch draft 2 or
attempt to insert the image URL yourself. That still depends on the image
being hosted first, which is a later step's job.
