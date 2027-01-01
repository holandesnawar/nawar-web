#!/usr/bin/env python3
"""Edit plan of M6 L3 «Voorzetsels van plaats» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M6L3/plan.py .raw/m6l3-bruto/scribe.json > lecciones/M6L3/plan.json
Source = ../../.raw/m6l3-bruto/les3_sync.mp4: the raw (real 30 fps) with the voice delayed by D s, because the picture
is ~0.07 s late (picture at raw t ↔ source t; voice at raw t ↔ source t + D). Energy is read from the raw les3.mov.
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…de plaats.»); the card / row /
objective being read is highlighted (LEAD s before the word); slides change in the silence after the last word about
the previous slide, except the answer slides (Nakijken), which arrive just before she starts correcting, so the
student's pause shows the exercise without answers.
Silences over 1.3 s → ~0.65 s of real silence: the voice end / start are found on the energy curve (QUIET dB; Scribe
word ends can be early or late) and the cut leaves 0.35 s after the voice + 0.30 s before the next word. Every cut is
checked at the frame-grid time where lesson_video.py really cuts (it rounds source times to 30 fps). Kept untouched:
  - the preposition list on slide 4 (98–186 s): «op, … op, … sobre» is said twice on purpose and the gaps between
    (1.0–2.1 s) are the student's time to repeat (only gaps over 2.2 s would be shortened there, to ~1.4 s: none are);
  - the pauses after «pon el vídeo en pausa / te doy un momento / hacer la tarea» and the kitchen task (no «pausa»,
    but a 4.5 s gap for the student): kept whole when ≤ 3.8 s, else cut to ~3.5 s.
Removed (teacher errors that cut cleanly; the exact words are next to each cut below):
  - 485.4–489.3 «La planta está delante la ventana.» (Spanish slip, «delante de»; the Dutch example stays);
  - 513.2–521.2 «pero, mmm, generalmente no los usamos para indicar muebles, sino solamente para indicar personas o
    animales.» (wrong rule: liggen / zitten are normal for things: het boek ligt op tafel, de sleutels zitten in de tas);
  - «y hacer las ejercicios» (706–708) stays: it is her homework instruction, and slide 22's pill now says the same.
Highlights / slide changes never fall inside a word: a highlight still on voice (Scribe end too early) moves to the
middle of the next silence; a change up to 0.2 s after a jump cut goes on the cut, and one up to 0.2 s before a cut
waits for the next piece (one visual change, not a jump and then a flicker).
No other slips or false starts in this raw. Every deck slide is talked about; slides 7, 9, 11 and 15 stay plain during
the task (she does not read the questions), slide 6's eleven answers are one drawing (no row highlight: only the
«tussen + de dozen» card while she explains it)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.07                    # voice delay (s) in les3_sync.mp4: the picture of the raw is ~0.07 s late
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.55, 712.15   # first word «Hallo» 0.92; last «Doei.» ends 711.91 (energy: quiet from ~712.05)
LEAD = 0.3
QUIET = 42
SLOW = [(97.4, 186.3)]      # the preposition list: gaps are the student's time to repeat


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


def grid(t):
    """raw time where lesson_video.py really cuts: it rounds the SOURCE time (t - T0) to the 30 fps grid"""
    return round((t - T0) * 30) / 30 + T0


def first(W, tok, t0, t1):
    for x in W:
        if t0 <= x["start"] < t1 and x["n"] == tok:
            return x["start"]
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def main():
    W = load(sys.argv[1])
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les3.mov"))
    f = lambda tok, t0, t1: first(W, tok, t0, t1)

    # ---- manual cuts (raw time); both ends checked on the energy curve (printed below) ----
    manual = [(485.45, 489.30),   # «La planta está delante la ventana.» (missing «de»): «… voor het raam. | Het hangt»
                                  #   485.45 = 21 dB, 489.30 = 19 dB; keeps 0.25 s after «raam» + 0.4 s before «Het»
              (513.22, 521.20)]   # «pero, mmm, generalmente no los usamos para indicar muebles, sino solamente para
                                  #   indicar personas o animales.» (wrong) → «… para indicar el lugar, | Miramos algunos
                                  #   ejemplos.»  513.22 → frame grid 513.230 = 41 dB, in the dip between «lugar» and
                                  #   «pero» (513.21–513.27, the only gap: she runs on), ~50 ms before the «p» burst
                                  #   (rise at 513.28); 521.20 = 23 dB, 0.4 s before «Miramos»
    # «y hacer las ejercicios» (706–708) is KEPT: it is her homework instruction (the slide-22 pill says the same);
    # the «las» slip is small and has no clean cut inside «hacer las».
    for a, b in manual:              # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {f("tarea", 206, 208.5): "Pon el vídeo en pausa para hacer la tarea.",
              f("pausa", 299.5, 300.5): "Te doy un momento, pon el vídeo en pausa.",
              f("momento", 334.0, 335.5): "Te doy un momento. (slaapkamer)",
              f("momento", 370.5, 372.0): "Te doy un momento. (werkkamer)",
              f("tarea", 570.5, 572.0): "Pon el vídeo en pausa para hacer la tarea. (badkamer)",
              f("pausa", 627.5, 629.0): "Te doy un momento, pon el vídeo en pausa. (woonkamer vrij)",
              f("hangthangen", 663, 664): "… bonus para staat/staan, hangt/hangen. (keuken vrij, no «pausa»)"}
    pause_ends = set()
    for x in W:                                   # the word whose END is the pause start
        for p in pauses:
            if abs(x["start"] - p) < 0.01 or abs(x["end"] - p) < 0.01:
                pause_ends.add(x["end"])
    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        if any(abs(a["end"] - p) < 0.3 for p in pause_ends):
            if g > 3.8:
                s0, e0 = a["end"] + 0.4, b["start"] - 3.1
                cuts.append((s0, e0))
                print(f"  pause {a['end']:.2f}–{b['start']:.2f} ({g:.2f} s) → cut {s0:.2f}–{e0:.2f}: "
                      f"{db(s0):.0f} / {db(e0):.0f} dB", file=sys.stderr)
            continue
        slow = any(x0 <= a["end"] < x1 for x0, x1 in SLOW)
        if (slow and g > 2.2) or (not slow and g > 1.3):
            keep_gap = 1.4 if slow else 0.65
            ve, vs = a["end"], b["start"]              # the real voice end / start (Scribe ends can be early or late)
            while db(ve) <= QUIET and db(ve - 0.01) <= QUIET and ve > max(a["start"], a["end"] - 0.3):
                ve -= 0.01
            while db(vs) <= QUIET and db(vs + 0.01) <= QUIET and vs < min(b["end"], b["start"] + 0.3):
                vs += 0.01
            while vs - ve > 0.1 and not all(db(ve + i * 0.01) <= QUIET for i in range(3)):
                ve += 0.01
            while vs - ve > 0.1 and not all(db(vs - i * 0.01) <= QUIET for i in range(3)):
                vs -= 0.01
            extra = max(0.0, keep_gap - 0.65)
            s0, e0 = ve + 0.35 + extra * 0.6, vs - 0.30 - extra * 0.4   # keeps ~0.65 s of real silence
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
    for (x0, x1), (y0, y1) in zip(keep, keep[1:]):   # report joins that still land on speech (at the frame-grid times)
        if db(grid(x1)) > 50 or db(grid(y0)) > 50:
            print(f"  loud join: piece ends {grid(x1):.3f} ({db(grid(x1)):.0f} dB), next starts {grid(y0):.3f} "
                  f"({db(grid(y0)):.0f} dB)", file=sys.stderr)

    # ---- slides (raw time of the change) ----
    # after a word: its real end (energy) + ~0.2 s; answer slides: ~0.4 s before «Okey/Okay» (the pause stays on the task)
    S = {
        2: 15.03,       # after «…over de voorzetsels van plaats.» (quiet from 14.81) → «Wat ga je leren?» (15.34)
        3: 35.95,       # after «…staan y hangen.» (35.74) → «Voorzetsels van plaats. En español…» (36.47)
        4: 92.70,       # after «…al lado de la televisión.» (92.46) → «Vemos aquí algunas preposiciones…» (93.18)
        5: 186.45,      # after «…enfrente de.» (186.24) → «Vemos aquí algunas imágenes de un gato…» (186.95)
        6: 209.25,      # pause kept on slide 5 → «Okey, vamos a ver las respuestas correctas.» (209.61)
        7: 286.15,      # after «…enfrente del otro gato.» (285.94) → «Okey, ahora vamos a ver una foto de un woonkamer» (286.64)
        8: 301.10,      # pause kept on slide 7 (as late as possible: 1.38 s) → «Okey, ahora vamos a corregir.»
                        #   (Scribe 301.62, but the voice rises at 301.40: 0.3 s before it)
        9: 328.62,      # after «…los cuadros.» (328.42) → «Okey, vamos a hacer otra tarea con un slaapkamer.» (329.23)
        10: 337.85,     # pause kept on slide 9 → «Y vamos a corregir.» (338.20)
        11: 364.40,     # after «…sobre la mesilla de noche.» (364.20) → «Okay, y ahora vamos a describir este werkkamer.»
        12: 373.85,     # pause kept on slide 11 → «Y vamos a corregir ahora.» (374.21)
        13: 443.31,     # after «Los libros están en la estantería.» (443.11) → «Como ya has visto, también hay diferentes verbos» (443.54)
        14: 510.27,     # after «…decimos hangt o hangen.» (510.07) → «También tenemos otros verbos…» (510.57)
        15: 549.32,     # after «El gato está sentado en la mesa.» (549.17) → «Vamos a ver si lo has entendido… badkamer» (549.53)
        16: 571.65,     # after «…para hacer la tarea.» (quiet from 571.24; as late as possible: 0.98 s of pause)
                        #   → «Okay, ahora comprobamos.» (voice from 571.96: 0.3 s before it; 18 dB)
        17: 607.91,     # after «De spiegel hangt boven de wasbak.» (607.71) → «Okay, ahora te doy la oportunidad… woonkamer» (608.59)
        18: 632.95,     # pause kept on slide 17 → «Okay, hay muchas opciones, ¿no? Pero te doy unos ejemplos.» (633.33)
        19: 650.63,     # after «De lamp hangt boven de tafel.» (650.43) → «Okay, y ahora terminamos con … esta cocina.» (652.54)
        20: 667.85,     # the student's 4.5 s kept on slide 19 → «Okay, te doy unas opciones de posibles frases.» (668.22)
        21: 686.04,     # after «De oven staat tegenover de gootsteen.» (685.88) → «¿Qué has aprendido entonces?» (686.26)
        22: 701.19,     # after «…los verbos staan y hangen.» (700.99) → «Terminamos la clase aquí…» (701.81)
    }
    HL = {
        2: [(f("vas", 19, 20) - LEAD, "obj1"),                     # «Vas a aprender a entender y usar preposiciones de lugar»
            (f("vas", 25, 26) - LEAD, "obj2"),                     # «Vas a aprender a describir dónde está algo…»
            (f("y", 30, 31) - LEAD, "obj3")],                      # «y vas a entender la diferencia entre … staan y hangen»
        3: [(f("jan", 49, 50.5) - LEAD, "ej1"),                    # «Jan is in het park»
            (f("miramos", 64, 65) - LEAD, "ej2"),                  # «Miramos otro ejemplo: De kat ligt op de tafel»
            (f("de", 85.5, 86) - LEAD, "ej3")],                    # «De lamp staat naast de televisie»
        4: [(f("op", 98, 99) - LEAD, "op"),                        # her order (PPTX), not the deck grid's
            (f("voor", 104.5, 105.5) - LEAD, "voor"),
            (f("achter", 111, 112) - LEAD, "achter"),
            (f("in", 117, 118) - LEAD, "in"),
            (f("naast", 124, 125) - LEAD, "naast"),
            (f("boven", 132, 133) - LEAD, "boven"),
            (f("onder", 138, 139) - LEAD, "onder"),
            (f("tussen", 143, 144) - LEAD, "tussen"),              # + «entre la silla y la mesa … tussen de stoelen»
            (f("links", 166.5, 167.5) - LEAD, "links"),
            (f("rechts", 174, 175) - LEAD, "rechts"),
            (f("tegenover", 181, 182) - LEAD, "tegenover")],
        5: [(f("la", 194, 194.5) - LEAD, "zin")],                  # «La frase puede ser: De kat bevindt zich, voorzetsel…»
        6: [(f("de", 255.5, 256) - LEAD, "fijate"),                # «De kat bevindt zich tussen de dozen … ojo … de dozen»
            (f("de", 268, 268.5) - LEAD, None)],                   # «De kat bevindt zich links van de doos» (back to plain)
        8: [(f("de", 304, 304.5) - LEAD, "a1"),                    # «De tafel staat voor de bank»
            (f("de", 310.9, 311.2) - LEAD, "a2"),                  # «De boekenkast staat achter de bank»
            (f("de", 318, 318.5) - LEAD, "a3")],                   # «De plant en de boekenkast staan tussen de schilderijen»
        10: [(f("de", 340.5, 341) - LEAD, "a1"),                   # «De spiegel hangt boven het bed»
             (f("het", 348.3, 348.7) - LEAD, "a2"),                # «Het bed staat tussen de nachtkastjes»
             (f("de", 356.7, 357) - LEAD, "a3")],                  # «De lamp staat op het nachtkastje»
        12: [(f("de", 376.5, 377) - LEAD, "a1"),                   # «De computer staat op het bureau»
             (f("de", 384.8, 385.1) - LEAD, "a2"),                 # «De stoelen staan voor het bureau»
             (f("de", 392, 392.4) - LEAD, "a3"),                   # «De klok hangt naast of links van het bureau»
             (f("het", 406.8, 407.2) - LEAD, "a4"),                # «Het raam bevindt zich achter of boven het bureau»
             (f("de", 419, 419.4) - LEAD, "a5"),                   # «De boekenkast staat rechts van of naast of tegenover…»
             (f("de", 436, 436.4) - LEAD, "a6")],                  # «De boeken staan in de boekenkast»
        13: [(f("het", 452.5, 453) - LEAD, "bevindt"),             # «Het bevindt zich, zij bevinden zich … in Amsterdam»
             (f("het", 471, 471.5) - LEAD, "staat"),               # «Het staat, zij staan … de plant staat voor het raam»
             (f("het", 489.5, 490) - LEAD, "hangt")],              # «Het hangt, zij hangen … het schilderij hangt boven de tafel»
        14: [(f("het", 523.5, 524) - LEAD, "ligt"),                # «Het ligt, zij liggen … Jan ligt in zijn bed»
             (f("het", 539.5, 540) - LEAD, "zit")],                # «Het zit, zij zitten … De kat zit op tafel»
        16: [(f("de", 574.4, 574.7) - LEAD, "a1"),                 # «De douche staat tegenover de wasbak»
             (f("de", 579.3, 579.5) - LEAD, "a2"),                 # «De wasbak hangt tegenover de douche»
             (f("mira", 582.8, 583.1) - LEAD, "porque"),           # «Mira, la ducha está en posición vertical … de wasbak hangt»
             (f("het", 596.3, 596.5) - LEAD, "a3"),                # «Het bad staat tussen … of naast de douche en de wasbak»
             (f("de", 604.6, 604.9) - LEAD, "a4")],                # «De spiegel hangt boven de wasbak»
        17: [(f("tienes", 613.5, 614) - LEAD, "opdracht"),         # «Tienes que usar al menos tres muebles, tres preposiciones…»
             (f("y", 618.2, 618.4) - LEAD, "bonus")],              # «y te doy un bonus si utilizas … staat o staan … hangt o hangen»
        18: [(f("de", 637.7, 638) - LEAD, "a1"),                   # «De televisie hangt tegenover de bank»
             (f("de", 641.5, 641.8) - LEAD, "a2"),                 # «De schilderijen hangen boven de bank»
             (f("de", 645.4, 645.6) - LEAD, "a3"),                 # «De stoel staat voor het raam»
             (f("de", 648.3, 648.5) - LEAD, "a4")],                # «De lamp hangt boven de tafel»
        19: [(f("tres", 657.5, 657.7) - LEAD, "opdracht"),         # «Tres muebles, tres preposiciones de lugar»
             (f("y", 660.6, 660.9) - LEAD, "bonus")],              # «y un bonus para staat/staan, hangt/hangen»
                                                                   #   (lands in «lugar»: energy-snapped below to ~660.55)
        20: [(f("de", 672, 672.3) - LEAD, "a1"),                   # «De gootsteen staat voor het raam»
             (f("het", 675.5, 675.7) - LEAD, "a2"),                # «Het schilderij hangt links van de kookplaat»
             (f("de", 679.2, 679.4) - LEAD, "a3"),                 # «De oven bevindt zich onder de kookplaat»
             (f("de", 682.9, 683.1) - LEAD, "a4")],                # «De oven staat tegenover de gootsteen»
        21: [(f("has", 689, 689.3) - LEAD, "obj1"),                # «Has aprendido a entender y usar preposiciones de lugar»
             (f("has", 693.7, 693.8) - LEAD, "obj2"),              # «Has descrito dónde está algo en una habitación»
             (f("y", 697.1, 697.3) - LEAD, "obj3")],               # «y has entendido la diferencia entre los verbos staan y hangen»
    }
    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for k, t in S.items():
        n = int(k)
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
    slide_t = set(S.values())
    for s in shots[1:]:                               # …nor on voice: Scribe word ends can be early, so a highlight on
        t = s["t"]                                    # voice moves forward to the first quiet window (max 0.35 s)
        if t in slide_t or db(t) <= QUIET:
            continue
        q = next((t + i * 0.01 for i in range(36) if db(t + i * 0.01) <= QUIET), None)
        if q is not None:                             # the middle of that silence (max 0.15 s in: keep the lead)
            r = q
            while db(r + 0.01) <= QUIET and r - q < 0.3:
                r += 0.01
            q = min(q + 0.15, (q + r) / 2)
        else:                                         # no silence (she runs on): the quietest point nearby
            q = min((t + i * 0.01 for i in range(-10, 31)), key=db)
        print(f"  highlight {s['img']} {t:.2f} ({db(t):.0f} dB) → {q:.2f} ({db(q):.0f} dB)", file=sys.stderr)
        s["t"] = q
    for s in shots[1:]:                               # a switch 1–6 frames after a jump cut goes ON the cut (one change,
        for a, b in keep:                             # not a cut and then a highlight flicker)
            if a - 0.05 < s["t"] <= a + 0.2:
                print(f"  {s['img']} {s['t']:.2f} → piece start {grid(a):.3f}", file=sys.stderr)
                s["t"] = grid(a)
        for (a, b), (c, d) in zip(keep, keep[1:]):   # …and a switch up to 6 frames before a cut waits for it
            if b - 0.2 <= s["t"] < b:
                print(f"  {s['img']} {s['t']:.2f} (piece ends {b:.2f}) → next piece start {grid(c):.3f}", file=sys.stderr)
                s["t"] = grid(c)
    shots.sort(key=lambda s: s["t"])
    shots = [s for i, s in enumerate(shots)          # two states at the same instant: the later one wins
             if i + 1 == len(shots) or shots[i + 1]["t"] - s["t"] > 1e-6]
    for k, t in S.items():                            # slide changes must land in silence
        if db(t) > QUIET:
            print(f"  slide {k} change at {t:.2f} is on voice ({db(t):.0f} dB)", file=sys.stderr)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if db(s["t"]) > QUIET and not any(abs(s["t"] - grid(a)) < 1e-6 for a, b in keep):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({db(s['t']):.0f} dB)", file=sys.stderr)
    # known: slide-17--bonus at 618.27 (43 dB) = the dip between «lugar» and «y te doy un bonus» (no silence there)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m6l3-bruto/les3_sync.mp4", "slides": "../../.raw/render-m6l3",
            "out": "../../.raw/out/Modulo 6 - Leccion 3 (portada nueva).mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "cover_dx": 60, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
