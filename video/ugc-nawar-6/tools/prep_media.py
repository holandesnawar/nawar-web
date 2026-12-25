#!/usr/bin/env python3
"""The take and the stock clips → assets/video/.

take.mp4 — .raw/test1.mp4 (the same recording as ugc-nawar-5) on a zero-based timeline: the source's video starts at
0.066 s and its audio at 0.000, so the video's PTS are shifted by −0.066 and the first 0.066 s of audio are trimmed: the
A/V relation a player shows is kept exactly. Every time in tools/align/takes.json (presentation timeline) is therefore
`t − 0.066` in take.mp4, and frame k is shown over [k/30, (k+1)/30). Voice: highpass 80 Hz, a light FFT denoise,
loudness −16 LUFS (two-pass loudnorm, linear). Picture: a touch of contrast, keyframe every 15 frames (fast seeks).

stock-*.mp4 — the Mixkit clips (free license) cropped from 4K, 30 fps, silent, all with one natural grade: a per-clip fix
to neutral (cast, gamma, saturation), then the same soft finish (LOOK) on every one.
"""
import json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW, OUT = os.path.join(ROOT, ".raw"), os.path.join(ROOT, "assets", "video")
GAINS = "volume=volume=2dB:enable='between(t,107.2,110.87)'"   # take 2 of the punchline, softer than the rest (its edges are silent)
V_START = 0.066            # the source's video start_time (audio starts at 0)
BASE_GRADE = "eq=contrast=1.04:saturation=0.97:gamma=0.99"
LOOK = "eq=contrast=1.02:saturation=0.96,colorbalance=bs=0.015:bh=0.012:rh=-0.008"     # the shared finish: clean, a hair cool
# name: (file, from s, length s, crop w:h:x:y, output size, speed, per-clip fix to neutral). Speed: a number (30 fps sources);
# "1:1" = each source frame shown exactly once (24 → 30 fps runs 1.25×, 25 → 30 fps 1.2×: no repeated frames, so no judder);
# ("mci", f) = f × the original speed with motion-interpolated frames (minterpolate), for what must not run faster.
P916, P98 = "1080:1920", "1080:960"
STOCK = {
    "stock-plane":   ("4368",  0.0, 4.0, "608:1080:0:0",      P916, "1:1", "eq=gamma=1.08:saturation=0.80,colorbalance=rm=0.02:bm=-0.02,unsharp=5:5:0.4"),
    "stock-kitchen": ("50036", 0.4, 2.5, "1215:2160:1092:0",  P916, "1:1", "eq=gamma=1.16:saturation=1.04,colorbalance=rm=-0.02:bm=0.02"),
    "stock-boxes":   ("42128", 0.0, 3.0, "1215:2160:2490:0",  P916, "1:1", "eq=gamma=1.04:saturation=0.98"),
    "stock-window":  ("4511",  0.2, 2.0, "1215:2160:690:0",   P916, 1, "eq=gamma=1.16:saturation=1.04,colorbalance=rm=0.03:gm=-0.01"),
    "stock-school":  ("4788",  0.4, 4.5, "2430:2160:780:0",   P98,  1, "eq=gamma=1.04:saturation=0.95"),        # split screen, top
    # she keeps quiet: only source frames 9–39, her hand over her mouth (before and after them she talks), at 0.6×
    "stock-quiet":   ("4794a", 0.36, 1.24, "900:1600:1808:0", P916, ("mci", 0.6), "eq=gamma=1.06:saturation=0.94"),
    "stock-phone":   ("305",   0.3, 2.5, "1215:2160:1950:0",  P916, "1:1", "eq=gamma=1.42:contrast=0.95:saturation=0.80,colorbalance=rm=0.01:bm=0.01"),
    "stock-heard":   ("4794b", 1.0, 2.6, "900:1600:1820:0",  P916, "1:1", "eq=gamma=1.06:saturation=0.94"),        # …and is heard
    "stock-life":    ("13763", 0.4, 3.0, "1215:2160:2160:0",  P916, ("mci", 1), "eq=gamma=1.05:saturation=0.96"),
}


def run(*a, **k):
    return subprocess.run(list(a), check=True, **k)


def take():
    src, dst = os.path.join(RAW, "test1.mp4"), os.path.join(OUT, "take.mp4")
    pre = f"atrim=start={V_START},asetpts=PTS-STARTPTS,highpass=f=80,afftdn=nr=8:nf=-46"
    m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-vn", "-af", pre + ",loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}")
    run("ffmpeg", "-v", "error", "-y", "-i", src,
        "-vf", f"setpts=PTS-STARTPTS,{BASE_GRADE},format=yuv420p", "-af", pre + "," + ln + ",aresample=48000," + GAINS,
        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-g", "15", "-r", "30", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
        "-movflags", "+faststart", dst)
    print("  take.mp4", subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,start_time,duration", "-of", "csv=p=0", dst],
                                       capture_output=True, text=True).stdout.split())


def stock():
    for name, (src, ss, dur, crop, size, speed, fix) in STOCK.items():
        if speed == "1:1":
            pre = f"setpts=N/(30*TB),crop={crop}"
        elif isinstance(speed, tuple):
            pre = f"setpts=(PTS-STARTPTS)/{speed[1]},crop={crop},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
        else:
            pre = f"setpts=(PTS-STARTPTS)/{speed},fps=30,crop={crop}"
        vf = f"{pre},scale={size}:flags=lanczos,{fix},{LOOK},format=yuv420p"
        run("ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", os.path.join(RAW, "stock", f"mixkit-{src}.mp4"),
            "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "15", "-r", "30", "-colorspace", "bt709",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", os.path.join(OUT, name + ".mp4"))
        print("  " + name, src, media_len(os.path.join(OUT, name + ".mp4")))


def media_len(p):
    return subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip()


def sfx():
    """the chat sounds (Mixkit Sound Effects Free License, .raw/sfx/) → assets/sfx/, trimmed and softened."""
    S = os.path.join(RAW, "sfx"); D = os.path.join(ROOT, "assets", "sfx")
    for src, ss, t, af, dst in [("mixkit-1396-soft-typing-phone", 5.0, 1.6, "lowpass=f=6000,afade=t=out:st=1.5:d=0.1", "typing"),
                                ("mixkit-2539-backspace-delete", 0.26, 1.3, "lowpass=f=5000,afade=t=out:st=1.2:d=0.1", "backspace"),
                                ("mixkit-1120-soft-tick", 0.085, 0.15, "anull", "tick"),
                                ("mixkit-2925-bubble-send", 0.04, 0.4, "lowpass=f=7000,afade=t=out:st=0.3:d=0.1", "send")]:
        run("ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(t), "-i", os.path.join(S, src + ".mp3"), "-map", "0:a", "-map_metadata", "-1",
            "-af", af + ",loudnorm=I=-20:TP=-3,aresample=48000", "-ac", "2", "-ar", "48000", "-c:a", "libmp3lame", "-q:a", "2", os.path.join(D, dst + ".mp3"))


if __name__ == "__main__":
    import sys
    os.makedirs(OUT, exist_ok=True); only = sys.argv[1:]
    if not only or "take" in only: take()
    if not only or "sfx" in only: sfx()
    if only: STOCK = {k: v for k, v in STOCK.items() if k in only}
    stock()
