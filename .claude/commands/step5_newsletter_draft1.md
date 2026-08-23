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

## Inputs

- Claude research doc: the file in `data/04_claude_research/` matching `<date>`.
- X posts doc: the file in `data/03_x_posts/` matching `<date>`. Source of X
  post URLs (official/CEO/individual) for the top 3 stories' inline links —
  the Claude research doc does not carry these over. Stop and ask the user if
  it doesn't exist.
- Voice guide: `NEWSLETTER-VOICE.md` in the pipeline root. A single
  unversioned file — read it as is, and never substitute anything else for it.
  Stop and ask the user if it doesn't exist.
- Structure guide: the **highest-versioned** file matching
  `data/reference/newsletter-structure-v*.md`. Compare version numbers
  numerically, not alphabetically — `v2-10` is newer than `v2-9`, and `v3` is
  newer than any `v2-*`. Earlier version files are kept as history; never read
  one of those, and never merge two versions. Stop and ask if none exists;
  don't invent section lengths or ordering.
- Lines-to-avoid log: `data/reference/newsletter-lines-to-avoid.md`, if it
  exists. Unversioned, and not resolved by version number like the two guides
  above — read it as is. See "Lines to avoid repeating" below for how to use
  it.

## The voice guide leads

**You are the voice guide.** It is the writer of this newsletter, and this step
exists to let it write. Read it, internalise it, and produce the issue the way
that voice would produce it.

**Write as an expert newsletter writer, not as a summariser.** Someone whose
reputation rides on whether readers finish the issue. The research doc is your
reporting; the issue is your writing. Two different jobs.

The voice guide is part stance, part rulebook, and part craft. Its honesty rules
and its rule that every technical term gets explained on first use are hard
rules — a sentence that breaks one is unfinished, not a judgement call. Its
craft sections are the standard the draft is held to, not optional polish: an
issue whose every word is understood, and which the reader stops reading
halfway, has failed. Where a rule and your instinct disagree, the rule wins.

The structure guide is a spec and nothing more. Read it to learn which sections
exist, what content belongs in each slot, the fixed label strings, and the
target lengths — then close it and write. It has no authority over how anything
sounds. Its examples are slot skeletons on purpose: there is deliberately no
prose in that file to imitate. If you find a style instruction in there anyway
— anything about register, formality, sentence openings, or humor — it does not
belong there. Ignore it and mention it in your chat reply.

Inside those slots the content is yours, but the voice is not negotiable. What
you owe the reader is what the voice guide cares about: someone who knows
nothing about AI should finish the issue knowing what happened and why it
matters, without stopping once to work out what a sentence means.

## The research is raw material, not a draft

Step 4's doc arrives with Details and Why It Matters already written, in an
analyst's register. Its facts, figures, quotes, caveats and arguments are yours
to use. **Its sentences are not a draft awaiting a light edit.** Write the issue
from that material rather than tidying it up.

The test: if a paragraph of your draft could be pasted back into the research
doc without anyone noticing, you edited when you should have written.

Where the research has a gap, write around it. A missing fact means the sentence
does not make that claim, and a missing URL means those words go unlinked. Never
fill either with a confident guess or an invented link, and never leave a marker
in the draft saying a gap was there. Collect the gaps as you go and list them in
your chat reply instead.

## Lines to avoid repeating

Before writing, skim `data/reference/newsletter-lines-to-avoid.md` if it
exists — a running log of specific lines from past issues the user flagged as
not working, each with the reason they gave. It is not a rulebook and it does
not replace the voice or structure guide; it is a list of concrete instances
of a mistake already made, kept so the same one doesn't get written again. If
the file doesn't exist yet, or is still just its header, there's nothing to
read yet — move on.

## Select, don't compress

**Who is reading this.** Not an AI professional. Someone with an ordinary job
who opens the issue over coffee, has no background in any of this, and will put
it down the moment a line stops making sense. Everything below follows from
that.

**A word target is room for a few things said properly. It is not a container
to pack.** The failure this step keeps making is treating a 30-word bullet as a
challenge to fit five facts into, and a 45-word brief as somewhere to stack
three clauses of context. The result is technically complete and unreadable.
Compression is the enemy here, not length.

So the job inside every slot is **selection**:

- Pick the few things in a story that a regular reader would genuinely find
  interesting, and give each one the room it needs to land. Three facts a
  reader understands beat six they skim past.
- **Leaving real material out is expected, not a failure.** Most of what is in
  the research doc will not make the issue, including things that matter.
  Space is limited, and choosing is the work.
- **Never squeeze.** If a fact needs two clauses of setup before it makes
  sense, it either gets that space or it gets cut. It never gets crammed in
  shorter. A sentence carrying two facts stapled together to save room is
  always the wrong trade — drop one of them.
- **A fact and its caveat travel together.** If a number, quote or claim makes
  the issue, so does whatever qualifies it. If there isn't room for both,
  there wasn't room for the fact — cut it and pick something else.
- Prefer the thing that is concrete, surprising, or changes something for an
  ordinary person, over the thing that is technically the most significant.
