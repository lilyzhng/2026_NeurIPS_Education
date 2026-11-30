#!/usr/bin/env bash
# Build the camera-ready teaching materials ZIP from a staging copy, leaving the repo sources untouched.
#   1. copy submission/teaching_materials to local/build/ (gitignored), dropping scratch and local-only files
#   2. re-shoot figure screenshots that are older than their figure source
#   3. rebuild the teaching write-up PDF from the current site
#   4. zip to upload_kit/openreview/teaching_materials.zip
# Usage: scripts/build_camera_ready.sh        (run outside the command sandbox: needs Chrome and uv)
set -euo pipefail
cd "$(dirname "$0")/.."
STAGE=local/build
OUT=upload_kit/openreview
STALE=(figures/dflash_diffusion_analogy_chalk-v5.html figures/dflash_draft_chalk.html figures/figure4_chalk.html
       figures/figure5_chalk.html figures/rejection_sampling_chalk-v1.html)
PY=(uv run --quiet --with pillow --with "pypdf<6" --with reportlab python)

rm -rf "$STAGE" && mkdir -p "$STAGE" "$OUT"
rsync -a submission/teaching_materials "$STAGE/" \
  --exclude '.DS_Store' --exclude '.claude' --exclude '.cc-writes' --exclude '.vercel' --exclude '.gitignore' \
  --exclude '__pycache__' --exclude 'node_modules' --exclude 'kimi_judge_scratch' --exclude 'logs' \
  --exclude 'interactive_site/references' --exclude 'interactive_site/related_work'

SITE="$STAGE/teaching_materials/interactive_site"
"${PY[@]}" scripts/refresh_figure_shots.py "$SITE" "${STALE[@]}"
"${PY[@]}" "$SITE/scripts/make_pdf.py"

rm -f "$OUT/teaching_materials.zip"
(cd "$STAGE" && zip -qr -X "../../$OUT/teaching_materials.zip" teaching_materials)
ls -la "$OUT/teaching_materials.zip"
