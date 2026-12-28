#!/usr/bin/env python3
"""stock-lesson: a REAL lesson of the academy (Module 7, lesson 5) playing on the tablet of Mixkit #4602 (green screen).
Every source frame of the stock (25 fps) is shown once at 30 fps; the lesson runs at its own 30 fps. The screen is the
lesson re-stacked for an upright tablet: teacher tile above, the title of its opening slide below (its pixels, not redrawn;
only the line with the emoji is left out)."""
import cv2, numpy as np, subprocess, sys
STOCK, LESSON, OUT = sys.argv[1:4]; T0, N, LT = 0.12, 125, 76.0
SW, SH = 1152, 1536
def grab(path, t, n, crop=None):
    vf = ["-vf", "crop=%d:%d:%d:%d" % crop] if crop else []
    w, h = (crop[0], crop[1]) if crop else (3840, 2160)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, *vf, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3: return
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
slide = next(grab(LESSON, 2.5, 1, (1040, 800, 690, 230))).astype(np.float32)
a, b = 418, 535                                            # rows of the emoji line → the ground between the rows above and below
for y in range(a, b): slide[y] = slide[a - 1] * (1 - (y - a) / (b - a)) + slide[b] * (y - a) / (b - a)
slide[a - 2:b + 2] = cv2.GaussianBlur(slide[a - 2:b + 2], (0, 0), 6)
slide = cv2.resize(slide, (SW, SH - 650), interpolation=cv2.INTER_LANCZOS4)
def quad(f):
    s = cv2.resize(f, (1920, 1080), interpolation=cv2.INTER_AREA).astype(np.int16)
    m = ((s[..., 1] > 120) & (s[..., 1] - s[..., 2] > 70) & (s[..., 1] - s[..., 0] > 50)).astype(np.uint8)
    c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
    q = cv2.boxPoints(cv2.minAreaRect(c)); hull = cv2.convexHull(c)
    ap = cv2.approxPolyDP(hull, 0.02 * cv2.arcLength(hull, True), True)[:, 0]
    if len(ap) == 4: q = ap.astype(np.float32)
    q = q[np.argsort(q.sum(1))]; tl, br = q[0], q[3]; r = q[1:3]; tr, bl = (r[0], r[1]) if r[0][0] > r[1][0] else (r[1], r[0])
    q = np.array([tl, tr, br, bl], np.float32); pts = c[:, 0].astype(np.float32); L = []
    for i in range(4):                                      # each side fitted on its own contour points, corners = crossings
        A, B = q[i], q[(i + 1) % 4]; d = (B - A) / np.linalg.norm(B - A); n = np.array([-d[1], d[0]])
        u = (pts - A) @ d; e = abs((pts - A) @ n); k = (e < 6) & (u > 0.06 * np.linalg.norm(B - A)) & (u < 0.94 * np.linalg.norm(B - A))
        vx, vy, x, y = cv2.fitLine(pts[k], cv2.DIST_HUBER, 0, 0.01, 0.01).ravel(); L.append((np.array([x, y]), np.array([vx, vy])))
    out = []
    for i in range(4):
        (p, d), (r, e) = L[i - 1], L[i]; s_ = np.linalg.solve(np.array([d, -e]).T, r - p); out.append(p + d * s_[0])
    return np.array(out) * 2 + 0.5
Q = np.array([quad(f) for f in grab(STOCK, T0, N)]); n = len(Q); print("frames", n)
k = np.arange(n); K = 9                                     # local quadratic smoothing: no jitter, no lag
P = np.empty_like(Q)
for i in k:
    j = k[max(0, i - K):i + K + 1]; w = np.exp(-((j - i) / 4.0) ** 2)
    P[i] = np.array([np.polyval(np.polyfit(j - i, Q[j].reshape(len(j), 8)[:, c], 2, w=w), 0) for c in range(8)]).reshape(4, 2)
print("max corner correction px", abs(P - Q).max().round(2))
cx = np.polyval(np.polyfit(k, P[:, :, 0].mean(1), 2), k)    # the 9:16 window follows the tablet softly
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "14",
                        "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
src = np.array([[0, 0], [SW, 0], [SW, SH], [0, SH]], np.float32)
for i, (f, t) in enumerate(zip(grab(STOCK, T0, n), grab(LESSON, LT, n, (404, 228, 64, 96)))):
    scr = np.vstack([cv2.resize(t, (SW, 650), interpolation=cv2.INTER_CUBIC).astype(np.float32), slide])
    x0 = float(np.clip(cx[i] - 607.5, 0, 3840 - 1215)); s = 1080 / 1215
    M = np.array([[s, 0, -x0 * s], [0, s, 0], [0, 0, 1]])
    bg = cv2.warpAffine(f, M[:2], (1080, 1920), flags=cv2.INTER_AREA).astype(np.float32)
    dst = (np.c_[P[i], np.ones(4)] @ M.T)[:, :2]; c = dst.mean(0); dst = c + (dst - c) * 1.004
    H = cv2.getPerspectiveTransform(src, dst.astype(np.float32))
    big = cv2.warpPerspective(cv2.GaussianBlur(scr, (0, 0), 0.8), H, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a4 = np.zeros((960 * 4, 540 * 4), np.uint8); cv2.fillConvexPoly(a4, np.round((dst - 0.0) * 2 * 16).astype(np.int32), 255, cv2.LINE_AA, 4)   # 2x supersampled edge
    al = cv2.GaussianBlur(cv2.resize(a4, (1080, 1920), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), 0.9)[..., None]
    b_, g, r = cv2.split(bg); g2 = np.minimum(g, np.maximum(b_, r)); bg = cv2.merge([b_, g2, r])      # no green left on the bezel or the hands
    big = cv2.GaussianBlur(big, (0, 0), 0.7) * 0.94 + 5
    enc.stdin.write(np.clip(bg * (1 - al) + big * al, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
