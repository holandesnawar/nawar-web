#!/usr/bin/env python3
"""Analyse one finished recorded lesson (the editor's MOV/MP4 export) so its editing style can be described and
reproduced:
  python3 tools/analyze_final.py VIDEO OUTDIR
Writes to OUTDIR:
  stats.json      duration, size, fps, loudness (EBU R128), the timeline of layouts (one sample a second) merged into
                  segments, the slide changes (scene cuts measured on the slide area only, so the teacher's camera
                  moving does not count) and the full-camera / cover moments;
  sheet-all.jpg   a contact sheet over the whole lesson (about 30 frames, time-stamped);
  sheet-start.jpg the first 24 s, one frame a second; sheet-end.jpg the last 24 s;
  sheet-cuts.jpg  one frame right after each detected slide change (up to 40).
Layout per sampled second (frame scaled to 192×108):
  slide   — the designed slide fills the frame (blue or white Nawar ground) with the camera in its top-left slot;
  cover   — the cover: the camera fills the left panel (x < 632 of 1920) and the right side is the blue ground;
  camera  — the teacher full frame (little Nawar blue or pale slide ground anywhere).
"""
import json, os, subprocess, sys
import numpy as np

W, H = 192, 108


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_type,width,height,r_frame_rate,codec_name",
               "-of", "json", path]).stdout
    return json.loads(out)


def frames(path, fps=2):
    """yield (t, rgb array H×W×3) at `fps`, scaled to W×H (one decoding pass, threaded)."""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "0", "-i", path, "-vf", f"fps={fps},scale={W}:{H}:flags=fast_bilinear",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    n, k = W * H * 3, 0
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield k / fps, np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
        k += 1
    p.wait()


def ground_mask(a):
    """pixels that look like a Nawar slide ground: the blue gradient (#025DC7 → #120081) or the pale white one."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    blue = (b > 90) & (b > r + 40) & (b > g + 25)
    pale = (r > 215) & (g > 222) & (b > 235) & (b >= r)
    return blue | pale


def classify(a):
    m = ground_mask(a)
    right = m[:, int(W * 0.40):].mean()               # the content area of a slide
    left_panel = m[int(H * 0.35):, :int(W * 632 / 1920) - 2].mean()   # under the camera slot, left column
    if right < 0.25:
        return "camera"
    if left_panel < 0.10 and right > 0.5:
        return "cover"
    return "slide"


def segments(labels):
    segs = []
    for t, lab in labels:
        if segs and segs[-1][2] == lab:
            segs[-1][1] = t + 1
        else:
            segs.append([t, t + 1, lab])
    return [{"from": a, "to": b, "layout": l} for a, b, l in segs]


def slide_changes(samples, thr=9.0):
    """changes of the slide area only (x from 29 % of the width: right of the camera slot), from the 2 fps samples:
    the mean absolute difference between consecutive samples above `thr` (0–255 scale) is a change."""
    x0 = int(W * 0.29)
    out, prev = [], None
    for t, a in samples:
        cur = a[:, x0:]
        if prev is not None and np.abs(cur - prev).mean() > thr:
            if not out or t - out[-1] > 0.9:
                out.append(round(t, 1))
        prev = cur
    return out


def loudness(path):
    out = run(["ffmpeg", "-nostats", "-vn", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    res = {}
    for key, tag in (("I_LUFS", "I:"), ("LRA", "LRA:"), ("peak_dBFS", "Peak:")):
        vals = [l for l in out.splitlines() if l.strip().startswith(tag)]
        if vals:
            try:
                res[key] = float(vals[-1].split(":")[1].split()[0])
            except ValueError:
                pass
    return res


def sheet(path, out, times, cols, w=384):
    """a contact sheet of the frames at `times` (fast seeks), each stamped with its time."""
    import tempfile
    if not times:
        return
    with tempfile.TemporaryDirectory() as d:
        for i, t in enumerate(times):
            stamp = f"{int(t // 60)}\\:{t % 60:04.1f}"
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1", "-vf",
                 f"scale={w}:-2,drawtext=text='{stamp}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.7",
                 os.path.join(d, f"f{i:03d}.png")])
        rows = (len(times) + cols - 1) // cols
        run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, "f%03d.png"), "-vf", f"tile={cols}x{rows}", "-frames:v", "1", "-q:v", "3", out])


def main():
    path, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    info = probe(path)
    dur = float(info["format"]["duration"])
    samples = [(t, a) for t, a in frames(path, 2)]
    labels = [(int(t), classify(a)) for t, a in samples if abs(t - round(t)) < 1e-6]
    segs = segments(labels)
    cuts = slide_changes(samples)
    del samples
    counts = {k: sum(1 for _, l in labels if l == k) for k in ("slide", "cover", "camera")}
    stats = {"file": os.path.basename(path), "duration_s": round(dur, 2), "size_MB": round(int(info["format"]["size"]) / 1e6, 1),
             "streams": info["streams"], "loudness": loudness(path), "seconds_by_layout": counts,
             "layout_segments": segs, "camera_segments": [s for s in segs if s["layout"] == "camera"],
             "cover_segments": [s for s in segs if s["layout"] == "cover"], "slide_changes": cuts, "n_slide_changes": len(cuts)}
    json.dump(stats, open(os.path.join(outdir, "stats.json"), "w"), indent=1)
    step = max(1.0, dur / 30)
    sheet(path, os.path.join(outdir, "sheet-all.jpg"), [i * step for i in range(30)], 6)
    sheet(path, os.path.join(outdir, "sheet-start.jpg"), list(range(0, 24)), 6, w=320)
    sheet(path, os.path.join(outdir, "sheet-end.jpg"), [max(0, dur - 24 + i) for i in range(24)], 6, w=320)
    sheet(path, os.path.join(outdir, "sheet-cuts.jpg"), [c + 0.3 for c in cuts[:40]], 8, w=320)
    print(json.dumps({k: stats[k] for k in ("file", "duration_s", "seconds_by_layout", "n_slide_changes", "loudness")}))
    print("camera segments:", [(s["from"], s["to"]) for s in stats["camera_segments"]][:30])
    print("cover segments:", [(s["from"], s["to"]) for s in stats["cover_segments"]])


if __name__ == "__main__":
    main()
