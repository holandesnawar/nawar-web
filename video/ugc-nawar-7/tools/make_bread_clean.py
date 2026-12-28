#!/usr/bin/env python3
"""stock-bread: Mixkit #995 (bagel stall), the handwriting wiped off the small blackboards (static camera). 24 fps → every frame once at 30 fps."""
import cv2, numpy as np, subprocess, sys
SRC, OUT = sys.argv[1:3]; X0, T0, N = 1330, 0.85, 48
p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(T0), "-i", SRC, "-vf", f"crop=1216:2160:{X0}:0", "-frames:v", str(N), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
F = np.frombuffer(p, np.uint8).reshape(-1, 2160, 1216, 3); print(F.shape)
print("camera shift px", [tuple(np.round(cv2.phaseCorrelate(np.float32(F[0][700:1900, :, 1]), np.float32(F[k][700:1900, :, 1]))[0], 2)) for k in (12, 24, 47)])
med = np.median(F[::4], 0).astype(np.uint8); g = cv2.cvtColor(med, cv2.COLOR_BGR2GRAY)
POLY = [[(446,726),(842,680),(808,980),(396,1032)],[(222,1975),(674,1856),(640,2159),(186,2159)]]; reg = np.zeros(g.shape, np.uint8)
for q in POLY: cv2.fillPoly(reg, [np.array(q, np.int32)], 255)
base = cv2.morphologyEx(cv2.GaussianBlur(g, (0, 0), 2), cv2.MORPH_OPEN, np.ones((41, 41), np.uint8))
m = ((g.astype(int) - base > 9) & (reg > 0)).astype(np.uint8) * 255; m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) & reg
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1216x2160", "-r", "30", "-i", "-", "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264",
                        "-crf", "14", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
rng = np.random.default_rng(7); a = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32)[..., None] / 255
for f in F:
    s = cv2.resize(cv2.inpaint(cv2.resize(f, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(m, None, fx=.5, fy=.5, interpolation=cv2.INTER_NEAREST), 6, cv2.INPAINT_TELEA), (1216, 2160), interpolation=cv2.INTER_CUBIC)
    enc.stdin.write(np.clip(f * (1 - a) + (s + rng.normal(0, 1.5, f.shape)) * a, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
