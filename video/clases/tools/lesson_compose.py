#!/usr/bin/env python3
"""YouTube-style lesson render with brand transitions, full-screen teacher moments, a soft music bed and light SFX.
  python3 tools/lesson_compose.py PLAN.json [--from S --to S] [--out FILE] [--no-music] [--no-sfx]
PLAN as for tools/lesson_video.py (raw, slides, out, keep, shots, lufs) plus:
  shots[].layout: "cover" | "slot" | "full" (the teacher full screen, Nawar logo top-right)
  "music": path to the bed (looped), "music_lufs": -36, "sfx": {"wipe": path, "zoom": path}, "sfx_lufs": -28
  (music and SFX levels are set from their measured loudness)
Transitions (automatic, from consecutive shots):
  · another slide (or cover → slide): a brand wipe — a diagonal navy band with a light-blue edge sweeps left → right
    (0.5 s); the camera slot stays on top when both sides have it;
  · slide → full: the camera box grows from the slot to the full frame (0.45 s, ease in-out); full → slide: it shrinks
    back into the slot over the next slide;
  · highlight changes on the same slide: instant (as before).
Sound: the voice normalised to `lufs` (two-pass), the music looped, at `music_lufs` and ducked under the voice
(sidechain), faded in/out; a soft whoosh on each wipe and a soft swoosh on each zoom."""
import json, math, os, subprocess, sys, tempfile
import numpy as np
import cv2

W, H, FPS = 1920, 1080, 30
SLOT = (54, 91, 424, 240)
SLOT_R = 20
COVER_W = 636
WIPE, ZOOM = 0.5, 0.45
NAVY, SKY = (18, 0, 129), (154, 216, 255)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(cmd[:8])}…\n{r.stderr[-2500:]}")
    return r


def lufs(path):
    e = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(e[e.rindex("I:"):].split()[1])


def ease(p):
    p = min(1.0, max(0.0, p))
    return 4 * p * p * p if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2


def out_time(keep, t):
    acc = 0.0
    for a, b in keep:
        if t < a:
            return acc
        if t <= b:
            return acc + t - a
        acc += b - a
    return acc


