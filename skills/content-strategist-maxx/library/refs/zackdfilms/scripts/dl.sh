#!/bin/bash
cd "$(dirname "$0")/.."
for g in top low; do
  while read id; do
    [ -f $g/$id.mp4 ] || yt-dlp -q --no-progress -f "bv*[height<=1920][ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b" --merge-output-format mp4 -o "$g/%(id)s.%(ext)s" --write-info-json --write-auto-subs --sub-langs "en.*,en" --sub-format json3 --sleep-interval 1 "https://www.youtube.com/shorts/$id" || echo "FAIL $id"
  done < ids_$g.txt
done
ls top/*.mp4 low/*.mp4 | wc -l
