#!/usr/bin/env python3
"""Thumbnail for a finished lesson: the cover frame (teacher in the left panel + the cover slide) where the teacher
smiles most, from the first seconds of the video.
  python3 tools/cover_thumbnail.py VIDEO OUT.jpg [--seconds 14] [--candidates N]
Score per frame (mediapipe face mesh, 10 fps): mouth width + 2 × corners lifted − open mouth (talking) − closed eyes.
--candidates N also writes OUT-2.jpg … OUT-N.jpg (next best, ≥ 1 s apart) to choose by eye."""
import os, subprocess, sys
import numpy as np
import mediapipe as mp

W, H = 636, 1080                 # the camera panel of the cover layout


def arg(n, d, c=float):
    a = sys.argv
    return c(a[a.index(n) + 1]) if n in a else d


def main():
    video, out = sys.argv[1], sys.argv[2]
    dur, n = arg("--seconds", 14.0), arg("--candidates", 1, int)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-t", str(dur), "-i", video, "-an", "-vf", f"fps=10,crop={W}:{H}:0:0",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    fm = mp.solutions.face_mesh.FaceMesh(static_image_mode=False, max_num_faces=1, refine_landmarks=True)
    sc, k = [], 0
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        r = fm.process(np.frombuffer(b, np.uint8).reshape(H, W, 3))
        if r.multi_face_landmarks:
            L = r.multi_face_landmarks[0].landmark
            d = lambda i, j: np.hypot(L[i].x - L[j].x, (L[i].y - L[j].y) * H / W)
            face = d(234, 454)
            width = d(61, 291) / face
            lift = ((L[13].y + L[14].y) / 2 - (L[61].y + L[291].y) / 2) * H / W / face
            aper = d(13, 14) / face
            eyes = (d(159, 145) + d(386, 374)) / 2 / face
            sc.append((width + 2.0 * lift - 0.8 * max(0, aper - 0.06) + (0 if eyes > 0.045 else -1), k / 10))
        k += 1
    sc.sort(reverse=True)
    picked = []
    for s in sc:
        if all(abs(s[1] - q[1]) > 1.0 for q in picked):
            picked.append(s)
        if len(picked) == n:
            break
    if not picked:                                    # no face found: a frame 1 s in
        picked = [(0.0, 1.0)]
    base, ext = os.path.splitext(out)
    for i, (s, t) in enumerate(picked):
        path = out if i == 0 else f"{base}-{i + 1}{ext}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-q:v", "2", path], check=True)
        print(f"{path}  t={t:.1f}s  score={s:.3f}")


if __name__ == "__main__":
    main()
