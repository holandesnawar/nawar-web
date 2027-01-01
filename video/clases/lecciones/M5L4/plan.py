#!/usr/bin/env python3
"""Edit plan of M5 L4 from the raw transcript (Scribe, word times; the transcript starts at raw 640 s).
   python3 lecciones/M5L4/plan.py ../../.raw/m5l4-bruto/scribe.json > lecciones/M5L4/plan.json
Source = ../../.raw/m5l4-bruto/les4_sync.mp4: the lesson-4 part of the raw (raw 672 s → 0 s), motion-interpolated to a
real 30 fps (the camera delivered ~12 unique frames/s) and with the voice re-aligned to the lips.
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots; the card / row / objective being read is highlighted;
long silences shortened (> 1.3 s → ~0.65 s), the «pausa el vídeo» silences kept at ~3.5 s;
removed: the teacher's wrong explanation «het modern winkelcentrum, niet moderne» (the slide shows the correct
«het moderne») and the slip «¿eh? Con -en final» after «een leuke hobby»."""
import json, re, sys

T0 = 671.64                 # raw AUDIO time at the source's t = 0 (picture starts at raw 672.0; voice delayed 0.36 s to match the lips)
OFF = 640.0                 # the transcript started at raw 640 s
START, END = 672.30, 1414.53
LEAD = 0.3


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["start"] += OFF
        x["end"] += OFF
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def first(W, tok, t0, t1):
    for x in W:
        if t0 <= x["start"] < t1 and x["n"] == tok:
            return x["start"]
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def main():
    W = load(sys.argv[1])
    # ---- cuts (raw time) ----
    cuts = [(1294.70, 1318.80),   # «De grote sportschool … het modern winkelcentrum. Niet moderne …» (wrong Dutch)
            (1335.30, 1336.80)]   # «¿eh? Con -en final.» (slip: leuke ends in -e)
    pauses = {861.1, 1234.46}     # silences after «elige… / completa estas cuatro frases»: the student's time
    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        if any(abs(a["end"] - p) < 0.3 for p in pauses):
            if g > 3.8:
                cuts.append((a["end"] + 0.4, b["start"] - 3.1))
        elif g > 1.3:
            cuts.append((a["end"] + 0.35, b["start"] - 0.30))
    cuts = sorted(c for c in cuts if c[1] - c[0] > 0.05)
    merged = []
    for a, b in cuts:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    keep, t = [], START
    for a, b in merged:
        if a > t:
            keep.append([t, a])
        t = max(t, b)
    keep.append([t, END])

    # ---- slides (raw time of the change) ----
    S = {
        2: 693.15,                                   # after «… adjetivos en castellano.»
        3: 736.6,                                    # «Eh, bueno, aquí tienes una descripción»
        4: 791.1,                                    # «Aquí algunos ejemplos»
        5: 847.8,                                    # «Eh, vamos a practicar»
        6: 865.9,                                    # «Bueno, en realidad has podido…» (answers)
        7: 941.5,                                    # «Eh, vamos a explicar un poquito mejor»
        8: first(W, "vamos", 1115, 1116) - 0.35,     # «Vamos a ver ahora cuándo … -en»
        9: 1220.5,                                   # «Eh, vamos a hacer una actividad»
        10: 1238.9,                                  # «Bueno, aquí tienes las respuestas»
        11: 1353.8,                                  # «Bueno, para terminar esta clase … contrarios»
        12: 1366.1,                                  # «… vayas ganando vocabulario»
        13: 1373.4,                                  # «pero sí de que te plantees …»
        "11b": 1384.1,                               # back to list 1 for «de tuin is mooi en de auto is lelijk»
        14: 1402.6,                                  # «Te deseo mucha suerte …»
        15: 1406.75,                                 # «y te veo en la próxima. Tot de volgende keer»
    }
    HL = {
        2: [(694.3, "obj1"), (701.7, "obj2"), (715.8, "obj3"), (720.55, "obj5")],
        3: [(first(W, "een", 743, 744) - LEAD, "def1"), (765.0, "def2")],
        4: [(first(W, "een", 794, 797) - LEAD, "ej1"), (first(W, "een", 803, 804) - LEAD, "ej2"), (first(W, "de", 811, 812) - LEAD, "ej3"),
            (first(W, "de", 820, 821) - LEAD, "ej4"), (first(W, "het", 834, 835) - LEAD, "ej5")],
        6: [(first(W, "het", 878, 879) - LEAD, "a1"), (first(W, "de", 886, 887) - LEAD, "a2"), (first(W, "de", 894, 895) - LEAD, "a3"),
            (first(W, "de", 901.5, 902.5) - LEAD, "a4"), (first(W, "de", 908, 909) - LEAD, "a5"), (first(W, "de", 913, 914) - LEAD, "a6"),
            (first(W, "het", 916.5, 917.5) - LEAD, "a7"), (first(W, "het", 923, 924) - LEAD, "a8"), (927.1, None)],
        7: [(first(W, "de", 1020.5, 1021.5) - LEAD, "ra1"), (first(W, "de", 1036, 1037) - LEAD, "ra2"), (1043.6, None),
            (first(W, "het", 1067, 1070) - LEAD, "ra3"), (first(W, "het", 1074, 1077) - LEAD, "ra4"), (first(W, "het", 1081.5, 1084) - LEAD, "ra5")],
        8: [(first(W, "een", 1146, 1147) - LEAD, "rb1"), (first(W, "of", 1153, 1154) - LEAD, "rb2"), (first(W, "een", 1163, 1164) - LEAD, "rb3"),
            (first(W, "een", 1170.5, 1171.5) - LEAD, "rb4"), (1176.7, None)],
        10: [(first(W, "gisteren", 1241, 1243) - LEAD, "a1"), (1277.9, "a2"), (1318.9, "a4")],
        "11b": [(1384.1, "mooi")],
    }
    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for k, t in S.items():
        n = 11 if k == "11b" else k
        shots.append({"t": t, "img": f"slide-{n:02d}.png", "layout": "slot"})
        for th, key in HL.get(k, []):
            shots.append({"t": max(th, t + 0.05), "img": f"slide-{n:02d}--{key}.png" if key else f"slide-{n:02d}.png", "layout": "slot"})
    for s in shots:                                   # never switch inside a word
        for x in W:
            if x["start"] < s["t"] < x["end"]:
                s["t"] = x["end"] + 0.02
    shots.sort(key=lambda s: s["t"])
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m5l4-bruto/les4_sync.mp4", "slides": "../../.raw/render-m5l4",
            "out": "../../.raw/out/Modulo 5 - Leccion 4.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots", file=sys.stderr)


if __name__ == "__main__":
    main()
