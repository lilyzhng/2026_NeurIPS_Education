# Verification record, 2026-11-29

Poster in this kit: `poster/poster-final.html` rendered to `print/poster-61x85cm.pdf`.

## Checks run on the final files

| Check | Result |
|---|---|
| Poster PDF page count and size | 1 page, 1728.96 x 2409.12 pt = 610 x 850 mm |
| Poster fonts | all font entries embedded |
| QR codes decoded from the rendered PDF (`scripts/verify_poster_qr.py`) | left to right: `https://x.com/lily_gpupoor`, `https://x.com/Madisonkanna`, `https://neurips2026-speculative-decoding.vercel.app/`; all three match, printed about 36 to 37 mm |
| QR targets respond | all three returned HTTP 200 |
| Em dashes in poster text | none |
| neurips.cc PNGs | rendered from the same PDF by `scripts/build_upload_kit.sh` |
| `teaching_materials.zip` integrity | `unzip -t` passes, 25.3 MB, 213 entries, largest file 8.6 MB |
| ZIP junk and secrets | no .env, .DS_Store, .claude, .vercel, node_modules, __pycache__, deploy logs; no token patterns |
| Interactive site inside the ZIP | 51 local references across 44 HTML files, none missing |
| Teaching write-up PDF inside the ZIP | rebuilt from the current site, 35 pages, byline NeurIPS 2026 Education Track (accepted) |
| `summary.pdf` | 2 pages, byte-identical to `submission/2_page_pdf/submission.pdf`, education final style |

## Uploads, 2026-11-29

| Where | What | How it was confirmed |
|---|---|---|
| OpenReview | Camera Ready Revision submitted with the new materials ZIP | attachment downloaded again: 25,317,524 bytes, SHA-256 equals `openreview/teaching_materials.zip`; forum shows Last Modified 29 Nov 2026 |
| OpenReview | Summary PDF left in place | the PDF already on OpenReview is byte-identical to `openreview/summary.pdf` |
| neurips.cc | Project Page set to https://neurips2026-speculative-decoding.vercel.app/ | the metadata page reports the new URL |
| neurips.cc | Poster image and thumbnail | both downloaded again: SHA-256 equals `neurips_cc/poster-small.png` and `neurips_cc/thumbnail-320x256.png` |

## Independent reviews

Four separate reviewer agents checked the poster against the tutorial source (every number, name, year and claim), the rendered layout, and this kit.
- Review 1 (poster v1): no wrong numbers; seven places where a qualifier, baseline or model name had been dropped. All fixed.
- Review 2 (poster v3 and this kit): numbers, formulas, QR codes, PDF, PNGs, ZIP and summary all verified; no blocking defect. Fixed afterwards: the cat/dog figure now shows both the strict and the relaxed state, the third What's next cell uses the wording of the submission, the race figure caption states its hardware (B200) so it does not clash with the H100 numbers in Metrics.
- Review 3 (poster v7): layout, glyphs and every changed text block checked against the source; no blocking defect. Fixed afterwards: the Figure 3 caption now says only plain decoding is a B200 measurement and the other lanes are scaled from published acceptance lengths.
- Changes after review 3 (v8) were checked by eye on the rendered PDF, with the QR, page size and font checks rerun: figure numbers 1 to 7, the race figure widened from 178 to 188 mm, the cat/dog figure put on one board inside a single frame, and the Figure 3 caption fix.
- Review 4 (final poster, after the wording was replaced with sentences from the tutorial and a banner line was added): every text block traced to a source line, layout clean, no blocking defect. Fixed afterwards: the DeepSeek cell names its baseline (MTP-1), and the Figure 6 caption names the DFlash draft. Those two edits were checked by eye only.
- Left as is on purpose: the threshold values 4.88 / 5.85 / 6.67 / 7.22 are printed exactly as the site's demo displays them.

## Reading `link-check.md`

It lists 8 non-200 results and 1 missing local file. All were reviewed; none is a link a reader would hit:
- `http://server:8080/hello.html`: text inside a recorded agent transcript
- `datasets-server.huggingface.co/rows`: an API base URL in a script, not a page
- `dl.acm.org`: returns 403 to scripts, opens in a browser
- `fonts.googleapis.com`, `fonts.gstatic.com`: preconnect hints
- two `modal.run` URLs: examples of a lab server that is stopped
- `vercel.app/&quot`: a parsing artifact; the real URL returns 200
- `knob_pages/th_${t}.html`: a JavaScript template string; all four files exist

## Known and left as is (for Lily)

- The ZIP keeps three internal notes that were also in the 2026-09-06 ZIP and are in the public GitHub repo: `lab/failures.md`, `lab/handoff_coding_agent_domains.md`, `lab/interactive_judge_protocol.md`. Four lab scripts contain a hardcoded local path to a `.env` file (the path only, no secret).
- `summary.pdf` says both four generations and three generations in its abstract.
- Small text inside some embedded figures prints at 1 to 2 mm (radar tick labels, calendar screenshots, race figure axis). The numbers they carry are repeated in large type beside them.
- The poster PDF has no bleed or crop marks.

## SHA-256

```
db5c3f301c47f3c1fffe697bb40ea681bcad69ed938001c38958deec3e19ee75  openreview/summary.pdf
cbfd38f3ab23aecd3be1e5710015f66dffc83aa6fefd073b09c6f1d614aecfa0  openreview/teaching_materials.zip
2a5e41cb71f9f5f214b0f50f25513c66853f3f2846acc870be1d42bc8f76ccc4  neurips_cc/poster-small.png
8a1b8f0dbadba7a64f23c0e7bf4b47451c99dc07c26ac8c25997883d84a45373  neurips_cc/poster.png
fb07eee102de4f228c4b97812217faa092abbc474e0916a0552497165cb3085f  neurips_cc/thumbnail-320x256.png
c410819a07665d59d7d5bf536a9ecd78f737a4f7f709827bdde03ec175278726  print/poster-61x85cm.pdf
```
