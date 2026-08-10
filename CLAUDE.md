# Informed Minds AI Newsletter Pipeline

This project runs the weekly newsletter pipeline in 10 manual steps. Nothing runs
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
| `data/03_x_posts/` | Step 3's doc: top-viewed X posts (official, CEO, individual) for that date's top 4 stories |
| `data/04_claude_research/` | Claude's research doc (adds Details + Why It Matters to top 4 stories) |
| `data/05_draft1/` | `newsletter draft 1` — first full newsletter draft |
| `data/06_trending_tools/` | Step 6's doc: 4 trending AI tools with one-line descriptions, plus a reference link per tool |
| `data/07_quiz_images/` | Step 7's two images per date: the original movie poster and its AI-generated version — not a newsletter draft |
| `data/08_article_images/` | Step 8's 4 generated images, one per featured story, plus a manifest mapping image to story — not folded into any draft yet |
| `data/09_image_urls/` | Step 9's docs: quiz images and article images uploaded to Cloudinary (whichever exist for that date), one URL-mapping file per source — not folded into any draft yet |
| `data/10_draft2/` | `newsletter draft 2` — draft 1 with the trending tools bullets and quiz images folded into their placeholders |
| `data/reference/` | Standing reference docs, both versioned — step 5 reads the highest `-v*` file of each, earlier ones are history: `informed-minds-ai-writing-system-v<N>.md` (the writer: voice, copywriting craft, sentence-level rules and honesty only — medium-agnostic, and silent on sections and lengths) and `newsletter-structure-v<N>.md` (sections, lengths, and every fixed label string). Also holds `newsletter-lines-to-avoid.md`, unversioned — a running log of specific lines the user has flagged as not working in past drafts, which step 5 reads and appends to each run |
| `data/quiz_source_images/` | Original movie poster images you drop in for the real-vs-AI quiz — newest file is consumed and deleted by step 7 once you confirm its AI version |
| `scripts/` | Helper scripts (Cloudinary uploads, "find latest file" helper) |

## Pipeline steps (see `.claude/commands/` for full instructions on each)

1. **step1_screenshots** — Fetch ainewstrend.com's archive, keep only that date's articles (title/date/source/description), save to `01_screenshots/`.
2. **step2_research** — Run the reusable research prompt directly against that article list, save research doc to `02_research/`.
3. **step3_x_posts** — Run the reusable X-posts prompt against every story in the research doc (official, CEO, and top individual posts by views), ranking stories by their highest-viewed post, save to `03_x_posts/`.
4. **step4_claude_research** — Follow step 3's story order for the whole document; read the step 2 sources for the first 4 and add Details + Why It Matters to those; every other story keeps its summary. All stories keep step 2's source links. Save to `04_claude_research/`.
5. **step5_newsletter_draft1** — Turn the research doc into a newsletter using the writing-system and structure reference docs, save to `05_draft1/`.
6. **step6_trending_tools** — Pull up to 4 named AI tools from step 1's article list (backfilling from the previous run if short), with an official reference link each, save to `06_trending_tools/`.
7. **step7_quiz_images** — Generate the AI version of that date's movie-poster source image, save both it and the original to `07_quiz_images/<date>/`; asks you to verify the AI image and only then deletes the source from `data/quiz_source_images/`. Does not touch any draft.
8. **step8_article_images** — Generate one editorial-illustration image per featured story (top 4 from step 4's doc), save to `08_article_images/<date>/` alongside a manifest. Stands alone — not folded into any draft yet.
9. **step9_image_hosting** — Upload whichever of step 7's quiz images and step 8's article images exist for that date to Cloudinary via `scripts/cloudinary_upload.py` (asks before continuing if only one source is available), save a URL-mapping doc per source to `09_image_urls/`. Stands alone — not folded into any draft yet.
10. **step10_newsletter_draft2** — Fold step 6's trending tools bullets and step 9's article image URLs into draft 1's placeholders, save to `10_draft2/`.

## Setup required before this works end to end

See `config.md` for the list of credentials, model choices, and reference docs
you still need to fill in. Steps that need something you haven't provided yet
will stop and ask rather than guessing.
