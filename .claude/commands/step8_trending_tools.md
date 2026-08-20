---
description: Pull up to 4 trending AI tools from that date's article list, with reference links
argument-hint: [date]
model: opus
effort: high
---

# Step 8 — Trending AI tools

## Model/effort guardrail — check this FIRST, before anything else

This command's frontmatter requests `model: opus` (Opus 5) and
`effort: high`. Before doing any other work:

1. Confirm which model you are currently running as (you know this from your
   own system/session context).
2. Confirm the current effort level via `${CLAUDE_EFFORT}`.
3. If the running model is not Opus 5, OR the effort level is not exactly
   `high`, STOP immediately — do not read inputs, do not search for tools, do
   not write anything. Tell the user plainly, e.g.: "This command requires
   model=opus/effort=high but is currently running as `<actual model>` /
   `<actual effort>` — the frontmatter override didn't apply (possibly blocked
   by an org model allowlist). Not running the rest of step 8 to avoid burning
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

- **Step 1's article list** — `data/01_screenshots/<date>/<date>_screenshot-articles.md`.
  This is where the tools come from. Stop and tell the user if it doesn't exist.
- **The previous run's trending-tools doc** — the newest file across the date
  subfolders in `data/08_trending_tools/` (find it with
  `python scripts/latest_file.py data/08_trending_tools --ext .md`). Used only
  to backfill if this date's article list yields fewer than 4 tools. There won't
  be one on the first run — that's fine.

## What this step produces

A short document with **exactly 4 bullets**, each naming one trending AI tool
with a one-line description, followed by a **references section** giving one
link per tool. Step 5 folds this into the newsletter as its own section.

## What counts as a tool

The entry must be a **specific, named product, model or tool** — something a
reader could go and use or download.

- **Qualifies:** a named model or product, whoever makes it. A brand-new
  company's launch (e.g. Kimi K3) and a big company's named product (e.g.
  Microsoft's MAI-Cyber-1-Flash) both count equally. Open-source projects,
  apps, agents, APIs and developer tools all count.
- **Does not qualify:** a company or lab on its own. OpenAI, Anthropic, Google,
  Meta, Microsoft, Nvidia and the like are makers, not entries — never list a
  company name as a tool. The maker belongs in the description, not the name.
- **Also does not qualify:** funding rounds, partnerships, lawsuits, policy
  news, research findings, benchmarks, or industry commentary. If there is no
  thing to use at the end of the story, it is not a tool.
- **Prefer what the reader probably hasn't seen.** This section exists for
  discovery. Skip household-name flagships (ChatGPT, Claude, Gemini) unless the
  story is specifically about a newly named version or a distinct new product.

## What to do

1. Read step 1's article list for `<date>` and go through every entry, looking
   for named tools per the rules above. A single story can yield a tool even if
   the story itself is not a launch, as long as a specific named tool is central
   to it.
2. **Cap at 4, never more.** If the article list yields more than 4, pick the 4
   most newsworthy and interesting to a reader — prefer genuinely new releases
   and things they can try over incremental updates. Report the ones you left
   out in your chat reply.
3. **Backfill if you have fewer than 4.** Read the previous run's trending-tools
   doc and take tools from it, most recent first, to fill the remaining slots.
   Never repeat a tool already in this run's list. Carry its description and
   link across, but re-check the link still resolves.
   If there is no previous doc, or backfilling still leaves you short, output
   however many you have and say so in your chat reply — do not invent a tool
   or promote a non-tool story to fill a slot.
4. **Find the reference link for each tool — the most official one available**,
   in this order of preference:
   1. the tool's own website or product page;
   2. its repository or model page, if that is where it actually lives (e.g. a
      GitHub repo or a Hugging Face model page);
   3. the maker's own blog post or announcement about it.
   Use press coverage only if none of the above exists, and say so in your chat
   reply. Verify each link resolves and points at the tool itself, not a generic
   company homepage or a section landing page. Never invent a URL.
5. Write a **one-line description** for each tool: what it is and who makes it,
   in roughly 8–12 words. Lead with the maker's name in possessive form where it
   helps ("Moonshot's powerful open-source model"). Say what the thing does —
   not why it matters, and not how it was received.
6. Give each bullet **one leading emoji** that fits the tool.
7. Create the folder `data/08_trending_tools/<date>/` if it doesn't already
   exist, then save the document inside it as `<date>_trending-tools.md`.
8. Report the run notes in your chat reply — NOT in the file (see Keep the file
   clean).

## Output format

```
# Trending AI Tools — <date>

- {emoji} **{Tool name}** — {8–12 word description}
- {emoji} **{Tool name}** — {8–12 word description}
- {emoji} **{Tool name}** — {8–12 word description}
- {emoji} **{Tool name}** — {8–12 word description}

## References

- {Tool name} — {url}
- {Tool name} — {url}
- {Tool name} — {url}
- {Tool name} — {url}
```

The references list is in the same order as the bullets, one line per tool. Keep
the tool names identical between the two lists so step 5 can match them up.

## Keep the file clean

The saved document goes on to step 5 and then to the newsletter writer. It
contains the bullets and the references, nothing else. No notes about where a
tool came from, no explanation of why one was chosen or skipped, no commentary
on backfilling.

Put all of that in your chat reply instead, and do report it there:

- which tools came from this date's article list and which were backfilled from
  the previous doc (name that doc's date);
- tools you found but left out because of the cap of 4, so the user can swap one
  in if they disagree;
- any tool where you could not find an official link and had to fall back to
  press coverage;
- if you ended up with fewer than 4, say so and why;
- any judgement call on whether something counted as a tool.

Stop after saving — do not auto-run step 9.
