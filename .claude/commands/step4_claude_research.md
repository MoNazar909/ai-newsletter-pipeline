---
description: Expand the top 3 ranked stories with Details + Why It Matters from their sources
argument-hint: [date]
model: opus
effort: high
---

# Step 4 — Claude research document

## Model/effort guardrail — check this FIRST, before anything else

This command's frontmatter requests `model: opus` (Opus 5) and
`effort: high`. Before doing any other work:

1. Confirm which model you are currently running as (you know this from your
   own system/session context).
2. Confirm the current effort level via `${CLAUDE_EFFORT}`.
3. If the running model is not Opus 5, OR the effort level is not exactly
   `high`, STOP immediately — do not read inputs, do not open any sources, do
   not write any sections. Tell the user plainly, e.g.: "This command requires
   model=opus/effort=high but is currently running as `<actual model>` /
   `<actual effort>` — the frontmatter override didn't apply (possibly blocked
   by an org model allowlist). Not running the rest of step 4 to avoid burning
   tokens on the wrong model." Then wait for the user's instruction instead of
   proceeding.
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

## Inputs

- **Step 3's X-posts doc** — `data/03_x_posts/<date>/<date>_x-posts.md`. This is
  the RANKING input only. Stop and tell the user if it doesn't exist.
- **Step 2's research doc** — `data/02_research/<date>/<date>_research.md`. This
  is the CONTENT input: titles, summaries and source links all come from here.
  Stop and tell the user if it doesn't exist.

## What this step produces

One document containing EVERY story from step 2's research doc, where:

- **the whole document follows step 3's story order**, top to bottom — not just
  the first three;
- the **top 3 stories** each get **Summary + Details + Why It Matters**, plus
  their sources;
- **every other story** gets **Summary only**, plus its sources;
- **all stories keep the exact source links from step 2**, copied across
  unchanged.

## What to do

1. Read step 3's doc and note **the exact order it lists its stories in**. Step 3
   ranks stories by the view count of their highest-viewed qualifying X post,
   with stories that had no qualifying posts last. That order governs this
   entire document — both which stories get expanded and the sequence every
   story appears in, all the way to the bottom. Step 2's order is not used for
   ordering anything.
   The **first 3 in that order** get the full treatment. Take them as they
   appear; do not re-rank on your own judgement of newsworthiness, and do not
   skip a story because it looks thin.
2. Read step 2's research doc and match each of those 3 back to its entry there
   by title. The titles are the same in both files. If a title cannot be matched
   confidently, STOP and ask the user rather than guessing which story is meant.
3. For each of the 3, open and READ every source link listed under that story's
   **Read (official)** and **Read (press)** lines in step 2's doc. Reading them
   is the point — the Details section is built only from what these pages
   actually say (see the grounding rules below).
   - Use WebFetch first. If a domain blocks the fetch agent (arstechnica.com is
     a known case), fall back to `scripts/browser_shot.ps1` to open the page in
     the logged-in Chrome window and screenshot it, then Read the PNG.
   - If a source cannot be read by either method, do not guess at its contents.
     Write the story from the sources you could read, and report the unreadable
     one in your chat reply.
4. Write the **Details** and **Why It Matters** sections for each of the 3, per
   the rules below.
5. Assemble the full document (see Output format), keeping step 3's order
   throughout and numbering stories 1..N down that order.
   Self-check before saving: story N in your document must be the same story as
   N in step 3's doc, for every N. If they don't line up, your ordering is
   wrong — fix it rather than saving.
6. Create the folder `data/04_claude_research/<date>/` if it doesn't already
   exist, then save the document inside it as `<date>_claude-research.md`.
7. Report the run notes in your chat reply — NOT in the file (see Keep the file
   clean).

## Details section — grounded in the sources, nothing invented

This is a newsletter. Everything in Details must be traceable to the source
pages you just read.

- **Only use what the sources say.** No outside knowledge, no background you
  happen to know about the company, no filling gaps from memory or from what
  seems likely. If the sources don't cover something, it doesn't go in.
- **Numbers, names, dates, benchmarks and quotes must appear in a source.**
  Never round, extrapolate, convert or "tidy" a figure into one the source
  doesn't state. Never attribute a quote you did not see on the page.
- **Attribute where it matters.** When a claim is the company's own, or comes
  from one outlet, or is disputed between sources, say so — "Microsoft says…",
  "according to TechCrunch…". The writer needs to know which claims are
  load-bearing and which are a vendor's framing.
- **Where sources disagree, say so** rather than silently picking one.
- **Do not carry over step 2's summary wording as if it were sourced detail.**
  The summary is a starting point; the Details section is written from the
  pages.
- **If the sources are thin, write less.** A short, fully-grounded Details
  section is correct. Padding it out with plausible-sounding material is the
  single worst failure mode of this step.
- Length: roughly **400–700 words**, scaled to how much the sources actually
  support. Not a hard cap in either direction — a story with rich sourcing can
  run longer, a thin one should run shorter. Never pad to reach a number.

## Why It Matters section — your analysis

Here you have latitude. This section is for the significance the sources don't
spell out: what it changes, who it pressures, what it signals about where
things are heading, what the reader should watch next, how it connects to the
other stories in the brief.

- Write the argument you actually think is strongest. Take a position rather
  than hedging into a list of "on the one hand" pairs.
- The freedom is over **interpretation, not facts**. Any concrete fact, figure
  or event you cite here still has to be real and sourced. Forecasts and
  judgements are welcome — mark them as such ("if this holds, expect…") so the
  writer can tell your read from the record.
- Length: roughly **300–500 words**, again soft.

Remember who reads this: the newsletter writer picks what to use from it. Give
them more material than they need and a clear sense of what's solid versus what
is your read, so they can choose.

## Output format

Keep step 2's document title. Then, for each of the **top 3** — which are simply
the first three stories in step 3's order:

```
## N. {Title — exactly as in step 2}

**Summary:** {copied verbatim from step 2}

**Details:**

{400–700 words, sourced}

**Why It Matters:**

{300–500 words, your analysis}

**Read (official):**
- {copied verbatim from step 2}

**Read (press):**
- {copied verbatim from step 2}
```

Then every remaining story, continuing down step 3's order — 4th, 5th, 6th and
so on, exactly as step 3 sequences them, including the stories step 3 placed
last for having no qualifying posts:

```
## N. {Title — exactly as in step 2}

**Summary:** {copied verbatim from step 2}

**Read (official):**
- {copied verbatim from step 2}

**Read (press):**
- {copied verbatim from step 2}
```

Copy the source blocks across exactly, including lines that record the absence
of an official source (e.g. "No standalone Anthropic blog post located…"). Do
not re-verify, re-order, prune or add links — step 2 already did that work.

## Keep the file clean

The saved document goes to the person writing the newsletter and contains only
the stories in the format above. No notes about the run, no commentary on which
sources were reachable, no explanation of why these 4 were chosen, no method or
coverage sections.

Put all of that in your chat reply instead, and do report it there rather than
dropping it:

- which 3 stories you expanded and the step 3 view counts that put them there;
- any source you could not read, and which story it belonged to;
- any story where the sources were too thin to support a full Details section,
  and what's missing;
- any place the sources disagreed, or where a load-bearing claim rests on a
  single outlet or on the company's own account;
- anything in a Why It Matters section that is a strong call on your part, so
  the user can push back before it reaches the newsletter.

Stop after saving — do not auto-run step 5.
