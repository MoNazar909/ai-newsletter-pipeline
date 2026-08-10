---
description: Format draft 2 for Beehiiv and schedule the send
argument-hint: [date]
---

# Step 11 — Beehiiv body + scheduling

## Date for this run

Argument passed to this command: $ARGUMENTS

- If it contains a date (any reasonable format — "25 july", "2026-07-24",
  "07/24", etc.), resolve it to `YYYY-MM-DD` and proceed immediately, no
  confirmation needed.
- If no argument was given, resolve today's date from session context, tell
  the user the date you're about to use for this run, and wait for them to
  confirm before continuing.
- Use this resolved date (called `<date>` below) everywhere this step would
  otherwise use today's date. Note: this is separate from the scheduled send
  date/time you'll ask the user for in item 3 of "What to do" below (not to
  be confused with pipeline Step 3) — that's the date the newsletter goes
  out, not the date this run is processing.

Inputs:
- Draft 2: the file in `data/10_draft2/` matching `<date>`.
- Beehiiv appearance notes: see `config.md` "Newsletter appearance / Beehiiv
  formatting" section — stop and ask if not filled in.
- `BEEHIIV_API_KEY` and `BEEHIIV_PUBLICATION_ID` environment variables — stop
  and ask if not set.

What to do:
1. Convert draft 2's Markdown into the HTML/formatting Beehiiv expects,
   following the appearance notes (header image placement, block styles, etc).
2. Save this as `data/11_beehiiv_body/<date>_beehiiv-body.html`.
3. Confirm with the user: subject line, and the exact date/time to schedule
   the send.
4. Run `scripts/beehiiv_client.py` with that body file, subject, and
   scheduled time to create the scheduled Beehiiv post via API. Treat this as
   a real, live-account action — confirm with the user before sending the
   API call, and share the returned post ID/URL back to them.

This is the last step in the pipeline — nothing after this runs automatically.
