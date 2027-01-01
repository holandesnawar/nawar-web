#!/usr/bin/env python3
"""Conceal digital dropouts (runs of exact-zero samples, 20–200 ms, inside speech) in a raw's audio.
  python3 -I tools/fix_dropouts.py IN.(mp4|mov|wav) OUT.wav [--min-ms 20] [--max-ms 250]
Each gap is filled like packet-loss concealment: the voice before it is continued periodically (pitch period from
the autocorrelation of the last 40 ms), the voice after it is continued backwards the same way, and the two are
cross-faded across the gap. Same length, so lip sync and the edit plan's times do not move. Prints each repair.
Found on M5 L3 (40 gaps in speech) and M5 L5 (4)."""
import subprocess, sys
import numpy as np

SR = 48000


def arg(n, d):
    a = sys.argv
    return float(a[a.index(n) + 1]) if n in a else d


def period(x):
    """pitch period (samples) of a mono snippet, 2.5–12.5 ms; the whole snippet if unvoiced"""
    x = x - x.mean()
    lo, hi = int(0.0025 * SR), int(0.0125 * SR)
    if len(x) < 2 * hi or not np.any(x):
        return len(x) // 2 or 1
    c = np.correlate(x, x, "full")[len(x) - 1:]
    p = lo + int(np.argmax(c[lo:hi]))
    return p if c[p] > 0.3 * c[0] else hi


def extend(src, n, P):
    """n samples continuing src periodically with period P (src = the P samples to repeat, in time order)"""
    reps = int(np.ceil(n / P)) + 1
    return np.tile(src[-P:], (reps, 1))[:n]


def main():
    src, out = sys.argv[1], sys.argv[2]
    mn, mx = arg("--min-ms", 20) / 1000, arg("--max-ms", 250) / 1000
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-vn", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float64)
    z = np.all(a == 0, axis=1).astype(np.int8)
    d = np.diff(np.concatenate(([0], z, [0])))
    starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
    n_fix = 0
    for s, e in zip(starts, ends):
        L = e - s
        if not (mn * SR <= L <= mx * SR) or s < 0.05 * SR or e > len(a) - 0.05 * SR:
            continue
        if np.sqrt((np.concatenate((a[s - int(0.04 * SR):s], a[e:e + int(0.04 * SR)])) ** 2).mean()) < 100:
            continue                                     # a gap in silence: leave it
        # the codec fades the voice out before the gap and in after it: widen the repair over those ramps
        rms = lambda x: np.sqrt((x ** 2).mean()) if len(x) else 0.0
        win, step = int(0.002 * SR), int(0.001 * SR)
        ref_b, ref_a = rms(a[s - int(0.07 * SR):s - int(0.03 * SR)]), rms(a[e + int(0.03 * SR):e + int(0.07 * SR)])
        while s > e - L - int(0.03 * SR) and rms(a[s - win:s]) < 0.3 * ref_b:
            s -= step
        while e < s + L + int(0.06 * SR) and rms(a[e:e + win]) < 0.3 * ref_a:
            e += step
        L = e - s
        before, after = a[s - int(0.04 * SR):s], a[e:e + int(0.04 * SR)]
        Pb = period(before.mean(1))
        Pa = period(after[::-1].mean(1))
        left = extend(before, L, Pb)
        right = extend(after[::-1], L, Pa)[::-1]
        w = np.linspace(0, 1, L)[:, None]
        a[s:e] = (1 - w) * left + w * right
        n_fix += 1
        print(f"  {s / SR:8.2f} s  {L / SR * 1000:4.0f} ms  periods {Pb / SR * 1000:.1f}/{Pa / SR * 1000:.1f} ms", file=sys.stderr)
    pcm = np.clip(np.round(a), -32768, 32767).astype(np.int16).tobytes()
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", out],
                   input=pcm, check=True)
    print(f"{n_fix} gaps repaired → {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
