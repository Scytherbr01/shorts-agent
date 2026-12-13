#!/usr/bin/env bash
# usage: finish.sh <projectDir> <voiceover audio> [out.mp4]
# Upscales silent.mp4 to 1080x1920, adds the voiceover and a soft generated music bed.
set -e
P="$1"; VO="$2"; OUT="${3:-$P/final.mp4}"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/silent.mp4")
ffmpeg -v error -y -i "$P/silent.mp4" -i "$VO" \
  -f lavfi -i "sine=f=220:d=$D" -f lavfi -i "sine=f=277.18:d=$D" -f lavfi -i "sine=f=329.63:d=$D" \
  -filter_complex "[2][3][4]amix=3,volume=0.05,tremolo=f=0.25:d=0.6,lowpass=f=900,afade=t=in:d=1.5,afade=t=out:st=$(echo "$D-1.5"|bc):d=1.5[m];[1]aresample=48000,loudnorm=I=-15:TP=-1.5[v];[v][m]amix=2:duration=first:normalize=0[a];[0:v]scale=1080:1920:flags=lanczos[vv]" \
  -map "[vv]" -map "[a]" -c:v libx264 -preset veryfast -crf 22 -maxrate 2200k -bufsize 4400k -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t "$D" "$OUT"
echo "$OUT"
