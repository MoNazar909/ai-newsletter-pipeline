# Informed Minds AI Newsletter Pipeline

This project runs the weekly newsletter pipeline in 12 manual steps. Nothing runs
automatically — you trigger each step yourself by typing its slash command in
Claude Code (or asking Claude in Cowork to run it). Run them in order; each step
reads the previous step's output from `data/` and writes its own output back to
`data/`, so nothing has to be copy-pasted between steps.

## How this works

- Every step is a command file in `.claude/commands/`. Type `/step1_screenshots`,
  `/step2_research`, etc. (or just ask "run step 3") and Claude follows
  that file's instructions.
- Every step's ONLY job is: find the right input file(s) in `data/`, do the work,
  save the output to the right `data/` subfolder with a clear filename. Steps never
  guess where files are — see the folder map below.
- Files are dated. Use format `YYYY-MM-DD_<name>.md` (e.g. `2026-07-25_research.md`)
  so "latest file in this folder" is always unambiguous (sort by filename or mtime).
- If a step's output already exists for today, Claude should ask before overwriting.

## Folder map

| Folder | Contains |
|---|---|
| `data/01_screenshots/` | That run's filtered article list from ainewstrend.com (title/date/source/description per story, date-filtered by step 1) — name kept for continuity, no longer literal screenshots |
| `data/02_research/` | Step 2's research document (produced by running the reusable research prompt directly) |
| `data/03_x_posts/` | Step 3's doc: top-viewed X posts (official, CEO, individual) for that date's top 3 stories |
| `data/04_claude_research/` | Claude's research doc (adds Details + Why It Matters to top 3 stories) |
| `data/05_draft1/` | `newsletter draft 1` — first full newsletter draft |
| `data/06_guide/` | Per-date subfolder you drop the guide `.md`, its image, and its URL `.txt` into before running step 6; step 6 then writes `<date>_guide-copy.md` (the Guide slot's headline + body) and `<date>_guide-image.{ext}` (a standard-named copy of the image) here too |
| `data/07_youtube_video/` | Per-date subfolder you drop the video's URL into (one file, any name) before running step 7; step 7 fetches the real title and transcript from YouTube itself, writes `<date>_watch-copy.md` (headline + body) here as a record, and inserts the finished slot into draft 1 directly — no hosting step needed, the video URL doubles as the "image" |
| `data/08_trending_tools/` | Step 8's doc: 4 trending AI tools with one-line descriptions, plus a reference link per tool |
| `data/09_quiz_images/` | Step 9's two images per date: the original movie poster and its AI-generated version — not a newsletter draft |
| `data/10_article_images/` | Step 10's 3 generated images, one per featured story, plus a manifest mapping image to story — not folded into any draft yet |
| `data/11_image_urls/` | Step 11's docs: quiz images and article images uploaded to Cloudinary (whichever exist for that date), one URL-mapping file per source — not folded into any draft yet |
| `data/12_draft2/` | `newsletter draft 2` — draft 1 with the trending tools bullets and quiz images folded into their placeholders |
| `NEWSLETTER-VOICE.md` | The newsletter's voice: word choice, sentence shape, rhythm, how a reader is held, honesty. Silent on sections and lengths. A single unversioned file — steps 5, 6 and 7 read this and nothing else for voice |
| `data/reference/` | Standing reference docs: `newsletter-structure-v<N>.md` (sections, lengths, and every fixed label string), versioned — step 5 reads the highest `-v*` file, earlier ones are history. Also holds `newsletter-lines-to-avoid.md`, unversioned — a running log of specific lines the user has flagged as not working in past drafts, which step 5 reads and appends to each run |
| `archive/writing-system/` | The superseded `informed-minds-ai-writing-system-v*.md` files, kept as history only. **No step reads anything here** — voice comes from `NEWSLETTER-VOICE.md` |
| `data/quiz_source_images/` | Original movie poster images you drop in for the real-vs-AI quiz — newest file is consumed and deleted by step 9 once you confirm its AI version |
| `data/guide_pdfs/` | Guide PDFs you drop in before running `/upload_guide_pdf` — not a pipeline step, a standalone utility that uploads the file to Cloudflare R2 and reports the public URL. Nothing is deleted after upload |
| `scripts/` | Helper scripts (Cloudinary uploads, Cloudflare R2 uploads, "find latest file" helper) |

## Pipeline steps (see `.claude/commands/` for full instructions on each)

1. **step1_screenshots** — Fetch ainewstrend.com's archive, keep only that date's articles (title/date/source/description), save to `01_screenshots/`.
2. **step2_research** — Run the reusable research prompt directly against that article list, save research doc to `02_research/`.
3. **step3_x_posts** — Run the reusable X-posts prompt against every story in the research doc (official, CEO, and top individual posts by views), ranking stories by their highest-viewed post, save to `03_x_posts/`.
4. **step4_claude_research** — Follow step 3's story order for the whole document; read the step 2 sources for the first 3 and add Details + Why It Matters to those; every other story keeps its summary. All stories keep step 2's source links. Save to `04_claude_research/`.
5. **step5_newsletter_draft1** — Turn the research doc into a newsletter using `NEWSLETTER-VOICE.md` and the structure reference doc, save to `05_draft1/`. Now only 3 stories get a dedicated featured block; a Guide slot (after Story 1) and a Watch slot (after Story 2) are left as fixed-eyebrow placeholders for steps 6 and 7 to fill later.
6. **step6_guide** — Write the Guide slot's headline + body from that date's dropped-in guide material (`.md` + image + URL `.txt` in `06_guide/<date>/`), using the same `NEWSLETTER-VOICE.md` as step 5, then edit draft 1 in place to insert it (both the featured block and its "On today's mind" line) — the image field stays `PLACEHOLDER` until later. Also saves a plain-text copy and a standard-named image copy to `06_guide/<date>/` as a record. Does not upload anything.
7. **step7_youtube_video** — From just a dropped-in video URL (`07_youtube_video/<date>/`), fetch the real title and transcript from YouTube itself (via the `youtube-transcript` MCP), write the Watch slot's body from that transcript, then edit draft 1 in place to insert the whole slot — headline, video URL (doubling as the "image," no hosting needed), and body — plus its "On today's mind" line. Saves a plain-text copy to `07_youtube_video/<date>/` as a record. Fully self-contained; nothing downstream needs to touch this slot.
8. **step8_trending_tools** — Pull up to 4 named AI tools from step 1's article list (backfilling from the previous run if short), with an official reference link each, save to `08_trending_tools/`.
9. **step9_quiz_images** — Generate the AI version of that date's movie-poster source image, save both it and the original to `09_quiz_images/<date>/`; asks you to verify the AI image and only then deletes the source from `data/quiz_source_images/`. Does not touch any draft.
10. **step10_article_images** — Generate one editorial-illustration image per featured story (top 3 from step 4's doc), save to `10_article_images/<date>/` alongside a manifest. Stands alone — not folded into any draft yet.
11. **step11_image_hosting** — Upload whichever of step 9's quiz images, step 10's article images, and step 6's guide image exist for that date to Cloudinary via `scripts/cloudinary_upload.py` (asks before continuing if only some sources are available), save a URL-mapping doc per source to `11_image_urls/`. Stands alone — not folded into any draft yet.
12. **step12_newsletter_draft2** — Fold step 8's trending tools bullets and step 11's article image URLs into draft 1's placeholders; if step 6 has already inserted the Guide slot's text into draft 1, also fill in its image field from step 11's guide image URL. Save to `12_draft2/`. Never touches the Watch slot — step 7 completes that slot fully on its own, nothing left to fold in.

## Setup required before this works end to end

See `config.md` for the list of credentials, model choices, and reference docs
you still need to fill in. Steps that need something you haven't provided yet
will stop and ask rather than guessing.
