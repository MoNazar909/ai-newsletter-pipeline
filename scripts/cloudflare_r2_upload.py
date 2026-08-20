#!/usr/bin/env python3
"""
Minimal Cloudflare R2 upload helper: upload a guide PDF and get back its
public URL, using S3-compatible credentials via boto3.

Requires env vars (loaded from a gitignored `.env` at the repo root if set
there, or from the real environment):
    R2_ENDPOINT_URL
    R2_ACCESS_KEY_ID
    R2_SECRET_ACCESS_KEY
    R2_BUCKET

Uploaded files are publicly available at
https://files.informedmindsai.com/guides/<filename>.pdf
"""
import argparse
import os
import sys
from pathlib import Path

import boto3
from botocore.config import Config

from _dotenv import load_dotenv

load_dotenv()

PUBLIC_BASE_URL = "https://files.informedmindsai.com"


def upload_pdf(pdf_path: str) -> str:
    endpoint_url = os.environ.get("R2_ENDPOINT_URL")
    access_key = os.environ.get("R2_ACCESS_KEY_ID")
    secret_key = os.environ.get("R2_SECRET_ACCESS_KEY")
    bucket = os.environ.get("R2_BUCKET")
    if not endpoint_url or not access_key or not secret_key or not bucket:
        raise RuntimeError(
            "Set R2_ENDPOINT_URL, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY and "
            "R2_BUCKET environment variables first."
        )

    path = Path(pdf_path)
    if path.suffix.lower() != ".pdf":
        raise ValueError(f"File must end in .pdf, got: {path.name}")

    key = f"guides/{path.name}"

    s3 = boto3.client(
        "s3",
        endpoint_url=endpoint_url,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name="auto",
        config=Config(signature_version="s3v4"),
    )

    with open(path, "rb") as f:
        s3.put_object(Bucket=bucket, Key=key, Body=f, ContentType="application/pdf")

    return f"{PUBLIC_BASE_URL}/{key}"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf_path", help="Path to the PDF file to upload")
    args = ap.parse_args()

    try:
        url = upload_pdf(args.pdf_path)
    except (RuntimeError, ValueError) as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)

    print(url)
