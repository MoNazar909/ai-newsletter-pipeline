# Pipeline Config — fill this in before running

Nothing here is invented. Every step reads whichever of these values it needs
and stops to ask you if the value is still a placeholder.

## Accounts / API keys

- **Image generation MCP/API**: Google **Gemini 2.5 Flash Image** ("nano
  banana") — chosen 2026-07-30 for its per-image cost (~$0.04) and its
  reliability at following "keep this exact text, subtly edit the rest"
  instructions, which matters for movie posters with titles/credits.
  - **API key**: `***REMOVED-GEMINI-API-KEY***`
    (Google AI Studio, project 292428565629)
  - **MCP connection: set up** via the `nano-banana` MCP server, configured
    with the API key above. Used by two steps:
    - **Step 7** (image editing) — edits the movie-poster source image.
      Requirement to remember: edit the image only, must leave any text on
      the poster untouched. Alteration level is moderate-to-significant
      (level 3–4 of 5, chosen 2026-07-30 after comparing test levels) —
      noticeable background/environment and color-grading changes, plus
      added cape/armor/costume detail — but the main figure's pose, body
      orientation, and gaze must stay identical to the source; changing
      those reads as obviously AI-generated. See
      `.claude/commands/step7_quiz_images.md` for the exact locked prompt.
    - **Step 8** (image generation) — generates a new editorial-illustration
      image per featured story, no source image. See
      `.claude/commands/step8_article_images.md` for the locked house style.
- **Cloudinary account** (image hosting): **configured** (cloud name
  `mt2t9ke2`, free plan). Credentials verified 2026-08-05 against the
  `/usage` endpoint.
  - Chosen 2026-08-05 for step 9's image hosting after checking Beehiiv's own
    API (no image-upload endpoint exists — confirmed against
    developers.beehiiv.com, post content only accepts an already-hosted
    `imageUrl`) and comparing Imgur/ImgBB (both consumer-grade, ToS
    ambiguity or reliability concerns for a recurring business email). Free
    tier (25 credits/month) comfortably covers 4 images/week.
  - **Env vars**: `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`,
    `CLOUDINARY_API_SECRET` — stored in `.env` at the repo root (gitignored,
    not committed) and auto-loaded by the scripts that need them, rather
    than pasted here in plaintext. If they're ever rotated, update `.env`
    directly. Get new values from the Cloudinary dashboard (Settings → API
    Keys) if needed.
  - Used by `scripts/cloudinary_upload.py` in step 9. Auth is plain HTTP
    Basic (`api_key:api_secret`) directly on the upload endpoint — no
    signature needed. Docs:
    https://cloudinary.com/documentation/image_upload_api_reference
- **Beehiiv API key + Publication ID**: `<NOT SET>`
  - Used in step 11. Get key from Beehiiv Settings → Integrations → API.
  - Docs: https://developers.beehiiv.com

## Reference documents (drop these files into `data/reference/`)

- `informed-minds-ai-writing-system-v<N>.md` — voice/tone guide. **Provided (currently v2-3).**
  Versioned: step 5 always reads the highest-numbered `-v*` file and treats
  earlier ones as history. To update the voice guide, drop in a new file with
  the next version number — don't edit an old one in place.
- `newsletter-structure.md` — sections, what goes in each, length per section. **Not yet provided.**

## Source material

- `data/quiz_source_images/` — drop the original movie poster(s) to use for the
  real-vs-AI quiz here. Whichever file is newest in this folder is what step 7
  will use, unless you tell it otherwise. Step 7 deletes the file from here once
  you confirm you're happy with its AI-generated version.

## Newsletter appearance / Beehiiv formatting

- Notes on exactly how the newsletter should look once posted (fonts, header images,
  block styles, etc. that aren't captured by the structure doc): `<NOT SET — describe here>`

## Defaults

- Screenshot source: `ainewstrend.com`
- Number of top stories that get Details + Why It Matters: 4
- MCQ quiz: 3 options, business/practical-use framing (not technical), only after
  stories about a new tool or new feature
- Trigger: manual only, no schedule. You run each step command when you're ready.
