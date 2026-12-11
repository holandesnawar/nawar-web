#!/usr/bin/env python3
"""Edit plan of M5 L3 «Dit, deze, dat en die» from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M5L3/plan.py ../../.raw/m5l3-bruto/scribe.json > lecciones/M5L3/plan.json
Source = ../../.raw/m5l3-bruto/les3_sync.mp4: the whole raw, motion-interpolated to a real 30 fps, with the voice delayed
by D s to match the lips (picture at raw t ↔ source t; voice at raw t ↔ source t + D). D is a placeholder until measured.
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots; cover only until the sentence that names the topic ends; the card /
row / objective being read is highlighted (LEAD s before the word); long silences shortened (> 1.3 s → ~0.65 s), the
exercise silences («tómate un par de minutos», «coloca el artículo…», «Mucha suerte») kept at ~3.2–3.5 s.
Removed (every manual cut snapped to the voice energy, both ends printed below the list):
  - the WRONG plural rule «en caso de que el-- haya más de un objeto … siempre sería die … Die boeken en die telefoons …
    en plural realmente no hay complicación porque siempre, siempre es die» (693.6–720.2): the near plural is «deze»
    (deze parken / die parken, as the deck's slides 4 and 5 say). The whole statement goes; the summary ends at
    «dat boek, die telefoon» and goes on with «Bueno, espero que esta lección te haya servido…»;
  - slips and self-corrections: «Dit boek se convierte, eh, perdón,» (he restarts with «het boek se convierte…»),
    «wa-- eh,» (Dat boek … is niet meer te koop), «De wandelrou--» and «perdón,» (Die wandelroute was erg moeilijk),
    «he ido o sí,» (→ «Con esa bicicleta me he desplazado ahí»);
  - repetitions: the hesitant first «Dit pad, eh, is goed om te rennen.» (he reads it again cleanly), «Esa, eh,» (esa ruta),
    «este,» (este, este libro), «Die,» (Die, die daar), the second «Heb je die film al gezien?», the stutters «con, con»
    (×2: «Y lo mismo con la otra forma», «practicar con, este cambio»), and the hesitation stack «eh, bueno,» in
    «Entonces, eh, bueno, pues, eh, lejos».
Kept (no silence to cut at, they run into the next word): «ese aquel no, no existe», «po-- se podría».
Loud joins (no silence exists, each cut at the energy minimum, listed by the run): 250.64 (n→e before «este»), 386.00
(«eh» → «is»), 407.91 (just before «die wandelroute»), 409.00 (the p closure of «perdón»). Preview them before delivery.
Kept on purpose: Scribe writes «deze and die» / «dit and dat» (209.1, 212.8) and «deze and dat» (557.2); every «and» is
followed by a d-word and its vowel has the same formants as his «en» (F1 ≈ 430 Hz, F2 ≈ 1900 Hz, no [æ]): most likely
Dutch «en» + the d of the next word. Listen there; if it is English «and», cut 205.78–215.39 and 550.20–559.34.
The raw audio has ~60 digital dropouts (exact zero samples, 50–130 ms), 47 of them inside the kept speech: energy()
ignores zeros (a cut never snaps onto one) and they must be repaired in the audio of les3_sync.mp4 before rendering.
Never talked about, so never highlighted: objective 2 (slides 2 and 13; only objectives 1 and 3 are said), the plural
cards (slide-04 «meervoud», slide-05 «parken» / «sportscholen»: the only plural statement was the wrong one, cut).
The exercises: slides 6 / 8 / 11 (no answers) during the question and the student's time, the Nakijken slides 7 / 9 / 12
from «Muy bien» on, each row highlighted while he reads it."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.46                    # voice delay (s): bilabial_sync on les3_30fps at scribe offsets 0 / 0.25 / 0.40 → +0.165 / +0.095 / −0.038 → in-sync −0.11 at ≈0.47
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.40, 731.95   # voice from 0.65 («Hallo»); «Doei» ends at 731.69 (energy)
LEAD = 0.3
QUIET = 42
FIX = {("'s", 614.848): 616.34}   # Scribe stretched «'s» over the 1.5 s silence before it (energy: voice from 616.34)


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
        for (txt, s), new in FIX.items():
            if x["text"] == txt and abs(x["start"] - s) < 0.01:
                x["start"] = new
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the raw voice in 20 ms windows (Scribe word ends can be ~0.3–0.8 s early: snap cuts to real silence)"""
    cache = os.path.join(os.path.dirname(raw), "a16.raw")
    if not os.path.exists(cache):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", cache], check=True)
    a = np.fromfile(cache, np.int16).astype(np.float64)

    def db(t):
        # the raw has ~60 digital dropouts (runs of exact zero samples, 50–130 ms) inside the speech: they are NOT
        # silence. Exact zeros are left out of the RMS; a window that is (almost) all zeros counts as loud (99 dB),
        # so a cut can never snap onto a dropout again (the old «De wandelrou--» end at 407.43 did).
        s = a[max(0, int(t * 16000) - 160):int(t * 16000) + 160]
        s = s[s != 0]
        return 99.0 if len(s) < 64 else 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1)
    return db


