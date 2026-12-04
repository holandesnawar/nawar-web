#!/usr/bin/env python3
"""Edit plan of M5 L5 «Trappen van vergelijking» from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M5L5/plan.py ../../.raw/m5l5-bruto/scribe.json > lecciones/M5L5/plan.json
Source = ../../.raw/m5l5-bruto/les5_sync.mp4: the whole raw, motion-interpolated to a real 30 fps (the camera delivered
~8 unique frames/s), with the voice delayed by D s to match the lips (picture at raw t ↔ source t; voice at raw t ↔ source t + D).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots; the card / row / objective being read is highlighted;
long silences shortened (> 1.3 s → ~0.65 s), the «pausa el vídeo» silences kept at ~3.5 s.
Removed (checked by an independent review of the transcript): the wrong «logischter» explanation and «me equivoqué… voy a repetir» (330.6–381.1, he repeats it right after);
«meest, sorry,» (veel, meer, meest slip); the answer «Foto's maken is net zo interessant als vogels spotten» + «Drie,»
(not on the slide: the deck's answer 2 is «dit boek … interessanter»); the repeated «Uit eten gaan,».
Back to slide 6 (its LET OP card: meest logisch) while he explains «meest» for long adjectives (381–426)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.42                    # voice delay (s): bilabial_sync +0.217 on the raw (M5 L4: +0.19 → 0.36); err on the late side
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.40, 841.20
LEAD = 0.3


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the raw voice in 20 ms windows (Scribe word ends can be ~0.3–0.8 s early: snap cuts to real silence)"""
    cache = os.path.join(os.path.dirname(raw), "a16.raw")
    if not os.path.exists(cache):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", cache], check=True)
    a = np.fromfile(cache, np.int16).astype(np.float64)
    return lambda t: 20 * np.log10(np.sqrt(np.mean(a[max(0, int(t * 16000) - 160):int(t * 16000) + 160] ** 2)) + 1)


QUIET = 42


