#!/usr/bin/env python3
"""Measure audio/lip sync with the face mesh: lip opening per video frame vs voice energy, cross-correlated per
window, so a constant offset and a drift both show up.
  python3 tools/lip_sync.py VIDEO --crop x,y,w,h --from S --to S [--win 60] [--json OUT.json]
--crop: a box around the teacher's face in the source frame (pixels; speeds up the face mesh).
Output per window: lag in seconds (positive = the VOICE comes LATER than the lips; to fix, delay the picture by that
amount or advance the audio) and the correlation peak. Also reports the real (unique) frame rate of the window:
cameras that drop frames write the same picture several times (mpdecimate-style duplicates)."""
import json, subprocess, sys
import numpy as np
import mediapipe as mp

FPS = 30


def arg(name, default=None, cast=float):
    a = sys.argv
    return cast(a[a.index(name) + 1]) if name in a else default


def lip_track(path, crop, t0, t1):
    x, y, w, h = crop
    W = 360
    H = round(W * h / w / 2) * 2
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", path, "-an", "-vf",
           f"fps={FPS},crop={w}:{h}:{x}:{y},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    fm = mp.solutions.face_mesh.FaceMesh(static_image_mode=False, max_num_faces=1, refine_landmarks=False)
    n = W * H * 3
    ap, prev, last, uniq = [], None, np.nan, 0
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        small = f[::4, ::4].astype(np.int16)
        if prev is None or np.abs(small - prev).mean() > 0.6:      # a new picture (not a duplicated frame)
            uniq += 1
            r = fm.process(f)
            if r.multi_face_landmarks:
                L = r.multi_face_landmarks[0].landmark
                face = abs(L[152].y - L[10].y) + 1e-6
                last = abs(L[14].y - L[13].y) / face
            prev = small
        ap.append(last)
    p.wait()
    a = np.array(ap, float)
    if np.isnan(a).all():
        return a, 0
    a[np.isnan(a)] = np.nanmean(a)
    return a, uniq / max(1e-6, (t1 - t0))


def voice(path, t0, t1):
    sr = 16000
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", path, "-vn", "-ac", "1", "-ar", str(sr),
           "-af", "highpass=f=200,lowpass=f=3500", "-f", "s16le", "-"]
    a = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.int16).astype(np.float32)
    hop = sr // FPS
    n = len(a) // hop
    return np.log(np.sqrt((a[: n * hop].reshape(n, hop) ** 2).mean(axis=1)) + 1.0)


def z(s, k=3):
    if k > 1:
        s = np.convolve(s, np.ones(k) / k, mode="same")
    return (s - s.mean()) / (s.std() + 1e-9)


def lag_of(lips, vox, maxlag=24):
    n = min(len(lips), len(vox))
    a, b = z(lips[:n]), z(vox[:n])
    best, scores = (-9.0, 0), {}
    for L in range(-maxlag, maxlag + 1):       # voice shifted by L frames: vox[t+L] ~ lips[t]
        c = float(np.mean(a[: n - L] * b[L:])) if L >= 0 else float(np.mean(a[-L:] * b[: n + L]))
        scores[L] = c
        if c > best[0]:
            best = (c, L)
    return best[1] / FPS, best[0]


def main():
    path = sys.argv[1]
    crop = [int(v) for v in arg("--crop", cast=str).split(",")]
    t_from, t_to, win = arg("--from", 0.0), arg("--to"), arg("--win", 60.0)
    rows, t = [], t_from
    while t + win / 2 <= t_to:
        t1 = min(t + win, t_to)
        lips, ufps = lip_track(path, crop, t, t1)
        lag, peak = lag_of(lips, voice(path, t, t1))
        rows.append({"t": round(t, 1), "lag": round(lag, 3), "peak": round(peak, 3), "unique_fps": round(ufps, 1)})
        print(f"{t:8.1f}s  lag {lag:+.3f}s  peak {peak:.3f}  unique fps {ufps:.1f}", flush=True)
        t += win
    good = [r for r in rows if r["peak"] > 0.2]
    summary = {"windows": rows}
    if good:
        ls = np.array([r["lag"] for r in good])
        ts = np.array([r["t"] for r in good])
        k, b = np.polyfit(ts, ls, 1) if len(good) > 2 else (0.0, float(np.median(ls)))
        summary.update({"median_lag": float(np.median(ls)), "drift_per_min": float(k * 60), "used": len(good)})
        print(json.dumps({k_: v for k_, v in summary.items() if k_ != "windows"}))
    out = arg("--json", cast=str)
    if out:
        json.dump(summary, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
