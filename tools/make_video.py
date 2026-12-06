"""Build a vertical Short from a script, using only free, local tools.

Voice: Kokoro (bm_george, British male). Images: SD-Turbo stick-figure frames.
Motion: whiteboard draw-on animation (tools/animate.py). Captions: word-by-word, burned in with ffmpeg/libass.

Usage:
  python3 tools/make_video.py script.json OUT_DIR
script.json = {"lines": [{"text": "spoken sentence", "scene": "what the picture shows"}, ...]}

Files are cached in OUT_DIR (voice_N.wav, img_N.png). To redo one frame, delete img_N.png
(or one line's audio, voice_N.wav) and run again. Final video: OUT_DIR/final.mp4
"""
import json, os, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MODELS = Path.home() / "models"
VOICE, LANG, SPEED, GAP = "bm_george", "en-gb", 1.05, 0.18
W, H, FPS = 1080, 1920, 30
STYLE = ("minimalist stick figure drawing, single thin black line art, pure white background, "
         "no shading, no texture, simple flat doodle, centered")


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def voices(lines, out):
    import soundfile as sf
    import numpy as np
    k = None
    durs = []
    for i, ln in enumerate(lines):
        p = out / f"voice_{i}.wav"
        if not p.exists():
            if k is None:
                from kokoro_onnx import Kokoro
                k = Kokoro(str(MODELS / "kokoro-v1.0.int8.onnx"), str(MODELS / "voices-v1.0.bin"))
            s, sr = k.create(ln["text"], voice=VOICE, speed=SPEED, lang=LANG)
            s = np.concatenate([s, np.zeros(int(sr * GAP), dtype=s.dtype)])
            sf.write(p, s, sr)
        d = sf.info(str(p)).duration
        durs.append(d)
    run(["ffmpeg", "-y"] + sum([["-i", str(out / f"voice_{i}.wav")] for i in range(len(lines))], [])
        + ["-filter_complex", "".join(f"[{i}:a]" for i in range(len(lines))) + f"concat=n={len(lines)}:v=0:a=1[a]",
           "-map", "[a]", str(out / "voice.wav")])
    return durs


def clean(im):
    """Turn a model image into crisp black line art on pure white (removes gray paper texture)."""
    from PIL import Image, ImageFilter, ImageOps
    g = ImageOps.autocontrast(im.convert("L"), cutoff=1)
    g = g.resize((W, W), Image.LANCZOS).filter(ImageFilter.MedianFilter(7))
    g = g.point(lambda p: 255 if p > 110 else 0).filter(ImageFilter.MedianFilter(5))
    return g.filter(ImageFilter.GaussianBlur(0.8))


def images(lines, out):
    todo = [i for i in range(len(lines)) if not (out / f"img_{i}.png").exists()]
    if not todo:
        return
    import torch
    from diffusers import AutoPipelineForText2Image
    from PIL import Image, ImageOps
    torch.set_num_threads(os.cpu_count() or 2)
    pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
    for i in todo:
        im = pipe(prompt=f"{lines[i]['scene']}, {STYLE}", num_inference_steps=4, guidance_scale=0.0,
                  width=512, height=512).images[0]
        im.save(out / f"raw_{i}.png")
        g = clean(im)
        canvas = Image.new("L", (W, H), 255)
        canvas.paste(g, (0, 260))
        canvas.convert("RGB").save(out / f"img_{i}.png")
        print(f"image {i} done", flush=True)


