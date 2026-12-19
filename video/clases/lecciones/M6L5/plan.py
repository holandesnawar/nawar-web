#!/usr/bin/env python3
"""Edit plan of M6 L5 «Tegenstellingen» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M6L5/plan.py .raw/m6l5-bruto/scribe.json > lecciones/M6L5/plan.json   (from video/clases)
Source = ../../.raw/m6l5-bruto/les5_src.mp4: the raw remuxed, a real 30 fps and already in lip sync (D = 0).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…over tegenstellingen.»); the
card / row / objective being read is highlighted (LEAD s before the word); slides change in the silence after the
last word about the previous slide, except the answer slides (Nakijken), which arrive ~0.35 s before she starts
correcting, so the pause shows the exercise without answers.
Silences over 1.3 s → ~0.65 s of real silence: the voice end / start are found on the energy curve (QUIET dB; Scribe
word ends can be early or late) and the cut leaves 0.35 s after the voice + 0.30 s before the next word. Every cut is
checked at the frame-grid time where lesson_video.py really cuts (it rounds source times to 30 fps). Kept whole (the
student's time, all ≤ 3.8 s): «Pon el vídeo en pausa.» (2.0 s, slide 19), «Pon el vídeo en pausa para hacer la
tarea.» (2.0 s, slide 26) and the 1.6 s after «…los adjetivos que acabamos de discutir.» (slide 10: she does not say
«pausa», but it is the only beat between the task and its answers).
Not a pronunciation lesson: the 1.0–1.9 s gaps between «Het huis is klein. | La casa es pequeña. | Een klein huis…»
are her pacing, not drills for the student to repeat → the normal rule (> 1.3 s → ~0.65 s).
Removed: nothing by hand. The raw is clean: no slips, false starts, self-corrections or unintended repetitions, and
the grammar she explains matches the deck (slide 4: de/het → -e, een + de-woord -e / een + het-woord no -e, plural
always -e; slide 5: «si usamos dos de las mismas vocales, se pierde una vocal en la forma con e», groot → grote,
traditioneel → traditionele, hoog → hoge, «pero … más de dos vocales o no son las mismas» oud/nieuw/mooi). Every
energy blip in her gaps is a breath (≤ 0.15 s), nothing Scribe missed. Scribe's «Holandés Nowa» is «Holandés Nawar».
Scribe starts three words ~1 s early («"Het huis is traditioneel"» 598.22, «"De badkamer"» 651.24, «"De werkkamer"»
655.80: silence until 599.46 / 652.17 / 656.87); fix_starts() moves them to the voice onset, so the gap logic and
the a2 / a1 / a2 highlights use the real start.
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next
silence; a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to 0.2 s before a cut
waits for the next piece. A slide starts directly in its first highlight state when that highlight would come
< 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash: the adjective pairs 7–9, 15–18 and
slide 22; on 13 / 14 the plain slide shows ~0.7 / 0.6 s before «De badkamer is krap» / «Het bed is breed»).
Slide 25 opens in ej3 (OPEN_IN_HL): «Tenemos otro ejemplo:» introduces that sentence and runs into «"De kamer…» with
no silence (a 20 ms dip at 609.02), so a switch there would land on the word with no lead.
Slide 2 comes at 11.84: only 0.18 s of real silence between «…tegenstellingen.» and «Wat ga je leren?» (11.72–11.90).
Changes 6, 7, 8, 9, 22 and 28 fall in / just before a shortened silence and go on the jump cut (~0.35 s after the last
word, ~0.3 s before the next one in the output).
Every deck slide is talked about (none skipped). Slides 10 / 19 stay plain during the task (she does not read the
three sentences); slide 26 has no highlight keys."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the raw is in lip sync
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.55, 693.25   # «Hallo» 1.02 (quiet before, ≤ 29 dB); «Doeg!» voice ends ~693.20 (audio ends 693.27)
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
    """a word Scribe starts in silence (> 0.3 s before any voice, e.g. «"Het» 598.22–599.62) starts at the voice onset"""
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
    db = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les5_src.mp4"))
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
    manual = []                   # none: no slips / false starts / wrong Dutch or Spanish in this raw (see docstring)
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {end_of(W, "discutir", 307, 308): "…los adjetivos que acabamos de discutir. (slide 10, no «pausa»)",
              end_of(W, "pausa", 503, 504): "Pon el vídeo en pausa. (slide 19)",
              end_of(W, "tarea", 646, 647): "Pon el vídeo en pausa para hacer la tarea. (slide 26)"}
    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        if any(abs(a["end"] - p) < 0.01 for p in pauses):
            if g > 3.8:
                s0, e0 = a["end"] + 0.4, b["start"] - 3.1
                cuts.append((s0, e0))
                print(f"  pause {a['end']:.2f}–{b['start']:.2f} ({g:.2f} s) → cut {s0:.2f}–{e0:.2f}: "
                      f"{db(s0):.0f} / {db(e0):.0f} dB", file=sys.stderr)
            else:
                print(f"  pause {a['end']:.2f}–{b['start']:.2f} ({g:.2f} s) kept whole", file=sys.stderr)
            continue
        if g > 1.3:
            ve, vs = a["end"], b["start"]              # the real voice end / start (Scribe ends can be early or late)
            while db(ve) <= QUIET and db(ve - 0.01) <= QUIET and ve > max(a["start"], a["end"] - 0.3):
                ve -= 0.01
            while db(vs) <= QUIET and db(vs + 0.01) <= QUIET and vs < min(b["end"], b["start"] + 0.3):
                vs += 0.01
            while vs - ve > 0.1 and not all(db(ve + i * 0.01) <= QUIET for i in range(3)):
                ve += 0.01
            while vs - ve > 0.1 and not all(db(vs - i * 0.01) <= QUIET for i in range(3)):
                vs -= 0.01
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

    # ---- slides (raw time of the change) ----
    S = {
        2: change(end_of(W, "tegenstellingen", 10, 11), f("wat", 11.5, 12.5)),      # «…over tegenstellingen.» → «Wat ga je leren?»
        3: change(end_of(W, "frase", 32, 33), f("miramos", 33, 34)),               # «Miramos algunos ejemplos.» (klein / groot)
        4: change(end_of(W, "grande", 67, 68), f("como", 68, 69)),                 # «Como tal vez ya has visto, podemos usar dos
                                                                                   #   formas del adjetivo, … con y … sin e»
        5: change(end_of(W, "tafels", 153.5, 154.5), f("y", 155, 155.5)),          # «…cambios en la ortografía de las vocales.»
        6: change(end_of(W, "huis", 207.9, 208.3), f("vemos", 209, 210)),          # «Vemos otros ejemplos de palabras opuestas…»
        7: change(end_of(W, "nueva", 235, 236), f("het", 237, 238)),               # traditioneel / modern
        8: change(end_of(W, "huis", 260.8, 261.2), f("het", 262.5, 263.5)),        # lelijk / mooi
        9: change(end_of(W, "huis", 277.7, 278.2), f("het", 279.5, 280)),          # hoog / laag
        10: change(end_of(W, "huis", 293.6, 294), f("hoy", 294, 294.5)),          # «Hoy vamos a hacer una tarea…»
        11: answers(f("claro", 309.5, 310)),                                       # «Claro que hay varias opciones, pero estas son algunas.»
        12: change(end_of(W, "huis", 342, 342.5), f("ahora", 343.5, 344)),         # «Ahora vamos a ver más adjetivos … artículo de.»
        13: change(end_of(W, "kamer", 384.6, 385), f("de", 386, 386.5)),          # krap / ruim
        14: change(end_of(W, "badkamer", 402.7, 403), f("het", 404.5, 405)),      # breed / smal
        15: change(end_of(W, "bed", 419.3, 419.5), f("de", 420, 420.1)),           # lang / kort
        16: change(end_of(W, "tafel", 433.6, 434), f("de", 435, 435.2)),          # goedkoop / duur
        17: change(end_of(W, "tafel", 448.9, 449.2), f("de", 450.4, 450.6)),       # normaal / raar
        18: change(end_of(W, "bank", 477.2, 477.3), f("het", 479, 479.3)),         # saai / interessant
        19: change(end_of(W, "bed", 496.3, 496.4), f("ahora", 497, 497.5)),        # «Ahora, por favor, dame tu opinión… Pon el vídeo en pausa.»
        20: answers(f("otra", 505.5, 506)),                                        # after the pause: «Otra vez tienes varias opciones.»
        21: change(end_of(W, "werkkamer", 539.4, 539.6), f("terminamos", 540.5, 541)),  # «Terminamos la clase mirando algunos ejemplos…»
        22: change(end_of(W, "pequeño", 560.5, 560.7), f("het", 563, 563.5)),     # «Het huis is nieuw, … maar … het bed is oud»
        23: change(end_of(W, "vieja", 572.7, 572.8), f("ves", 574, 574.1)),        # «Ves una foto de una casa y una frase…»
        24: answers(f("te", 589.9, 590)),                                          # «Te doy dos opciones:» (no pause: she goes on)
        25: change(end_of(W, "moderno", 606.6, 606.7), f("tenemos", 607.5, 607.7)),  # «Tenemos otro ejemplo: De kamer is licht…»
        26: change(end_of(W, "aburrida", 635.3, 635.4), f("ahora", 636.5, 636.6)),  # «Ahora quiero que describas una de estas fotos…»
        27: answers(f("okey", 648.8, 649)),                                        # after the pause: «Okey, vamos a ver varias opciones.»
        28: change(end_of(W, "lelijk", 659.3, 659.4), f("okey", 661.5, 661.6)),    # «Okey, terminamos la clase aquí. ¿Qué has aprendido?»
        29: change(end_of(W, "frase", 681.8, 681.9), f("muchas", 683, 683.3)),     # «Muchas gracias por tu atención. … Doeg!»
    }
    HL = {
        2: [(f("vas", 15, 15.3) - LEAD, "obj1"),                   # «Vas a aprender a entender y usar adjetivos opuestos…»
            (f("vas", 22, 22.1) - LEAD, "obj2"),                   # «Vas a entender cómo cambia la forma de los adjetivos…»
            (f("y", 28.5, 28.6) - LEAD, "obj3")],                  # «y además vas a formar oposiciones dentro de una misma frase»
        3: [(f("het", 39.7, 39.9) - LEAD, "klein"),                # «Het huis is klein. … Een klein huis. … Het kleine huis.»
            (f("het", 55.3, 55.5) - LEAD, "groot")],               # «Het huis is groot. … Het grote huis.»
        4: [(f("la", 77.4, 77.6) - LEAD, "basis"),                 # «La forma básica … es la forma sin e … Het huis is klein.»
            (f("cuando", 98.2, 98.4) - LEAD, "dehet"),             # «Cuando usamos el adjetivo … detrás de un artículo determinado»
            (f("cuando", 115.9, 116.1) - LEAD, "een"),             # «… en combinación con un artículo indeterminado, een»
            (f("la", 143.8, 143.9) - LEAD, "meervoud")],           # «La forma en plural siempre lleva e. … Kleine huizen.»
        5: [(f("groot", 167.5, 167.7) - LEAD, "groot"),            # the rule «Si usamos dos de las mismas vocales…» on the plain
                                                                   #   slide (it is the subtitle), then the row: «groot, grote»
            (f("traditioneel", 174.8, 175) - LEAD, "traditioneel"),
            (f("hoog", 182.3, 182.4) - LEAD, "hoog"),
            (f("pero", 187.6, 187.7) - LEAD, None),                # «Pero ojo, si son más de dos vocales…» (the PERO: rule, plain)
            (f("oud", 195, 195.1) - LEAD, "oud"),
            (f("nieuw", 199.9, 200) - LEAD, "nieuw"),
            (f("mooi", 204.6, 204.7) - LEAD, "mooi")],
        6: [(f("het", 214.5, 214.6) - LEAD, "oud"), (f("het", 226.2, 226.3) - LEAD, "nieuw")],
        7: [(f("het", 237.3, 237.4) - LEAD, "traditioneel"), (f("het", 254.4, 254.5) - LEAD, "modern")],
        8: [(f("het", 263, 263.1) - LEAD, "lelijk"), (f("het", 271.6, 271.7) - LEAD, "mooi")],
        9: [(f("het", 279.6, 279.7) - LEAD, "hoog"), (f("het", 287.8, 287.9) - LEAD, "laag")],
        11: [(f("het", 313.7, 313.8) - LEAD, "f1"),                # «Het huis is lelijk, fea. Klein… Modern…»
             (f("het", 321.9, 322) - LEAD, "f2"),                  # «Het nieuwe… moderne… mooie… huis staat in Nederland. Ojo…»
             (f("ik", 337.1, 337.2) - LEAD, "f3")],                # «Ik heb een klein… traditioneel… huis.»
        12: [(f("de", 351.2, 351.3) - LEAD, "licht"), (f("de", 368, 368.1) - LEAD, "donker"),
             (f("de", 377.1, 377.2) - LEAD, "kleurrijk")],
        13: [(f("de", 386.3, 386.4) - LEAD, "krap"), (f("de", 395.8, 395.9) - LEAD, "ruim")],
        14: [(f("het", 404.5, 404.7) - LEAD, "breed"), (f("het", 412.7, 412.8) - LEAD, "smal")],
        15: [(f("de", 420, 420.1) - LEAD, "lang"), (f("de", 427.6, 427.7) - LEAD, "kort")],
        16: [(f("de", 435.1, 435.2) - LEAD, "goedkoop"), (f("de", 442.7, 442.8) - LEAD, "duur")],
        17: [(f("de", 450.4, 450.5) - LEAD, "normaal"), (f("de", 460.6, 460.8) - LEAD, "raar")],
        18: [(f("het", 479.1, 479.2) - LEAD, "saai"), (f("het", 487.8, 487.95) - LEAD, "interessant")],
        20: [(f("de", 510.7, 510.8) - LEAD, "f1"),                 # «De keuken is saai… licht… modern…»
             (f("de", 519.9, 520) - LEAD, "f2"),                   # «De kleurrijke… vreemde… interessante… bank staat in de woonkamer»
             (f("ik", 530.6, 530.7) - LEAD, "f3")],                # «Ik heb een smalle… kleine… saaie… goedkope… werkkamer»
        21: [(f("de", 549.4, 549.5) - LEAD, "ej1")],               # «De keuken is groot, … maar … de slaapkamer is klein»
        22: [(f("het", 563.2, 563.3) - LEAD, "ej2")],              # «Het huis is nieuw, … maar … het bed is oud»
        23: [(f("het", 577.8, 577.9) - LEAD, "frase")],            # «una frase: "Het huis is", … "maar"»
        24: [(f("het", 591.9, 592) - LEAD, "a1"),                  # «"Het huis is mooi", … "maar de tuin is lelijk"»
             (f("het", 599, 599.5) - LEAD, "a2")],                 # «"Het huis is traditioneel", … "maar de werkkamer is modern"»
        25: [(f("de", 609, 609.1) - LEAD, "ej3"),                  # «"De kamer is licht, maar de stoel is donker"» (from
                                                                   #   the slide change: OPEN_IN_HL, no silence before it)
             (f("también", 616.8, 616.9) - LEAD, "ej4")],          # «También podemos usar un adjetivo suelto después de maar.
                                                                   #   De kamer is mooi, maar saai.» (ej4 stays to the end of 25)
        27: [(f("de", 651.5, 652.2) - LEAD, "a1"),                 # «"De badkamer is smal, maar het bad is ruim"»
             (f("de", 656, 657) - LEAD, "a2")],                    # «"De werkkamer is kleurrijk, maar lelijk"»
        28: [(f("has", 665.8, 665.9) - LEAD, "obj1"),              # «Has aprendido a entender y usar adjetivos opuestos…»
             (f("además", 671.9, 672) - LEAD, "obj2"),             # «Además, has entendido cómo cambia la forma…»
             (f("y", 678.1, 678.3) - LEAD, "obj3")],               # «y al final has formado oposiciones dentro de una misma frase»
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

    # slides that open directly in their first highlight although words come before it: on 25 «Tenemos otro ejemplo:»
    # introduces exactly the ej3 sentence, and «ejemplo:» runs into «"De kamer…» with no silence (one 20 ms dip at
    # 609.02, voice again from 609.05), so a highlight there would switch on the word with no lead
    OPEN_IN_HL = {25}
    shots = [{"t": START, "img": "slide-01.png", "layout": "cover"}]
    for k, t in S.items():
        hl = HL.get(k, [])
        # the first highlight comes with the slide: no 1–2 frame flash of the plain slide, nor a < 0.5 s one in which
        # nothing is said (the pair slides: change after the last phrase, the first «Het huis is …» after a cut gap)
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
    plan = {"raw": "../../.raw/m6l5-bruto/les5_src.mp4", "slides": "../../.raw/render-m6l5",
            "out": "../../.raw/out/Modulo 6 - Leccion 5.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
