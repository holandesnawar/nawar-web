#!/usr/bin/env python3
"""Edit plan of M8 L5 «Zullen» (Margreet) from the source transcript (Scribe, word times on the source's base).
   python3 -I lecciones/M8L5/plan.py .raw/m8-src/m8l5.scribe.json > lecciones/M8L5/plan.json   (from video/clases)
Source = ../../.raw/m8-src/m8l5.mov (696.69 s, 1280×720, a real 30 fps), already lip-synced and joined: les5.1 (0–457.64
s, audio delayed 0.33) + les5.2 (457.64–696.69, audio delayed 0.33). So D = 0, T0 = 0. The transcript is on the
source's base in both parts (main() prints the median Scribe start − voice onset per part: +0.02 / +0.05 s, so no
offset to correct, unlike M8 L2's les2.2). The audio is gated: every pause is digital silence (0 dB) and the gate tails
and breaths stay ≤ 30 dB, so QUIET = 30 (as M8 L2).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until the topic sentence ends: «En esta lección
vas a aprender sobre el verbo zullen en neerlandés, que se usa para hablar del futuro y también para hacer propuestas o
para hacer citas.»); the card / row / objective being read is highlighted (LEAD s before the word; the plain slide when
nothing specific is said, i.e. title and subtitle); slides change in the silence 0.15–0.4 s after the last word about
the previous slide (0.25 s; 0.15 s when the silence is short), measured after the real end of the sound (voice end on
the energy curve, then any final /s/ still running above 3.5 kHz: HISS), except the answer slides (Nakijken, 12 and 14),
which arrive ~0.35 s before «Y las respuestas:», so the task and its pause show the exercise without answers. A change
that falls in the last 0.2 s kept before a jump cut waits for the cut (the new slide comes with the jump, ~0.3 s
before she speaks).
Silences over 1.3 s → ~0.65 s of real silence (voice end / start on the energy curve; the cut leaves 0.35 s after the
voice + 0.30 s before the next word), checked at the frame-grid time where lesson_video.py really cuts; a cut point
whose frame falls in a breath above QUIET moves to the nearest quiet frame (snap: 165.19 → 165.167, before «Y también
lo puedes usar…»). No DRILL: she never asks the student to repeat (each example is read once or twice with its
translation, for the student to hear, not to imitate).
The student's time: «Puedes pausar el vídeo por un momento y vamos a ver las respuestas juntos.» (slide 11) is followed
by 4.7 s of silence (606.01–610.75): cut to 3.5 s (0.4 s after «juntos.» + 3.1 s before «Y las respuestas:»). The
translation task (slide 13, «Y si quieres practicar más, intenta traducir estas frases por tu cuenta. … ¿Cómo se dice
en neerlandés…?», the deck says PAUZEER DE VIDEO) has no «pausa» but its only beat before «Y las respuestas:» is 2.4 s
(652.73–655.13, ≤ 3.8 s): kept whole, as M7 L3's task without «pausa».

THE JOIN (457.64, a camera jump): les5.1 ends with «Y has visto entonces un poquito la conjugación de zullen.»
(450.35–454.21) and les5.2 restarts with «Ya has visto entonces más o menos la conjugación de zullen. Ya sabes que solo
tienes que pensar en zal o zullen.» (462.89–470.89), then starts the jij rule, breaks off («…por ejemplo... Ay, no.
Okey, esa parte otra vez.») and restarts «Ya sabes entonces más o menos la conjugación del verbo zullen. Em, conoces
estas dos formas, zal y zullen. Eh, pero también existe zult…». Kept: les5.2's first sentence (it carries on into the
explanation) and its next one, then «Eh, pero también existe zult…» (510.97). Two cuts, all four ends in digital
silence: 444.44–462.52 (0.35 s after «…va al final.» of slide 9 → 0.3 s before «Ya»; no kept piece spans 457.64; slide
10 comes on this jump, in tab) and 471.45–510.64 (0.6 s after «zullen.», past its 18–30 dB breath tail → 0.25 s before
«Eh,»). The deck review's variant B (keep 462.89–466.61, go on at «Em, conoces estas dos formas…») was not used: its
first «zullen.» runs straight into «Ya sabes» (25–32 dB for 0.1 s, no silence), and «Em,» runs into «conoces» (29 dB),
so neither end is clean; variant A here is the review's other option, with both ends in silence and no repeated content
(«solo tienes que pensar en zal o zullen» = «conoces estas dos formas, zal y zullen»).

Removed by hand (all between silences or at a dip, cut points on the energy curve, dB printed at the frame grid):
  · «Por ejemplo, ehm, en tu trabajo puedes decir a tu jefe, ehm--» (169.03–177.47, slide 5): false start of «por
    ejemplo, en tu trabajo, si tu jefe te pide…». The cut starts at the frame in the /p/ closure after «formales.»
    (19 dB), the review's 169.00.
  · «qué va,» (141.07–141.67, slide 5) in «completamente seguro qué va, qué va a pasar en el futuro» (self-correction;
    6 / 8 dB dips on both sides).
  · the first «más,» (162.50–162.87, slide 5) in «…o más formal, más, más claro, entonces.» (a 0.16 s word restarted at
    once; 4 dB after «formal,», 18 dB in the 50 ms gap before the second «más»).
  · «ehm,» (251.97–253.04, slide 6) in «…no es incorrecto, ehm, pero no suena tan natural…»; «Eh,» (516.90–517.96,
    slide 10) between «…la forma de jij y u.» and «y significa exactamente lo mismo.»; «eh,» (526.19–527.41) in «…un
    poquito más formal, eh, pero significa básicamente lo mismo.»; «Em,» (551.27–553.07) between «…no se agrega la T.»
    and «Por eso sí puedes decir…»: fillers alone between silences.
  · «Zullen we, ehm,» (274.87–279.45, slide 7): false start of «si quieres hacer una propuesta: zullen we dansen?».
  · «Y | un truco que te puede--» (343.54–346.80, slide 8): false start of «un truco que te puede ayudar…».
  · «Y para las formas singulares, pues el verbo queda en infinitiva-- pues el verbo queda en infinitivo y no cambia,
    zullen.» (363.10–372.66, slide 8, the review's 363.70–372.90): a wrong statement (she means the plural forms; the
    truco card writes zullen = wij, jullie, zij) with a false start inside. «Todas son con zal. | Entonces, solo tienes
    que aprender zal y zullen, y luego el infinitivo.»
  · The join (above).
  · «Eh, pero si también sabes cuando un, un holandés te dice-- cuando un-- una persona neerlandesa te diría esto, pues
    sabes qué significa, que también existe zult, entonces.» (530.26–542.23, slide 10; optional in the review): tangled,
    three self-corrections; the zult card and the sentences before it already say it.
  · «Pero si el jij está después, como en una pregunta, siempre tienes que usar el zal, porque no puede llevar la T.»
    (559.97–567.69, slide 10): wrong (zul jij? also exists; the FÍJATE card writes it). The cut starts at the quietest
    frame of her breath after «entonces.» (26 dB). «Si el jij está después, nunca lleva la T.» stays (true).
  · «Aquí, eh, tienes que rellenar los huecos con la, con la forma correcta de zullen.» (588.76–597.09, slide 11): said
    again at once, cleanly.
  · «Em, y para practicar un poquito más,» (632.57–637.57, slide 13): repeats «Y si quieres practicar más, intenta
    traducir estas frases por tu cuenta.»; «más,» runs into «piensa» with a 0.1 s dip, the cut ends at its frame (11 dB).
  · «y «Si estudia bien, aproba--»» (646.77–649.81, slide 13): false start of item 4.
  Not cut: «no lleva-- el verbo no lleva la T» (547.79–548.33: the dip between «lleva» and «el» stays at 32–37 dB, on
  voice at the frame grid); «el ot-- el otro verbo» (436.15: 17–30 dB for 0.1 s inside the phrase); «de ma-- una
  manera» (241.29: ≥ 32 dB); «si usas el, el zullen» (no silence after «usas»); «más, más natural» (213.81: no clean
  cut); the sentence-initial «Eh, / Ehm, / Em,» that run into their next word (34.65, 107.57, 154.31, 160.85,
  244.03, 247.47, 322.29, 326.89, 386.03, 416.53, 510.97, 523.25: no silence after them, at most a ≤ 0.1 s dip; at
  154.57, 327.53 and 386.60 the dip is a 20–30 ms trough at 12–22 dB with the next word's voice 10–30 ms after the
  frame, so a cut there would start on the filler's tail, right at the onset: not alone, not clean).
  «Halem significa aprobar.» (86.79, Scribe logprob −0.71): most likely «halen» said fast; the gloss is right and the
  card writes «halen = aprobar», so it stays (the review's optional cut 86.70–88.95 is only for a real slip). «la
  frase … no es incorrecto» (gender slip, inside a sentence) stays.
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next silence
(and off the tail of a final /s/); a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to
0.2 s before a cut waits for the next piece. A slide starts directly in its first highlight state when that highlight
would come < 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash: 2 obj1, 3 regel, 4 regel, 7
regel, 9 regel, 10 tab, 16 gustado). A highlight up to 0.2 s after a jump cut that would land on a breath goes on the
cut, not past the breath (slide 5 formal: 165.167, 0.33 s before «Y»). Slide 4 comes at 98.80, where the breath that
follows «neerlandés,» fades (change() would land in it at 98.78: 21–23 dB, 9–10 dB above 3.5 kHz).
Deck keys used: 2 obj1 («Entonces, vas a aprender a conjugar este verbo,»), obj2 («ehm, y vas a aprender cómo hablar del
futuro…»), obj3 («Y después de esa lección puedes hacer citas o propuestas…») · 3 regel («Para hablar del futuro en
neerlandés se usa zullen con un infinitivo.»), z1, z2 («O: Als hij goed leert, … Zal halen, aprobará.»), regel again
(«Entonces, esta es una opción para hablar del futuro en neerlandés,») · 4 regel («pero en el lenguaje cotidiano … puedo
decir:»), p1, p2, vraag («¿Cuál es la diferencia…?») · 5 plain for «Pues en neerlandés, si usas el, el zullen con un
infinitivo, suena un poquito más» (the title), formal, seguro, promesa («eh, y más como una promesa, si ya estás…
completamente seguro…»), z1 («Por ejemplo, si digo: Ik zal je morgen bellen… te lo prometo.»), regel («Eh, entonces,
usa el zullen, sobre todo cuando quieres sonar más seguro… más claro, entonces.»), formal («Y también lo puedes usar en
situaciones un poquito más formales. | Por ejemplo, en tu trabajo, si tu jefe te pide que hagas alguna tarea,»), w1
(«le puedes decir: Ik zal het morgen doen…», the review's 182.78), w2 («O, por ejemplo: Ik zal morgen de mail sturen…») ·
6 plain for «Y el presente es un poquito más, más natural … de la frase "Mañana voy a trabajar"» (title + subtitle), n1
(«sería: Ik ga morgen werken…»), n2, plain for «Entonces, puedes usar también el presente para hablar del futuro de una
manera … más cotidiana, más natural.» (the EN EL DÍA A DÍA side card has no key), n3 («Ehm, y la frase Ik zal morgen
werken no es incorrecto, pero no suena tan natural…») · 7 regel («También puedes usar el zullen para hacer una propuesta.
Entonces, en vez de decir … una orden, … muchas personas dicen, si quieres hacer una propuesta:»), p0 («zullen we
dansen?… Vamos a bailar, Zullen we dansen?»: on the jump of the «Zullen we, ehm,» cut), p1 («O si estás en una fiesta y
quieres irte…»), p2 («O: Zal ik je helpen?…»), plain for «Aquí cada vez, entonces, una forma de zullen con el
infinitivo.», p1 («Zullen we gaan?»), p2 («Zal ik je helpen?»), p3 («O: Zullen we beginnen? ¿Empezamos?»), regel2 («Eh, y
así suena más amable y muy natural. Ehm, entonces, puedes usar el zullen para ofrecer algo o hacer una propuesta.») ·
8 plain for «La construcción de esto, entonces, es zullen con el infinitivo.» (the subtitle), truco («un truco que te
puede ayudar … y luego el infinitivo.»), c1, c2, c3, fijate («Ehm, y fíjate que solo se conjuga el zullen…») · 9 regel
(«También se usa zullen con el infinitivo para hacer una cita.»), a1 («Por ejemplo: Zullen we morgen naar de film
gaan?…»), a2 («Zullen we maandag afspreken?…»), fijate («Ehm, y fíjate que aquí el zullen cada vez va primero … al final
en la frase.»; the review's 412.1 is on the a2 sentence), a1 («Zullen we morgen naar de film gaan? Gaan es el otro
verbo»: the underlined gaan), a2 («… Afspreken es el otro verbo, va al final.») · 10 tab («Ya has visto entonces más o
menos la conjugación de zullen. Ya sabes que solo tienes que pensar en zal o zullen.»), zult («Eh, pero también existe
zult, que es la forma de jij y u. … pero significa básicamente lo mismo.»: on the join's jump), inv («Pero fíjate que
cuando el jij está después del verbo … Si el jij está después, nunca lleva la T.») · 11 plain (the task and its pause;
q1–q5 not used: she does not read the items) · 12 plain for «Y las respuestas:», q1–q5 · 13 plain for «Y si quieres
practicar más, … por tu cuenta. | piensa en estas frases. ¿Cómo se dice en neerlandés entonces:», r1–r4 (+ the beat on
r4) · 14 plain for «Y las respuestas:», r1–r4 · 15 plain («Pues esta fue la lección.») · 16 gustado («Espero que te haya
ayudado y que te haya gustado.»), oefenen («No olvides practicar»), volgende («y nos vemos en la próxima.»), doei
(«Adiós.»). Every deck slide is shown while she talks about it (none skipped)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the source is already lip-synced (les5.1 and les5.2 audio both delayed 0.33)
T0 = -D                     # source AUDIO time at the source's t = 0
JOIN = 457.64               # les5.1 | les5.2 (a camera jump)
START, END = 9.65, 692.55   # «Hoi» voice from 9.95 (digital silence before); «Adiós.» voice ends ~692.35 (the
                            #   source's audio ends 696.69)
LEAD = 0.3
QUIET = 30                  # gated audio (as M8 L2): pauses are 0 dB, gate tails and breaths < 30 dB
HISS = 8                    # dB above 3.5 kHz: 0 in the gated pauses, a final /s/ at 10–45 dB
DRILL = []                  # no repetition drills in this lesson (she never asks the student to repeat)
RAW = "m8l5.mov"


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the source's voice in 20 ms windows (snap cuts to real silence), and the same above 3.5 kHz (a final /s/
    is quiet broadband but runs on up there)"""
    cache = os.path.join(os.path.dirname(raw), "m8l5.a16.raw")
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
    """a word Scribe starts in silence (> 0.3 s before any voice) starts at the voice onset (words over 0.8 s). The walk
    back to the onset stops only at 3 quiet windows in a row, and the 0.4 s before it may hold 1–2 loud windows (a
    click or breath)"""
    for x in W:
        if x["end"] - x["start"] <= 0.8:
            continue
        t = x["end"] - 0.02                           # the voiced stretch that ends the word, back to its onset
        while not all(db(t - 0.01 - i * 0.01) <= QUIET for i in range(3)) and t > x["start"]:
            t -= 0.01
        if t - x["start"] > 0.6 and sum(db(t - 0.02 - i * 0.01) > QUIET for i in range(40)) <= 2:   # ≥ 0.4 s of silence
            print(f"  start of «{x['text']}» {x['start']:.2f} → {t - 0.05:.2f} (voice from {t:.2f})", file=sys.stderr)
            x["start"] = round(t - 0.05, 2)