def ass_time(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def captions(lines, durs, out):
    font_dir = REPO / "fonts"
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,140,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,2,2,60,60,330,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev, t0 = [], 0.0
    for ln, d in zip(lines, durs):
        words = ln["text"].split()
        speak = max(d - GAP, 0.3)
        total = sum(len(w) + 1 for w in words)
        t = t0
        chunks, cur = [], []
        for w in words:  # 1-2 word chunks read fastest on Shorts
            cur.append(w)
            if len(cur) == 2 or w[-1] in ".,?!;:" or len(w) > 8:
                chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        for c in chunks:
            dt = speak * sum(len(w) + 1 for w in c) / total
            txt = " ".join(c).upper().replace("{", "(").replace("}", ")")
            ev.append(f"Dialogue: 0,{ass_time(t)},{ass_time(t + dt)},Cap,,0,0,0,,{txt}")
            t += dt
        t0 += d
    (out / "captions.ass").write_text(head + "\n".join(ev) + "\n")
    return font_dir


def assemble(lines, durs, out, font_dir):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from animate import frames as draw_frames
    # Whiteboard draw-on animation: every picture is drawn stroke by stroke, then holds.
    enc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", str(out / "anim.mp4")],
                           stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    cuts, t = [], 0.0
    for i, d in enumerate(durs):
        cuts.append(round(t, 3))
        for fr in draw_frames(out / f"img_{i}.png", d, FPS):
            enc.stdin.write(fr.tobytes())
        t += d
    enc.stdin.close()
    if enc.wait() != 0:
        raise RuntimeError("encoding the animation failed")
    (out / "cuts.json").write_text(json.dumps({"cuts": cuts, "durations": durs, "mode": "whiteboard"}))
    finish(out, font_dir)


def fit_clip(src, dur, dst):
    """Fill 1080x1920 and fit an AI clip to its line: trim, slow down (max 1.5x), or play forward+backward."""
    L = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              str(src)], capture_output=True, text=True).stdout or 3)
    base = f"scale=-2:{H},crop={W}:{H},fps={FPS}"
    if dur <= L:
        vf = f"[0:v]{base},trim=duration={dur:.3f}[v]"
    elif dur <= 1.5 * L:
        vf = f"[0:v]setpts={dur / L:.4f}*PTS,{base},trim=duration={dur:.3f}[v]"
    else:
        f = max(1.0, dur / (2 * L))
        vf = (f"[0:v]split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0,setpts={f:.4f}*PTS,{base},"
              f"trim=duration={dur:.3f}[v]")
    run(["ffmpeg", "-y", "-i", str(src), "-filter_complex", vf, "-map", "[v]", "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(dst)])


def assemble_clips(lines, durs, out, font_dir):
    segs, cuts, t = [], [], 0.0
    for i, d in enumerate(durs):
        cuts.append(round(t, 3)); t += d
        seg = out / f"seg_{i}.mp4"
        fit_clip(out / f"clip_{i}.mp4", d, seg)
        segs.append(seg)
        # middle frame = the scene's picture, used by the frame checker's contact sheets
        run(["ffmpeg", "-y", "-ss", f"{d / 2:.2f}", "-i", str(seg), "-frames:v", "1", str(out / f"img_{i}.png")])
    (out / "segs.txt").write_text("".join(f"file '{s.name}'\n" for s in segs))
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(out / "segs.txt"), "-c", "copy",
         str(out / "anim.mp4")])
    (out / "cuts.json").write_text(json.dumps({"cuts": cuts, "durations": durs, "mode": "clips"}))
    finish(out, font_dir)


def finish(out, font_dir):
    run(["ffmpeg", "-y", "-i", str(out / "anim.mp4"), "-i", str(out / "voice.wav"),
         "-vf", f"ass={out / 'captions.ass'}:fontsdir={font_dir}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(out / "final.mp4")])


def main():
    script, out = json.load(open(sys.argv[1])), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    lines = script["lines"]
    durs = voices(lines, out)
    print(f"voice done: {sum(durs):.1f}s", flush=True)
    font_dir = captions(lines, durs, out)
    style = script.get("style")  # blocky3d | cats | linocut -> AI video clips on the cloud GPU
    if style:
        missing = [i for i in range(len(lines)) if not (out / f"clip_{i}.mp4").exists()]
        if missing and os.environ.get("MODAL_API"):
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            from gen_clips import get_clips
            get_clips(lines, durs, style, out)
        elif missing:
            # no key here: write a clip order for tools/cloud_clips.sh (GitHub Actions calls the GPU)
            order = {"style": style, "clips": [{"scene": i, "prompt": lines[i]["scene"],
                                                "seconds": min(5.0, max(2.0, durs[i]))} for i in missing]}
            (out / "clip_order.json").write_text(json.dumps(order, indent=1))
            print(json.dumps({"clips_needed": missing, "order": str(out / "clip_order.json")}))
            sys.exit(3)
        assemble_clips(lines, durs, out, font_dir)
    else:  # free fallback: whiteboard stick figures made on this machine
        images(lines, out)
        assemble(lines, durs, out, font_dir)
    mb = (out / "final.mp4").stat().st_size / 1e6
    print(json.dumps({"video": str(out / "final.mp4"), "seconds": round(sum(durs), 1), "mb": round(mb, 1)}))


if __name__ == "__main__":
    main()
