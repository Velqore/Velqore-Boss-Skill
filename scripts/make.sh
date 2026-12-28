#!/usr/bin/env bash
# One command from script to finished film:  scripts/make.sh <film dir> <out.mp4> [workers]
# Steps that are already done are skipped; delete voice.wav or audio.wav in the film dir to redo them.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"; film="$(cd "$1" && pwd)"; workers="${3:-3}"; mkdir -p "$(dirname "$2")"; out="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
[ -d "$here/engine/node_modules/three" ] || (cd "$here/engine" && npm install --no-audit --no-fund >/dev/null)
[ -f "$film/voice.wav" ] || [ ! -f "$film/script.json" ] || python3 "$here/scripts/speak.py" "$film"
[ -f "$film/audio.wav" ] || [ ! -f "$film/sound.py" ] || python3 "$film/sound.py"
(cd "$here/engine" && node run.js render "$film" "$out.picture.mp4" "$workers")
if [ -f "$film/audio.wav" ]; then ffmpeg -v error -y -i "$out.picture.mp4" -i "$film/audio.wav" -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -shortest -movflags +faststart "$out"; else cp "$out.picture.mp4" "$out"; fi
python3 "$here/scripts/qa.py" "$out" --film "$film" --sheet "${out%.mp4}-sheet.jpg"
