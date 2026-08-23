# Subscriber Questionnaire — Custom Build Plan

Companion to `subscriber-questionnaire.md` (the content/structure spec). This document
is the engineering plan for building it as a custom-hosted flow instead of Typeform or
beehiiv's native Survey feature, so that each answer writes to the subscriber's beehiiv
record immediately (not just on final submit) — meaning a partial completion still saves
whatever was answered.

Confirmed technical foundation (verified against beehiiv's own docs, not assumed):
- Endpoint: `PUT https://api.beehiiv.com/v2/publications/{publicationId}/subscriptions/{subscriptionId}`
- Required scope: `subscriptions:write`
- Request body accepts `custom_fields: [{ name, value, delete }]`
- `value` can be a string, number, boolean, **or list of strings** — meaning true
  multi-select is possible for Q2 and Q4 with a custom build (not possible on
  beehiiv-native Surveys, which only support single-answer question types)
- API access confirmed included on the Scale plan (not Max-only, per beehiiv's official
  pricing page)
- Custom fields already exist from the earlier build attempt and can be reused as-is:
  AI Skill Level, AI Learning Focus Area, Role, Paid AI Tools, Company, Full Name

---

## Phase 0 — Decisions needed before starting

- [x] Domain confirmed: `quiz.informedmindsai.com` — live, DNS + SSL active
- [ ] Generate a beehiiv API key with `subscriptions:write` scope (Settings → Integrations
      → API in the beehiiv dashboard) and share it securely — Claude cannot generate this.
      Note: this is a *separate* credential from the Cloudflare API token — this one is
      what our backend function uses to actually call beehiiv's REST API
- [ ] Confirm Q2 and Q4 should become true multi-select (checkboxes) now that a custom
      build removes beehiiv-native Survey's single-answer-only limitation
- [ ] Decide the security posture: accept passing the subscriber identifier via a plain
      URL parameter (low risk given this is marketing/profile data, not sensitive PII or
      financial data), or add a lightweight signed-token check so the parameter can't be
      guessed/tampered with to edit someone else's record

## Phase 1 — Verify the redirect mechanism (DONE)

- [x] Confirmed live, 2026-08-20: beehiiv's signup flow redirect appends three URL
      parameters: `email` (plain address), `sid` (a raw UUID), and `subscriber_id`
      (a different UUID — appears to be a person-level ID, not the one we need).
- [x] Confirmed `sid`, prefixed with `sub_`, is the real subscription ID — verified
      directly against `sub_2242565a-b48a-4276-acfd-fa590d8f7999` resolving to the
      correct subscriber. **This is the identifier the frontend will read from the URL
      and send to our backend function on every step.**
- Infrastructure stood up during this phase (ahead of Phase 2, since it was needed to
  run this test): Cloudflare Pages project `quiz-informedmindsai`, live at
  `https://quiz.informedmindsai.com` (custom domain fully active — CNAME + SSL
  verified). Local code lives in `subscriber-flow/` in this repo (`public/` for the
  diagnostic page currently deployed there, `functions/` created but still empty).
  Credentials (`CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`) are in `.env`.
- The publication's "Default Signup Flow" is currently pointed at
  `https://quiz.informedmindsai.com/` (the diagnostic page) rather than the old
  beehiiv-native survey — intentional for testing, will be swapped to the real wizard
  once it's built.

## Phase 2 — Set up hosting infrastructure (DONE, done early during Phase 1)

- [x] Host: Cloudflare Pages (chosen to reuse the existing Cloudflare account already
      used for R2/PDF hosting)
- [x] Project created: `quiz-informedmindsai`, code lives in `subscriber-flow/` in this
      repo, deployed via `wrangler pages deploy` (direct CLI deploy for now — GitHub
      auto-deploy-on-push to `main` is a later upgrade, needs a one-time OAuth
      connection in Cloudflare's dashboard that only the user can do)
- [x] Custom domain `quiz.informedmindsai.com` attached and fully active
- [ ] Store the beehiiv API key (once generated, see Phase 0) as a Cloudflare Pages
      environment variable/secret — not done yet, blocked on that key existing

## Phase 3 — Build the backend API proxy (DONE)

- [x] Built `subscriber-flow/functions/save-answer.js` — a Cloudflare Pages Function at
      `/save-answer`. Accepts `{ sid, fieldName, value }`, prefixes `sid` with `sub_` if
      needed, calls beehiiv's `PUT /v2/publications/{pubId}/subscriptions/{subscriptionId}`
      with the server-side `BEEHIIV_API_KEY` (set as a Pages secret, never exposed to the
      browser), returns `{ success: true/false }`.
- [x] Deployed and tested end-to-end against the live domain: POST to
      `https://quiz.informedmindsai.com/save-answer` correctly wrote a `Company` value
      onto the test subscriber, confirmed via `get_subscription` afterward.

## Phase 4 — Build the frontend wizard (DONE)

- [x] Built `subscriber-flow/public/index.html` — all 7 steps as one single-page app,
      styled to match the Typeform reference (purple accent, icon-grid cards, progress
      bar, selected-state highlighting), mobile responsive
- [x] Reads `sid` from the URL on load
- [x] Each answer fires a `fetch()` to `/save-answer` immediately; single-select
      questions auto-advance on click, multi-select ones show an explicit Continue
      button (matches the reference behavior)
- [x] Page 7 (closing) is static, personalizes the headline with the captured first name

## Phase 5 — Real multi-select for Q2 and Q4 (DONE)

- [x] Implemented as toggleable cards (not radio buttons) for Work Area and Paid AI
      Tools specifically
- [x] Verified end-to-end: arrays like `["Coding","Marketing"]` and
      `["ChatGPT","Claude","Cursor"]` land correctly on the subscriber record

### Field-name reconciliation (found and fixed during testing)

The custom fields in the beehiiv account had drifted from what was originally built —
apparently edited manually in the dashboard at some point (Role and AI Skill(s) Level
were deleted and recreated as plain `TEXT` fields, with the skill-level field renamed to
plural "AI Skills Level"). This caused silent write failures — beehiiv returns HTTP 200
even when a value doesn't match, so it looked successful until checked. Current
authoritative field set (confirmed 2026-08-20, matches the frontend now):

| Field (display name) | Internal name | Kind |
|---|---|---|
| AI Skills Level | `ai_skills_level` | string |
| Role | `role` | string |
| Full Name | `full_name` | string |
| Company | `company` | string |
| Paid AI Tools | `paid_ai_tools` | list |
| AI Learning Focus Area | `ai_learning_focus_area` | list |

All 6 confirmed working via a full end-to-end test against the live deployed function.

## Phase 6 — End-to-end test

- [ ] Walk through all 6 questions with a real or disposable test subscriber
- [ ] Deliberately abandon partway through at least once to confirm partial answers
      actually persisted
- [ ] Verify each field landed correctly on the subscriber record in beehiiv

## Phase 7 — Go live

- [ ] Update the real beehiiv Signup Flow's "Redirect to URL" step to point to the new
      hosted page
- [ ] Assign that signup flow to the live Subscribe form
- [ ] Publish the changes in beehiiv

## Phase 8 — Cleanup

- [ ] Archive the now-unused native beehiiv survey ("Tell us about yourself",
      id dae8f621-c65e-4885-9a2f-e79908440571) since it's being replaced by this build
- [ ] Decide on the orphaned "AI Skill Level (unused - replaced by detailed version)"
      custom field — it can't be deleted via the API, would need to be removed from the
      beehiiv dashboard directly if you want it gone
