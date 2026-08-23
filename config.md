# Pipeline Config — fill this in before running

Nothing here is invented. Every step reads whichever of these values it needs
and stops to ask you if the value is still a placeholder.

## Accounts / API keys

- **Image generation MCP/API**: Google **Gemini 2.5 Flash Image** ("nano
  banana") — chosen 2026-07-30 for its per-image cost (~$0.04) and its
  reliability at following "keep this exact text, subtly edit the rest"
  instructions, which matters for movie posters with titles/credits.
  - **API key**: Google AI Studio, project 292428565629. Stored as
    `GEMINI_API_KEY` in `.env` (gitignored) and as a Windows user environment
    variable of the same name — `.mcp.json` references it via
    `${GEMINI_API_KEY}` rather than a hardcoded value, the same pattern
    Cloudinary's credentials use below. If it's ever rotated, update both
    places.
  - **MCP connection: set up** via the `nano-banana` MCP server, configured
    with the API key above. Used by two steps:
    - **Step 9** (image editing) — edits the movie-poster source image.
      Requirement to remember: edit the image only, must leave any text on
      the poster untouched. Alteration level is moderate-to-significant
      (level 3–4 of 5, chosen 2026-07-30 after comparing test levels) —
      noticeable background/environment and color-grading changes, plus
      added cape/armor/costume detail — but the main figure's pose, body
      orientation, and gaze must stay identical to the source; changing
      those reads as obviously AI-generated. See
      `.claude/commands/step9_quiz_images.md` for the exact locked prompt.
    - **Step 10** (image generation) — generates a new editorial-illustration
      image per featured story, no source image. See
      `.claude/commands/step10_article_images.md` for the locked house style.
      Also skips regenerating any story that already has an image file for
      that date.
- **Cloudinary account** (image hosting): **configured** (cloud name
  `mt2t9ke2`, free plan). Credentials verified 2026-08-05 against the
  `/usage` endpoint.
  - Chosen 2026-08-05 for step 11's image hosting after checking Beehiiv's own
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
  - Used by `scripts/cloudinary_upload.py` in step 11. Auth is plain HTTP
    Basic (`api_key:api_secret`) directly on the upload endpoint — no
    signature needed. Docs:
    https://cloudinary.com/documentation/image_upload_api_reference
- **Cloudflare R2** (guide PDF hosting): **configured** (bucket
  `guides-pdfs`, S3-compatible API). Not yet wired into any pipeline step —
  currently only used by the standalone `/upload_guide_pdf` command.
  - **Env vars**: `R2_ENDPOINT_URL`, `R2_ACCESS_KEY_ID`,
    `R2_SECRET_ACCESS_KEY`, `R2_BUCKET` — stored in `.env` at the repo root
    (gitignored, not committed). If rotated, update `.env` directly.
  - Used by `scripts/cloudflare_r2_upload.py`. Uploads go to key
    `guides/<filename>.pdf` and become public at
    `https://files.informedmindsai.com/guides/<filename>.pdf`.
- **Kie.ai** (image generation for guides): **configured** — chosen 2026-08-22,
  using the `gpt-image-2-text-to-image` model. Guides default to no images at
  all (see `guides/CLAUDE.md`) — this is a last-resort fallback, not the norm.
  - **Env var**: `KIE_API_KEY` — stored in `.env` at the repo root (gitignored,
    not committed). If rotated, update `.env` directly. Get a new value from
    https://kie.ai/api-key if needed.
  - Used by `scripts/kie_image_generate.py` via the `/generate_image` command.
    Submits a generation task, polls until it completes, downloads the result
    to a local path. Supports `aspect_ratio` and `resolution` (1K/2K/4K)
    parameters — see the command file for how those get chosen per slide.
- **YouTube transcript MCP**: `youtube-transcript` server, running the
  `@kimtaeyoon83/mcp-server-youtube-transcript` package locally via `npx`
  (see `.mcp.json`) — chosen 2026-08-10 over the hosted
  `youtube-transcript.ai/mcp` alternative so video URLs go straight to
  YouTube rather than through an unvetted third-party service. No API key;
  `npx -y` fetches the package on first use.
  - **MCP connection: set up** via `.mcp.json`.
  - Used by **step 7** (Watch slot) to fetch a video's transcript from its
    URL, which the step then writes the Watch slot's body paragraph from.
    Requires a Claude Code restart after being added to `.mcp.json` before
    its tools are available in a session — if step 7 can't find a
    `mcp__youtube-transcript__*` tool, that's most likely why.

## Reference documents (drop these files into `data/reference/`)

- `informed-minds-ai-writing-system-v<N>.md` — the voice, and the writer.
  **Provided (currently v3).** From v3 on it is deliberately medium-agnostic —
  it governs how Informed Minds sounds in any format (newsletter, X posts,
  anything else) and contains nothing specific to the newsletter. It is
  deliberately lean: a stance and five traits, meant to be internalised rather
  than consulted as a rulebook.
- `newsletter-structure-v<N>.md` — a spec: sections, what goes in each slot,
  length per section, link and sourcing mechanics, and the exact text of every
  fixed newsletter label. **Provided (currently v3).** It never says how the
  issue should sound, and its examples are slot skeletons rather than prose —
  the voice guide leads, this file only tells it which slots to fill.

Both are versioned the same way: step 5 always reads the highest-numbered
`-v*` file of each and treats earlier ones as history. To update either one,
drop in a new file with the next version number — don't edit an old one in
place.

## Source material

- `data/quiz_source_images/` — drop the original movie poster(s) to use for the
  real-vs-AI quiz here. Whichever file is newest in this folder is what step 9
  will use, unless you tell it otherwise. Step 9 deletes the file from here once
  you confirm you're happy with its AI-generated version.

## Defaults

- Screenshot source: `ainewstrend.com`
- Number of top stories that get Details + Why It Matters: 3
- MCQ quiz: 3 options, business/practical-use framing (not technical), only after
  stories about a new tool or new feature
- Trigger: manual only, no schedule. You run each step command when you're ready.
