---
description: Upload a guide PDF to Cloudflare R2 and get back its public URL
argument-hint: [filename]
---

# Upload guide PDF to Cloudflare

Not a pipeline step yet — this is a standalone utility. It may become a step
later, but for now it only runs when explicitly invoked.

## What this does

Uploads a single PDF to the `guides-pdfs` Cloudflare R2 bucket via
`scripts/cloudflare_r2_upload.py`, using S3-compatible credentials. The
uploaded file becomes publicly available at
`https://files.informedmindsai.com/guides/<filename>.pdf`.

## Input

Drop the PDF into `data/guide_pdfs/` before running this command.

## Credentials

`R2_ENDPOINT_URL`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET` —
stored in `.env` at the repo root (gitignored). Stop and ask if any are
unset.

## What to do

1. Argument passed to this command: $ARGUMENTS
   - If it's a filename (with or without `.pdf`), look for it in
     `data/guide_pdfs/` — add the `.pdf` extension if the argument omitted
     it.
   - If no argument was given, use the newest `.pdf` file in
     `data/guide_pdfs/`, and tell the user which file you picked.
   - If the resolved file doesn't exist, or `data/guide_pdfs/` has no PDFs
     at all, stop and tell the user rather than guessing.
2. Upload it:
   ```
   python scripts/cloudflare_r2_upload.py data/guide_pdfs/<filename>.pdf
   ```
   The script prints the file's public URL on success.
   - If the upload fails (bad credentials, network error, non-2xx
     response), stop and show the user the actual error — don't retry
     silently more than once, and don't invent a URL.
3. Note: re-uploading a file with the same filename overwrites the existing
   object at that key rather than creating a duplicate.
4. Report the public URL back to the user in your chat reply so they can
   spot-check it.

This command does not touch any newsletter draft or other pipeline output,
and does not delete the PDF from `data/guide_pdfs/` — it only uploads the
file and reports the URL.
