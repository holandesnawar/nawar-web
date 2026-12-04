#!/usr/bin/env python3
"""Edit plan of M5 L6 «Uitspraak: u en uu» from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M5L6/plan.py ../../.raw/m5l6-bruto/scribe.json > lecciones/M5L6/plan.json
Source = ../../.raw/m5l6-bruto/les6_sync.mp4: the whole raw, motion-interpolated to a real 30 fps (~8 unique frames/s
in the raw), with the voice delayed by D s to match the lips (picture at raw t ↔ source t; voice at raw t ↔ source t + D).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots; the card / row / objective being read is highlighted.
A pronunciation lesson: the pauses between repetitions («brug, … brug») and after each «¿oyes /u/ o /uu/?» are the
student's time to repeat or answer, so they are kept (only gaps over 2.2 s are shortened, to ~1.4 s); elsewhere silences
over 1.3 s → ~0.65 s. All cuts are snapped to real silence (voice energy), Scribe's word ends can be ~0.5 s early.
Stutters («o, o», «el--», «de la--», «rodo--») kept: they run into the next word with no silence to cut at.
Exercise: the question on slide 7 (/u/ or /uu/, nothing given away); each answer on slide 8 (Nakijken) with its row
highlighted; back to slide 7 for the next word."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.36                    # voice delay (s): bilabial_sync +0.177 on the raw; 0.36 → −0.10 (in-sync reference −0.11)
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.35, 477.45
LEAD = 0.3
QUIET = 42
SLOW = [(180.0, 250.5), (271.0, 309.0), (318.5, 463.5)]   # examples, plurals, the listening exercise


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    cache = os.path.join(os.path.dirname(raw), "a16.raw")
    if not os.path.exists(cache):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", cache], check=True)
    a = np.fromfile(cache, np.int16).astype(np.float64)
    return lambda t: 20 * np.log10(np.sqrt(np.mean(a[max(0, int(t * 16000) - 160):int(t * 16000) + 160] ** 2)) + 1)


def main():
    W = load(sys.argv[1])
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les6.mp4"))
    # ---- cuts (raw time) ----
    cuts = []                     # the stutters («o, o», «el--», «de la--», «rodo--») run into the next word: no clean cut
    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        slow = any(x0 <= a["end"] < x1 for x0, x1 in SLOW)
        if (slow and g > 2.2) or (not slow and g > 1.3):
            keep_gap = 1.4 if slow else 0.65
            s0, e0 = a["end"] + 0.35, b["start"] - 0.30
            while db(s0) > QUIET and s0 < e0:          # the word really ends later
                s0 += 0.01
            while db(e0) > QUIET and e0 > s0:          # the next word really starts earlier
                e0 -= 0.01
            # keep about keep_gap of the silence: ~60 % after the word, ~40 % before the next
            extra = max(0.0, keep_gap - 0.65)
            s0, e0 = s0 + 0.15 + extra * 0.6, e0 - 0.05 - extra * 0.4
            if e0 - s0 > 0.3:
                cuts.append((s0, e0))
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

    # ---- what is on screen (raw time, image) ----
    L = LEAD
    seq = [
        (START, "slide-01.png", "cover"),
        (13.00, "slide-02--obj1.png"),                 # «esta letra tiene dos sonidos diferentes»
        (25.64, "slide-03--oe.png"),                   # «la U se corresponde en neerlandés con la grafía O-E» (gurú/goeroe)
        (45.46 - L, "slide-03--frans.png"),            # «el sonido U en neerlandés … sí existen … como el francés»
        (72.14, "slide-04--u.png"),                    # «Para formar el sonido más corto … kip»
        (131.44 - L, "slide-04--uu.png"),              # «el sonido Ü … tien»
        (179.80, "slide-05.png"),                      # «Entonces, vamos a poner algunos ejemplos»
        (182.98 - L, "slide-05--bus.png"), (190.80 - L, "slide-05--brug.png"), (196.78 - L, "slide-05--puzzel.png"),
        (202.30 - L, "slide-05--augustus.png"), (208.38 - L, "slide-05--hut.png"),
        (213.96 - L, "slide-05--buurt.png"),           # «Ahora el sonido más largo, Ü. Buurt»
        (224.96 - L, "slide-05--muur.png"), (231.56 - L, "slide-05--schuur.png"), (237.78 - L, "slide-05--natuur.png"),
        (243.76 - L, "slide-05--cultuur.png"),
        (250.36, "slide-05.png"),                      # «una sola U … U doble» (its FÍJATE card)
        (262.60, "slide-06.png"),                      # «Sin embargo, eso no es siempre así … plural»
        (275.00 - L, "slide-06--muur.png"), (281.96 - L, "slide-06--schuur.png"), (287.72 - L, "slide-06--natuur.png"),
        (293.32 - L, "slide-06--buurt.png"), (301.82 - L, "slide-06--cultuur.png"),
        (309.90, "slide-07.png"),                      # «vamos a hacer una actividad … ¿E o Ü?»
        (338.44 - L, "slide-08--studeren.png"),        # «Efectivamente, … el sonido largo»
        (346.22 - L, "slide-07.png"), (357.36 - L, "slide-08--sturen.png"),
        (366.18, "slide-07.png"), (376.10 - L, "slide-08--dun.png"),
        (383.94 - L, "slide-07.png"), (395.78 - L, "slide-08--stuk.png"),
        (401.72 - L, "slide-07.png"), (407.56 - L, "slide-08--muur.png"),
        (417.72 - L, "slide-07.png"), (429.70 - L, "slide-08--mug.png"),
        (439.86 - L, "slide-07.png"), (448.80 - L, "slide-08--duur.png"),
        (463.58, "slide-09.png"),                      # «aquí termina esta sexta clase»
        (469.90, "slide-10.png"),                      # «Quiero agradecerte … Tot ziens!»
    ]
    shots = [{"t": x[0], "img": x[1], "layout": x[2] if len(x) > 2 else "slot"} for x in seq]
    for s in shots:                                   # never switch inside a word
        for x in W:
            if x["start"] < s["t"] < x["end"]:
                s["t"] = x["end"] + 0.02
    shots.sort(key=lambda s: s["t"])
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m5l6-bruto/les6_sync.mp4", "slides": "../../.raw/render-m5l6",
            "out": "../../.raw/out/Modulo 5 - Leccion 6.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots", file=sys.stderr)


if __name__ == "__main__":
    main()
