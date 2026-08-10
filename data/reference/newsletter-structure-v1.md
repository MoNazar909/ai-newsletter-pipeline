# Informed Minds AI — Newsletter Structure & Content Template

This document defines both the SHAPE of the newsletter (which sections appear,
in what order, which elements each section contains, how long each element
runs) and the concrete fill-in-the-blank template for each element.

**It deliberately does not specify wording.** Section names, label text,
greetings, phrasing, and tone are all decided by the voice guide — the
highest-versioned `informed-minds-ai-writing-system-v*.md` in this folder.
Wherever this document says "a label", "a heading" or "a lead-in", it means a
slot for the voice guide to fill — never literal text to copy.

For every link, write it as `[clickable text](URL)`. For every image, give a
direct image URL, or write `PLACEHOLDER` if none exists yet — which is the
normal case at draft-1 time, since article images aren't generated until step
8 and hosted until step 9, both of which run after step 5.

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
- no emojis anywhere in the issue — not in headlines, section headings,
  bullets, or anywhere else;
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

## Sponsors

Sponsor blocks are optional slots, not a standing feature. There is currently
no pipeline step or input file that supplies sponsor copy, so in practice
delete both sponsor blocks every issue unless sponsor content has been
supplied to you outside the pipeline for that date. Never invent sponsor
copy, and never leave a sponsor block as an empty placeholder — if there's no
content for it, remove the block entirely.

## Section order

1. **Opening briefing + today's briefing**
2. **Featured stories** — the top 4, with two optional sponsor slots between
   them
3. **Quick hits** — Trending AI Tools *(filled by a later step)* + Everything
   else
4. **Community** *(optional)*
5. **Highlights: News, guides & events** *(optional)*

