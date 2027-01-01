#!/usr/bin/env python3
"""Render a recorded lesson from a plan (JSON) — the teacher's raw camera + the designed slides (PNG states from
tools/render_deck.mjs) — in the Nawar format:
  python3 tools/lesson_video.py PLAN.json [--from S --to S] [--draft]
PLAN = {
  "raw":   "path/to/raw.mp4",            # the teacher's camera, with its sound
  "slides": "dir with slide-NN[--key].png",
  "out":   "path/to/out.mp4",
  "keep":  [[t0, t1], ...],              # raw-time intervals kept, in order (cuts between them); output = their concat
  "shots": [{"t": raw_time, "img": "slide-03--oog.png", "layout": "cover" | "slot"}, ...]
                                         # sorted; each shot lasts until the next one (or the end)
  "cover_dx": 0,                         # optional: px of the camera the cover crop moves right (a teacher sitting off centre)
  "lufs": -19, "true_peak": -1
}
Layouts (measured on the finished lessons, see PLAYBOOK.md):
  cover — the camera fills the left panel x 0–636 at full height (centre crop of the camera), over the cover slide;
  slot  — the slide full frame + the camera 16:9 with rounded corners (r 20) at x54 y91, 424×240 (covers the deck's
          412×230 placeholder at 64,92).
One continuous slide track (concat of PNGs with exact durations) under one continuous camera track, so there can be
no black frames or empty slot at a cut. Hard cuts only, no music. Sound: high-pass 70 Hz, then two-pass loudnorm
to `lufs` / `true_peak`.
--from/--to render only that part of the OUTPUT timeline (a preview). --draft: faster, lower-quality encode."""
import json, os, subprocess, sys, tempfile

W, H, FPS = 1920, 1080, 30
SLOT = (54, 91, 424, 240)       # x, y, w, h of the camera on a normal slide (even sizes for yuv420)
SLOT_R = 20
COVER_W = 636                   # the camera panel on the cover


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"command failed ({r.returncode}): {' '.join(cmd[:6])}…\n{r.stderr[-3000:]}")
    return r


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", path]).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    return float(d["format"]["duration"]), v["width"], v["height"]


def out_time(keep, t):
    """raw time → output time (a time inside a cut maps to the start of the next kept piece)."""
    acc = 0.0
    for a, b in keep:
        if t < a:
            return acc
        if t <= b:
            return acc + t - a
        acc += b - a
    return acc


