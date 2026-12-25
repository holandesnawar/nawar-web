#!/usr/bin/env python3
"""Music bed for the current variant of UGC ad #5 (edit.json) → assets/audio/music-bed-v<N>.wav + audio.json.

Track: «Dreaming of You» (Michael Ramir C., Mixkit Stock Music Free License, #952): soft solo piano, no drums, no vocals.
Its calm section re-enters at 61.6 s after a near-silent breath, and a gentle lift starts at 100.6 s; started at 62.0 s
(already playing, so the hook has music under it) the lift lands at ad ≈ 38.6 s, around «La vida que viniste a buscar…» (the ending of both videos). Shaping:
less low end and a dip at 2.5 kHz to stay out of her voice; the calm part at CALM_LUFS (the take is at −16 LUFS, so
≈23 LU under her), the lift trimmed to a slight +2.5 LU; a 0.4 s fade in and a fade out over the last FADE_OUT s.
"""
import json, os, re, subprocess
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUSIC = os.path.join(ROOT, ".raw", "music", "mixkit-952-dreaming-of-you.mp3")
OFFSET, LIFT_AT = 62.0, 100.6          # track seconds (62.0: the piano is already playing under the hook)
EQ = "highpass=f=110,lowshelf=f=180:g=-4,equalizer=f=2500:t=q:w=0.9:g=-3"
CALM_LUFS, LIFT_TRIM_DB = -39.0, -1.5
FADE_IN, FADE_OUT = 0.4, 1.6
SR = 48000


def lufs(path, ss, t):
    out = subprocess.run(["ffmpeg", "-nostats", "-ss", f"{ss:.3f}", "-t", f"{t:.3f}", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])


def main():
    ed = json.load(open(os.path.join(ROOT, "edit.json"))); total, v = ed["total"], ed["variant"]
    tmp = os.path.join(ROOT, ".raw", "music-eq.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(OFFSET), "-t", f"{total + 1:.3f}", "-i", MUSIC, "-af", EQ,
                    "-ar", str(SR), "-ac", "2", tmp], check=True)
    y, sr = sf.read(tmp, dtype="float32")
    lift = LIFT_AT - OFFSET
    calm = lufs(tmp, 2.0, min(30.0, lift - 4.0))
    n = int(round(total * sr)); y = y[:n]; y = np.pad(y, ((0, n - len(y)), (0, 0)))
    t = np.arange(n) / sr
    g_db = (CALM_LUFS - calm) + np.interp(t, [0, lift - 0.5, lift + 3.0, total], [0, 0, LIFT_TRIM_DB, LIFT_TRIM_DB])
    g = 10 ** (g_db / 20)
    g *= np.clip(t / FADE_IN, 0, 1) ** 2
    g *= np.where(t > total - FADE_OUT, np.cos(np.clip((t - (total - FADE_OUT)) / FADE_OUT, 0, 1) * np.pi / 2) ** 2, 1.0)
    out = os.path.join(ROOT, "assets", "audio", f"music-bed-v{v}.wav")
    sf.write(out, (y * g[:, None]).astype(np.float32), sr)
    os.remove(tmp)
    info = {"variant": v, "track": "Mixkit #952 «Dreaming of You»", "offset": OFFSET, "lift_in_ad": round(lift, 2),
            "calm_lufs": CALM_LUFS, "total": total}
    json.dump(info, open(os.path.join(ROOT, f"audio-v{v}.json"), "w"), indent=1)
    print(f"bed v{v}: {total}s from track {OFFSET}s; calm measured {calm:.1f} → {CALM_LUFS} LUFS; lift at ad {lift:.1f}s; → {out}")


if __name__ == "__main__":
    main()
