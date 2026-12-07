#!/usr/bin/env python3
"""Edit plan of M6 L6 «Uitspraak: ng en nk» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M6L6/plan.py ../../.raw/m6l6-bruto/scribe.json > lecciones/M6L6/plan.json   (from video/clases)
Source = ../../.raw/m6l6-bruto/les6_src.mp4: the raw, a real 30 fps and already in lip sync (D = 0, T0 = 0); the voice
energy is read from the same file. 527.2 s; «Hallo» starts 0.12 s, «Tot snel!» ends ~527.12 s (energy).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…de letters NG en NK.»); the card /
row / objective / sentence being read is highlighted (LEAD s before the word's real voice onset on the energy curve:
Scribe starts are up to 0.17 s late in the drills); slides change in the silence ~0.2 s after the real end of the last
word about the previous slide (energy, not Scribe), never inside a word. Voice ends / onsets bridge dips under 0.08 s
(the closure before a final k, the voiced /d/ before the vowel of «donker / drang / denk»).
A pronunciation lesson (as M5 L6): the gaps after each word she wants repeated are the student's time, so in the drills
(SLOW: the word lists on slides 3–5 and the word-by-word sentences on 6–7) only gaps of over 2.2 s of REAL silence
(energy, not the Scribe gap, which is off by up to 0.25 s either way) are shortened, to ~1.4 s of real silence; elsewhere silences over 1.3 s → ~0.65 s (0.35 s after the voice + 0.30 s before the next word,
both ends found on the energy curve, QUIET dB). After each WHOLE sentence («Después voy a pronunciar la frase entera
y me la repites») the student repeats the whole sentence (2.0–4.6 s long when she says it): that silence is kept whole,
and only shortened when it is longer than max(3.5 s, her sentence + 1 s) — only after sentence 1 (4.94 → 4.16 s of
real silence; the others are 2.28–4.66 s and stay whole).
Every cut is checked at the frame-grid time where lesson_video.py really cuts (it rounds source times to 30 fps).
Removed (teacher error that cuts cleanly; the exact words are next to the cut below):
  - 41.21–49.31 «En español lo solemos escribir con NK seguido por un O, A, OU o NQU.» — wrong: Spanish writes this
    sound with «nc» (banco, encantar) or «nqu» (aunque), never «nk». She really says «ene KA», not «ene CE»: the
    syllable after the n has a /k/ closure (44.04–44.10, ~61 dB, no frication) and an open /a/ (spectral peak
    ~1000 Hz), the same as her two other «NK» (37.7 / 60.2 s). The «EN ESPAÑOL» card on slide 3 states the correct
    rule ('nc' seguido de o, a, u / 'nqu') and is highlighted from «Miramos los ejemplos en español: banco…».
Left in (no clean cut, or not an error worth a jump):
  - «pero la solemos pronunciar con N» / «ahí también la pronunciamos como NG» («la» for «el NG»: run-on, tiny slip);
  - «Nos vemos en otra les.» (Dutch «les» in a Spanish sentence; the students know the word) — could be cut whole
    (519.64–521.44: 20 / 27 dB) if Rida prefers;
  - «No olvides de repasar» (should be «No olvides repasar»): «de» is glued to both neighbours (40 ms gaps).
No false starts, stutters or unintended repetitions in this raw: every «bank, bank / kleding, kleding» is the drill.
Slides: every deck slide is talked about, in order. Slide 4 starts in --espanol («En cambio, el sonido NG lo
escribimos tanto en español como en holandés con NG» = the card's «Lo solemos escribir con 'ng'»). Slide 7 arrives just before sentence 5 and starts in --zin5 (the
student's repetition of sentence 4 stays on slide 6 with --zin4); slide 8 (Wat heb je geleerd?) arrives 0.45 s
before «Oké, terminamos la clase aquí», after the student's repetition of sentence 8.
Deck vs audio (no blocker): slide 2's «EL RETO · Que se oiga la diferencia: bang ≠ bank», slide 5's LET OP «Con nk se
oye una k al final» and the Spanish translations on slides 6–7 are not said (deck additions, consistent with her);
slide 6 writes «de linker kamer», she reads «linker, linker kamer» and then «de linkerkamer» (both spellings exist)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the raw is in lip sync
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.00, 527.17   # «Hallo» rises at 0.12; «Tot snel!» quiet from ~527.12 (source 527.20 s)
LEAD = 0.3
QUIET = 42
SLOW = [(64.0, 83.0),       # slide 3: bank, bank, sofá … donker, donker, oscuro, oscura.
        (132.5, 148.5),     # slide 4: kledingkast, kledingkast … zingen, zingen, cantar. (not the gap after «cantar.»)
        (160.5, 165.5),     # slide 4: bang, ring, zing
        (178.0, 230.0),     # slide 5: the five ng / nk pairs
        (252.5, 498.0)]     # slides 6–7: the eight sentences, word by word and whole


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


def find(W, tok, t0, t1):
    for x in W:
        if t0 <= x["start"] < t1 and x["n"] == tok:
            return x
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def main():
    W = load(sys.argv[1])
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les6_src.mp4"))
    quiet3 = lambda t, d: all(db(t + d * i * 0.01) <= QUIET for i in range(3))

    def voice_end(x, nxt=None):
        """the real end of word x on the energy curve (Scribe ends can be early or late)"""
        lim = nxt["start"] if nxt else x["end"] + 1.0
        ve = x["end"]
        while db(ve) <= QUIET and db(ve - 0.01) <= QUIET and ve > max(x["start"], x["end"] - 0.3):
            ve -= 0.01
        while ve < lim - 0.1 and not quiet3(ve, 1):
            ve += 0.01
        while True:                    # a dip under 0.08 s (a stop closure, «bank» → k) is not the end of the word
            q = next((ve + i * 0.01 for i in range(1, 13) if db(ve + i * 0.01) > QUIET), None)
            if q is None or q >= lim - 0.1:
                return ve
            ve = q
            while ve < lim - 0.1 and not quiet3(ve, 1):
                ve += 0.01

    def voice_start(x, prv=None):
        """the real start of word x on the energy curve"""
        lim = prv["end"] if prv else x["start"] - 1.0
        vs = x["start"]
        while db(vs) <= QUIET and db(vs + 0.01) <= QUIET and vs < min(x["end"], x["start"] + 0.3):
            vs += 0.01
        while vs > lim + 0.1 and not quiet3(vs, -1):
            vs -= 0.01
        while True:                    # …nor its start: the voiced /d/ of «donker / drang / denk» comes 0.09–0.12 s
            q = next((vs - i * 0.01 for i in range(1, 13) if db(vs - i * 0.01) > QUIET), None)   # before the dip
            if q is None or q <= lim + 0.1:
                return vs
            vs = q
            while vs > lim + 0.1 and not quiet3(vs, -1):
                vs -= 0.01

    def f(tok, t0, t1):
        """highlights: LEAD s before the real voice onset (Scribe starts are 0.02–0.17 s late in the drills)"""
        x = find(W, tok, t0, t1)
        i = W.index(x)
        return voice_start(x, W[i - 1] if i else None)

    def after(tok, t0, t1):
        """slide change: ~0.2 s after the real end of the last word about the previous slide"""
        x = find(W, tok, t0, t1)
        i = W.index(x)
        return round(voice_end(x, W[i + 1] if i + 1 < len(W) else None) + 0.2, 2)

    def before(tok, t0, t1, lead):
        """slide change `lead` s before the real start of a word (the previous slide stays during the pause)"""
        x = find(W, tok, t0, t1)
        i = W.index(x)
        return round(voice_start(x, W[i - 1] if i else None) - lead, 2)

    # ---- manual cuts (raw time); both ends checked on the energy curve (printed below) ----
    manual = [(41.21, 49.31)]     # «En español lo solemos escribir con NK seguido por un O, A, OU o NQU.» (wrong: «nc»)
                                  #   → «El sonido NK lo pronunciamos como nk. | Miramos los ejemplos en español: banco…»
                                  #   «nk.» voice ends 40.86 (40 dB) → 41.21 = 0.35 s after (frame grid 41.200: 25 dB);
                                  #   «NQU.» tail ends 48.66; «Miramos» rises 49.61 → 49.31 = 0.30 s before it
                                  #   (grid 49.300: 26 dB). Kept: 0.65 s of silence.
    for a, b in manual:              # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
    cuts = list(manual)

    # the student repeats the WHOLE sentence after these words: the silence is the student's time
    sentences = [("de", 275.3, 275.5, "kledingkast", 277.5, 277.7),        # 1 De kleding hangt in de kledingkast.
                 ("denk", 308.7, 309, "is", 311.7, 312),                 # 2 Denk je dat de linkerkamer donker is?
                 ("een", 333.9, 334, "belangrijk", 335.6, 336),          # 3 Een lange bank is belangrijk.
                 ("de", 360.5, 360.7, "donker", 362.4, 362.5),           # 4 De gang is lang en donker.
                 ("het", 393.6, 393.7, "gang", 397.1, 397.2),            # 5 Het schilderij hangt boven de bank in de gang.
                 ("zing", 424.8, 424.9, "klank", 426.4, 426.5),          # 6 Zing je al lang deze klank?
                 ("ik", 456.5, 456.6, "drinken", 458.7, 458.8),          # 7 Ik voel de drang om drank te drinken.
                 ("het", 489.8, 489.9, "zinken", 493.8, 493.9)]          # 8 Het anker hangt enkel om niet te zinken.
    pause_after = {}                                    # Scribe end of the sentence's last word → student time (s)
    for t1, a0, a1, t2, b0, b1 in sentences:
        s, e = find(W, t1, a0, a1), find(W, t2, b0, b1)
        pause_after[e["end"]] = max(3.5, e["end"] - s["start"] + 1.0)

    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        ve, vs = voice_end(a, b), voice_start(b, a)
        if a["end"] in pause_after:                     # the student's repetition of the whole sentence
            want = pause_after[a["end"]]
            if vs - ve > want + 0.3:
                s0, e0 = ve + 0.4 + (want - 0.7) * 0.5, vs - 0.3 - (want - 0.7) * 0.5
                cuts.append((s0, e0))
                print(f"  sentence pause {ve:.2f}–{vs:.2f} ({vs - ve:.2f} s) → cut {s0:.2f}–{e0:.2f}: "
                      f"{db(grid(s0)):.0f} / {db(grid(e0)):.0f} dB", file=sys.stderr)
            else:
                print(f"  sentence pause {ve:.2f}–{vs:.2f} ({vs - ve:.2f} s): kept whole", file=sys.stderr)
            continue
        slow = any(x0 <= a["end"] < x1 for x0, x1 in SLOW)
        if (slow and vs - ve > 2.2) or (not slow and g > 1.3):    # drills: the REAL silence (energy), not Scribe's
            keep_gap = 1.4 if slow else 0.65
            extra = max(0.0, keep_gap - 0.65)
            s0, e0 = ve + 0.35 + extra * 0.6, vs - 0.30 - extra * 0.4   # keeps ~keep_gap s of real silence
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
    S = {
        2: after("nk", 13, 14),             # after «…de uitspraak van de letters NG en NK.» → «Wat ga je leren?»
        3: after("nk", 32.9, 33.0),          # after «…palabras y frases con esas letras NG y NK.» → «El sonido NK…»
        4: after("slank", 98.5, 99),        # after «Y al final: bank, denk, slank.» → «En cambio, el sonido NG…»
        5: after("zing", 164.5, 165),       # after «…como NG: bang, ring, zing.» → «Es importante saber la diferencia…»
        6: after("hundirse", 229, 230),     # after «Zinken, zinken, hundirse.» → «Ahora tengo para ti unas frases…»
        7: before("het", 365.5, 365.7, 0.45),   # the student repeats sentence 4 on slide 6 → «Het schilderij hangt…»
        8: before("oké", 498.5, 498.7, 0.45),   # the student repeats sentence 8 on slide 7 → «Oké, terminamos la clase aquí.»
        9: after("nk", 515.5, 516),         # after «…has pronunciado palabras y frases con las letras NG y NK.» → «Goed gedaan!»
    }
    HL = {
        2: [(f("vas", 18.5, 19) - LEAD, "obj1"),           # «Vas a aprender a entender la diferencia entre la pronunciación…»
            (f("además", 26.5, 27) - LEAD, "obj2")],       # «Además, vas a pronunciar palabras y frases con esas letras…»
        3: [(f("miramos", 49.5, 49.7) - LEAD, "espanol"),  # «Miramos los ejemplos en español: banco, encantar, aunque.»
                                                           #   (lands in the cut 41.21–49.31 → on the cut)
            (f("en", 57.4, 57.5) - LEAD, None),            # «En holandés lo solemos escribir con NK y nunca como NGK.»
            (f("bank", 65.9, 66.1) - LEAD, "bank"),        # «Miramos algunos ejemplos: bank, bank, sofá.»
            (f("links", 71.7, 71.9) - LEAD, "links"),      # «Links, links, izquierda.»
            (f("donker", 77.7, 77.8) - LEAD, "donker"),    # «Donker, donker, oscuro, oscura.»
            (f("en", 83.8, 83.9) - LEAD, None)],           # «En el holandés, el NK nunca se escribe al inicio…» (LET OP card)
        4: [(f("en", 100.6, 101.2) - LEAD, "espanol"),     # «En cambio, el sonido NG lo escribimos tanto en español como en
                                                           #   holandés con NG. Lo pronunciamos como ng: tango, sangre,
                                                           #   inglés. En español, a veces … ranking, parking, camping.»
                                                           #   (the card's «Lo solemos escribir con 'ng'…»: with the slide)
            (f("en", 127.5, 127.6) - LEAD, None),          # «En holandés también escribimos este sonido con NG:»
            (f("kledingkast", 132.6, 132.7) - LEAD, "kledingkast"),   # «kledingkast, kledingkast, armario.»
            (f("gang", 139.1, 139.3) - LEAD, "gang"),      # «Gang, gang, pasillo.»
            (f("zingen", 144.7, 144.9) - LEAD, "zingen"),  # «Zingen, zingen, cantar.»
            (f("el", 150.3, 150.4) - LEAD, None)],         # «El sonido NG nunca se escribe al inicio…» (LET OP card)
        5: [(f("bang", 178.2, 178.3) - LEAD, "bang"),      # «bang, bang, asustado. Bank, bank, sofá.»
            (f("drang", 188.7, 188.8) - LEAD, "drang"),    # «Drang, drang, impulso. Drank, drank, bebida.»
            (f("stang", 199.0, 199.1) - LEAD, "stang"),    # «Stang, stang, barra. Stank, stank, mal olor.»
            (f("engel", 209.0, 209.2) - LEAD, "engel"),    # «Engel, engel, ángel. Enkel, enkel, tobillo o solo.»
            (f("zingen", 220.4, 220.5) - LEAD, "zingen")], # «Zingen, zingen, cantar. Zinken, zinken, hundirse.»
        6: [(f("de", 253.1, 253.2) - LEAD, "zin1"),        # «De, kleding, kleding, hangt, hangt…»
            (f("denk", 283.3, 283.4) - LEAD, "zin2"),      # «Denk, denk je dat de linker, linker kamer…»
            (f("een", 315.2, 315.3) - LEAD, "zin3"),       # «Een lange, lange bank, bank…»
            (f("de", 339.4, 339.5) - LEAD, "zin4")],       # «De gang, gang is lang, lang en donker, donker.»
        7: [(f("het", 365.5, 365.6) - LEAD, "zin5"),       # «Het schilderij hangt, hangt boven de bank…» (with the slide)
            (f("zing", 402.2, 402.3) - LEAD, "zin6"),      # «Zing, zing je al lang, lang deze klank, klank?»
            (f("ik", 430.2, 430.3) - LEAD, "zin7"),        # «Ik voel de drang, drang om drank, drank…»
            (f("het", 461.6, 461.7) - LEAD, "zin8")],      # «Het anker, anker hangt, hangt enkel, enkel…»
        8: [(f("has", 504.6, 504.7) - LEAD, "obj1"),       # «Has aprendido a entender la diferencia entre la pronunciación…»
            (f("y", 511.5, 511.6) - LEAD, "obj2")],        # «y has pronunciado palabras y frases con las letras NG y NK.»
    }
    WITH_SLIDE = {4, 7}              # she reads its first card / sentence as soon as it is up: start in that state
    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for k, t in S.items():
        hl = HL.get(k, [])
        if hl and (hl[0][0] - t < 0.1 or k in WITH_SLIDE):   # the first highlight comes with the slide: no flash of the plain slide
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
    for s in shots[1:]:                               # a switch 1–6 frames after a jump cut, or inside a cut, goes ON
        for (p, q), (a, b) in zip(keep, keep[1:]):    # the cut (one change, not a cut and then a highlight flicker)
            if q <= s["t"] <= a + 0.2 and abs(s["t"] - grid(a)) > 1e-6:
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
        print(f"  slide {k} at {t:.2f} ({db(t):.0f} dB)", file=sys.stderr)
        if db(t) > QUIET:
            print(f"  slide {k} change at {t:.2f} is on voice ({db(t):.0f} dB)", file=sys.stderr)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if db(s["t"]) > QUIET and not any(abs(s["t"] - grid(a)) < 1e-6 for a, b in keep):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({db(s['t']):.0f} dB)", file=sys.stderr)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m6l6-bruto/les6_src.mp4", "slides": "../../.raw/render-m6l6",
            "out": "../../.raw/out/Modulo 6 - Leccion 6.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
