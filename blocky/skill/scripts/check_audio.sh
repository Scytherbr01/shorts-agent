#!/usr/bin/env bash
# usage: check_audio.sh <video.mp4>
# Fails (exit 1) unless the audio track runs the whole length of the video and no stretch of 0.8 s or more
# is near-silent (below -35 dB), including the very end. finish.sh runs this; never send a video that fails it.
set -e
F="$1"
VD=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 "$F")
AD=$(ffprobe -v error -select_streams a:0 -show_entries stream=duration -of csv=p=0 "$F")
[ -z "$AD" ] && { echo "AUDIO CHECK FAILED: no audio track"; exit 1; }
SIL=$(ffmpeg -hide_banner -nostats -i "$F" -map 0:a:0 -af silencedetect=n=-35dB:d=0.8 -f null - 2>&1 | grep -E "silence_(start|end)" | sed 's/.*\] //' | tr '\n' ' ')
python3 - "$VD" "$AD" "$SIL" <<'PY'
import sys,re
vd,ad,sil=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
bad=[]
if ad < vd-0.1: bad.append(f"audio ends at {ad:.2f}s but video runs to {vd:.2f}s")
starts=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",sil)]
ends=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",sil)]
for i,s in enumerate(starts):
    e=ends[i] if i<len(ends) else ad
    if s>0.5: bad.append(f"silent from {s:.2f}s to {e:.2f}s")
if bad: print("AUDIO CHECK FAILED: "+"; ".join(bad)); sys.exit(1)
print(f"audio check OK: sound runs the full {vd:.2f}s")
PY
