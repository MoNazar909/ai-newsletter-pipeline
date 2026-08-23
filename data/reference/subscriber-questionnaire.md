# Subscriber Questionnaire Flow

Post-subscribe question flow: after someone subscribes to the newsletter, they're
redirected here before landing on the site. Purpose: collect subscriber profile data
(job title, company, etc.) to support future sponsorship pitches to AI companies.

Tool it will be built in (Typeform, beehiiv signup flow, or other) — not decided yet,
separate conversation. This document is the structure/content spec only: what pages
exist, in what order, and what's on each one. Built page by page as provided.

---

## Page 1

- Progress bar at top (e.g. "1 of 9" style, fills in as user advances)
- Logo (Informed Minds AI logo)
- Below logo: publication name text, e.g. "You're officially subscribed to Informed Minds AI!" (same style/placement as competitor reference, text swapped to our brand)
- Subheading text: "Check spam folder if you haven't received the welcome email and follow the 3 quick steps in the email to make sure all future emails go to your inbox"
- Question (no subheading below it): **How would you rate your AI skills right now?**
- Three answer options (multiple choice, single-select):
  - **Beginner** — I've heard of ChatGPT but haven't really used AI tools
  - **Intermediate** — I use AI tools occasionally but feel like I'm scratching the surface
  - **Advanced** — I use AI daily and want to build workflows or automations with it

---

## Page 2

- Progress bar at top (e.g. "4 of 9" style)
- Question (no subheading): **What area of work should we focus your AI learning on?**
- Answer options — grid layout, each with a small icon, single-select (exact text/order, left column then right column, top to bottom):
  1. Coding
  2. Marketing
  3. Content creator
  4. Educator
  5. Business ops
  6. Sales
  7. Finance
  8. Design
  9. Healthcare
  10. Consulting
  11. Government
  12. Data analysis
  13. Project management
  14. Legal
  15. Recruiting / HR
  16. Student
- Back button at bottom (left-aligned, "← Back")

---

## Page 3

- Progress bar at top (e.g. "5 of 9" style)
- Question (no subheading): **What best describes your role?**
- Answer options — vertical list, each with a small icon, single-select (exact text/order):
  1. Founder
  2. C-Suite
  3. Director/VP
  4. Mid or entry level
  5. Student or intern
  6. Other
- Back button at bottom (left-aligned, "← Back")

---

## Page 4

- Progress bar at top (e.g. "6 of 9" style)
- Question (no subheading): **Which AI tools are you already paying for?**
- Answer options — grid layout, each with a small brand icon, multi-select (exact text/order, left column then right column, top to bottom):
  1. ChatGPT
  2. Microsoft Copilot
  3. Gemini
  4. Claude
  5. Perplexity
  6. Midjourney
  7. Zapier
  8. n8n
  9. NotebookLM
  10. Cursor
  11. KLING
  12. HeyGen
  13. Runway
  14. Notion AI
  15. ElevenLabs
  16. Canva AI
  17. Lovable
  18. None yet
- "Continue" button below options (primary/purple, full width) — needed since this is multi-select, not auto-advance
- Back button at bottom (left-aligned, "← Back")

---

## Page 5

- Progress bar at top (continuing "X of 9" sequence)
- Question (no subheading): **What company do you work for?**
- Single text input field, with placeholder text inside (style: light grey placeholder text, same look as reference pic's "First name" field) — exact placeholder wording not yet specified, suggest "Company name" as default unless you want different text
- "Continue" button below field (primary/purple, full width) — greyed out/disabled by default, becomes active/pressable once the user types something in the field
- Back button at bottom (left-aligned, "← Back") — consistent with prior pages, not shown in reference pic but assume same pattern unless you say otherwise

---

## Page 6

- Progress bar at top (final "9 of 9" style — last question)
- Question (no subheading): **What should we call you?**
- Single text input field, placeholder text: "Full name" (same light-grey placeholder style as reference pic, "First name" swapped for "Full name")
- Button below field (primary/purple, full width): **"Finish"** — greyed out/disabled by default, becomes active once the user types something in the field. Labeled "Finish" rather than "Continue" since this is the last question in the flow.

---

## Page 7 — Final / closing screen

*(Content brief was provided by you; wording, ordering, and copy below are Claude's — open to edits.)*

- Logo (Informed Minds AI logo), consistent with page 1
- Headline: **"You're all set, {first name}."** (dynamically inserts the name captured on Page 6)
- Body copy, in order:
  1. "Quick thing first: if you haven't gotten your welcome email yet, check your spam folder and follow the 3 steps inside it — that's what keeps every future issue landing in your inbox instead of getting buried."
  2. "From here, your daily email is built around what you just told us — tailored to your skill level, your role, and the tools you actually use. No generic AI hype, just what's useful for you."
  3. "Informed Minds AI is 100% free, and it's staying that way. Behind the scenes, our team puts in 20+ hours a day, combined, making sure what lands in your inbox is worth your 5 minutes."
  4. "Here's how we keep it free: we vet every sponsor ourselves and only feature tools we'd genuinely recommend. When something in your inbox catches your eye, clicking through is what keeps the lights on — so if you're one of our savvy subscribers, we'd really appreciate it."
- Button (primary/purple, full width): **"Browse the archive"** — links to the site's `/archive` page
- No back button (flow is complete, nothing left to correct)

**Ordering logic:** deliverability instruction first (functional, don't want it lost further down), then the personalization payoff (reward for completing the quiz), then the free/effort trust-builder, then the sponsor-click ask last — since the ask lands better once trust is established, not before.

---
