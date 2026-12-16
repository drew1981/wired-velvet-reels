#!/bin/bash
# slug|dur|scene|variant|palette|TITLE|sub   (righe in slate.txt)
BASE="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"   # cartella che contiene il repository
cd "$BASE/ascii"
mapfile -t LINES < "${1:-slate.txt}"
for line in "${LINES[@]}"; do
  IFS='|' read -r slug dur sc var pal title sub <<< "$line"
  [ -z "$slug" ] && continue
  echo "=== $slug $(date +%T)"
  if [ ! -s out/${slug}_raw.mp4 ]; then
    SND=$(python3 "$BASE/wired-velvet-reels/tools/sound.py" next "yt-$slug")   # suono, tonalità e giro che cambiano a ogni video
    echo "suono: $SND"
    APP_DIR="$BASE/ascii" python3 "$BASE/wired-velvet-reels/tools/gen16.py" out/${slug}_raw.mp4 --dur $dur --scene $sc --variant $var --palette $pal --no-chords $SND < /dev/null 2>&1 | grep -E 'pronto|non riuscita|timeout|^\{'
  fi
  nice -n 5 ffmpeg -nostdin -v error -y -i out/${slug}_raw.mp4 -c:v libx264 -preset veryfast -crf 26 -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -ar 48000 -movflags +faststart out/${slug}.mp4
  python3 "$BASE/wired-velvet-reels/tools/srt.py" out/${slug}_raw.json out/${slug}.en.srt
  ffmpeg -nostdin -v error -y -ss $((dur/3)) -i out/${slug}.mp4 -frames:v 1 out/${slug}_frame.png
  python3 "$BASE/wired-velvet-reels/tools/youtube/make_thumb.py" out/${slug}_frame.png "$title" "$sub" out/${slug}-thumbnail.jpg < /dev/null 2>/dev/null
  ls -la out/${slug}.mp4 out/${slug}-thumbnail.jpg out/${slug}.en.srt
done
echo ALLDONE $(date +%T)