def main():
    args = sys.argv[1:]
    plan_path = args[0]
    rng_from = float(args[args.index("--from") + 1]) if "--from" in args else None
    rng_to = float(args[args.index("--to") + 1]) if "--to" in args else None
    draft = "--draft" in args
    plan = json.load(open(plan_path))
    base = os.path.dirname(os.path.abspath(plan_path))
    P = lambda p: p if os.path.isabs(p) else os.path.normpath(os.path.join(base, p))
    raw, slides, out = P(plan["raw"]), P(plan["slides"]), P(plan["out"])
    # pieces on the frame grid, so every piece has exactly the same length in picture and sound (no drift)
    keep = [[round(a * FPS) / FPS, round(b * FPS) / FPS] for a, b in plan["keep"]]
    total = sum(b - a for a, b in keep)
    _, rw, rh = probe(raw)

    # shots in output time, as [start, end, img, layout]
    shots = []
    for i, s in enumerate(plan["shots"]):
        t0 = out_time(keep, s["t"])
        t1 = out_time(keep, plan["shots"][i + 1]["t"]) if i + 1 < len(plan["shots"]) else total
        if t1 - t0 > 1e-3:
            shots.append([t0, t1, s["img"], s.get("layout", "slot")])
    if shots and shots[0][0] < 1.0 / FPS + 1e-6:      # the first kept piece starts up to a frame before the first shot (frame-grid rounding)
        shots[0][0] = 0.0
    if not shots or shots[0][0] > 1e-3:
        sys.exit("the first shot must start at the beginning of the first kept piece")
    for s in shots:
        if not os.path.exists(os.path.join(slides, s[2])):
            sys.exit(f"missing slide image {s[2]}")

    # optional preview range (output time)
    lo, hi = (rng_from or 0.0), (rng_to if rng_to is not None else total)
    hi = min(hi, total)
    shots = [[max(a, lo) - lo, min(b, hi) - lo, img, lay] for a, b, img, lay in shots if b > lo and a < hi]
    # keep pieces clipped to the range, in raw time
    pieces, acc = [], 0.0
    for a, b in keep:
        oa, ob = acc, acc + (b - a)
        acc = ob
        ca, cb = max(oa, lo), min(ob, hi)
        if cb > ca:
            pieces.append((a + ca - oa, a + cb - oa))
    dur = hi - lo

    with tempfile.TemporaryDirectory() as tmp:
        # slide track: frame-exact durations (rounded on the 30 fps grid, so the track has no gaps or drift)
        lst = os.path.join(tmp, "slides.ffconcat")
        with open(lst, "w") as f:
            f.write("ffconcat version 1.0\n")
            prev = 0
            for a, b, img, _ in shots:
                fb = round(b * FPS)
                if fb <= prev:
                    continue
                f.write(f"file '{os.path.join(slides, img)}'\nduration {(fb - prev) / FPS:.6f}\n")
                prev = fb
            f.write(f"file '{os.path.join(slides, shots[-1][2])}'\n")
        # rounded-corner mask for the slot camera
        mask = os.path.join(tmp, "mask.png")
        x, y, w, h = SLOT
        r = SLOT_R
        expr = (f"if(lte(hypot(max(0\\,abs(X-{w/2-0.5})-{w/2-r})\\,max(0\\,abs(Y-{h/2-0.5})-{h/2-r}))\\,{r})\\,255\\,0)")
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s={w}x{h}:d=1", "-vf",
             f"format=gray,geq=lum='{expr}'", "-frames:v", "1", mask])
        cover = [(a, b) for a, b, _, lay in shots if lay == "cover"]
        cov_en = "+".join(f"between(t\\,{a:.3f}\\,{b - 0.0005:.3f})" for a, b in cover) or "0"
        # camera pieces → one stream
        fc, n = [], len(pieces)
        # one input per kept piece (-ss/-t on the input): trims of a single input make ffmpeg buffer every frame
        # waiting for the later pieces (out of memory on long lessons with many cuts)
        piece_inputs = []
        for i, (a, b) in enumerate(pieces):
            piece_inputs += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", raw]
            nf = round((b - a) * FPS)
            fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={FPS},tpad=stop_mode=clone:stop=2,trim=end_frame={nf},setpts=PTS-STARTPTS[v{i}];"
                      f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,apad,atrim=end_sample={round(nf / FPS * 48000)},asetpts=PTS-STARTPTS[a{i}]")
        fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca]")
        crop_w = round(rh * COVER_W / H / 2) * 2
        fc.append(f"[cv]fps={FPS},crop=iw:ih-2:0:0,scale={rw}:{rh},split[c1][c2]")   # 2px: some raws carry a green bottom line
        fc.append(f"[c1]scale={w}:{h}:flags=lanczos,format=yuva420p[s0];[s0][{n + 1}:v]alphamerge[slotcam]")
        fc.append(f"[c2]crop={crop_w}:{rh}:(iw-{crop_w})/2+{plan.get('cover_dx', 0)}:0,scale={COVER_W}:{H}:flags=lanczos[covcam]")
        fc.append(f"[{n}:v]fps={FPS},scale={W}:{H},format=yuv420p,trim=0:{dur:.3f}[bg]")
        fc.append(f"[bg][slotcam]overlay={x}:{y}:enable='not({cov_en})':eof_action=pass[b1]")
        fc.append(f"[b1][covcam]overlay=0:0:enable='{cov_en}':eof_action=pass,format=yuv420p[vout]")
        audio_chain = "[ca]highpass=f=70"
        # loudness: measure the kept audio, then normalise (two-pass)
        meas = subprocess.run(["ffmpeg", "-nostats", *piece_inputs, "-filter_complex",
                               ";".join(fc[:n + 1]).replace("[cv]", "[cvx]") + f";[cvx]nullsink;{audio_chain},loudnorm=I={plan.get('lufs', -19)}:TP={plan.get('true_peak', -1)}:LRA=11:print_format=json[aout]",
                               "-map", "[aout]", "-f", "null", "-"], capture_output=True, text=True).stderr
        if "{" not in meas:
            sys.exit("loudness measurement failed:\n" + meas[-3000:])
        js = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
        ln = (f"loudnorm=I={plan.get('lufs', -19)}:TP={plan.get('true_peak', -1)}:LRA=11:measured_I={js['input_i']}:"
              f"measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:"
              f"offset={js['target_offset']}:linear=true")
        fc.append(f"{audio_chain},{ln},aresample=48000[aout]")
        enc = ["-c:v", "libx264", "-preset", "veryfast" if draft else "medium", "-crf", "26" if draft else "18",
               "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]
        os.makedirs(os.path.dirname(out), exist_ok=True)
        run(["ffmpeg", "-v", os.environ.get("LV_LOG", "error"), "-y", *piece_inputs, "-f", "concat", "-safe", "0", "-i", lst, "-loop", "1", "-i", mask,
             "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", f"{dur:.3f}", *enc, out])
    print(json.dumps({"out": out, "duration": round(dur, 2), "shots": len(shots), "pieces": len(pieces),
                      "measured_input_I": js["input_i"]}))


if __name__ == "__main__":
    main()
