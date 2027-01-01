#!/usr/bin/env python3
"""relogo.py over many finished lessons, two at a time, with every check a new version must pass before it goes to Bunny.
  python3 tools/relogo_batch.py JOBS.json STATE_DIR
JOBS: [{"id": "M1L1", "title": "Modulo 1 - Leccion 1 (logo nuevo)", "src": path | null, "drive": file id | null, "seconds": length in Bunny}]
Per lesson: get the source (Drive) → same length as the one in Bunny → relogo → same frames, same length, same sound, no old logo
in any frame, nothing else changed → STATE_DIR/ID.json ({"ok": …, "why": …}) and ID.png, a sheet of the corner every 12 s.
Sources that came from Drive are deleted when done. Skips what is already ok."""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "..", ".raw", "relogo")
jobs, st = json.load(open(sys.argv[1])), sys.argv[2]; os.makedirs(st, exist_ok=True)
W, H = 384, 216


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True)


def info(f):
    v = json.loads(sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets,duration,r_frame_rate,width,height", "-of", "json", f).stdout)["streams"][0]
    return v


def audio(f):
    return sh("ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-c", "copy", "-f", "md5", "-").stdout.strip()


def frames(f):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps=1/6,scale={W}:{H}:in_color_matrix=bt709:in_range=tv", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)


def one(j):
    out, rep = os.path.join(RAW, "out", j["title"] + ".mp4"), os.path.join(st, j["id"] + ".json")
    if os.path.exists(rep) and json.load(open(rep)).get("ok"):
        return
    r = {"id": j["id"], "title": j["title"], "out": os.path.abspath(out)}; why = []
    src = j.get("src") or os.path.join(RAW, "src", j["id"] + ".mov")
    try:
        if not os.path.exists(src):
            for _ in range(4):
                c = sh("curl", "-sSL", "--fail", "--retry", "3", "-o", src, f"https://drive.usercontent.google.com/download?id={j['drive']}&export=download&confirm=t")
                if c.returncode == 0 and os.path.getsize(src) > 5e6:
                    break
                subprocess.run(["sleep", "60"])
            else:
                raise RuntimeError("download failed " + c.stderr[-200:])
        a = info(src); r["src"] = a
        if abs(float(a["duration"]) - j["seconds"]) > 1.6:
            raise RuntimeError(f"length {a['duration']} is not the one in Bunny ({j['seconds']})")
        t = sh("python3", os.path.join(HERE, "relogo.py"), src, out); r["relogo"] = json.loads(t.stdout.strip().splitlines()[-1])
        b = info(out); r["dst"] = b
        if abs(int(a["nb_read_packets"]) - int(b["nb_read_packets"])) > 1 or abs(float(a["duration"]) - float(b["duration"])) > .1: why.append("frames or length differ")
        if audio(src) != audio(out): why.append("sound differs")
        if r["relogo"]["in_doubt"]: why.append(f"{r['relogo']['in_doubt']} frames in doubt")
        d = json.loads(sh("python3", os.path.join(HERE, "relogo.py"), out, "x", "--dry").stdout.strip().splitlines()[-1]); r["left"] = d
        if d["with_logo"]: why.append(f"old logo left in {d['with_logo']} frames")
        e = sh("python3", os.path.join(HERE, "relogo_left.py"), out).stdout.strip(); r["around"] = e
        m = re.search(r"whole in (\d+) of (\d+)", e)
        if not m or m[1] != m[2] or int(m[2]) < 20: why.append("the new logo is not whole: " + e[-160:])
        k = re.search(r"on (\d+) frames", e)
        if not k or abs(int(k[1]) - r["relogo"]["with_logo"]) > 30: why.append(f"the new logo is on {k and k[1]} frames, the old one was on {r['relogo']['with_logo']}")
        if "bad frames: 0" not in e: why.append("something left around the new logo: " + e[-120:])
        x, y = frames(src), frames(out); worst = 0
        while True:
            p, q = x.stdout.read(W * H * 3), y.stdout.read(W * H * 3)
            if len(p) < W * H * 3 or len(q) < W * H * 3: break
            e = np.abs(np.frombuffer(p, np.uint8).astype(int) - np.frombuffer(q, np.uint8)).reshape(H, W, 3).mean(2); e[2:30, 325:382] = 0; worst = max(worst, float(e.mean()))
        x.kill(); y.kill(); r["rest_max_diff"] = round(worst, 2)
        if worst > 3: why.append(f"the rest of the picture changed ({worst:.1f})")
        sh("ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "fps=1/12,crop=420:190:1500:0,scale=280:-1,tile=12x9", "-frames:v", "1", "-update", "1", os.path.join(st, j["id"] + ".png"))
    except Exception as e:
        why.append(f"{type(e).__name__}: {e}")
    r["ok"], r["why"] = not why, why
    json.dump(r, open(rep, "w"), ensure_ascii=False, indent=1); print(j["id"], "OK" if r["ok"] else why, flush=True)
    if j.get("drive") and r["ok"] and os.path.exists(src): os.remove(src)


os.makedirs(os.path.join(RAW, "src"), exist_ok=True); os.makedirs(os.path.join(RAW, "out"), exist_ok=True)
with ThreadPoolExecutor(2) as ex:
    list(ex.map(one, jobs))