def rounded_mask(w, h, r):
    m = np.zeros((h, w), np.uint8)
    r = int(max(0, min(r, w // 2, h // 2)))
    if r == 0:
        m[:] = 255
    else:
        cv2.rectangle(m, (r, 0), (w - 1 - r, h - 1), 255, -1)
        cv2.rectangle(m, (0, r), (w - 1, h - 1 - r), 255, -1)
        for cx, cy in ((r, r), (w - 1 - r, r), (r, h - 1 - r), (w - 1 - r, h - 1 - r)):
            cv2.circle(m, (cx, cy), r, 255, -1, lineType=cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (3, 3), 0)
    return (m.astype(np.float32) / 255.0)[..., None]


class Assets:
    def __init__(self, slides_dir, logo):
        self.dir, self.cache = slides_dir, {}
        lg = cv2.imread(logo, cv2.IMREAD_UNCHANGED)
        h = 44
        lg = cv2.resize(lg, (round(lg.shape[1] * h / lg.shape[0]), h), interpolation=cv2.INTER_AREA)
        rgb = cv2.cvtColor(lg[..., :3], cv2.COLOR_BGR2RGB).astype(np.float32)
        la = (lg[..., 3:4].astype(np.float32) / 255.0) if lg.shape[2] == 4 else np.ones(lg.shape[:2] + (1,), np.float32)
        # the logo on a white pill, so it reads over any background in the full-screen shots
        px, py = 22, 12
        ph, pw = lg.shape[0] + 2 * py, lg.shape[1] + 2 * px
        pill = np.full((ph, pw, 3), 255, np.float32)
        pill[py:py + lg.shape[0], px:px + lg.shape[1]] = rgb * la + 255 * (1 - la)
        self.logo, self.logo_a = pill, rounded_mask(pw, ph, ph // 2) * 0.94
        self.slot_mask = rounded_mask(SLOT[2], SLOT[3], SLOT_R)

    def slide(self, name):
        if name not in self.cache:
            if len(self.cache) > 40:
                self.cache.clear()
            im = cv2.imread(os.path.join(self.dir, name), cv2.IMREAD_COLOR)
            self.cache[name] = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        return self.cache[name]


def put(dst, src, x, y, mask):
    h, w = src.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    m = mask[y0 - y:y1 - y, x0 - x:x1 - x]
    d = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (s * m + d * (1 - m)).astype(np.uint8)


def frame_for(layout, img, cam, A):
    """a full frame for one shot (no transition)"""
    if layout == "full":
        f = cv2.resize(cam, (W, H), interpolation=cv2.INTER_LINEAR)
        lx, ly = W - 56 - A.logo.shape[1], 44
        reg = f[ly:ly + A.logo.shape[0], lx:lx + A.logo.shape[1]].astype(np.float32)
        f[ly:ly + A.logo.shape[0], lx:lx + A.logo.shape[1]] = (A.logo * A.logo_a + reg * (1 - A.logo_a)).astype(np.uint8)
        return f
    f = A.slide(img).copy()
    if layout == "cover":
        ch, cw = cam.shape[:2]
        crop_w = round(ch * COVER_W / H)
        x0 = (cw - crop_w) // 2
        f[:, :COVER_W] = cv2.resize(cam[:, x0:x0 + crop_w], (COVER_W, H), interpolation=cv2.INTER_LINEAR)
    else:
        put(f, cv2.resize(cam, (SLOT[2], SLOT[3]), interpolation=cv2.INTER_AREA), SLOT[0], SLOT[1], A.slot_mask)
    return f


def camera_box(cam, x, y, w, h, r):
    w, h = max(2, int(round(w))), max(2, int(round(h)))
    return cv2.resize(cam, (w, h), interpolation=cv2.INTER_LINEAR), rounded_mask(w, h, r), int(round(x)), int(round(y))


_yy = np.arange(H, dtype=np.float32)[:, None]
_xx = np.arange(W, dtype=np.float32)[None, :]


def wipe(fa, fb, p):
    """diagonal sweep left → right: B behind the band, A ahead of it"""
    slope = 0.26                                  # the band leans like a «/»
    span = W + 2 * 400
    front = -400 + ease(p) * span                 # x of the leading edge at mid height
    edge = front + (_yy - H / 2) * -slope         # per row
    band = 120
    out = fa.copy()
    showb = _xx < (edge - band)
    inband = (_xx >= edge - band) & (_xx < edge - 14)
    inedge = (_xx >= edge - 14) & (_xx < edge)
    out[showb] = fb[showb]
    out[inband] = NAVY
    out[inedge] = SKY
    return out


def main():
    a = sys.argv
    plan_path = a[1]
    rf = float(a[a.index("--from") + 1]) if "--from" in a else None
    rt = float(a[a.index("--to") + 1]) if "--to" in a else None
    plan = json.load(open(plan_path))
    base = os.path.dirname(os.path.abspath(plan_path))
    P = lambda p: p if os.path.isabs(p) else os.path.normpath(os.path.join(base, p))
    raw, slides = P(plan["raw"]), P(plan["slides"])
    out = P(a[a.index("--out") + 1]) if "--out" in a else P(plan.get("out_compose", plan["out"].replace(".mp4", " (YouTube).mp4")))
    keep = [[round(x * FPS) / FPS, round(y * FPS) / FPS] for x, y in plan["keep"]]
    total = sum(y - x for x, y in keep)
    shots = []
    for i, s in enumerate(plan["shots"]):
        t0 = out_time(keep, s["t"])
        t1 = out_time(keep, plan["shots"][i + 1]["t"]) if i + 1 < len(plan["shots"]) else total
        if t1 - t0 > 1e-3:
            shots.append({"t0": t0, "t1": t1, "img": s["img"], "layout": s.get("layout", "slot")})
    lo, hi = (rf or 0.0), min(rt if rt is not None else total, total)

    # transitions start at each shot change
    def slide_no(img):
        return img.split("--")[0]
    trans = []                                    # (start, kind, i_prev, i_next)
    for i in range(1, len(shots)):
        A_, B_ = shots[i - 1], shots[i]
        if A_["layout"] != "full" and B_["layout"] == "full":
            trans.append((B_["t0"], "expand", i - 1, i))
        elif A_["layout"] == "full" and B_["layout"] != "full":
            trans.append((B_["t0"], "shrink", i - 1, i))
        elif slide_no(A_["img"]) != slide_no(B_["img"]) or A_["layout"] != B_["layout"]:
            trans.append((B_["t0"], "wipe", i - 1, i))

    A = Assets(slides, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lecciones", "M5L4", "assets", "nawar.png"))
    with tempfile.TemporaryDirectory() as tmp:
        # 1) the cut camera + voice (frame-exact pieces), only the range we render
        pieces, acc = [], 0.0
        for x, y in keep:
            ox, oy = acc, acc + (y - x)
            acc = oy
            cx, cy = max(ox, lo), min(oy, hi)
            if cy > cx:
                pieces.append((x + cx - ox, x + cy - ox))
        inputs, fc = [], []
        for i, (x, y) in enumerate(pieces):
            nf = round((y - x) * FPS)
            inputs += ["-ss", f"{x:.3f}", "-t", f"{y - x:.3f}", "-i", raw]
            fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={FPS},scale=1280:720,tpad=stop_mode=clone:stop=2,trim=end_frame={nf},setpts=PTS-STARTPTS[v{i}];"
                      f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,apad,atrim=end_sample={round(nf / FPS * 48000)},asetpts=PTS-STARTPTS[a{i}]")
        n = len(pieces)
        fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca]")
        cut = os.path.join(tmp, "cut.mkv")
        run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[cv]", "-map", "[ca]",
             "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12", "-c:a", "pcm_s16le", cut])

        # 2) picture: compose every frame in Python, pipe to the encoder
        vid = os.path.join(tmp, "video.mp4")
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", cut, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", vid],
                               stdin=subprocess.PIPE)
        nfr = round((hi - lo) * FPS)
        cw, ch = 1280, 720
        si = 0
        for k in range(nfr):
            buf = dec.stdout.read(cw * ch * 3)
            if len(buf) < cw * ch * 3:
                break
            cam = np.frombuffer(buf, np.uint8).reshape(ch, cw, 3)
            t = lo + k / FPS
            while si + 1 < len(shots) and shots[si + 1]["t0"] <= t + 1e-6:
                si += 1
            cur = shots[si]
            tr = next(((ts, kind, ia, ib) for ts, kind, ia, ib in trans if ts <= t < ts + (WIPE if kind == "wipe" else ZOOM)), None)
            if tr is None:
                f = frame_for(cur["layout"], cur["img"], cam, A)
            else:
                ts, kind, ia, ib = tr
                Sa, Sb = shots[ia], shots[ib]
                if kind == "wipe":
                    p = (t - ts) / WIPE
                    both_slot = Sa["layout"] == "slot" and Sb["layout"] == "slot"
                    fa = A.slide(Sa["img"]).copy() if both_slot else frame_for(Sa["layout"], Sa["img"], cam, A)
                    fb = A.slide(cur["img"]).copy() if both_slot else frame_for(cur["layout"], cur["img"], cam, A)
                    f = wipe(fa, fb, p)
                    if both_slot:
                        put(f, cv2.resize(cam, (SLOT[2], SLOT[3]), interpolation=cv2.INTER_AREA), SLOT[0], SLOT[1], A.slot_mask)
                else:
                    p = ease((t - ts) / ZOOM)
                    if kind == "shrink":
                        p = 1 - p
                        bg = A.slide(cur["img"]).copy()
                    else:
                        bg = A.slide(Sa["img"]).copy()
                    x0, y0, w0, h0 = SLOT
                    box = camera_box(cam, x0 * (1 - p), y0 * (1 - p), w0 + (W - w0) * p, h0 + (H - h0) * p, SLOT_R * (1 - p))
                    f = bg
                    put(f, box[0], box[2], box[3], box[1])
            enc.stdin.write(f.tobytes())
        enc.stdin.close()
        enc.wait()
        dec.kill()

        # 3) sound: voice (two-pass loudnorm) + ducked music bed + SFX
        I, TP = plan.get("lufs", -19), plan.get("true_peak", -1)
        meas = subprocess.run(["ffmpeg", "-nostats", "-i", cut, "-vn", "-af", f"highpass=f=70,loudnorm=I={I}:TP={TP}:LRA=11:print_format=json",
                               "-f", "null", "-"], capture_output=True, text=True).stderr
        js = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
        voice_chain = (f"highpass=f=70,loudnorm=I={I}:TP={TP}:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
                       f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000")
        dur = hi - lo
        ins = ["-i", cut]
        fa = [f"[0:a]{voice_chain},asplit=2[vo][sc]"]
        mix = ["[vo]"]
        if plan.get("music") and "--no-music" not in a:
            ins += ["-stream_loop", "-1", "-i", P(plan["music"])]
            ml = plan.get("music_lufs", -36)
            gain = ml - lufs(P(plan["music"]))
            fa.append(f"[1:a]aresample=48000,atrim=0:{dur:.3f},volume={gain}dB,afade=t=in:d=2,afade=t=out:st={max(0, dur - 3):.3f}:d=3[mb];"
                      f"[mb][sc]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=600:makeup=1[mus]")
            mix.append("[mus]")
        else:
            fa.append("[sc]anullsink")
        if plan.get("sfx") and "--no-sfx" not in a:
            idx = 1 + (1 if plan.get("music") and "--no-music" not in a else 0)
            sl = plan.get("sfx_lufs", -28)
            sgain = {k: sl - lufs(P(v)) for k, v in plan["sfx"].items()}
            events = [(ts - lo, kind) for ts, kind, _, _ in trans if lo <= ts < hi]
            labels = []
            for j, (te, kind) in enumerate(events):
                key = "wipe" if kind == "wipe" else "zoom"
                ins += ["-i", P(plan["sfx"][key])]
                sdb = sgain[key]
                d = max(0, int((te - (0.12 if kind == "wipe" else 0.05)) * 1000))
                fa.append(f"[{idx + j}:a]aresample=48000,volume={sdb}dB,adelay={d}|{d}[s{j}]")
                labels.append(f"[s{j}]")
            if labels:
                fa.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{dur:.3f}[sfx]")
                mix.append("[sfx]")
        fa.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,alimiter=limit=0.84[aout]")
        aud = os.path.join(tmp, "audio.wav")
        run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fa), "-map", "[aout]", "-t", f"{dur:.3f}", aud])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-movflags", "+faststart", "-shortest", out])
    print(json.dumps({"out": out, "duration": round(hi - lo, 2), "transitions": len([1 for ts, *_ in trans if lo <= ts < hi])}))


if __name__ == "__main__":
    main()