def main():
    W = load(sys.argv[1])
    src_dir = os.path.dirname(os.path.abspath(sys.argv[1]))
    db, hiss = energy(os.path.join(src_dir, RAW))

    # the transcript is on the source's base in both parts (unlike M8 L2's les2.2): voice onsets after ≥ 1 s of
    # silence vs Scribe word starts, per part (≈ 0 means no offset to correct)
    for lo, hi, name in ((START, JOIN, "les5.1"), (JOIN, END, "les5.2")):
        offs = []
        for p, x in zip(W, W[1:]):
            if not (lo < x["start"] < hi) or x["start"] - p["end"] < 1.0:
                continue
            c = [x["start"] + i * 0.01 for i in range(-120, 80)
                 if db(x["start"] + i * 0.01) > 40 and all(db(x["start"] + i * 0.01 - 0.02 - k * 0.02) < 30 for k in range(15))]
            if c:
                offs.append(x["start"] - min(c, key=lambda v: abs(v - x["start"])))
        print(f"  {name}: Scribe start − voice onset, median {np.median(offs):+.2f} s over {len(offs)} onsets", file=sys.stderr)

    fix_starts(W, db)
    f = lambda tok, t: first(W, tok, t - 0.06, t + 0.06)
    e = lambda tok, t: end_of(W, tok, t - 0.06, t + 0.06)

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
        return round(a, 3), round(b, 3)

    def dip(lo, hi):
        """the quietest frame of the 30 fps grid in [lo, hi] (a cut point between two words with no real silence)"""
        fr = [k / 30 for k in range(int(np.ceil(lo * 30)), int(np.floor(hi * 30)) + 1)]
        return round(min(fr, key=db), 3)

    def snap(t, lo, hi):
        """t itself when its frame is quiet; else the quiet (≤ QUIET) frame of the 30 fps grid in [lo, hi] nearest t
        (t when there is none)"""
        if db(grid(t)) <= QUIET:
            return round(t, 3)
        fr = [k / 30 for k in range(int(np.ceil(lo * 30)), int(np.floor(hi * 30)) + 1) if db(k / 30) <= QUIET]
        return round(min(fr, key=lambda v: abs(v - t)), 3) if fr else round(t, 3)

    # ---- manual cuts (source time) ----
    manual = [
        (dip(168.98, 169.06), round(voice_start(f("por", 177.99)) - 0.52, 3)),
        #   «Por ejemplo, ehm, en tu trabajo puedes decir a tu jefe, ehm--» (slide 5, false start of «por ejemplo, en tu
        #   trabajo, si tu jefe te pide…»). «formales.» runs into «Por» with no pause: the cut starts at the frame in
        #   the /p/ closure between them (19 dB), and the next piece starts in the digital silence before her breath
        #   (177.51–177.68, 21–29 dB), 0.52 s before the second «por».
        (dip(141.00, 141.10), dip(141.60, 141.74)),
        #   «qué va,» in «completamente seguro qué va, qué va a pasar en el futuro» (slide 5, self-correction): from the
        #   dip after «seguro» to the dip before the second «qué»
        (dip(162.45, 162.53), dip(162.84, 162.90)),
        #   the first «más,» in «…o más formal, más, más claro, entonces.» (slide 5): a 0.16 s word restarted at once (an
        #   unintentional repetition, unlike the «más, más natural» of slide 6, which has no clean cut). From the silence
        #   after «formal,» (4 dB at 162.500) to the 50 ms gap between the two «más» (18 dB at 162.867, past the first
        #   one's /s/; the second's voice from 162.91): «…o más formal, | más claro, entonces.»
        mcut(e("incorrecto", 250.85), f("ehm", 252.25), e("ehm", 252.25), f("pero", 253.33), after=0.45),
        #   «ehm,» alone in «…no es incorrecto, ehm, pero no suena tan natural…» (slide 6)
        mcut(e("propuesta", 273.87), f("zullen", 275.45), e("ehm", 277.79), f("zullen", 279.79)),
        #   «Zullen we, ehm,» (slide 7, false start of «zullen we dansen?»; Scribe stretches the first «Zullen» from
        #   274.47, fix_starts moves it to its voice)
        mcut(e("infinitivo", 342.59), f("y", 344.45), e("puede--", 346.15), f("un", 347.05), before=0.20),
        #   «Y | un truco que te puede--» (slide 8, false start of «un truco que te puede ayudar…»)
        mcut(e("zal", 362.35), f("y", 363.85), e("zullen", 371.83), f("entonces", 373.01)),
        #   «Y para las formas singulares, pues el verbo queda en infinitiva-- pues el verbo queda en infinitivo y no
        #   cambia, «zullen».» (slide 8): wrong, she means the plural forms (the truco card: zullen = wij, jullie, zij);
        #   «Entonces, solo tienes que aprender zal y zullen…» follows «Todas son con zal.»
        mcut(e("final", 443.85), f("y", 450.35), e("zullen", 453.91), f("ya", 462.89)),
        #   THE JOIN (1): les5.1's last sentence «Y has visto entonces un poquito la conjugación de «zullen».», its
        #   silence, the camera jump at 457.64 and les5.2's silence; slide 10 comes on this jump, 0.3 s before les5.2's
        #   «Ya has visto entonces más o menos la conjugación de zullen.»
        mcut(e("zullen", 470.55), f("em", 472.11), e("zullen", 509.61), f("eh", 510.97), after=0.60, before=0.25),
        #   THE JOIN (2): les5.2's first try at the jij rule and its restart, «Em, pero fíjate que cuando el jij va
        #   después de un verbo, … por ejemplo... Ay, no. Okey, esa parte otra vez. Ya sabes entonces más o menos la
        #   conjugación del verbo zullen. Em, conoces estas dos formas, zal y zullen.»: kept «…Ya sabes que solo tienes
        #   que pensar en zal o zullen. | Eh, pero también existe zult…». Both ends in digital silence (0.60 s after
        #   the voice of «zullen.» clears its 18–30 dB breath tail)
        mcut(e("u", 516.43), f("eh", 517.55), e("eh", 517.55), f("y", 518.19), before=0.20),
        #   «Eh,» alone between «…la forma de jij y u.» and «y significa exactamente lo mismo.» (slide 10): the 0.25 s
        #   after it are at 5–20 dB; the cut starts in the low breath (20–30 dB) after «u.»
        mcut(e("formal", 525.35), f("eh", 526.73), e("eh", 526.73), f("pero", 527.69)),
        #   «eh,» alone in «zult es un poquito más formal, eh, pero significa básicamente lo mismo.»
        mcut(e("mismo", 529.51), f("eh", 530.61), e("entonces", 541.07), f("pero", 542.53)),
        #   «Eh, pero si también sabes cuando un, un holandés te dice-- cuando un-- una persona neerlandesa te diría
        #   esto, pues sabes qué significa, que también existe zult, entonces.» (tangled, self-corrections; the zult
        #   card already says it means the same and is a bit more formal)
        (dip(551.26, 551.34), mcut(e("t", 550.87), f("em", 552.01), e("em", 552.01), f("por", 553.39))[1]),
        #   «Em,» alone between «…no se agrega la T.» and «Por eso sí puedes decir jij zult…» (the start: the digital
        #   silence before a 20 dB click at 551.37)
        (dip(559.90, 560.15), round(voice_start(f("entonces", 568.19)) - 0.45, 3)),
        #   «Pero si el jij está después, como en una pregunta, siempre tienes que usar el zal, porque no puede llevar la
        #   T.»: wrong (zul jij? also exists, the FÍJATE card writes it); «Si el jij está después, nunca lleva la T.»
        #   (573.87) stays. After «entonces.» she breathes in (559.86–560.45, 25–30 dB): the cut starts at its quietest
        #   frame, 0.2 s after the voice, and keeps 0.45 s of silence before «Entonces,»
        mcut(e("practicar", 587.93), f("aquí", 588.97), e("zullen", 594.35), f("aquí", 597.41)),
        #   «Aquí, eh, tienes que rellenar los huecos con la, con la forma correcta de zullen.» (slide 11): said again at
        #   once, cleanly, as «Aquí tienes que rellenar los huecos con la forma correcta de zullen.»
        (round(voice_end(e("cuenta", 631.73)) + 0.50, 3), dip(637.50, 637.62)),
        #   «Em, y para practicar un poquito más,» (slide 13): it repeats «Y si quieres practicar más, intenta traducir
        #   estas frases por tu cuenta.»; «piensa» follows «más,» with only a 0.1 s dip (11–19 dB), so the cut ends at
        #   the frame in it and the 0.5 s of silence goes after «cuenta.»
        mcut(e("ayude", 645.89), f("y", 647.03), e("aproba--", 648.71), f("y", 650.09), before=0.20),
        #   «y «Si estudia bien, aproba--»» (slide 13, false start of «y «Si estudia bien, aprobará el examen»?»)
    ]
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
        if db(grid(a)) > QUIET or db(grid(b)) > QUIET:
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {e("juntos", 605.59): "«Puedes pausar el vídeo por un momento y vamos a ver las respuestas juntos.» (slide 11)",
              e("examen", 652.29): "«…y «Si estudia bien, aprobará el examen»?» (slide 13: the task and its only beat "
                                   "before «Y las respuestas:»)"}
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
            # on the frame grid, both cut points in the silence (not in a breath > QUIET): the nearest quiet frame
            s1, e1 = snap(s0, ve + 0.05, vs - 0.35), snap(e0, ve + 0.35, vs - 0.05)
            if (s1, e1) != (round(s0, 3), round(e0, 3)) and (db(grid(s0)) > QUIET or db(grid(e0)) > QUIET):
                print(f"  silence cut {s0:.2f}–{e0:.2f} ({db(grid(s0)):.0f} / {db(grid(e0)):.0f} dB) → {s1:.3f}–{e1:.3f} "
                      f"({db(s1):.0f} / {db(e1):.0f} dB)", file=sys.stderr)
                s0, e0 = s1, e1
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
    for x0, x1 in keep:                               # the join must be a clean cut: no kept piece spans it
        if x0 < JOIN < x1:
            print(f"  piece {x0:.2f}–{x1:.2f} SPANS THE JOIN {JOIN}", file=sys.stderr)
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

    def answers(next_start):
        """answer slide (Nakijken): ~0.35 s before she starts correcting (the pause stays on the question slide)"""
        return round(voice_start(next_start) - 0.35, 2)

    # ---- slides (source time of the change) ----
    S = {
        2: change(e("citas", 27.73), f("entonces", 29.55)),          # «…o para hacer citas.» → «Entonces, vas a aprender a
                                                                      #   conjugar este verbo,»
        3: change(e("zullen", 46.45), f("para", 52.37)),              # «…con el verbo zullen.» → «Para hablar del futuro…»
        4: 98.80,                                                     # «Entonces, esta es una opción para hablar del futuro
                                                                      #   en neerlandés,» (slide 3's rule) → «pero en el
                                                                      #   lenguaje cotidiano…» (slide 4's rule). The /s/ of
                                                                      #   «neerlandés,» runs to ~98.53, then a breath
                                                                      #   (98.63–98.79, 21–23 dB, 9–10 dB above 3.5 kHz, over
                                                                      #   HISS) where change() would land (98.78); 98.80 is the
                                                                      #   frame where it fades (17 dB, 6 dB above 3.5 kHz),
                                                                      #   0.27 s after the /s/, 0.29 s before «pero» (99.09)
        5: change(e("futuro", 124.13), f("pues", 126.67)),            # «…maneras de hablar del futuro?» → «Pues en
                                                                      #   neerlandés, si usas el, el zullen…»
        6: change(e("formal", 203.25), f("y", 212.01)),               # «…es una promesa, es más formal.» → «Y el presente es
                                                                      #   un poquito más, más natural…»
        7: change(e("diaria", 256.13), f("también", 262.53)),         # «…en una conversación diaria.» → «También puedes
                                                                      #   usar el zullen para hacer una propuesta.»
        8: change(e("propuesta", 332.61), f("la", 338.89)),           # «…ofrecer algo o hacer una propuesta.» → «La
                                                                      #   construcción de esto…»
        9: change(e("infinitivo", 392.29), f("también", 395.99)),     # «…queda en infinitivo.» → «También se usa zullen…
                                                                      #   para hacer una cita.»
        10: change(e("final", 443.85), f("ya", 462.89)),              # «…va al final.» → (the join) «Ya has visto entonces
                                                                      #   más o menos la conjugación de zullen.»: on the jump
        11: change(e("t", 576.37), f("y", 586.35)),                   # «…nunca lleva la T.» → «Y como siempre, un ejercicio
                                                                      #   para practicar.»
        12: answers(f("y", 610.75)),                                  # after the pause: «Y las respuestas:»
        13: change(e("gaan", 626.45), f("y", 628.55)),                # «Volgende week zullen wij op vakantie gaan.» → «Y si
                                                                      #   quieres practicar más…»
        14: answers(f("y", 655.13)),                                  # after the task's beat: «Y las respuestas:»
        15: change(e("examen", 677.05), f("pues", 682.09)),           # «…aprobará el examen».» → «Pues esta fue la lección.»
        16: change(e("lección", 683.13), f("espero", 684.07)),        # «Pues esta fue la lección.» → «Espero que te haya
                                                                      #   ayudado…»
    }
    HL = {
        2: [(f("entonces", 29.55) - LEAD, "obj1"),           # «Entonces, vas a aprender a conjugar este verbo,»
            (f("ehm", 34.65) - LEAD, "obj2"),                # «ehm, y vas a aprender cómo hablar del futuro usando el verbo
                                                              #   zullen.»
            (f("y", 40.09) - LEAD, "obj3")],                 # «Y después de esa lección puedes hacer citas o propuestas en
                                                              #   neerlandés con el verbo zullen.»
        3: [(f("para", 52.37) - LEAD, "regel"),              # «Para hablar del futuro en neerlandés se usa zullen con un
                                                              #   infinitivo.»
            (f("por", 58.45) - LEAD, "z1"),                  # «Por ejemplo: Ik zal je morgen bellen. … Te llamaré mañana.»
            (f("o", 71.49) - LEAD, "z2"),                    # «O: Als hij goed leert, zal hij zijn toets halen. Si estudia
                                                              #   bien, aprobará el examen. … Zal halen, aprobará.»
            (f("entonces", 95.33) - LEAD, "regel")],         # «Entonces, esta es una opción para hablar del futuro en
                                                              #   neerlandés,» (the rule again)
        4: [(f("pero", 99.09) - LEAD, "regel"),              # «pero en el lenguaje cotidiano, los holandeses también usamos
                                                              #   muchísimo el presente para hablar del futuro. Eh, por ejemplo,
                                                              #   puedo decir:»
            (f("ik", 110.35) - LEAD, "p1"),                  # «Ik bel je morgen, te llamo mañana,»
            (f("o", 114.09) - LEAD, "p2"),                   # «o Ik zal je morgen bellen, te llamaré mañana.»
            (f("cuál", 119.00) - LEAD, "vraag")],          # «¿Cuál es la diferencia entonces entre esas dos frases…?»
        5: [(f("formal", 133.95) - LEAD, "formal"),          # (before: «Pues en neerlandés, si usas el, el zullen con un
                                                              #   infinitivo, suena un poquito más», plain: the title)
                                                              #   «formal,» («poquito más» runs on: the highlight goes to
                                                              #   the 12–22 dB dip before «formal»)
            (f("un", 134.87) - 0.2, "seguro"),               # «un poco más seguro,» (0.2 s: at LEAD it would land on
                                                              #   the fading tail of «formal,», 24 dB; 134.67 is at 14)
            (f("eh", 136.83) - LEAD, "promesa"),             # «eh, y más como una promesa, si ya estás, eh, completamente
                                                              #   seguro qué va a pasar en el futuro.»
            (f("por", 144.59) - LEAD, "z1"),                 # «Por ejemplo, si digo: Ik zal je morgen bellen, te llamaré
                                                              #   mañana, seguro que te llamo mañana, te lo prometo.»
            (f("eh", 154.31) - LEAD, "regel"),               # «Eh, entonces, usa el zullen, sobre todo cuando quieres sonar
                                                              #   más seguro, ehm, o más formal, más, más claro, entonces.»
            (f("y", 165.51) - LEAD, "formal"),               # «Y también lo puedes usar en situaciones un poquito más
                                                              #   formales. | Por ejemplo, en tu trabajo, si tu jefe te pide
                                                              #   que hagas alguna tarea,»
            (f("le", 183.11) - LEAD, "w1"),                  # «le puedes decir: Ik zal het morgen doen, lo haré mañana. Es
                                                              #   más como una promesa, entonces más formal.»
            (f("o", 192.33) - LEAD, "w2")],                  # «O, por ejemplo: Ik zal morgen de mail sturen, enviaré el correo
                                                              #   mañana. Ya estás seguro…, es más formal.»
        6: [(f("sería", 223.17) - LEAD, "n1"),               # (before: «Y el presente es un poquito más, más natural … de la
                                                              #   frase "Mañana voy a trabajar"», plain: title + subtitle)
                                                              #   «sería: Ik ga morgen werken. Ga es voy, entonces
                                                              #   literalmente: Voy a trabajar mañana.»
            (f("o", 233.29) - LEAD, "n2"),                   # «O: Ik werk morgen, mañana trabajo.»
            (f("entonces", 238.01) - LEAD, None),            # «Entonces, puedes usar también el presente para hablar del
                                                              #   futuro de ma-- una manera … más cotidiana, más natural.»
                                                              #   (plain: the EN EL DÍA A DÍA side note has no key)
            (f("ehm", 247.47) - LEAD, "n3")],                # «Ehm, y la frase Ik zal morgen werken no es incorrecto, | pero no
                                                              #   suena tan natural en una conversación diaria.»
        7: [(f("también", 262.53) - LEAD, "regel"),          # «También puedes usar el zullen para hacer una propuesta.
                                                              #   Entonces, en vez de decir, por ejemplo, una orden, … muchas
                                                              #   personas dicen, si quieres hacer una propuesta:»
            (f("zullen", 279.79) - LEAD, "p0"),              # «zullen we dansen?, por ejemplo. Eh, vamos a bailar. … Vamos a
                                                              #   bailar, Zullen we dansen?»
            (f("o", 291.19) - LEAD, "p1"),                   # «O si estás en una fiesta y quieres irte, … Zullen we gaan? ¿Nos
                                                              #   vamos? Estás preguntando.»
            (f("o", 301.81) - LEAD, "p2"),                   # «O: Zal ik je helpen? ¿Te ayudo? Zal ik je helpen?»
            (f("aquí", 308.29) - LEAD, None),                # «Aquí cada vez, entonces, una forma de zullen con el
                                                              #   infinitivo.» (plain)
            (f("zullen", 312.80) - LEAD, "p1"),         # «Zullen we gaan?,»
            (f("zal", 314.93) - LEAD, "p2"),                 # «Zal ik je helpen?»
            (f("o", 317.69) - LEAD, "p3"),                   # «O: Zullen we beginnen? ¿Empezamos?»
            (f("eh", 322.29) - LEAD, "regel2")],             # «Eh, y así suena más amable y muy natural. Ehm, entonces,
                                                              #   puedes usar el zullen para ofrecer algo o hacer una propuesta.»
        8: [(f("un", 347.05) - LEAD, "truco"),               # (before: «La construcción de esto, entonces, es zullen con el
                                                              #   infinitivo.», plain: the subtitle) «un truco que te puede
                                                              #   ayudar es que solo necesitas aprender dos formas de zullen.
                                                              #   Zal para todas las formas singulares … Todas son con zal. |
                                                              #   Entonces, solo tienes que aprender zal y zullen, y luego el
                                                              #   infinitivo.»
            (f("zullen", 378.88) - LEAD, "c1"),       # «Zullen we dansen?,»
            (f("zal", 380.93) - LEAD, "c2"),                 # «Zal ik je morgen bellen?,»
            (f("zullen", 383.07) - LEAD, "c3"),              # «Zullen we gaan?»
            (f("ehm", 386.03) - LEAD, "fijate")],            # «Ehm, y fíjate que solo se conjuga el zullen, entonces. El otro
                                                              #   verbo no cambia, queda igual, queda en infinitivo.»
        9: [(f("también", 395.99) - LEAD, "regel"),          # «También se usa zullen con el infinitivo para hacer una cita.»
            (f("por", 400.39) - LEAD, "a1"),                 # «Por ejemplo: Zullen we morgen naar de film gaan? ¿Vamos al cine
                                                              #   mañana? O ¿quieres ir al cine mañana?»
            (f("zullen", 408.29) - LEAD, "a2"),      # «Zullen we maandag afspreken? ¿Quedamos el lunes? Zullen we
                                                              #   maandag afspreken?»
            (f("ehm", 416.53) - LEAD, "fijate"),             # «Ehm, y fíjate que aquí el zullen cada vez va primero … y el
                                                              #   otro verbo va completamente al final en la frase.»
            (f("zullen", 432.33) - LEAD, "a1"),              # «Zullen we morgen naar de film gaan? Gaan es el ot-- el otro
                                                              #   verbo, entonces.» (the underlined gaan)
            (f("zullen", 438.79) - LEAD, "a2")],             # «Zullen we maandag afspreken? Afspreken es el otro verbo, va al
                                                              #   final.» (the underlined afspreken)
        10: [(f("ya", 462.89) - LEAD, "tab"),                # «Ya has visto entonces más o menos la conjugación de zullen. Ya
                                                              #   sabes que solo tienes que pensar en zal o zullen.»
             (f("eh", 510.97) - LEAD, "zult"),               # «Eh, pero también existe zult, que es la forma de jij y u. | y
                                                              #   significa exactamente lo mismo. … zult es un poquito más
                                                              #   formal, | pero significa básicamente lo mismo.»
             (f("pero", 542.53) - LEAD, "inv")],             # «Pero fíjate que cuando el jij está después del verbo, no lleva--
                                                              #   el verbo no lleva la T, … jij zult … jij zal, es lo mismo
                                                              #   entonces. | Entonces, jij zult, jij zal, zal jij. Si el jij
                                                              #   está después, nunca lleva la T.»
        12: [(f("ik", 612.31) - LEAD, "q1"),                 # (before: «Y las respuestas:», plain) «Ik zal je morgen bellen.»
             (f("zullen", 615.01) - LEAD, "q2"),
             (f("hij", 618.25) - LEAD, "q3"),
             (f("zal", 620.99) - LEAD, "q4"),
             (f("volgende", 624.07) - LEAD, "q5")],
        13: [(f("vamos", 642.19) - LEAD, "r1"),              # (before: «Y si quieres practicar más, intenta traducir estas
                                                              #   frases por tu cuenta. | piensa en estas frases. ¿Cómo se dice
                                                              #   en neerlandés entonces:», plain) «Vamos a comer»,
             (f("te", 643.47) - 0.2, "r2"),                  # «Te llamaré mañana», (0.2 s: at LEAD it would land on
                                                              #   the fading tail of «comer»,», 23–25 dB; 643.27 is at 12)
             (f("quieres", 645.28) - LEAD, "r3"),           # «¿Quieres que te ayude?»
             (f("y", 650.09) - LEAD, "r4")],                 # «y "Si estudia bien, aprobará el examen"?» + the beat
        14: [(f("zullen", 656.87) - LEAD, "r1"),             # (before: «Y las respuestas:», plain) «Zullen we eten? Para Vamos
                                                              #   a comer.»
             (f("ik", 660.55) - LEAD, "r2"),
             (f("zal", 664.77) - LEAD, "r3"),                # «Zal ik je helpen? ¿Quieres que te ayude? o ¿Te ayudo? Zal ik je
                                                              #   helpen?»
             (f("als", 671.23) - LEAD, "r4")],
        16: [(f("espero", 684.07) - LEAD, "gustado"),        # «Espero que te haya ayudado y que te haya gustado.»
             (f("no", 687.33) - LEAD, "oefenen"),            # «No olvides practicar»
             (f("y", 689.19) - LEAD, "volgende"),            # «y nos vemos en la próxima.»
             (f("adiós", 691.75) - LEAD, "doei")],           # «Adiós.»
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
            silent = not any(t < x["start"] < th + LEAD and any(p0 <= x["start"] < p1 for p0, p1 in keep) for x in W)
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
        if any(b0 < t <= a + 0.2 for (a0, b0), (a, b) in zip(keep, keep[1:])):
            continue                                  # up to 0.2 s after a jump cut (on a breath): it goes ON the cut
                                                      #   below, not later (formal, slide 5: 165.21 → 165.167, not 165.40)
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
    plan = {"raw": "../../.raw/m8-src/m8l5.mov", "slides": "../../.raw/render-m8l5",
            "out": "../../.raw/out/Modulo 8 - Leccion 5.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    slides_dir = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), plan["slides"]))
    for s in shots:                                   # every state must exist in the render
        if not os.path.exists(os.path.join(slides_dir, s["img"])):
            print(f"  MISSING {s['img']} in {slides_dir}", file=sys.stderr)
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
