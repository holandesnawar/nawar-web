#!/usr/bin/env python3
"""Audio/lip offset from lip closures: for every word that starts with p / b / m, the lips close and open again right
at the start of the word. Compare the moment the lips open (face mesh) with the word start (Scribe timestamps).
  python3 tools/bilabial_sync.py VIDEO SCRIBE.json --crop x,y,w,h --from S --to S [--scribe-offset S] [--video-offset S]
--scribe-offset: add to Scribe times to get the VIDEO's time base (e.g. the transcript started at 640 s of the file);
--video-offset: time of the video file that corresponds to t = 0 of the scribe base (for a cut/re-timed file).
Prints per-letter medians: offset = lip-release time − word start. In sync this is about 0 (± 0.04 s);
positive = the lips open AFTER the sound starts → the picture is late → delay the audio by that amount."""
import json, re, subprocess, sys
import numpy as np
import mediapipe as mp

FPS = 30


def arg(n, d=None, c=float):
    a = sys.argv
    return c(a[a.index(n) + 1]) if n in a else d


def apertures(path, crop, t0, t1):
    x, y, w, h = crop
    W = 360
    H = round(W * h / w / 2) * 2
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", path, "-an", "-vf",
                          f"fps={FPS},crop={w}:{h}:{x}:{y},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    fm = mp.solutions.face_mesh.FaceMesh(static_image_mode=False, max_num_faces=1)
    out, n = [], W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        r = fm.process(np.frombuffer(b, np.uint8).reshape(H, W, 3))
        if r.multi_face_landmarks:
            L = r.multi_face_landmarks[0].landmark
            out.append(abs(L[14].y - L[13].y) / (abs(L[152].y - L[10].y) + 1e-6))
        else:
            out.append(np.nan)
    p.wait()
    return np.array(out)


def main():
    video, scribe = sys.argv[1], sys.argv[2]
    crop = [int(v) for v in arg("--crop", c=str).split(",")]
    t0, t1 = arg("--from"), arg("--to")
    so, vo = arg("--scribe-offset", 0.0), arg("--video-offset", 0.0)
    words = [w for w in json.load(open(scribe))["words"] if w.get("type") == "word"]
    ap = apertures(video, crop, t0 - vo, t1 - vo)              # indexes: frame k ↔ scribe-base time t0 + k/FPS
    res = {}
    prev_end = -9
    for w in words:
        ws = w["start"] + so
        txt = re.sub(r"[^\wäëïöüéáíóú]", "", w["text"].lower())
        ok = True                                                # (closures happen mid-phrase too)
        prev_end = w["end"] + so
        if not txt or txt[0] not in "pbm" or not (t0 + 0.5 < ws < t1 - 0.5) or not ok:
            continue
        k0 = int(round((ws - t0) * FPS))
        seg = ap[max(0, k0 - 12): k0 + 10]                       # −0.4 s … +0.33 s
        if len(seg) < 15 or np.isnan(seg).any():
            continue
        kmin = int(np.argmin(seg[:20]))
        lo, hi = seg[kmin], seg[kmin:].max()
        if hi - lo < 0.012:                                      # no visible opening
            continue
        rel = next((i for i in range(kmin, len(seg)) if seg[i] > lo + 0.35 * (hi - lo)), None)
        if rel is None:
            continue
        t_rel = (max(0, k0 - 12) + rel) / FPS + t0
        res.setdefault(txt[0], []).append(t_rel - ws)
    allv = np.concatenate([np.array(v) for v in res.values()]) if res else np.array([])
    for k, v in sorted(res.items()):
        v = np.array(v)
        print(f"{k}: n={len(v):3d}  median {np.median(v):+.3f} s  IQR {np.percentile(v, 25):+.3f} … {np.percentile(v, 75):+.3f}")
    if len(allv):
        print(f"ALL: n={len(allv)}  median {np.median(allv):+.3f} s  (positive = picture late)")


if __name__ == "__main__":
    main()
