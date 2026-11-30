#!/usr/bin/env bash
# Render a poster HTML (610 x 850 mm page) to a vector PDF.
# The chalk figures are live iframes; the virtual time budget lets their animations finish.
# Usage: scripts/render_poster.sh poster-v1.html
set -euo pipefail
cd "$(dirname "$0")/.."
SRC="${1:?usage: render_poster.sh <poster.html>}"
NAME="${SRC%.html}"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PROFILE="$(mktemp -d)"
COMMON=(--headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files
        "--user-data-dir=$PROFILE" --virtual-time-budget=60000)
"$CHROME" "${COMMON[@]}" --no-pdf-header-footer "--print-to-pdf=$NAME.pdf" "file://$PWD/$SRC"
echo "wrote $NAME.pdf"
