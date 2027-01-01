#!/usr/bin/env python3
"""Edit plan of M7 L5 «Bij de dokter» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M7L5/plan.py .raw/m7l5-bruto/scribe.json > lecciones/M7L5/plan.json   (from video/clases)
Source = ../../.raw/m7l5-bruto/les5.mp4: the raw, a real 30 fps (20942 frames, 698.1 s) and already in lip sync (D = 0,
T0 = 0, measured).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…vandaag gaan we het hebben over bij
de dokter.»); the card / row / bubble / objective being read is highlighted (LEAD s before the word; the plain slide
when nothing specific is said, i.e. title and subtitle); slides change in the silence 0.15–0.4 s after the last word
about the previous slide (0.25 s; 0.15 s when the silence is short), measured after the real end of the sound: the
voice end on the energy curve and then any final /s/ that is quiet broadband but still runs above 3.5 kHz (HISS; it
moved the change after «médica.» 30.72, «wel.» 254.80, «nodig?» 659.06 and «clase.» 693.64 by 0.03–0.11 s). A change
that falls in the 0.35 s kept before a jump cut waits for the cut (the new slide comes with the jump, 0.30 s before she
speaks).
Silences over 1.3 s → ~0.65 s of real silence (voice end / start found on the energy curve, QUIET dB; the cut leaves
0.35 s after the voice + 0.30 s before the next word), checked at the frame-grid time where lesson_video.py really cuts.
DRILL (Rida: repetition drills keep ~1.2 s): the vocabulary on slides 3–4 (each word twice + its translation, «Intenta
imitar mi pronunciación»), the underlined sentences after each dialogue (7, 9, 11, 13: sentence, the student repeats,
translation) and the list to use (15, «Imita mi pronunciación.»: her 3–4 s gaps → ~1.2 s). The list of sentences to
understand (14) is not a drill: she does not ask to repeat them (guion.md «no pide repetir»; the deck card says «No hace
falta decirlas: basta con entenderlas»), so its 1.6–2.4 s gaps follow the normal rule. The gaps inside the dialogues
(6, 8, 10, 12) and between blocks follow the normal rule too; gaps ≤ 1.3 s are left as they are. Scribe stretches
some words over the silence before them; fix_starts moves their start to the voice onset so the gap rule sees it
(«¿Cómo» 258.14 → 260.74: the 2.6 s drill silence after «Waar kan ik u mee helpen?» → ~1.2 s, cut 258.76–260.18;
«¿Te» 206.66 and «¿Desde» 417.46 likewise; «¿Necesito» 490.48 / 518.58 hide only ~0.85 s and are left).
Highlights on «Naam» (7), «No solemos» (8 intro) and «Nee» (12 d4) take LEAD from the real voice onset (Scribe starts
them 0.13–0.15 s late); «Tot snel!» (17) at 696.96, off the decaying tail of «Doei!».
The student's time: «¿Te acuerdas de qué es?» (slide 6, about de receptie / de balie) is followed by 1.40 s of silence
(208.88–210.28, ≤ 3.8 s): kept whole. The slide shows the question card (vraag) during the question and the pause; the
answer card (antwoord, «GOED GEDAAN! la recepción…») comes 0.3 s before «Goed gedaan. Es la recepción…» (209.98, after
the /s/ of «es?», which runs to ~209.12 above 3.5 kHz). She never says «pausa» in this lesson.

Removed by hand (clean: between silences, cut points on the energy curve, dB printed at the frame grid):
  · «Día de nacimiento.» (277.16–278.50, slide 7): a wrong gloss of «Geboortedatum» (fecha de nacimiento, which the slide
    writes; guion.md «Errores de contenido», 04:37). Cut 276.49–279.75 (20 / 25 dB at 276.500 / 279.733): 0.6 s after
    the voice of «Geboortedatum.» + 0.6 s before «Een moment alstublieft.», so the student keeps the drill's ~1.2 s to
    repeat it; the geboortedatum row stays highlighted until «Een».
  Not cut: «Nos vemos en otra les.» (694.40–695.86: «les» for «clase» is a small slip, but «vemos» runs into «en» with no
  silence, a single 43 dB window at 695.04, so the cut would not be clean; left as in M7 L2). The other things in
  guion.md are oral Spanish or not errors and cannot be cut without losing content: «Descansa mucho» / «Bebe mucha agua
  o té» (tú; the deck writes the usted forms), «hasta que el médico está listo», «la discusión de los síntomas», «la
  cura», «pero tomamos un momento», «No olvides de repasar», «Holandés Sneller» (Scribe for «Holandés Nawar»). The raw
  has no false starts, self-corrections or unintended repetitions (guion.md); «Of de balie. De balie.», «Alérgico a,
  alérgica a.», «Ik heb pijn aan, in mijn.» and the gaps in «U kunt … nemen» / «Usted puede tomar … si tiene dolor» are
  intended.
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next
silence (and off the tail of a final /s/: «Imita» on 15 waits for the /s/ of «más.», 601.40 → 601.45); a change up to
0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to 0.2 s before a cut waits for the next piece. A
slide starts directly in its first highlight state when that highlight would come < 0.1 s after it, or < 0.5 s after it
with no word in between (no plain flash: 5 intro, 6 vraag, 7 helpen, 9 mee, 11 last, 13 waarschijnlijk), and 4 opens in
wachtkamer (OPEN_IN_HL: it comes in the ~1.2 s drill silence after «La cita.», 0.66 s before the highlight).
Deck keys used: 2 plain for «Wat ga je leren? ¿Qué vas a aprender?», obj1–obj3 · 3 plain for «Primero, es importante
saber algunas palabras básicas…» (title + subtitle), uitleg («Voy a leer y pronunciar la palabra holandesa dos veces.
Intenta imitar… Después te daré la traducción…»), dokter, huisarts, receptionist, receptie («De receptie ×2. Of de balie.
De balie. La recepción, el mostrador.»), patient, afspraak · 4 wachtkamer … recept · 5 intro («En el resto de esta clase
vamos a leer una conversación…»), fases («Primero voy a leer la conversación entera…»), stappen («Después voy a repetir
algunas frases subrayadas…») · 6 vraag, antwoord, r1–r5 / p1–p5 · 7 helpen … halen · 8 plain for «Ahora seguimos con la
situación in de wachtkamer.» (the title), intro («No solemos tener una conversación…»), d1–d4 / p1–p4 · 9 mee,
spreekkamer, zitten (the MAAR card is not read) · 10 plain for «Ahora estamos in de spreekkamer … Empezamos por la
discusión de los síntomas.», d1–d3 / p1–p3, moeten for «En moet u ook niezen?» (393.44–395.64: the card quotes and
explains that line, as the deck review decided; the d4 bubble state is not used), p4, d5, p5, d6, p6 · 11 last …
allergisch · 12 plain for «Continuamos con la última fase…, el diagnóstico y la cura.», d1–d5 / p1–p4 (the BEHANDELING
card is not read) · 13 waarschijnlijk … beterschap · 14 plain for «Ya te he mostrado … que hay que entender en una visita
médica.», intro («Te las dirá el recepcionista o el médico.»), b1–b14 · 15 plain for «Y estas son las frases más útiles
para usar. Vamos a leerlas una vez más.», intro («Imita mi pronunciación.»), g1–g10 · 16 plain for «Y con esto ya
estamos al final de la clase. Wat heb je geleerd? ¿Qué has aprendido?», obj1–obj3, pie («Goed gedaan. Espero que … No
olvides de repasar…») · 17 plain for «Nos vemos en otra les.», doei, totsnel. Every deck slide is talked about (none
skipped)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the raw is in lip sync (measured)
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.20, 698.00   # «Hallo» 0.54 (voice from ~0.50, ≤ 27 dB before); «Tot snel!» voice ends ~697.84 (33 dB;
                            #   the source ends 698.07)
LEAD = 0.3
QUIET = 42
HISS = 8                    # dB above 3.5 kHz: the room is at ~2–4 dB, a final /s/ at 10–45 dB

# Repetition drills (Rida, dic 2026: gaps there keep ~1.2 s): the vocabulary (each word twice + its translation, the
# student imitates), the underlined sentences after each dialogue (sentence, the student repeats, translation) and the
# list to use («Imita mi pronunciación»). Not the list to understand on slide 14 (544.5–592: nothing to repeat). The
# silences into and out of each block (instructions, slide changes) follow the normal rule.
DRILL = [(50.0, 175.5), (256.0, 301.0), (341.0, 358.5), (410.5, 446.0), (484.0, 525.0), (604.5, 658.5)]


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the raw voice in 20 ms windows (Scribe word ends can be ~0.3–0.8 s early: snap cuts to real silence), and
    the same above 3.5 kHz (a final /s/ is quiet broadband but runs on up there)"""
    cache = os.path.join(os.path.dirname(raw), "a16.raw")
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
    """a word Scribe starts in silence (> 0.3 s before any voice) starts at the voice onset. The walk back to the onset
    stops only at 3 quiet windows in a row (as voice_end), and the 0.4 s before it may hold 1–2 loud windows (a click or
    breath): «¿Cómo» 258.14–261.16 hid 2.6 s of drill silence behind a single 46 dB window at 260.80"""
    for x in W:
        if x["end"] - x["start"] <= 0.9:
            continue
        t = x["end"] - 0.02                           # the voiced stretch that ends the word, back to its onset
        while not all(db(t - 0.01 - i * 0.01) <= QUIET for i in range(3)) and t > x["start"]:
            t -= 0.01
        if t - x["start"] > 0.6 and sum(db(t - 0.02 - i * 0.01) > QUIET for i in range(40)) <= 2:   # ≥ 0.4 s of silence
            print(f"  start of «{x['text']}» {x['start']:.2f} → {t - 0.05:.2f} (voice from {t:.2f})", file=sys.stderr)
            x["start"] = round(t - 0.05, 2)