- Jargon still gets explained on first use, and the explanation counts as one
  of the things you chose to spend space on. If a term is too expensive to
  explain, write around it or drop the fact that needed it.

### Inside a slot, use more sentences

Selection decides what goes in. This decides how it is laid out once it's in,
and it is where the draft most often goes wrong.

**A bullet is not one sentence.** Two or three short sentences in a bullet is
normal, and usually better than one long one. Nothing in the structure guide
sets a sentence count anywhere, so the only reason a bullet ends up as a single
overloaded sentence is that it was written that way out of habit. Break it up.

**One fact per sentence, and one comparison per sentence.** Two numbers
measured against two baselines are two sentences, not one. If you find yourself
joining facts with "and" or ", and" to keep a bullet to one sentence, that is
the tell.

> Fails: *A screenshot took 380 milliseconds of processor time on Kitesurf
> against 1,173 for Chromium, the engine inside Chrome and most automated
> browsers, and 57.8 MB of memory against 271.*
>
> Two comparisons and a definition in one sentence. Split the comparisons, and
> either give the definition its own short sentence or cut it.

**Never put an explanation between a subject and its verb.** This is the
specific structure that breaks a sentence. The reader meets the subject, then
has to hold it in mind through fifteen words of aside before finding out what
it did. Length is not the problem — the gap is. Move the aside into its own
sentence, put it at the end, or cut it.

> Fails: *Two AI models that work like ChatGPT for DNA — predicting the next
> letter of a genome instead of the next word — designed 16 working viruses
> from scratch.*
>
> "Two AI models" and "designed" are fifteen words apart. The aside also
> explains something the metaphor already handled.

**A pair of dashes mid-sentence is a warning, not a tool.** A single dash
before a short closing phrase is good. Two dashes wrapping an insertion almost
always means the sentence is carrying two ideas and one of them wants to be its
own sentence or gone.

**If a metaphor already made it clear, don't also explain it literally.** Pick
whichever one lands better and delete the other. Doing both is how a clear line
becomes a long one, and it cancels the reason the metaphor was worth using.

**The line selection must never cross:** a fact that does make the issue
appears there whole. Never wrong, never unexplained, never stripped of the
caveat that qualifies it. Omission is free. Distortion is not.

List in your chat reply the substantial things you chose to leave out, so the
user can pull one back in if they disagree.

## The draft file is newsletter content only

The saved file gets handed to another system, so every line in it must be
publishable copy. Nothing addressed to a human goes in it: no note at the top,
no commentary before or after the draft, no questions, no flags, no bracketed
markers, no explanation of a choice you made. `PLACEHOLDER` is the sole
exception, because it is a token a later step replaces with an image URL rather
than a message to anyone.

Everything you would want to tell the user goes in the chat reply, and you
should still tell them: which files you read, any gap you wrote around, any
story that ran well past its target, and anything you had to judge. The rule
moves that information into chat — it does not delete it.

## What to do

1. Read both reference docs fully before writing anything, and name the two
   filenames you resolved to in your chat reply.
2. Write the issue in the voice guide's voice, filling the slots the structure
   guide defines.
3. Honour the structure guide's FIXED elements exactly — which sections exist
   and their order, the elements inside each story block and their order, the
   fixed label strings verbatim, and the formatting rules listed under "What is
   fixed, and what flexes". These are the shape; everything inside them is
   yours.
4. Treat every word count and bullet count as a TARGET, not a limit. Aim for
   them, and let the material move you off them when a story warrants it — a
   story with four solid facts gets four bullets, not a padded fifth. Never pad
   to reach a target and never cut something substantial to stay under one. If a
   story ran well past its target, say so in your chat reply.
   The structure guide sets length in words only and never in sentences. How
   many sentences it takes to fill a slot is entirely the voice guide's call, so
   fill a word target with as many sentences as that voice needs.
5. For each of the top 3 stories, match it to its entry in the X posts doc by
   title (the same matching the Claude research doc already used against step 2)
   and add the story's inline links per the structure guide's "Inline links
   inside the story body" rule, choosing from that story's official/press
   article links and its X post links. Per the structure guide's "Surfacing
   X-post content, not just linking to it" rule, each of the 3 must include at
   somewhere in its body content that genuinely comes from an X post (a quote,
   reaction, or stat), not just a link riding on otherwise article-sourced
   text.
5b. Place the Guide slot after Story 1 and the Watch slot after Story 2, per
   the structure guide's "Guide slot and Watch slot" rule — each is just its
   fixed eyebrow (`GUIDE` / `WATCH`) followed by a bare `PLACEHOLDER`. Do not
   invent a headline, image, or body for either slot; their own pipeline step
   fills that in later. The "On today's mind" preview follows the same
   pattern per the structure guide's "In today's briefing" rule: Story 1,
   `PLACEHOLDER` (for Guide), Story 2, `PLACEHOLDER` (for Watch), then the
   catch-all line — Story 3 does not get its own preview line, it's counted
   in the catch-all instead.
