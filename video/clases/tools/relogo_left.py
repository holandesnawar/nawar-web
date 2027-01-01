#!/usr/bin/env python3
"""Is the new logo whole, and is anything of the old logo left around the new one? Reads every frame of a video that went through relogo.py.
  python3 tools/relogo_left.py VIDEO…   → per video: the seconds in which something that is not background touches the logo's surroundings"""
import subprocess, sys
import numpy as np
X, Y, W, H = 1680, 24, 220, 104
yy, xx = np.mgrid[0:H, 0:W].astype(np.float64); u, v = xx / W - .5, yy / H - .5
A = np.stack([np.ones_like(u), u, v, u * u, u * v, v * v], -1)
logo = (xx + X >= 1676) & (xx + X <= 1856) & (yy + Y >= 48) & (yy + Y <= 103)      # the new logo, 4 px to spare
near = ~logo & (xx + X > 1700) & (yy + Y > 28) & (yy + Y < 106)                      # where the old one could stick out (titles end below)
import os
from PIL import Image
sys.argv, keepargv = [sys.argv[0], "x", "x"], sys.argv; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import relogo; sys.argv = keepargv
REF = {k: relogo.new_logo(k) for k in ("oscuro", "claro")}; P = relogo.PAD
SOLID = [(L[:, P:, 3] > 250, L[:, P:, :3][L[:, P:, 3] > 250]) for L in REF.values()]


def whole(f):
    """every 4 s: all the solid pixels of the logo as it was drawn (left edge and tip included) are in the picture with their colour"""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-an", "-vf", f"fps=1/4,crop={W + P}:{H}:{X - P}:{Y},scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int,format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); n = bad = seen = 0
    while len(b := p.stdout.read((W + P) * H * 3)) == (W + P) * H * 3:
        a = np.frombuffer(b, np.uint8).reshape(H, W + P, 3).astype(float); n += 1; best = 999; full = 0
        for L in REF.values():
            s = L[..., 3] > 250; e = np.abs(a - L[..., :3]).mean(-1); m = float(np.median(e[s]))
            if m < best: best, full, tip = m, float((e[s] < 45).mean()), min(float((e[z & s] < 60).mean()) for z in ((np.arange(W + P)[None] < P + 0) & s, (np.arange(H)[:, None] < 57 - Y) & s))
        if best < 20: seen += 1; bad += full < .97 or tip < .9
    return seen, bad


for f in sys.argv[1:]:
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-an", "-vf", f"crop={W}:{H}:{X}:{Y},format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    n = new = 0; bad = []; last = None; b0 = on = False
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        if b != last:
            last = b; a = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float64); keep = ~logo; b0 = False
            # only frames that carry the new logo: the teacher full screen has none, and the room behind is not a smooth ground
            on = min(float(np.median(np.abs(a[s] - c).mean(-1))) for s, c in SOLID) < 20
            for _ in range(5 if on else 0):
                K = A[keep]; bg = A @ np.linalg.solve(K.T @ K, K.T @ a[keep]); r = np.abs(a - bg).max(-1); keep = ~logo & (r < max(8, np.percentile(r[~logo], 80)))
            if on: b0 = (r[near] > 16).sum() > 12
        new += on
        if b0: bad.append(n)
        n += 1
    sec = sorted({x // 30 for x in bad}); w = whole(f); print(f.split("/")[-1], n, f"logo whole in {w[0] - w[1]} of {w[0]} looks; on {new} frames;", "bad frames:", len(bad), "seconds:", sec[:12], "…" if len(sec) > 12 else "", flush=True)