def main():
    W = load(sys.argv[1])
    db, hiss = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les5.mp4"))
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

    # ---- manual cuts (raw time) ----
    manual = [
        mcut(e("geboortedatum", 274.6, 274.7), f("día", 277.1, 277.2), e("nacimiento", 277.6, 277.7), f("een", 280.3, 280.4),
             after=0.6, before=0.6),
        #   «Día de nacimiento.»: a wrong gloss (fecha de nacimiento, which the slide writes); inside the underlined-
        #   sentence drill, so the student keeps ~1.2 s to repeat «Geboortedatum.» before «Een moment alstublieft.»
    ]
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
        if db(grid(a)) > QUIET or db(grid(b)) > QUIET:
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {e("es", 208.6, 208.7): "«¿Te acuerdas de qué es?» (slide 6, before «Goed gedaan.»)"}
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
            drill = any(x0 <= ve < x1 for x0, x1 in DRILL)
            if drill:                                  # the student repeats / imitates: keep ~1.2 s
                if vs - ve <= 1.6:
                    continue
                s0, e0 = ve + 0.6, vs - 0.6
            else:
                if g <= 1.3 and vs - ve <= 1.3:
                    continue
                s0, e0 = ve + 0.35, vs - 0.30          # keeps ~0.65 s of real silence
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
        ve, vs = sound_end(prev_end), voice_start(next_start)
        if ve - voice_end(prev_end) > 0.02:
            print(f"  /s/ after {prev_end:.2f}: voice ends {voice_end(prev_end):.2f}, hiss to {ve:.2f}", file=sys.stderr)
        return round(max(ve + 0.12, min(max(ve + 0.15, min(ve + 0.25, vs - 0.3)), vs - 0.1)), 2)

    # ---- slides (raw time of the change) ----
    S = {
        2: change(e("dokter", 10.0, 10.1), f("wat", 11.8, 11.9)),                # «…over bij de dokter.» → «Wat ga je leren?»
        3: change(e("médica", 30.2, 30.3), f("primero", 31.5, 31.6)),            # «Primero, es importante saber algunas palabras…»
        4: change(e("cita", 116.5, 116.7), f("de", 118.8, 118.9)),               # «La cita.» → «De wachtkamer.»
        5: change(e("receta", 174.9, 175.1), f("en", 178.2, 178.3)),             # «La receta.» → «En el resto de esta clase…»
        6: change(e("español", 200.0, 200.4), f("la", 201.5, 201.6)),            # «…la traducción al español.» → «La primera
                                                                                  #   conversación tiene lugar bij de receptie…»
        7: change(e("wel", 254.5, 254.6), f("waar", 256.4, 256.5)),              # «Dank u wel.» → «Waar kan ik u mee helpen?…»
        8: change(e("momento", 300.85, 301.1), f("ahora", 304.7, 304.8)),         # «…en un momento.» → «Ahora seguimos…»
        9: change(e("wel", 339.05, 339.2), f("komt", 341.3, 341.4)),              # «Dank u wel.» → «Komt u maar mee.»
        10: change(e("favor", 358.6, 358.8), f("ahora", 361.2, 361.3)),          # «Siéntese, por favor.» → «Ahora estamos in de
                                                                                  #   spreekkamer…»
        11: change(e("honden", 408.0, 408.3), f("waar", 410.7, 410.8)),          # «…allergisch voor honden.» → «Waar heeft u…»
        12: change(e("a", 446.2, 446.6), f("continuamos", 447.65, 447.8)),        # «…alérgica a.» → «Continuamos con la última fase…»
        13: change(e("beterschap", 482.1, 482.2), f("waarschijnlijk", 484.5, 484.6)),  # «Beterschap.» → «Waarschijnlijk.»
        14: change(e("mejore", 525.0, 525.3), f("ya", 526.4, 526.5)),            # «Que se mejore.» → «Ya te he mostrado…»
        15: change(e("beterschap", 591.6, 591.7), f("y", 595.3, 595.4)),         # «Beterschap.» → «Y estas son las frases…»
        16: change(e("nodig", 658.5, 658.8), f("y", 662.85, 663.0)),              # «…recept voor nodig?» → «Y con esto…»
        17: change(e("clase", 693.1, 693.2), f("nos", 694.35, 694.5)),            # «…en esta clase.» → «Nos vemos en otra les.»
    }
    HL = {
        2: [(f("vas", 15.6, 15.8) - LEAD, "obj1"),                 # (before: «Wat ga je leren? ¿Qué vas a aprender?», plain)
                                                                   #   «Vas a conocer vocabulario básico…»
            (f("además", 20.3, 20.4) - LEAD, "obj2"),              # «Además, vas a entender preguntas habituales…»
            (f("y", 26.3, 26.4) - LEAD, "obj3")],                  # «y vas a saber responder de forma sencilla…»
        3: [(f("voy", 38.1, 38.2) - LEAD, "uitleg"),               # (before: «Primero, es importante saber algunas palabras
                                                                   #   básicas…» = title + subtitle, plain) «Voy a leer y
                                                                   #   pronunciar la palabra holandesa dos veces. Intenta imitar
                                                                   #   mi pronunciación. Después te daré la traducción…»
            (f("de", 50.5, 50.6) - LEAD, "dokter"),
            (f("de", 60.8, 60.9) - LEAD, "huisarts"),
            (f("de", 71.6, 71.7) - LEAD, "receptionist"),
            (f("de", 82.4, 82.5) - LEAD, "receptie"),              # «De receptie. De receptie. Of de balie. De balie. La
                                                                   #   recepción, el mostrador.»
            (f("de", 99.4, 99.5) - LEAD, "patient"),
            (f("de", 109.9, 110.0) - LEAD, "afspraak")],
        4: [(f("de", 118.8, 118.9) - LEAD, "wachtkamer"),
            (f("de", 128.5, 128.6) - LEAD, "spreekkamer"),
            (f("de", 137.7, 137.8) - LEAD, "klacht"),
            (f("de", 146.8, 146.9) - LEAD, "allergie"),
            (f("het", 156.3, 156.4) - LEAD, "medicijn"),
            (f("het", 167.5, 167.6) - LEAD, "recept")],
        5: [(f("en", 178.2, 178.3) - LEAD, "intro"),               # «En el resto de esta clase vamos a leer una conversación…
                                                                   #   en diferentes fases.»
            (f("primero", 185.0, 185.1) - LEAD, "fases"),          # «Primero voy a leer la conversación entera en la fase
                                                                   #   indicada.»
            (f("después", 190.2, 190.3) - LEAD, "stappen")],       # «Después voy a repetir algunas frases subrayadas. A ti te
                                                                   #   toca repetir esa frase. Luego te daré la traducción…»
        6: [(f("la", 201.5, 201.6) - LEAD, "vraag"),               # «La primera conversación tiene lugar bij de receptie of
                                                                   #   balie. ¿Te acuerdas de qué es?» + the 1.4 s to think
            (f("goed", 210.2, 210.3) - LEAD, "antwoord"),          # «Goed gedaan. Es la recepción donde entras…»
            (f("goedemorgen", 219.0, 219.1) - LEAD, "r1"),         # «Goedemorgen. Waar kan ik u mee helpen?»
            (f("goedemorgen", 224.4, 224.5) - LEAD, "p1"),         # «Goedemorgen. Ik heb een afspraak.»
            (f("wat", 229.1, 229.2) - LEAD, "r2"),
            (f("ik", 232.0, 232.1) - LEAD, "p2"),
            (f("en", 235.8, 235.9) - LEAD, "r3"),
            (f("1", 239.3, 239.4) - LEAD, "p3"),
            (f("dank", 242.7, 242.8) - LEAD, "r4"),                # «Dank u. Een moment alstublieft.»
            (f("natuurlijk", 246.4, 246.5) - LEAD, "p4"),
            (f("neemt", 248.7, 248.8) - LEAD, "r5"),               # «Neemt u plaats in de wachtkamer. De dokter komt u zo halen.»
            (f("dank", 254.1, 254.2) - LEAD, "p5")],
        7: [(f("waar", 256.4, 256.5) - LEAD, "helpen"),            # «Waar kan ik u mee helpen? ¿Cómo le puedo ayudar?»
            (f("ik", 264.3, 264.4) - LEAD, "afspraak"),
            (voice_start(f("naam", 270.6, 270.7)) - LEAD, "naam"),   # Scribe starts «Naam» 0.15 s late (voice ~270.51)
            (f("geboortedatum", 274.6, 274.7) - LEAD, "geboortedatum"),   # (her gloss «Día de nacimiento» is cut)
            (f("een", 280.3, 280.4) - LEAD, "moment"),
            (f("neemt", 286.8, 286.9) - LEAD, "plaats"),
            (f("de", 294.6, 294.7) - LEAD, "halen")],
        8: [(voice_start(f("no", 309.1, 309.2)) - LEAD, "intro"),  # (Scribe 0.15 s late) (before: «Ahora seguimos con la situación in de wachtkamer.»
                                                                   #   = the title, plain) «No solemos tener una conversación con
                                                                   #   los otros pacientes … hasta que el médico está listo…»
            (f("meneer", 321.4, 321.5) - LEAD, "d1"),
            (f("ja", 323.4, 323.5) - LEAD, "p1"),
            (f("goedemorgen", 325.8, 325.9) - LEAD, "d2"),         # «Goedemorgen. Komt u maar mee.»
            (f("goedemorgen", 329.1, 329.2) - LEAD, "p2"),
            (f("loopt", 331.2, 331.3) - LEAD, "d3"),
            (f("natuurlijk", 334.2, 334.3) - LEAD, "p3"),
            (f("gaat", 336.1, 336.2) - LEAD, "d4"),
            (f("dank", 338.7, 338.8) - LEAD, "p4")],
        9: [(f("komt", 341.3, 341.4) - LEAD, "mee"),
            (f("loopt", 346.3, 346.4) - LEAD, "spreekkamer"),
            (f("gaat", 354.1, 354.2) - LEAD, "zitten")],
        10: [(f("waar", 376.05, 376.2) - LEAD, "d1"),               # (before: «Ahora estamos in de spreekkamer … Empezamos por la
                                                                   #   discusión de los síntomas.» = title + subtitle, plain)
             (f("ik", 378.85, 379.0) - LEAD, "p1"),
             (f("waar", 381.7, 381.8) - LEAD, "d2"),
             (f("ik", 384.25, 384.4) - LEAD, "p2"),
             (f("hoe", 388.35, 388.5) - LEAD, "d3"),
             (f("drie", 391.5, 391.6) - LEAD, "p3"),
             (f("en", 393.7, 393.8) - LEAD, "d4"),             # «En moet u ook niezen?»: the d4 bubble she reads (was the moeten card;
                                                                   #   explains this line) instead of the d4 bubble
             (f("ja", 395.9, 396.0) - LEAD, "p4"),
             (f("gebruikt", 398.7, 398.8) - LEAD, "d5"),
             (f("nee", 401.4, 401.5) - LEAD, "p5"),
             (f("en", 404.15, 404.3) - LEAD, "d6"),
             (f("ik", 406.8, 406.9) - LEAD, "p6")],
        11: [(f("waar", 410.7, 410.8) - LEAD, "last"),
             (f("hoe", 415.8, 415.9) - LEAD, "klachten"),
             (f("een", 423.4, 423.5) - LEAD, "beetje"),
             (f("gebruikt", 426.9, 427.0) - LEAD, "medicijnen"),
             (f("helemaal", 432.3, 432.4) - LEAD, "helemaalniet"),
             (f("heeft", 436.2, 436.3) - LEAD, "allergieen"),
             (f("allergisch", 441.0, 441.1) - LEAD, "allergisch")],
        12: [(f("u", 454.9, 455.0) - LEAD, "d1"),                  # (before: «Continuamos con la última fase…, el diagnóstico y
                                                                   #   la cura.» = title + subtitle, plain)
             (f("heb", 458.0, 458.1) - LEAD, "p1"),
             (f("nee", 460.5, 460.6) - LEAD, "d2"),                # «Nee, dat is niet nodig. Rust veel en neem veel water of thee.»
             (f("oké", 466.8, 466.9) - LEAD, "p2"),
             (f("en", 468.7, 468.8) - LEAD, "d3"),
             (f("heb", 472.9, 473.0) - LEAD, "p3"),
             (voice_start(f("nee", 475.6, 475.7)) - LEAD, "d4"),     # Scribe starts «Nee» 0.13 s late (voice ~475.53)
             (f("dank", 479.2, 479.3) - LEAD, "p4"),
             (f("graag", 480.85, 481.0) - LEAD, "d5")],             # «Graag gedaan. Beterschap.»
        13: [(f("waarschijnlijk", 484.5, 484.6) - LEAD, "waarschijnlijk"),
             (f("heb", 488.7, 488.8) - LEAD, "nodig"),
             (f("dat", 493.9, 494.0) - LEAD, "nietnodig"),
             (f("rust", 497.9, 498.0) - LEAD, "rust"),
             (f("neem", 501.9, 502.0) - LEAD, "neem"),
             (f("u", 508.05, 508.2) - LEAD, "pijn"),                # «U kunt … nemen als u pijn heeft. Usted puede tomar … si
                                                                   #   tiene dolor.»
             (f("heb", 516.6, 516.7) - LEAD, "recept"),
             (f("beterschap", 523.0, 523.1) - LEAD, "beterschap")],
        14: [(f("te", 540.4, 540.5) - LEAD, "intro"),              # (before: «Ya te he mostrado las frases más importantes …
                                                                   #   Estas van a ser las frases más útiles que hay que
                                                                   #   entender…» = title + subtitle, plain) «Te las dirá el
                                                                   #   recepcionista o el médico.»
             (f("waar", 544.9, 545.1) - LEAD, "b1"),
             (f("wat", 548.1, 548.2) - LEAD, "b2"),
             (f("een", 552.4, 552.5) - LEAD, "b3"),
             (f("neemt", 555.65, 555.8) - LEAD, "b4"),
             (f("de", 560.2, 560.3) - LEAD, "b5"),
             (f("komt", 563.95, 564.1) - LEAD, "b6"),
             (f("loopt", 567.05, 567.2) - LEAD, "b7"),
             (f("gaat", 571.15, 571.3) - LEAD, "b8"),
             (f("waar", 574.7, 574.8) - LEAD, "b9"),
             (f("hoe", 577.8, 577.9) - LEAD, "b10"),
             (f("gebruikt", 581.55, 581.7) - LEAD, "b11"),
             (f("heeft", 585.2, 585.3) - LEAD, "b12"),
             (f("u", 588.5, 588.6) - LEAD, "b13"),
             (f("beterschap", 591.6, 591.7) - LEAD, "b14")],
        15: [(f("imita", 601.65, 601.8) - LEAD, "intro"),           # (before: «Y estas son las frases más útiles para usar. Vamos
                                                                   #   a leerlas una vez más.» = title + subtitle, plain)
                                                                   #   «Imita mi pronunciación.»
             (f("ik", 605.0, 605.1) - LEAD, "g1"),
             (f("ik", 608.15, 608.3) - LEAD, "g2"),
             (f("ik", 613.05, 613.2) - LEAD, "g3"),
             (f("ik", 618.85, 619.0) - LEAD, "g4"),                 # «Ik heb pijn aan, in mijn.»
             (f("ik", 626.1, 626.2) - LEAD, "g5"),                 # «Ik moet veel hoesten. Niezen. Overgeven.»
             (f("een", 637.75, 637.9) - LEAD, "g6"),
             (f("helemaal", 642.0, 642.1) - LEAD, "g7"),
             (f("ik", 645.95, 646.1) - LEAD, "g8"),
             (f("heb", 651.5, 651.6) - LEAD, "g9"),
             (f("heb", 656.7, 656.8) - LEAD, "g10")],
        16: [(f("ahora", 668.7, 668.8) - LEAD, "obj1"),            # (before: «Y con esto ya estamos al final de la clase. Wat heb
                                                                   #   je geleerd? ¿Qué has aprendido?», plain)
             (f("entiendes", 673.2, 673.3) - LEAD, "obj2"),
             (f("y", 678.05, 678.2) - LEAD, "obj3"),                # «y sabes responder de forma sencilla…»
             (f("goed", 683.2, 683.3) - LEAD, "pie")],             # «Goed gedaan. Espero que ahora te sientas más seguro … No
                                                                   #   olvides de repasar todo lo que has aprendido…»
        17: [(f("doei", 696.5, 696.6) - LEAD, "doei"),             # (before: «Nos vemos en otra les.», plain)
             (696.96, "totsnel")],                                 # off the tail of «Doei!» (to ~696.94; 30 dB, hiss ≤ 6):
                                                                   #   0.26 s before «Tot» (voice 697.22)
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

    OPEN_IN_HL = {4}         # 4: the slide comes in the drill silence after «La cita.» (~1.2 s kept), 0.66 s before
                             #   the wachtkamer highlight with nothing said in between: it opens in wachtkamer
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
    for k, t in S.items():                            # slide changes must land in silence, after any final /s/
        print(f"  slide {k:2d} at {t:7.2f} ({db(t):.0f} dB, {hiss(t):.0f} dB > 3.5 kHz)", file=sys.stderr)
        if db(t) > QUIET or hiss(t) > HISS:
            print(f"  slide {k} change at {t:.2f} is on voice / hiss", file=sys.stderr)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if db(s["t"]) > QUIET and not any(abs(s["t"] - grid(a)) < 1e-6 for a, b in keep):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({db(s['t']):.0f} dB)", file=sys.stderr)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m7l5-bruto/les5.mp4", "slides": "../../.raw/render-m7l5",
            "out": "../../.raw/out/Modulo 7 - Leccion 5.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
