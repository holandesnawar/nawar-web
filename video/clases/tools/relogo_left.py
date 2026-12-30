#!/usr/bin/env python3
"""Is anything of the old logo left around the new one? Reads every frame of a video that went through relogo.py.
  python3 tools/relogo_left.py VIDEO…   → per video: the seconds in which something that is not background touches the logo's surroundings"""
import subprocess, sys
import numpy as np
X, Y, W, H = 1680, 24, 220, 104
yy, xx = np.mgrid[0:H, 0:W].astype(np.float64); u, v = xx / W - .5, yy / H - .5
A = np.stack([np.ones_like(u), u, v, u * u, u * v, v * v], -1)
logo = (xx + X >= 1676) & (xx + X <= 1856) & (yy + Y >= 53) & (yy + Y <= 103)      # the new logo, 4 px to spare
near = ~logo & (xx + X > 1700) & (yy + Y > 28) & (yy + Y < 106)                      # where the old one could stick out (titles end below)
for f in sys.argv[1:]:
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-an", "-vf", f"crop={W}:{H}:{X}:{Y},format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    n = 0; bad = []; last = None; b0 = False
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        if b != last:
            last = b; a = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float64); keep = ~logo
            for _ in range(5):
                K = A[keep]; bg = A @ np.linalg.solve(K.T @ K, K.T @ a[keep]); r = np.abs(a - bg).max(-1); keep = ~logo & (r < max(8, np.percentile(r[~logo], 80)))
            has = r[logo].mean() > 12; b0 = has and r[~logo].mean() < 40 and (r[near] > 16).sum() > 12
        if b0: bad.append(n)
        n += 1
    sec = sorted({x // 30 for x in bad}); print(f.split("/")[-1], n, "bad frames:", len(bad), "seconds:", sec[:12], "…" if len(sec) > 12 else "", flush=True)
