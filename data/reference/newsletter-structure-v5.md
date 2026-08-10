# Informed Minds AI — Newsletter Structure & Content Template
*August 2026 · A spec, nothing more: which sections exist, what belongs in each slot, how long each runs, and the exact wording of every fixed label. Silent on voice.*

---

**HOW TO USE THIS FILE.** The writer is the highest-versioned
`informed-minds-ai-writing-system-v*.md` in this folder. That file leads. It
takes the research from step 4 and the X posts from step 3, reads this file to
learn what slots exist and what belongs in each, and then writes them however
it writes.

This file has no opinion on how any of it sounds. It defines which sections
exist, in what order, what content goes in each slot, the exact literal copy of
every fixed label, and the mechanics of links and sourcing. It does not tell
the writer where humor goes, how formal to be, how to open a sentence, what
register to use, or how many sentences anything should be. Any instruction of
that kind that survives in here is a bug — delete it.

**Length is specified in words, never in sentences.** A slot says roughly how
long it runs and nothing about how that length is divided up. How many
sentences it takes to fill a slot is the voice guide's business, and the voice
guide alone decides it. A slot of any kind, bullets included, may run to as
many sentences as the voice guide wants.

The examples below are **slot skeletons**, deliberately written without prose.
An example containing real sentences teaches a register whether or not it
means to, which is exactly what this file must not do. If you need to know how
a sentence should sound, the voice guide is the only source.

Where the two files appear to disagree, this one wins on shape, slots and the
wording of fixed labels. The voice guide wins on everything else, always.

For every link, write it as `[clickable text](URL)`. For every image, give a
direct image URL, or write `PLACEHOLDER` if none exists yet — the normal case
at draft-1 time, since article images aren't generated until step 8 and hosted
until step 9, both of which run after step 5.

---

## The input

The step 4 research doc is **raw material, not copy to be edited.** Its four
featured stories arrive with Details and Why It Matters already written, in an
analyst's register. Those paragraphs are a source of facts, quotes, figures and
argument — they are not a draft awaiting a light pass. Write the issue from
them.

**The research doc holds far more than the issue has room for, and that is the
normal case.** Which facts make it in is the writer's call, and most of them
will not. Material left out entirely is not a defect in the draft, and the
slots below are not quotas of information to be filled.

What does hold is that anything which makes it in arrives intact. Numbers,
names, dates, caveats, hedges and attributions are never altered, never rounded
past recognition, and never separated from the claim they qualify. Omitting a
fact is free. Distorting one, or stripping it of its caveat to save room, is
not.

Where the research has a gap, write around it. A missing fact means the
sentence does not make that claim, and a missing URL means those words go
unlinked — never fill either with a confident guess or an invented link. The
draft carries no marker saying a gap was there. Gaps are reported to the user
in chat instead, which is where anything addressed to a human belongs.

Story selection and ranking happen upstream. The drafting step writes what it's
given rather than re-picking the lineup.

**Scope guard:** Informed Minds is an AI briefing. No markets tickers, no
lifestyle recommendations, no world-news roundups, and no sections beyond what
this document defines.

---

## What is fixed, and what flexes

This document describes the **finished** issue. Some sections are filled in by
later steps rather than by the first draft — each such section says so at the
top, and the drafting step leaves an empty placeholder in its position instead
of inventing content for it.

Two kinds of instruction appear below and they carry different weight. Read
every number in this document through this section.

**Fixed — the shape.** These hold in every issue, and a draft that breaks one is
wrong:

- the five sections, in the order given;
- four featured stories, each with the same six elements in the same order,
  and the same three lead-in labels across all four — no story gets a bespoke
  shape;
- every fixed string in "Fixed labels" below, verbatim;
- no emojis anywhere in the issue;
- **bold only the three story labels** inside a featured story — no bolded
  numbers, names, or sub-labels in the body, and no closer label;
- up to two sponsor blocks (Sponsor 1, Sponsor 2) are optional slots inside
  the featured section — delete the whole block if there's no sponsor copy
  for that slot;
- the Trending AI Tools section stays an empty placeholder in draft 1 — step 6
  fills it, step 10 folds it into draft 2;
