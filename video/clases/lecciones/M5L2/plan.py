#!/usr/bin/env python3
"""Edit plan of M5 L2 «Het meervoud» from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M5L2/plan.py ../../.raw/m5l2-bruto/scribe.json > lecciones/M5L2/plan.json
Source = ../../.raw/m5l2-bruto/les2_sync.mp4: the whole raw, motion-interpolated to a real 30 fps, with the voice delayed
by D s to match the lips (picture at raw t ↔ source t; voice at raw t ↔ source t + D). D is a placeholder until it is
measured with tools/bilabial_sync.py on the raw: only D changes.
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots; the cover only until «… la formación del plural en neerlandés»;
the card / row / objective being read is highlighted (LEAD s before the word); long silences shortened (> 1.3 s → ~0.65 s),
the silence after each exercise question kept (the student's time, ~3.2–3.5 s). Every cut is snapped to real silence
(voice energy, QUIET = 42 dB); the db at both ends of each manual cut is printed to stderr.
Removed (exact words in the cuts list below):
  wrong Dutch: «de boek» → «boek» (het boek; the slide says het boek), «O de slot» → «slot» (het slot);
  wrong term: «Es como una V vibrante, ¿de acuerdo?» and «es una Z también vibrante,» («vibrante» is a trill in Spanish
  phonetics; v / z are sonoras, the slide says «más suaves»; both or neither, «también» refers back);
  false starts / self-corrections: «que terminan en E-N o» (→ «las palabras que forman el plural en E-N»),
  «eh, en la, en la--», «por--» (la palabra barco), «perdón» (after «V de Fran-- de Victoria»), «hemos, eh,»,
  «-te-- esta desinencia, este-- es-» (→ «tienen es|ta formación?», spliced /t/ closure to /t/ closure: no silence
  in that run), «¿eh? Es una--» (→ «un kopje koffie es …»), «cariño o sí, algo así,» (→ «lieverd, cariño, eh,
  lieverds»), «¿eh? De» (→ «sloten, se-- de tener una vocal corta»: «se-- de» is glued, the stutter stays);
  repetitions: the middle «como,» of «como, como, como si», the second «eieren,»; the «mmm,» before «todo tipo».
  A 2.4 s silence that Scribe hides inside «¿Qué» (146.1–148.55) is shortened like the others.
Kept (glued to the next word, no silence to cut at): «de Fran-- de Victoria», «se-- de tener», «eh-- ha pasado», «¿eh? No, no
necesariamente», «no se, no se nota», «sommelier, sommelier» (probably said once in Spanish, once in Dutch).
Not wrong: «-el, -en, -er, -em o -ert» (-erd, as in lieverd, sounds /ert/), «hobbies» (spoken: sounds like hobby's).
Slides: exercise 1 = slide 6 during the question, slide 7 (answers) from «Muy bien … aquí tienes las respuestas»
(he comments only numbers 2 and 7: those rows are highlighted); exercise 2 = slide 10, then slide 11 with each row as he
reads it; exercise 3 = slide 13 only (not corrected in the video: «las respuestas las vas a encontrar en la unidad»),
so slide 14 is never shown. Slide 15 (Wat heb je geleerd?) is skipped: there is no summary. Slide 16 from «Mucha suerte».
Shot times: after «never inside a word» (Scribe), a shot still on voice (db > QUIET: Scribe ends can be early) moves
forward to the silence (+0.04 s), or, when there is none before the next word, back to the gap before it."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.40                    # voice delay (s): bilabial_sync on les2_30fps at scribe offsets 0 / 0.25 / 0.40 / 0.50 → +0.200 / −0.010 / −0.116 / −0.160 (in sync −0.11)
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.40, 671.25   # «Hallo» starts 0.85; «tot ziens» ends 671.05 (energy), + 0.2 s
LEAD = 0.3
QUIET = 42
FLASH = 0.4                 # first highlight less than this (OUTPUT time) after its slide: start the slide in that state


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
        if x["n"] == "qué" and abs(x["start"] - 146.18) < 0.05:
            x["start"] = 148.55                       # Scribe stretches «¿Qué» over the silence before it (energy)
        if x["n"] == "qué" and abs(x["start"] - 268.30) < 0.05:
            x["start"] = 269.25
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the raw voice in 20 ms windows (Scribe word ends can be ~0.3–0.8 s early: snap cuts to real silence)"""
    cache = os.path.join(os.path.dirname(raw), "a16.raw")
    if not os.path.exists(cache):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", cache], check=True)
    a = np.fromfile(cache, np.int16).astype(np.float64)
    return lambda t: 20 * np.log10(np.sqrt(np.mean(a[max(0, int(t * 16000) - 160):int(t * 16000) + 160] ** 2)) + 1)


