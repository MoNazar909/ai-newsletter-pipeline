#!/usr/bin/env python3
"""
Minimal Beehiiv API helper for step 11: create a post from the formatted body
and schedule it for a given time.

Requires env vars (loaded from a gitignored `.env` at the repo root if set
there, or from the real environment):
    BEEHIIV_API_KEY
    BEEHIIV_PUBLICATION_ID

Docs: https://developers.beehiiv.com/api-reference/post/create-post

NOTE: this is a starting point, not a finished integration. Beehiiv's exact
payload shape for "body content" (their block-based JSON vs raw HTML import)
needs to be confirmed against your account's API version before this is used
for a real send. Run a test post to a draft/test publication first.
"""
import argparse
import os
import sys
import requests

from _dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.beehiiv.com/v2"


def schedule_post(body_html: str, subject: str, scheduled_at_iso: str) -> dict:
    api_key = os.environ.get("BEEHIIV_API_KEY")
    pub_id = os.environ.get("BEEHIIV_PUBLICATION_ID")
    if not api_key or not pub_id:
        raise RuntimeError(
            "Set BEEHIIV_API_KEY and BEEHIIV_PUBLICATION_ID environment variables first."
        )

    url = f"{BASE_URL}/publications/{pub_id}/posts"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "title": subject,
        "subtitle": "",
        "status": "confirmed",  # scheduled, not immediately sent
        "publish_date": scheduled_at_iso,
        "content_tags": [],
        "content": {"free": {"web": body_html, "email": body_html}},
    }
    resp = requests.post(url, json=payload, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("body_file", help="Path to the finished Beehiiv-format body (HTML)")
    ap.add_argument("--subject", required=True)
    ap.add_argument("--scheduled-at", required=True, help="ISO 8601 datetime, e.g. 2026-07-28T13:00:00Z")
    args = ap.parse_args()

    body_html = open(args.body_file, "r", encoding="utf-8").read()
    result = schedule_post(body_html, args.subject, args.scheduled_at)
    print(result)
