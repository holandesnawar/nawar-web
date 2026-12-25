#!/usr/bin/env python3
"""Arrange Mixkit #834 «It's Love» (110 BPM, A major, I-V-vi-IV, 2 bars per chord) for this ad.

One bar-aligned loop of the light-beat section puts the track's own lift (bass + kick) at LIFT_AD, and the track's own
final chord is brought forward so it rings out at the end. usage: tools/arrange_834.py [LIFT_AD] [TOTAL]
"""
import os, subprocess, sys
import numpy as np, scipy.signal as ss, soundfile as sf
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".raw", "music"); SR = 48000
LIFT_AD = float(sys.argv[1]) if len(sys.argv) > 1 else 39.7
TOTAL = float(sys.argv[2]) if len(sys.argv) > 2 else 50.9
LOOP = round(32 * 60 / 110 * SR)                       # 8 bars
BEAT_IN, LIFT, FINAL = 21.835, 39.290, 91.654           # track seconds: light beat in, bass + kick in, last chord
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(D, "mixkit-834-its-love.mp3"), "-ac", "2", "-ar", str(SR),
                                  "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
lp = ss.butter(4, 2500, "lp", fs=SR, output="sos"); lo = ss.sosfiltfilt(lp, x, axis=0); hi = x - lo


def join(a, b, at, src, fade, hold=0.0):
    """a up to sample `at`, then b from sample `src`; equal-power crossfade of `fade` s starting `hold` s after the seam."""
    n = int(fade * SR); h = int(hold * SR); t = np.linspace(0, np.pi / 2, n)[:, None]
    m = np.concatenate([a[:at + h], a[at + h:at + h + n] * np.cos(t) + b[src + h:src + h + n] * np.sin(t), b[src + h + n:]])
    return m


s = lambda t: int(round(t * SR)); pre = s(0.012)        # seams 12 ms before the downbeat
out = []
for band, fade in ((lo, 0.008), (hi, 0.6)):             # the noise riser is only in the highs: let it decay over the loop
    y = join(band, band, s(LIFT) - pre, s(LIFT) - LOOP - pre, fade)
    lift = s(LIFT) + LOOP
    end_ad = round((TOTAL - LIFT_AD) / (4 * 60 / 110 * 2) - 0.45) * (8 * 60 / 110)   # whole 2-bar chords before the final one
    y = join(y, band, lift + s(end_ad) - pre, s(FINAL) - pre, 0.008 if band is lo else 0.03)
    out.append(y)
y = sum(o[:min(map(len, out))] for o in out)
t0 = s(LIFT) + LOOP - s(LIFT_AD); y = y[t0:t0 + s(TOTAL)]
f = os.path.join(D, "mixkit-834-its-love-arranged.wav"); sf.write(f, y.astype(np.float32), SR, subtype="PCM_24")
print(f"{f}: {len(y)/SR:.2f}s; track start {t0/SR - LOOP/SR + LOOP/SR:.2f}s; beat in at {BEAT_IN - t0/SR:.2f}s; loop at {LIFT - t0/SR:.2f}s; lift {LIFT_AD}s; final chord {LIFT_AD+end_ad:.2f}s")
