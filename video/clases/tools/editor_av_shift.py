#!/usr/bin/env python3
"""How much did the editor move the picture against the sound? Compare a finished lesson with its raw camera file:
  python3 tools/editor_av_shift.py FINAL RAW --from S --to S [--slot x,y,w,h]
1) audio: cross-correlate the final's sound with the raw's → raw_audio_time = final_time + oa
2) picture: for frames of the final, the camera inside the slot is matched against the raw frames (scaled to the
   slot) around final_time + oa → raw_video_time = final_time + ov
shift = oa − ov (> 0: the editor shows each picture LATER than the raw file did, i.e. delays the video)."""
import subprocess, sys
import numpy as np


def arg(n, d=None, c=float):
    a = sys.argv
    return c(a[a.index(n) + 1]) if n in a else d


def pcm(path, t0, dur, sr=8000):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(dur), "-i", path, "-vn", "-ac", "1", "-ar", str(sr),
                        "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.int16).astype(np.float32)


def frames(path, t0, dur, crop=None, size=(424, 240), fps=30):
    w, h = size
    vf = f"fps={fps}," + (f"crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]}," if crop else "") + f"scale={w}:{h},format=gray"
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(dur), "-i", path, "-an", "-vf", vf, "-f", "rawvideo", "-"],
                       capture_output=True).stdout
    a = np.frombuffer(r, np.uint8)
    n = len(a) // (w * h)
    return a[: n * w * h].reshape(n, h, w).astype(np.float32)


def main():
    final, raw = sys.argv[1], sys.argv[2]
    t0, t1 = arg("--from"), arg("--to")
    slot = [int(v) for v in arg("--slot", "54,91,424,240", str).split(",")]
    sr = 8000
    # 1) audio offset: envelope (10 ms) cross-correlation over ±40 s, then waveform refine ±20 ms
    def env(x):
        h = sr // 100
        m = len(x) // h
        e = np.log(np.sqrt((x[: m * h].reshape(m, h) ** 2).mean(axis=1)) + 1)
        return (e - e.mean()) / (e.std() + 1e-9)
    fa = pcm(final, t0, t1 - t0)
    base = max(0, t0 - 40)
    ra = pcm(raw, base, (t1 - t0) + 80)
    fe, re_ = env(fa), env(ra)
    n = len(fe)
    sc = [float(np.dot(fe, re_[k:k + n])) / n for k in range(0, len(re_) - n)]
    k0 = int(np.argmax(sc))
    best = (sc[k0], k0 * (sr // 100))
    m = len(fa)
    for k in range(max(0, best[1] - 160), min(len(ra) - m, best[1] + 160)):
        c = float(np.dot(fa, ra[k:k + m]) / (np.linalg.norm(ra[k:k + m]) * np.linalg.norm(fa) + 1e-9))
        if c > best[0] or k == max(0, best[1] - 160):
            best = (c, k) if c > (best[0] if k != max(0, best[1] - 160) else -9) else best
    oa = base + best[1] / sr - t0
    print(f"audio: raw = final + {oa:.4f} s (corr {best[0]:.3f})")
    # 2) picture offset, frame by frame
    inset = (16, 14, 392, 212)
    F = frames(final, t0, t1 - t0, crop=slot)
    R = frames(raw, t0 + oa - 2, (t1 - t0) + 4)
    def cut(a):
        x, y, w, h = inset
        return a[:, y:y + h, x:x + w]
    F, R = cut(F), cut(R)
    F -= F.mean(axis=(1, 2), keepdims=True)
    R -= R.mean(axis=(1, 2), keepdims=True)
    ovs = []
    for i in range(0, len(F), 15):                      # every 0.5 s
        if F[i].std() < 6:                               # no camera here (full slide / cover)
            continue
        centre = i + 60                                  # raw index of final frame i if ov == oa
        lo, hi = max(0, centre - 45), min(len(R), centre + 46)
        errs = [float(np.mean((R[j] - F[i]) ** 2)) for j in range(lo, hi)]
        j = lo + int(np.argmin(errs))
        srt = sorted(errs)
        if srt[1] - srt[0] < 1e-3 and False:
            continue
        ovs.append((j - centre) / 30.0)
    ovs = np.array(ovs)
    print(f"picture: {len(ovs)} frames; raw_video − raw_audio offset per frame: median {np.median(ovs):+.3f} s, "
          f"mean {ovs.mean():+.3f}, p25 {np.percentile(ovs, 25):+.3f}, p75 {np.percentile(ovs, 75):+.3f}")
    print(f"shift (editor delays the picture by) ≈ {-np.median(ovs):+.3f} s")


if __name__ == "__main__":
    main()
