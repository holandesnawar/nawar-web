#!/usr/bin/env python3
"""Remove the steady background whine/hum of a finished lesson (a fan-like tone, 400–1500 Hz, that drifts in pitch, so
fixed notch filters do not catch it) and keep everything else as it is.
  python3 tools/dehum.py IN.(mp4|mov) OUT.mp4 [--strength 12]
Audio: mono mix → anlmdn (non-local means denoiser, s = strength) → back to stereo → gain so the integrated loudness
stays the same as the input's (so before/after compare at the same volume) → true peak ≤ −1 dB. Picture copied (no re-encode).
Measured on M5 L1/L6 (40 s excerpts): the tone −16…−19 dB in the pauses, speech bands within 0.2 dB."""
import json, subprocess, sys


def lufs(path, af=""):
    e = subprocess.run(["ffmpeg", "-nostdin", "-i", path, "-vn", "-af", (af + "," if af else "") + "loudnorm=print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    return json.loads(e[e.rindex("{"):e.rindex("}") + 1])


def main():
    src, out = sys.argv[1], sys.argv[2]
    s = float(sys.argv[sys.argv.index("--strength") + 1]) if "--strength" in sys.argv else 12
    chain = f"pan=mono|c0=0.5*c0+0.5*c1,anlmdn=s={s}:p=0.002:r=0.006"
    before = float(lufs(src)["input_i"])
    after = float(lufs(src, chain + ",pan=stereo|c0=c0|c1=c0")["input_i"])   # measured as stereo, like the input
    gain = before - after
    af = f"{chain},volume={gain:.2f}dB,alimiter=limit=0.89:level=disabled,pan=stereo|c0=c0|c1=c0,aresample=48000"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-map", "0:v:0", "-map", "0:a:0", "-c:v", "copy",
                    "-af", af, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print(json.dumps({"out": out, "input_lufs": before, "gain_db": round(gain, 2), "output_lufs": float(lufs(out)["input_i"])}))


if __name__ == "__main__":
    main()
