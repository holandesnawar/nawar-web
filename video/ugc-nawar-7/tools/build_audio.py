#!/usr/bin/env python3
"""Music bed of UGC ad #7 (edit.json) → assets/audio/music-bed.wav + audio.json.

Track: «Hollidays» (Grigoriy Nuzhny, Mixkit Stock Music Free License, #690): clean electric guitar, light indie-pop drums,
107.67 BPM, no vocals. tools/arrange_690.py cuts it on its bar lines to this ad: guitar alone from frame 0; bass and drums
exactly on «Y un día te pasa algo pequeño…» (the shot `dia`); the bass rests on «Lecciones grabadas…»; everything back on
«Este año puede ser tuyo» (8 and 12 bars after the lift). Shaping: less low end and a dip at 2.5 kHz to stay out of her voice;
the calm part at CALM_LUFS (the take is at −16 LUFS, so 23 LU under her: the client's level), the lift trimmed; short fades.
"""
import json, os, re, subprocess
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACK, SRC = "Mixkit #690 «Hollidays»", "mixkit-690-hollidays.mp3"      # in .raw/music/
EQ = "highpass=f=110,lowshelf=f=180:g=-4,equalizer=f=2500:t=q:w=0.9:g=-3"
CALM_LUFS, LIFT_TRIM_DB = -39.0, -3.5
FADE_IN, FADE_OUT = 0.3, 1.2
SR = 48000


def lufs(path, ss, t):
    out = subprocess.run(["ffmpeg", "-nostats", "-ss", f"{ss:.3f}", "-t", f"{t:.3f}", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])


def main():
    ed = json.load(open(os.path.join(ROOT, "edit.json"))); total = ed["total"]
    lift = next(x["start"] for x in ed["shots"] if x["id"] == "dia")
    music = os.path.join(ROOT, ".raw", "music"); arr, tmp = os.path.join(music, "mixkit-690-arranged.wav"), os.path.join(ROOT, ".raw", "music-eq.wav")
    subprocess.run(["python3", os.path.join(ROOT, "tools", "arrange_690.py"), os.path.join(music, SRC), arr, str(lift), f"{total + 1:.2f}"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", arr, "-af", EQ, "-ar", str(SR), "-ac", "2", tmp], check=True)
    y, sr = sf.read(tmp, dtype="float32")
    calm = lufs(tmp, 2.0, lift - 4.0)
    n = int(round(total * sr)); y = y[:n]; y = np.pad(y, ((0, n - len(y)), (0, 0))); t = np.arange(n) / sr
    g_db = (CALM_LUFS - calm) + np.interp(t, [0, lift - 0.02, lift], [0, 0, LIFT_TRIM_DB])
    g = 10 ** (g_db / 20)
    g *= np.clip(t / FADE_IN, 0, 1) ** 2
    g *= np.where(t > total - FADE_OUT, np.cos(np.clip((t - (total - FADE_OUT)) / FADE_OUT, 0, 1) * np.pi / 2) ** 2, 1.0)
    out = os.path.join(ROOT, "assets", "audio", "music-bed.wav"); os.makedirs(os.path.dirname(out), exist_ok=True)
    sf.write(out, (y * g[:, None]).astype(np.float32), sr); os.remove(tmp)
    json.dump({"track": TRACK, "lift_in_ad": round(lift, 2), "calm_lufs": CALM_LUFS, "total": total},
              open(os.path.join(ROOT, "audio.json"), "w"), ensure_ascii=False, indent=1)
    print(f"bed: {total}s; calm measured {calm:.1f} → {CALM_LUFS} LUFS; lift at {lift:.2f}s; → {out}")


if __name__ == "__main__":
    main()
