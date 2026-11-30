# Upload handoff: NeurIPS 2026 Education Track, submission #2

**Status 2026-11-29: both uploads are done.** OpenReview Camera Ready Revision submitted with the new ZIP (verified by re-download, SHA-256 matches). neurips.cc: Project Page set to the vercel.app site, poster `neurips_cc/poster-small.png` and thumbnail `neurips_cc/thumbnail-320x256.png` uploaded (the form requires at most 5120 x 2880 and a thumbnail of exactly 320 x 256). Only printing remains.

Speculative Decoding: How It Evolved, When It Stays Lossless, and What's Next (Lily Zhang, Madison Kanna)

Everything to upload is in this folder. Paths below are relative to it.

Deadline: OpenReview freezes on November 30, 2026. The chairs' email gives no time of day or timezone, so do step 1 (OpenReview) first and as early as possible on Nov 30. The neurips.cc page (step 2) has no stated deadline.

## 1. OpenReview camera-ready

Portal: https://openreview.net/group?id=NeurIPS.cc/2026/Education_Track (forum https://openreview.net/forum?id=WWZJoOl2H1)

| Field | File | Note |
|---|---|---|
| Educational materials ZIP | `openreview/teaching_materials.zip` (25.3 MB, limit 200 MB) | Rebuilt 2026-11-29 from the current site. Replaces the ZIP built 2026-09-06. |
| Summary PDF | `openreview/summary.pdf` (2 pages, NeurIPS 2026 education final template) | Lily says this is already uploaded. Re-upload only if the form shows it missing. |

Do not change the title, authors or abstract fields.
After saving, reload the forum page and confirm the ZIP attachment shows the new upload (file size 25,317,524 bytes).

## 2. neurips.cc poster page

Page: https://neurips.cc/virtual/2026/loc/sydney/177876 (must be logged in as an author)
Open the Event Metadata for Authors link on that page.

| Field | Value |
|---|---|
| Project Page | `https://neurips2026-speculative-decoding.vercel.app/` (replaces `https://openreview.net/forum?id=WWZJoOl2H1`) |
| Poster image | `neurips_cc/poster.png` (3602 x 5019). If the form rejects the size, use `neurips_cc/poster-small.png` (2067 x 2880). |
| Thumbnail | `neurips_cc/thumbnail.png` (320 x 446). If rejected, use `neurips_cc/thumbnail-small.png` (184 x 256). |

The size limits of that form are only visible after login. Read them on the form before uploading and pick the matching file.
Evidence from four posters other Education Track authors have already uploaded: none is taller than 2880 px (largest 2067 x 2880), so `poster-small.png` is the likely fit.
After saving, reload the public page and confirm the Project Page button points to the vercel.app URL.

## 3. Print (not an upload)

`print/poster-61x85cm.pdf`: portrait 610 x 850 mm, one page, vector, RGB, fonts embedded. Required size is 61 cm wide x 85 cm high. No bleed or crop marks; ask the print shop if they need them.

## Stop and ask Lily if

- a form asks for anything not listed here (license, video, slides, new consent boxes)
- the Project Page field is locked or missing
- OpenReview shows the submission as already frozen

## What was checked

See `verification/README.md` (checks, results, and SHA-256 of every file). Source and rebuild scripts: `../poster/`, `../scripts/`.
