"""Free local voiceover (Kokoro). usage: python3 tts_local.py script.txt vo.wav [voice]
Needs kokoro-v1.0.onnx + voices-v1.0.bin in ~/.cache/kokoro (see SKILL.md)."""
import sys, os, numpy as np, soundfile as sf
M=os.path.expanduser("~/.cache/kokoro/")
from kokoro_onnx import Kokoro
k=Kokoro(M+"kokoro-v1.0.onnx",M+"voices-v1.0.bin")
voice=sys.argv[3] if len(sys.argv)>3 else "am_michael"
out=[];sr=24000
for line in open(sys.argv[1]):
    line=__import__("re").sub(r"\[[^\]]*\]","",line).strip()
    if not line: continue
    a,sr=k.create(line,voice=voice,speed=1.0,lang="en-us")
    out+= [a, np.zeros(int(sr*0.35),np.float32)]
sf.write(sys.argv[2],np.concatenate(out),sr)
