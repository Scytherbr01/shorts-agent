#!/usr/bin/env bash
# usage: finish.sh <projectDir> <voiceover audio> [out.mp4]
# Upscales silent.mp4 to 1080x1920, adds the voiceover, coin dings (if sfx_times.json exists) and a soft music bed.
# Video bitrate is computed so the file stays under ~7 MB (the email connector carries at most ~7.5 MB of files per send). Output 720x1280.
set -e
P="$1"; VO="$2"; OUT="${3:-$P/final.mp4}"; HERE="$(cd "$(dirname "$0")" && pwd)"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/silent.mp4")
# when the voice ends (last word in words.json, else the voiceover length): the music bed rises there so the tail is never silent
VE=$(python3 -c "
import json,os,sys
p='$P/words.json'
print(round(json.load(open(p))[-1]['e'],2) if os.path.exists(p) else 0)" 2>/dev/null || echo 0)
[ "$VE" = "0" ] && VE=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VO")
VB=$(python3 -c "print(max(400, int(7.0*8192/$D - 110)))")
if [ -s "$P/sfx_times.json" ] && [ "$(cat "$P/sfx_times.json")" != "[]" ]; then python3 "$HERE/sfx.py" "$P" "$D"; else python3 -c "
import wave;w=wave.open('$P/sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes(b'\0\0'*48000);w.close()"; fi
ffmpeg -v error -y -i "$P/silent.mp4" -i "$VO" -i "$P/sfx.wav" \
  -f lavfi -i "sine=f=220:d=$D" -f lavfi -i "sine=f=277.18:d=$D" -f lavfi -i "sine=f=329.63:d=$D" \
  -filter_complex "[3][4][5]amix=3,volume='if(lt(t,$VE),0.05,0.05+min(1,(t-$VE)/0.3)*0.55)':eval=frame,tremolo=f=0.25:d=0.3,lowpass=f=900,afade=t=in:d=1.5,afade=t=out:st=$(echo "$D-0.3"|bc):d=0.3[m];[1]aresample=48000,loudnorm=I=-15:TP=-1.5,aresample=48000,apad=whole_dur=$D[v];[2]aresample=48000,apad=whole_dur=$D[s];[v][m][s]amix=3:duration=longest:normalize=0,atrim=0:$D,asetpts=N/SR/TB[a];[0:v]null[vv]" \
  -map "[vv]" -map "[a]" -c:v libx264 -preset medium -tune animation -b:v ${VB}k -maxrate $((VB*3/2))k -bufsize $((VB*2))k -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart -t "$D" "$OUT"
bash "$HERE/check_audio.sh" "$OUT"
echo "$OUT"