Sections 1, 2 and 4 (Quick hits' "Everything else" half) are written by the
drafting step. The Trending AI Tools half of section 3 is inserted downstream
— the drafting step leaves it as an empty placeholder in its position and
never invents content for it.

---

## 1. Opening briefing + today's briefing

### Opening briefing

Two short paragraphs, **75–90 words total**.

- **Paragraph 1 — ~40–50 words.** Opens the issue and frames the day's
  through-line: the tension, theme or open question that ties the day's news
  together. Ends by pointing at why today puts that question to the test.
  Whether it carries a greeting, and what that greeting looks like, is the
  voice guide's call.
- **Paragraph 2 — ~30–40 words.** The lead story in a single beat: what
  happened and why it is the biggest thing in the issue. No supporting
  detail — the featured section carries that.

Nothing else belongs here.

### In today's briefing

A numbered preview of the issue, one line per story, in the order stories
appear further down. **5 lines in a typical issue**:

- **Lines 1–4** — one per featured story, in the same order they appear in
  the featured section. Each line is that story's headline, reused verbatim
  (same words, same past tense) — not a separately written fragment.
- **Line 5** — a single catch-all for the remaining stories: a count plus a
  gesture at their range.

---

## 2. Featured stories (top 4)

A section heading named by the voice guide (e.g. "LATEST DEVELOPMENTS"), then
**4 story blocks**, in the order step 4 supplies them, with two optional
sponsor slots interspersed as shown below.

### Story block — same shape for all 4 stories

1. **Eyebrow label** — **1–4 words**, set apart above the headline (small
   caps or uppercase). Not a sentence. Picked in priority order: if the story
   is centrally about one specific company or institution, use that
   company's or institution's name; otherwise use a plain topic label (e.g.
   AI POLICY, OPEN SOURCE, RESEARCH). No wordplay either way — see the voice
   guide for the exact wording rule.
2. **Headline** — the story title, hyperlinked to the primary source.
   **7–12 words**, written in past tense (what happened, not what's
   happening). This exact text is reused verbatim as that story's line in
   "In today's briefing" above — no separate fragment is written.
3. **Image URL** — one supporting visual. `PLACEHOLDER` if not yet
   available. No credit line.
4. **The briefing** — a bolded lead-in label, then **one sentence of ~35–45
   words** giving what happened, in full. This is the sentence a skimmer
   reads instead of the story.
5. **The details** — a bolded lead-in label, then a bulleted list: **4–5
   bullets, each one sentence of ~20–30 words.** One fact per bullet —
   specifics, figures, caveats, reactions, context. Each bullet stands alone,
   so a reader can stop after any one of them.
6. **Why it matters** — a bolded lead-in label, then **one short paragraph of
   ~45–60 words**, usually two sentences and one if it lands in one. The
   significance, not a restatement of the briefing. It ends on an implication
   or on what to watch next.

**Elements 4–6 run ~180–210 words per story.**

The three lead-in labels in elements 4, 5 and 6 are named by the voice guide,
and are the *same three labels on every story*. That repetition is
structural — readers navigate by it. The wording of the labels is not.

### Inline links inside the story body

Besides the headline link, each story gets a handful of extra inline links —
ordinary words inside the running text of elements 4–6 that are hyperlinked to
a supporting source, the way a competitor issue might link the word "just" to
an article and the word "were" to an X post. These sit on inconspicuous words
(usually a small verb, e.g. "just", "were", "raised"), not on phrases, and
never duplicate the headline's link text or styling.

- **How many:** 2–4 per story. At least one in the briefing and at least one
  somewhere in the details bullets; a third or fourth is fine — including
  optionally one in "Why it matters" — when the story has that many distinct,
  strong sources to point to. Never add a link just to hit a number.
- **Where they can point:** whichever available source — official article,
  press article, or X post (official/CEO/individual, from step 3's doc) —
  most directly backs the specific claim the linked word sits next to. No
  fixed pairing of section-to-source-type; pick per sentence. Any of these can
  land in the briefing, the details, or why it matters — no section is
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
  see the wording rule in the voice guide. This is about the messenger
  (press outlets, X posts), not the story's own subjects: naming a company
  or a recognised individual who is actually part of the story (OpenAI,
  Sam Altman) is unaffected and still follows the attribution rule in the
  voice guide.

### Surfacing X-post content, not just linking to it

At least one of a story's inline links must do more than sit on an
incidental word next to an article-sourced fact — it must be attached to a
sentence or bullet whose actual content comes from an X post: a notable
quote, reaction, or stat that the post itself contributes, not something the
official/press articles already said. **Every one of the top 4 stories gets
at least one of these**, drawn from step 3's doc for that story.

- This can land in the briefing, a details bullet, or why it matters —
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
  sentence, exactly like the "were" example above; that it came from an X
  post lives only in the hyperlink, never in the sentence's subject.
- This is in addition to, not separate from, the 2–4 inline links above — it
  just means at least one of those links must be doing real content work, not
  only citation work.

### Sponsor slots — OPTIONAL (delete the whole block if no sponsor for that slot)

Two possible slots: **Sponsor 1** goes after Story 1; **Sponsor 2** goes after
Story 3. See "Sponsors" above — both are deleted by default.

- Sponsor eyebrow: e.g. "Together with [Sponsor]"
- Headline
- Image URL (or `PLACEHOLDER`)
- The briefing: 1 paragraph
- Bullet list lead-in (e.g. "With [Sponsor], you get:") + bullets
- Closing line with CTA link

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
and who makes it).

### Everything else in AI today

A section heading named by the voice guide, then every story step 4 did not
feature, in the order step 4 lists them.

One bulleted list, **one bullet per story** — typically **5–8 bullets**.

Each bullet is **one sentence of ~20–30 words**, built the same way:

- the **subject in bold** — the company, person or organisation acting;
- the **action as a hyperlink** to the source;
- the rest of the sentence carrying the substance: what happened, how much,
  and the one detail that makes it worth a line.

No sub-headings, no images, no per-story labels, no "why it matters" here. A
story that needs more than a sentence belonged in the featured section.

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

The issue total covers the sections step 5 writes (Opening briefing, In
today's briefing, Featured stories, Everything else). Trending AI Tools,
Community, Highlights, and any sponsor content sit outside that estimate.
