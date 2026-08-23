---
description: Generate an image using the Kie API's GPT Image 2 text-to-image model
argument-hint: [prompt]
---

# Generate image (Kie API — GPT Image 2)

Standalone utility, not a pipeline step. Informed Minds AI guides (`guides/` —
see `guides/CLAUDE.md`) default to **no images at all** — this command is a
**last resort**, used only when the user explicitly asks for an image, or a
slide/page genuinely can't make its point without showing something, AND no
real screenshot or supplied asset is available (see the "Images" section in
`guides/CLAUDE.md` for that order of preference). Don't reach for this just
because it's easy.

## What this does

Calls Kie.ai's `gpt-image-2-text-to-image` model via `scripts/kie_image_generate.py`:
submits a generation task, polls until it completes, downloads the result, and
saves it locally at the path you give it.

## Credentials

`KIE_API_KEY` — stored in `.env` at the repo root (gitignored). Stop and ask if
unset.

## Input

Argument passed to this command: $ARGUMENTS

Work out from context (and ask only if genuinely unclear):
- **prompt** (required) — the image description. Don't invent a subject if none
  was given or implied by the surrounding task.
- **aspect ratio** — one of `auto, 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 2:1, 1:2,
  3:1, 1:3, 21:9, 9:21, 5:4, 4:5`. Default `auto`. For a deck image, match whatever
  ratio actually fits the slide's image container — check its width/height in the
  `.dc.html` before choosing, don't guess.
- **resolution** — `1K`, `2K`, or `4K`. Default `1K` (decks display at 1920×1080;
  1K is plenty for a slide-sized image — only go to 2K/4K if asked for print-grade
  output).
- **output path** — where to save the image. For a guide, save inside that
  guide's working folder — `guides/all guides/<Guide Title> <date>/`, whatever
  the format — named for what it depicts (e.g. `content1-illustration.png`),
  not a generic name.

## What to do

1. Run:
   ```
   python scripts/kie_image_generate.py "<prompt>" --output <path> --aspect-ratio <ratio> --resolution <resolution>
   ```
2. The script polls automatically (up to 5 minutes) and exits non-zero on
   failure — if it fails, show the user the actual error rather than retrying
   silently more than once or falling back to a placeholder without saying so.
3. On success the script prints the saved local file path.

If this is for a `/design` canvas, reference the saved file by its bare filename
in the `.dc.html` (`<img src="filename.png">`) and pass it to `seed-canvas.mjs`
via `--image`, exactly like any other seeded image in that skill's flow — no
path prefix.

This command only produces the image file — it does not touch any deck's
`canvas.json` or artboards, and does not insert the image anywhere itself.