def main():
    W = load(sys.argv[1])
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les3.mp4"))
    # ---- cuts (raw time); quiet spans (< 42 dB) measured on the raw, the dB at both ends printed below ----
    manual = [
        (150.80, 152.78),     # «eh, bueno,» of «Entonces, eh, bueno, pues, eh, lejos» (quiet 150.61–151.28 / 152.71–152.86)
        (232.68, 236.08),     # «Dit boek se convierte, eh, perdón,» → «…o ese libro. Het boek se convierte en dit boek…»
                              #   (quiet 232.60–232.75 / 235.98–236.16)
        (241.40, 241.855),    # the first «con,» of «Y lo mismo con, con la otra forma» (start: the dip between «mismo» and the k
                              #   of «con», 40 dB; end: the k closure of the second «con», 24 dB)
        (250.17, 250.64),     # the second «con» of «practicar con, con este cambio» → «practicar con, este cambio» (start: its k
                              #   closure, 27 dB; end: the n→e dip before «este», 42 dB; no real silence there, a soft join)
        (293.70, 299.30),     # the hesitant first «Dit pad, eh, is goed om te rennen.»; he reads it again cleanly
                              #   (quiet 293.31–294.48 / 298.94–299.46)
        (385.31, 386.00),     # «wa-- eh,» in «Dat boek, wa-- eh, is niet meer te koop» (quiet before «wa» to 385.31; «eh»
                              #   runs into «is»: the end is the energy minimum between them, 52 dB — see the loud-join report)
        (406.55, 407.91),     # «De wandelrou--» (quiet 406.40–406.72; the false start runs into «die» with no silence: the end
                              #   is the energy minimum 47 dB at 407.91, just before «die» — a justified loud join. The 0 dB
                              #   at 407.40–407.47 is a digital dropout INSIDE «wandelrou», not a pause)
        (409.00, 409.50),     # «perdón,» in «die wandelroute, perdón, eh, was» (start: the p closure of «perdón», 46 dB at 409.00,
                              #   after the final «-te» of «wandelroute» voiced to 408.96 — justified loud join; end: quiet 409.46–409.53)
        (412.40, 414.58),     # «Esa, eh,» → «Esa ruta para caminar…» (quiet 412.20–412.50; end after the tail of «eh», 33 dB, «esa» at 414.66)
        (512.15, 514.20),     # the first «este,» of «decimos este, este libro» (quiet 512.00–512.31 / 513.90–514.36)
        (543.00, 543.80),     # the first «Die,» of «¿no? Die, die daar.» (quiet 542.90–543.11 / 543.61–543.91)
        (596.85, 599.30),     # «he ido o sí,» → «Con esa bicicleta me he desplazado ahí» (quiet 596.68–597.00 / 599.22–599.37)
        (658.80, 661.20),     # the second «Heb je die film al gezien?» (quiet 658.47–658.91 / 661.06–661.43)
        (694.05, 719.95),     # WRONG RULE: «Eh, en caso de que el-- haya más de un objeto, y esto también hay que decirlo,
                              #   eh, siempre sería, eh, die, ¿eh? Die boeken en die telefoons. Si tuviera dos teléfonos,
                              #   colocaría dos teléfonos en la mesa. Entonces, en plural realmente no hay complicación
                              #   porque siempre, siempre es die.» (the near plural is deze; quiet 693.78–695.09 / 719.65–720.22)
    ]
    for a, b in manual:
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(a):.0f} dB / {db(b):.0f} dB", file=sys.stderr)
    cuts = list(manual)
    pauses = {269.28, 349.36, 577.01}   # «…enseguida corregimos» / «…en cada caso» / «…ahora corregimos»: the student's time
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
        if merged and a <= merged[-1][1] + 0.2:         # no kept sliver shorter than 0.2 s between two cuts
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
        if db(x1) > 45 or db(y0) > 45:
            print(f"  loud join: piece ends {x1:.2f} ({db(x1):.0f} dB), next starts {y0:.2f} ({db(y0):.0f} dB)", file=sys.stderr)

    def chg(end, nxt):
        """slide change: ~0.2 s after the last word really ends (energy), at least 0.15 s after Scribe's end,
        and at least 0.3 s before the next word"""
        t = end
        while db(t) > QUIET and t < end + 0.8:
            t += 0.01
        return round(min(max(t + 0.2, end + 0.15), nxt - 0.3), 2)

    # ---- slides (raw time of the change) ----
    S = {
        2: chg(28.28, 29.06),         # after «Los cuatro con D. Dit, deze, dat en die.» → «Y bueno, vamos a aprender…»
        3: chg(46.28, 47.88),         # «Bueno, en primer lugar, la pregunta … si el objeto … está cerca o lejos»
        4: chg(162.78, 165.16),       # «Eh, la segunda pregunta … si la palabra tiene un artículo de o … het»
        5: 213.66,                    # after «…y het se convierte en dit en dat.» (quiet 213.62–213.80) → «Bueno, pues, eh, como ya habéis visto, el pronombre sustituye al artículo»
        6: chg(243.00, 245.12),       # «Eh, vamos a hacer una actividad … dit of deze … tómate un par de minutos»
        7: round(272.52 - 0.35, 2),   # the answers from «Muy bien. Bueno, pues vamos a ver las respuestas» (after the pause)
        8: chg(330.96, 332.64),       # «Vamos a hacer una más … dat o die … coloca el artículo y el pronombre»
        9: round(353.44 - 0.35, 2),   # «Muy bien, vamos a corregir.»
        10: chg(431.23, 431.87),      # «Bueno, a veces también utilizamos un adverbio de lugar»
        11: chg(557.67, 559.69),      # «Eh, vamos ahora a hacer una última actividad … entre tres opciones»
        12: round(581.23 - 0.35, 2),  # «Muy bien. Bueno, espero que os haya dado tiempo. Aquí tenéis las respuestas.»
        13: chg(672.13, 673.11),      # «Muy bien. Bueno, pues, eh, con todo, … hemos en esta lección practicado…»
        14: 719.96,                   # at the join after the cut plural rule: «Bueno, espero que esta lección te haya servido … Doei.»
    }
    HL = {
        2: [(S[2], "obj1"),                         # from «Y bueno, vamos a aprender en qué situación vamos a utilizar cada uno…»:
                                                    #   no silence before «vamos», so the slide starts in obj1 (28.50, quiet)
            (35.68 - LEAD, "obj3")],                # «y vamos a aprender a identificar o señalar seres vivos, objetos»
        3: [(82.06 - LEAD, "dichtbij"),             # «Entonces, si yo quiero señalar estos dos objetos que están cerca … dit boek»
            (113.62 - LEAD, "ver"),                 # «Y ¿qué pasa cuando el objeto está lejos? … dat boek … die telefoon»
            (158.58 - LEAD, "dichtbij")],           # «Cerca, eh, dit boek, deze telefoon.»
        4: [(177.72 - LEAD, "dewoord"),             # «Cuando es un de woord … cambia por deze of die»
            (194.94 - LEAD, "hetwoord"),            # «Y si la palabra tenía un het, como het boek, es dit boek of dat boek»
            (206.70 - LEAD, "dewoord"),             # «De se convierte en deze en die,»
            (210.00 - LEAD, "hetwoord")],           # «y het se convierte en dit en dat.»
        5: [(S[5], "regel"),                        # the rule card from the start: «el pronombre sustituye al artículo»
            (226.86, "park"),                       # in the quiet 226.84–226.92 after «¿no?» (voiced to 226.80): «El libro se convierte en este libro o ese libro … het boek → dit boek of dat boek»
            (240.70 - LEAD, "sportschool")],        # «Y lo mismo con, con la otra forma.» (de-woord → deze / die)
        7: [(276.28, "spel"),                       # after the «-s» of «respuestas» (44 dB), before «Como»
            (285.68 - LEAD, "fiets"), (292.12 - LEAD, "pad"), (306.24 - LEAD, "museum"),
            (314.24 - LEAD, "tent"), (324.18 - LEAD, "puzzel")],
        9: [(356.68 - LEAD, "camera"),              # «Esto sería el artículo correcto, de camera»
            (366.83 - LEAD, "tekening"), (373.57 - LEAD, "bordspel"), (381.07 - LEAD, "boek"),
            (392.99 - LEAD, "training"), (403.23 - LEAD, "wandelroute"), (419.75 - LEAD, "film")],
        10: [(445.97 - LEAD, "hier"),               # «Por ejemplo … «Este parque de aquí…» … Dit park hier is fijn om te sporten»
             (473.18, "daar"),                      # after «deporte» (voiced to 473.12), quiet               # «Of die bibliotheek daar is fijn om te studeren»
             (486.47 - LEAD, None),                 # «En este caso, hier, aquí, daar, allí o allá … no existe en holandés» (DE TRUC)
             (522.13 - LEAD, "daar"),               # «a veces lo que hacemos es utilizar la palabra daar … Die daar»
             (550.57 - LEAD, None)],                # «pero vamos, que en holandés tenemos dit, die o deze en dat»
        12: [(588.71 - LEAD, "fiets"),              # «La primera oración sería: Met die fiets…»
             (606.93 - LEAD, "park"), (616.34 - LEAD, "podcast"), (628.19 - LEAD, "comics"),
             (639.07 - LEAD, "fotos"), (654.13 - LEAD, "film")],   # «Y la última oración: Heb je die film al gezien?»
        13: [(677.10, "obj1")],                     # in the silence after «con todo,» (677.00–677.34): «eh, hemos, eh, en esta
                                                    #   lección practicado con los pronombres dit, deze…» («eh» runs into «hemos»)
    }
    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for n, t in S.items():
        hl = HL.get(n, [])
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
    plan = {"raw": "../../.raw/m5l3-bruto/les3_sync.mp4", "slides": "../../.raw/render-m5l3",
            "out": "../../.raw/out/Modulo 5 - Leccion 3.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    talk = sum(max(0.0, min(b, x["end"]) - max(a, x["start"])) for a, b in keep for x in W)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * talk / kept:.0f} % of the kept time", file=sys.stderr)


if __name__ == "__main__":
    main()
