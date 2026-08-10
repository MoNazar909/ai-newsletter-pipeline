#!/usr/bin/env python3
"""
Minimal Cloudinary upload helper for step 9: upload an article image and get
back its permanent hosted URL, for embedding in the newsletter's HTML instead
of the raw image data.

Requires env vars (loaded from a gitignored `.env` at the repo root if set
there, or from the real environment):
    CLOUDINARY_CLOUD_NAME
    CLOUDINARY_API_KEY
    CLOUDINARY_API_SECRET

Docs: https://cloudinary.com/documentation/image_upload_api_reference
Auth: HTTP Basic (api_key:api_secret) directly on the /image/upload endpoint
— confirmed against Cloudinary's docs 2026-08-05, no signature needed.
"""
import argparse
import os
import sys
import requests

from _dotenv import load_dotenv

load_dotenv()


def upload_image(image_path: str, public_id: str | None = None) -> dict:
    cloud_name = os.environ.get("CLOUDINARY_CLOUD_NAME")
    api_key = os.environ.get("CLOUDINARY_API_KEY")
    api_secret = os.environ.get("CLOUDINARY_API_SECRET")
    if not cloud_name or not api_key or not api_secret:
        raise RuntimeError(
            "Set CLOUDINARY_CLOUD_NAME, CLOUDINARY_API_KEY and "
            "CLOUDINARY_API_SECRET environment variables first."
        )

    url = f"https://api.cloudinary.com/v1_1/{cloud_name}/image/upload"
    data = {"overwrite": "true"}
    if public_id:
        data["public_id"] = public_id

    with open(image_path, "rb") as f:
        resp = requests.post(
            url,
            data=data,
            files={"file": f},
            auth=(api_key, api_secret),
            timeout=60,
        )
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("image_path", help="Path to the image file to upload")
    ap.add_argument(
        "--public-id",
        help="Optional Cloudinary public_id (re-using the same id overwrites "
        "the asset on re-run instead of accumulating duplicates)",
    )
    args = ap.parse_args()

    result = upload_image(args.image_path, args.public_id)
    secure_url = result.get("secure_url")
    if not secure_url:
        print(f"Upload response had no secure_url: {result}", file=sys.stderr)
        sys.exit(1)
    print(secure_url)
