#!/bin/sh
# Chrome refuses to start for root inside a container. For your own local pages only (never the open web):
#   CHROME_PATH=toolbox/chrome-in-container.sh node toolbox/taste-skill/taste-skill/scripts/look.mjs index.html --kind product
for c in "$REAL_CHROME" /opt/pw-browsers/chromium "$(command -v chromium)" "$(command -v google-chrome)"; do [ -n "$c" ] && [ -x "$c" ] && [ ! -d "$c" ] && exec "$c" --no-sandbox "$@"; done
echo "no Chrome found: set REAL_CHROME" >&2; exit 1
