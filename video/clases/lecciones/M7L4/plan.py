#!/usr/bin/env python3
"""Edit plan of M7 L4 «Sinds» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M7L4/plan.py .raw/m7l4-bruto/scribe.json > lecciones/M7L4/plan.json   (from video/clases)
Source = ../../.raw/m7l4-bruto/les4.mp4: the raw, a real 30 fps (22936 frames, 764.5 s) and already in lip sync (D = 0;
measured −0.12 s, the in-sync reference).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…in een medische context kunt
gebruiken.»); the card / row / objective being read is highlighted (LEAD s before the word; the plain slide when nothing
specific is said); slides change in the silence 0.15–0.4 s after the last word about the previous slide (0.25 s; 0.15 s
when the silence is short), except the answer slide (Nakijken, 14), which arrives ~0.35 s before «Te daré las
respuestas correctas.», so the task and its pause show the exercise without answers.
Silences over 1.3 s → ~0.65 s of real silence (voice end / start found on the energy curve, QUIET dB; the cut leaves
0.35 s after the voice + 0.30 s before the next word), checked at the frame-grid time where lesson_video.py really cuts.
DRILL (she says each form twice + the translation for the student to repeat: the days, months and other moments on
slides 6–9, «al. | Al.» on 10 and the al + duration rows on 11): gaps there keep ~1.2 s.
The student's time: «Pon el vídeo en pausa para escribir o decir las frases.» (slide 13) is followed by 3.1 s of
silence (≤ 3.8 s): kept whole.

DECIDED BY RIDA (option A): the lesson teaches «sinds» + a moment and «al» + a duration, nothing about «geleden». Every
passage that says «sinds» + a duration is wrong or that «sinds … geleden» is the right form is cut (all between
silences, cut points on the energy curve, dB printed at the frame grid):
  1. 389.39–398.58 «Lo que ya vimos en un ejemplo al inicio de esta clase es que sinds no se puede usar para indicar la
     duración de una molestia física.» (slide 10 comes in on the jump)
  2. 404.61–420.74 «no se suele usar sinds. Entonces, estas formulaciones son incorrectas. Sinds drie dagen, sinds twee
     weken. Porque drie dagen y twee weken no son referencias temporales, momentos específicos.» What is left: «Si el
     doctor no quiere saber el momento cuando empezó el dolor, sino la duración, | para esto se usa al. Al.» (the
     silence after «duración,» is only 0.3 s, so the join keeps it whole + 0.30 s before «Para»).
  3. 441.03–469.74 «También es posible añadir geleden. Geleden. Después de sinds … Sinds twee weken geleden.» (all the
     geleden explanation).
  4. 474.68–481.30 «no es correcta la frase: Ik heb sinds twee jaar last van mijn buik. En lugar de eso,» → «Entonces,
     para decir: "Me duele la barriga desde hace dos años", | puedes decir: Ik heb al twee jaar last van mijn buik.»
     «eso,» runs into «puedes» (no silence): the cut ends at 481.300, the frame in the /p/ closure (40–42 dB).
  5. 485.01–489.84 «O: Ik heb sinds twee jaar geleden last van mijn buik.»
  6. 641.44–644.41 «o: Sinds twee dagen geleden.» (slide 12, the example) → «Y puedo decir: Al twee dagen. | Ahora te
     toca a ti…»
  7. 672.83–682.91 «Sinds vier dagen geleden. Recuerda que puedes decir la frase: Al vier dagen o: Sinds vier dagen
     geleden.» (Nakijken, borst)
  8. 696.83–699.93 «Sinds een week geleden.» (arm)   9. 712.16–715.85 «Sinds vier maanden geleden.» (bil)
  10. 725.47–730.23 «Al zes jaar. Sinds zes jaar geleden.» (hart: the deck says «Al vier jaar», 2022 → 2026). The
     question «Hoe lang heb je al last van je hart?» stays, then ~1.4 s of hart2 (answer on screen) in silence; slide 15
     comes 0.35 s before «Vale».
  Not cut: «Después de la palabra sinds, siempre es una referencia temporal.» (2:41: fits option A); «…dicen algo como sints.
  Otros dicen sins.» (2:10–2:13: two pronunciations contrasted, no slip. Scribe writes «sins» twice (2nd at logprob −0.9),
  but the 1st token has a ~45 ms stop closure between /n/ and /s/ (131.03–131.08, broadband down to ~33 dB) = «sints»,
  the 2nd goes straight from /n/ into a loud /s/ (133.22–133.26, no gap) = «sins»; both forms are on the uitspraak card); «ya je es igual a tú» (a filler); «se traduce a»; «Sinds november / december → Noviembre / Diciembre» (the
  slide writes «Desde»). The raw has no false starts or unintended repetitions (guion.md).
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next
silence; a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to 0.2 s before a cut
waits for the next piece. A slide starts directly in its first highlight state when that highlight would come
< 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash).
Deck keys used: 2 plain for «Wat ga je leren? ¿Qué vas a aprender?», obj1–obj4 · 3 wanneerje, wanneeru (from «O:»),
formeel («Recuerda que la única diferencia es la formalidad…»), plain for «Estas dos frases … se traducen a: ¿Desde
cuándo…? Con esta pregunta…» (both cards) and «El médico también puede preguntar:», hoelangje, hoelangu, plain for
«¿Desde hace cuánto tiempo…? Ahora quiere saber la duración…», regla («En el español usamos la palabra desde … hoe lang
al … para la duración.») · 4 plain for «La palabra sinds es muy importante…», voorbeeld (from «Mira el ejemplo:»),
uitspraak («Muchos holandeses…» to «Cada pronunciación se entiende.») · 5 regla (opens in it), plain for «Mira los
ejemplos:», zondag, jaar2024, maart · 6 regla, maandag … zondag · 7 regla, januari … juni · 8 juli … december · 9 plain for
«Además, sinds puede llevar otra referencia temporal.» (the subtitle), vandaag … vorigjaar · 10 al (opens in it: «Si el
doctor … sino la duración, para esto se usa al. Al. Lo que se traduce a ya o desde hace.»), driedagen, tweeweken, plain
for «Me duele desde hace tres días, desde hace dos semanas.» (both rows), buik («Entonces, para decir…») · 11 plain for
«En resumen, después de la palabra al viene una indicación de una duración. Aquí ves algunos ejemplos.» (the subtitle),
uur … heellang, paar · 12 plain for «Vamos a aplicar … Tienes que contestar a estas dos preguntas:», vraag1, vraag2,
consigna («Primero, tienes que terminar la pregunta…»), rug («Aquí, en este ejemplo, será rug, espalda.»), antw1
(«Entonces, la primera pregunta será: …Sinds maandag.»), antw2 («Luego pregunto: …Al twee dagen») · 13 opdracht (opens in
it: «Ahora te toca a ti…»), pauze («Pon el vídeo en pausa…» + the pause) · 14 plain for «Te daré las respuestas
correctas.», borst1, borst2, arm1, arm2, bil1, bil2, hart1, hart2 · 15 plain for «Vale, ya hemos llegado al final…»,
obj1–obj4 · 16 goed (opens in it), oefenen («Siempre es importante practicar … practica en la vida real.»), dankjewel,
volgende. Every deck slide is talked about (none skipped)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the raw is in lip sync (measured −0.12 s, the in-sync reference)
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.70, 764.30   # «Hallo» 1.00 (voice from ~1.00, ≤ 32 dB before); «les.» voice ends ~764.10 (raw ends 764.50)
LEAD = 0.3
QUIET = 42

# Repetition drills (each form twice + translation, the student repeats): the rows of slides 6 (days), 7–8 (months),
# 9 (other moments), «al. | Al.» (10) and the al + duration rows (11). Gaps there keep ~1.2 s (Rida, dic 2026); the
# silences into the next section («…Desde el domingo. | Sinds también puede llevar un mes…», «Diciembre. | Además…»,
# «…algunos ejemplos. | Al een uur.», «…años. | Vamos a aplicar…») follow the normal rule.
DRILL = [(174.0, 224.5), (230.0, 314.9), (321.5, 388.5), (421.0, 426.0), (498.5, 576.5)]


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
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les4.mp4"))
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
        """cut the words from r1 (start) to r2 (end) between the kept words ending at k1 and starting at k2: 0.35 s after
        the voice of k1 (never closer than 0.05 s to r1) … 0.30 s before the voice of k2 (never closer than 0.05 s to r2)"""
        a = min(voice_end(k1) + after, voice_start(r1) - 0.05)
        b = max(voice_start(k2) - before, voice_end(r2) + 0.05)
        return round(a, 2), round(b, 2)

    # ---- manual cuts (raw time): option A, nothing that says «sinds» + duration is wrong or teaches «sinds … geleden» ----
    manual = [
        mcut(e("pasado", 388.5, 388.6), f("lo", 389.9, 390), e("física", 397.8, 397.9), f("si", 398.9, 399)),
        #   «Lo que ya vimos … sinds no se puede usar para indicar la duración de una molestia física.»
        mcut(e("duración", 403.6, 403.7), f("no", 404.7, 404.8), e("específicos", 419.4, 419.5), f("para", 421, 421.1)),
        #   «no se suele usar sinds. Entonces, estas formulaciones son incorrectas. Sinds drie dagen, sinds twee weken.
        #    Porque drie dagen y twee weken no son referencias temporales, momentos específicos.»
        mcut(e("semanas", 440.2, 440.3), f("también", 442.1, 442.2), e("geleden", 468.4, 468.5), f("entonces", 470, 470.1)),
        #   «También es posible añadir geleden. Geleden. … Sinds drie dagen geleden. Sinds twee weken geleden.»
        (round(min(voice_end(e("años", 473.8, 473.9)) + 0.35, voice_start(f("no", 474.9, 475)) - 0.05), 2), 481.30),
        #   «no es correcta la frase: Ik heb sinds twee jaar last van mijn buik. En lugar de eso,» («eso,» runs into
        #    «puedes»: the cut ends on the frame in the /p/ closure, 481.300, 40–42 dB)
        mcut(e("buik", 484.4, 484.5), f("o", 485.4, 485.5), e("buik", 489, 489.1), f("en", 490.1, 490.2)),
        #   «O: Ik heb sinds twee jaar geleden last van mijn buik.»
        mcut(e("dagen", 640.4, 640.5), f("o", 641.8, 641.9), e("geleden", 643.5, 643.6), f("ahora", 644.7, 644.8)),
        #   «o: Sinds twee dagen geleden.» (the example on slide 12)
        mcut(e("dagen", 672, 672.1), f("sinds", 673.4, 673.5), e("geleden", 681.1, 681.2), f("sinds", 683.2, 683.3)),
        #   «Sinds vier dagen geleden. Recuerda que puedes decir la frase: Al vier dagen o: Sinds vier dagen geleden.»
        mcut(e("week", 696.1, 696.2), f("sinds", 697.4, 697.5), e("geleden", 698, 698.1), f("sinds", 700.2, 700.3)),
        #   «Sinds een week geleden.»
        mcut(e("maanden", 711.2, 711.3), f("sinds", 712.9, 713), e("geleden", 713.8, 713.9), f("sinds", 716.1, 716.2)),
        #   «Sinds vier maanden geleden.»
    ]
    vale = voice_start(f("vale", 731, 731.1))
    manual.append((round(voice_start(f("al", 725.5, 725.6)) - 0.05, 2), round(vale - 0.75, 2)))
    #   «Al zes jaar. Sinds zes jaar geleden.» (the deck: «Al vier jaar»): ~1.0 s of silence after «hart?» + 0.75 s before
    #   «Vale», slide 15 from 0.35 s before it → hart2 with its answer on screen for ~1.4 s
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
        if db(grid(a)) > QUIET or db(grid(b)) > QUIET:
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {e("frases", 654.7, 654.8): "«Pon el vídeo en pausa para escribir o decir las frases.» (slide 13)"}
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
        2: change(e("gebruiken", 13, 13.1), f("wat", 14.6, 14.7)),               # «…kunt gebruiken.» → «Wat ga je leren?»
        3: 35.80,                                                                 # «Cuando tienes una cita médica…»: the final
                                                                                  #   /s/ of «…con sinds.» is quiet broadband
                                                                                  #   (< QUIET) but runs to ~35.60 above 3.5 kHz,
                                                                                  #   so change() would land in it; 0.2 s after
                                                                                  #   it, 0.62 s before «Cuando» (36.42)
        4: change(e("duración", 111.4, 111.5), f("la", 113.7, 113.8)),           # «La palabra sinds es muy importante…»
        5: change(e("entiende", 135.8, 135.9), f("sinds", 137.8, 137.9)),        # «Sinds quiere decir desde cierto momento…»
        6: change(e("marzo", 160.1, 160.2), f("después", 161.3, 161.4)),         # «Después de la palabra sinds…»
        7: change(e("domingo", 224.4, 224.5), f("sinds", 226.8, 226.9)),         # «Sinds también puede llevar un mes del año.»
        8: change(e("junio", 270.1, 270.2), f("sinds", 272, 272.1)),             # «Sinds juli.»
        9: change(e("diciembre", 314.3, 314.4), f("además", 317.1, 317.2)),      # «Además, sinds puede llevar otra referencia…»
        10: change(e("pasado", 388.5, 388.6), f("si", 398.9, 399)),              # «Si el doctor no quiere saber el momento…»
                                                                                  #   (on the jump of cut 1)
        11: change(e("buik", 484.4, 484.5), f("en", 490.1, 490.2)),              # «En resumen, después de la palabra al…»
                                                                                  #   (on the jump of cut 5)
        12: change(e("años", 576.3, 576.4), f("vamos", 579.7, 579.8)),           # «Vamos a aplicar … en una tarea.»
        13: change(e("dagen", 640.4, 640.5), f("ahora", 644.7, 644.8)),          # «Ahora te toca a ti…» (on the jump of cut 6)
        14: answers(f("te", 658.4, 658.5)),                                       # after the pause: «Te daré las respuestas…»
        15: round(vale - 0.35, 2),                                                # «Vale, ya hemos llegado al final…» (after
                                                                                  #   ~1.4 s of hart2: its answer is cut)
        16: 751.50,                                                               # «Heel goed gedaan.»: same as slide 3, the
                                                                                  #   final /s/ of «…con sinds.» runs to ~751.33
                                                                                  #   above 3.5 kHz (change() gives 751.39); 0.17 s
                                                                                  #   after it, 0.32 s before «Heel» (751.82)
    }
    HL = {
        2: [(f("después", 17.7, 17.8) - LEAD, "obj1"),             # «Después de esta clase vas a entender qué significa…»
            (f("además", 24.2, 24.3) - LEAD, "obj2"),              # «Además, vas a comprender referencias temporales…»
            (f("a", 29.3, 29.4) - LEAD, "obj3"),                   # «a indicar desde hace cuánto tiempo te duele algo»
            (f("y", 32.6, 32.7) - LEAD, "obj4")],                  # «y a formar frases simples con sinds.»
        3: [(f("sinds", 42.4, 42.5) - LEAD, "wanneerje"),          # «Sinds wanneer heb je last van je?»
            (f("o", 45, 45.1) - LEAD, "wanneeru"),                 # «O: Sinds wanneer heeft u last van uw?»
            (f("recuerda", 48.3, 48.4) - LEAD, "formeel"),         # «Recuerda que la única diferencia es la formalidad…»
            (f("estas", 56.9, 57) - LEAD, None),                  # «Estas dos frases … se traducen a: ¿Desde cuándo…?» (both
                                                                   #   cards) «Con esta pregunta … el momento…», «El médico
                                                                   #   también puede preguntar:»: plain
            (f("hoe", 75.7, 75.8) - LEAD, "hoelangje"),            # «Hoe lang heb je al last van je?»
            (f("hoe", 77.9, 78) - LEAD, "hoelangu"),               # «Hoe lang heeft u al last van uw?»
            (f("desde", 79.7, 81) - LEAD, None),                  # «¿Desde hace cuánto tiempo te/le duele/duelen? Ahora quiere
                                                                   #   saber la duración…»: both cards, plain
            (f("en", 90.1, 90.2) - LEAD, "regla")],                # «En el español usamos la palabra desde … hoe lang al …
                                                                   #   para la duración.»
        4: [(f("mira", 117.8, 117.9) - LEAD, "voorbeeld"),         # «Mira el ejemplo: Sinds wanneer heb je pijn aan je
                                                                   #   schouder? ¿Desde cuándo te duele el hombro?»
            (f("muchos", 125.8, 125.9) - LEAD, "uitspraak")],      # «Muchos holandeses no pronuncian la d … dicen algo como
                                                                   #   sints. Otros dicen sins. Cada pronunciación se entiende.»
        5: [(f("sinds", 137.8, 137.9) - LEAD, "regla"),            # «Sinds quiere decir desde cierto momento … y sigue habiendo.»
            (f("mira", 148.7, 148.8) - LEAD, None),               # «Mira los ejemplos:»: the three, plain
            (f("sinds", 150.2, 150.3) - LEAD, "zondag"),
            (f("sinds", 153.3, 153.4) - LEAD, "jaar2024"),
            (f("sinds", 158.4, 158.5) - LEAD, "maart")],
        6: [(f("después", 161.3, 161.4) - LEAD, "regla"),          # «Después de la palabra sinds … un día de la semana. A
                                                                   #   diferencia del español, no usamos un artículo…»
            (f("sinds", 174.9, 175) - LEAD, "maandag"),
            (f("sinds", 182.5, 182.6) - LEAD, "dinsdag"),
            (f("sinds", 189.9, 190) - LEAD, "woensdag"),
            (f("sinds", 197.5, 197.6) - LEAD, "donderdag"),
            (f("sinds", 204.8, 204.9) - LEAD, "vrijdag"),
            (f("sinds", 212.2, 212.3) - LEAD, "zaterdag"),
            (f("sinds", 219.6, 219.7) - LEAD, "zondag")],
        7: [(f("sinds", 226.8, 226.9) - LEAD, "regla"),            # «Sinds también puede llevar un mes del año.»
            (f("sinds", 230.2, 230.3) - LEAD, "januari"),
            (f("sinds", 237.5, 237.6) - LEAD, "februari"),
            (f("sinds", 244.7, 244.8) - LEAD, "maart"),
            (f("sinds", 251.7, 251.8) - LEAD, "april"),
            (f("sinds", 258.2, 258.3) - LEAD, "mei"),
            (f("sinds", 265.4, 265.5) - LEAD, "juni")],
        8: [(f("sinds", 272, 272.1) - LEAD, "juli"),
            (f("sinds", 279, 279.1) - LEAD, "augustus"),
            (f("sinds", 286.7, 286.8) - LEAD, "september"),
            (f("sinds", 294.6, 294.7) - LEAD, "oktober"),
            (f("sinds", 302.1, 302.2) - LEAD, "november"),
            (f("sinds", 309.6, 309.7) - LEAD, "december")],
        9: [(f("sinds", 321.8, 321.9) - LEAD, "vandaag"),          # (before: «Además, sinds puede llevar otra referencia
                                                                   #   temporal.» = the subtitle, plain)
            (f("sinds", 328.2, 328.3) - LEAD, "vanochtend"),
            (f("sinds", 335.8, 335.9) - LEAD, "vannacht"),
            (f("sinds", 343.3, 343.4) - LEAD, "gisteren"),
            (f("sinds", 350, 350.1) - LEAD, "eergisteren"),
            (f("sinds", 358.1, 358.2) - LEAD, "weekend"),
            (f("sinds", 366.3, 366.4) - LEAD, "vorigeweek"),
            (f("sinds", 374.8, 374.9) - LEAD, "vorigemaand"),
            (f("sinds", 382.9, 383) - LEAD, "vorigjaar")],
        10: [(f("si", 398.9, 399) - LEAD, "al"),                   # «Si el doctor no quiere saber el momento … sino la duración,
                                                                   #   | para esto se usa al. Al. Lo que se traduce a ya o desde
                                                                   #   hace.»
             (f("al", 430.1, 430.2) - LEAD, "driedagen"),          # «Al drie dagen.»
             (f("al", 433.8, 433.9) - LEAD, "tweeweken"),          # «Al twee weken.»
             (f("me", 436.5, 436.6) - LEAD, None),                # «Me duele desde hace tres días, desde hace dos semanas.»:
                                                                   #   both rows, plain
             (f("entonces", 470, 470.1) - LEAD, "buik")],          # «Entonces, para decir: "Me duele la barriga desde hace dos
                                                                   #   años", | puedes decir: Ik heb al twee jaar last van mijn
                                                                   #   buik.»
        11: [(f("al", 499, 499.1) - LEAD, "uur"),                  # (before: «En resumen, después de la palabra al viene una
                                                                   #   indicación de una duración. Aquí ves algunos ejemplos.»
                                                                   #   = the subtitle, plain)
             (f("al", 506.1, 506.2) - LEAD, "dag"),
             (f("al", 512.5, 512.6) - LEAD, "week"),
             (f("al", 518.7, 518.8) - LEAD, "maand"),
             (f("al", 525, 525.1) - LEAD, "jaar"),
             (f("al", 531.8, 531.9) - LEAD, "tweedagen"),
             (f("al", 539.2, 539.3) - LEAD, "drieweken"),
             (f("al", 546.8, 546.9) - LEAD, "heellang"),
             (f("al", 554.1, 554.2) - LEAD, "paar")],              # «Al een paar, een aantal uur, dagen … Unos, unas horas…»
        12: [(f("sinds", 586.7, 586.8) - LEAD, "vraag1"),          # (before: «Vamos a aplicar … Tienes que contestar a estas
                                                                   #   dos preguntas:», plain) «Sinds wanneer heb je last van
                                                                   #   je...? ¿Desde cuándo te duele el/la...?»
             (f("y", 592.5, 592.6) - LEAD, "vraag2"),              # «Y: Hoe lang heb je al last van je...? ¿Desde hace…?»
             (f("primero", 598.9, 599) - LEAD, "consigna"),        # «Primero, tienes que terminar la pregunta con la parte del
                                                                   #   cuerpo o el órgano que se ve en la imagen.»
             (f("aquí", 605.1, 605.2) - LEAD, "rug"),              # «Aquí, en este ejemplo, será rug, espalda.»
             (f("entonces", 609.6, 609.7) - LEAD, "antw1"),        # «Entonces, la primera pregunta será: Sinds wanneer heb je
                                                                   #   last van je rug? … Entonces, digo: Sinds maandag.»
             (f("luego", 626.8, 626.9) - LEAD, "antw2")],          # «Luego pregunto: Hoe lang heb je al last van je rug? …
                                                                   #   Y puedo decir: Al twee dagen»
        13: [(f("ahora", 644.7, 644.8) - LEAD, "opdracht"),        # «Ahora te toca a ti hacer y contestar las siguientes
                                                                   #   preguntas sobre estas cuatro imágenes y líneas de tiempo.»
             (f("pon", 651.9, 652.1) - LEAD, "pauze")],            # «Pon el vídeo en pausa…» + the 3.1 s pause
        14: [(f("sinds", 661.8, 661.9) - LEAD, "borst1"),          # (before: «Te daré las respuestas correctas.», plain)
             (f("hoe", 668.3, 668.4) - LEAD, "borst2"),            # «Hoe lang…borst? Al vier dagen.»
             (f("sinds", 683.2, 683.3) - LEAD, "arm1"),            # «Sinds wanneer … arm o armen? Sinds vorige week.»
             (f("hoe", 691.6, 691.7) - LEAD, "arm2"),              # «Hoe lang … arm, armen? Al een week.»
             (f("sinds", 700.2, 700.3) - LEAD, "bil1"),            # «Sinds wanneer … bil, billen? Sinds februari.»
             (f("hoe", 706.9, 707) - LEAD, "bil2"),                # «Hoe lang … bil, billen? Al vier maanden.»
             (f("sinds", 716.1, 716.2) - LEAD, "hart1"),           # «Sinds wanneer … hart? Sinds 2022.»
             (f("hoe", 722.6, 722.7) - LEAD, "hart2")],            # «Hoe lang heb je al last van je hart?» (answer cut)
        15: [(f("ahora", 736, 736.1) - LEAD, "obj1"),              # (before: «Vale, ya hemos llegado al final de la clase.
                                                                   #   ¿Qué has aprendido entonces?», plain)
             (f("comprendes", 740.6, 740.7) - LEAD, "obj2"),
             (f("además", 744.9, 745) - LEAD, "obj3"),
             (f("y", 748.6, 748.7) - LEAD, "obj4")],
        16: [(f("heel", 751.8, 751.9) - LEAD, "goed"),             # «Heel goed gedaan.»
             (f("siempre", 753.7, 753.8) - LEAD, "oefenen"),       # «Siempre es importante practicar … haz los ejercicios
                                                                   #   adicionales y practica en la vida real.»
             (f("dank", 761.4, 761.5) - LEAD, "dankjewel"),        # «Dank je wel voor je aandacht.»
             (f("tot", 763.1, 763.2) - LEAD, "volgende")],         # «Tot de volgende les.»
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
        hl = HL.get(k, [])
        # the first highlight comes with the slide: no 1–2 frame flash of the plain slide, nor a < 0.5 s one in which
        # nothing is said
        if hl:
            th = hl[0][0]
            dt = out_time(th) - out_time(t)
            silent = not any(t < x["start"] < th + LEAD for x in W)
            if dt < 0.1 or (silent and dt < 0.5):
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
    plan = {"raw": "../../.raw/m7l4-bruto/les4.mp4", "slides": "../../.raw/render-m7l4",
            "out": "../../.raw/out/Modulo 7 - Leccion 4.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
