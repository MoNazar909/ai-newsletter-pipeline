---
description: Write the Watch slot's newsletter copy and insert it into draft 1
argument-hint: [date]
---

# Step 7 — Watch / YouTube video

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

- **Draft 1**: `data/05_draft1/<date>_newsletter-draft-1.md`. Stop and tell
  the user if it doesn't exist — this step edits that file, so step 5 has to
  have run first.
- **Video source folder**: `data/07_youtube_video/<date>/`. Before this
  step runs, the user drops in **one file**: the video's URL (a single line,
  `youtube.com/...` or `youtu.be/...`), any filename, `.txt` or `.md`. If
  there's more than one candidate file, or none of them look like a bare
  URL, stop and ask the user rather than guessing which one is meant.
- **Transcript**: fetched automatically via the `youtube-transcript` MCP
  server (see `config.md`) — not a file the user provides. Stop and ask the
  user if that MCP isn't configured yet, rather than falling back to
  reading the video's description or guessing at its content.
- **Voice guide**: `NEWSLETTER-VOICE.md` in the pipeline root — the same
  single unversioned file step 5 uses.
- **Structure guide**: the **highest-versioned** file matching
  `data/reference/newsletter-structure-v*.md` — read the "Watch slot"
  section for the exact shape this step produces. Compare version numbers
  numerically; earlier versions are history, never read one. Stop and ask if
  either file is missing.

## What this step does

Fetches the video's real title and transcript, writes the Watch slot's body
paragraph from that transcript, then edits draft 1 in place: replaces the
bare `WATCH` / `PLACEHOLDER` slot the structure guide's "Watch slot" section
describes with the real eyebrow, headline, video URL, and body, and updates
the Watch line in the "On today's mind" preview to match.

Unlike the Guide slot, **this slot needs no later hosting step.** The video
URL itself sits where a story's image URL would go — most email renderers
turn a pasted YouTube link into a clickable, playable thumbnail on their
own — so once this step runs, the Watch slot in draft 1 is finished. Nothing
downstream (image hosting, draft 2) needs to touch it.

## The transcript is raw material, not a draft

The transcript is a source to draw the one best moment or idea from, not
something to summarize wholesale. It is not a draft of the body paragraph.

The test: if the body paragraph you write could be pasted back into the
transcript without anyone noticing, you edited when you should have written.
Everything in it still has to be true to what the video actually says — no
invented claims — but the voice, the sentence shape, and the choice of what
to say are the voice guide's, built fresh for this slot.

## What to do

1. Read draft 1, the URL file, the voice guide, and the structure guide's
   "Watch slot" section.
2. Check draft 1's current Watch slot. If it's still the bare
   `WATCH` / `PLACEHOLDER` pair, this is a first run for this date — continue.
   If it already has a headline and body there, this step has already run
   for this date. Stop and ask the user whether to overwrite the existing
   section before doing anything else — don't silently redo it.
3. Fetch the video's transcript using the `youtube-transcript` MCP server's
   transcript tool, passing the URL. If a specific tool name isn't already
   known, use `ToolSearch` with a query like "youtube transcript" to find
   it — the tools are namespaced under `mcp__youtube-transcript__*`.
   - If the fetch fails (no captions available, video restricted, MCP
     error), don't fall back to guessing from the title or description —
     stop and tell the user what happened, and ask how they'd like to
     proceed.
4. Fetch the video's real title from its URL — e.g. via
   `https://www.youtube.com/oembed?url={video URL}&format=json`, which
   returns the title without needing an API key. If the fetch fails, don't
   guess a title — tell the user and ask for it directly.
5. If the fetched title is first-person ("I automated my entire inbox"),
   rewrite it out of first person so it reads the way every other headline
   in the issue does. Otherwise use it close to as posted — this headline is
   not freshly composed the way a story's or the Guide's is.
6. Read the transcript and identify the single most useful or interesting
   thing in the video — the one thing worth the ~50–70 words the body has
   room for, not a summary of everything it covers.
7. Write the body: one unlabeled paragraph, ~50–70 words, carrying that one
   thing, grounded in the transcript. No bold sub-label — this slot doesn't
   get `The brief:` / `The details:` / `Why it matters:`. It should read as
   a complete, useful thought on its own, not a teaser that only makes sense
   after watching.
8. In draft 1, replace the `WATCH` / `PLACEHOLDER` pair with:

   ```
   WATCH

   [{Video title}]({video URL})

   {video URL}

   {~50–70 word body paragraph}
   ```

9. In draft 1's "On today's mind" list, find the Watch's line — the
   `PLACEHOLDER` bullet immediately after Story 2's headline bullet — and
   replace it with the headline text, verbatim, unlinked.
10. Save draft 1 back to `data/05_draft1/<date>_newsletter-draft-1.md`,
    overwriting it. Leave every other part of draft 1 exactly as it was.
11. Save a plain-text record of the title and body to
    `data/07_youtube_video/<date>/<date>_watch-copy.md` — useful if draft 1
    ever needs to be regenerated from scratch and this section reapplied.
12. Show the user the headline and body in your chat reply and ask whether
    they're happy with it before stopping. If not, ask how they'd like to
    proceed (different moment from the transcript, different headline
    handling) rather than assuming a fix.

Stop after this — do not auto-run step 8.
