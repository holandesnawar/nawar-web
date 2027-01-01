"""The video call of Mixkit 39781 without the app's round badge (upper left corner of the call): on each frame the badge is found
by its red and filled, column by column, with a straight blend of what is just above and just below it (plain wall in soft
light), plus a trace of grain. The caller's name, the clock and the buttons are not touched: they have faded by the first frame used.
    python3 tools/make_call_clean.py mixkit-39781.mp4 call-clean.mp4
in: 3840×2160, 24 fps, from 9.05 s of the original. out: x 2624–3840 of it, from its frame SKIP on, one frame per frame."""
import subprocess, sys
import cv2, numpy as np
SRC, OUT = sys.argv[1:3]; SKIP = 7; X0, W, H = 2624, 1216, 2160
BOX = (3060, 480, 260, 200)                                 # where the badge moves (x, y, w, h) in the source
cap = cv2.VideoCapture(SRC); enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
    "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
rng, n, log = np.random.default_rng(7), 0, []
while True:
    ok, f = cap.read()
    if not ok: break
    n += 1
    if n <= SKIP: continue
    x, y, w, h = BOX; p = f[y:y + h, x:x + w].astype(np.float32)
    red = ((p[..., 2] - p[..., 1]) > 20).astype(np.uint8)
    k, lab, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)))
    j = 1 + int(np.argmax(st[1:, 4])); bx, by, bw, bh = st[j, :4]; cx, cy = bx + bw / 2, by + bh / 2; log.append((round(x + cx), round(y + cy), int(bw), int(bh)))
    rx, ry = 19, 38                                             # with the white ring and its soft edge (always the same size)
    yy, xx = np.mgrid[0:h, 0:w]; e = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    a = np.clip((1.12 - e) / 0.12, 0, 1)[..., None]; t0, t1 = int(cy - ry) - 7, int(cy + ry) + 7
    up, dn = (cv2.GaussianBlur(p[r - 4:r + 1].mean(0, keepdims=True), (3, 1), 0) for r in (t0, t1 + 4))
    m = np.clip((yy - t0) / (t1 - t0), 0, 1)[..., None]; fill = up * (1 - m) + dn * m + rng.normal(0, 1.0, (h, w, 1))
    f[y:y + h, x:x + w] = np.clip(p * (1 - a) + fill * a, 0, 255)
    enc.stdin.write(f[:, X0:X0 + W].tobytes())
enc.stdin.close(); enc.wait(); print(n - SKIP, "frames; badge", log[0], log[len(log) // 2], log[-1])
