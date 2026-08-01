---
description: Turn the Claude research doc into newsletter draft 1
argument-hint: [date]
---

# Step 5 — Newsletter draft 1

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
- Claude research doc: the file in `data/04_claude_research/` matching `<date>`.
- Voice/tone guide: the **highest-versioned** file matching
  `data/reference/informed-minds-ai-writing-system-v*.md`. Compare version
  numbers numerically, not alphabetically — `v2-10` is newer than `v2-9`.
  Earlier version files are kept as history; never read one of those, and never
  merge two versions. Stop and ask the user if no versioned file exists.
- Structure guide: `data/reference/newsletter-structure.md` (stop if missing;
  don't invent section lengths or ordering).

What to do:
1. Read both reference docs fully before writing anything, and state in your
   chat reply which voice-guide version you resolved to (e.g. "using v2-3").
2. Follow the structure doc's FIXED elements exactly — which sections exist and
   their order, the elements inside each story block and their order, and the
   counts it lists as fixed under "What is fixed, and what flexes".
3. Treat the structure doc's word counts, sentence counts and bullet counts as
   TARGETS, not limits. Aim for them, and let the material move you off them
   when a story warrants it — a story with four solid facts gets four bullets,
   not a padded fifth. Never pad to reach a target and never cut something
   substantial to stay under one. If a story ran well past its target, say so in
   your chat reply.
4. Write in the voice described in the writing-system doc — match tone, not
   just topic coverage.
5. Pull content from the Claude research doc; the top 4 stories' Details/Why
   It Matters sections should be used as-is (lightly edited for voice, not
   rewritten from scratch).
6. Save the result to `data/05_draft1/` as `<date>_newsletter-draft-1.md`.

Stop after saving — do not auto-run step 6.
