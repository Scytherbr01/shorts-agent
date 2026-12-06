"""Check a finished Short for incomplete or wrong rendering, frame by frame.

Usage: python3 tools/check_frames.py OUT_DIR
Writes OUT_DIR/check/report.json and contact sheets OUT_DIR/check/sheet_N.jpg.
Exit code 0 = all automatic checks passed, 1 = something failed (see report).

Automatic checks:
  Pictures (img_N.png, the finished drawing of each scene):
    - ink coverage: too little ink = blank/incomplete render, too much = scribble/noise
    - speckle: many tiny ink blobs = noisy, broken render
    - cropping: heavy ink on the picture's edges = subject cut off
    - duplicate: a scene that is the same picture as the one before
  Video (EVERY decoded frame of final.mp4):
    - black or empty (all-white) frames
    - frames where the drawing goes backwards (ink disappears mid-scene)
    - the last frame of each scene must equal the finished picture (drawing completed)
    - video length must match the voiceover
Visual check: Read every sheet_N.jpg. Each row = one scene: four moments of the drawing,
the finished frame, and the source picture. Judge whether the picture matches the line and
has no extra/missing limbs, garbled shapes, or text.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from animate import DRAW_SHARE, MAX_DRAW

SW, SH = 108, 192  # every frame is checked at this size (fast, full coverage)


def blobs(mask):
    """Count connected ink blobs and how many are tiny (speckle)."""
    from scipy import ndimage
    lab, n = ndimage.label(mask)
    if n == 0:
        return 0, 0
    sizes = np.bincount(lab.ravel())[1:]
    return int(n), int((sizes < 40).sum())


def check_picture(p, prev):
    g = np.array(Image.open(p).convert("L"))
    art = g[260:260 + 1080]  # the drawing area of the 1080x1920 canvas
    ink = art < 160
    cov = float(ink.mean())
    edge = np.concatenate([ink[:12].ravel(), ink[-12:].ravel(), ink[:, :12].ravel(), ink[:, -12:].ravel()])
    n, tiny = blobs(ink)
    issues = []
    if cov < 0.012: issues.append(f"almost no drawing ({cov:.1%} ink): blank or incomplete render")
    if cov > 0.30: issues.append(f"too much ink ({cov:.1%}): messy scribble or dark background")
    if tiny > 60: issues.append(f"{tiny} tiny specks: noisy/broken render")
    if edge.mean() > 0.10: issues.append(f"ink on the picture edges ({edge.mean():.0%}): subject may be cut off")
    small = np.array(Image.fromarray(art).resize((64, 64))).astype(float)
    if prev is not None and np.abs(small - prev).mean() < 4: issues.append("same picture as the previous scene")
    return {"ink": round(cov, 4), "blobs": n, "tiny_blobs": tiny, "edge_ink": round(float(edge.mean()), 3),
            "issues": issues}, small


def decode_all(video):
    """Decode every frame of the video at SW x SH grayscale."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"scale={SW}:{SH}",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, SH, SW)


def main():
    out = Path(sys.argv[1]); chk = out / "check"; chk.mkdir(exist_ok=True)
    meta = json.loads((out / "cuts.json").read_text())
    cuts, durs = meta["cuts"], meta["durations"]
    imgs = [out / f"img_{i}.png" for i in range(len(durs))]
    report, ok, prev = {"scenes": [], "video": {}}, True, None
    mode = meta.get("mode", "whiteboard")
    fr = decode_all(out / "anim.mp4")  # the picture track, before captions are burned in
    fps = len(fr) / sum(durs)
    if mode == "clips":
        ok = check_clips(fr, fps, cuts, durs, imgs, report)
        return finish_report(out, chk, durs, cuts, fps, fr, imgs, report, ok)
    for i, p in enumerate(imgs):
        r, prev = check_picture(p, prev)
        r["scene"] = i
        report["scenes"].append(r)
        ok &= not r["issues"]
    vid_issues = []
    means = fr.reshape(len(fr), -1).mean(axis=1)
    black = np.flatnonzero(means < 30)
    if len(black): vid_issues.append(f"{len(black)} black frames (first at frame {black[0]})")
    art = fr[:, int(SH * 260 / 1920):int(SH * 1340 / 1920)]
    inkf = (art < 160).reshape(len(fr), -1).mean(axis=1)
    bounds = [int(round(c * fps)) for c in cuts] + [len(fr)]
    for i in range(len(durs)):
        a, b = bounds[i], bounds[i + 1]
        seg = inkf[a:b]
        if len(seg) == 0:
            vid_issues.append(f"scene {i}: no frames"); continue
        empty = int((seg < 0.002).sum())
        if empty > 0.25 * len(seg): vid_issues.append(f"scene {i}: empty canvas for {empty} of {len(seg)} frames")
        # only the drawing phase must never lose ink (the zoom phase shifts ink slightly);
        # skip 2 frames at each cut to allow for rounding at scene boundaries
        n_draw = min(int(len(seg) * DRAW_SHARE), int(MAX_DRAW * fps))
        drawing = seg[2:max(n_draw - 2, 2)]
        drops = np.flatnonzero(np.diff(drawing) < -0.004)
        drops = [d + 2 for d in drops]
        if drops: vid_issues.append(f"scene {i}: drawing goes backwards at frame {a + drops[0]}")
        last = fr[b - 1]
        target = np.array(Image.open(imgs[i]).convert("L").resize((SW, SH)))
        # the final frame is zoomed 5%, so compare the zoom-corrected centre
        zc = np.array(Image.fromarray(target).crop((3, 5, SW - 3, SH - 5)).resize((SW, SH)))
        diff = min(np.abs(last.astype(float) - target).mean(), np.abs(last.astype(float) - zc).mean())
        if diff > 12: vid_issues.append(f"scene {i}: finished frame does not match the picture (diff {diff:.0f})")
    report["video"] = {"frames_checked": int(len(fr)), "fps": round(fps, 2), "issues": vid_issues}
    ok &= not vid_issues
    return finish_report(out, chk, durs, cuts, fps, fr, imgs, report, ok)


