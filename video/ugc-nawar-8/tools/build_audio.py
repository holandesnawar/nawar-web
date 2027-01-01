#!/usr/bin/env python3
"""Music bed of UGC ad #8 (edit.json) → assets/audio/music-bed.wav + audio.json.

The client did not like the first track (#351, a plain guitar loop): two candidates, cut on their bar lines by
tools/arrange8.py so that the lift lands on «Y un día te pasa algo pequeño…» and everything is back for «…sí es para ti».
Calm part at −41 LUFS (the take is at −16): 2 dB under the first versions, as asked for ad #7.

    python3 tools/build_audio.py [1|2]
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPTION = 1                             # the one the ad carries (the client chooses)
TRACKS = {1: ("Mixkit #1030 «I Believe in Us» (Michael Ramir C.)", "mixkit-1030-i-believe-in-us.mp3"),
          2: ("Mixkit #1087 «A Special Feeling» (Michael Ramir C.)", "mixkit-1087-a-special-feeling.mp3")}


def main(option=OPTION, out=os.path.join(ROOT, "assets", "audio", "music-bed.wav")):
    ed = json.load(open(os.path.join(ROOT, "edit.json"))); name, src = TRACKS[option]
    lift = next(x["start"] for x in ed["shots"] if x["id"] == "dia"); os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["python3", os.path.join(ROOT, "tools", "arrange8.py"), os.path.join(ROOT, ".raw", "music", src), out,
                    str(option), f"{lift:.3f}", f"{ed['total']:.3f}"], check=True)
    json.dump({"track": name, "option": option, "lift_in_ad": round(lift, 2), "calm_lufs": -41.0, "total": ed["total"]},
              open(os.path.join(ROOT, "audio.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else OPTION)