6. Before saving, run the voice guide's revision pass over your own draft, in
   the order it gives. Do not skim it — work one item at a time across the whole
   draft, then the next. This pass is not optional, and it is where most of the
   work happens: first drafts default to the register of the research doc, which
   is informative and inert.
   Two checks carry the most weight, so give them a full read each. **Openings** —
   the first line of the issue, of every section, and of every paragraph should
   lead with its strongest concrete thing, never a windup. **Concreteness** —
   every general claim gets replaced by the specific number, name or quote behind
   it, and if there isn't one in the research, the sentence probably shouldn't
   exist.
   The voice guide's engagement rules are bounded by its honesty rules. If
   making a line sharper means overstating what the research supports, the line
   stays flat and the fact stays accurate. Never tease something the issue does
   not deliver.
7. Reread the file you are about to save for anything addressed to a human — a
   note at the top, a bracketed marker, a parenthetical about a choice you made,
   a trailing summary. Delete every one of them and move the information into
   your chat reply. `PLACEHOLDER` stays.
8. Save the result to `data/05_draft1/` as `<date>_newsletter-draft-1.md`.
9. **Send the saved draft to a fresh reviewer.** Run the review below, apply
   what comes back, and only then report to the user. See "The reader's-eye
   review" for how.
10. **After reporting to the user, ask what they didn't like.** See "Learning
    from what you don't like" below for how.

## The reader's-eye review

You cannot judge your own draft for clarity. You know what every sentence was
meant to say, so a line that only makes sense if you already know the story
still reads fine to you. That is exactly the line that loses the reader.

So once the draft is saved, hand it to a subagent that has never seen the
research and has no idea what you intended. Use the `Agent` tool with
`subagent_type: "general-purpose"` and `run_in_background: false` — you need
the result before this step finishes.

Give the reviewer the absolute paths to the saved draft and to the research
doc, and a brief along these lines, adapted as needed:

> You are reading a newsletter issue as its audience reads it: a smart person
> with an ordinary job and no background in AI, reading over coffee, who will
> stop the moment a sentence stops making sense.
>
> Read `<draft path>` straight through, once, at normal speed. Then go back
> and work through it properly. `<research path>` is the source material —
> open it only to check whether something in the draft is accurate or whether
> a confusing line had a clearer fact available behind it.
>
> Report every place the issue fails a normal reader:
> - a sentence you had to read twice, and why the load was too high;
> - a term, name or number used without enough explanation to mean anything;
> - a line packing several facts together that would be clearer as one fact,
>   or cut entirely;
> - a sentence carrying two comparisons, two numbers or two ideas that should
>   be two sentences — bullets are allowed to be more than one sentence, and
>   often should be;
> - an explanation wedged between a subject and its verb, so the reader waits
>   too long to find out what happened;
> - a mid-sentence aside inside a pair of dashes or brackets that could be its
>   own sentence, or that repeats something the sentence already conveyed;
> - a passage where you stopped caring, or would have put the issue down;
> - a claim that is vague where the research has something specific;
> - anything that reads as overstated against what the research supports.
>
> For each one give: the exact text quoted from the draft, what goes wrong for
> the reader, and a concrete instruction for fixing it — rewrite it this way,
> cut this clause, drop this fact entirely, explain this term. Say which fix
> you would make, not a list of options.
>
> Cutting is a valid fix and usually the right one. This issue has limited
> space and its readers are not specialists, so losing a real fact to make the
> rest understandable is a good trade. Do not ask for more material to be
> added unless something in the draft is actively misleading without it.
>
> Do not comment on formatting, section order, labels, link placement or word
> counts — those are fixed elsewhere and are not yours to judge. Clarity and
> interest only.
>
> Order your findings worst-first. If a passage genuinely works, say nothing
> about it — there is no need to balance criticism with praise.

Then work through what comes back, item by item, and edit the saved file in
place. Apply every finding unless applying it would break an honesty rule,
break a fixed structural element, or state something the research does not
support. Run this loop once. A second round is worth it only if the first
turned up something that changed the issue substantially.

In your chat reply, summarise what the reviewer flagged, what you changed, and
any finding you declined along with the reason.

## Learning from what you don't like

The reader's-eye review catches confusion and load. It does not catch taste —
a line that's clear and accurate but still not the line the user would have
written. Only the user can flag that, so ask them.

Once you've delivered your chat reply, ask directly whether anything in the
draft bothered them enough to flag — a line, a bullet, a whole passage. This
is separate from the gaps and cuts you already listed in that reply; it's
about lines that made it in and still didn't land.

For each one they give you:

- If they only say they don't like something without saying why, ask what
  specifically was wrong before logging it. A line with no reason attached
  isn't usable by a future run.
- Add one entry to `data/reference/newsletter-lines-to-avoid.md` — the file
  created for this purpose, with a header explaining what it's for and that
  entries run newest-last. Each entry: the date, the exact line quoted from
  the draft, and the reason in the user's own words wherever they gave one.
  Don't paraphrase away specifics they cared about.
- Append only. Never edit or remove an older entry on your own, and never edit
  the saved draft file itself in response to this feedback — it feeds the
  *next* run, not this one.

If the user has nothing to flag, that's fine — just move on.

Stop after that — do not auto-run step 6.
