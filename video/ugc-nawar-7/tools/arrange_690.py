#!/usr/bin/env python3
"""Mixkit #690 (107.67 bpm, bar = 2.2291 s, downbeat of the lift at 20.00 s) cut on bar lines for ad 7.
Times in the ad: calm guitar from frame 0 → bass and drums come in at 23.667 («Y un día…») → bass drops out at 41.50
(«Lecciones grabadas…») → everything back at 50.42 («Este año puede ser tuyo»). LIFT is the only number to move with the edit.
  python3 arrange_690.py mixkit-690-hollidays.mp3 mixkit-690-arranged.wav [LIFT] [TOTAL]"""
import subprocess, sys, wave, numpy as np
SR, BAR, D = 48000, 60 / 107.666 * 4, 20.0
src, out = sys.argv[1:3]; LIFT = float(sys.argv[3]) if len(sys.argv) > 3 else 23.667; TOTAL = float(sys.argv[4]) if len(sys.argv) > 4 else 60.0
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
b = lambda k: D + k * BAR                                   # bar k, counted from the lift
S = b(-4) - (LIFT - 8 * BAR)                                # where the first (partial) phrase starts so that the lift falls on LIFT
parts = [(S, b(-4)), (b(-8), b(8)), (b(20), b(24)), (b(24), b(24) + TOTAL - LIFT - 12 * BAR)]
assert S >= b(-8), "LIFT too late: repeat one more phrase"
F = int(0.024 * SR); y = np.zeros((int(TOTAL * SR) + 2 * F, 2)); t = 0.0; r = np.sin(np.linspace(0, np.pi / 2, F))[:, None]
for i, (a, z) in enumerate(parts):                          # equal-power joins of 24 ms, centred on the bar line
    s, e = int(a * SR) - F // 2, int(z * SR) + F // 2; c = x[max(s, 0):e].astype(np.float64).copy()
    if i: c[:F] *= r
    if i < len(parts) - 1: c[-F:] *= r[::-1]
    p = int(t * SR) - F // 2; q = max(p, 0); c = c[q - p:]; n = min(len(c), len(y) - q); y[q:q + n] += c[:n]; t += z - a; print(f"{t - (z - a):6.2f}–{t:6.2f} s  ←  {a:6.2f}–{z:6.2f}")
k = int(0.35 * SR); y[:k] *= np.linspace(0, 1, k)[:, None] ** 0.7
y = y[:int(TOTAL * SR)]; pk = abs(y).max(); y *= min(1, 0.89 / pk)
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
