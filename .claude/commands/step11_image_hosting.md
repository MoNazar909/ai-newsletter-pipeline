---
description: Upload the quiz images, article images and guide image to Cloudinary and record their hosted URLs
argument-hint: [date]
---

# Step 11 — Image hosting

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

## Why this step exists

A local image file path can't go in an HTML email — email clients need a
real public URL, and hardcoding image data inline would blow past the size
limits downstream steps run into. This step uploads three independent image
sources to Cloudinary and records the permanent URL Cloudinary hands back
for each one, so a later step can drop `<img src="{url}">` into the
newsletter's HTML instead of embedding the image itself.

## Inputs

- **Quiz images** — `data/09_quiz_images/<date>/`: `<date>_original.png` and
  `<date>_ai-generated.png`.
- **Article images and manifest** — `data/10_article_images/<date>/`: the 3
  `<date>_story-N.png` files and `<date>_manifest.md` (story title per
  image).
- **Guide image** — `data/06_guide/<date>/`: the single
  `<date>_guide-image.{ext}` file step 6 saves there (any of
  png/jpg/jpeg/webp).
- **Cloudinary credentials**: `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`,
  `CLOUDINARY_API_SECRET` environment variables — see `config.md`. Stop and
  ask if any are unset.

## What this step does

Uploads whichever of the three image sources exist for `<date>` and writes
one markdown file per source that was uploaded. It does not touch any
newsletter draft and does not insert the URLs anywhere — it stands alone
until a later step is told to use them.

## What to do

1. **Check availability before uploading anything.** For `<date>`, check all
   three sources independently: `data/09_quiz_images/<date>/` (both files),
   `data/10_article_images/<date>/` (manifest + all 3 images), and
   `data/06_guide/<date>/<date>_guide-image.{ext}`.
   - **None present:** stop and tell the user none of the three image
     sources has anything for this date — nothing to do. Don't proceed.
   - **All present:** proceed with all three in the steps below.
   - **Some but not all present:** pause and tell the user plainly which
     are missing and which are available, e.g. "Only the article images
     are available for `<date>` — no quiz images and no guide image found.
     Want me to continue with just those?"
     - **Yes:** proceed with only the available sources; skip the rest
       entirely (no upload attempt, no output file for them).
     - **No:** stop here. Don't upload anything. Tell the user to add the
       missing images (run the step that produces them) and re-run this
       step afterward.
2. **For the quiz images** (if proceeding with them): upload each with
   ```
   python scripts/cloudinary_upload.py data/09_quiz_images/<date>/<date>_original.png --public-id newsletter_<date>_quiz-original
   python scripts/cloudinary_upload.py data/09_quiz_images/<date>/<date>_ai-generated.png --public-id newsletter_<date>_quiz-ai-generated
   ```
3. **For the article images** (if proceeding with them): read step 10's
   manifest for each story's title in image order (1–3), then upload each
   with
   ```
   python scripts/cloudinary_upload.py data/10_article_images/<date>/<date>_story-N.png --public-id newsletter_<date>_story-N
   ```
4. **For the guide image** (if proceeding with it): upload it with
   ```
   python scripts/cloudinary_upload.py data/06_guide/<date>/<date>_guide-image.{ext} --public-id newsletter_<date>_guide
   ```
   Each call prints the image's `secure_url` on success. Reusing the same
   `--public-id` on a re-run overwrites that image on Cloudinary rather than
   accumulating duplicates, so re-running this step for the same date is
   safe.
   - If any call fails (bad credentials, network error, non-2xx response),
     stop and show the user the actual error — don't retry silently more
     than once, and don't invent a URL.
5. Create the folder `data/11_image_urls/<date>/` if it doesn't already
   exist.
   - If quiz images were uploaded, save `<date>_quiz-image-urls.md`:
     ```
     # Quiz Image URLs — <date>

     - Original — {secure_url}
     - AI-generated — {secure_url}
     ```
   - If article images were uploaded, save `<date>_article-image-urls.md`:
     ```
     # Article Image URLs — <date>

     1. {Story 1 title} — {secure_url for story 1}
     2. {Story 2 title} — {secure_url for story 2}
     3. {Story 3 title} — {secure_url for story 3}
     ```
   - If the guide image was uploaded, save `<date>_guide-image-url.md`:
     ```
     # Guide Image URL — <date>

     - {secure_url}
     ```
6. Report in your chat reply, not the file(s): every URL uploaded this run,
   so the user can spot check them in a browser before they're used
   anywhere.

Stop after saving — do not auto-run step 12, and do not attempt to insert
these URLs into any draft or HTML yourself.
