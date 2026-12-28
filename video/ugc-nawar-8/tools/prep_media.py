#!/usr/bin/env python3
"""The take and the stock clips → assets/video/.

take.mp4 (the same file in ugc-nawar-7 and ugc-nawar-8: a hard link) — .raw/test2.mp4 on a zero-based timeline: the source's
video starts at 0.066 s and its audio at 0.000, so the video's PTS are shifted by −0.066 and the first 0.066 s of audio are
trimmed: the A/V relation a player shows is kept exactly (checked on the recording's own edits: where the room noise changes
with a picture cut, it does so 0.05–0.06 s after frame/30 in the raw audio, i.e. on the cut once shifted). So a time of
tools/align/takes.json is `t − 0.066` in take.mp4, and frame k is shown over [k/30, (k+1)/30).

Repeated frames: the recording was exported from an online editor that shows five frames twice (REPEATED: the second copy).
Each is replaced by the frame halfway between its neighbours (optical flow), so nothing stands still, no frame is added or
dropped and the lip sync does not move.

Voice: highpass 80 Hz, a light FFT denoise, a gain per stretch (GAINS: she talks closer or softer from one take to the next),
loudness −16 LUFS (two-pass loudnorm, linear). Picture: a touch of contrast, keyframe every 15 frames (fast seeks).

stock-*.mp4 — the Mixkit clips (free license) cropped from 4K, 30 fps, silent, all with one natural grade: a per-clip fix
to neutral (cast, gamma, saturation), then the same soft finish (LOOK) on every one. stock-teacher-* are not stock: two
teachers of the academy in their own lessons.

    python3 tools/prep_media.py [take | voice] [stock-name …]        # nothing = everything; voice = only the sound of take.mp4
"""
import json, os, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW, OUT = os.path.join(ROOT, ".raw"), os.path.join(ROOT, "assets", "video")
TWIN = os.path.join(ROOT, "..", "ugc-nawar-7", "assets", "video", "take.mp4")
V_START = 0.066            # the source's video start_time (audio starts at 0)
REPEATED = [1, 405, 2290, 2954, 3013]     # frames identical to the one before them in test2.mp4 (0-based)
# (from, to, dB) in take seconds; every edge is in silence
GAINS = [
    (42.0, 47.6, 0.8),        # «Ya hiciste… sin tus seres queridos» (B)
    (59.23, 63.5, 1.7),       # «Pero si te explican en español…»
    (63.5, 67.15, 3.2),       # «Y un día te pasa algo pequeño…»: almost whispered
    (67.15, 73.0, 0.9),       # «Empiezas a hablar neerlandés…»
    (73.0, 75.9, 1.1),        # «Ese día por fin sientes…»
    (82.5, 91.3, -0.6),       # «Lecciones grabadas…», 1st take (B)
    (91.4, 95.12, -2.4),      # «Lecciones grabadas para que estudies…», 2nd take (A): louder than its second half
    (100.4, 102.905, -3.2),   # «Este año puede ser tuyo.», 1st take (A): she shouts it
    (102.905, 109.4, -1.8),   # CTA, 1st take (A)
    (109.4, 111.165, 1.4),    # «Este año puede ser tuyo.», 2nd take (B)
    (111.165, 118.2, -0.6),   # CTA, 2nd take (B)
]
BASE_GRADE = "eq=contrast=1.04:saturation=0.97:gamma=0.99"
LOOK = "eq=contrast=1.03:saturation=0.98,colorchannelmixer=rr=1.03:gg=0.985:bb=0.955"     # the shared finish: warmer than ads 5 and 6, for her beige room
# name: (file, from s, length s, crop w:h:x:y, output size, speed, per-clip fix to neutral). Speed: a number (30 fps sources);
# "1:1" = each source frame shown exactly once (24 → 30 fps runs 1.25×, 25 → 30 fps 1.2×: no repeated frames, so no judder);
# ("drop", [k…]) = a 30 fps file whose frames k repeat the one before: they are left out, the rest shown once each;
# ("cam", k) = a webcam that only gives about 10 new pictures a second: the repeats go and the motion between is interpolated; from frame k on;
# ("mci", f) = f × the original speed with motion-interpolated frames (minterpolate), for what must not run faster;
# ("mci", f, "door") = the same, worked out at the output size and without split blocks: at 4K the edge of the moving door came out notched.
P916 = "1080:1920"
STOCK = {
    "stock-boxes":     ("mixkit-31218", 0.0, 2.2, "1215:2160:1400:0", P916, "1:1", "eq=gamma=1.06:saturation=0.82"),
    # only the still embrace, slowed: a farewell (when he lifts his head it turns into a couple about to kiss)
    "stock-hug":       ("mixkit-42264", 0.0, 1.4, "1215:2160:1330:0", P916, ("mci", 0.7), "eq=gamma=1.06:saturation=0.76,colorchannelmixer=rr=1.03:gg=0.975:bb=1.04"),
    "stock-study":     ("mixkit-4531", 0.6, 2.4, "1215:2160:1700:0", P916, 1, "eq=gamma=1.42:contrast=0.98:saturation=0.90,colorchannelmixer=rr=1.07:gg=0.98:bb=1.0"),
    "stock-tired":     ("mixkit-4517", 1.3, 2.4, "1215:2160:640:0", P916, 1, "eq=gamma=1.28:saturation=0.86,colorchannelmixer=rr=1.13:gg=0.98:bb=0.97"),
    # in as the door is already opening, so her face is there almost from the cut
    "stock-door":      ("mixkit-12118", 0.84, 1.4, "1215:2160:1450:0", P916, ("mci", 0.85, "door"), "eq=gamma=1.14:saturation=1.12,curves=all='0/0 0.25/0.30 0.7/0.66 1/0.88',colorchannelmixer=rr=1.03:gg=0.975:bb=1.02"),
    "stock-neighbour": ("mixkit-12119", 0.6, 3.8, "1215:2160:1470:0", P916, "1:1", "eq=gamma=1.35:saturation=1.0,colorchannelmixer=rr=1.0:gg=0.995:bb=1.04"),
    "stock-life":      ("mixkit-12169", 0.4, 4.05, "1215:2160:1250:0", P916, "1:1", "eq=gamma=1.16:contrast=0.98:saturation=0.55,colorchannelmixer=rr=0.98:gg=1.0:bb=1.06"),
    # real teachers of the academy, from the recordings of their own lessons (../clases): webcam, so upscaled
    "stock-teacher-1": ("teacher-m5l5", 0.0, 3.9, "604:1074:676:0", P916, ("cam", 50), "eq=gamma=1.04:saturation=0.84,colorchannelmixer=rr=1.0:gg=0.98:bb=1.01,unsharp=5:5:0.5"),
    "stock-teacher-3": ("teacher-m6l4", 0.0, 2.5, "405:720:450:0", P916, 1, "eq=gamma=1.06:saturation=0.95,unsharp=7:7:0.6"),
}


