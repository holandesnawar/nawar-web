#!/usr/bin/env python3
"""Edit plan of M7 L6 «Uitspraak 's' & 'z'» (Margreet) from the raw transcript (Scribe, word times from raw 0 s).
   python3 -I lecciones/M7L6/plan.py .raw/m7l6-bruto/scribe.json > lecciones/M7L6/plan.json   (from video/clases)
Source = ../../.raw/m7l6-bruto/les6.mp4: the raw, a real 30 fps (21333 frames, 711.1 s) and already in lip sync (D = 0,
T0 = 0, measured); the voice energy is read from the same file (a16.raw cache next to it).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until «…de letters S en Z in het
Nederlands.»); the card / row / objective / sentence being read is highlighted (LEAD s before the word's real voice
onset; the plain slide when nothing specific is said); slides change in the silence 0.15–0.4 s after the real end of the
last word about the previous slide (0.25 s; 0.15 s when the silence is short), never inside a word.
THE S PROBLEM: this lesson is full of words that end or start in /s/ (Nederlands, dokters, huis, Sss, Saai, Sein…). A
soft /s/ is under QUIET broadband (20 ms RMS) but runs on for up to 0.25 s above 3.5 kHz (M7 L4: «…con sinds.»), so
«quiet» here means quiet in BOTH bands: broadband ≤ QUIET dB and high band (6th-order Butterworth > 3.5 kHz) ≤ HQ dB
(noise floor ~3–4 dB; a soft /s/ tail 15–35 dB; breaths 13–20 dB count as voice, which only makes the cuts safer).
Every voice end / onset, cut point, slide change and highlight is tested that way, at the frame-grid time where
lesson_video.py really cuts (it rounds source times to 30 fps).

A PRONUNCIATION lesson (as M5 L6 / M6 L6): the gaps after each word / pair she wants the student to repeat are the
student's time, so in SLOW only gaps of over 2.2 s of REAL silence are shortened, to ~1.4 s (0.80 s after the voice +
0.60 s before the next word); elsewhere silences over 1.3 s (Scribe or real) → ~0.65 s (0.35 s + 0.30 s).
SLOW = the word, word, translation rows (slides 3, 8, 9: she says each word twice and the student repeats after each);
«Intenta pronunciar los dos sonidos. Sss. Nada. Zzz.» (slide 7: the student tries the sounds); the s → z pairs (slides
10–13, «Neus, neuzen. Nariz.»: the student repeats the pair after the translation); and the sentences (slide 14: word by
word with ~1.0–1.7 s for the student, then the whole sentence). ONE rule for the end of a slide: the gap after its LAST
row / sentence, into the next explanation or slide, is a transition and follows the normal rule (~0.65 s), with the
next slide coming 0.15–0.4 s after the last word: «Médicos. | No todos…», «Bzzz. | La Z aparece…» (guion: ~0.8 s),
«Casas. | Al final…», «jugada. | A veces…», «Casa. | En verbos…», «Leer. | En adjetivos…», «Sucio. | Ojo…», «seno. |
Para terminar…» (guion: 0.5–0.8 s), «…te zijn. | Y ahora el verdadero reto.» (so no new plain slide sits over a long
repetition gap; inside a slide the highlight of the next row comes 0.3 s before it, as in M6 L6). Shortened inside slide
14 (→ 1.4 s): after the whole sentence 1 2.41 s, after «Zitten.» 2.79 s, after the whole sentence 2 3.41 s, after the
whole sentence 3 2.43 s; she never says «pausa / te doy un momento» in this lesson. The slide-9 «Set. Set. Juego o set.» gaps are 2.10 s of real silence
(Scribe 2.40 / 2.32): kept.
Intentional repetitions kept: every «Stoel. Stoel.», «Ziek. Ziek.», «Saai. Saai.», «zus, zus», «Jazz. Jazz. Jazz.» (the
third is the Spanish word), «termina en en» (= the ending -en), «Zien. Zien.» twice (the first pair is the name Sien:
voiceless onset, see below).

Removed (slip, cut whole between silences; dB at the frame grid printed below):
  · 240.24–244.11 «En cambio, con la C, sí.» — she means the Z (it vibrates). She really says «C»: one syllable, a
    voiceless fricative (242.44–242.58, high band 29–34 dB over a 38–45 dB broadband) into one vowel (242.60–242.95), as
    her «la C de España» (178.5 / 194.9 s); her «Z» is two syllables with a /t/ closure («zeta», 169.0 / 216.5 s).
    Right after it she demonstrates it correctly («Intenta pronunciar los dos sonidos. Sss. Nada. Zzz. Sí.»), so the
    cut loses nothing: «…ninguna vibración. Sss. | Intenta pronunciar…». 0.35 s after the real end of «Sss.» (its hiss
    runs to ~239.89; Scribe ends it at 239.06) + 0.30 s before «Intenta» (voice from ~244.41).
Checked, NOT slips: «Ik zus» (6:00) and «Zien» (6:15) are Scribe's spelling; the audio says «ik sus» and «Sien»: their
onsets are voiceless (< 600 Hz band ~25–30 dB during the frication, like «saai / sein / set»), while «zaai / zijn / zus /
zien / zet» have a voiced onset (45–52 dB), so the minimal pairs work.
Left in (no clean cut, or only imprecise; the deck writes them correctly): «variante sonora o vibrante» («o vibrante»
runs into «de», 0.08 s gap); «no mueven»; «algunas» for «algunos»; «la mayoría de los sustantivos termina en en»; «El
sonido de la S de las Américas solo se usa … cuando se escribe una S» (the deck: «casi siempre»; cutting it would leave
the s card of slide 6 unsaid); televisie as an «S en el medio» (the deck adds that it sounds almost z); «Toser» for
hoest / hoesten (the deck: ik hoest / wij hoesten); quiz / showbiz glosses; «cambia en una Z»; «basado en».

Slides: every deck slide is talked about, in order. Keys: 2 plain for «Wat ga je leren? ¿Qué vas a aprender?», obj1
(«Como ya se puede ver … vas a entender la diferencia…»), obj2, obj3 · 3 plain for «Empezamos con la letra más fácil, la
S.» (the title), regla («Tanto en el español como en el holandés … traducción española.»), stoel, televisie, dokters ·
4 dialectos, nl («En el holandés sí se pronuncia la S claramente. Dokters.») · 5 es («Hay otra similitud … casa,
casas.»), regla («En el holandés, la mayoría…»), dokter, patient, kamer, huis · 6 plain for «Ahora vamos a la letra más
difícil, la Z.» (the title), regla, espana («Mira: zapato, caza, pez.»), america («Zapato, casa, pez.»), c, s · 7 plain
for «¿Cómo se pronuncia la Z en el holandés, entonces?» (the title), regla («Mira, la letra Z … de la S.»), sorda
(«Digamos que la S es un sonido sordo … ninguna vibración.»), s («Sss.»), plain for «Intenta pronunciar los dos sonidos.»
(both cards), s («Sss. Nada.»), z («Zzz. Sí.»), abeja · 8 regla, ziek, zwak, gezond, huizen, final («Al final de la
palabra…»), quiz, jazz, showbiz · 9 plain for «Practicamos un poquito…» (the title), intro («En las siguientes
palabras…»), saai … zet (sien = «Zien. Zien. Es un nombre femenino…», zien = the second «Zien. Zien. Ver.») · 10 regla
(«A veces la S cambia … A, E, I, O, U.»), uitleg («Por ejemplo, los sustantivos … pronunciación.»), neus, kies, huis ·
11 uitleg, nies, genees, lees · 12 uitleg, grijs, boos, vies · 13 regla («Ojo, que el cambio … como es el caso con»),
arts, hoest, borst · 14 intro («Para terminar la clase … también para mí.»), z1 (9:01), z2 (9:27), z3 (9:59), z4 (10:27)
· 15 plain for «Y ahora el verdadero reto.» (the title), reto (the tongue twister), jij («¿Lo puedes hacer tú?», in the
0.6 s silence before it) · 16 plain for «Wat heb je geleerd in deze les? ¿Qué has aprendido?», obj1, obj2 («y sabes
cuándo…»), obj3 · 17 goedzo (opens in it: «Goed zo.»), fin («Terminamos esta clase y este módulo aquí … practicando.»),
succes («Veel succes en tot ziens.»).
Highlights / slide changes never fall inside a word nor on voice: a highlight still on voice moves to the middle of the
next silence; a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to 0.2 s before a cut
waits for the next piece. A slide starts directly in its first highlight state when that highlight would come < 0.1 s
after it, or < 0.5 s after it with no word in between (no plain flash).
The intro of slide 9 («En las siguientes palabras…», 325.855) has no lead: «sonidos.En» runs on (the /s/ is 23–42 dB
above 3.5 kHz up to 325.84, voice from 325.88), so 325.84–325.87 is the only point quiet in both bands.
One state change is not in full silence, on purpose: obj2 of slide 16 at 684.79, in the breathy exhale that ends «…S y
Z» (39 dB broadband, 21 dB above 3.5 kHz; the vowel ends ~684.72, «y sabes» starts 685.06): the only silence is
684.98–685.04, which would leave no lead.
Normal-rule cuts (~0.65 s kept): after «Nederlands.», «y Z.», «española.», «Médicos.», «casas.», «terminan en S.»,
«huizen.», «una S.» (Scribe starts «¿Cómo» 1.2 s early: fixed), «Sí.», «Bzzz.», «Casas.», «inglés.», «la letra.»,
«jugada.», «U.», «las letras -en.», «Leer.», «Sucio.», «seno.», «…te zijn.» (sentence 4), «el verdadero reto.»; the
slide changes after «Médicos.», «Huis, huizen.», «una S.», «Bzzz.», «jugada.», «Leer.», «Sucio.», «seno.» and «…te zijn.»
fall 0.1–0.2 s before such a cut and go onto the join (0.35 s after the last word in the output); every cut end is moved (≤ 0.1 s) onto a frame quiet in both bands.
End: she waves from «tot ziens» to the end of the file (hand up, motion until ~710.85 s): the video ends at 711.03."""
import json, os, re, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfiltfilt

