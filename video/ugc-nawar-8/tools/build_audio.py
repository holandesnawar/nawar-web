#!/usr/bin/env python3
"""Music bed of UGC ad #8 (edit.json) → assets/audio/music-bed.wav + audio.json.

Track: Mixkit Stock Music Free License; not one of ugc-nawar-5, -6 or -7. A soft guitar; its sections: 0 s guitar alone, 24 s
the bass, 48 s a soft beat. DELAY: the track's first note sounds this long after the ad's first frame, so that the bass comes
in on the cut to «Y un día…» (24.47) and the beat 2 s before «Este año puede ser tuyo». Shaping: less low end and a dip at
2.5 kHz to stay out of her voice; the calm part at CALM_LUFS (the take is at −16 LUFS, so 23 LU under her: the client's
level); each louder section trimmed (TRIMS) so that it never comes near the voice; short fades.
"""
import json, os, re, subprocess
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACK, FILE = "Mixkit #351 «Slow Pop» (Arulo)", "mixkit-351-slow-pop.mp3"      # in .raw/music/
DELAY = 0.47                           # ad second of the track's start
TRIMS = [(24.0, -1.0), (48.0, -2.3)]   # (track second where a louder section starts, gain from there on)
EQ = "highpass=f=110,lowshelf=f=180:g=-4,equalizer=f=2500:t=q:w=0.9:g=-3"
CALM_LUFS = -39.0
FADE_IN, FADE_OUT = 0.3, 1.2
SR = 48000


def lufs(path, ss, t):
    out = subprocess.run(["ffmpeg", "-nostats", "-ss", f"{ss:.3f}", "-t", f"{t:.3f}", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])


def main():
    ed = json.load(open(os.path.join(ROOT, "edit.json"))); total = ed["total"]
    tmp = os.path.join(ROOT, ".raw", "music-eq.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", f"{total + 1:.3f}", "-i", os.path.join(ROOT, ".raw", "music", FILE),
                    "-af", EQ, "-ar", str(SR), "-ac", "2", tmp], check=True)
    y, sr = sf.read(tmp, dtype="float32")
    y = np.concatenate([np.zeros((int(round(DELAY * sr)), 2), np.float32), y])
    calm = lufs(tmp, 2.0, TRIMS[0][0] - 3.0)
    n = int(round(total * sr)); y = y[:n]; y = np.pad(y, ((0, n - len(y)), (0, 0))); t = np.arange(n) / sr
    g_db = np.full(n, CALM_LUFS - calm); last = 0.0
    for at, db in TRIMS:
        g_db += np.interp(t, [at + DELAY - 0.5, at + DELAY + 1.0], [0, db - last]); last = db
    g = 10 ** (g_db / 20)
    g *= np.clip((t - DELAY) / FADE_IN, 0, 1) ** 2
    g *= np.where(t > total - FADE_OUT, np.cos(np.clip((t - (total - FADE_OUT)) / FADE_OUT, 0, 1) * np.pi / 2) ** 2, 1.0)
    out = os.path.join(ROOT, "assets", "audio", "music-bed.wav"); os.makedirs(os.path.dirname(out), exist_ok=True)
    sf.write(out, (y * g[:, None]).astype(np.float32), sr); os.remove(tmp)
    secs = [(0.0, "calm")] + [(round(at + DELAY, 2), f"trim {db} dB") for at, db in TRIMS]
    levels = {f"{a:.2f}": round(lufs(out, a + 1.5, b - a - 2.5), 1) for (a, _), b in zip(secs, [x[0] for x in secs[1:]] + [total - FADE_OUT + 1])}
    json.dump({"track": TRACK, "delay": DELAY, "sections_in_ad": [x[0] for x in secs], "lufs_by_section": levels, "calm_lufs": CALM_LUFS, "total": total},
              open(os.path.join(ROOT, "audio.json"), "w"), ensure_ascii=False, indent=1)
    print(f"bed: {total}s, {TRACK}; calm measured {calm:.1f} → {CALM_LUFS} LUFS; sections in the ad {levels}")


if __name__ == "__main__":
    main()