def first(W, tok, t0, t1):
    for x in W:
        if t0 <= x["start"] < t1 and x["n"] == tok:
            return x["start"]
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def main():
    W = load(sys.argv[1])
    # ---- cuts (raw time) ----
    cuts = [(14.45, 15.26),       # «y, y» stutter (energy: both «y» end at 15.26)
            (288.65, 290.27),     # «sería, eh, la-- el superlativo» (voiced through; the dip is at 290.27)
            (331.05, 380.80),     # «logischter … no, me he equivocado … voy a repetir ese último párrafo»
            (391.40, 396.45),     # «algunas, eh, pala-- eh, adjetivos, eh,»
            (432.33, 435.70),     # «een tabel, we hebben hier een tabel met drie koloms» (koloms → kolommen: wrong Dutch)
            (536.95, 542.40),     # «también meer ontspannen, más relajado» (another adjective; not on the slide)
            (546.05, 548.50),     # first of «meest ontspannen, meest ontspannen»
            (580.05, 584.17),     # «veel, meest, sorry,» → «… máximo, veel, meer en meest»
            (609.10, 611.82),     # «Esto-- esta ta-- esta,»
            (630.90, 632.40),     # «me agradaría, me,»
            (705.85, 720.90),     # «Foto's maken is net zo interessant als vogels spotten. Hacer fotos… Drie,» (not on the slide)
            (773.50, 775.08),     # first «Uit eten gaan,»
            (796.58, 797.44),     # «Como, como último ejemplo» (energy: the first «Como» runs to 797.40)
            (798.95, 800.17)]     # «het boek, het boek is interessant»
    pauses = {455.05, 680.21}     # «… en cuanto hayas terminado» / «Mucha suerte.»: the student's time
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les5.mp4"))
    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        if any(abs(a["end"] - p) < 0.3 for p in pauses):
            if g > 3.8:
                cuts.append((a["end"] + 0.4, b["start"] - 3.1))
        elif g > 1.3:
            s0, e0 = a["end"] + 0.35, b["start"] - 0.30
            while db(s0) > QUIET and s0 < e0:          # the word really ends later
                s0 += 0.01
            while db(e0) > QUIET and e0 > s0:          # the next word really starts earlier
                e0 -= 0.01
            if e0 - s0 > 0.3:
                cuts.append((s0 + 0.15, e0 - 0.05))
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
    for (x0, x1), (y0, y1) in zip(keep, keep[1:]):   # report joins that still land on speech
        if db(x1) > 50 or db(y0) > 50:
            print(f"  loud join: piece ends {x1:.2f} ({db(x1):.0f} dB), next starts {y0:.2f} ({db(y0):.0f} dB)", file=sys.stderr)

    # ---- slides (raw time of the change) ----
    S = {
        2: 14.25,                                    # after «Hoy hablamos de las comparaciones»
        3: 35.70,                                    # «En primer lugar, te quiero enseñar esta imagen»
        4: 102.20,                                   # «Bueno, si miramos las diferentes escalas»
        5: 136.85,                                   # «Sin embargo, si voy a comparar»
        6: 229.10,                                   # «Segundo nivel de la comparación»
        7: 284.70,                                   # «Finalmente, el tercer nivel»
        "6b": 380.80,                                # «Cuando la pronunciación resulta complicada … meest»
        8: 428.40,                                   # «Bueno, vamos a practicar»
        9: 459.30,                                   # «Oké, hier hebben we de antwoorden»
        10: 557.10,                                  # «También existen … irregulares»
        11: 664.50,                                  # «Para finalizar esta lección, te propongo …»
        12: 684.75,                                  # «Y aquí te muestro las respuestas»
        13: 791.20,                                  # «Bueno, en esta lección hemos podido ver»
        14: 837.25,                                  # «y nos vemos en una próxima lección. Doei.»
    }
    HL = {
        2: [(14.6 - LEAD, "obj1"), (23.46 - LEAD, "obj2"), (28.50 - LEAD, "obj3")],
        3: [(first(W, "podríamos", 46, 47) - LEAD, "ej1"),      # «la manzana es verde … De appel is groen»
            (53.26 - LEAD, "ej2"),                                  # «net zo groot als de rode appel»
            (69.34 - LEAD, "ej3"),                                  # «más redonda … ronder dan» (card: groter dan)
            (87.10 - LEAD, "ej4")],                                 # «la más bonita … het mooist» (card: het grootst)
        4: [(124.46 - LEAD, "mooi"), (128.38 - LEAD, "groot"), (132.44 - LEAD, "leuk")],
        5: [(147.92 - LEAD, "ej1"), (157.10 - LEAD, "ej2"), (167.12 - LEAD, "ej3"), (179.50 - LEAD, "regel")],
        6: [(240.56 - LEAD, "regel"), (253.98 - LEAD, "ej1"), (259.74 - LEAD, "ej2"), (267.78 - LEAD, "ej3"),
            (276.18 - LEAD, "regel")],
        7: [(295.22 - LEAD, "regel"), (317.56 - LEAD, "ej1"), (322.54 - LEAD, "ej2"), (327.82 - LEAD, "ej3")],
        9: [(465.69 - LEAD, "fijn"), (473.59 - LEAD, "nieuw"), (482.87 - LEAD, "groot"), (490.53 - LEAD, "interessant"),
            (502.73 - LEAD, "sportief"), (514.17 - LEAD, "gezellig"), (523.87 - LEAD, "prettig"), (532.67 - LEAD, "ontspannend")],
        10: [(571.63 - LEAD, "goed"), (575.91 - LEAD, "veel"), (587.39 - LEAD, "weinig"), (595.63 - LEAD, "graag")],
        12: [(first(W, "voetballen", 690, 692) - LEAD, "a1"), (705.75, "a2"),
             (733.53 - LEAD, "a3"), (744.23 - LEAD, "a4"), (754.49 - LEAD, "a6"), (762.03 - LEAD, "a7"),
             (771.65, "a8")],
        "6b": [(380.85, "letop")],
        13: [(793.60, "obj1"), (818.67 - LEAD, "obj2"), (829.83 - LEAD, "obj3")],
    }
    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for k, t in S.items():
        n = int(str(k).rstrip("b"))
        hl = HL.get(k, [])
        if hl and hl[0][0] - t < 0.1:               # the first highlight comes with the slide: no 1–2 frame flash of the plain slide
            th, key = hl[0]
            shots.append({"t": t, "img": f"slide-{n:02d}--{key}.png", "layout": "slot"})
            hl = hl[1:]
        else:
            shots.append({"t": t, "img": f"slide-{n:02d}.png", "layout": "slot"})
        for th, key in hl:
            shots.append({"t": max(th, t + 0.05), "img": f"slide-{n:02d}--{key}.png" if key else f"slide-{n:02d}.png", "layout": "slot"})
    for s in shots:                                   # never switch inside a word
        for x in W:
            if x["start"] < s["t"] < x["end"]:
                s["t"] = x["end"] + 0.02
    shots.sort(key=lambda s: s["t"])
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m5l5-bruto/les5_sync.mp4", "slides": "../../.raw/render-m5l5",
            "out": "../../.raw/out/Modulo 5 - Leccion 5.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots", file=sys.stderr)


if __name__ == "__main__":
    main()
