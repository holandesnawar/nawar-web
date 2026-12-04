#!/usr/bin/env python3
"""YouTube-style version of M5 L4: the base plan (plan.json) + full-screen teacher moments, music bed and SFX.
   python3 lecciones/M5L4/plan_yt.py lecciones/M5L4/plan.json > lecciones/M5L4/plan_yt.json
   python3 tools/lesson_compose.py lecciones/M5L4/plan_yt.json [--from S --to S]
Full-screen moments (raw times): when the teacher talks to the student without reading the slide."""
import json, sys

T0 = 671.64
FULL = [  # (raw from, raw to, why)
    (865.9, 877.9, "«has podido conectarlo de diferentes maneras…» before reading the answers"),
    (927.1, 947.0, "«como puedes ver…» → announces the rule (slide 7 arrives under the camera)"),
    (985.7, 1011.6, "the «een boek / een moeilijk boek» explanation"),
    (1370.0, 1384.1, "«no se trata de que te los aprendas…» before «de tuin is mooi»"),
]


def main():
    plan = json.load(open(sys.argv[1]))
    shots = plan["shots"]
    for a, b, _ in FULL:
        a, b = round(a - T0, 3), round(b - T0, 3)
        at = lambda t: [s for s in shots if s["t"] <= t + 1e-3][-1]
        back = dict(at(b), t=b)                      # what is on screen when the camera shrinks back
        back["layout"] = "slot"
        start = {"t": a, "img": at(a)["img"], "layout": "full"}
        shots = [s for s in shots if not (a - 1e-3 <= s["t"] <= b + 1e-3)] + [start, back]
        shots.sort(key=lambda s: s["t"])
    plan.update(shots=shots, out_compose="../../.raw/out/Modulo 5 - Leccion 4 (YouTube).mp4",
                music="../../.raw/audio-lib/bed.mp3", music_lufs=-36,
                sfx={"wipe": "../../.raw/audio-lib/whoosh.mp3", "zoom": "../../.raw/audio-lib/pop.mp3"}, sfx_lufs=-29)
    json.dump(plan, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
