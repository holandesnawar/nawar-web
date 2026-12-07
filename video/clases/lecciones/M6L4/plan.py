#!/usr/bin/env python3
"""Edit plan of M6 L4 «Aan het» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M6L4/plan.py ../../.raw/m6l4-bruto/scribe.json > lecciones/M6L4/plan.json   (from video/clases)
Source = ../../.raw/m6l4-bruto/les4.mp4: the raw remuxed, a real 30 fps and already in lip sync (D = 0).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only for the opening, up to «…over de vorm aan het.»);
the card / row / objective being read is highlighted (switch LEAD s before the word); long silences shortened
(> 1.3 s → ~0.65–0.85 s), snapped to real silence with the voice energy; the three «pon el vídeo en pausa» silences
(2.3–3.2 s in the raw) are kept whole: the student's time.
Kept on purpose: «aan hut» (how the Dutch say it — the point of that sentence).
Removed (each cut checked on the energy curve, dB printed at both ends):
  «correspondida» in «luego la forma correspondida de zijn» (wrong Spanish, → «correspondiente»): «luego la forma de zijn»;
  «para escribir estas fotos» (a slip for «describir»): «Ahora te doy una tarea más y ahora solo te doy el sujeto.»;
  the «Eh,» before «hay más opciones» (correction of exercise 2).
Left in (glued to the next word, no silence to cut at): «Yo como, yo voy a comer luego con Marcus» (self-correction),
the «Eh,» before «y luego tienes que terminar» and before «hij is aan het lezen», «O también indico» (indica).
Exercises: the question slide (no answers) during the instructions and the pause; the Nakijken slide arrives just
before «Okay, vamos a corregir / a corregir / Okey, ahora tengo para ti…», each answer row highlighted as she reads it.
Slide 11's photo highlights (dansen / slapen / douchen) are not used: she corrects the three photos on slides 12–14.
Slides 13/14 start directly in --ej1 (she reads row 1 at once); a highlight that would fall < 0.1 s after a jump cut
switches exactly at the cut.
DECK BLOCKERS (fix in the deck + re-render .raw/render-m6l4 before rendering the video; this plan needs no change):
  slides 07/08 pair the wrong photo with each subject/answer — her audio and her PPTX are boy reading = Hij … lezen,
  man mopping = Ik … schoonmaken, girls singing = Zij … zingen (Ellas); slide 11 must be dansen | douchen | bed so that
  «foto 2» (slide 13, shower) and «foto 3» (slide 14, bed) are right; the ¡OJO! card on 13/14 repeats slide 12's
  «in de woonkamer, voor de bank»."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the raw is in lip sync
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 1.00, 524.40   # «Hallo» at 1.56 … «Doei.» ends ~524.36 (source 524.43 s)
LEAD = 0.3
QUIET = 42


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


def first(W, tok, t0, t1):
    for x in W:
        if t0 <= x["start"] < t1 and x["n"] == tok:
            return x["start"]
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def end_of(W, tok, t0, t1):
    for x in W:
        if t0 <= x["start"] < t1 and x["n"] == tok:
            return x["end"]
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def main():
    W = load(sys.argv[1])
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les4.mp4"))
    # ---- cuts (raw time) ----
    manual = [(77.14, 78.24),     # «correspondida» (forma 76.76–77.10, k-closure dip 40 dB at 77.14; «de» starts 78.29, 23 dB at 78.24)
              (257.05, 258.70),   # «para escribir estas fotos» (silence 19 dB before «para»; 40–41 dB floor 258.63–258.70 after
                                  #  the /s/ of «fotos», before «y ahora» — 258.70 is the last point of it, review nit)
              (283.32, 284.07)]   # «Eh,» before «hay más opciones» (17 dB before; 37–39 dB dip before «hay» at 284.07)
    for a, b in manual:
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(a):.0f} dB / {db(b):.0f} dB", file=sys.stderr)
    cuts = list(manual)
    pauses = {131.66, 278.54, 432.18}   # «… para hacer la tarea.» / «… comprobar las respuestas.» / «… algunos ejemplos.»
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

    def change(prev_end, next_start):
        """slide change in the silence: ~0.25 s after the last word, at least 0.1 s before the next"""
        return round(max(prev_end + 0.12, min(prev_end + 0.25, next_start - 0.1)), 2)

    # ---- slides (raw time of the change) ----
    S = {
        2: change(end_of(W, "het", 13, 14), first(W, "wat", 14, 15)),            # after «…over de vorm aan het.» → «Wat ga je leren?»
        3: change(end_of(W, "foto", 41, 42), first(W, "la", 42, 43)),            # «La forma aan het es igual a … ando o yendo»
        4: change(end_of(W, "wandelen", 109, 111), first(W, "ahora", 110, 111)),  # «Ahora tengo algunas fotos …»
        5: round(first(W, "okay", 134, 136) - 0.5, 2),                           # after the pause: «Okay, vamos a corregir entonces.»
        6: change(end_of(W, "escribiendo", 160, 162), first(W, "vamos", 162, 163)),  # «Vamos a ver una vez más el verbo zijn»
        7: change(end_of(W, "estudiando", 253, 255), first(W, "ahora", 255, 256)),   # «Ahora te doy una tarea más …»
        8: round(first(W, "okay", 280, 281) - 0.5, 2),                           # after the pause: «Okay, a corregir.»
        9: change(end_of(W, "singular", 309, 310), first(W, "y", 309.6, 310)),   # «Y ahora vamos a ver cuál es la diferencia …»
        10: change(end_of(W, "marcus", 359, 360), first(W, "la", 360, 362)),     # «La construcción aan het tiene menos opciones.»
        11: change(end_of(W, "libro", 401, 402), first(W, "ahora", 402, 404)),   # «Ahora te doy una tarea más para describir estas fotos.»
        12: round(first(W, "okey", 435, 436) - 0.5, 2),                         # after the pause: «Okey, ahora tengo para ti algunas opciones»
        13: change(end_of(W, "sofá", 457, 459), first(W, "de", 459, 460)),      # foto 2: «De vrouw is aan het douchen …»
        14: change(end_of(W, "ducha", 471, 473), first(W, "de", 473, 474)),      # foto 3: «De man is aan het slapen …»
        15: change(end_of(W, "cama", 485, 487), first(W, "okey", 487, 488)),     # «Okey, terminamos la clase aquí …»
        16: change(end_of(W, "foto", 512, 514), first(W, "okey", 513, 514)),     # «Okey, muchas gracias por tu atención. … Doei.»
    }
    f = lambda tok, a, b: first(W, tok, a, b) - LEAD
    HL = {
        2: [(f("vas", 17, 18), "obj1"), (f("vas", 22, 23.5), "obj2"), (f("y", 29.9, 30.1), "obj3"), (f("y", 36, 36.5), "obj4")],
        3: [(f("ik", 50, 51), "zingen"), (f("jij", 55, 56), "koken"), (f("hij", 60, 61), "schrijven"), (f("wij", 65, 66), "eten"),
            (f("y", 69.5, 70.5), "estructura")],                       # «Y estos tipos de frases los formamos así. Primero el sujeto …»
        5: [(f("de", 138, 139), "vrouw"), (f("de", 144, 145), "man"), (f("het", 150, 152), "meisje")],
        6: [(f("ik", 172, 173), "ik"), (f("jejij", 176, 177), "jij"), (f("hijzij", 180, 181), "hij"), (f("wewij", 185, 186), "wij"),
            (f("jullie", 191, 192), "jullie"), (f("zezij", 195, 196), "zij"),
            (f("luego", 201, 202), None),                                # «Luego pones aan het, aan hut, y el infinitivo. Vemos algunos ejemplos.»
            (f("aan", 210, 211), "lopen"), (f("aan", 214, 215), "zingen"), (f("aan", 218, 219), "dansen"), (f("aan", 222, 223), "koken"),
            (f("aan", 225.5, 226.5), "lezen"), (f("aan", 229, 230), "schrijven"), (f("aan", 233, 234), "slapen"),
            (f("aan", 236, 237), "schoonmaken"), (f("aan", 240, 241), "douchen"), (f("aan", 244, 245), "sporten"),
            (f("aan", 248, 249), "werken"), (f("aan", 251.5, 252.5), "studeren")],
        8: [(f("eh", 288, 289), "hij"),                                  # «Eh, hij is aan het lezen» (the «Eh» is glued to «hij»)
            (f("ik", 293, 294.5), "ik"), (f("zij", 298, 299.5), "zij")],   # «Zij zijn aan het zingen … Ojo que aquí dice zij …»
        9: [(f("para", 320, 320.5), "nu"),                               # «… se puede usar para describir una acción en este momento. Ik eet nu.»
            (f("también", 327, 328), "jaren"), (f("también", 338, 339), "dag"), (f("para", 345, 346), "feit"),
            (f("y", 351, 352), "straks")],
        10: [(f("solo", 364, 365), "nu2"), (f("o", 374, 374.5), "laatste"), (f("ik", 389, 390), "boek")],
        11: [(f("y", 412, 412.2), "vragen"),                             # «y puedes describir quiénes son, qué están haciendo y dónde están …»
             (f("pon", 428, 429), None)],                                # the pause: all three photos undimmed
        12: [(f("de", 444, 445.5), "ej1"), (f("ze", 453, 454), "ej2")],
        13: [(f("de", 459, 460), "ej1"), (f("ze", 468, 469), "ej2")],
        14: [(f("de", 473, 474), "ej1"), (f("de", 480, 481.5), "ej2")],
        15: [(f("has", 492.9, 493.5), "obj1"), (f("has", 497.5, 498), "obj2"), (f("has", 503.5, 504.5), "obj3"),
             (f("y", 509, 509.5), "obj4")],
    }

    def out_time(t):
        acc = 0.0
        for a, b in keep:
            if t < a:
                return acc
            if t <= b:
                return acc + t - a
            acc += b - a
        return acc

    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for k, t in S.items():
        print(f"  slide {k:2d} at {t:7.2f} ({db(t):.0f} dB)", file=sys.stderr)
        hl = HL.get(k, [])
        # the first highlight comes with the slide: no 1–2 frame flash. Slides 13/14: she reads row 1 as soon as the
        # slide is up and nothing is said while it would be plain (0.30 / 0.43 s) → start them directly in --ej1.
        if hl and out_time(hl[0][0]) - out_time(t) < (0.5 if k in (13, 14) else 0.1):
            th, key = hl[0]
            shots.append({"t": t, "img": f"slide-{k:02d}--{key}.png", "layout": "slot"})
            hl = hl[1:]
        else:
            shots.append({"t": t, "img": f"slide-{k:02d}.png", "layout": "slot"})
        for th, key in hl:
            shots.append({"t": max(th, t + 0.05), "img": f"slide-{k:02d}--{key}.png" if key else f"slide-{k:02d}.png", "layout": "slot"})
    for s in shots:                                   # never switch inside a word
        for x in W:
            if x["start"] < s["t"] < x["end"]:
                s["t"] = x["end"] + 0.02
    for s in shots:                                   # a switch just after a jump cut goes WITH the cut (no 1–2 frame old state)
        for a, b in keep[1:]:
            if 0 < s["t"] - a < 0.1:
                print(f"  shot {s['img']} {s['t']:.3f} → keep start {a:.3f}", file=sys.stderr)
                s["t"] = a
    shots.sort(key=lambda s: s["t"])
    assert all(x["t"] < y["t"] for x, y in zip(shots, shots[1:])), "two shots at the same time"
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m6l4-bruto/les4.mp4", "slides": "../../.raw/render-m6l4",
            "out": "../../.raw/out/Modulo 6 - Leccion 4.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(min(x["end"], b) - max(x["start"], a) for x in W for a, b in keep if x["start"] < b and x["end"] > a)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, speaking {100 * speech / kept:.0f} %",
          file=sys.stderr)


if __name__ == "__main__":
    main()
