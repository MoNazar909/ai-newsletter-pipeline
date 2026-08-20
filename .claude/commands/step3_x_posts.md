---
description: Find top-viewed X posts (official, CEO, and individual) for every story in that date's research doc
argument-hint: [date]
model: opus
effort: high
---

# Step 3 — X posts for every story in the research doc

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
   of step 3 to avoid burning tokens on the wrong model." Then wait for the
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
- Step 2's research doc: the file in `data/02_research/` matching `<date>`
  (find it with `python scripts/latest_file.py data/02_research --ext .md` if
  only one is expected, otherwise match `<date>` explicitly — stop and tell
  the user if it doesn't exist).
- Prompt template: `X_Prompt/V1 — Top X Posts Per Story Prompt.md`.

What to do:
1. Read step 2's research doc and take EVERY story in it — not a top-3 subset
   and not any other sub-selection. For each, pull its title, date + source
   line, and summary text as written in the doc.
2. Read the prompt template at `X_Prompt/V1 — Top X Posts Per Story
   Prompt.md`, fill in `{DATE}`, and substitute all of the stories from step 1
   into the `{STORIES}` placeholder, one block per story (title, date +
   source, summary) — do not hardcode a different story list and don't
   improvise a different prompt.
3. Carry out the filled-in prompt's instructions directly, using your own web
   search / X-fetch tools: for each story, find the official company/org
   posts, the relevant CEOs' posts (if any), and the top 4 highest-viewed
   qualifying individual posts, following the template's rules exactly
   (10,000-view minimum verified by fetching each post's own page, `<date>`-
   only, account-type exclusions, the no-qualifying-posts fallback, etc.).
3b. HOW TO FIND AND VERIFY POSTS — use this method, it is the only one known
   to work here. `x.com` returns HTTP 402 to WebFetch and the Claude in Chrome
   MCP tools are blocked for non-allowlisted domains, so everything below goes
   through `scripts/browser_shot.ps1` (drives the logged-in Chrome window and
   screenshots the primary screen; you then Read the PNG).

   * DISCOVERY — do NOT use WebSearch to rank posts. It ranks by textual
     relevance, not views, and surfaces posts with three-figure view counts
     while missing the big ones. Instead drive X's own search:

         https://x.com/search?q=<terms>%20since%3A<date>%20until%3A<date+1>%20min_faves%3A200&f=top

     Put the story's distinctive terms in `<terms>` (quoted phrases work).
     The `since:`/`until:` bounds enforce the template's rule 8 at query time
     rather than after the fact. Screenshot the results timeline and scroll
     for more — view counts are visible inline in each result's engagement
     bar, so shortlist from the timeline and only open the posts that already
     look ≥10,000 views. Adjust `min_faves` down if a story is sparse.
   * ZOOM OUT FIRST. On a wide, short display the post's metadata line
     (timestamp + view count) sits below the fold, and scrolling with
     `{PGDN}` overshoots short posts and undershoots ones with quoted tweets.
     Send `-Keys "^{SUBTRACT}^{SUBTRACT}^{SUBTRACT}"` once to zoom Chrome out;
     the whole post plus its metadata line then fits in a single screenshot.
     Chrome persists zoom per-domain, so this is a one-time setup for the run.
   * VERIFY each shortlisted post by opening its own page and reading the
     metadata line off the screenshot — e.g. `9:14 AM · Jul 27, 2026 · 7.7M
     Views`. That line gives BOTH the rule 8 date and the rule 5 view count.
     Never infer a count from likes/reposts or from search-result prominence.
   * Note the timestamps render in the browser's local timezone, so a post can
     read as the previous day for a release that happened late elsewhere.
     Judge rule 8 by what the post's own page displays.

4. Order the finished document per the template's rule 9: stories sorted by
   their single highest-viewed qualifying post, highest first, with that view
   count shown in each story's heading. This ordering overrides the research
   doc's order. Stories with no qualifying posts go last.
5. Create the folder `data/03_x_posts/<date>/` if it doesn't already exist,
   then save the result as a Markdown file inside it named
   `<date>_x-posts.md`.
6. Keep the file itself clean, per the template's rule 10 — it goes to the
   person drafting the newsletter and holds only the stories, their category
   sections, and the posts with their descriptions. Put everything else in your
   chat reply instead, and do report it there rather than dropping it:
   * posts you excluded and why — below-threshold posts with the view count you
     actually read off the page, wrong-date posts, media/brand/prediction-market
     accounts;
   * categories or stories that came back empty, and any story where fewer than
     4 individuals qualified, so the writer knows it is real scarcity rather
     than a thin search;
   * any rule 3 fallback you invoked and what triggered it;
   * coverage limits — rate limiting, failed searches, stories that got fewer
     discovery passes than the rest.

Stop after saving — do not auto-run step 4.