- Community and Highlights are optional sections — delete the whole block if
  there's nothing for them;
- no image credit lines;
- no Movie-poster-quiz, Rating, or Footer placeholders in the draft — step 7
  still generates the quiz images, but the quiz itself is added to Beehiiv
  manually, outside the drafted content.

**Flexible — the lengths.** Every word count and bullet count below is a target
taken from what a good issue looks like, not a limit. Treat each as the centre
of a range and let the material decide. A story with four solid facts gets four
bullets, not a padded fifth. A slot that says what it needs to say in half its
word target stops there. Roughly ±20% is unremarkable, and a bigger departure is
fine when the story earns it.

**A word count is room, not a quota.** It says how much space a slot has, never
how much information has to go in it. Filling a 30-word bullet with four facts
because they fit is the failure this section exists to prevent — the writer
decides how many things belong there, and fewer is usually right.

Padding to reach a number is always the wrong call. Cutting is different:
material gets left out because the reader is better served without it, which is
the voice guide's call and a normal outcome. If a story keeps pulling well past
its target even after that, that is worth telling the user about — it usually
means the story deserved a different slot.

---

## Fixed labels — never change a word

These exact strings appear in every issue. They are the recognizability
engine.

| Element | Exact copy |
|---|---|
| Greeting (opens the issue) | `Good morning, minds.` |
| Today's-summary lead-in | `On today's mind:` |
| Featured-stories section heading | `THE BIG STORIES` |
| Story label 1 (the summary) | `The brief:` |
| Story label 2 (the facts) | `The details:` |
| Story label 3 (the significance) | `Why it matters:` |
| Trending-tools section heading | `Trending AI Tools` |
| Everything-else section heading | `Everything else in AI today` |

The three story labels are the **only** bold text inside a featured story, and
the only labels of any kind — there is no `The catch:` / `The fine print:`
library, and no `Worth watching:` closer.

Labels for the Movie poster quiz, Rating, and Footer are not defined here —
those are added to Beehiiv outside the drafted content, and whichever step
inserts them owns their wording.

---

## Section order

1. **Opening briefing + today's briefing**
2. **Featured stories** — the top 4, with two optional sponsor slots between
   them
3. **Quick hits** — Trending AI Tools *(filled by a later step)* + Everything
   else
4. **Community** *(optional)*
5. **Highlights: News, guides & events** *(optional)*

Sections 1, 2 and the "Everything else" half of 3 are written by the drafting
step. The Trending AI Tools half of section 3 is inserted downstream — the
drafting step leaves it as an empty placeholder in its position and never
invents content for it.

---

## 1. Opening briefing + today's briefing

### Opening briefing

Two paragraphs, **75–90 words total**, opening with `Good morning, minds.`

- **Paragraph 1 — ~40–50 words.** Frames the day's through-line: the tension,
  theme or open question that ties the day's news together. Ends by pointing at
  why today puts that question to the test.
- **Paragraph 2 — ~30–40 words.** The lead story: what happened and why it is
  the biggest thing in the issue. No supporting detail — the featured section
  carries that.

Nothing else belongs here.

### In today's briefing

The lead-in `On today's mind:` then a preview of the issue, one line per
story, in the order stories appear further down. **5 lines in a typical
issue**:

- **Lines 1–4** — one per featured story, in the same order they appear in
  the featured section. Each line is that story's headline, reused verbatim
  (same words, same present tense) — not a separately written fragment.
- **Line 5** — a single catch-all for the remaining stories: a count plus a
  gesture at their range, in the shape of `Plus: {N} more stories, and more.`

**Slot skeleton:**

> Good morning, minds. [Paragraph 1 — the day's through-line, ~40–50 words,
> continuing straight on from the greeting in the same paragraph.]
>
> [Paragraph 2 — the lead story, ~30–40 words.]
>
> **On today's mind:**
> - [Story 1 headline, verbatim]
> - [Story 2 headline, verbatim]
> - [Story 3 headline, verbatim]
> - [Story 4 headline, verbatim]
> - Plus: 6 more stories, and more.