D = 0.0                     # the raw is in lip sync (measured)
T0 = -D                     # raw AUDIO time at the source's t = 0
START, END = 0.95, 711.03   # «Hallo» voice from 1.25 (only a 10 ms click before); the wave after «tot ziens.» (voice
                            #   ends 710.34) moves until ~710.85; the raw ends 711.10
LEAD = 0.3
QUIET = 42                  # broadband dB (floor ~22–26)
HQ = 15                     # dB above 3.5 kHz (floor ~3–4): the tail of a soft /s/
SLOW = [(73.5, 95.5),       # slide 3: Stoel, Stoel, Silla … Dokters, Dokters (not the gap after «Médicos.»)
        (246.5, 252.7),     # slide 7: «Sss. Nada. Zzz.» (the student tries the sounds; not the gap after «Sí.»)
        (270.0, 293.0),     # slide 8: Ziek … Huizen (not the gap after «Casas.»)
        (302.8, 319.0),     # slide 8: Quiz … Showbiz (not the gap after «espectáculo.»)
        (332.9, 403.5),     # slide 9: Saai … Zet (not the gap after «jugada.»)
        (440.9, 454.0),     # slide 10: neus / kies / huis
        (464.8, 479.5),     # slide 11: nies / genees / lees (not the gap after «Leer.»)
        (488.2, 505.5),     # slide 12: grijs / boos / vies (not the gap after «Sucio.»)
        (518.7, 530.5),     # slide 13: arts / hoest / borst (not the gap after «Pecho o seno.»)
        (541.3, 657.9)]     # slide 14: the four sentences, word by word and whole (not the gap after sentence 4)


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the raw voice in 20 ms windows: broadband and above 3.5 kHz (the /s/ tails)"""
    cache = os.path.join(os.path.dirname(raw), "a16.raw")
    if not os.path.exists(cache):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", cache], check=True)
    a = np.fromfile(cache, np.int16).astype(np.float64)
    hi = sosfiltfilt(butter(6, 3500, "highpass", fs=16000, output="sos"), a)

    def mk(x):
        def db(t):
            seg = x[max(0, int(t * 16000) - 160):int(t * 16000) + 160]
            return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1) if len(seg) else 0.0
        return db
    return mk(a), mk(hi)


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
    db, hb = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "les6.mp4"))
    quiet = lambda t: db(t) <= QUIET and hb(t) <= HQ
    quiet3 = lambda t, d: all(quiet(t + d * i * 0.01) for i in range(3))
    lvl = lambda t: f"{db(t):.0f}/{hb(t):.0f} dB"

    for x in W:                 # a word Scribe starts in silence (> 0.4 s before its voice, after ≥ 0.25 s of silence)
        if x["end"] - x["start"] <= 0.6:          # starts at the voice onset («¿Cómo» 214.06–215.54: voice from 215.35;
            continue                              # «¿Lo» 673.86–674.66: voice from 674.51)
        t = x["end"] - 0.02
        while not quiet(t - 0.01) and t > x["start"]:
            t -= 0.01
        if t - x["start"] > 0.4 and all(db(t - 0.02 - i * 0.01) <= QUIET for i in range(25)):
            print(f"  start of «{x['text']}» {x['start']:.2f} → {t - 0.05:.2f} (voice from {t:.2f})", file=sys.stderr)
            x["start"] = round(t - 0.05, 2)

    def voice_end(x, nxt=None):
        """the real end of word x (both bands; Scribe ends can be early, a final /s/ runs on above 3.5 kHz)"""
        lim = nxt["start"] if nxt else x["end"] + 1.0
        ve = x["end"]
        while quiet(ve) and quiet(ve - 0.01) and ve > max(x["start"], x["end"] - 0.3):
            ve -= 0.01
        while ve < lim - 0.1 and not quiet3(ve, 1):
            ve += 0.01
        while True:                    # a dip under 0.08 s (a stop closure, «dokter|s») is not the end of the word
            q = next((ve + i * 0.01 for i in range(1, 9) if not quiet(ve + i * 0.01)), None)
            if q is None or q >= lim - 0.1:
                return ve
            ve = q
            while ve < lim - 0.1 and not quiet3(ve, 1):
                ve += 0.01

    def voice_start(x, prv=None):
        """the real onset of word x (both bands: an /s/ onset is quiet broadband)"""
        lim = prv["end"] if prv else x["start"] - 1.0
        vs = x["start"]
        while quiet(vs) and quiet(vs + 0.01) and vs < min(x["end"], x["start"] + 0.3):
            vs += 0.01
        while vs > lim + 0.1 and not quiet3(vs, -1):
            vs -= 0.01
        while True:                    # …nor the start of one (a voiced stop before the vowel)
            q = next((vs - i * 0.01 for i in range(1, 9) if not quiet(vs - i * 0.01)), None)
            if q is None or q <= lim + 0.1:
                return vs
            vs = q
            while vs > lim + 0.1 and not quiet3(vs, -1):
                vs -= 0.01

    def nb(x, k):
        i = W.index(x) + k
        return W[i] if 0 <= i < len(W) else None

    def f(tok, t0, t1):
        """highlight: LEAD s before the real voice onset of the word"""
        x = find(W, tok, t0, t1)
        return max(voice_start(x, nb(x, -1)), x["start"] - 0.25) - LEAD   # (not back into a breathy tail before it:
                                                                          #  «…S y Z | y sabes», 684.5–685.0)

    def change(tok, t0, t1):
        """slide change ~0.25 s after the real end of the last word about the previous slide; in a short silence back
        to 0.15 s after it, so the new slide still comes ≥ 0.3 s before the next word (never < 0.1 s before)"""
        x = find(W, tok, t0, t1)
        n = nb(x, 1)
        ve, vs = voice_end(x, n), voice_start(n, x)
        return round(max(ve + 0.12, min(max(ve + 0.15, min(ve + 0.25, vs - 0.3)), vs - 0.1)), 2)

    # ---- manual cut (raw time): «En cambio, con la C, sí.» (a slip for Z, demonstrated right after) ----
    sss, intenta = find(W, "sss", 238.8, 238.9), find(W, "intenta", 244.4, 244.5)
    manual = [(round(voice_end(sss, nb(sss, 1)) + 0.35, 2), round(voice_start(intenta, nb(intenta, -1)) - 0.30, 2))]
    for a, b in manual:
        print(f"  manual cut {a:.2f}–{b:.2f}: {lvl(grid(a))} at {grid(a):.3f} / {lvl(grid(b))} at {grid(b):.3f}",
              file=sys.stderr)
        if not (quiet(grid(a)) and quiet(grid(b))):
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)

    for a, b in zip(W, W[1:]):
        if any(a["end"] < m1 and b["start"] > m0 for m0, m1 in manual):
            continue                                   # the silence around a manual cut is set by that cut
        g = b["start"] - a["end"]
        ve, vs = voice_end(a, b), voice_start(b, a)
        slow = any(x0 <= ve < x1 for x0, x1 in SLOW)
        if slow:                                       # the student's time: only REAL silences over 2.2 s, → ~1.4 s
            if vs - ve <= 2.2:
                continue
            s0, e0 = ve + 0.80, vs - 0.60
            print(f"  student gap «{a['text']}» {ve:.2f}–{vs:.2f} ({vs - ve:.2f} s) → cut {s0:.2f}–{e0:.2f}: "
                  f"{lvl(grid(s0))} / {lvl(grid(e0))}", file=sys.stderr)
        else:
            if g <= 1.3 and vs - ve <= 1.3:
                continue
            s0, e0 = ve + 0.35, vs - 0.30              # keeps ~0.65 s of real silence
        for i in range(11):                            # both ends on a quiet frame (a click / breath at the frame-grid
            if quiet(grid(s0 - i * 0.01)):             # time moves the end by up to 0.1 s)
                s0 -= i * 0.01
                break
        for i in range(11):
            if quiet(grid(e0 + i * 0.01)):
                e0 += i * 0.01
                break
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
    for (x0, x1), (y0, y1) in zip(keep, keep[1:]):   # report joins that land on voice (at the frame-grid times)
        if not (quiet(grid(x1)) and quiet(grid(y0))):
            tag = "loud join" if max(db(grid(x1)), db(grid(y0))) > 50 else "join on voice"
            print(f"  {tag}: piece ends {grid(x1):.3f} ({lvl(grid(x1))}), next starts {grid(y0):.3f} "
                  f"({lvl(grid(y0))})", file=sys.stderr)

    # ---- slides (raw time of the change) ----
    S = {
        2: change("nederlands", 14.4, 14.5),     # «…de letters S en Z in het Nederlands.» → «Wat ga je leren?»
        3: change("holandés", 44.7, 44.8),       # «…con las letras S y Z en el holandés.» → «Empezamos con la letra…»
        4: change("médicos", 94.9, 95),          # «Dokters. Dokters. Médicos.» → «No todos los dialectos…»
        5: change("dokters", 120.1, 120.2),      # «…sí se pronuncia la S claramente. Dokters.» → «Hay otra similitud…»
        6: change("huizen", 161.8, 161.9),       # «Huis, huizen.» → «Ahora vamos a la letra más difícil, la Z.»
        7: change("s", 213.8, 213.9),            # «…cuando se escribe una S.» → «¿Cómo se pronuncia la Z…?»
        8: change("bzzz", 260.5, 260.7),         # «Bzzz.» → «La Z aparece en el holandés sobre todo…»
        9: change("espectáculo", 320.7, 320.8),  # «Entretenimiento o espectáculo.» → «Practicamos un poquito…»
        10: change("jugada", 403.6, 403.7),      # «Empujón o jugada.» → «A veces la S cambia en una Z…»
        11: change("casa", 454.0, 454.2),        # «Huis, huizen. Casa.» → «En verbos, esto también…»
        12: change("leer", 479.8, 479.9),        # «Ik lees, wij lezen. Leer.» → «En adjetivos…»
        13: change("sucio", 505.5, 505.6),       # «Een vies verband, een vieze wond. Sucio.» → «Ojo, que el cambio…»
        14: change("seno", 530.5, 530.6),        # «Borst, borsten. Pecho o seno.» → «Para terminar la clase…»
        15: change("zijn", 657.8, 657.9),        # whole sentence 4 «…te zijn.» → «Y ahora el verdadero reto.»
        16: change("tú", 675.4, 675.5),          # «¿Lo puedes hacer tú?» → «Wat heb je geleerd in deze les?»
        17: change("letras", 695.8, 695.9),      # «…con las dos letras.» → «Goed zo.»
    }
    HL = {
        2: [(f("como", 20.1, 20.2), "obj1"),            # «Como ya se puede ver … vas a entender la diferencia…»
            (f("también", 29.9, 30), "obj2"),           # «También vas a entender cuándo la S cambia a una Z…»
            (f("y", 37.0, 37.1), "obj3")],              # «Y es lógico que también vayamos a pronunciar…»
        3: [(f("tanto", 50.8, 50.9), "regla"),          # «Tanto en el español como en el holandés … traducción española.»
            (f("stoel", 73.5, 73.7), "stoel"),
            (f("televisie", 81.0, 81.1), "televisie"),
            (f("dokters", 89.5, 89.6), "dokters")],
        4: [(f("no", 98.1, 98.2), "dialectos"),         # «No todos los dialectos … palabra en vez de palabras.»
            (f("en", 115.8, 115.9), "nl")],             # «En el holandés sí se pronuncia la S claramente. Dokters.»
        5: [(f("hay", 121.5, 121.6), "es"),             # «Hay otra similitud … Mira: médico, médicos … casa, casas.»
            (f("en", 143.3, 143.4), "regla"),           # «En el holandés, la mayoría … algunas que terminan en S.»
            (f("dokter", 152.6, 152.7), "dokter"),
            (f("patiënt", 155.4, 155.5), "patient"),
            (f("kamer", 158.3, 158.4), "kamer"),
            (f("huis", 160.9, 161.0), "huis")],
        6: [(f("la", 168.3, 168.4), "regla"),           # «La letra Z no tiene la misma pronunciación … en las Américas.»
            (f("mira", 183.7, 183.8), "espana"),        # «Mira: zapato, caza, pez.» (pronunciación de España)
            (f("zapato", 189.2, 189.4), "america"),     # «Zapato, casa, pez.» (de América)
            (f("el", 193.6, 193.7), "c"),               # «El sonido de la C de España no existe … el inglés.»
            (f("el", 207.0, 207.1), "s")],              # «El sonido de la S de las Américas solo se usa…»
        7: [(f("mira", 218.9, 219), "regla"),           # «Mira, la letra Z en este idioma es la variante sonora…»
            (f("digamos", 226.5, 226.6), "sorda"),      # «Digamos que la S es un sonido sordo … ninguna vibración.»
            (f("sss", 238.8, 238.9), "s"),              # «Sss.»  [cut: «En cambio, con la C, sí.»]
            (f("intenta", 244.4, 244.5), None),         # «Intenta pronunciar los dos sonidos.» (both cards)
            (f("sss", 247.2, 247.3), "s"),              # «Sss. Nada.»
            (f("zzz", 250.8, 250.9), "z"),              # «Zzz. Sí.»
            (f("el", 254.0, 254.1), "abeja")],          # «El sonido Z no existe en el español … abeja. Bzzz.»
        8: [(f("la", 263.9, 264.0), "regla"),           # «La Z aparece en el holandés sobre todo al inicio y en el medio…»
            (f("ziek", 270.1, 270.2), "ziek"),
            (f("zwak", 276.4, 276.5), "zwak"),
            (f("gezond", 282.4, 282.5), "gezond"),
            (f("huizen", 288.4, 288.6), "huizen"),
            (f("al", 294.9, 295.0), "final"),           # «Al final de la palabra, casi solo aparece en palabras…»
            (f("quiz", 302.8, 303.0), "quiz"),
            (f("jazz", 309.1, 309.2), "jazz"),
            (f("showbiz", 314.8, 314.9), "showbiz")],
        9: [(f("en", 325.85, 325.95), "intro"),         # «En las siguientes palabras, el significado es diferente…»
            (f("saai", 332.9, 333.0), "saai"),
            (f("ik", 339.6, 339.7), "zaai"),            # «Ik zaai.»
            (f("sein", 347.0, 347.2), "sein"),
            (f("zijn", 353.9, 354.0), "zijn"),
            (f("ik", 360.3, 360.5), "sus"),             # «Ik sus.» (Scribe: «Ik zus»)
            (f("zus", 367.9, 368.1), "zus"),
            (f("zien", 374.5, 374.6), "sien"),          # «Sien. Sien. Es un nombre femenino en holandés.»
            (f("zien", 382.9, 383.0), "zien"),          # «Zien. Zien. Ver.»
            (f("set", 390.0, 390.1), "set"),
            (f("zet", 398.3, 398.5), "zet")],
        10: [(f("a", 406.1, 406.3), "regla"),           # «A veces la S cambia en una Z … A, E, I, O, U.»
             (f("por", 418.5, 418.6), "uitleg"),        # «Por ejemplo, los sustantivos reciben … pronunciación.»
             (f("neus", 440.9, 441.1), "neus"),
             (f("kies", 445.9, 446.1), "kies"),
             (f("huis", 451.2, 451.3), "huis")],
        11: [(f("en", 455.7, 455.8), "uitleg"),         # «En verbos, esto también suele ocurrir … las letras -en.»
             (f("ik", 464.8, 464.9), "nies"),
             (f("ik", 470.5, 470.6), "genees"),
             (f("ik", 476.5, 476.6), "lees")],
        12: [(f("en", 482.0, 482.1), "uitleg"),         # «En adjetivos, el cambio suele aparecer … en -e.»
             (f("een", 488.3, 488.4), "grijs"),
             (f("een", 494.8, 494.9), "boos"),
             (f("een", 501.5, 501.6), "vies")],
        13: [(f("ojo", 508.1, 508.2), "regla"),         # «Ojo, que el cambio … no ocurre cuando … como es el caso con»
             (f("arts", 518.7, 518.8), "arts"),
             (f("hoest", 522.7, 522.8), "hoest"),
             (f("borst", 527.0, 527.1), "borst")],
        14: [(f("para", 533.8, 533.9), "intro"),        # «Para terminar la clase, pronuncia … también para mí.»
             (f("ik", 541.3, 541.4), "z1"),             # «Ik ben ziek, maar mijn zus is gezond.»
             (f("de", 567.1, 567.2), "z2"),             # «De dokter zegt dat ik op de stoel moet zitten.»
             (f("ik", 598.8, 598.9), "z3"),             # «Ik nies veel. Moet jij soms ook niezen?»
             (f("het", 627.4, 627.5), "z4")],           # «Het is saai om in het ziekenhuis te zijn.»
        15: [(f("het", 663.3, 663.4), "reto"),          # «Het zal me ook een zorg zijn, zei mijn zus…»
             (f("lo", 674.4, 674.5), "jij")],           # «¿Lo puedes hacer tú?»
        16: [(f("ahora", 679.9, 680.0), "obj1"),        # «Ahora entiendes la diferencia … de las letras S y Z
             (f("y", 685.0, 685.1), "obj2"),            #   y sabes cuándo la S cambia a una Z…»
             (f("además", 689.9, 690.0), "obj3")],      # «Además, has practicado con la pronunciación…»
        17: [(f("goed", 697.0, 697.1), "goedzo"),       # «Goed zo.»
             (f("terminamos", 698.5, 698.6), "fin"),    # «Terminamos esta clase y este módulo aquí … practicando.»
             (f("veel", 708.4, 708.5), "succes")],      # «Veel succes en tot ziens.»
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
            shots.append({"t": max(th, t + 0.05), "img": f"slide-{k:02d}--{key}.png" if key else f"slide-{k:02d}.png",
                          "layout": "slot"})
    for s in shots:                                   # never switch inside a word
        for x in W:
            if x["start"] < s["t"] < x["end"]:
                s["t"] = x["end"] + 0.02
    slide_t = set(S.values())
    for s in shots[1:]:                               # …nor on voice (both bands): Scribe word ends can be early, and a
        t = s["t"]                                    # final /s/ runs on; it moves forward to the first quiet window
        if t in slide_t or quiet(t):                  # (max 0.35 s)
            continue
        q = next((t + i * 0.01 for i in range(36) if quiet(t + i * 0.01)), None)
        if q is not None:                             # the middle of that silence (max 0.15 s in: keep the lead)
            r = q
            while quiet(r + 0.01) and r - q < 0.3:
                r += 0.01
            q = min(q + 0.15, (q + r) / 2)
        else:                                         # no silence (she runs on): the quietest point nearby
            q = min((t + i * 0.01 for i in range(-10, 31)), key=lambda u: db(u) + hb(u))
        print(f"  highlight {s['img']} {t:.2f} ({lvl(t)}) → {q:.2f} ({lvl(q)})", file=sys.stderr)
        s["t"] = q
    for s in shots[1:]:                               # a switch inside a cut, or 1–6 frames after it, goes ON the cut
        for (a0, b0), (a, b) in zip(keep, keep[1:]):  # (one change, not a jump and then a highlight flicker)
            if b0 < s["t"] <= a + 0.2 and abs(s["t"] - grid(a)) > 1e-6:
                print(f"  {s['img']} {s['t']:.2f} → piece start {grid(a):.3f}", file=sys.stderr)
                s["t"] = grid(a)
        for (a, b), (c, d) in zip(keep, keep[1:]):   # …and a switch up to 6 frames before a cut waits for it
            if b - 0.2 <= s["t"] < b:
                print(f"  {s['img']} {s['t']:.2f} (piece ends {b:.2f}) → next piece start {grid(c):.3f}", file=sys.stderr)
                s["t"] = grid(c)
    shots.sort(key=lambda s: s["t"])
    shots = [s for i, s in enumerate(shots)          # two states at the same instant: the later one wins
             if i + 1 == len(shots) or shots[i + 1]["t"] - s["t"] > 1e-6]
    for k, t in S.items():                            # slide changes must land in silence (both bands)
        print(f"  slide {k:2d} at {t:7.2f} ({lvl(t)})", file=sys.stderr)
        if not quiet(t):
            print(f"  slide {k} change at {t:.2f} is on voice ({lvl(t)})", file=sys.stderr)
    on_cut = lambda t: any(abs(t - grid(a)) < 1e-6 for a, b in keep)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if not quiet(s["t"]) and not on_cut(s["t"]):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({lvl(s['t'])})", file=sys.stderr)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m7l6-bruto/les6.mp4", "slides": "../../.raw/render-m7l6",
            "out": "../../.raw/out/Modulo 7 - Leccion 6.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
