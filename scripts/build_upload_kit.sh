#!/usr/bin/env bash
# Assemble upload_kit/ from the rendered poster and the camera-ready zip.
# Run scripts/build_camera_ready.sh and poster/scripts/render_poster.sh first.
# Usage: scripts/build_upload_kit.sh poster/poster-v7.pdf
set -euo pipefail
cd "$(dirname "$0")/.."
POSTER="${1:?usage: build_upload_kit.sh <poster.pdf>}"
KIT=upload_kit
mkdir -p "$KIT/neurips_cc" "$KIT/print" "$KIT/openreview" "$KIT/verification"
test -f "$KIT/openreview/teaching_materials.zip" || { echo "missing zip: run scripts/build_camera_ready.sh"; exit 1; }

cp "$POSTER" "$KIT/print/poster-61x85cm.pdf"
cp submission/2_page_pdf/submission.pdf "$KIT/openreview/summary.pdf"
# poster image at two sizes, thumbnail at two sizes (neurips.cc limits are only visible after login)
pdftoppm -r 150 -png -singlefile "$POSTER" "$KIT/neurips_cc/poster"                              2>/dev/null
pdftoppm -scale-to-y 2880 -scale-to-x -1 -png -singlefile "$POSTER" "$KIT/neurips_cc/poster-small" 2>/dev/null
pdftoppm -scale-to-x 320 -scale-to-y -1 -png -singlefile "$POSTER" "$KIT/neurips_cc/thumbnail"     2>/dev/null
pdftoppm -scale-to-y 256 -scale-to-x -1 -png -singlefile "$POSTER" "$KIT/neurips_cc/thumbnail-small" 2>/dev/null
python3 scripts/check_links.py local/build/teaching_materials "$KIT/verification/link-check.md" >/dev/null
find "$KIT" -type f | sort