---

## 2. Featured stories (top 4)

The section heading `THE BIG STORIES`, then **4 story blocks**, in the order
step 4 supplies them, with two optional sponsor slots interspersed as shown
below.

### Story block — same shape for all 4 stories

1. **Eyebrow label** — **1–4 words**, ALL CAPS, set apart above the headline.
   A label, not a statement. Picked in strict priority order: **(1)** if the
   story is centrally about one specific company or institution, that company's
   or institution's name, spelled as it spells it — `OPENAI` · `ANTHROPIC` ·
   `BYTEDANCE` · `STANFORD`. **(2)** Only when no single company or institution
   is the story's centre (a policy story, a multi-company story, a
   research-field story), a plain topic label — `AI POLICY` · `OPEN SOURCE` ·
   `RESEARCH` · `ROBOTICS` · `FUNDING` · `AI & WORK`.
2. **Headline** — the story title, hyperlinked to the primary source.
   **7–12 words**, sentence case, **written in present tense** (states what's
   true now, newspaper-headline style, not "will happen" or "was happening").
   A reader must know what the story is from the headline alone. This exact
   text is reused verbatim as that story's line in "In today's briefing"
   above — no separate fragment is written.
3. **Image URL** — one supporting visual. `PLACEHOLDER` if not yet
   available. No credit line.
4. **`The brief:`** — then **~35–45 words** giving what happened. This is what
   a skimmer reads instead of the story, so it carries the single thing the
   story is about rather than a compressed version of everything below.
5. **`The details:`** — then a bulleted list: **4–5 bullets, each ~20–30
   words.** One fact per bullet — a specific, a figure, a caveat, a reaction,
   a piece of context. A bullet may run to more than one sentence, and often
   should. No bolding and no lead-in sub-label of any kind. A caveat or catch
   is carried inside the bullet with the fact it qualifies rather than broken
   out. Order: most concrete → most speculative.
6. **`Why it matters:`** — then **~45–60 words** on the significance: who's
   affected, what changes, and an honest caveat where there is one. Runs as a
   paragraph, not bullets. Not a restatement of the brief. It may end on a
   concrete open question, folded in as ordinary running text; never a bolded
   closer label, nothing set apart.

**Elements 4–6 run ~180–210 words per story.**

The three labels are identical on every story. That repetition is
structural — readers navigate by it.

**Slot skeleton:**

> [EYEBROW]
>
> [[Headline — 7–12 words, present tense](primary source URL)]
>
> PLACEHOLDER
>
> **The brief:** [~35–45 words carrying what the story is.]
>
> **The details:**
> - [Fact 1 — ~20–30 words.]
> - [Fact 2 — ~20–30 words.]
> - [Fact 3 — ~20–30 words.]
> - [Fact 4 — ~20–30 words.]
>
> **Why it matters:** [~45–60 words on the significance.]

### Inline links inside the story body

Besides the headline link, each story gets a handful of extra inline links —
ordinary words inside the running text of elements 4–6 that are hyperlinked to
a supporting source, the way a competitor issue might link the word "just" to
an article and the word "were" to an X post. These sit on inconspicuous words
(usually a small verb, e.g. "just", "were", "raised"), not on phrases, and
never duplicate the headline's link text or styling.

- **How many:** 2–4 per story. At least one in the brief and at least one
  somewhere in the details bullets; a third or fourth is fine — including
  optionally one in "why it matters" — when the story has that many distinct,
  strong sources to point to. Never add a link just to hit a number.
- **Where they can point:** whichever available source — official article,
  press article, or X post (official/CEO/individual, from step 3's doc) —
  most directly backs the specific claim the linked word sits next to. No
  fixed pairing of section-to-source-type; pick per sentence. Any of these can
  land in the brief, the details, or why it matters — no section is
  restricted to one source type.
- **No repeats:** the headline link and every inline link in a story point to
  different URLs from each other. Don't send a reader to the same place twice
  under different words.
- If a story's sources are thin (say, only one article and no qualifying X
  posts), 2 inline links using what's available is fine — don't invent a link
  target that isn't a real, relevant source for that story.
