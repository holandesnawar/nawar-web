#!/usr/bin/env python3
"""The take and the stock clips → assets/video/ (both videos use the same files).

take.mp4 — .raw/test1.mp4 on a zero-based timeline: the source's video starts at 0.066 s and its audio at 0.000, so the
video's PTS are shifted by −0.066 and the first 0.066 s of audio are trimmed: both streams move together and the A/V
relation a player shows is kept exactly. Every time in .raw/takes.json (presentation timeline) is therefore
`t − 0.066` in take.mp4, and frame k is shown over [k/30, (k+1)/30). Voice: highpass 80 Hz, a light FFT denoise,
loudness −16 LUFS (two-pass loudnorm, linear). Picture: a touch of contrast, keyframe every 15 frames (fast seeks).

stock-*.mp4 — the Mixkit clips (free license) cut, cropped from 4K to 9:16 (crop=1215:2160:X:0), 1080×1920, 30 fps,
silent, with a light consistent grade (per-clip fixes in STOCK).
"""
import json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW, OUT = os.path.join(ROOT, ".raw"), os.path.join(ROOT, "assets", "video")
GAINS = "volume=volume=2dB:enable='between(t,107.2,110.87)'"   # take 2 of the punchline, softer than the rest (its edges are silent)
V_START = 0.066            # the source's video start_time (audio starts at 0)
BASE_GRADE = "eq=contrast=1.04:saturation=0.97:gamma=0.99"
# the meeting's glass wall: the handwriting above her hair goes out of focus, only there (y < 198, feathered)
GLASS = ("split[a][b];[b]crop=1080:220:0:0,gblur=sigma=12,format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':"
         "a='255*clip((198-Y)/30,0,1)'[c];[a][c]overlay=0:0")
# name: (mixkit id, from s, length s, crop x (1215:2160), a whole crop or None (native 9:16), extra grade). 24 and 25 fps sources (OneToOne) show each
# source frame once (1.25× / 1.2×): converting them with repeated frames made every clip stutter (review v4).
STOCK = {
    "stock-arrive":   ("4725", 4.7, 4.0, 1700, ""),                                          # new home: she smiles at the door
    "stock-family":   ("39767", 1.0, 5.0, None, "eq=brightness=0.06:gamma=1.22:saturation=1.08,colortemperature=temperature=5400"),
    "stock-workhard": ("1436", 5.0, 5.0, 1100, ""),                                          # bricklayer: face + hands on the bricks
    "stock-school":   ("8717", 1.0, 5.0, 1300, ""),                                          # mum + daughter, school bag
    "stock-meeting":  ("42666", 0.2, 3.7, "934:1660:90:500", "hqdn3d=1.5:4:3:6,format=gbrp12le,curves=all='0/0 0.12/0.13 0.3/0.38 0.5/0.62 0.75/0.86 1/1',"
                       "colortemperature=temperature=6000,colorbalance=gs=-0.02:gm=-0.02,format=yuv420p," + GLASS),
                                                                                             # meeting: she listens, says nothing (graded in 12 bits: dark source; the crop
                                                                                             # leaves the room's sign on the glass out)
    "stock-appt":     ("4804", 10.35, 1.65, 1570, "eq=saturation=0.92"),                     # an appointment: two people seated at a desk, talking
    "stock-life":     ("41875", 7.0, 4.4, 1620, "eq=saturation=0.94,colortemperature=temperature=7200,unsharp=5:5:0.6"),
                                                                                             # cycling under the trees (cooler, sharper)
}
ONE_TO_ONE = {"stock-arrive", "stock-family", "stock-workhard", "stock-school", "stock-meeting", "stock-life"}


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
    for name, (mid, ss, dur, cx, extra) in STOCK.items():
        crop = f"crop={cx if isinstance(cx, str) else f'1215:2160:{cx}:0'},scale=1080:1920:flags=lanczos," if cx is not None else "scale=1080:1920:flags=lanczos,"
        vf = crop + ("setpts=N/(30*TB)," if name in ONE_TO_ONE else "fps=30,") + BASE_GRADE + ("," + extra if extra else "") + ",format=yuv420p"
        run("ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", os.path.join(RAW, "stock", f"mixkit-{mid}.mp4"),
            "-vf", vf, "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-g", "15", "-r", "30", "-movflags", "+faststart",
            os.path.join(OUT, name + ".mp4"))
        print("  " + name, mid)


if __name__ == "__main__":
    import sys
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1:]
    if not only or "take" in only: take()
    if only: STOCK = {k: v for k, v in STOCK.items() if k in only}
    stock()
