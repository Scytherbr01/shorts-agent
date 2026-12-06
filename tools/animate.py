"""Whiteboard "draw-on" animation for clean line-art frames (CPU only, fast).

Each picture is drawn on screen cell by cell along a nearest-neighbour pen path
(the grid approach used by github.com/geeklee/srt-whiteboard-animation), with a pen
tip following the stroke, then it holds with a slow zoom until the line ends.
"""
import numpy as np
from PIL import Image, ImageDraw

CELL = 24          # grid cell size in pixels
DRAW_SHARE = 0.55  # share of each line's time spent drawing (rest = finished picture)
MAX_DRAW = 3.2     # never spend more than this many seconds drawing one picture


def pen_path(ink):
    """Return grid cells that contain ink, in a pen-like order (greedy nearest neighbour)."""
    h, w = ink.shape
    gh, gw = h // CELL, w // CELL
    cells = ink[:gh * CELL, :gw * CELL].reshape(gh, CELL, gw, CELL).any(axis=(1, 3))
    pts = np.argwhere(cells)  # (row, col)
    if len(pts) == 0:
        return pts
    order, left = [], np.ones(len(pts), bool)
    cur = np.argmin(pts[:, 0] * 10000 + pts[:, 1])  # start top-left-most
    for _ in range(len(pts)):
        order.append(cur)
        left[cur] = False
        if not left.any():
            break
        idx = np.flatnonzero(left)
        d = np.abs(pts[idx] - pts[cur]).sum(axis=1)
        cur = idx[np.argmin(d)]
    return pts[order]


def frames(img_path, seconds, fps):
    """Yield RGB frames (H, W, 3 uint8) for one picture shown for `seconds`."""
    full = np.array(Image.open(img_path).convert("L"))
    h, w = full.shape
    ink = full < 160
    path = pen_path(ink)
    n = max(int(round(seconds * fps)), 1)
    n_draw = min(int(n * DRAW_SHARE), int(MAX_DRAW * fps)) if len(path) else 0
    canvas = np.full_like(full, 255)
    done = 0
    for f in range(n):
        if f < n_draw:
            target = int(len(path) * (f + 1) / n_draw)
            for r, c in path[done:target]:
                ys, xs = slice(r * CELL, (r + 1) * CELL), slice(c * CELL, (c + 1) * CELL)
                canvas[ys, xs] = full[ys, xs]
            done = target
            out = Image.fromarray(canvas).convert("RGB")
            if done < len(path):  # pen tip
                r, c = path[min(done, len(path) - 1)]
                x, y = c * CELL + CELL // 2, r * CELL + CELL // 2
                d = ImageDraw.Draw(out)
                d.line([(x, y), (x + 70, y + 150)], fill=(60, 60, 60), width=14)
                d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(20, 20, 20))
            yield np.asarray(out)
        else:
            if f == n_draw:
                canvas = full  # make sure the finished picture is complete
            k = (f - n_draw) / max(n - n_draw, 1)
            z = 1.0 + 0.05 * k  # slow zoom on the finished picture
            cw, ch = int(w / z), int(h / z)
            x0, y0 = (w - cw) // 2, (h - ch) // 2
            im = Image.fromarray(canvas[y0:y0 + ch, x0:x0 + cw]).resize((w, h), Image.BILINEAR)
            yield np.asarray(im.convert("RGB"))
