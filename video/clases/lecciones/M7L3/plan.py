#!/usr/bin/env python3
"""Edit plan of M7 L3 «Zich voelen» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M7L3/plan.py .raw/m7l3-bruto/scribe.json > lecciones/M7L3/plan.json   (from video/clases)
Source = ../../.raw/m7l3-bruto/les3.mp4: the raw, a real 30 fps (17965 frames, 598.8 s) and already in lip sync (D = 0,
measured).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…hoe je je voelt.»); the card /
row / objective being read is highlighted (LEAD s before the word; the plain slide when nothing specific is said);
slides change in the silence 0.15–0.4 s after the last word about the previous slide (0.25 s; 0.15 s when the
silence is short, so the slide still comes as early as possible before she speaks), except the answer slide
(Nakijken, 9), which arrives ~0.35 s before «A corregir la tarea.», so the task and its pause show the exercise
without answers.
Silences over 1.3 s → ~0.65 s of real silence: the voice end / start are found on the energy curve (QUIET dB; Scribe
word ends can be early or late; the gap is measured on Scribe and on the energy) and the cut leaves 0.35 s after the
voice + 0.30 s before the next word. Every cut is checked at the frame-grid time where lesson_video.py really cuts (it
rounds source times to 30 fps).
The student's time: «…la emoción que cabe mejor de las que acabo de introducir.» (slide 8, the task) is followed by
3.4 s of silence (353.72–357.12, ≤ 3.8 s): kept whole. She does not say «pausa», but it is the only beat between the
task and its answers (guion.md: «dejarlo de 3 a 4 s»).
The repetitions (each question / adjective / form said twice + its translation, slides 3–7, 10, 11) are her drill
pacing; their 1.3–2.3 s gaps follow the normal rule (> 1.3 s → ~0.65 s), like every other silence.
Removed by hand (all clean: whole sentences between silences, cuts at ≤ 29 dB on the frame grid):
  · «Aquí no son opcionales las palabras met u en las primeras dos frases.» (136.92–141.84, slide 4): a wrong rule —
    Hoe gaat het? on its own is neutral and also used with usted (guion.md «Errores de contenido», 2:16; the regel note
    on the slide says so, and was highlighted while she said the opposite). Cut 135.48–143.27: 0.34 s after «zich?»
    (voice ends ~135.14) + 0.31 s before «Para» (voice from ~143.58); 23 / 19 dB on the frame grid. Slide 5 opens in
    structuur on the jump; the regel note stays on slide 4 unhighlighted.
  · «La vida es una joya para mí.» (458.38–460.12, slide 10): a personal comment in odd Spanish; guion.md marks it as
    cuttable (7:38,4–7:40,9). Cut 458.20–461.00: 0.12 s after «súper.» (voice ends ~458.08; «La» starts at 458.32, so
    there is no more room) + 0.54 s before «Luego» (voice from ~461.54) = ~0.66 s of silence.
  · «Bastante bien, regular, no estoy mal.» (491.50–494.34, slide 10): a wrong statement — it glosses wel / redelijk /
    niet slecht as «bastante bien / regular / no estoy mal», while wel is «regular, voy tirando» and redelijk «bastante
    bien», which is what the slide shows (guion.md «Errores de contenido», 8:11). Cut 490.61–495.60: 0.35 s after
    «slecht.» (voice ends ~490.26) + 0.30 s before «Los» (voice from ~495.90).
  The other content errors stay in the audio: the deck already writes them correctly and they are not clean to cut, or
  are only imprecise: Hoe voel je je? / Hoe voelt u zich? as a greeting (the slide notes it), misselijk = «mareado»,
  «Puede estar peor.» (0.6 s gaps on both sides, the slide says «Podría ir peor.»), «se traduce a», «cabe», «Zij
  voelen zich verliefd» (the slide adds «Más natural: Zij zijn verliefd.»). Scribe's «Holandés Nowa» is «Holandés Nawar».
  The raw has no false starts, self-corrections or unintended repetitions (guion.md); the 1:33 tangled sentence stays.
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next
silence; a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to 0.2 s before a cut
waits for the next piece. A slide starts directly in its first highlight state when that highlight would come
< 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash: 4 usted, 5 structuur, 6 moe, 10 metme,
11 regla).
Deck keys used: 2 obj1/obj2/obj3 · 3 plain for «Preguntar cómo está alguien … y puedes decir:» (title + subtitle), gaat,
is, voel (from «O:»), haakjes («Las formas entre paréntesis son opcionales … La forma jou es más explícita que la forma
je.»), voorbeeld · 4 usted («La forma formal incluye la palabra u, usted.»), gaat, is, voelt (regel unused: her
sentence about it is cut) · 5 structuur («Para indicar una emoción … Ik ben. Ik voel me.»), blij … verward ·
6 moe … ontspannen · 7 plain for «El verbo zich voelen … un verbo reflexivo.» (title + subtitle), regla («Entonces, el
verbo cambia según el sujeto, pero también el reflexivo.»), plain for «Mira la tabla.», ik … zijmv · 8 plain (the task
and its pause; ik / zij / zijmv not used: she does not read the items) · 9 plain for «A corregir la tarea.», ik, zij,
zijmv, nota («No olvides que la palabra zij…») · 10 metme («Entonces, puedes indicar cómo estás … met me … met mij…»),
linea («La línea que ves en esta diapositiva…»), geweldig, fantastisch, super, plain for «Estas palabras se traducen a
fenomenal, fantástico, súper.», heelgoed (from «Luego,»), goed (from «Y»), plain for «Muy bien y bien.», wel, redelijk,
nietslecht, kanslechter («Los holandeses también suelen decir het gaat … het kan slechter. Puede estar peor.»),
nietgoed («Para indicar que no estoy bien, puedo decir het gaat niet goed.»: the whole sentence is about that row),
slecht («O más fuerte…»), heelslecht («E incluso…»), verschrikkelijk («Y para indicar que estoy pasando por la peor
fase de mi vida…») · 11 regla («Si alguien te lo ha preguntado primero…»), jou, u («Y en un contexto formal: En met u?»)
· 12 plain for «Bien, ahora estamos al final de la clase.», obj1, obj2, obj3, pie («Es importante practicar…») · 13 plain
for «Nos vemos en otra lección. Entonces, por ahora decimos:», doei (0.3 s before «Doei.», in the silence), totsnel
(0.2 s before «Tot snel.»: the most the 0.24 s silence after «luego:» allows).
Every deck slide is talked about (none skipped)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the raw is in lip sync (measured)
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.40, 598.78   # «Hallo» 0.70 (voice from ~0.72, ≤ 35 dB before); «Tot snel.» voice ends ~598.58 (source 598.81)
LEAD = 0.3
QUIET = 42


# Repetition drills (she says each form twice, the student repeats): informal/formal questions, the emotions, the
# zich voelen table (slides 3–7), the het gaat scale (10) and «En met jou / u» (11). Gaps there keep ~1.2 s (Rida, dic 2026).
DRILL = [(40.0, 337.0), (359.0, 452.0), (510.0, 560.0)]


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
    """a word Scribe starts in silence (> 0.3 s before any voice) starts at the voice onset"""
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
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les3.mp4"))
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
    manual = [(458.20, 461.00),   # «La vida es una joya para mí.» (personal comment; 0.12 s after «súper.» + 0.54 s
                                  #   before «Luego»: «La» starts 0.24 s after «súper.», no room for more)
              (490.61, 495.60),   # «Bastante bien, regular, no estoy mal.» (wrong glosses of wel / redelijk; 0.35 s
                                  #   after «slecht.» + 0.30 s before «Los»)
              (135.48, 143.27)]   # «Aquí no son opcionales las palabras met u en las primeras dos frases.» (wrong:
                                  #   Hoe gaat het? alone is also used with usted; 0.34 s after «zich?» + 0.31 s before «Para»)
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
        if db(grid(a)) > QUIET or db(grid(b)) > QUIET:
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {end_of(W, "introducir", 353, 353.1): "«…de las que acabo de introducir.» (slide 8, the task; no «pausa»)"}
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
            if drill:                                  # she says each word twice for the student to repeat: keep ~1.2 s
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
        """slide change in the silence: ~0.25 s after the real end of the last word; in a short silence it moves back to
        0.15 s after it, so the new slide arrives as early as it can before she talks about it (never < 0.1 s before)"""
        ve, vs = voice_end(prev_end), voice_start(next_start)
        return round(max(ve + 0.12, min(max(ve + 0.15, min(ve + 0.25, vs - 0.3)), vs - 0.1)), 2)

    def answers(next_start):
        """answer slide (Nakijken): ~0.35 s before she starts correcting (the pause stays on the question slide)"""
        return round(voice_start(next_start) - 0.35, 2)

    # ---- slides (raw time of the change) ----
    S = {
        2: change(end_of(W, "voelt", 12.3, 12.4), f("wat", 13.3, 13.4)),          # «…hoe je je voelt.» → «Wat ga je leren?»
        3: change(end_of(W, "gaat", 35.7, 35.8), f("preguntar", 38, 38.2)),       # «Preguntar cómo está alguien … informal y formal.»
        4: change(end_of(W, "jou", 115.4, 115.5), f("la", 116.3, 116.4)),         # «La forma formal incluye la palabra u, usted.»
        5: change(end_of(W, "zich", 134.8, 134.9), f("para", 143.5, 143.6)),      # «Para indicar una emoción…» (on the cut)
        6: change(end_of(W, "confundido", 204.6, 204.7), f("moe", 207.3, 207.5)), # «Moe.»
        7: change(end_of(W, "relajado", 248.6, 248.7), f("el", 249.9, 250)),      # «El verbo zich voelen, sentirse…»
        8: change(end_of(W, "sienten", 334.8, 334.9), f("ahora", 337.5, 337.6)),  # «Ahora intenta practicar … en esta tarea.»
        9: answers(f("a", 357.1, 357.2)),                                          # after the pause: «A corregir la tarea.»
        10: change(end_of(W, "plural", 397, 397.1), f("entonces", 399.8, 399.9)), # «Entonces, puedes indicar cómo estás…»
        11: change(end_of(W, "terrible", 537.3, 537.5), f("si", 538.5, 538.7)),   # «Si alguien te lo ha preguntado primero…»
        12: change(end_of(W, "usted", 559.5, 559.6), f("bien", 561, 561.1)),      # «Bien, ahora estamos al final de la clase.»
        13: change(end_of(W, "real", 591.1, 591.2), f("nos", 592.1, 592.2)),      # «Nos vemos en otra lección. … Doei. … Tot snel.»
    }
    HL = {
        2: [(f("vas", 16.9, 17) - LEAD, "obj1"),                   # «Vas a aprender a preguntar cómo está alguien…»
            (f("vas", 24.4, 24.5) - LEAD, "obj2"),                 # «Vas a entender y usar adjetivos…»
            (f("y", 31.3, 31.4) - LEAD, "obj3")],                  # «y a entender y usar las estructuras ik voel me y het gaat.»
        3: [(f("hoe", 49.6, 49.7) - LEAD, "gaat"),                 # «Hoe gaat het? … met je? … met jou?» (×2 each)
            (f("hoe", 66.7, 66.8) - LEAD, "is"),                   # «Hoe is het? … met je? … met jou?»
            (f("o", 83.3, 83.4) - LEAD, "voel"),                   # «O: Hoe voel je je?»
            (f("las", 89.6, 89.7) - LEAD, "haakjes"),              # «Las formas entre paréntesis son opcionales … La forma jou
                                                                   #   es más explícita que la forma je.»
            (f("ik", 112.9, 113) - LEAD, "voorbeeld")],            # «Ik voel me goed, maar hoe gaat het met jou?»
        4: [(f("la", 116.3, 116.4) - LEAD, "usted"),               # «La forma formal incluye la palabra u, usted.»
            (f("hoe", 120.9, 121) - LEAD, "gaat"),                 # «Hoe gaat het met u?» ×2
            (f("hoe", 126.6, 126.7) - LEAD, "is"),                 # «Hoe is het met u?» ×2
            (f("hoe", 131.7, 131.8) - LEAD, "voelt")],             # «Hoe voelt u zich?» ×2 (then «Aquí no son
                                                                   #   opcionales las palabras met u…» is cut; regel unused)
        5: [(f("para", 143.5, 143.6) - LEAD, "structuur"),         # «Para indicar una emoción … ik ben … o ik voel me … Lo
                                                                   #   seguimos con la emoción. Ik ben. Ik voel me.»
            (f("blij", 162.7, 162.8) - LEAD, "blij"),
            (f("verdrietig", 170.6, 170.7) - LEAD, "verdrietig"),
            (f("boos", 178.6, 178.7) - LEAD, "boos"),
            (f("bang", 186, 186.1) - LEAD, "bang"),
            (f("verbaasd", 192.5, 192.6) - LEAD, "verbaasd"),
            (f("verward", 199.9, 200) - LEAD, "verward")],
        6: [(f("moe", 207.3, 207.5) - LEAD, "moe"),
            (f("ziek", 214.2, 214.3) - LEAD, "ziek"),
            (f("misselijk", 221, 221.1) - LEAD, "misselijk"),
            (f("verliefd", 228.1, 228.2) - LEAD, "verliefd"),
            (f("beschaamd", 235.5, 235.6) - LEAD, "beschaamd"),
            (f("ontspannen", 243.8, 243.9) - LEAD, "ontspannen")],
        7: [(f("entonces", 256.5, 256.6) - LEAD, "regla"),         # «Entonces, el verbo cambia según el sujeto, pero también el
                                                                   #   reflexivo.» (the plain slide before: title + subtitle)
            (f("mira", 262.5, 262.7) - LEAD, None),               # «Mira la tabla.»: the whole table, plain
            (f("ik", 264.7, 264.8) - LEAD, "ik"),
            (f("jij", 273, 273.1) - LEAD, "jij"),
            (f("hij", 281.6, 281.7) - LEAD, "hij"),
            (f("zij", 290.5, 290.6) - LEAD, "zij"),
            (f("u", 299.4, 299.5) - LEAD, "u"),
            (f("wij", 308.2, 308.3) - LEAD, "wij"),
            (f("jullie", 317.8, 317.9) - LEAD, "jullie"),
            (f("zij", 327.5, 327.6) - LEAD, "zijmv")],
        9: [(f("ik", 360.1, 360.2) - LEAD, "ik"),                  # «Ik voel me moe. Yo me siento cansado.»
            (f("zij", 367.5, 367.6) - LEAD, "zij"),                # «Zij voelt zich boos. Ella se siente enfadada.»
            (f("zij", 375, 375.1) - LEAD, "zijmv"),                # «Zij voelen zich verliefd. Ellos se sienten enamorados.»
            (f("no", 381.8, 381.9) - LEAD, "nota")],               # «No olvides que la palabra zij puede referir a ella…»
        10: [(f("entonces", 399.8, 399.9) - LEAD, "metme"),        # «Entonces, puedes indicar cómo estás con ik ben o ik voel me
                                                                   #   … het gaat … met me o … met mij…»
             (f("la", 427.7, 427.8) - LEAD, "linea"),              # «La línea que ves en esta diapositiva va de la emoción más
                                                                   #   positiva, arriba, a la … más negativa, abajo.»
             (f("het", 436.7, 436.8) - LEAD, "geweldig"),
             (f("het", 442.4, 442.5) - LEAD, "fantastisch"),
             (f("het", 448.2, 448.3) - LEAD, "super"),
             (f("estas", 453.2, 453.3) - LEAD, None),             # «Estas palabras se traducen a fenomenal, fantástico,
                                                                   #   súper.»: three rows, plain
             (f("luego", 461.5, 461.7) - LEAD, "heelgoed"),        # «Luego, het gaat heel goed. Heel goed.»
             (f("y", 468.4, 468.5) - LEAD, "goed"),                # «Y het gaat goed. Goed.»
             (f("muy", 473.8, 473.9) - LEAD, None),               # «Muy bien y bien.»: two rows, plain
             (f("het", 476.7, 476.8) - LEAD, "wel"),
             (f("het", 481.4, 481.5) - LEAD, "redelijk"),
             (f("het", 486.4, 486.5) - LEAD, "nietslecht"),        # («Bastante bien, regular, no estoy mal.» is cut)
             (f("los", 495.9, 496) - LEAD, "kanslechter"),         # «Los holandeses también suelen decir het gaat … o het kan
                                                                   #   slechter. Puede estar peor.»
             (f("para", 505.1, 505.2) - LEAD, "nietgoed"),         # «Para indicar que no estoy bien, puedo decir het gaat niet
                                                                   #   goed. Niet goed. No estoy bien.»
             (f("o", 513.1, 513.2) - LEAD, "slecht"),              # «O más fuerte, het gaat slecht. Slecht. Mal.»
             (f("e", 519.7, 519.8) - LEAD, "heelslecht"),          # «E incluso het gaat heel slecht. Heel slecht. Muy mal.»
             (f("y", 527.7, 527.8) - LEAD, "verschrikkelijk")],    # «Y para indicar que estoy pasando por la peor fase de mi
                                                                   #   vida, puedo decir que het gaat verschrikkelijk. …»
        11: [(f("si", 538.5, 538.7) - LEAD, "regla"),              # «Si alguien te lo ha preguntado primero … puedes decir en un
                                                                   #   contexto informal:»
             (f("en", 546.6, 546.7) - LEAD, "jou"),                # «En met jou? En met jou? ¿Y tú?»
             (f("y", 552.9, 553) - LEAD, "u")],                    # «Y en un contexto formal: En met u? En met u? ¿Y usted?»
        12: [(f("has", 563.8, 563.9) - LEAD, "obj1"),              # «Has aprendido a preguntar cómo está alguien…»
             (f("además", 570.5, 570.6) - LEAD, "obj2"),           # «Además, has aprendido a entender y usar adjetivos…»
             (f("y", 578.2, 578.3) - LEAD, "obj3"),                # «Y por fin, ahora entiendes y sabes usar las estructuras…»
             (f("es", 585.6, 585.7) - LEAD, "pie")],               # «Es importante practicar con estas palabras y estructuras…»
        13: [(f("doei", 595.8, 596) - LEAD, "doei"),               # «Doei.» (in the silence after «decimos:»)
             (max(f("tot", 597.8, 597.9) - LEAD,                   # «Tot snel.»: only ~0.24 s of silence after
                  voice_end(end_of(W, "luego", 597.1, 597.2)) + 0.04), "totsnel")],   # «luego:», lit 0.2 s before it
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

    OPEN_IN_HL = set()       # none needed: 4, 5, 6, 10 and 11 open in their first highlight by the rule below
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
    plan = {"raw": "../../.raw/m7l3-bruto/les3.mp4", "slides": "../../.raw/render-m7l3",
            "out": "../../.raw/out/Modulo 7 - Leccion 3.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