def run(*a, **k):
    return subprocess.run(list(a), check=True, **k)


def halfway(src, k):
    """the frame halfway between frames k−1 and k+1 of src (dense optical flow, both ways, averaged) → BGR array."""
    import cv2, numpy as np
    raw = run("ffmpeg", "-v", "error", "-i", src, "-an", "-vf", f"select='eq(n\\,{k - 1})+eq(n\\,{k + 1})'", "-fps_mode", "passthrough",
              "-pix_fmt", "bgr24", "-f", "rawvideo", "-", capture_output=True).stdout
    a, b = np.frombuffer(raw, np.uint8).reshape(2, 1920, 1080, 3)
    f = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); ga, gb = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a, b))
    y, x = np.mgrid[0:1920, 0:1080].astype(np.float32)
    w = lambda im, fl: cv2.remap(im, x - fl[..., 0] / 2, y - fl[..., 1] / 2, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(w(a, f.calc(ga, gb, None)), 0.5, w(b, f.calc(gb, ga, None)), 0.5, 0)


def take(voice_only=False):
    """voice_only: the picture of the take.mp4 there is stays as it is (copied), only the sound is made again."""
    import cv2
    src, dst = os.path.join(RAW, "test2.mp4"), os.path.join(OUT, "take.mp4")
    gains = "".join(f",volume=volume={g}dB:enable='between(t,{a},{b - 0.0001:.4f})'" for a, b, g in GAINS)
    # afftdn delays the sound by 25 ms (measured): cut off right after it, so the voice stays on her lips
    pre = f"atrim=start={V_START},asetpts=PTS-STARTPTS,aresample=48000,highpass=f=80,afftdn=nr=8:nf=-46,atrim=start=0.025,asetpts=PTS-STARTPTS" + gains
    m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-vn", "-af", pre + ",loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    # a plain gain, never loudnorm's dynamic mode (it falls back to it by itself when a peak is in the way); the peaks that
    # would pass −1.5 dBTP are held by a limiter
    af = f"{pre},volume={-16 - float(j['input_i']):.2f}dB,alimiter=limit=0.84:attack=2:release=40:level=0:latency=1,aresample=48000"
    if voice_only:
        tmp = dst + ".tmp.mp4"
        run("ffmpeg", "-v", "error", "-y", "-i", dst, "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "256k",
            "-ar", "48000", "-movflags", "+faststart", tmp)
        os.replace(tmp, dst)
    else:
        with tempfile.TemporaryDirectory() as td:
            inp, fc, last = [], [f"[0:v]setpts=PTS-STARTPTS[b0]"], "b0"
            for n, k in enumerate(REPEATED):
                p = os.path.join(td, f"{k}.png"); cv2.imwrite(p, halfway(src, k)); inp += ["-i", p]
                fc.append(f"[{n + 1}:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[p{n}]")
                fc.append(f"[{last}][p{n}]overlay=eof_action=repeat:format=yuv420:enable='eq(n\\,{k})'[b{n + 1}]"); last = f"b{n + 1}"
            fc.append(f"[{last}]{BASE_GRADE},format=yuv420p[v]")
            run("ffmpeg", "-v", "error", "-y", "-i", src, *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "0:a", "-af", af,
                "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "15", "-r", "30", "-colorspace", "bt709", "-color_primaries", "bt709",
                "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", dst)
    if os.path.isdir(os.path.dirname(TWIN)):                       # one file for the two ads
        if os.path.exists(TWIN): os.remove(TWIN)
        os.link(dst, TWIN)
    print("  take.mp4", j["input_i"], "LUFS in", subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,start_time,duration",
                                                                 "-of", "csv=p=0", dst], capture_output=True, text=True).stdout.split())


