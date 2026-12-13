"""Make sfx.wav (coin dings) from sfx_times.json. usage: python3 sfx.py <projectDir> <duration>"""
import sys, json, wave, numpy as np
P, D = sys.argv[1], float(sys.argv[2]); sr = 48000
out = np.zeros(int(sr * (D + 1)), np.float32)
t = np.arange(int(sr * 0.35)) / sr
ding = (np.sin(2*np.pi*2093*t) + 0.6*np.sin(2*np.pi*3136*t) + 0.3*np.sin(2*np.pi*4186*t)) * np.exp(-t*14)
hits = json.load(open(f"{P}/sfx_times.json")); last = -1
for h in hits:
    if h - last < 0.07: continue
    last = h; i = int(h * sr); seg = ding * (0.9 / (1 + 0.15 * (len(hits) > 20)))
    out[i:i+len(seg)] += seg[:len(out)-i]
out = np.clip(out * 0.35, -1, 1)
w = wave.open(f"{P}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
