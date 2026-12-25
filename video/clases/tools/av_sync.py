#!/usr/bin/env python3
"""Measure audio/lip sync of a talking-head clip: the lag between mouth motion and the voice, per window, so both a
constant offset and a drift over the lesson show up.
  python3 tools/av_sync.py VIDEO --roi x,y,w,h [--from S --to S] [--win 60] [--step 60]
ROI = the mouth area in the source frame (pixels). Prints one line per window: start, best lag (s, positive = the
audio comes LATER than the picture) and the correlation peak, then the median and a linear fit lag(t).
Method: mouth-motion energy (mean absolute frame difference in the ROI, 30 Hz) vs speech energy (RMS of the
300–3000 Hz band, 30 Hz); the onsets of both are cross-correlated over ±1 s."""
import json, subprocess, sys
import numpy as np

FPS = 30


def arg(name, default=None, cast=float):
    a = sys.argv
    return cast(a[a.index(name) + 1]) if name in a else default


def video_motion(path, roi, t0, t1):
    x, y, w, h = roi
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", path, "-vf",
           f"fps={FPS},crop={w}:{h}:{x}:{y},scale=96:-2,format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    hh = round(96 * h / w / 2) * 2
    fr = np.frombuffer(raw, np.uint8)
    n = len(fr) // (96 * hh)
    fr = fr[: n * 96 * hh].reshape(n, hh, 96).astype(np.float32)
    m = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    return np.concatenate([[0], m])


def audio_energy(path, t0, t1):
    sr = 16000
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", path, "-vn", "-ac", "1", "-ar", str(sr),
           "-af", "highpass=f=300,lowpass=f=3000", "-f", "s16le", "-"]
    a = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.int16).astype(np.float32)
    hop = sr // FPS
    n = len(a) // hop
    return np.sqrt((a[: n * hop].reshape(n, hop) ** 2).mean(axis=1) + 1e-9)


def onset(s):
    s = np.log(s + 1e-3)
    d = np.diff(s, prepend=s[0])
    d[d < 0] = 0
    return (d - d.mean()) / (d.std() + 1e-9)


def best_lag(v, a, maxlag=30):
    n = min(len(v), len(a))
    v, a = onset(v[:n]), onset(a[:n])
    best = (-9, 0)
    scores = []
    for L in range(-maxlag, maxlag + 1):       # audio shifted by L frames: a[t+L] ~ v[t]
        if L >= 0:
            c = float(np.mean(v[: n - L] * a[L:]))
        else:
            c = float(np.mean(v[-L:] * a[: n + L]))
        scores.append(c)
        if c > best[0]:
            best = (c, L)
    return best[1] / FPS, best[0], scores


def main():
    path = sys.argv[1]
    roi = [int(v) for v in arg("--roi", cast=str).split(",")]
    d = float(json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path],
                                        capture_output=True, text=True).stdout)["format"]["duration"])
    t_from, t_to = arg("--from", 0.0), arg("--to", d)
    win, step = arg("--win", 60.0), arg("--step", 60.0)
    rows = []
    t = t_from
    while t + win / 2 <= t_to:
        t1 = min(t + win, t_to)
        v = video_motion(path, roi, t, t1)
        a = audio_energy(path, t, t1)
        lag, peak, _ = best_lag(v, a)
        rows.append((t, lag, peak))
        print(f"{t:8.1f}s  lag {lag:+.3f}s  peak {peak:.3f}", flush=True)
        t += step
    good = [(t, l) for t, l, p in rows if p > 0.15]
    if good:
        ts, ls = np.array([g[0] for g in good]), np.array([g[1] for g in good])
        k, b = np.polyfit(ts, ls, 1) if len(good) > 1 else (0.0, ls[0])
        print(json.dumps({"median_lag": float(np.median(ls)), "fit_lag_at_t": f"{b:+.3f} + {k:+.6f}*t", "windows_used": len(good)}))


if __name__ == "__main__":
    main()