def check_clips(fr, fps, cuts, durs, imgs, report):
    """Checks for AI video clips, on EVERY frame: black/blank frames, frozen video, glitch flashes,
    blur, and scenes that look the same as the one before."""
    from scipy import ndimage
    ok, prev_mid = True, None
    bounds = [int(round(c * fps)) for c in cuts] + [len(fr)]
    vid_issues = []
    for i in range(len(durs)):
        a, b = bounds[i], bounds[i + 1]
        seg = fr[a:b].astype(np.float32)
        issues = []
        if len(seg) < 3:
            issues.append("scene has almost no frames")
        else:
            means = seg.reshape(len(seg), -1).mean(axis=1)
            stds = seg.reshape(len(seg), -1).std(axis=1)
            bad = int(((means < 25) | (stds < 6)).sum())
            if bad: issues.append(f"{bad} black or blank frames")
            diffs = np.abs(np.diff(seg, axis=0)).reshape(len(seg) - 1, -1).mean(axis=1)
            inner = diffs[1:-1] if len(diffs) > 4 else diffs
            # motion over half-second steps (clips stretched to the voice repeat frames, so
            # frame-to-frame change is near zero even when the clip moves)
            k = max(int(fps / 2), 1)
            if len(seg) > k:
                half = np.abs(seg[k:] - seg[:-k]).reshape(len(seg) - k, -1).mean(axis=1)
                if np.percentile(half, 90) < 0.45: issues.append("video is frozen (no motion)")
            med = max(float(np.median(inner)), 0.5)
            spikes = int((inner > 8 * med + 6).sum())
            if spikes: issues.append(f"{spikes} glitch/flash jumps inside the clip")
            mid = seg[len(seg) // 2]
            sharp = float(ndimage.laplace(mid).var())
            if sharp < 15: issues.append(f"very blurry (sharpness {sharp:.0f})")
            small = np.array(Image.fromarray(mid.astype(np.uint8)).resize((32, 32))).astype(float)
            if prev_mid is not None and np.abs(small - prev_mid).mean() < 5:
                issues.append("looks the same as the previous scene")
            prev_mid = small
        report["scenes"].append({"scene": i, "issues": issues})
        ok &= not issues
    report["video"] = {"frames_checked": int(len(fr)), "fps": round(fps, 2), "issues": vid_issues}
    return ok


def finish_report(out, chk, durs, cuts, fps, fr, imgs, report, ok):
    bounds = [int(round(c * fps)) for c in cuts] + [len(fr)]
    # length check against the voiceover
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(out / "final.mp4")], capture_output=True, text=True).stdout or 0)
    if abs(dur - sum(durs)) > 0.5:
        report["video"]["issues"].append(f"final.mp4 is {dur:.1f}s but voiceover is {sum(durs):.1f}s"); ok = False

    # contact sheets for the visual check: per scene 4 drawing moments + finished frame + source picture
    full = subprocess.run(["ffmpeg", "-v", "error", "-i", str(out / "final.mp4"), "-vf", "scale=216:384",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], check=True, capture_output=True).stdout
    vf = np.frombuffer(full, np.uint8).reshape(-1, 384, 216, 3)
    rows = []
    for i in range(len(durs)):
        a, b = bounds[i], min(bounds[i + 1], len(vf))
        picks = [a + int((b - a) * q) for q in (0.1, 0.25, 0.4, 0.55)] + [b - 1]
        tiles = [Image.fromarray(vf[min(k, len(vf) - 1)]) for k in picks]
        tiles.append(Image.open(imgs[i]).convert("RGB").resize((216, 384)))
        row = Image.new("RGB", (216 * 6, 384 + 28), "white")
        d = ImageDraw.Draw(row)
        flag = " FAIL: " + "; ".join(report["scenes"][i]["issues"]) if report["scenes"][i]["issues"] else ""
        d.text((6, 6), f"scene {i}{flag}", fill=(200, 0, 0) if flag else (0, 0, 0))
        for j, t in enumerate(tiles):
            row.paste(t, (216 * j, 28))
        rows.append(row)
    for s in range(0, len(rows), 3):
        part = rows[s:s + 3]
        sheet = Image.new("RGB", (216 * 6, sum(r.height for r in part)), "white")
        y = 0
        for r in part:
            sheet.paste(r, (0, y)); y += r.height
        sheet.save(chk / f"sheet_{s // 3}.jpg", quality=85)
    report["passed"] = bool(ok)
    (chk / "report.json").write_text(json.dumps(report, indent=1))
    print(json.dumps({"passed": report["passed"],
                      "picture_issues": {r["scene"]: r["issues"] for r in report["scenes"] if r["issues"]},
                      "video_issues": report["video"]["issues"], "frames_checked": report["video"]["frames_checked"],
                      "sheets": sorted(str(p) for p in chk.glob("sheet_*.jpg"))}, indent=1))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