def stock(todo):
    for name, (src, ss, dur, crop, size, speed, fix) in todo.items():
        if speed == "1:1":
            pre = f"setpts=N/(30*TB),format=gbrp,crop={crop}:exact=1"            # gbrp: a moving crop steps 1 px, not 2
        elif isinstance(speed, tuple) and speed[0] == "drop":
            pre = "select='not(" + "+".join(f"eq(n\\,{k})" for k in speed[1]) + f")',setpts=N/(30*TB),crop={crop}"
        elif isinstance(speed, tuple) and speed[0] == "cam":
            pre = (f"crop={crop},mpdecimate=hi=384:lo=192:frac=0.5,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
                   f"trim=start_frame={speed[1]},setpts=N/(30*TB)")
        elif isinstance(speed, tuple) and len(speed) == 3:
            pre = (f"setpts=(PTS-STARTPTS)/{speed[1]},crop={crop},scale={size}:flags=lanczos,"
                   "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:search_param=64:vsbmc=0")
        elif isinstance(speed, tuple):
            pre = f"setpts=(PTS-STARTPTS)/{speed[1]},crop={crop},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
        else:
            pre = f"setpts=(PTS-STARTPTS)/{speed},fps=30,crop={crop}"
        vf = f"{pre},scale={size}:flags=lanczos,{fix},{LOOK},format=yuv420p"
        run("ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", os.path.join(RAW, "stock", src + ".mp4"),
            "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "15", "-r", "30", "-colorspace", "bt709",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", os.path.join(OUT, name + ".mp4"))
        print("  " + name, src, media_len(os.path.join(OUT, name + ".mp4")))


def media_len(p):
    return subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip()


if __name__ == "__main__":
    import sys
    os.makedirs(OUT, exist_ok=True); only = sys.argv[1:]
    if not only or "take" in only: take()
    elif "voice" in only: take(voice_only=True)
    stock({k: v for k, v in STOCK.items() if not only or k in only})
