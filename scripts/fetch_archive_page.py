#!/usr/bin/env python3
"""
Fetch one page of ainewstrend.com's archive and print each article's exact
title, date, source, and description as raw HTML -- no summarization model
in the loop, unlike the WebFetch tool (which paraphrases via a small model).

Usage:
    python scripts/fetch_archive_page.py "https://ainewstrend.com/archive"
    python scripts/fetch_archive_page.py "https://ainewstrend.com/archive?page=2"
"""
import argparse
import html
import re
import sys
import requests

ARTICLE_RE = re.compile(
    r'<article class="feed-item article-card".*?</article>', re.DOTALL
)
TITLE_RE = re.compile(r'<h3 class="feed-title"[^>]*>(.*?)</h3>', re.DOTALL)
DEK_RE = re.compile(r'<p class="feed-dek"[^>]*>(.*?)</p>', re.DOTALL)
DATE_RE = re.compile(
    r'<time class="feed-date"[^>]*datetime="([^"]+)"[^>]*>\s*([^<]*?)\s*</time>',
    re.DOTALL,
)
SOURCE_RE = re.compile(r'<span class="feed-source"[^>]*>([^<]*)</span>')


def clean(s: str) -> str:
    return html.unescape(re.sub(r"\s+", " ", s).strip())


def parse_page(raw_html: str) -> list[dict]:
    articles = []
    for block in ARTICLE_RE.findall(raw_html):
        title_m = TITLE_RE.search(block)
        dek_m = DEK_RE.search(block)
        date_m = DATE_RE.search(block)
        source_m = SOURCE_RE.search(block)
        if not (title_m and dek_m and date_m and source_m):
            continue
        articles.append(
            {
                "title": clean(title_m.group(1)),
                "description": clean(dek_m.group(1)),
                "date_iso": date_m.group(1).strip(),
                "date_display": clean(date_m.group(2)),
                "source": clean(source_m.group(1)),
            }
        )
    return articles


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out", help="Write to this file as UTF-8 (else stdout)")
    args = ap.parse_args()

    resp = requests.get(args.url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    # The server doesn't declare a charset, so requests defaults to
    # ISO-8859-1 per RFC 2616 even though the page is actually UTF-8 --
    # that mismatch mangles curly quotes/dashes (mojibake) if left alone.
    resp.encoding = "utf-8"
    articles = parse_page(resp.text)

    if not articles:
        print("No articles parsed -- page structure may have changed.", file=sys.stderr)
        sys.exit(1)

    lines = []
    for a in articles:
        lines.append(f"### {a['title']}")
        lines.append(f"*{a['date_display']} · {a['source']}*")
        lines.append(a["description"])
        lines.append("")
    text = "\n".join(lines)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Wrote {len(articles)} articles to {args.out}", file=sys.stderr)
    else:
        sys.stdout.buffer.write(text.encode("utf-8"))


if __name__ == "__main__":
    main()
