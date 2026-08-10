# Informed Minds AI — Newsletter Structure & Content Template
*v2.0 · August 2026 · Supersedes the unversioned `newsletter-structure.md` — absorbs every newsletter-specific rule that used to live in the writing system, now that the voice guide (v3+) is medium-agnostic.*

---

**HOW TO USE THIS FILE.** Pair it with the highest-versioned
`informed-minds-ai-writing-system-v*.md` in this folder. That file decides how
the issue *sounds* — voice, humor. This file decides
what the issue *is* — which sections exist, in what order, how long each runs,
and the exact literal copy of every fixed label.

The voice guide knows nothing about the newsletter by design, so **every
newsletter-specific string lives here**, not there. Where the two files appear
to disagree, this one wins on shape and wording-of-labels; the voice guide wins
on tone and style.

For every link, write it as `[clickable text](URL)`. For every image, give a
direct image URL, or write `PLACEHOLDER` if none exists yet — which is the
normal case at draft-1 time, since article images aren't generated until step
8 and hosted until step 9, both of which run after step 5.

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
- no emojis anywhere in the issue.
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

**Flexible — the lengths.** Every word count, sentence count and bullet count
below is a target taken from what a good issue looks like, not a limit. Treat
each as the centre of a range and let the material decide. A story with four
solid facts gets four bullets, not a padded fifth. A "why it matters" that
lands in one sentence stays one sentence. Roughly ±20% is unremarkable, and a
bigger departure is fine when the story earns it.

Padding to reach a number is always the wrong call, and so is cutting
something substantial to stay under one. If a story keeps pulling well past
its target, that is worth telling the user about — it usually means the story
deserved a different slot.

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
library, and no `Worth watching:` closer. Every details bullet is a plain
sentence.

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

Two short paragraphs, **75–90 words total**, opening with `Good morning,
minds.`

- **Paragraph 1 — ~40–50 words.** Opens the issue and frames the day's
  through-line: the tension, theme or open question that ties the day's news
  together. Ends by pointing at why today puts that question to the test.
  This is the voice's daily showcase — the paragraph readers screenshot.
- **Paragraph 2 — ~30–40 words.** The lead story in a single beat: what
  happened and why it is the biggest thing in the issue. No supporting
  detail — the featured section carries that.

Nothing else belongs here.

### In today's briefing

The lead-in `On today's mind:` then a preview of the issue, one line per
story, in the order stories appear further down. **5 lines in a typical
issue**:

- **Lines 1–4** — one per featured story, in the same order they appear in
  the featured section. Each line is that story's headline, reused verbatim
  (same words, same past tense) — not a separately written fragment.
- **Line 5** — a single catch-all for the remaining stories: a count plus a
  gesture at their range, in the shape of `Plus: {N} more stories, and more.`

**Shape and tone (invented example):**

> Good morning, minds. OpenAI spent the week telling regulators it wants rules,
> then shipped a model that makes the old rules look quaint — the corporate
> version of asking for a curfew on your way out the window.
>
> Today's lead: Meta open-sourced an agent toolkit good enough that even
> skeptics are downloading it.
>
> **On today's mind:**
> - OpenAI courted regulators while shipping faster
> - Meta open-sourced its agent toolkit
> - A 2-person lab topped the coding benchmarks
> - A DeepMind model folded RNA in seconds
> - Plus: 6 more stories, and more.

---

## 2. Featured stories (top 4)

The section heading `THE BIG STORIES`, then **4 story blocks**, in the order
step 4 supplies them, with two optional sponsor slots interspersed as shown
below.

### Story block — same shape for all 4 stories

1. **Eyebrow label** — **1–4 words**, ALL CAPS, set apart above the headline.
   Not a sentence, and **never wordplay or a pun**. Picked in strict priority
   order: **(1)** if the story is centrally about one specific company or
   institution, that company's or institution's name, spelled as it spells it
   — `OPENAI` · `ANTHROPIC` · `BYTEDANCE` · `STANFORD`. **(2)** Only when no
   single company or institution is the story's centre (a policy story, a
   multi-company story, a research-field story), a plain topic label —
   `AI POLICY` · `OPEN SOURCE` · `RESEARCH` · `ROBOTICS` · `FUNDING` ·
   `AI & WORK`.
