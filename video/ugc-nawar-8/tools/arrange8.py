#!/usr/bin/env python3
"""New music for ugc-nawar-8 (58.533 s): three finished beds, each cut on its own bar lines from one Mixkit track
(Mixkit Stock Music Free License).

  python3 arrange8.py <source.mp3> <out.wav> <option 1|2|3> [LIFT=24.47] [TOTAL=58.533]

1  #1030 «I Believe in Us»    https://assets.mixkit.co/music/1030/1030.mp3   piano, then strings, bass and soft percussion
2  #1087 «A Special Feeling»  https://assets.mixkit.co/music/1087/1087.mp3   airy keys, then a light beat and a small lead
3  #692  «Pop 01»             https://assets.mixkit.co/music/692/692.mp3     acoustic guitar, then bass and drums

LIFT is the only number to move with the edit: the lift («Y un día te pasa algo pequeño…») falls exactly on it and all the
rest hangs from it in whole bars. Same shaping as tools/build_audio.py: EQ out of the way of her voice, the calm part at
CALM_LUFS, each louder part trimmed to its target over the calm one, short fades. Output: 48 kHz stereo float.
Joins: a crossfade of 24 ms that ends 2 ms before the bar line, so that the attack of the new bar is whole and the attack that
would have followed in the old one is never heard; its law follows the correlation of the two sides (equal power if they are
unrelated, equal gain if they are the same sound), so there is no dip or bump. Parts that follow on in the track are not cut.
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf

SR, CALM_LUFS = 48000, -41.0
EQ = "highpass=f=110,lowshelf=f=180:g=-4,equalizer=f=2500:t=q:w=0.9:g=-3"
FADE_IN, XF, GUARD = 0.3, 0.024, 0.002

# d0: a downbeat of the track (s); bar: its length; speed: varispeed of the whole track (1 = untouched);
# parts: stretches in bars counted from d0, the first one is started where the lift needs it (its start here is the earliest
# allowed); lift: index of the part that starts on LIFT; over: (part it starts with, bar, seconds, dB), a hit left to ring over
# a join; target: LU over the calm part, per part from the lift on (a part already below its target is left alone; None:
# the last chord keeps the gain of the bars it closes);
# out: fade-out (s).
OPTIONS = {
    "1": dict(track="Mixkit #1030 «I Believe in Us» (Michael Ramir C.)", d0=56.471, bar=240 / 85, speed=1.0,
              parts=[(-20, -4), (0, 8), (11, 12), (12, 14), (31, 33)], lift=1, over=[], target=[1.2, 1.2, 1.5, None], out=1.4),
    "2": dict(track="Mixkit #1087 «A Special Feeling» (Michael Ramir C.)", d0=28.796, bar=2.4, speed=1.03,
              parts=[(-12, 0), (0, 4), (8, 11), (-4, 0), (20, 21), (26, 28), (-8, -7)], lift=1,
              over=[(3, 28, 1.5, -3.0), (6, 28, 1.4, -5.0)], target=[1.2, 1.3, 0.3, 1.5, 1.5, 0.0], out=1.3),
    "3": dict(track="Mixkit #692 «Pop 01» (Grigoriy Nuzhny)", d0=20.0, bar=2.0, speed=1.0027,
              parts=[(-8.4, 0), (36, 40), (40, 48), (32, 35), (38, 40), (56, 58), (63, 66)], lift=2, over=[],
              target=[1.2, 0.3, 0.3, 1.5, None], out=1.2),
}


def decode(src, speed):
    af = [] if speed == 1 else ["-af", f"aresample={SR}:resampler=soxr,asetrate={SR * speed:.3f},aresample={SR}:resampler=soxr"]
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", src, *af, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    if r.returncode and af:                                 # an ffmpeg without soxr
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-af", f"aresample={SR},asetrate={SR * speed:.3f},aresample={SR}:filter_size=64:phase_shift=12:cutoff=0.97",
                            "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(np.float64)


def lufs(y):
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        sf.write(t.name, y.astype(np.float32), SR, subtype="FLOAT")
        e = subprocess.run(["ffmpeg", "-nostats", "-i", t.name, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])


def arrange(x, o, lift, total):
    """The cut track before EQ and gain → samples, start of each part in the ad (s), its (from, to) in the untouched track."""
    bar, d0 = o["bar"] / o["speed"], o["d0"] / o["speed"]; at = lambda b: d0 + b * bar
    parts = [[at(a), at(z)] for a, z in o["parts"]]
    parts[0][0] = parts[0][1] - (lift - sum(z - a for a, z in parts[1:o["lift"]]))
    assert parts[0][0] >= at(o["parts"][0][0]) - 1e-6, "LIFT too late for this arrangement: add a bar before it"
    n = int(round(total * SR)); y = np.zeros((n + SR, 2)); f, g = int(XF * SR), int(GUARD * SR); t, starts = 0.0, []
    up = np.sin(np.linspace(0, np.pi / 2, f))[:, None]; dn = up[::-1]; law = []
    for (_, z), (a, _) in zip(parts, parts[1:]):
        u, v = (x[int(round(q * SR)) - g - f:int(round(q * SR)) - g].mean(1) for q in (z, a))
        rho = 0.0 if len(u) != len(v) else float(np.clip(np.corrcoef(u, v)[0, 1], 0, 1)); law.append(1 / np.sqrt(1 + 2 * rho * up * dn))
    for i, (a, z) in enumerate(parts):
        starts.append(t); pre = f + g if i else 0; s, p = int(round(a * SR)) - pre, int(round(t * SR)) - pre
        last = i == len(parts) - 1; m = (len(y) - p) if last else int(round((t + z - a) * SR)) - g - p
        c = x[max(s, 0):s + m].copy(); c = np.pad(c, ((max(-s, 0), 0), (0, 0)))[:m]
        if i: c[:f] *= up * law[i - 1]
        if not last: c[-f:] *= dn * law[i]
        y[p:p + len(c)] += c; t += z - a
    for i, b, sec, db in o["over"]:
        s, p, m = int(round(at(b) * SR)) - g, int(round(starts[i] * SR)) - g, int(sec * SR); c = x[s:s + m] * 10 ** (db / 20)
        c = c * (np.cos(np.linspace(0, np.pi / 2, len(c))) ** 2)[:, None]; c[:g] *= np.linspace(0, 1, g)[:, None]; y[p:p + len(c)] += c
    return y[:n], starts, [(round(a * o["speed"], 3), round(z * o["speed"], 3)) for a, z in parts]


def main():
    src, out, opt = sys.argv[1:4]; lift = float(sys.argv[4]) if len(sys.argv) > 4 else 24.47; total = float(sys.argv[5]) if len(sys.argv) > 5 else 58.533
    o = OPTIONS[opt]; y, starts, cuts = arrange(decode(src, o["speed"]), o, lift, total); n = len(y)
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", EQ, "-f", "f32le", "-"],
                                     input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)[:n]
    t = np.arange(n) / SR; cut = lambda a, z: y[int(a * SR):int(z * SR)]
    calm = lufs(cut(1.0, lift - 0.5)); g_db = np.full(n, CALM_LUFS - calm); prev, trims = 0.0, []
    for k, i in enumerate(range(o["lift"], len(starts))):
        a, z = starts[i], (starts[i + 1] if i + 1 < len(starts) else total); tg = o["target"][k]; trim = prev if tg is None else min(0.0, calm + tg - lufs(cut(a, z - 0.05)))
        g_db += np.interp(t, [a - 0.012, a - 0.002], [0, trim - prev]); prev = trim; trims.append((round(a, 3), round(trim, 1)))
    g = 10 ** (g_db / 20) * np.clip(t / FADE_IN, 0, 1) ** 2
    g *= np.where(t > total - o["out"], np.cos(np.clip((t - (total - o["out"])) / o["out"], 0, 1) * np.pi / 2) ** 2, 1.0)
    y = y * g[:, None]; sf.write(out, y.astype(np.float32), SR, subtype="FLOAT")
    lv = {f"{a:.2f}": round(lufs(y[int(a * SR):int(z * SR)]), 1) for a, z in [(1.0, lift - 0.5)] + list(zip(starts[o["lift"]:], starts[o["lift"] + 1:]))}
    print(json.dumps(dict(track=o["track"], speed=o["speed"], calm_measured=round(calm, 1), parts=[dict(ad=round(s, 3), track=c) for s, c in zip(starts, cuts)],
                          trims=trims, lufs_by_part=lv, peak_db=round(20 * np.log10(abs(y).max()), 1)), ensure_ascii=False))


if __name__ == "__main__":
    main()
