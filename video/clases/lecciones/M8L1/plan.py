#!/usr/bin/env python3
"""Edit plan of M8 L1 «Vervoer en onderweg» from the transcript (Scribe, word times on the source's time base).
   python3 -I lecciones/M8L1/plan.py .raw/m8-src/m8l1.scribe.json > lecciones/M8L1/plan.json   (from video/clases)
Source = ../../.raw/m8-src/m8l1.mov: 1280×720, a real 30 fps (20941 frames, 698.03 s), ALREADY lip-synced and joined
(les1, one part, audio delayed 0.25 s), so D = 0 and T0 = 0 here. Energy from the source (cache m8l1.a16.raw next to it).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until the topic sentence ends: «…En esta
lección vamos a hablar de los medios de transporte y vas a aprender un vocabulario … cuando estás de viaje.»); the
card / row / objective being read is highlighted (LEAD s before the word; the plain slide when nothing specific is
said, i.e. title and subtitle, or a recap of two rows); slides change in the silence 0.15–0.4 s after the last word
about the previous slide (0.25 s; 0.15 s when the silence is short), measured after the real end of the sound (voice
end on the energy curve, then any final /s/ still running above 3.5 kHz: HISS), except the answer slides (Nakijken: 6,
11, 14), which arrive ~0.35 s before she starts correcting, so the task and its pause show the exercise without
answers. A change that falls in the last 0.2 s kept before a jump cut waits for the cut.
Silences over 1.3 s → ~0.65 s of real silence (voice end / start on the energy curve, QUIET dB; 0.35 s after the voice
+ 0.30 s before the next word), checked at the frame-grid time where lesson_video.py really cuts.
DRILL (Rida: where she names words / sentences for the student to repeat, gaps keep ~1.2 s, as in M7 L3): the
vocabulary of slides 3 and 4 (each word twice + its translation; the 3 card says «Escucha cada palabra dos veces y
repítela»), the sentences of slides 7–9 (each said twice + translation) and the verbs of slide 12. The silences into
and out of each block (slide changes) follow the normal rule, and so does a pause in the middle of a sentence inside a
drill (the previous word ends without punctuation: «"De reis duurt [2.0 s] tien minuten."»). The answer lists (6, 11,
14) are not drills: she does not ask to repeat them.
The student's time: «…puedes pausar el vídeo y vamos a ver las respuestas juntos.» (slide 5) is followed by 3.88 s
(Scribe) → cut to 3.5 s; the tasks of slides 10 («Aquí tienes que rellenar los huecos con las palabras correctas.»,
3.18 s) and 13 («…tienes que rellenar los huecos otra vez.», 2.72 s) are kept whole (≤ 3.8 s): she does not say
«pausa» there, but it is the only beat between the task and the answers, and the slide shows the exercise without
answers during it.
Removed by hand (all between silences, cut points on the energy curve, dB printed at the frame grid; `manual` in main()):
  · 40.92–57.56 (slide 2): two failed takes of objective 3 («y vas a tener … durante situaciones en tu viajes.» and
    «Y vas a tener … durante situaciones--»); the third take stays and obj3 lights on the jump.
  · 210.24–216.89 (slide 4): «Y aquí la, la segunda T suena más como entre una T y una S, es TS,» (self-correction and
    a wrong rule: the t of station is an s / sj) → «…significa la estación. | Het station.»
  · 260.59–267.19 (slide 5): false start «Tengo aquí un pequeño ejercicio para hablar que--» (with the 3.3 s before).
  · 351.19–353.17 (slide 7): the filler «Eh,» alone before «y para preguntar…» (~1.2 s drill silence kept after
    «Bij welke halte moet ik uitstappen?»; the cut ends past the decay of «Eh», 0.05 s before «y»).
  · 478.13–478.63 (slide 9): repetition «om significa a, | a las 10:00» (silence on both sides of the first «a,»).
  · 538.06–546.79 (slide 12): false start «Algunos verbos de mov--» (with the 7.5 s before; «mov--» trails off to
    ~546.70, so the cut ends 0.13 s before «algunos»; the soft end of «cuenta.» runs to ~537.55, slide 12 at ~537.80).
  · 549.12–551.08 (slide 12): false start «eh, que pueden ser releva--».
  · 602.34–605.02 (slide 12): repetition «Em, luego también,» (~1.05 s kept after the drill word «wandelen»).
  · 621.25–626.21 (slide 12 → 13): the 6.1 s silence after the soft «aankomen» (to ~620.90), by hand.
  · 642.08–643.34 (slide 14): «met de fiets» in «Ik fiets elke dag naar school met de fiets.» (not in the answer, and
    it doubles «fiets»); «school» ends ~642.03, «met» starts ~642.12, ≤ 19 dB between.
  · 669.03–672.04 (slide 15): self-correction «No olvides practicar con estos--».
  · 680.80–684.80 (slide 15 → 16): the filler «Em,» alone between sentences (digital silence around it).
  Not cut (not clean: no silence around them): «en la-- de la palabra» (182.89–183.27, the H of halte: «la--» runs
  into «de» at ≥ 39 dB), the fillers «Eh, puedes» (37.5), «Eh, y ten en cuenta» (124.9), «Eh, si quieres» (305.6),
  «Eh, rijden» (554.7), «Em, entonces» (579.3), «Em, para andar» (587.6), «em, y nos vemos» (689.5) and the ones inside
  sentences. The rest is her content (the e of halte / file «como E», the u of bus «como E» at 97.5–104.9, ui «como EU»:
  approximations of the sounds for Spanish speakers, left).
Deck keys used: 2 obj1 (opens in it), obj2 («Eh, puedes comprender…»), obj3 · 3 plain for «Empezamos con los medios de
transporte … vervoermiddelen.», articulo («Y fíjate también en qué artículo lleva cada palabra.»), metro (from
«Primero,»), trein, bus, boot, fiets, auto, vliegtuig · 4 plain for «Algunas palabras que puedes usar cuando estás en
camino», halte (from «son»), station, ticket, file, stoplicht, perron, ov (row, also for «esa abreviación OV…») · 5 plain
(task + pause) · 6 plain for «Aquí tienes las respuestas:», A–F · 7 plain for «Algunas frases … o durante tu viaje.»,
regla («Eh, si quieres preguntar cómo llego a o dónde encuentro, puedes decir: Hoe kom ik bij?»), hoe («Por ejemplo:»),
waar, uit («Si estás en el autobús…»), halte (from «O ¿en qué parada tengo que bajarme?», the row's Spanish), gaat ·
8 vraag (opens in it: «Para preguntar cuánto tiempo dura el viaje…»), uu («Y fíjate aquí que ese U doble…»), 10 («Y
como respuesta…»), half, twee, onderweg · 9 hoelaat (opens in it), wanneer, om10 («Y como respuesta…»), om6, plain for
«Significa, eh, que el tren sale a las 10:00 o a las 6:00.», over10, overhalf, omover («Entonces, esas dos
palabritas…») · 10 plain (task + its 3.2 s) · 11 plain for «Y vamos a ver las respuestas juntos.», q1–q10, traduce
· 12 plain for «algunos verbos de movimiento, que pueden ser relevantes…», rijden, varen, n («Y fíjate que muchas veces
esa N al final…»), plain for «Em, entonces, rijden y varen.», instappen, uitstappen, lopen, wandelen, lopen («Y lopen es
más andar en general»), wandelen, fietsen, vertrekken, aankomen, plain for «Entonces, vertrekken, aankomen.» · 13 plain
(task + its 2.7 s) · 14 plain for «Y las respuestas:», v1–v5, traduce · 15 plain for «Esta fue la lección. Espero que te
haya gustado…» (the objectives are not read), pie («no olvides practicar con estas palabras…») · 16 ejercicios (opens
in it: «y si quieres practicar más, también puedes volver a hacer los ejercicios,»), volgende («em, y nos vemos en la
próxima lección.»), doei («Chao.»).
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next
silence (and off the soft tail of the previous word, measured with tail(): ≤ TAIL dB and no /s/ above 3.5 kHz); a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut,
and one up to 0.2 s before a cut waits for the next piece. A slide starts directly in its first highlight state when
that highlight would come < 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash).
Every deck slide is talked about (none skipped)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the source is already in lip sync (les1 audio delayed 0.25 s when it was joined)
T0 = -D                     # source AUDIO time at the source's t = 0
START, END = 6.75, 693.30   # «Hoi» 7.03 (voice from ~7.02, digital silence before); «Chao.» has decayed by ~693.10 (digital
                            #   silence from ~693.26; she reaches for the camera at ~694.4; the source ends 698.03)
LEAD = 0.3
QUIET = 42
HISS = 8                    # dB above 3.5 kHz: the room is digital silence here, a final /s/ at 10–45 dB
TAIL = 22                   # dB: the room is digital silence, so the soft end of a word (a final /s/, /x/, /t/ release,
                            #   a decaying vowel) runs on at 25–40 dB under QUIET for 0.1–0.5 s; the real end of the sound
                            #   is where ≥ 70 ms stay ≤ TAIL dB (and ≤ HISS above 3.5 kHz): tail()

# Repetition drills (gaps there keep ~1.2 s): vocabulary 3–4, sentences 7–9, verbs 12. They end before the slide
# changes (165.8 «vliegtuig.» → 4, 260.2 «público.» → 5, 365.1 «Museumplein?» → 8, 417.6 «onderweg.» → 9, 485.3
# «minuten» → 10, 620.4 «aankomen.» → 13), which follow the normal rule.
DRILL = [(66.9, 165.5), (170.2, 259.5), (305.5, 364.5), (369.5, 417.0), (421.2, 485.0), (554.6, 620.0)]


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower()).strip("-")
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the voice in 20 ms windows (Scribe word ends can be ~0.3–0.8 s early: snap cuts to real silence), and the
    same above 3.5 kHz (a final /s/ is quiet broadband but runs on up there)"""
    cache = os.path.join(os.path.dirname(raw), "m8l1.a16.raw")
    if not os.path.exists(cache):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", cache], check=True)
    a = np.fromfile(cache, np.int16).astype(np.float64)

    def db(t):
        seg = a[max(0, int(t * 16000) - 160):int(t * 16000) + 160]
        return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1) if len(seg) else 0.0

    def hiss(t):
        seg = a[max(0, int(t * 16000) - 160):int(t * 16000) + 160]
        if len(seg) < 8:
            return 0.0
        S = np.fft.rfft(seg * np.hanning(len(seg)))
        S[np.fft.rfftfreq(len(seg), 1 / 16000) < 3500] = 0
        x = np.fft.irfft(S, len(seg))
        return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1)
    return db, hiss


