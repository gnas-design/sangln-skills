#!/bin/bash
# skill-scroll-page — encode Blender frame folders into scrub-ready clips.
# Usage: bash encode.sh WORK ASSETS            (bash, not zsh — arrays/loops assume bash)
#   WORK   = the --out folder of world_template.py (has frames/ posters/ segments.txt)
#   ASSETS = the site's asset folder; writes ASSETS/vid/*.mp4 and ASSETS/*.webp
# Desktop 16:9 → <name>.mp4 (native res, crf 20, GOP 8)
# Mobile  9:16 → <name>-m.mp4 (720 wide, crf 23, GOP 4 — cheaper seeks on phones)
set -euo pipefail
WORK=${1:?WORK}; ASSETS=${2:?ASSETS}
FPS=${FPS:-24}
mkdir -p "$ASSETS/vid"

# Blender names frames by absolute frame number (0097.png…), so pass ffmpeg
# -start_number = the first frame in each folder.
enc() {
  local first; first=$(ls "$1" | head -1); first=${first%.png}; first=$((10#$first))
  ffmpeg -v error -y -framerate "$FPS" -start_number "$first" -i "$1/%04d.png" -an \
    -vf "${3}unsharp=5:5:0.5:5:5:0.0,format=yuv420p" \
    -c:v libx264 -preset slow -crf "$4" -g "$5" -keyint_min "$5" -sc_threshold 0 \
    -movflags +faststart "$2"
  echo "enc $2 $(du -h "$2" | cut -f1)"
}

for d in "$WORK"/frames/16x9/*/; do
  n=$(basename "$d"); enc "$d" "$ASSETS/vid/$n.mp4" "" 20 8
done
if [ -d "$WORK/frames/9x16" ]; then
  for d in "$WORK"/frames/9x16/*/; do
    n=$(basename "$d"); enc "$d" "$ASSETS/vid/$n-m.mp4" "scale=720:-2," 23 4
  done
fi
for p in "$WORK"/posters/16x9/*.webp; do [ -e "$p" ] && cp "$p" "$ASSETS/"; done
if [ -d "$WORK/posters/9x16" ]; then
  for p in "$WORK"/posters/9x16/*.webp; do b=$(basename "$p" .webp); cp "$p" "$ASSETS/$b-m.webp"; done
fi
echo "done → $ASSETS"
