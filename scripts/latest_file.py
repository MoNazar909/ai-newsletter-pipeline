#!/usr/bin/env python3
"""
Find the most recently modified file in a data/ subfolder.

Usage:
    python scripts/latest_file.py data/02_research
    python scripts/latest_file.py data/02_research --ext .md

Every pipeline step should call this instead of guessing a filename, so a step
always picks up the newest research doc / draft, no matter what it's named.
"""
import argparse
import pathlib
import sys


def latest_file(folder: str, ext: str | None = None) -> pathlib.Path | None:
    p = pathlib.Path(folder)
    if not p.is_dir():
        return None
    # Recurse: data/ subfolders hold one dated subfolder per run, so the newest
    # file usually lives a level down (e.g. 02_research/2026-07-24/...md).
    files = [
        f
        for f in p.rglob("*")
        if f.is_file() and not any(part.startswith(".") for part in f.relative_to(p).parts)
    ]
    if ext:
        files = [f for f in files if f.suffix.lower() == ext.lower()]
    if not files:
        return None
    return max(files, key=lambda f: f.stat().st_mtime)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--ext", default=None)
    args = ap.parse_args()

    result = latest_file(args.folder, args.ext)
    if result is None:
        print(f"No matching file found in {args.folder}", file=sys.stderr)
        sys.exit(1)
    print(result)