def grid(t):
    """source time where lesson_video.py really cuts: it rounds the SOURCE time (t - T0) to the 30 fps grid"""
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
    """a word Scribe starts in silence (> 0.3 s before any voice) starts at the voice onset. The walk back to the onset
    stops only at 3 quiet windows in a row, and the 0.4 s before it may hold 1–2 loud windows (a click or breath)"""
    for x in W:
        if x["end"] - x["start"] <= 0.9:
            continue
        t = x["end"] - 0.02                           # the voiced stretch that ends the word, back to its onset
        while not all(db(t - 0.01 - i * 0.01) <= QUIET for i in range(3)) and t > x["start"]:
            t -= 0.01
        if t - x["start"] > 0.6 and sum(db(t - 0.02 - i * 0.01) > QUIET for i in range(40)) <= 2:   # ≥ 0.4 s of silence
            print(f"  start of «{x['text']}» {x['start']:.2f} → {t - 0.05:.2f} (voice from {t:.2f})", file=sys.stderr)
            x["start"] = round(t - 0.05, 2)


# Scribe starts placed by hand where fix_starts cannot (it walks back from the word end, and these words end soft):
# «"Gaat» (slide 11) 506.99 → voice from ~508.63 (hides 1.6 s of silence after «station?»); «"Ik» (slide 14) 639.19 →
# voice from ~640.33; «"aankomen".» (slide 12) 619.45 → voice 620.30–620.90 at only 35–48 dB (fix_starts would put it at
# 620.78 and the gap rule would then cut its first syllable)
START_FIX = {506.99: 508.58, 639.19: 640.28, 619.45: 620.25}