2. **Headline** — the story title, hyperlinked to the primary source.
   **7–12 words**, sentence case, **written in past tense** (what happened,
   not what's happening). Clear first, witty when it's free: a reader must
   know what the story is from the headline alone. This exact text is reused
   verbatim as that story's line in "In today's briefing" above — no separate
   fragment is written.
3. **Image URL** — one supporting visual. `PLACEHOLDER` if not yet
   available. No credit line.
4. **`The brief:`** — then **one sentence of ~35–45 words** giving what
   happened, in full. This is the sentence a skimmer reads instead of the
   story. Two openings: (a) the straight news lead, or (b) the
   apt-comparison setup, with the news landing by the end — use (b) in at
   most 2 of the 4 stories. Front-load the surprise either way.
5. **`The details:`** — then a bulleted list: **4–5 bullets, each one
   sentence of ~20–30 words.** One fact per bullet — specifics, figures,
   caveats, reactions, context. Plain sentences, no bolding and no lead-in
   sub-label of any kind. If a bullet needs to flag a caveat or a catch, say
   so in the sentence itself. Order: most concrete → most speculative. Each
   bullet stands alone, so a reader can stop after any one of them.
6. **`Why it matters:`** — then **one short paragraph of ~45–60 words**,
   usually two sentences and one if it lands in one. Who's affected, what
   changes, one honest caveat when there is one — the significance, not a
   restatement of the brief. It may end on a concrete open question, folded
   into the paragraph as an ordinary sentence; never a bolded closer label,
   nothing set apart.

**Elements 4–6 run ~180–210 words per story.**

The three labels are identical on every story. That repetition is
structural — readers navigate by it.

**Full invented example — facts fabricated, shape and tone only:**

> DEEPMIND
> [DeepMind's new model folded RNA in seconds](URL)
>
> PLACEHOLDER
>
> **The brief:** Structural biologists have spent entire PhDs working out how a
> single RNA molecule folds. DeepMind's new AlphaFold-R does it in about a
> minute, and it's free for academic labs starting next month.
>
> **The details:**
> - The model hits 91% accuracy on benchmark structures, up from 62% for the
>   previous best method.
> - Predictions that took wet labs 3–6 months now run in under a minute on a
>   single GPU.
> - DeepMind says pharma partners are already screening drug targets with it,
>   though those results aren't public.
> - Commercial licenses are "coming later this year," with pricing
>   unannounced.
>
> **Why it matters:** RNA is where a huge share of next-generation medicine is
> headed, from vaccines to cancer therapies, and structure prediction has been
> the bottleneck. If the accuracy holds up outside the benchmark, the slowest
> step in that pipeline just got roughly a thousand times faster. Whether the
> free tier survives contact with the business model is still an open question.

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
  directly and let the hyperlink on an ordinary word carry the citation —
  the voice guide's attribution rules govern this. It's about the messenger
  (press outlets, X posts), not the story's own subjects: naming a company
  or a recognised individual who is actually part of the story (OpenAI,
  Sam Altman) is unaffected.

### Surfacing X-post content, not just linking to it

At least one of a story's inline links must do more than sit on an
incidental word next to an article-sourced fact — it must be attached to a
sentence or bullet whose actual content comes from an X post: a notable
quote, reaction, or stat that the post itself contributes, not something the
official/press articles already said. **Every one of the top 4 stories gets
at least one of these**, drawn from step 3's doc for that story.

- This can land in the brief, a details bullet, or why it matters —
  wherever it fits the story best, not fixed to one section.
- Write it in the same plain-prose style as the surrounding text — no special
  formatting, bolding, or bullet style reserved for X-post-sourced material;
  it should read like any other sentence in the section.
- Pick the most genuinely interesting or telling post available for that
  story (a sharp individual reaction, a notable CEO line, a surprising
  stat) — not just whichever post is easiest to fold in.
- **Naming the poster depends on who they are.** If the account is a
  widely-recognised figure (a company CEO, a well-known industry name — e.g.
  Elon Musk, Sam Altman), name them, and put the hyperlink on their name. If
  the account isn't someone a general reader would recognise, don't name
  them — just state what the post says or shows, with the link riding on an
  ordinary word in that sentence instead (as with "were" in the example).
  Official company accounts follow the same logic as an unrecognised
  individual: state the content, link an ordinary word, no need to spell out
  the handle.
- **Never frame it by the post itself**, even without naming an account —
  no "the most-viewed post said," "a popular reply argued," "the top
  comment claimed." State the post's content as a plain assertion in the
  sentence; that it came from an X post lives only in the hyperlink, never in
  the sentence's subject.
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

Reshape only the sponsor's provided claims — never add product claims. Same
clarity, straighter delivery.

Order: Story 1 → Sponsor 1 → Story 2 → Story 3 → Sponsor 2 → Story 4.

---

## 3. Quick hits

### Trending AI Tools

**Draft 1 does not fill this section.** The tools are inserted by a later
step, so the draft-1 step leaves the slot empty — keep the section heading in
its position, with a clearly marked empty placeholder under it, and move on.
Do not pick tools, do not go looking for them, and do not write bullets here.

When filled (by step 6, folded in by step 10): a single bulleted list of **4
tools**. Each bullet is one line: the tool name in bold hyperlinked to its
reference link, a separator, then a description of ~8–12 words (what it is
and who makes it). No hype adjectives — the description *is* the pitch: what
the thing is and who makes it, not why it matters or how it was received.

### Everything else in AI today

The section heading `Everything else in AI today`, then every story step 4 did
not feature, in the order step 4 lists them.

One bulleted list, **one bullet per story** — typically **5–8 bullets**.

Each bullet is **one sentence of ~20–30 words**, built the same way:

- the **subject in bold** — the company, person or organisation acting;
- the **action as a hyperlink** to the source;
- the rest of the sentence carrying the substance: what happened, how much,
  and the one detail that makes it worth a line.

Order by descending importance. Up to 2 items may carry a dry tag at the end;
the rest play it straight. No sub-headings, no images, no per-story labels, no
"why it matters" here. A story that needs more than a sentence belonged in the
featured section.

Invented examples of the register:

> - **Mistral** released Codestral-2, a 22B coding model it claims beats rivals
>   five times its size on real-repo tasks.
> - **Figure** reportedly raised $1.2B at a $12B valuation to scale humanoid
>   production, its third raise in 18 months. The robots remain unbothered.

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


**Scope guard:** Informed Minds is an AI briefing with personality, not a
business digest. No markets tickers, no lifestyle recommendations, no
world-news roundups, and no sections beyond what this document defines. Story
selection and ranking happen upstream — the drafting step writes what it's
given rather than re-picking the lineup.

---

## Length at a glance

Targets, not limits — see "What is fixed, and what flexes" above.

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

Deliver the draft as **one markdown file** and nothing else — no commentary
before or after. If the inputs had gaps, a single `NOTE TO MO:` line may sit at
the very top.

Links are written inline as `[clickable text](URL)`. Where a link belongs but
no URL was provided, mark `[link: add source URL]` rather than inventing one.

---

## Pre-send checklist

Run this before saving the draft. The voice guide has its own sound test for
tone; these are the structural ones.

**Shape**
1. All five sections present and in order; optional blocks either filled or
   deleted outright, never left as placeholders (except Trending AI Tools,
   which is a deliberate placeholder in draft 1).
2. Four featured stories, each with the same six elements in the same order.
3. Every fixed string from "Fixed labels" appears verbatim.

**Formatting**
4. No emojis anywhere in the issue.
5. Inside featured stories, the only bold text is the three story labels — no
   bolded figures, no sub-labels, no closer label.
6. Every headline is past tense, and matches its "On today's mind" line word
   for word.
7. Eyebrow labels follow the priority order: company/institution name first,
   plain topic label otherwise, never a pun.

**Sourcing**
8. Each featured story carries 2–4 inline links on ordinary words, all
   pointing to different URLs, none duplicating the headline link.
9. Each featured story surfaces genuine X-post content in at least one
   sentence or bullet.
10. No sentence has a press outlet or an X post as its subject, and no bullet
    exists solely to disclaim the sourcing chain.

**Substance**
11. Every fact, number, name and date traces back to the research doc; gaps
    flagged with `[NEEDS FACT: …]`.
12. No voice edit dropped a figure, caveat, hedge, or attribution from the
    research.
