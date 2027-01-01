#!/usr/bin/env python3
"""Edit plan of M7 L1 «Het lichaam en klachten» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M7L1/plan.py .raw/m7l1-stt/scribe.json > lecciones/M7L1/plan.json   (from video/clases)
Source = ../../.raw/m7l1-bruto/m7l1.mp4: the raw, a real 30 fps (20338 frames, 677.93 s) and already in lip sync (D = 0,
T0 = 0, measured: it is the −0.11 s in-sync reference of PLAYBOOK §2b). Replaces the plan of the first deck (no cuts,
old keys): the deck changed (fix report, dic 2026: slide 7 reordered, slide 8 pijn before jeuk, slide 10 new keys).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…over het menselijk lichaam en
fysieke klachten.»); the card / row / objective being read is highlighted (LEAD s before the word; the plain slide when
nothing specific is said); slides change in the silence 0.15–0.4 s after the last word about the previous slide
(0.25 s; 0.15 s when the silence is short). No exercise, Nakijken or pause slides in this lesson (and no «pausa»).
Silences over 1.3 s → ~0.65 s of real silence: the voice end / start are found on the energy curve (QUIET dB on the
broadband level AND HBQ dB above 3.5 kHz, so the quiet tail of a final /s/ — «muelas», «codos», «huesos» run ~0.15–
0.2 s past the broadband end — counts as voice; Scribe word ends can be early or late) and the cut leaves 0.35 s after
the voice + 0.30 s before the next word. Every cut is checked at the frame-grid time where lesson_video.py really cuts
(a cut point on a breath or click, e.g. 172.0 before «Ahora nos tocan…», moves before it).
DRILL (vocabulary: she says each word twice with its article, then the Spanish, sometimes the plural the same way, for
the student to repeat; on slide 8 the ik form twice + the Spanish): gaps there keep ~1.2 s (> 1.6 s → 0.6 s after the
voice + 0.6 s before the next word). The silences into and out of each list («…dos o más. | Het hoofd.», «Las muelas. |
Ahora nos tocan…», «…mi pronunciación. | Ik ben ziek.», «…este tema. | Ik heb jeuk.», «Vomitar. | Terminamos…») follow
the normal rule.
Removed by hand (clean: a whole sentence between silences, cut points on the energy curve, dB printed at the frame grid):
  · «Estar mareado, mareada.» (539.04–541.16, slide 8, the misselijk row): a wrong translation. The module fixes
    misselijk = «con náuseas» and mareado = duizelig (the «¡OJO!» card of M7 L2; M7 L3 uses «con náuseas»), and the
    deck row says «Tener náuseas». Cut 0.6 s after the second «Ik ben misselijk.» … 0.6 s before «Ik heb koorts.»,
    so the drill keeps its ~1.2 s beat.
  · «No quiero toser, pero se me ocurre.» (615.12–617.47, slide 8, the side card on moet): wrong Spanish («se me
    ocurre» = an idea comes to me, not «me pasa / me sale»), in the example meant to explain «involuntario»; «…una
    acción involuntaria.» already carries the point. Cut 0.30 s after the voice end of «involuntaria.» (614.53, before
    the breath at 614.88) … 0.32 s before «Ik hoest.» (618.40): both ends ≤ 20 dB, HB ≤ 1 at the frame grid.
Not cut: «Holandés Ahora» (Scribe's hearing of «Holandés Nawar», logprob −0.67); «Tener una picazón» (the deck writes
«Tener picazón», as agreed in the deck fix); «No olvides de repasar…» and «Nos vemos en otra les.» (small slips inside
running sentences, not clean); «Ik hoest. Ik moet hoesten.» said twice (and the same for niezen / overgeven): her
drill, not a repetition. The raw has no false starts or self-corrections.
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next
silence; a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to 0.2 s before a cut
waits for the next piece. A slide starts directly in its first highlight state when that highlight would come
< 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash: 10 goedgedaan).
Deck keys used: 2 plain for «Wat ga je leren? ¿Qué vas a aprender?», obj1 («Vas a aprender a entender y usar palabras
básicas … No podemos tratar todas las partes…»), obj2 («Además, vas a entender y expresar molestias físicas comunes»),
obj3 («y frases simples sobre la salud.») · 3 plain for the intro («En esta diapositiva ves imágenes … Voy a leer cada
palabra … A veces te daré el plural…»: the side card, no key), hoofd, oog, oor, neus, mond, lip, tand, kies · 4 plain for
«Ahora nos tocan las partes del torso.», nek … buik · 5 plain for «Seguimos con las partes del brazo.», arm … elleboog ·
6 plain for «Y ahora las partes de la pierna.», bil … teen · 7 plain for «Y por fin, las demás partes importantes del
cuerpo y los órganos internos.», huid, bloed, hart, spier, long, maag, darm, bot · 8 plain for the intro («En esta
diapositiva, primero vas a ver en negrita el infinitivo…» to «…imitar mi pronunciación.»: the column headers), ziek,
verkouden, moe, misselijk, koorts, pijn (also «En esta frase ves dos opciones: pijn hebben aan y pijn hebben in. En la
siguiente clase…»: that row), jeuk, plain for «En las últimas tres palabras ves dos opciones … Una variante básica:»,
hoesten, niezen, overgeven («ik hoest, ik nies, ik geef over.»), plain for «Y una variante más larga:», hoesten, niezen,
overgeven («ik moet hoesten, …»), plain for «Esta variante incluye la palabra moet … una acción involuntaria.»
(the side card, no key), hoesten, niezen, overgeven (the drill) · 9 plain for «Terminamos la clase aquí.», obj1 («Has
aprendido a entender y usar palabras básicas…»), obj2 («y además a expresar molestias físicas comunes»), obj3 («y frases
simples sobre la salud.») · 10 goedgedaan (opens in it: «Goed gedaan.»), plain for «No olvides de repasar todo lo
aprendido con los ejercicios. Nos vemos en otra les.» (the pill, no key), doei («Doei.»), plain for «Tot ziens.» (the
title; in the real gap at 677.17, not on the /i/ tail of «Doei.»). Every deck slide is talked about (none skipped)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the raw is in lip sync (measured)
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.30, 677.933  # «Hallo» 0.56 (voice from ~0.58, ≤ 24 dB before); the final /s/ of «ziens.» still sounds
                            #   at the raw's end (677.88: 45/39 dB; video 677.933 = frame 20338, audio 677.921): keep
                            #   the last frame
LEAD = 0.3
QUIET = 42                  # broadband dB (20 ms windows) below which there is no voice
HBQ = 15                    # dB above 3.5 kHz below which there is no /s/ (silence 0–7, a quiet final /s/ 20–33)

# Repetition drills (each word twice + the Spanish, the student repeats): the vocabulary lists of slides 3–7 and the
# complaint rows of slide 8. Each range ends before the voice end of the last word of its list, so the silence into the
# next section follows the normal rule. Gaps inside keep ~1.2 s (Rida, dic 2026).
DRILL = [(74.0, 170.5), (176.0, 227.0), (234.0, 303.5), (309.5, 389.5), (397.5, 476.8),
         (502.0, 560.5), (571.0, 576.0), (618.0, 654.5)]


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the raw voice in 20 ms windows, broadband and above 3.5 kHz (Scribe word ends can be ~0.3–0.8 s early or
    late: snap cuts to real silence; the high band catches the quiet tail of a final /s/)"""
    cache = os.path.join(os.path.dirname(raw), "a16.raw")
    if not os.path.exists(cache):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", cache], check=True)
    a = np.fromfile(cache, np.int16).astype(np.float64)

    def db(t):
        seg = a[max(0, int(t * 16000) - 160):int(t * 16000) + 160]
        return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1) if len(seg) else 0.0

    win = np.hanning(320)
    hi = np.fft.rfftfreq(320, 1 / 16000) >= 3500

    def hb(t):
        seg = a[max(0, int(t * 16000) - 160):int(t * 16000) + 160]
        if len(seg) < 320:
            return 0.0
        S = np.fft.rfft(seg * win)
        return 10 * np.log10(np.sum(np.abs(S[hi]) ** 2) * 2 / 320 ** 2 + 1)
    return db, hb