- **The outlet or post is never the sentence's subject.** No "The Decoder
  reports," "Reuters says," "according to TechCrunch." State the fact
  directly and let the hyperlink on an ordinary word carry the citation. It's
  about the messenger (press outlets, X posts), not the story's own subjects:
  naming a company or a recognised individual who is actually part of the
  story (OpenAI, Sam Altman) is unaffected.

### Surfacing X-post content, not just linking to it

At least one of a story's inline links must do more than sit on an
incidental word next to an article-sourced fact — it must be attached to
content that comes from an X post: a notable quote, reaction, or stat that the
post itself contributes, not something the official/press articles already
said. **Every one of the top 4 stories gets at least one of these**, drawn from
step 3's doc for that story.

- This can land in the brief, a details bullet, or why it matters —
  wherever it fits the story best, not fixed to one section.
- No special formatting, bolding, or bullet style is reserved for X-post
  material; it sits in the running text like anything else.
- Pick the most genuinely interesting or telling post available for that
  story (a sharp individual reaction, a notable CEO line, a surprising
  stat) — not just whichever post is easiest to fold in.
- **Naming the poster depends on who they are.** If the account is a
  widely-recognised figure (a company CEO, a well-known industry name — e.g.
  Elon Musk, Sam Altman), name them, and put the hyperlink on their name. If
  the account isn't someone a general reader would recognise, don't name
  them — just state what the post says or shows, with the link riding on an
  ordinary word instead. Official company accounts follow the same logic as an
  unrecognised individual: state the content, link an ordinary word, no need to
  spell out the handle.
- **Never frame it by the post itself**, even without naming an account —
  no "the most-viewed post said," "a popular reply argued," "the top
  comment claimed." State the post's content as a plain assertion; that it came
  from an X post lives only in the hyperlink, never in the sentence's subject.
- This is in addition to, not separate from, the 2–4 inline links above — it
  just means at least one of those links must be doing real content work, not
  only citation work.

### Sponsor slots — OPTIONAL (delete the whole block if no sponsor for that slot)

Sponsor blocks are optional slots, not a standing feature. There is currently
no pipeline step or input file that supplies sponsor copy, so in practice
delete both blocks every issue unless sponsor content has been supplied to you
outside the pipeline for that date. Never invent sponsor copy, and never leave
a sponsor block as an empty placeholder — if there's no content for it, remove
the block entirely.

Two possible slots: **Sponsor 1** goes after Story 1; **Sponsor 2** goes after
Story 3.

- Sponsor eyebrow: e.g. "Together with [Sponsor]"
- Headline
- Image URL (or `PLACEHOLDER`)
- The brief: 1 paragraph
- Bullet list lead-in (e.g. "With [Sponsor], you get:") + bullets
- Closing line with CTA link

Reshape only the sponsor's provided claims — never add product claims of your
own.

Order: Story 1 → Sponsor 1 → Story 2 → Story 3 → Sponsor 2 → Story 4.

---

## 3. Quick hits

### Trending AI Tools

**Draft 1 does not fill this section.** The tools are inserted by a later
step, so the draft-1 step keeps the section heading in its position and puts
the single word `PLACEHOLDER` on its own line underneath, then moves on. That
exact token, not a described one — never a bracketed note explaining that tools
are coming, since the draft carries nothing addressed to a human. Do not pick
tools, do not go looking for them, and do not write bullets here.

When filled (by step 6, folded in by step 10): a single bulleted list of **4
tools**. Each bullet is one line: the tool name in bold hyperlinked to its
reference link, a separator, then a description of ~8–12 words covering what
the thing is and who makes it — not why it matters or how it was received.

### Everything else in AI today

The section heading `Everything else in AI today`, then every story step 4 did
not feature, in the order step 4 lists them.

One bulleted list, **one bullet per story** — typically **5–8 bullets**.

Each bullet runs **~20–30 words** and is built the same way:

- the **subject in bold** — the company, person or organisation acting;
- the **action as a hyperlink** to the source;
- the rest carrying the substance: what happened, how much, and the one detail
  that makes it worth a line.

