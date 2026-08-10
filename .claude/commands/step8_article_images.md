---
description: Generate a dramatic editorial-illustration image for each of the 4 featured stories
argument-hint: [date]
---

# Step 8 — Article images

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

- **Step 4's Claude research doc**: `data/04_claude_research/<date>/<date>_claude-research.md`.
  The first 4 stories in this document are the featured stories — this is
  where each image's subject comes from (title, Summary, Details, Why It
  Matters). Stop and tell the user if it doesn't exist.
- **Image-generation tool**: whichever MCP is configured for this (see
  `config.md`) — stop and ask if none is configured yet. Use its
  text-to-image (generate, not edit) function — there is no source photo per
  story, each image is created from scratch.

## What this step does

This step only produces 4 image files plus a manifest noting which story
each belongs to. It does not touch any newsletter draft and does not insert
anything anywhere — it stands alone until a later step is told to fold its
output in.

## House style — set 2026-08-05 from a competitor newsletter's reference images

Two different kinds of instruction below. Keep that distinction:

**Fixed — hold for every image:**

- Cinematic, moody digital-illustration style — photorealistic rendering of
  any people or objects depicted, but the overall image should read as a
  stylized illustration, not a real photograph passed off as one.
- **If the story centers on specific named people** (executives, officials,
  etc.), depict them as recognizable, photorealistic-style illustrated
  portraits engaged in the story's central action (facing off, inspecting,
  presenting, discussing). **If it doesn't**, use humanoid robot figures or
  symbolic objects as stand-ins instead — never invent a generic "AI person"
  to represent an org.
- Any company involved should be represented by its actual logo mark, glowing
  or embossed into the scene (worn on a chest plate, floating as a sigil,
  etc.) — never spell the company's name out as text.
- **No legible text, words, letters, or numbers anywhere in the image** —
  image models render text badly; avoid needing any.
- One clear focal action depicting the story's central tension or event, 1–3
  figures, centered composition, generous negative space top and bottom so
  it sits well in a newsletter layout.
- 4:3 landscape aspect ratio.
- Tasteful editorial illustration: no violence, no nudity/sexualization.

**Flexible — a default, not a lock.** The competitor reference leaned on a
deep purple/blue neon glow, near-black background, high-contrast dramatic
lighting. Treat that as the fallback look when a story has no clearer visual
identity of its own, not a palette every image must share — pick the mood,
color and lighting that actually fits each story (e.g. warm gold for an
optimistic launch, cold clinical white for a regulatory story, red-orange for
a conflict/lawsuit story) and use your judgement freely here.

## What to do

1. Read step 4's Claude research doc. Take the **first 4 stories** — these
   are always the featured ones, in order.
2. For each of the 4, read its Title, Summary, Details and Why It Matters,
   and identify: the core action or tension of the story, the specific named
   people central to it (if any), and the companies/products involved.
3. Write a scene description for that story — what's happening, who/what is
   in frame — and combine it with the house style above into one prompt.
   Run it through the configured image-generation tool's generate (not edit)
   function.
   - If the tool returns no image (silent failure) or declines — most likely
     the model refusing to render a specific real person's likeness — retry
     once. If it still fails, fall back to a version of the same prompt with
     that person replaced by their company's logo/a symbolic stand-in
     instead of a likeness, and note the fallback in your chat reply.
4. Create the folder `data/08_article_images/<date>/` if it doesn't already
   exist. Save each image as `<date>_story-N.png` (N = 1–4, matching the
   story's position in step 4's doc).
5. Save a manifest alongside them as `<date>_manifest.md`:

   ```
   # Article Images — <date>

   1. {Story 1 title} — <date>_story-1.png
   2. {Story 2 title} — <date>_story-2.png
   3. {Story 3 title} — <date>_story-3.png
   4. {Story 4 title} — <date>_story-4.png
   ```

6. Show the user all 4 images and ask whether they're happy with them before
   stopping. If not, ask how they'd like to proceed (regenerate one, adjust
   the scene description) rather than assuming a fix.

Stop after this — do not auto-run step 9, and do not attempt to insert these
images into any draft yourself.