def grid(t):
    """raw time where lesson_video.py really cuts: it rounds the SOURCE time (t - T0) to the 30 fps grid"""
    return round((t - T0) * 30) / 30 + T0


def first(W, tok, t0, t1):
    for x in W:
        if t0 - 0.005 <= x["start"] < t1 and x["n"] == tok:        # (Scribe times like 502.399)
            return x["start"]
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def end_of(W, tok, t0, t1):
    for x in W:
        if t0 - 0.005 <= x["start"] < t1 and x["n"] == tok:        # (Scribe times like 502.399)
            return x["end"]
    sys.exit(f"not found: {tok} in {t0}-{t1}")


def fix_words(W, quiet):
    """a long Scribe word (> 0.9 s) that starts in silence starts at the voice onset; one that runs on over ≥ 0.6 s of
    silence ends where the voice ends («rodilla.» 341.14–343.14: voice to ~341.75, then silence up to «De knieën.»)"""
    for x in W:
        if x["end"] - x["start"] <= 0.9:
            continue
        t = x["end"] - 0.02                           # the voiced stretch that ends the word, back to its onset
        while not quiet(t - 0.01) and t > x["start"]:
            t -= 0.01
        if t - x["start"] > 0.6 and all(quiet(u) for u in np.arange(x["start"] + 0.02, t - 0.02, 0.01)):   # silence
                                                      #   from the Scribe start up to the voice
            print(f"  start of «{x['text']}» {x['start']:.2f} → {t - 0.05:.2f} (voice from {t:.2f})", file=sys.stderr)
            x["start"] = round(t - 0.05, 2)
            continue
        t = x["start"] + 0.1                          # the first quiet run of ≥ 0.6 s inside the word
        while t < x["end"] - 0.6:
            if all(quiet(t + i * 0.01) for i in range(60)):
                print(f"  end of «{x['text']}» {x['end']:.2f} → {t + 0.02:.2f} (silence from {t:.2f})", file=sys.stderr)
                x["end"] = round(t + 0.02, 2)
                break
            t += 0.01