def first(W, tok, t0, t1):
    for x in W:
        if t0 <= x["start"] < t1 and x["n"] == tok:
            return x["start"]
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def out_time(keep, t):
    """raw time → output time (inside a cut → the start of the next kept piece), as in tools/lesson_video.py"""
    acc = 0.0
    for a, b in keep:
        if t < a:
            return acc
        if t <= b:
            return acc + t - a
        acc += b - a
    return acc


def main():
    W = load(sys.argv[1])
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les2.mp4"))
    # ---- manual cuts (raw time; each end checked on the energy curve, 10 ms windows, ±17 ms for the frame grid) ----
    manual = [
        (36.95, 39.655),      # «que terminan en E-N o» → «las palabras | que forman el plural en E-N» (reformulation;
                              #   37.0 is silence before «que», 39.65 the dip between «o» and «que»)
        (50.44, 50.73),       # «de» of «de boek, boeken»: wrong article (het boek; slide 3 says het boek). No silence
                              #   between «de» and «boek»: the end is the /b/ closure (46 dB), the start real silence
        (86.80, 88.49),       # «eh, en la, en la--» → «necesitamos remarcarlo, | cómo lo escribimos»
        (129.47, 129.80),     # «por--» → «por ejemplo, | la palabra barco»
        (146.55, 148.20),     # silence 146.10–148.55 hidden by Scribe inside «¿Qué» → ~0.8 s left
        (158.78, 159.48),     # «perdón» after «una V de Fran-- de Victoria» («Fran-- de» is glued: no silence, kept)
        (175.12, 178.84),     # «Es como una V vibrante, ¿de acuerdo?»: wrong term («vibrante» = a trill in Spanish
                              #   phonetics; the v is sonora, the slide says «más suaves») → «… en plural tarieven. |
                              #   Brieven, tarieven.» Both ends real silence (28 / 29 dB), ~0.43 s pause left
        (204.86, 206.81),     # «es una Z también vibrante,» (same wrong term; cut both or neither: «también» refers
                              #   back to the first) → «Esta Z no la tenemos en español, | /z/, sonido como si …».
                              #   Start real silence (27 dB), end the 40 ms dip between «vibrante» and «/z/» (38 dB)
        (209.12, 209.45),     # the middle «como,» of «sonido como, como, como si imitáramos»
        (234.25, 235.64),     # «hemos, eh,» → «Muy bien, | eh-- ha pasado el tiempo» («eh-- ha» glued, kept)
        (272.46, 274.535),    # «-te-- esta desinencia, este-- es-» → «tienen es|ta formación?». No silence anywhere
                              #   in this run, so the splice goes from the /t/ closure of the first «este» (40 dB) to
                              #   the /t/ closure of the last «esta» (40 dB). (272.17 / 274.54 left «tienen ta formación»)
        (298.97, 300.05),     # «¿eh? Es una--» → «no necesariamente es un diminutivo, | un kopje koffie es una taza de café»
        (413.95, 416.35),     # «cariño o sí, algo así,» → «lieverd, | cariño, eh, lieverds, cariños» (416.35: the dip
                              #   between «así» and the second «cariño»)
        (572.55, 573.755),    # «O de» of «O de slot»: wrong article (het slot) → «wegen. | slot, cerradura, sloten»
        (577.35, 578.03),     # «¿eh? De» false start → «sloten, | se-- de tener una vocal corta» («se-- de» is glued:
                              #   no silence between them, the small stutter stays). Both ends real silence (28 / 27 dB);
                              #   cutting «se--» too would end on voice (the e of «se» runs into the d of «de», 55–60 dB)
        (629.05, 630.20),     # the second «eieren,» → «huevo, eieren, | ¿eh?»
        (647.60, 648.55),     # «mmm,» → «palabras en las que hay, | todo tipo de formaciones»
    ]
    print("manual cuts (db at both ends):", file=sys.stderr)
    for a, b in manual:
        print(f"  {a:8.3f} ({db(a):3.0f} dB) – {b:8.3f} ({db(b):3.0f} dB)", file=sys.stderr)
    cuts = list(manual)
    pauses = {230.54, 477.832}    # «Ahora lo corregimos.» (3.16 s: all kept) / «… alguna con apóstrofe.»: the student's time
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
        2: 13.30,                                    # after «… la formación del plural en neerlandés.» (cover ends)
        3: 26.36,                                    # «Bueno, en primer lugar … hay dos grupos principales»
        4: 61.05,                                    # «Bueno, todas aquellas palabras que forman el plural en E-N»
        5: 146.40,                                   # «¿Qué pasa con las palabras que terminan en F …?»
        6: 215.58,                                   # «Okey, vamos a hacer ahora una actividad» (question: no answers)
        7: 233.40,                                   # after the pause: «Muy bien … Aquí tienes las respuestas»
        8: 261.40,                                   # «Vamos ahora a ver la formación del plural en S»
        9: 353.60,                                   # «También palabras que hacen referencia a un hombre»
        10: 456.23,                                  # «Bueno, para finalizar, te voy a pedir que hagas una actividad más»
        11: 481.70,                                  # «Bien, vamos a corregir»
        12: 543.90,                                  # «también es importante mencionar que hay excepciones»
        13: 634.95,                                  # «Ahora sí, … una última actividad» (not corrected: never slide 14)
        16: 662.62,                                  # «Mucha suerte y nos vemos en la próxima clase … tot ziens»
    }
    HL = {
        2: [(first(W, "eh", 13.5, 14) - LEAD, "obj2"),            # «Eh, aprenderemos, eh, las diferentes variantes»
            (first(W, "y", 18, 18.5) - LEAD, "obj3")],           # «y también practicaremos … hobbies y tiempo libre»
        3: [(34.76 - LEAD, "en"),                                # «El primer grupo … plural en E-N»
            (42.68 - LEAD, "s"),                                 # «Y el segundo grupo … una S final»
            (49.78 - LEAD, "en"),                                # «Por ejemplo, boek, boeken, con E-N»
            (54.90 - LEAD, "s")],                                # «pero de film, película, films, con una S final»
        4: [(71.76 - LEAD, "normaal"),                           # «boek, boeken, fiets, fietsen»
            (74.84 - LEAD, None),                                # «Eh, y hay dos subgrupos»
            (77.50 - LEAD, "kort"),                              # «… una vocal corta … bal, ballen … mes, messen»
            (116.92 - LEAD, "lang")],                            # «un segundo subgrupo … vocal larga … boot, boten»
        5: [(148.55 - LEAD, "fv"),                               # «¿Qué pasa con las palabras que terminan en F»
            (174.92, "uitspraak"),                               # «Brieven, tarieven» (pronunciation; 0.3 s before it in
                                                                 #   output time, the «vibrante» sentence being cut)
            (182.60 - LEAD, "sz"),                               # «palabras que terminan en S … huis, huizen»
            (201.96 - LEAD, "uitspraak")],                       # «Esta Z no la tenemos en español … huizen, kluizen»
        7: [(first(W, "la", 244, 245) - LEAD, "vraag"),         # «la número dos, de vraag, pasa a ser de vragen»
            (250.98 - LEAD, "huis")],                            # «Y la número siete, het huis … huizen»
        8: [(276.36 - LEAD, "verkleinwoorden"),                  # «Los diminutivos … kopje, liedje»
            (314.66 - LEAD, "ier"),                              # «los nombres de profesiones … koerier, sommelier»
            (331.80 - LEAD, "vrouwelijk")],                      # «profesiones de mujer … secretaresse, verpleegster»
        9: [(355.24 - LEAD, "mannelijk"),                        # «palabras que hacen referencia a un hombre … broer, kok»
            (371.15 - LEAD, "andere"),                           # «o extranjerismos … film, computer»
            (382.95 - LEAD, "el"),                               # «-el, -en, -er, -em o -ert … tafel … lieverds»
            (420.37 - LEAD, "klinker")],                         # «las palabras que terminan en vocal … hobby, foto, taxi»
        11: [(first(W, "nummer", 484, 485) - LEAD, "film"), (491.23 - LEAD, "spelletje"),
             (499.43 - LEAD, "podcast"), (first(W, "vier", 507, 508.5) - LEAD, "comic"),
             (first(W, "vijf", 515, 516.5) - LEAD, "foto"), (522.15 - LEAD, "video"),
             (529.33 - LEAD, "club"), (536.83 - LEAD, "selfie")],
        12: [(553.15 - LEAD, "lang"),                            # «palabras … sonido corto … cambia ese sonido: dag, weg, slot»
             (588.65 - LEAD, "verandert"),                       # «a veces también cambia la vocal: lid, stad»
             (611.47 - LEAD, "eren")],                           # «una desinencia más larga: kind, ei»
    }
    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for k, t in S.items():
        hl = HL.get(k, [])
        if hl and out_time(keep, hl[0][0]) - out_time(keep, t) < FLASH:   # no short flash of the plain slide
            th, key = hl[0]
            shots.append({"t": t, "img": f"slide-{k:02d}--{key}.png", "layout": "slot"})
            hl = hl[1:]
        else:
            shots.append({"t": t, "img": f"slide-{k:02d}.png", "layout": "slot"})
        for th, key in hl:
            shots.append({"t": max(th, t + 0.05), "img": f"slide-{k:02d}--{key}.png" if key else f"slide-{k:02d}.png",
                          "layout": "slot"})
    for s in shots:                                   # never switch inside a word
        for x in W:
            if x["start"] < s["t"] < x["end"]:
                s["t"] = x["end"] + 0.02
        if db(s["t"]) > QUIET:                        # Scribe ends can be early: the word may still be sounding
            t0 = s["t"]
            f = next((t0 + i / 100 for i in range(31) if db(t0 + i / 100) < QUIET), None)   # forward ≤ 0.3 s
            if f is not None:
                s["t"] = f + 0.04 if db(f + 0.04) < QUIET else f
            else:                                     # no silence ahead before the next word: go back to the gap
                f = next((t0 - i / 100 for i in range(31) if db(t0 - i / 100) < QUIET), None)
                if f is not None:
                    s["t"] = f - 0.04 if db(f - 0.04) < QUIET else f
            print(f"  shot {s['img']}: {t0:.2f} ({db(t0):.0f} dB) → {s['t']:.2f} ({db(s['t']):.0f} dB)", file=sys.stderr)
    shots.sort(key=lambda s: s["t"])
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m5l2-bruto/les2_sync.mp4", "slides": "../../.raw/render-m5l2",
            "out": "../../.raw/out/Modulo 5 - Leccion 2.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots", file=sys.stderr)


if __name__ == "__main__":
    main()
