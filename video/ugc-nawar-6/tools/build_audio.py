#!/usr/bin/env python3
"""Music bed of UGC ad #6 (edit.json) → assets/audio/music-bed.wav + audio.json.

Track: «It's Love» (Michael Ramir C., Mixkit Stock Music Free License, #834): airy synth chords in A major with a light
electronic beat, 110 BPM, no vocals. tools/arrange_834.py arranges it to the ad: a soft first chord under the hook, the
light beat from ~4.8 s (just after the hook), bass and kick exactly on «La vida que viniste a buscar existe» (ED["ending"]),
and the track's own last chord ringing out under the end. Shaping: less low end and a dip at 2.5 kHz to stay out of her voice;
the body at CALM_LUFS (the take is at −16 LUFS), the lift trimmed; short fade in, fade out over the last FADE_OUT s.
"""
import json, os, re, subprocess
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUSIC = os.path.join(ROOT, ".raw", "music", "mixkit-834-its-love-arranged.wav")
EQ = "highpass=f=110,lowshelf=f=180:g=-4,equalizer=f=2500:t=q:w=0.9:g=-3"
CALM_LUFS, LIFT_TRIM_DB = -39.0, -1.0
FADE_IN, FADE_OUT = 0.2, 0.8
SR = 48000


def lufs(path, ss, t):
    out = subprocess.run(["ffmpeg", "-nostats", "-ss", f"{ss:.3f}", "-t", f"{t:.3f}", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])


def main():
    ed = json.load(open(os.path.join(ROOT, "edit.json"))); total, lift = ed["total"], round(ed["ending"] + 0.03, 2)
    subprocess.run(["python3", os.path.join(ROOT, "tools", "arrange_834.py"), str(lift), f"{total + 0.1:.2f}"], check=True)
    tmp = os.path.join(ROOT, ".raw", "music-eq.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MUSIC, "-af", EQ,
                    "-ar", str(SR), "-ac", "2", tmp], check=True)
    y, sr = sf.read(tmp, dtype="float32")
    calm = lufs(tmp, 5.0, lift - 7.0)
    n = int(round(total * sr)); y = y[:n]; y = np.pad(y, ((0, n - len(y)), (0, 0)))
    t = np.arange(n) / sr
    g_db = (CALM_LUFS - calm) + np.interp(t, [0, lift - 0.5, lift + 3.0, total], [0, 0, LIFT_TRIM_DB, LIFT_TRIM_DB])
    g = 10 ** (g_db / 20)
    g *= np.clip(t / FADE_IN, 0, 1) ** 2
    g *= np.where(t > total - FADE_OUT, np.cos(np.clip((t - (total - FADE_OUT)) / FADE_OUT, 0, 1) * np.pi / 2) ** 2, 1.0)
    out = os.path.join(ROOT, "assets", "audio", "music-bed.wav")
    sf.write(out, (y * g[:, None]).astype(np.float32), sr)
    os.remove(tmp)
    info = {"track": "Mixkit #834 «It's Love»", "lift_in_ad": round(lift, 2),
            "calm_lufs": CALM_LUFS, "total": total}
    json.dump(info, open(os.path.join(ROOT, "audio.json"), "w"), indent=1)
    print(f"bed: {total}s; calm measured {calm:.1f} → {CALM_LUFS} LUFS; lift at ad {lift:.1f}s; → {out}")


if __name__ == "__main__":
    main()