One story per bullet, one thing per story. These are the stories that did not
earn a full block, so a bullet that needs three facts to make sense is a bullet
that picked the wrong fact.

Order by descending importance. No sub-headings, no images, no per-story
labels, no "why it matters" here. A story that needs a full block belonged in
the featured section.

**Slot skeleton:**

> - **[Subject]** [[action](URL)] [rest of the bullet — what happened, how
>   much, and the detail that earns the line. ~20–30 words total.]

---

## 4. Community — OPTIONAL (delete this whole block if nothing for here)

### Community AI workflow

- Reader name and location: e.g. "Jeremy R. in Alberta, Canada"
- Quote (one or more paragraphs, in quotation marks)
- Closing CTA link text + URL

---

## 5. Highlights: News, guides & events — OPTIONAL (delete this whole block if nothing for here)

A list of links, one per line: lead-in text, then a hyperlink. Typically
**3–5 entries**.

---

## Length at a glance

Targets, not limits — see "What is fixed, and what flexes" above. All figures
are word counts; none of them prescribe a number of sentences, and none of them
prescribe a number of facts.

| Section | Target |
|---|---|
| Opening briefing | 75–90 words (2 paragraphs) |
| In today's briefing | 5 lines; lines 1–4 = each story's headline verbatim (7–12 words) |
| Each featured story (elements 4–6) | 180–210 words |
| Featured section, all 4 stories | ~720–840 words |
| Sponsor blocks | optional, deleted by default |
| Trending AI Tools | set by step 6/10, not step 5 |
| Everything else | 5–8 bullets, 20–30 words each |
| Community | optional, length set by the quote supplied |
| Highlights | optional, 3–5 entries |
| **Issue total (written by step 5)** | **~1,000–1,200 words** |

The issue total covers the sections the drafting step writes (Opening
briefing, In today's briefing, Featured stories, Everything else). Trending AI
Tools, Community, Highlights, and any sponsor content sit outside that
estimate.

---

## Output format

Deliver the draft as **one markdown file containing the newsletter and nothing
else.** The file is handed to another system, so every line in it must be
publishable copy.

Nothing addressed to a human belongs in the file: no note at the top, no
commentary before or after, no questions, no flags, no bracketed markers about
missing facts or missing links, no reasoning about choices made. Anything you
need to tell the user goes in the chat reply.

The one exception is `PLACEHOLDER`, which is not a note — it is a token a later
step replaces with an image URL, and it must appear exactly as written wherever
an image belongs and no URL exists yet.

Links are written inline as `[clickable text](URL)`. Where a link would belong
but no URL was provided, leave the words unlinked rather than inventing one.

---

## Pre-send checklist

Structural checks only. Nothing here judges how the issue reads — that is the
voice guide's business, and it is not this file's to grade.

**Shape**
1. All five sections present and in order; optional blocks either filled or
   deleted outright, never left as placeholders (except Trending AI Tools,
   which is a deliberate placeholder in draft 1).
2. Four featured stories, each with the same six elements in the same order.
3. Every fixed string from "Fixed labels" appears verbatim.
4. Each slot lands near its word target. Do not check sentence counts or fact
   counts — this file sets neither.

**Formatting**
5. No emojis anywhere in the issue.
6. Inside featured stories, the only bold text is the three story labels — no
   bolded figures, no sub-labels, no closer label.
7. Every headline is present tense, and matches its "On today's mind" line
   word for word.
8. Eyebrow labels follow the priority order: company or institution name
   first, plain topic label otherwise.

**Sourcing**
9. Each featured story carries 2–4 inline links on ordinary words, all
   pointing to different URLs, none duplicating the headline link.
10. Each featured story surfaces genuine X-post content somewhere in its body.
11. No press outlet or X post is the subject of a sentence, and no bullet
    exists solely to disclaim the sourcing chain.

**Substance**
12. Every fact, number, name and date traces back to the research doc. Nothing
    was invented to cover a gap.
13. Every figure, caveat, hedge and attribution that made it into the draft
    arrived intact, and still sits with the claim it qualifies. Material left
    out of the issue entirely is not a defect — see "The input".
