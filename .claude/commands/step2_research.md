---
description: Run the reusable research prompt directly to produce the research document
argument-hint: [date]
model: opus
effort: high
---

# Step 2 — Research document

## Model/effort guardrail — check this FIRST, before anything else

This command's frontmatter requests `model: opus` (Opus 5) and
`effort: high`. Before doing any other work:

1. Confirm which model you are currently running as (you know this from your
   own system/session context).
2. Confirm the current effort level via `${CLAUDE_EFFORT}`.
3. If the running model is not Opus 5, OR the effort level is not exactly
   `high`, STOP immediately — do not read inputs, do not read the prompt
   template, do not do any research. Tell the user plainly, e.g.: "This
   command requires model=opus/effort=high but is currently running as
   `<actual model>` / `<actual effort>` — the frontmatter override didn't
   apply (possibly blocked by an org model allowlist). Not running the rest
   of step 2 to avoid burning tokens on the wrong model." Then wait for the
   user's instruction instead of proceeding.
4. Only continue past this point if both checks pass.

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

Inputs:
- Article list: `data/01_screenshots/<date>/<date>_screenshot-articles.md`
  (produced by step 1 — already filtered to `<date>`, one entry per article
  with title, date + source, and mini description — stop and tell the user if
  this file doesn't exist).
- Prior research doc for continuity/dedupe: newest file across the date
  subfolders in `data/02_research/` (find it with
  `python scripts/latest_file.py data/02_research --ext .md`; there may not be
  one on the first run — that's fine).
- Prompt template: `Research_Prompt/V6 (No X) — Daily AI Newsletter Reusable
  Prompt.md`.

What to do:
1. Read the `<date>` article list file, and the newest prior research doc (if
   any).
2. Read the prompt template at `Research_Prompt/V6 (No X) — Daily AI
   Newsletter Reusable Prompt.md` and fill in `{DATE}`. This step no longer
   calls out to Perplexity or any other external research API — you (Claude)
   carry out the prompt's instructions directly, using your own web search
   and fetch tools, with the article list content and the prior research
   doc's content substituted in as the two required attachments. Follow the
   template as written: don't improvise a different prompt, and don't skip or
   shortcut any of its steps (same-date filter + low-story-volume exception,
   dedup, previous-newsletter cross-check, selection, verification, per-story
   Summary + Read links, the Step 8 notes — which go in your chat reply, not
   in the document — and the missing-inputs guardrail).
2b. Scope note: this step's job is to execute the template faithfully and
   save what it produces. Once the template's own verification steps are
   satisfied, don't layer on extra fact-checking or second-guess its story
   selection — if a run's output looks off, that's a signal to fix the
   template for next time, not to manually patch this run's content.
3. Create the folder `data/02_research/<date>/` if it doesn't already exist,
   then save the resulting document as a Markdown file inside it named
   `<date>_research.md`.
4. Keep the file itself clean, per the template's Step 8 — it goes to the
   person drafting the newsletter and holds only the stories, each with its
   Summary and Read links. No "Notes on sourcing" section, no date-basis or
   deduplication commentary, no lists of what was excluded. Put all of that in
   your chat reply instead, and do report it there rather than dropping it:
   * stories excluded and why, grouped so it is scannable — official
     announcement predates `<date>`, already covered in the prior research doc,
     verified but not among the most newsworthy, vendor content / sponsored
     placements / non-news, unverifiable;
   * any story added back under the low-story-volume exception, with its actual
     official announcement date;
   * any outlet substitution made under the template's Step 5b, and any story
     dropped because no same-date substitute existed;
   * every gap — stories with no official source, fewer than 10 verifiable
     same-date stories, figures cited via press because the underlying report
     could not be reached, borderline date calls you had to make.

Stop after saving — do not auto-run step 3.
