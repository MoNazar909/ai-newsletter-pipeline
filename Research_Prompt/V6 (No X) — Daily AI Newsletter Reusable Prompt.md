

Daily AI Newsletter — {DATE}

Context: I publish a daily AI newsletter. The date for this edition is {DATE}. I will attach (a) a markdown file listing candidate AI news articles for that date — each entry gives a title, a date + source line, and a mini description, extracted from ainewstrend.com's archive — and (b) the previous day's newsletter. Treat the article list as the ONLY source of candidate stories — do not supplement with outside research to add new candidates. For each candidate that survives the filters, verify it against real, live sources (official announcement, press coverage) before including it. Everywhere below, "that date" means {DATE}.

Task: Produce a clean, newsletter-ready markdown document titled "The Daily AI Brief — {DATE}" listing that date's most relevant AI news stories. There may be fewer than 10 if the article list doesn't yield 10 distinct, same-date stories — that's fine; do NOT pad the list with outside stories. Every story gets the same treatment: a short summary and its source links — no story gets extended "Details" or "Why it matters" write-ups, and ranking/order does not matter.

Steps:

1. SAME-DATE FILTER. Only consider entries DATED EXACTLY that date (per each entry's date + source line). Ignore any entry in the list dated before OR after that date.

   DATE TIE-BREAKER (important): Aggregators sometimes re-date items, and press coverage can land a day AFTER the official announcement. When dates conflict, the OFFICIAL company announcement date (the company's own blog / press release / official post) is authoritative — NOT the aggregator or press date. If a story's official announcement is dated before that date, treat it as belonging to the earlier day and EXCLUDE it, even if press coverage or the aggregator listing ran on that date. Edge case: if an announcement lands the evening before that date and only gets press pickup on that date, it still belongs to the earlier day — exclude it. (Example to avoid: a feature launched via the company's own blog on July 21, with TechCrunch coverage on July 22, is a July 21 story — exclude it from the July 22 edition.) Verify the official announcement date by fetching the company's own source whenever one exists.

   EXCEPTION — LOW STORY VOLUME: If, after applying this same-date filter plus the deduplication (Step 2) and previous-newsletter cross-check (Step 3), fewer than 8 total stories remain, you may add back stories that were excluded ONLY because their official announcement date fell the day before {DATE} (per the tie-breaker above) — i.e., stories that appeared on that date's aggregator page but were officially announced the prior day. Do not use this exception for stories excluded for any other reason (duplicates, already covered, unverifiable, off-topic). When adding stories back under this exception, prefer the most newsworthy of the early-announced candidates, and flag which stories were included this way in your chat reply (see Step 8) — not in the document.

2. DEDUPLICATE. The article list may contain multiple entries about the SAME news (e.g. covered by more than one source, or appearing under more than one framing). Collapse those into a single story (pick the best single source set per story).

3. PREVIOUS-NEWSLETTER CROSS-CHECK. Compare each candidate story against the attached previous day's newsletter. If a story was ALREADY covered there, EXCLUDE it from this newsletter — UNLESS it is a genuine update / next development in that ongoing story (e.g., a follow-up announcement, new detail, official response). Re-running the same news just because an entry included it is the mistake to avoid.

4. SELECT. From the remaining same-date, deduplicated, not-already-covered stories, include up to 10. If there are more than 10, pick the 10 most newsworthy (biggest deal, most impact, most reader-relevant). If there are fewer than 10, use however many there are — do not add extra stories from outside the article list.

5. VERIFY. Confirm each story against real, live sources via web search and direct fetch. Do NOT invent or hallucinate any headline, URL, or fact. The article list's mini description is a starting point only, not a verified fact — if an entry can't be verified or can't be dated to that date, drop it. All links must be live, direct article URLs — never generic section/landing-page URLs.

5a. DATE-VERIFY EVERY URL INDIVIDUALLY — AGAINST THE EVENT, NOT THE TOPIC. Establishing that a story is real is NOT the same as establishing that a given link covers it. Before citing ANY url, confirm that url's own publication date, and confirm it describes THIS event — not an earlier, similar-sounding event involving the same company, product or model. Where the date is not visible in the url path, fetch the page and read its dateline. If you cannot establish a link's date, do not cite it.

   The trap this exists to prevent: a product can be announced on one date and then shipped, open-sourced or expanded on a later date, and coverage of the EARLIER event will rank highly in searches for the later one because it names the same product. Worked example — a model announced on 16 July whose weights are released on 27 July: the vendor's own launch blog post and all 16 July press are about a different event and are invalid sources for the 27 July story, even though every one of them names that model. A reliable tell that you have grabbed the wrong source: the official page describes the thing you are writing about as still forthcoming ("weights will be released by…"). Prefer the artifact of the actual event (e.g. the model repository the weights were published to) over a launch-announcement page.

5b. UNREACHABLE OUTLETS — SUBSTITUTE, DON'T DROP. Some domains block the fetch agent and cannot be read or verified at all (arstechnica.com is a known case). If the article list names such an outlet as a story's source, do NOT drop the story and do NOT cite that outlet. Instead find ANY other news organisation's article covering the same story and cite that. The substitute does not need to credit, mention or link the original outlet, and does not need to be the story's originator — all that has to match is the story itself. The substitute article MUST be dated the same date as this edition; never link an older article as a substitute. Only if no same-date substitute can be found should the story be dropped, and that must be flagged in your chat reply per Step 8.

6. FOR EACH STORY, gather and include:
   - **Summary:** a short, engaging 1–2 sentence description (professional newsletter tone; the hook — what drives opens and shares).
   - **Read (official):** the company's OWN blog / press release / official article (e.g. openai.com, blog.google, deepmind.google, blogs.nvidia.com, news.microsoft.com, mistral.ai, huggingface.co, anthropic.com, meta.ai, x.ai), if one exists.
   - **Read (press):** one or more reputable outlets (Reuters, Bloomberg, NYT, TechCrunch, Ars Technica, WSJ, FT, The Verge, CNBC, Fortune, etc.).
   - For government, legal, or third-party-reported stories (no company account), use press-only sourcing and say so.

   Every story gets this same treatment — there is no full-treatment vs. summary-only split, and no ranking or view-count tracking is needed.

7. FORMAT each story as follows:

   ## N. {Title}

   **Summary:** {1–2 sentence engaging hook}

   **Read (official):**
   - [Source](url)

   **Read (press):**
   - [Source](url) · [Source](url)

8. NOTES — PUT THEM IN THE CHAT REPLY, NOT IN THE DOCUMENT. The saved document goes to the person writing the newsletter and must contain the stories and nothing else. Do NOT end it with a "Notes on sourcing" section, and do not put sourcing commentary, date-basis explanations, deduplication notes, or lists of what you excluded and why anywhere in the file.

   Report all of that in your chat reply instead, so I can see how the run went and correct it if needed. Cover:
   - any story added back under the LOW STORY VOLUME exception in Step 1 — name it and give its actual official announcement date;
   - stories dropped because the previous day's newsletter already covered them, and any you judged a genuine update and kept;
   - stories excluded for other reasons, grouped so it is scannable — official announcement predates the date, verified but not among the most newsworthy, vendor content / sponsored placements / non-news, unverifiable;
   - any story where an unreachable outlet was substituted per Step 5b, and any story dropped because no same-date substitute existed;
   - every gap — no official source found, fewer than 10 verifiable same-date stories, a figure cited via press because the underlying report could not be reached, and so on.

9. DELIVER. Save the document as a markdown file and share it with me. Do NOT paste the document inline in the chat — the shared file is the deliverable.

Constraints: Only real, verified URLs — never fabricate. Every cited url must be individually date-verified per Step 5a; no cited article may predate this edition's date. Keep descriptions tight and professional. If an entry can't be verified or isn't dated that date, drop it. If you can't find an official company source for a story, say so rather than inventing one.

GUARDRAIL — STOP IF INPUTS ARE MISSING. Before doing ANY work, confirm all three required inputs are attached: (1) the DATE (the {DATE} for this edition, e.g. "23 July 2026"), (2) the ARTICLE LIST (a markdown file with title, date + source, and mini description per candidate, extracted from that date's ainewstrend.com archive), and (3) the PREVIOUS DAY'S newsletter (markdown). If ANY of these three is missing, STOP IMMEDIATELY and ask me to provide the missing item(s) before proceeding. Do not begin extracting candidates, searching, or verifying — that only wastes tokens. A single short message listing exactly what's missing is all that's needed.