def main():
    W = load(sys.argv[1])
    db, hiss = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "m8l1.mov"))
    for x in W:
        if round(x["start"], 2) in START_FIX:
            x["start"] = START_FIX[round(x["start"], 2)]
            print(f"  start of «{x['text']}» set by hand to {x['start']:.2f}", file=sys.stderr)
    fix_starts(W, db)
    f = lambda tok, t0, t1: first(W, tok, t0, t1)
    e = lambda tok, t0, t1: end_of(W, tok, t0, t1)

    def voice_end(t):
        """the real end of the voice around a Scribe word end: back over a late end (max 0.3 s), or forward to the first
        point with 3 quiet windows (max +0.5 s)"""
        if all(db(t + i * 0.01) <= QUIET for i in range(3)):
            t0 = t
            while db(t - 0.01) <= QUIET and t > t0 - 0.3:
                t -= 0.01
            return t
        t0 = t
        while not all(db(t + i * 0.01) <= QUIET for i in range(3)) and t < t0 + 0.5:
            t += 0.01
        return t

    def sound_end(t):
        """voice_end, then on over a final /s/ that is still running above 3.5 kHz (max +0.4 s)"""
        t = t0 = voice_end(t)
        while not all(hiss(t + i * 0.01) <= HISS for i in range(3)) and t < t0 + 0.4:
            t += 0.01
        return t

    def tail(t):
        """the real end of the sound around a word end t: from voice_end(t) on to the first point where 7 windows in a
        row (≥ 70 ms: a stop closure inside the word does not end it) are ≤ TAIL dB and ≤ HISS dB above 3.5 kHz
        (max +0.6 s)"""
        t = t0 = voice_end(t)
        while not all(db(t + i * 0.01) <= TAIL and hiss(t + i * 0.01) <= HISS for i in range(7)) and t < t0 + 0.6:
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

    def mcut(k1, r1, r2, k2, after=0.35, before=0.30):
        """cut the words from r1 (start) to r2 (end) between the kept words ending at k1 and starting at k2: `after` s
        after the voice of k1 (never closer than 0.05 s to r1) … `before` s before the voice of k2 (never closer than
        0.05 s to r2)"""
        a = min(voice_end(k1) + after, voice_start(r1) - 0.05)
        b = max(voice_start(k2) - before, voice_end(r2) + 0.05)
        return round(a, 2), round(b, 2)

    # ---- manual cuts (source time) ----
    manual = [
        mcut(e("transporte", 39.9, 40.0), f("y", 41.2, 41.3), e("situaciones", 55.1, 55.2), f("y", 57.8, 57.9)),
        #   slide 2, objective 3: two failed takes («y vas a tener un vocabulario básico que puedes usar durante
        #   situaciones en tu viajes.» and «Y vas a tener un vocabulario básico que puedes usar durante situaciones--»);
        #   the third («…en situaciones durante tu viaje.») stays
        mcut(e("estación", 208.9, 209.2), f("y", 210.5, 210.6), e("ts", 216.0, 216.1), f("het", 217.2, 217.3),
             after=0.5, before=0.4),
        #   slide 4: «Y aquí la, la segunda T suena más como entre una T y una S, es TS,» (a self-correction and a wrong
        #   rule: the t of station is said as an s / sj, not ts) → «…significa la estación. | Het station.»
        mcut(e("público", 260.0, 260.1), f("tengo", 263.7, 263.8), e("que", 265.9, 266.0), f("tengo", 267.4, 267.5)),
        #   slide 5: false start «Tengo aquí un pequeño ejercicio para hablar que--» (merges with the 3.3 s silence before)
        (mcut(e("uitstappen", 349.9, 350.0), f("eh", 352.6, 352.7), e("eh", 352.6, 352.7), f("y", 353.2, 353.3),
              after=1.05)[0], 353.17),
        #   slide 7: the filler «Eh,» alone before «y para preguntar si este autobús va al Museumplein…»; the cut ends at
        #   353.17 (9–16 dB), past the decay of «Eh» (31–41 dB to 353.08, 24–26 dB to 353.14) and 0.05 s before «y»;
        #   the drill keeps ~1.2 s after «…moet ik uitstappen?» for the student to repeat it
        (478.13, 478.63),
        #   slide 9: repetition «om significa a, | a las 10:00» (the first «a,» 478.24–478.52, ≤ 5 dB before it from
        #   478.04, ≤ 11 dB after it to 478.70); ~0.24 s of her pause stays
        mcut(e("cuenta", 537.2, 537.3), f("algunos", 545.0, 545.1), e("mov", 546.2, 546.3), f("algunos", 546.9, 547.0),
             after=0.75, before=0.13),
        #   slide 12: false start «Algunos verbos de mov--» (merges with the 7.5 s silence before; «mov--» trails off at
        #   25–43 dB to ~546.70, so the cut ends at ~546.80, 0.13 s before «algunos»). «cuenta.» runs on at 35–40 dB to
        #   ~537.55 (voice_end at QUIET stops at 537.31): the cut starts at ~538.06, so slide 12 changes ~0.25 s after the
        #   real end, in digital silence, and ~0.25 s before the jump
        mcut(e("movimiento", 548.1, 548.2), f("eh", 549.3, 549.4), e("releva", 550.3, 550.4), f("que", 551.1, 551.2),
             after=0.35, before=0.10),
        #   slide 12: false start «eh, que pueden ser releva--» → «algunos verbos de movimiento, | que pueden ser
        #   relevantes para tu viaje también.»
        mcut(e("wandelen", 601.4, 601.5), f("em", 603.6, 603.7), e("también", 604.1, 604.2), f("luego", 605.4, 605.5),
             after=0.6, before=0.45),
        #   slide 12: repetition «Em, luego también,» → «luego también tenemos un verbo para ir en bici…» (~1.05 s kept
        #   after «"wandelen".», a drill word)
        (642.08, round(voice_start(f("wij", 643.0, 643.9)) - 0.5, 2)),
        #   slide 14: «Ik fiets elke dag naar school met de fiets.» → «…naar school.» («met de fiets» is not in the
        #   answer and doubles «fiets»); «school» ends ~642.03 and «met» starts ~642.12 with ≤ 19 dB between: the cut
        #   starts there and ends 0.5 s before «Wij»
        (621.25, round(voice_start(f("y", 626.5, 626.6)) - 0.30, 2)),
        #   slide 12 → 13: the 6.1 s silence after «Entonces, vertrekken, aankomen.» by hand: «aankomen» is soft (its
        #   «-men» runs at 32–41 dB, under QUIET, to ~620.90), so the gap rule would cut 0.35 s after 620.54, on it
        mcut(e("ayudado", 668.0, 668.2), f("no", 669.1, 669.2), e("estos", 671.1, 671.2), f("no", 672.2, 672.3),
             before=0.15),
        #   slide 15: self-correction «No olvides practicar con estos--» → «no olvides practicar con estas palabras…»
        #   («estos--» trails off at 29–35 dB to ~671.90: the cut ends at ~672.03, 0.15 s before «no»)
        mcut(e("viaje", 680.0, 680.4), f("em", 681.6, 681.7), e("em", 681.6, 681.7), f("y", 685.1, 685.2), after=0.31),
        #   slide 15 → 16: the filler «Em,» alone between sentences (digital silence around it; merges with the 2.9 s
        #   after it). The cut starts at 680.80 (5 dB), before the breath that rises from 680.82; «viaje.» ends ~680.60
    ]
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
        if db(grid(a)) > QUIET or db(grid(b)) > QUIET:
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {e("juntos", 281.9, 282.1): "«…puedes pausar el vídeo y vamos a ver las respuestas juntos.» (slide 5)",
              e("correctas", 495.0, 495.3): "«Aquí tienes que rellenar los huecos con las palabras correctas.» (slide 10)",
              e("vez", 632.5, 632.6): "«…tienes que rellenar los huecos otra vez.» (slide 13)"}
    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        if any(a["end"] < m1 and b["start"] > m0 for m0, m1 in manual):
            continue                                   # the silence around a manual cut is set by that cut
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
            ve, vs = a["end"], b["start"]              # > 1.3 s silence
            while db(ve) <= QUIET and db(ve - 0.01) <= QUIET and ve > max(a["start"], a["end"] - 0.3):
                ve -= 0.01
            while db(vs) <= QUIET and db(vs + 0.01) <= QUIET and vs < min(b["end"], b["start"] + 0.3):
                vs += 0.01
            while vs - ve > 0.1 and not all(db(ve + i * 0.01) <= QUIET for i in range(3)):
                ve += 0.01
            while vs - ve > 0.1 and not all(db(vs - i * 0.01) <= QUIET for i in range(3)):
                vs -= 0.01
            drill = any(x0 <= ve < x1 for x0, x1 in DRILL) and re.search(r"[.,;:?!\"»]$", a["text"])
            if drill:                                  # the student repeats: keep ~1.2 s
                if vs - ve <= 1.6:
                    continue
                s0, e0 = max(ve + 0.6, tail(ve) + 0.55), vs - 0.6
            else:
                if g <= 1.3 and vs - ve <= 1.3:
                    continue
                s0, e0 = max(ve + 0.35, tail(ve) + 0.30), vs - 0.30   # keeps ~0.65 s of real silence (from the
                #   real end of the sound: a slide change that waits for this cut comes ~0.3 s after the last word)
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
        """slide change in the silence: ~0.25 s after the real end of the last word (its final /s/ included, measured
        above 3.5 kHz); in a short silence it moves back to 0.15 s after it, so the new slide arrives as early as it can
        before she talks about it (never < 0.1 s before)"""
        ve, vs = max(sound_end(prev_end), tail(prev_end)), voice_start(next_start)
        if ve - voice_end(prev_end) > 0.02:
            print(f"  tail after {prev_end:.2f}: voice ends {voice_end(prev_end):.2f} (QUIET), sound to {ve:.2f}",
                  file=sys.stderr)
        return round(max(ve + 0.12, min(max(ve + 0.15, min(ve + 0.25, vs - 0.3)), vs - 0.1)), 2)

    def answers(next_start):
        """answer slide (Nakijken): ~0.35 s before she starts correcting (the task and its pause stay on the exercise)"""
        return round(voice_start(next_start) - 0.35, 2)

    # ---- slides (source time of the change) ----
    S = {
        2: change(e("viaje", 26.3, 26.5), f("después", 30.0, 30.1)),            # «…cuando estás de viaje.» → «Después de esta
                                                                                  #   lección vas a conocer…»
        3: change(e("viaje", 63.0, 63.9), f("empezamos", 66.9, 67.0)),          # «…durante tu viaje.» → «Empezamos con los
                                                                                  #   medios de transporte…»
        4: change(e("vliegtuig", 164.8, 164.9), f("algunas", 170.2, 170.3)),   # «…la palabra es vliegtuig.» → «Algunas
                                                                                  #   palabras que puedes usar cuando estás en camino»
        5: change(e("público", 260.0, 260.1), f("tengo", 267.4, 267.5)),        # «…el transporte público.» → «Tengo aquí un
                                                                                  #   pequeño ejercicio…» (after the cut false start)
        6: answers(f("aquí", 286.3, 286.4)),                                     # after the pause: «Aquí tienes las respuestas:»
        7: change(e("fiets", 295.0, 295.1), f("algunas", 299.2, 299.3)),        # «…de fiets.» → «Algunas frases que puedes usar…»
        8: change(e("museumplein", 364.9, 365.0), f("para", 369.5, 369.6)),    # «…naar het Museumplein?» → «Para preguntar
                                                                                  #   cuánto tiempo dura el viaje…»
        9: change(e("onderweg", 417.4, 417.5), f("si", 421.2, 421.3)),          # «Ik ben onderweg.» → «Si quieres saber a qué hora…»
        10: change(e("minuten", 485.1, 485.2), f("un", 489.5, 489.6)),          # «…over tien minuten.» → «Un ejercicio más…»
        11: answers(f("y", 498.9, 499.0)),                                       # after the task's 3.2 s: «Y vamos a ver las
                                                                                  #   respuestas juntos.»
        12: change(e("cuenta", 537.2, 537.3), f("algunos", 546.9, 547.0)),      # «…por tu cuenta.» → «algunos verbos de
                                                                                  #   movimiento…» (after the cut false start)
        13: 621.15,                                                               # «…vertrekken, aankomen.» (soft «-men» to
                                                                                  #   ~620.90) → «Y para practicar con esos
                                                                                  #   verbos…» (waits for the cut at 621.25)
        14: answers(f("y", 635.5, 635.6)),                                       # after the task's 2.7 s: «Y las respuestas:»
        15: change(e("cuenta", 657.1, 657.2), f("esta", 663.9, 664.0)),         # «…por tu cuenta.» → «Esta fue la lección.»
        16: change(e("viaje", 680.0, 680.4), f("y", 685.1, 685.2)),             # «…cuando estás de viaje.» → «y si quieres
                                                                                  #   practicar más…» (after the cut «Em,»)
    }
    HL = {
        2: [(f("después", 30.0, 30.1) - LEAD, "obj1"),             # «Después de esta lección vas a conocer las palabras para
                                                                   #   los medios de transporte más comunes en neerlandés.»
            (f("eh", 37.5, 37.6) - LEAD, "obj2"),                  # «Eh, puedes comprender frases básicas sobre el transporte»
            (f("y", 57.8, 57.9) - LEAD, "obj3")],                  # «y vas a tener un vocabulario básico que puedes usar en
                                                                   #   situaciones durante tu viaje.» (third take, on the cut)
        3: [(f("y", 75.0, 75.1) - LEAD, "articulo"),               # (before: «Empezamos con los medios de transporte … Estos
                                                                   #   se llaman vervoermiddelen, vervoermiddelen.» = title,
                                                                   #   plain) «Y fíjate también en qué artículo lleva cada
                                                                   #   palabra.» (ESCUCHA Y REPITE card)
            (f("primero", 80.3, 80.4) - LEAD, "metro"),            # «Primero, hay de metro, de metro, y claro, eso significa
                                                                   #   el metro.»
            (f("luego", 87.8, 87.9) - LEAD, "trein"),
            (f("de", 92.9, 93.0) - LEAD, "bus"),
            (f("de", 106.6, 106.7) - LEAD, "boot"),                # (to «…se pronuncia O, de boot.»)
            (f("de", 119.1, 119.2) - LEAD, "fiets"),               # (to «…entonces fiets.»)
            (f("de", 133.5, 133.6) - LEAD, "auto"),                # (to «…se pronuncia auto, de auto.»)
            (f("y", 146.4, 146.5) - LEAD, "vliegtuig")],           # «Y het vliegtuig, el avión, het vliegtuig. Tiene la
                                                                   #   combinación… Entonces, la palabra es vliegtuig.»
        4: [(f("son", 174.2, 174.3) - LEAD, "halte"),              # (before: «Algunas palabras que puedes usar cuando estás
                                                                   #   en camino» = title + subtitle, plain) «son de halte…»
                                                                   #   to «Entonces, de halte, de halte.»
            (f("luego", 206.2, 206.3) - LEAD, "station"),
            (f("het", 219.9, 220.0) - LEAD, "ticket"),             # «Het ticket o het kaartje, se usa ambos…»
            (f("de", 227.0, 227.1) - LEAD, "file"),
            (f("het", 236.2, 236.3) - LEAD, "stoplicht"),
            (f("het", 241.2, 241.3) - LEAD, "perron"),
            (f("y", 247.0, 247.1) - LEAD, "ov")],                  # «Y het openbaar vervoer … esa abreviación OV … es el
                                                                   #   transporte público.» (the OV row; its card is on the side)
        6: [(f("de", 288.4, 288.5) - LEAD, "A"),                   # (before: «Aquí tienes las respuestas:», plain) de trein
            (f("het", 289.6, 289.7) - LEAD, "B"),                  # het station
            (f("de", 290.9, 291.0) - LEAD, "C"),                   # de file
            (f("het", 292.0, 292.1) - LEAD, "D"),                  # het vliegtuig
            (f("het", 293.3, 293.4) - LEAD, "E"),                  # het stoplicht
            (f("de", 294.8, 294.9) - LEAD, "F")],                  # de fiets
        7: [(f("eh", 305.6, 305.7) - LEAD, "regla"),               # (before: «Algunas frases que puedes usar cuando estás de
                                                                   #   viaje o durante tu viaje.» = title + subtitle, plain)
                                                                   #   «Eh, si quieres preguntar cómo llego a o dónde
                                                                   #   encuentro, puedes decir: Hoe kom ik bij?» (FRASES ÚTILES)
            (f("por", 313.2, 313.3) - LEAD, "hoe"),                # «Por ejemplo: Hoe kom ik bij het station? ¿Cómo llego a la
                                                                   #   estación?»
            (f("o", 319.4, 319.5) - LEAD, "waar"),                 # «O: Waar vind ik de supermarkt? …» ×2
            (f("si", 329.7, 329.8) - LEAD, "uit"),                 # «Si estás en el autobús … Waar moet ik uitstappen? ¿Dónde
                                                                   #   tengo que bajarme? Waar moet ik uitstappen?»
            (max(f("o", 341.1, 341.2) - LEAD,                      # «O ¿en qué parada tengo que bajarme? Bij welke halte moet
                 voice_end(e("uitstappen", 340.3, 340.4)) + 0.1), "halte"),    # ik uitstappen?» ×2 (she reads the row's
                                                                   #   Spanish first; only 0.2 s of silence after
                                                                   #   «uitstappen?»: lit 0.1 s after its voice)
            (f("y", 353.2, 353.3) - LEAD, "gaat")],                # («Eh,» cut) «y para preguntar si este autobús va al
                                                                   #   Museumplein…: Gaat deze bus naar het Museumplein?» ×2
        8: [(f("para", 369.5, 369.6) - LEAD, "vraag"),             # «Para preguntar cuánto tiempo dura el viaje, eh, puedes
                                                                   #   decir: Hoe lang duurt de reis?» ×2
            (f("y", 379.6, 379.7) - LEAD, "uu"),                   # «Y fíjate aquí que ese U doble, eh, se pronuncia como una
                                                                   #   U larga. Entonces: Hoe lang duurt de reis?» (FÍJATE card)
            (f("y", 391.2, 391.3) - LEAD, "10"),                   # «Y como respuesta, te puede decir, em: De reis duurt tien
                                                                   #   minuten. El viaje dura 10 minutos. Entonces:»
            (f("de", 401.7, 401.8) - LEAD, "half"),                # «De reis duurt een half uur. Media hora.»
            (f("de", 404.2, 405.6) - LEAD, "twee"),                # «De reis duurt twee uur. Dos horas.»
            (f("y", 409.5, 409.6) - LEAD, "onderweg")],            # «Y si quieres decir que estás en camino, … Ik ben onderweg.»
        9: [(f("si", 421.2, 421.3) - LEAD, "hoelaat"),             # «Si quieres saber a qué hora sale el autobús … Hoe laat
                                                                   #   vertrekt de bus? … Hoe laat vertrekt de bus?»
            (f("o", 439.1, 439.2) - LEAD, "wanneer"),              # «O cuando sale el tren: Wanneer vertrekt de trein? …»
            (f("y", 452.0, 452.1) - LEAD, "om10"),                 # «Y como respuesta, te pueden decir: De trein vertrekt om
                                                                   #   tien uur»
            (f("of", 457.9, 458.0) - LEAD, "om6"),                 # «of om zes uur.»
            (f("significa", 460.7, 460.8) - LEAD, None),          # «Significa, eh, que el tren sale a las 10:00 o a las 6:00.»:
                                                                   #   two rows, plain
            (f("o", 466.2, 466.3) - LEAD, "over10"),               # «O: Over tien minuten. En 10 minutos.»
            (f("o", 470.2, 470.3) - LEAD, "overhalf"),             # «O: Over een half uur. En media hora.»
            (f("entonces", 474.3, 474.4) - LEAD, "omover")],       # «Entonces, esas dos palabritas, om significa a … Y en 10
                                                                   #   minutos, over tien minuten.» (OM / OVER card)
        11: [(f("primero", 502.3, 502.4) - LEAD, "q1"),            # (before: «Y vamos a ver las respuestas juntos.», plain)
             (f("hoe", 504.3, 505.9) - LEAD, "q2"),
             (f("gaat", 506.9, 508.7) - LEAD, "q3"),
             (f("wanneer", 510.5, 512.1) - LEAD, "q4"),
             (f("de", 513.6, 514.9) - LEAD, "q5"),
             (f("ik", 516.7, 518.6) - LEAD, "q6"),
             (f("hoe", 519.5, 521.0) - LEAD, "q7"),
             (f("de", 522.5, 523.8) - LEAD, "q8"),
             (f("de", 525.1, 526.6) - LEAD, "q9"),                 # «De bus vertrekt over een uur.»
             (f("en", 529.3, 529.4) - LEAD, "q10"),                # «En: Ik wacht op het perron voor de trein.»
             (f("y", 533.4, 533.5) - LEAD, "traduce")],            # «Y si quieres practicar un poquito más, puedes intentar
                                                                   #   traducir cada frase por tu cuenta.»
        12: [(f("eh", 554.6, 554.7) - LEAD, "rijden"),             # (before: «algunos verbos de movimiento, que pueden ser
                                                                   #   relevantes para tu viaje también.» = subtitle, plain)
                                                                   #   «Eh, rijden, conducir o manejar, … rijden, rijden.»
             (f("navegar", 562.5, 562.6) - LEAD, "varen"),         # «Navegar es varen.»
             (f("y", 565.3, 565.4) - LEAD, "n"),                   # «Y fíjate que muchas veces esa N al final … rijde, vare. No
                                                                   #   se pronuncia la N al final tan fuerte.» (LA -N FINAL card)
             (f("em", 579.3, 579.4) - LEAD, None),                # «Em, entonces, rijden y varen.»: two cards, plain
             (f("subir", 581.7, 581.8) - LEAD, "instappen"),       # «Subir, instappen,»
             (f("y", 583.8, 583.9) - LEAD, "uitstappen"),          # «y bajar es uitstappen.»
             (f("em", 587.5, 587.6) - LEAD, "lopen"),              # «Em, para andar o caminar, existe en neerlandés lopen»
             (f("y", 591.5, 591.6) - LEAD, "wandelen"),            # «y wandelen.»
             (f("y", 593.2, 593.3) - LEAD, "lopen"),               # «Y lopen es más andar en general»
             (f("y", 596.5, 596.6) - LEAD, "wandelen"),            # «y wandelen es más específicamente para placer…»
             (f("luego", 605.4, 605.5) - LEAD, "fietsen"),         # («Em, luego también,» cut) «luego también tenemos un verbo
                                                                   #   para ir en bici, que es fietsen. Ir en bici es fietsen.»
             (f("salir", 613.0, 613.1) - LEAD, "vertrekken"),      # «Salir se traduce como vertrekken»
             (f("y", 616.3, 616.4) - LEAD, "aankomen"),            # «y llegar es aankomen.»
             (f("entonces", 618.5, 618.6) - LEAD, None)],         # «Entonces, vertrekken, aankomen.»: two cards, plain
        14: [(f("de", 637.0, 637.1) - LEAD, "v1"),                 # (before: «Y las respuestas:», plain)
             (f("ik", 639.1, 640.4) - LEAD, "v2"),                 # «Ik fiets elke dag naar school.» («met de fiets» cut)
             (f("wij", 642.6, 643.9) - LEAD, "v3"),
             (f("de", 645.6, 647.0) - LEAD, "v4"),
             (f("ik", 648.7, 650.4) - LEAD, "v5"),
             (f("y", 654.5, 654.6) - LEAD, "traduce")],            # «Y intenta otra vez traducir esas frases por tu cuenta.»
        15: [(f("no", 672.2, 672.3) - LEAD, "pie")],               # (before: «Esta fue la lección. Espero que te haya gustado
                                                                   #   y que te haya ayudado.», plain; the objectives are not
                                                                   #   read) «no olvides practicar con estas palabras,
                                                                   #   aprender el vocabulario y ponerlo en la práctica en tu
                                                                   #   vida diaria, por ejemplo, cuando estás de viaje.»
        16: [(f("y", 685.1, 685.2) - LEAD, "ejercicios"),          # «y si quieres practicar más, también puedes volver a hacer
                                                                   #   los ejercicios,»
             (f("em", 689.5, 689.6) - LEAD, "volgende"),           # «em, y nos vemos en la próxima lección.»
             (f("chao", 692.6, 692.7) - LEAD, "doei")],            # «Chao.»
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

    OPEN_IN_HL = set()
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
                print(f"  slide {k} opens in {hl[0][1]} (dt {dt:.2f} s{', silent' if silent else ''})", file=sys.stderr)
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
    for s in shots[1:]:                               # …nor on the tail of a final /s/ (quiet broadband, but still
        t = s["t"]                                    # running above 3.5 kHz): wait until it ends (max 0.2 s)
        prev = [x for x in W if x["end"] <= t + 0.01 and t - x["end"] < 0.4]
        if t in slide_t or not prev or not re.sub(r"\W", "", prev[-1]["text"].lower()).endswith(("s", "z")):
            continue
        q = next((t + i * 0.01 for i in range(21) if all(hiss(t + (i + j) * 0.01) <= HISS for j in range(3))), None)
        if q is not None and q > t:
            print(f"  highlight {s['img']} {t:.2f} (/s/ of «{prev[-1]['text']}», {hiss(t):.0f} dB > 3.5 kHz) → {q:.2f}",
                  file=sys.stderr)
            s["t"] = q
    for s in shots[1:]:                               # …nor on the soft tail of the previous word (a decaying vowel,
        t = s["t"]                                    # /x/, /t/ release at 20–40 dB, under QUIET): 0.05 s after its
        prev = [x for x in W if x["end"] <= t + 0.01 and t - x["end"] < 0.5]      # real end, never < 0.1 s before the
        if t in slide_t or not prev:                  # next word
            continue
        te = tail(prev[-1]["end"])
        nxt = [x["start"] for x in W if x["start"] > prev[-1]["end"]]
        lim = voice_start(nxt[0]) - 0.1 if nxt else t + 0.3
        if t < te + 0.05 and te + 0.05 <= lim:
            print(f"  highlight {s['img']} {t:.2f} (tail of «{prev[-1]['text']}» to {te:.2f}) → {te + 0.05:.2f}",
                  file=sys.stderr)
            s["t"] = te + 0.05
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
    on_cut = lambda t: any(abs(t - grid(a)) < 1e-6 for a, b in keep)
    for k in S:                                       # slide changes (where they finally landed) must be in silence, after
        t = min(s["t"] for s in shots if s["img"].startswith(f"slide-{k:02d}"))   # any final /s/, or on a jump cut
        print(f"  slide {k:2d} at {t:8.3f} ({db(t):.0f} dB, {hiss(t):.0f} dB > 3.5 kHz{', on a cut' if on_cut(t) else ''})",
              file=sys.stderr)
        if (db(t) > QUIET or hiss(t) > HISS) and not on_cut(t):
            print(f"  slide {k} change at {t:.2f} is on voice / hiss", file=sys.stderr)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if db(s["t"]) > QUIET and not on_cut(s["t"]):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({db(s['t']):.0f} dB)", file=sys.stderr)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m8-src/m8l1.mov", "slides": "../../.raw/render-m8l1",
            "out": "../../.raw/out/Modulo 8 - Leccion 1.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
