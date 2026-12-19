#!/usr/bin/env bash
# Baut das komplette Video "OFFLINE" (ca. 16 Minuten, 1080x1920, 30 fps).
set -euo pipefail
cd "$(dirname "$0")"

python3 -c "import cairocffi" 2>/dev/null || pip install cairocffi
command -v ffmpeg >/dev/null || { echo "ffmpeg fehlt"; exit 1; }

mkdir -p scenes
[ -f loop.wav ] || python3 audio.py

# Szenen parallel rendern (2 Worker). Fertige Szenen werden übersprungen.
WORKERS=${WORKERS:-2}
for k in $(seq 0 $((WORKERS - 1))); do
  python3 film.py render scenes "$k" "$WORKERS" &
done
wait

ls scenes/scene_*.mp4 | sort | sed "s/^/file '/; s/$/'/" > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video_only.mp4

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video_only.mp4)
FADE_ST=$(python3 -c "print(max(0, float('$DUR') - 4))")
ffmpeg -y -loglevel error -i video_only.mp4 -stream_loop -1 -i loop.wav \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k \
  -af "afade=t=in:d=2,afade=t=out:st=${FADE_ST}:d=4" -shortest OFFLINE_Szenario.mp4

echo "Fertig: OFFLINE_Szenario.mp4 ($(du -h OFFLINE_Szenario.mp4 | cut -f1), ${DUR}s)"
