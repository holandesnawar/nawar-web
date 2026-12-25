#!/usr/bin/env python3
"""Edit plan of M7 L2 «Ik heb pijn» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M7L2/plan.py .raw/m7l2-bruto/scribe.json > lecciones/M7L2/plan.json   (from video/clases)
Source = ../../.raw/m7l2-bruto/les2.mp4: the raw, a real 30 fps (17760 frames, 592.0 s) and already in lip sync (D = 0).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…dat je pijn hebt.»); the card /
row / objective being read is highlighted (LEAD s before the word; the plain slide when nothing specific is said);
slides change in the silence 0.15–0.4 s after the last word about the previous slide, except the answer slides
(Nakijken: 4, 6, 9, 14, 16, 18), which arrive ~0.35 s before she starts correcting, so the question and its pause
show the exercise without answers.
Silences over 1.3 s → ~0.65 s of real silence: the voice end / start are found on the energy curve (QUIET dB; Scribe
word ends can be early or late; the gap is measured on Scribe and on the energy, so a late Scribe end cannot hide a
> 1.3 s silence, e.g. «simples.» 35.67–37.09) and the cut leaves 0.35 s after the voice + 0.30 s before the next word. Every cut is
checked at the frame-grid time where lesson_video.py really cuts (it rounds source times to 30 fps).
The student's time (guion.md «Equivocaciones y cosas a cortar»), kept whole when ≤ 3.8 s, else cut to ~3.5 s:
  «Ik heb pijn aan mijn…» (3.4 s, slide 3), «Ik heb pijn in mijn…» (3.1 s, slide 5), «¿Cuál es?» (2.8 s, slide 13),
  «Mijn oren doen ook pijn.» (2.96 s, slide 15) and «Pon el vídeo en pausa para escribir o decir una frase por foto.»
  (2.5 s of real silence, slide 17) are kept whole; «…con la parte del cuerpo de la clase anterior.» (5.2 s of
  silence, slide 8) → 3.5 s. She does not say «pausa» in the first five, but they are the beat between the task and
  its answers (the deck says «PAUZEER DE VIDEO» on 3, 5, 8, 13, 15 and 17).
Not a pronunciation lesson: the 1.0–1.9 s gaps between the answers on 18 / 19 («Ik heb pijn aan mijn knie. | Ik heb
last van mijn knie. | Mijn knie doet pijn.») are her pacing → the normal rule (> 1.3 s → ~0.65 s).
Removed by hand: nothing. The raw is clean (guion.md: no false starts, self-corrections or unintended repetitions).
  The optional cut «en otra les» in «Tú y yo nos vemos en otra les. Doei.» does not cut cleanly: «vemos en otra les»
  is one breath (≥ 53 dB from 589.26 to 590.42, no dip at the end of «vemos»), so it stays (a minor slip).
  Intended repetitions kept: «Waar heb je pijn?» ×2 (351 / 353, the second with its translation), «Waar heb je last
  van?» ×2 (367 / 370).
  Content errors (guion.md «Errores de contenido») are all left in the audio: the deck already writes them correctly
  («misselijk» = tengo náuseas on 14; «Me duele la cabeza / Me duelen los ojos» on 11; «la expresión pijn hebben» on 7;
  «Mijn … doet/doen pijn» on 2 / 20), and the outline cuts none of them. Scribe's «Holandés Now» is «Holandés Nawar».
Scribe starts some words in the silence before them («Ik» 200.58–205.92 after the 5.2 s pause, «¿Miramos»
498.33–501.51 after «Pon el vídeo en pausa…», and several «Ik» / «Waar» after a pause); fix_starts() moves them to the
voice onset, so the gap logic and the highlights use the real start.
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next
silence; a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to 0.2 s before a cut
waits for the next piece. A slide starts directly in its first highlight state when that highlight would come
< 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash).
Deck keys used: 2 obj1/obj2 · 4 schouder/knie/enkel · 6 hoofd/rug/buik/longen · 7 aan, been, arm, voet, in, hart, maag,
hoofd, nota · 8 uitleg · 9 oog/kies/teen · 10 aan/in/last (the three sentences), regla («con cada frase … ik … mijn»
through «En el español no usamos el posesivo…»), plain for «Mira cómo se traducen estas frases literalmente…», lit1/lit2 · 11 estructura (opens in it: «Por suerte … se parece mucho al
español. En el español podemos decir … me duele la cabeza … mijn, parte del cuerpo, doet pijn»), hoofd, schouder, sinme («Como ya hemos dicho que es mi cabeza…» through
«…diapositiva anterior»), plural (one wrapper for the ogen / longen rows, from «Tanto como en el español…») · 12
pijn/last · 13 and 15 dokter/patient, then plain for the question and the pause · 14 buik, misselijk, darmen, maag ·
16 keel, borst, neus, oren, fout (g1 / g2 = verkouden, hoesten · niezen: she never glosses them, not used) · 17
preguntas, plain for «Aquí ves cinco imágenes.», enkelvoud, meervoud, recordatorio, then plain from «Pon el vídeo en pausa…» · 18 knie/maag/pols · 19 nota
(«Recuerda que … doen en vez de doet»; on the 43 dB dip after «plural.», no silence there), voeten, spieren · 20 goed, obj1, obj2, repasa · 21 doei.
Slide 3 / 5 have no keys (plain during the task); 8 goes back to plain after «…de la clase anterior.» for the pause."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the raw is in lip sync
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.0, 592.0     # «Hallo» 0.20 (voice from ~0.20, ≤ 24 dB before); «Doei.» voice ends ~591.95, source ends 592.0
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

    def db(t):
        seg = a[max(0, int(t * 16000) - 160):int(t * 16000) + 160]
        return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1) if len(seg) else 0.0
    return db


def grid(t):
    """raw time where lesson_video.py really cuts: it rounds the SOURCE time (t - T0) to the 30 fps grid"""
    return round((t - T0) * 30) / 30 + T0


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


def fix_starts(W, db):
    """a word Scribe starts in silence (> 0.3 s before any voice, e.g. «Ik» 200.58–205.92) starts at the voice onset"""
    for x in W:
        if x["end"] - x["start"] <= 0.9:
            continue
        t = x["end"] - 0.02                           # the voiced stretch that ends the word, back to its onset
        while db(t - 0.01) > QUIET and t > x["start"]:
            t -= 0.01
        if t - x["start"] > 0.6 and all(db(t - 0.02 - i * 0.01) <= QUIET for i in range(40)):   # ≥ 0.4 s of silence before
            print(f"  start of «{x['text']}» {x['start']:.2f} → {t - 0.05:.2f} (voice from {t:.2f})", file=sys.stderr)
            x["start"] = round(t - 0.05, 2)


def main():
    W = load(sys.argv[1])
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les2.mp4"))
    fix_starts(W, db)
    f = lambda tok, t0, t1: first(W, tok, t0, t1)

    def voice_end(t):
        """the real end of the voice around a Scribe word end: first point with 3 quiet windows (max +0.5 s)"""
        t0 = t
        while not all(db(t + i * 0.01) <= QUIET for i in range(3)) and t < t0 + 0.5:
            t += 0.01
        return t

    def voice_start(t):
        """the real voice onset of a word Scribe starts at t (it can be a bit early or late)"""
        s = t
        if db(s) > QUIET:                             # already on voice: back to where it rises
            while db(s - 0.01) > QUIET and s > t - 0.3:
                s -= 0.01
        else:                                         # still quiet: forward to where it rises
            while db(s) <= QUIET and s < t + 0.3:
                s += 0.01
        return s

    # ---- manual cuts (raw time) ----
    manual = []                   # none: the raw is clean; «en otra les» does not cut cleanly (see docstring)
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {end_of(W, "mijn", 65.5, 66.5): "«Ik heb pijn aan mijn…» (slide 3, the task)",
              end_of(W, "mijn", 95, 96): "«Ik heb pijn in mijn…» (slide 5, the task)",
              end_of(W, "anterior", 200, 200.1): "«…de la clase anterior.» (slide 8, the task)",
              end_of(W, "es", 407.6, 407.7): "«¿Cuál es?» (slide 13)",
              end_of(W, "pijn", 448, 448.1): "«Mijn oren doen ook pijn.» (slide 15)",
              end_of(W, "foto", 498, 498.1): "«Pon el vídeo en pausa para escribir o decir una frase por foto.» (slide 17)"}
    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        if any(abs(a["end"] - p) < 0.01 for p in pauses):
            if g > 3.8:
                s0, e0 = a["end"] + 0.4, b["start"] - 3.1
                cuts.append((s0, e0))
                print(f"  pause {a['end']:.2f}–{b['start']:.2f} ({g:.2f} s) → cut {s0:.2f}–{e0:.2f}: "
                      f"{db(grid(s0)):.0f} / {db(grid(e0)):.0f} dB", file=sys.stderr)
            else:
                print(f"  pause {a['end']:.2f}–{b['start']:.2f} ({g:.2f} s) kept whole", file=sys.stderr)
            continue
        if g > 1.0:                                    # measured on Scribe AND on the energy: a late Scribe end can hide a
            ve, vs = a["end"], b["start"]              # > 1.3 s silence («simples.» 35.82, voice ends 35.67: 1.28 vs 1.42 s)
            while db(ve) <= QUIET and db(ve - 0.01) <= QUIET and ve > max(a["start"], a["end"] - 0.3):
                ve -= 0.01
            while db(vs) <= QUIET and db(vs + 0.01) <= QUIET and vs < min(b["end"], b["start"] + 0.3):
                vs += 0.01
            while vs - ve > 0.1 and not all(db(ve + i * 0.01) <= QUIET for i in range(3)):
                ve += 0.01
            while vs - ve > 0.1 and not all(db(vs - i * 0.01) <= QUIET for i in range(3)):
                vs -= 0.01
            if g <= 1.3 and vs - ve <= 1.3:
                continue
            s0, e0 = ve + 0.35, vs - 0.30              # keeps ~0.65 s of real silence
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

    def change(prev_end, next_start):
        """slide change in the silence: ~0.25 s after the real end of the last word, at least 0.1 s before the next"""
        ve = voice_end(prev_end)
        return round(max(ve + 0.12, min(ve + 0.25, voice_start(next_start) - 0.1)), 2)

    def answers(next_start):
        """answer slide (Nakijken): ~0.35 s before she starts correcting (the pause stays on the question slide)"""
        return round(voice_start(next_start) - 0.35, 2)

    def after(word_end):
        """back to the plain slide in the silence after a sentence (~0.25 s after the real voice end)"""
        return round(voice_end(word_end) + 0.25, 2)

    # ---- slides (raw time of the change) ----
    S = {
        2: change(end_of(W, "hebt", 11, 11.5), f("wat", 12.5, 13)),                # «…dat je pijn hebt.» → «Wat ga je leren?»
        3: change(end_of(W, "simples", 35.3, 35.9), f("primero", 37, 37.2)),       # «Primero, un poco de repaso…» (task, no answers)
        4: answers(f("ahora", 69.7, 69.8)),                                        # after the pause: «Ahora te doy las respuestas:»
        5: change(end_of(W, "tobillo", 84.5, 84.7), f("y", 86, 86.2)),             # «Y ahora termina esta frase cuatro veces…»
        6: answers(f("y", 98.9, 99)),                                              # after the pause: «Y ahora las respuestas:»
        7: change(end_of(W, "pulmones", 120, 120.1), f("como", 121.7, 121.8)),     # «Como ya indiqué … "pijn aan" y "pijn in"»
        8: change(end_of(W, "así", 182.9, 183.1), f("vamos", 184.7, 184.9)),       # «Vamos a ver una frase más: Ik heb last van»
        9: answers(f("ik", 205, 206)),                                             # after the pause: «Ik heb last van mijn oog»
        10: change(end_of(W, "pie", 219, 219.1), f("estas", 222.4, 222.5)),        # «Estas tres frases indican…»
        11: change(end_of(W, "espalda", 274, 274.1), f("por", 276.3, 276.4)),      # «Por suerte … mijn, parte del cuerpo, doet pijn»
        12: change(end_of(W, "duelen", 338.9, 339), f("claro", 340.1, 340.2)),     # «Claro que no vas a estar gritando…»
        13: change(end_of(W, "pasa", 375, 375.1), f("con", 377, 377.1)),           # «Con estas frases vamos a hacer una tarea.»
        14: answers(f("es", 410.7, 410.8)),                                        # after the pause: «Es la foto de la barriga, de buik.»
        15: change(end_of(W, "maag", 422.9, 423), f("otra", 424.7, 424.8)),        # «Otra vez la misma tarea y esta vez varias…»
        16: answers(f("goed", 451.2, 451.3)),                                      # after the pause: «Goed gedaan. Estas fotos son correctas…»
        17: change(end_of(W, "rug", 467.2, 467.3), f("vale", 469.4, 469.5)),       # «Vale, ahora te toca a ti escribir frases…»
        18: answers(f("miramos", 499, 501)),                                       # after the pause: «¿Miramos algunas respuestas…?»
        19: change(end_of(W, "pijn", 530.9, 531), f("y", 533.2, 533.3)),          # «Y ahora las fotos en plural.»
        20: change(end_of(W, "pijn", 561.2, 561.3), f("ya", 563.7, 563.8)),        # «Ya hemos llegado al final de la clase.»
        21: change(end_of(W, "más", 587.5, 587.6), f("tú", 588.5, 588.6)),        # «Tú y yo nos vemos en otra les. Doei.»
    }
    HL = {
        2: [(f("vas", 15, 16) - LEAD, "obj1"),                     # «Vas a aprender a entender y usar frases como…»
            (f("también", 27.6, 27.7) - LEAD, "obj2")],            # «También vas a aprender a entender expresiones breves…»
        4: [(f("ik", 71, 73) - LEAD, "schouder"),                  # «Ik heb pijn aan mijn schouder, hombro.»
            (f("ik", 76, 77.6) - LEAD, "knie"),                    # «… knie, rodilla.»
            (f("ik", 81.3, 81.4) - LEAD, "enkel")],                # «… enkel, tobillo.»
        6: [(f("ik", 101.2, 101.4) - LEAD, "hoofd"),
            (f("ik", 104.9, 106.5) - LEAD, "rug"),
            (f("ik", 110.8, 112.2) - LEAD, "buik"),
            (f("ik", 115.4, 117) - LEAD, "longen")],
        7: [(f("normalmente", 136.2, 136.4) - LEAD, "aan"),        # «Normalmente, "pijn aan" lo usamos … una herida visible.»
            (f("ik", 147.2, 147.4) - LEAD, "been"),
            (f("ik", 150, 150.2) - LEAD, "arm"),
            (f("ik", 151.9, 153.3) - LEAD, "voet"),
            (f("en", 155.5, 155.7) - LEAD, "in"),                  # «En cambio, "pijn in" se suele usar … puede ver.»
            (f("ik", 167, 167.2) - LEAD, "hart"),
            (f("ik", 169, 170.5) - LEAD, "maag"),
            (f("ik", 172, 173.4) - LEAD, "hoofd"),
            (f("pero", 176.9, 177.1) - LEAD, "nota")],             # «Pero no te preocupes, los holandeses no son superestrictos…»
        8: [(f("también", 189.3, 189.4) - LEAD, "uitleg"),         # «También indica … "me molesta". Otra vez tienes que terminar…»
            (after(end_of(W, "anterior", 200, 200.1)), None)],     # the pause: plain (the three photos, none dimmed)
        9: [(f("ik", 205, 206) - LEAD, "oog"),
            (f("ik", 209.3, 211.2) - LEAD, "kies"),
            (f("ik", 214.3, 215.9) - LEAD, "teen")],
        10: [(f("ik", 227.8, 227.9) - LEAD, "aan"),                # «Ik heb pijn aan mijn…»
             (f("ik", 229.9, 230.1) - LEAD, "in"),                 # «Ik heb pijn in mijn…»
             (f("ik", 232, 232.1) - LEAD, "last"),                 # «Ik heb last van mijn…»
             (f("como", 234.9, 235) - LEAD, "regla"),              # «Como tal vez has visto, con cada frase … ik … mijn. … En el
                                                                   #   español no usamos el posesivo…»
             (f("mira", 258.5, 258.6) - LEAD, None),              # «Mira cómo se traducen estas frases literalmente…»: both rows, plain
             (f("ik", 262.5, 264) - LEAD, "lit1"),                 # «Ik heb pijn aan mijn been. Yo tengo dolor a mi pierna.»
             (f("hij", 268.8, 268.9) - LEAD, "lit2")],             # «Hij heeft last van zijn rug. Él tiene molestias de su espalda.»
        11: [(f("en", 282.5, 282.6) - LEAD, "estructura"),         # «En el español podemos decir … "me duele la cabeza" … "mijn",
                                                                   #   parte del cuerpo, "doet pijn"»
             (f("mijn", 301.9, 302) - LEAD, "hoofd"),              # «Mijn hoofd doet pijn. Mi cabeza duele.»
             (f("mijn", 305.5, 307) - LEAD, "schouder"),           # «Mijn schouder doet pijn. Mi hombro duele.»
             (f("como", 310.5, 310.6) - LEAD, "sinme"),            # «Como ya hemos dicho que es mi cabeza … no hace falta indicar
                                                                   #   que me duele a mí. … diapositiva anterior.»
             (f("tanto", 323.7, 323.8) - LEAD, "plural")],         # «Tanto como en el español, el verbo cambia al plural…» + ogen / longen
        12: [(f("waar", 351, 352.7) - LEAD, "pijn"),               # «Waar heb je pijn? Waar heb je pijn, … ¿Qué te duele?»
             (f("también", 365.5, 365.6) - LEAD, "last")],         # «También te puede preguntar: Waar heb je last van? …»
        13: [(f("waar", 394.5, 394.6) - LEAD, "dokter"),           # «Waar heb je last van? Waar heb je pijn?»
             (f("ik", 398.7, 398.8) - LEAD, "patient"),            # «Ik ben misselijk. … en mijn maag doet pijn.»
             (f("cuál", 407.3, 407.4) - LEAD, None)],              # «¿Cuál es?» + the pause: plain (the four photos)
        14: [(f("es", 410.7, 410.8) - LEAD, "buik"),               # «Es la foto de la barriga, de buik.»
             (f("el", 413.8, 413.9) - LEAD, "misselijk"),          # «El paciente también dice que está mareado, ik ben misselijk,»
             (f("y", 418.2, 418.3) - LEAD, "darmen"),              # «y que le duelen los intestinos, de darmen,»
             (f("y", 421.5, 421.6) - LEAD, "maag")],               # «y el estómago, de maag.»
        15: [(f("waar", 431.9, 432) - LEAD, "dokter"),
             (f("ik", 435.8, 435.9) - LEAD, "patient"),            # «Ik ben verkouden. … Mijn oren doen ook pijn.»
             (after(end_of(W, "pijn", 448, 448.1)), None)],        # the pause: plain (the six photos)
        16: [(f("de", 454.8, 454.9) - LEAD, "keel"),               # «Goed gedaan. Estas fotos son correctas. De keel,»
             (f("de", 456.3, 456.4) - LEAD, "borst"),
             (f("de", 458, 458.1) - LEAD, "neus"),
             (f("en", 459.4, 459.5) - LEAD, "oren"),
             (f("no", 461.6, 461.7) - LEAD, "fout")],              # «No son correctas estas fotos a la derecha. Son de knie y de rug.»
        17: [(f("waar", 473.8, 473.9) - LEAD, "preguntas"),        # «Waar heb je last van? Waar heb je pijn?»
             (f("aquí", 476.6, 476.7) - LEAD, None),              # «Aquí ves cinco imágenes.»: plain (all five)
             (f("las", 479.1, 479.2) - LEAD, "enkelvoud"),         # «Las primeras tres son en singular, enkelvoud,»
             (f("y", 482.3, 482.4) - LEAD, "meervoud"),            # «y las últimas dos en plural, meervoud. Así que … otra forma del verbo.»
             (f("a", 488.5, 488.6) - LEAD, "recordatorio"),        # «A la derecha ves como recordatorio las frases…»
             (f("pon", 494.3, 494.4) - LEAD, None)],               # «Pon el vídeo en pausa…» + the pause: plain
        18: [(f("ik", 505.4, 505.5) - LEAD, "knie"),               # each photo with its three answers
             (f("ik", 514.3, 514.4) - LEAD, "maag"),
             (f("ik", 523.6, 523.7) - LEAD, "pols")],
        19: [(f("recuerda", 535, 536) - LEAD, "nota"),             # «Recuerda que … requieren doen en vez de doet…» (she runs
                                                                   #   «plural. Recuerda» on: the switch goes on the 43 dB dip
                                                                   #   between the two words, 535.11 — the one «on voice» notice)
             (f("ik", 544.5, 544.6) - LEAD, "voeten"),
             (f("ik", 554.2, 554.3) - LEAD, "spieren")],
        20: [(f("goed", 565, 566.5) - LEAD, "goed"),               # «Ya hemos llegado al final de la clase. Goed gedaan.»
             (f("has", 567, 567.1) - LEAD, "obj1"),                # «Has aprendido a entender y usar frases como…»
             (f("también", 577.4, 577.5) - LEAD, "obj2"),          # «También has entendido expresiones breves…»
             (f("no", 584.8, 584.9) - LEAD, "repasa")],            # «No olvides repasar lo aprendido y practicar más.»
        21: [(f("doei", 591.4, 591.5) - LEAD, "doei")],            # «Doei.»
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

    OPEN_IN_HL = {11}        # 11: «Por suerte … se parece mucho al español» already reads the estructura box («Se parece al español…»)
    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for k, t in S.items():
        hl = HL.get(k, [])
        # the first highlight comes with the slide: no 1–2 frame flash of the plain slide, nor a < 0.5 s one in which
        # nothing is said
        if hl:
            th = hl[0][0]
            dt = out_time(th) - out_time(t)
            silent = not any(t < x["start"] < th + LEAD for x in W)
            if dt < 0.1 or (silent and dt < 0.5) or k in OPEN_IN_HL:
                shots.append({"t": t, "img": f"slide-{k:02d}--{hl[0][1]}.png", "layout": "slot"})
                hl = hl[1:]
            else:
                shots.append({"t": t, "img": f"slide-{k:02d}.png", "layout": "slot"})
        else:
            shots.append({"t": t, "img": f"slide-{k:02d}.png", "layout": "slot"})
        for th, key in hl:
            shots.append({"t": max(th, t + 0.05), "img": f"slide-{k:02d}--{key}.png" if key else f"slide-{k:02d}.png", "layout": "slot"})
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
    for s in shots[1:]:                               # a switch inside a cut, or 1–6 frames after it, goes ON the cut
        for (a0, b0), (a, b) in zip(keep, keep[1:]):  # (one change, not a jump and then a highlight flicker)
            if b0 < s["t"] <= a + 0.2:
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
        print(f"  slide {k:2d} at {t:7.2f} ({db(t):.0f} dB)", file=sys.stderr)
        if db(t) > QUIET:
            print(f"  slide {k} change at {t:.2f} is on voice ({db(t):.0f} dB)", file=sys.stderr)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if db(s["t"]) > QUIET and not any(abs(s["t"] - grid(a)) < 1e-6 for a, b in keep):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({db(s['t']):.0f} dB)", file=sys.stderr)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m7l2-bruto/les2.mp4", "slides": "../../.raw/render-m7l2",
            "out": "../../.raw/out/Modulo 7 - Leccion 2.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
