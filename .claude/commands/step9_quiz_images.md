---
description: Generate the AI version of that date's movie-poster quiz image, alongside the original
argument-hint: [date]
---

# Step 9 — Quiz images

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

- **Source image**: the newest file in `data/quiz_source_images/` — an original
  movie poster. Stop and ask the user to drop one in if the folder is empty.
- **Image-generation tool**: whichever MCP is configured for this (see
  `config.md`) — stop and ask if none is configured yet.

## What this step does

This step only produces two image files. It does not touch any newsletter
draft, does not write quiz text or an answer, and does not insert anything
anywhere — a later step owns folding the quiz into the newsletter.

## What to do

1. Take the source image and run it through the configured image-generation
   tool using this exact prompt (substitute `{title}` with the poster's
   actual title text, verbatim as it appears on the poster) — this alteration
   level was chosen by the user on 2026-07-30 by comparing 5 test levels and
   picking the level 3–4 range, then refined again the same day after a test
   run turned the main figure to face forward, which read as obviously
   AI-generated. Don't soften/intensify the level or reintroduce pose changes
   without the user asking again:

   > Make moderate-to-significant visual changes to this movie poster's
   > imagery only: substantially alter the background environment (e.g.
   > weather, smoke, fire, lighting effects, sky, environmental elements) and
   > shift the color grading and overall mood noticeably — the background
   > must look clearly different from the original, not just recolored. You
   > may also add or adjust details on the main figure's cape, armor, or
   > costume (e.g. cape shape, trim, battle damage, accessories). Do NOT
   > change the main figure's pose, body orientation, head direction, or
   > gaze — keep the figure facing and posed exactly as in the original;
   > changing the figure's stance or orientation reads as obviously
   > AI-generated and is not allowed. Do NOT redesign the figure's identity
   > or swap in a wholly different scene. Do NOT alter, remove, blur, or
   > regenerate any text on the poster — the "{title}" title must remain
   > pixel-identical, fully legible, and unchanged.

   This is the AI version for the real-vs-AI quiz.
   - If the tool returns no image (silent failure, no error) after one retry,
     this is likely the model declining to edit a recognizable copyrighted
     character (e.g. Spider-Man, Pixar characters) rather than a transient
     issue. Delete that source file from `data/quiz_source_images/` — it will
     never generate — then try the next-newest file in the folder if one
     exists, or stop and ask the user for a new source image if the folder is
     now empty.
2. Create the folder `data/09_quiz_images/<date>/` if it doesn't already exist.
   Save the AI-generated image first, then the original — in that order — so
   that if image generation fails partway, the date folder never ends up
   holding only the original with no AI version:
   - `<date>_ai-generated.png` — the AI-produced version (save this first)
   - `<date>_original.png` — the untouched source image (save this only
     after the AI version is confirmed saved)
3. Stop and ask the user to verify the AI-generated image — show them
   `<date>_ai-generated.png` (and the original for comparison) and ask
   plainly whether they're happy with it.
   - **If yes:** delete the source file from `data/quiz_source_images/` so a
     future run doesn't pick up the same poster again. Leave the two saved
     copies in `data/09_quiz_images/<date>/` untouched.
   - **If no:** do not delete anything from `data/quiz_source_images/`. Ask
     the user how they'd like to proceed (regenerate, try a different source
     image, adjust the instruction) rather than assuming a fix.

Stop after this — do not auto-run step 10, and do not attempt to build or insert
a quiz section yourself.
