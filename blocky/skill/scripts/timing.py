"""Time every word of the voiceover and snap the spelling to the approved script.

usage: python3 timing.py <voiceover audio> <script.txt> <out words.json>
Prints the indexed word list so shots can be keyed to word indexes ("at": N).
"""
import sys, json, re, subprocess, difflib
import numpy as np
from faster_whisper import WhisperModel

audio, script_path, out = sys.argv[1:4]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
pcm = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
model = WhisperModel("base.en", device="cpu", compute_type="int8")
segs, _ = model.transcribe(pcm, word_timestamps=True)
heard = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]

# strip ElevenLabs-style [tags] from the script before aligning
script = re.sub(r"\[[^\]]*\]", " ", open(script_path).read())
toks = script.split()
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
sm = difflib.SequenceMatcher(a=[norm(h["w"]) for h in heard], b=[norm(t) for t in toks], autojunk=False)
words = []
for op, a0, a1, b0, b1 in sm.get_opcodes():
    if op == "equal" or (op == "replace" and a1 - a0 == b1 - b0):
        for i, j in zip(range(a0, a1), range(b0, b1)):
            words.append({"w": toks[j], "s": heard[i]["s"], "e": heard[i]["e"]})
    elif op == "replace":  # different counts: spread script words over the heard span
        s, e = heard[a0]["s"], heard[a1 - 1]["e"]
        n = b1 - b0
        for k, j in enumerate(range(b0, b1)):
            words.append({"w": toks[j], "s": round(s + (e - s) * k / n, 3), "e": round(s + (e - s) * (k + 1) / n, 3)})
    elif op == "insert" and words:  # script words whisper missed: squeeze after previous word
        p = words[-1]
        for j in range(b0, b1):
            words.append({"w": toks[j], "s": p["e"], "e": p["e"] + 0.15}); p = words[-1]
json.dump(words, open(out, "w"), indent=0)
line = []
for i, w in enumerate(words):
    line.append(f"{i}:{w['w']}@{w['s']:.2f}")
    if w["w"][-1:] in ".?!":
        print("  ".join(line)); line = []
if line: print("  ".join(line))
print(f"\n{len(words)} words, last ends {words[-1]['e']:.2f}s")