def main():
    W = load(sys.argv[1])
    db, hb = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "..", "m7l1-bruto", "m7l1.mp4"))
    quiet = lambda t: db(t) <= QUIET and hb(t) <= HBQ
    fix_words(W, quiet)
    f = lambda tok, t0, t1: first(W, tok, t0, t1)
    e = lambda tok, t0, t1: end_of(W, tok, t0, t1)

    def voice_end(t):
        """the real end of the voice around a Scribe word end: back over a late end (max 0.3 s), or forward to the first
        point with 3 quiet windows (max +0.5 s)"""
        if all(quiet(t + i * 0.01) for i in range(3)):
            t0 = t
            while quiet(t - 0.01) and t > t0 - 0.3:
                t -= 0.01
            return t
        t0 = t
        while not all(quiet(t + i * 0.01) for i in range(3)) and t < t0 + 0.5:
            t += 0.01
        return t

    def voice_start(t):
        """the real voice onset of a word Scribe starts at t (it can be a bit early or late)"""
        s = t
        if not quiet(s):                              # already on voice: back to where it rises
            while not quiet(s - 0.01) and s > t - 0.3:
                s -= 0.01
        else:                                         # still quiet: forward to where it rises
            while quiet(s) and s < t + 0.3:
                s += 0.01
        return s

    # ---- manual cuts (raw time) ----
    manual = [(round(voice_end(e("misselijk", 536.4, 536.5)) + 0.6, 2), round(voice_start(f("ik", 543, 543.1)) - 0.6, 2))]
    #   «Estar mareado, mareada.» (wrong: misselijk = con náuseas; the deck row says «Tener náuseas»): 0.6 s after the
    #   second «Ik ben misselijk.» + 0.6 s before «Ik heb koorts.» (the drill beat)
    manual.append((round(voice_end(e("involuntaria", 613.6, 613.7)) + 0.30, 2), round(voice_start(f("ik", 618.4, 618.5)) - 0.32, 2)))
    #   «No quiero toser, pero se me ocurre.» (wrong Spanish: «se me ocurre» = an idea comes to me): 0.30 s after
    #   «…una acción involuntaria.» (before the breath at 614.88) … 0.32 s before «Ik hoest.» (keeps the lead)
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f}/{hb(grid(a)):.0f} dB at {grid(a):.3f} / "
              f"{db(grid(b)):.0f}/{hb(grid(b)):.0f} dB at {grid(b):.3f}", file=sys.stderr)
        if not quiet(grid(a)) or not quiet(grid(b)):
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)
    for a, b in zip(W, W[1:]):
        g = b["start"] - a["end"]
        if any(a["end"] < m1 and b["start"] > m0 for m0, m1 in manual):
            continue                                   # the silence around a manual cut is set by that cut
        if g > 1.0:                                    # measured on Scribe AND on the energy: a late Scribe end can hide a
            ve, vs = a["end"], b["start"]              # > 1.3 s silence
            while quiet(ve) and quiet(ve - 0.01) and ve > max(a["start"], a["end"] - 0.3):
                ve -= 0.01
            while quiet(vs) and quiet(vs + 0.01) and vs < min(b["end"], b["start"] + 0.3):
                vs += 0.01
            while vs - ve > 0.1 and not all(quiet(ve + i * 0.01) for i in range(3)):
                ve += 0.01
            while vs - ve > 0.1 and not all(quiet(vs - i * 0.01) for i in range(3)):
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
            for i in range(16):                        # a cut point on a breath / click (not voice, but above QUIET or
                if quiet(grid(e0)):                    # HBQ at the frame grid) moves before it (max 0.15 s)…
                    break
                e0 -= 0.01
            for i in range(16):                        # …and a piece end after it
                if quiet(grid(s0)):
                    break
                s0 += 0.01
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
        elif not quiet(grid(x1)) or not quiet(grid(y0)):
            print(f"  join on voice: piece ends {grid(x1):.3f} ({db(grid(x1)):.0f}/{hb(grid(x1)):.0f} dB), next starts "
                  f"{grid(y0):.3f} ({db(grid(y0)):.0f}/{hb(grid(y0)):.0f} dB)", file=sys.stderr)

    def change(prev_end, next_start):
        """slide change in the silence: ~0.25 s after the real end of the last word (its /s/ included); in a short
        silence it moves back to 0.15 s after it, so the new slide arrives as early as it can before she talks about it
        (never < 0.1 s before)"""
        ve, vs = voice_end(prev_end), voice_start(next_start)
        return round(max(ve + 0.12, min(max(ve + 0.15, min(ve + 0.25, vs - 0.3)), vs - 0.1)), 2)

    # ---- slides (raw time of the change) ----
    S = {
        2: change(e("klachten", 17.3, 17.4), f("wat", 19.2, 19.3)),          # «…fysieke klachten.» → «Wat ga je leren?»
        3: change(e("salud", 45.6, 45.7), f("en", 48.1, 48.2)),              # «En esta diapositiva ves imágenes…»
        4: change(e("muelas", 170.3, 170.4), f("ahora", 172.3, 172.4)),      # «Ahora nos tocan las partes del torso.»
        5: change(e("barriga", 226.8, 227.0), f("seguimos", 230.7, 230.8)),  # «Seguimos con las partes del brazo.»
        6: change(e("codos", 303.3, 303.4), f("y", 306.3, 306.4)),           # «Y ahora las partes de la pierna.»
        7: change(e("pie", 389.6, 389.8), f("y", 391.2, 391.3)),             # «Y por fin, las demás partes…»
        8: change(e("huesos", 476.6, 476.7), f("en", 478.9, 479.0)),         # «En esta diapositiva, primero vas a ver…»
        9: change(e("vomitar", 654.2, 654.3), f("terminamos", 657.3, 657.5)),  # «Terminamos la clase aquí.»
        10: change(e("salud", 668.6, 668.7), f("goed", 669.6, 669.7)),       # «Goed gedaan.»
    }
    HL = {
        2: [(f("vas", 22.7, 22.8) - LEAD, "obj1"),                 # «Vas a aprender a entender y usar palabras básicas…»
            (f("además", 39.6, 39.7) - LEAD, "obj2"),              # «Además, vas a entender y expresar molestias físicas comunes»
            (f("y", 44.0, 44.1) - LEAD, "obj3")],                  # «y frases simples sobre la salud.»
        3: [(f("het", 74.7, 74.8) - LEAD, "hoofd"),                # «Het hoofd.» ×2 «La cabeza.»
            (f("het", 82.6, 82.8) - LEAD, "oog"),                  # «Het oog.» … «De ogen.» …
            (f("het", 99.0, 99.1) - LEAD, "oor"),
            (f("de", 115.6, 115.7) - LEAD, "neus"),
            (f("de", 123.7, 123.8) - LEAD, "mond"),
            (f("de", 131.1, 131.2) - LEAD, "lip"),
            (f("de", 145.8, 145.9) - LEAD, "tand"),
            (f("de", 158.9, 159.0) - LEAD, "kies")],
        4: [(f("de", 176.5, 176.6) - LEAD, "nek"),                 # (before: «Ahora nos tocan las partes del torso.», plain)
            (f("de", 183.6, 183.7) - LEAD, "schouder"),
            (f("de", 199.5, 199.6) - LEAD, "rug"),
            (f("de", 207.3, 207.4) - LEAD, "keel"),
            (f("de", 214.7, 214.8) - LEAD, "borst"),
            (f("de", 222.4, 222.5) - LEAD, "buik")],
        5: [(f("de", 234.4, 234.5) - LEAD, "arm"),                 # (before: «Seguimos con las partes del brazo.», plain)
            (f("de", 248.5, 248.6) - LEAD, "hand"),
            (f("de", 262.4, 262.5) - LEAD, "vinger"),
            (f("de", 275.9, 276.0) - LEAD, "pols"),
            (f("de", 290.8, 290.9) - LEAD, "elleboog")],
        6: [(f("de", 309.7, 309.8) - LEAD, "bil"),                 # (before: «Y ahora las partes de la pierna.», plain)
            (f("het", 322.4, 322.5) - LEAD, "been"),
            (f("de", 336.2, 336.3) - LEAD, "knie"),
            (f("de", 350.6, 350.7) - LEAD, "enkel"),
            (f("de", 364.7, 364.8) - LEAD, "voet"),
            (f("de", 377.5, 377.6) - LEAD, "teen")],
        7: [(f("de", 397.7, 397.8) - LEAD, "huid"),                # (before: «Y por fin, las demás partes importantes…», plain)
            (f("het", 404.6, 404.7) - LEAD, "bloed"),
            (f("het", 411.3, 411.4) - LEAD, "hart"),
            (f("de", 418.2, 418.3) - LEAD, "spier"),
            (f("de", 431.9, 432.0) - LEAD, "long"),
            (f("de", 445.1, 445.2) - LEAD, "maag"),
            (f("de", 451.9, 452.0) - LEAD, "darm"),
            (f("het", 465.1, 465.2) - LEAD, "bot")],
        8: [(f("ik", 502.4, 502.5) - LEAD, "ziek"),                # (before: the intro on the columns, plain) «Ik ben ziek.» ×2
            (f("ik", 512.5, 512.6) - LEAD, "verkouden"),
            (f("ik", 523.4, 523.5) - LEAD, "moe"),
            (f("ik", 533.0, 533.1) - LEAD, "misselijk"),           # («Estar mareado, mareada.» is cut)
            (f("ik", 543.0, 543.1) - LEAD, "koorts"),
            (f("ik", 550.4, 550.5) - LEAD, "pijn"),                # «Ik heb pijn aan/in.» … «En esta frase ves dos opciones:
                                                                   #   pijn hebben aan y pijn hebben in. En la siguiente clase…»
            (f("ik", 571.4, 571.5) - LEAD, "jeuk"),                # «Ik heb jeuk.» ×2 «Tener una picazón.»
            (f("en", 578.3, 578.4) - LEAD, None),                 # «En las últimas tres palabras ves dos opciones para cada
                                                                   #   una. Una variante básica:»: three rows, plain
            (f("ik", 584.6, 584.7) - LEAD, "hoesten"),             # «ik hoest,»
            (f("ik", 586.5, 586.6) - LEAD, "niezen"),              # «ik nies,»
            (f("ik", 588.3, 588.4) - LEAD, "overgeven"),           # «ik geef over.»
            (f("y", 590.4, 590.5) - LEAD, None),                  # «Y una variante más larga:»: plain
            (f("ik", 592.6, 592.7) - LEAD, "hoesten"),             # «ik moet hoesten,»
            (f("ik", 594.8, 594.9) - LEAD, "niezen"),              # «ik moet niezen,»
            (f("ik", 597.2, 597.3) - LEAD, "overgeven"),           # «ik moet overgeven.»
            (f("esta", 600.0, 600.1) - LEAD, None),               # «Esta variante incluye la palabra moet … una acción
                                                                   #   involuntaria.» (the side card): plain («No quiero
                                                                   #   toser, pero se me ocurre.» is cut)
            (f("ik", 618.4, 618.5) - LEAD, "hoesten"),             # «Ik hoest. Ik moet hoesten.» ×2 «Toser.»
            (f("ik", 631.3, 631.4) - LEAD, "niezen"),              # «Ik nies. Ik moet niezen.» ×2 «Estornudar.»
            (f("ik", 643.7, 643.8) - LEAD, "overgeven")],          # «Ik geef over. Ik moet overgeven.» ×2 «Vomitar.»
        9: [(f("has", 659.3, 659.4) - LEAD, "obj1"),               # (before: «Terminamos la clase aquí.», plain) «Has aprendido
                                                                   #   a entender y usar palabras básicas para el cuerpo humano»
            (f("y", 663.7, 663.8) - LEAD, "obj2"),                 # «y además a expresar molestias físicas comunes»
            (f("y", 667.1, 667.2) - LEAD, "obj3")],                # «y frases simples sobre la salud.»
        10: [(f("goed", 669.6, 669.7) - LEAD, "goedgedaan"),       # «Goed gedaan.»
             (f("no", 671.0, 671.1) - LEAD, None),                # «No olvides de repasar … con los ejercicios. Nos vemos en
                                                                   #   otra les.» (the pill, no key): plain
             (f("doei", 676.6, 676.7) - LEAD, "doei"),             # «Doei.»
             (max(f("tot", 677.2, 677.3) - LEAD, 677.17), None)],  # «Tot ziens.» (the title): plain, in the real
                                                                   #   gap 677.12–677.24 (≤ 28/7 dB), not on the tail
                                                                   #   of «Doei.» (677.04: 41/19)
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
        if t in slide_t or quiet(t):
            continue
        q = next((t + i * 0.01 for i in range(36) if quiet(t + i * 0.01)), None)
        if q is not None:                             # the middle of that silence (max 0.15 s in: keep the lead)
            r = q
            while quiet(r + 0.01) and r - q < 0.3:
                r += 0.01
            q = min(q + 0.15, (q + r) / 2)
        else:                                         # no silence (she runs on): the quietest point nearby
            q = min((t + i * 0.01 for i in range(-10, 31)), key=db)
        print(f"  highlight {s['img']} {t:.2f} ({db(t):.0f}/{hb(t):.0f} dB) → {q:.2f} ({db(q):.0f}/{hb(q):.0f} dB)",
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
    starts = [grid(a) for a, b in keep]
    for k in S:                                       # slide changes (final times, after the snaps) must land in silence
        t = next(s["t"] for s in shots if s["img"].startswith(f"slide-{k:02d}"))   # (no /s/ tail either) or on a cut
        on_cut = any(abs(t - g) < 1e-6 for g in starts)
        print(f"  slide {k:2d} at {t:8.3f} ({db(t):.0f}/{hb(t):.0f} dB{', piece start' if on_cut else ''})", file=sys.stderr)
        if not quiet(t) and not on_cut:
            print(f"  slide {k} change at {t:.3f} is on voice ({db(t):.0f}/{hb(t):.0f} dB)", file=sys.stderr)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if not quiet(s["t"]) and not any(abs(s["t"] - grid(a)) < 1e-6 for a, b in keep):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({db(s['t']):.0f}/{hb(s['t']):.0f} dB)", file=sys.stderr)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m7l1-bruto/m7l1.mp4", "slides": "../../.raw/render-m7l1",
            "out": "../../.raw/out/Modulo 7 - Leccion 1.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
