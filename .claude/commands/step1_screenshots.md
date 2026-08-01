---
description: Extract that date's AI news articles (title, date, source, description) from ainewstrend.com's archive
argument-hint: [date]
model: sonnet
effort: medium
---

# Step 1 — Article list from ainewstrend.com archive

## Model/effort guardrail — check this FIRST, before anything else

This command's frontmatter requests `model: sonnet` (Sonnet 5) and
`effort: medium`. Before doing any other work:

1. Confirm which model you are currently running as (you know this from your
   own system/session context).
2. Confirm the current effort level via `${CLAUDE_EFFORT}`.
3. If the running model is not Sonnet 5, OR the effort level is not exactly
   `medium`, STOP immediately — do not fetch archive pages, do not read
   inputs, do not do any other work. Tell the user plainly, e.g.: "This
   command requires model=sonnet/effort=medium but is currently running as
   `<actual model>` / `<actual effort>` — the frontmatter override didn't
   apply (possibly blocked by an org model allowlist). Not running the rest
   of step 1 to avoid burning tokens on the wrong model." Then wait for the
   user's instruction instead of proceeding.
4. Only continue past this point if both checks pass.

Goal: produce a single markdown file listing every article dated exactly
`<date>` on ainewstrend.com's archive — title, date, source, and mini
description each — filtered to that date only, so step 2 gets a clean,
pre-filtered candidate list instead of raw screenshots.

## Date for this run

Argument passed to this command: $ARGUMENTS

- If it contains a date (any reasonable format — "25 july", "2026-07-24",
  "07/24", etc.), resolve it to `YYYY-MM-DD` and proceed immediately, no
  confirmation needed.
- If no argument was given, resolve today's date from session context, tell
  the user the date you're about to use for this run, and wait for them to
  confirm before continuing.
- Use this resolved date (called `<date>` below) everywhere below.

## How the archive is structured

- `https://ainewstrend.com/archive` is page 1; `https://ainewstrend.com/archive?page=2`
  is page 2, `?page=3` page 3, and so on.
- Each page lists articles in reverse-chronological order (newest first), each
  with a visible title, date, source, and short description.

## How to read the archive

Use `scripts/fetch_archive_page.py <url>` to fetch each archive page. It
downloads the raw HTML directly (`requests.get`) and parses each article's
title, date, source, and description out of the page's own markup with
regexes — no browser, no screenshot, and critically no summarization model in
the loop, so the text it returns is exactly what the site says, verbatim.

Do NOT use the `WebFetch` tool for this site. It was tried first and produces
paraphrased descriptions — it runs fetched content through its own small,
fast model before returning it, which silently rewrites text (e.g. dropping
names, specific numbers, or timeframes from a description) even though it
looks plausible. This was caught by comparing its output against the raw
HTML and finding they didn't match. `fetch_archive_page.py` has no such step:
it's a direct HTTP fetch + regex extraction, so there's nothing to introduce
drift.

```
python scripts/fetch_archive_page.py "https://ainewstrend.com/archive"
python scripts/fetch_archive_page.py "https://ainewstrend.com/archive?page=2" --out <tmp-file>
```

Omit `--out` to print to stdout, or pass it to write straight to a file (both
produce the same `### Title` / `*date · source*` / `description` blocks used
in the final output — see "Output" below).

Fallback only: if this script ever fails to return real article data for this
domain (e.g. the site's markup changes, adds bot-blocking, or moves to
client-side-only rendering), fall back to `scripts/browser_shot.ps1`
(PowerShell), which drives Chrome directly at the OS level and reads pages
via screenshots instead — `mcp__claude-in-chrome__*` navigate/read/screenshot
tools are broken for this domain regardless (confirmed upstream bug,
github.com/anthropics/claude-code/issues/43255), so they're never the right
choice here. Screenshotting is a last-resort fallback, not the primary path.

## Algorithm

Start at page 1 and move forward one page at a time. For each page:

1. Run `fetch_archive_page.py` on the page and get every article's title,
   date, source, and description, in order.
2. Keep only the entries dated exactly `<date>`; discard everything else from
   this page.
3. Decide whether to continue:
   - If none of this page's articles are dated `<date>`, and the last
     (bottom-most, oldest) article on the page is still dated *after*
     `<date>` — you haven't reached the target date's range yet — move to the
     next page.
   - If at least one article on this page is dated `<date>`: look at the last
     (oldest) article on the page —
     - If it's also dated `<date>`, there may be more `<date>` articles on the
       next page — continue to the next page.
     - If it's dated *before* `<date>` (older), you've now captured every
       `<date>` article — stop.
   - If none of this page's articles are dated `<date>`, and the last article
     on the page is already dated *before* `<date>` (older) — you've passed
     the target date with no matches at all — stop; there are no articles for
     `<date>`.

You have full freedom over execution order to minimize tool calls/tokens. The
required end result: every article dated exactly `<date>`, from every archive
page that has one, and nothing from any other date.

## Output

Save the filtered list to
`data/01_screenshots/<date>/<date>_screenshot-articles.md`, one entry per
article, flat (no "page N" headings — just the articles in the order found):

```
### {Title}
*{DD Mon YYYY} · {source}*
{mini description}
```

Only include entries dated exactly `<date>`. This is the same date-filtering
step 2 used to expect to do itself from raw screenshots — doing it here,
on real fetched text, means step 2 starts from an already-correct candidate
list. (Step 2 still separately verifies each surviving story's *official*
announcement date once it researches it — a story can still get dropped there
if the company's own source is dated earlier than `<date>`, even though it
appeared on this date's archive page. That's expected and not a step 1 bug.)

## When done

State how many articles were found and which archive pages they came from,
so the user can sanity-check before moving to step 2. If no articles were
found for `<date>`, say so explicitly instead of guessing or proceeding.

Do not proceed to step 2 automatically — wait for the user to run
`/step2_research`.
