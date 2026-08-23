#!/usr/bin/env python3
"""
Minimal Kie.ai image generation helper: submit a text-to-image job to the
`gpt-image-2-text-to-image` model, poll until it finishes, download the
result, and save it locally.

Requires env var (loaded from a gitignored `.env` at the repo root if set
there, or from the real environment):
    KIE_API_KEY

Docs: https://kie.ai (GPT Image 2 Text To Image API)
Auth: Bearer token in the Authorization header.
"""
import argparse
import json
import os
import sys
import time

import requests

from _dotenv import load_dotenv

load_dotenv()

API_BASE = "https://api.kie.ai/api/v1/jobs"
VALID_ASPECT_RATIOS = {
    "auto", "1:1", "3:2", "2:3", "4:3", "3:4", "16:9", "9:16",
    "2:1", "1:2", "3:1", "1:3", "21:9", "9:21", "5:4", "4:5",
}
VALID_RESOLUTIONS = {"1K", "2K", "4K"}


def _api_key() -> str:
    key = os.environ.get("KIE_API_KEY")
    if not key:
        raise RuntimeError("Set KIE_API_KEY environment variable first.")
    return key


def create_task(prompt: str, aspect_ratio: str = "auto", resolution: str = "1K") -> str:
    if aspect_ratio not in VALID_ASPECT_RATIOS:
        raise ValueError(f"Invalid aspect_ratio: {aspect_ratio!r}")
    if resolution not in VALID_RESOLUTIONS:
        raise ValueError(f"Invalid resolution: {resolution!r}")

    resp = requests.post(
        f"{API_BASE}/createTask",
        headers={"Authorization": f"Bearer {_api_key()}", "Content-Type": "application/json"},
        json={
            "model": "gpt-image-2-text-to-image",
            "input": {"prompt": prompt, "aspect_ratio": aspect_ratio, "resolution": resolution},
        },
        timeout=60,
    )
    resp.raise_for_status()
    body = resp.json()
    if body.get("code") != 200:
        raise RuntimeError(f"createTask failed: {body}")
    return body["data"]["taskId"]


def poll_task(task_id: str, poll_interval: float = 3.0, timeout: float = 300.0) -> list[str]:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        resp = requests.get(
            f"{API_BASE}/recordInfo",
            params={"taskId": task_id},
            headers={"Authorization": f"Bearer {_api_key()}"},
            timeout=30,
        )
        resp.raise_for_status()
        body = resp.json()
        if body.get("code") != 200:
            raise RuntimeError(f"recordInfo failed: {body}")

        data = body["data"]
        state = data.get("state")
        if state == "success":
            result = json.loads(data["resultJson"])
            urls = result.get("resultUrls") or []
            if not urls:
                raise RuntimeError(f"Task succeeded but returned no resultUrls: {data}")
            return urls
        if state == "fail":
            raise RuntimeError(f"Task failed: {data.get('failCode')} {data.get('failMsg')}")

        time.sleep(poll_interval)

    raise TimeoutError(f"Task {task_id} did not finish within {timeout}s")


def generate_image(
    prompt: str,
    output_path: str,
    aspect_ratio: str = "auto",
    resolution: str = "1K",
    poll_interval: float = 3.0,
    timeout: float = 300.0,
) -> str:
    task_id = create_task(prompt, aspect_ratio, resolution)
    urls = poll_task(task_id, poll_interval=poll_interval, timeout=timeout)

    image_resp = requests.get(urls[0], timeout=120)
    image_resp.raise_for_status()
    with open(output_path, "wb") as f:
        f.write(image_resp.content)

    return output_path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt", help="Text description of the image to generate")
    ap.add_argument("--output", required=True, help="Local path to save the resulting image")
    ap.add_argument("--aspect-ratio", default="auto", choices=sorted(VALID_ASPECT_RATIOS))
    ap.add_argument("--resolution", default="1K", choices=sorted(VALID_RESOLUTIONS))
    ap.add_argument("--poll-interval", type=float, default=3.0)
    ap.add_argument("--timeout", type=float, default=300.0)
    args = ap.parse_args()

    try:
        path = generate_image(
            args.prompt,
            args.output,
            aspect_ratio=args.aspect_ratio,
            resolution=args.resolution,
            poll_interval=args.poll_interval,
            timeout=args.timeout,
        )
    except (RuntimeError, ValueError, TimeoutError) as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)

    print(path)
