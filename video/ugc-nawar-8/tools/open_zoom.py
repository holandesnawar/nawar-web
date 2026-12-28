#!/usr/bin/env python3
"""The opening zoom: the whole picture (captions and chip included) snaps out from ×1.30 to ×1 in ~0.11 s with radial
motion blur, then stays normal. Copied from the client's reference (screen recording of 24 Dec 2026, a 24 fps reel),
where the four first frames fit these scale ranges (a full-shutter radial blur, centre ≈ 48 % of the height):
    f0 1.30→1.18   f1 1.16→1.05   f2 1.03→1.00   f3 sharp
Works on a finished render: only its first frames change; the audio is copied.

    python3 tools/open_zoom.py renders/x.raw.mp4 renders/x.zoom.mp4
"""
import os, subprocess, sys, tempfile
import cv2, numpy as np

T = [0.0, 1 / 24, 2 / 24, 0.11]          # scale curve, seconds → scale (measured)
S = [1.30, 1.17, 1.035, 1.0]
FPS, W, H, CY, SAMPLES = 30, 1080, 1920, 0.48, 40


def main(src, dst):
    n = int(np.ceil(T[-1] * FPS)); LOOK = n + 6
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-frames:v", str(LOOK), "-an", "-pix_fmt", "yuv444p", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(LOOK, 3, H, W).copy()
    # the renderer sometimes captures the first frame or two before their picture (blank) or before their type (no headline, no
    # caption), and frame 0 is the ad's thumbnail: the first good frame stands in for them (each has its own scale, so nothing
    # looks held)
    ok = lambda k: np.abs(fr[k, 0].astype(int) - fr[LOOK - 1, 0]).mean() < 40
    good = next(k for k in range(1, LOOK) if ok(k)); fr[:good] = fr[good]
    if good > 1:
        print(f"  frames 0-{good - 1} came out blank: frame {good} used in their place")
    out = []
    for k in range(n):
        ts = np.linspace(k / FPS, (k + 1) / FPS, SAMPLES)
        ss = np.interp(ts, T, S)
        print(f"  f{k}: x{ss[0]:.3f} -> x{ss[-1]:.3f}")
        for p in range(3):
            acc = np.zeros((H, W), np.float32); im = fr[k, p].astype(np.float32)
            for s in ss:
                M = np.float32([[s, 0, W / 2 * (1 - s)], [0, s, CY * H * (1 - s)]])
                acc += cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            out.append(np.clip(acc / SAMPLES + 0.5, 0, 255).astype(np.uint8))
    with tempfile.NamedTemporaryFile(suffix=".yuv") as f:
        f.write(np.stack(out).tobytes()); f.flush()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-f", "rawvideo", "-pix_fmt", "yuv444p", "-s", f"{W}x{H}", "-r", str(FPS), "-i", f.name,
                        "-filter_complex", f"[1:v]format=yuv420p[z];[0:v][z]overlay=eof_action=pass:format=yuv420,format=yuv420p[v]", "-map", "[v]", "-map", "0:a",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", dst], check=True)


main(*sys.argv[1:3])
