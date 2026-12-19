#!/usr/bin/env python3
"""Edit plan of M8 L6 «Uitspraak v en w» (Margreet) from the source transcript (Scribe, word times on the source's base).
   python3 -I lecciones/M8L6/plan.py .raw/m8-src/m8l6.scribe.json > lecciones/M8L6/plan.json   (from video/clases)
Source = ../../.raw/m8-src/m8l6.mov (714.14 s, 1280×720, a real 30 fps), already lip-synced and joined: les6.1 (0–580.08
s, recorded 848×480 and upscaled, audio delayed 0.20) + les6.2 (580.08–714.14, audio delayed 0.22). So D = 0, T0 = 0;
the Scribe words are on the source's base. The audio is not gated: floor 13–22 dB (5–8 dB above 3.5 kHz), breaths
25–35 dB, so «quiet» means quiet in BOTH bands, as M7 L6 (broadband ≤ QUIET and high band ≤ HQ: a soft /s/ or /f/ tail
runs on up there; breaths count as voice, which only makes the cuts safer). Every voice end / onset, cut point, slide
change and highlight is tested that way, at the frame-grid time where lesson_video.py really cuts (energy from the
source, cached in m8l6.a16.raw next to it).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until the topic sentence ends: «En esta
lección vamos a ver un poquito sobre la pronunciación neerlandesa y te voy a enseñar cómo pronunciar correctamente la V
y la W en neerlandés.»); the card / bullet list / word / pair being read is highlighted (LEAD s before the word's real
voice onset; the plain slide when nothing specific is said); slides change in the silence 0.15–0.4 s after the real end
of the last word about the previous slide (0.25 s; 0.15 s when the silence is short), never inside a word. No exercise
slides (the deck has none) and she never says «pausa / te doy un momento».

A PRONUNCIATION lesson (as M6 L6 / M7 L6): the gaps after each example word / pair she says for the student to repeat
(the cards are «EJEMPLOS · ESCUCHA Y REPITE») are the student's time: in SLOW only gaps of over 2.2 s of REAL silence
would be shortened, to ~1.4 s (none is: they are 0.9–1.7 s and all stay whole: «Vijf, vijf. | Otro», «Vakantie. | Y»,
«Wit. | O», the pairs of slide 6…); elsewhere silences over 1.3 s (Scribe or real) → ~0.65 s (0.35 s + 0.30 s). As in
M7 L6, the gap after the LAST example of a series, into the next explanation or slide, is a transition and follows the
normal rule when it goes into the next slide («Werk. | Que es…» → slide 5, the last «worst. | entonces, un consejo
más…» → slide 7; «cinco.» is the translation, into an explanation). «Veel.» is the exception: the slide stays (only the
truco highlight changes), so it gets the student's ~1.4 s (the «Em,» after it is cut with after=1.20).
Her sound demonstrations are mis-timed by Scribe (zero-length or late tokens): «…como fff.» (token 95.38, the /f/ is
95.77–96.95, 26–34 dB broadband, 20–30 dB above 3.5 kHz), «…como así: vvv.» (token 116.38 glued to «¿Ves»; the /v/ is
114.82–115.61) and «…quedan juntos. Vvv, v, v.» (Scribe starts «Vvv,» at 350.12; the sounds are 349.35–349.85,
350.07–350.32, 350.73–350.90). The real silences around them are all < 1.3 s, so NOCUT keeps the automatic silence loop
out of them, and the Scribe start fix never moves a start past voice (no non-quiet frame between Scribe's start − 0.8 s,
not before the previous word, and the new start). Every automatic silence cut is then scanned for runs of ≥ 0.08 s that
are not quiet: only breaths are left in them (≤ 33 dB). The first «…suena como fff.» (81.15–81.95) is kept whole; only
the breath after it (82.31–82.74) is cut. Intentional repetitions kept: «Vader. … Vader.», «Vijf, vijf.», every «water,
water» she contrasts, «Wel, wel.», «Worst, worst.», «Vvv, v, v.».

THE JOIN (580.08, a camera jump): les6.1 ends «…/v/, /v/, no abro la boca. Mientras...» (its «Mientras» is cut off by
the join, 579.98–580.08) and les6.2 restarts «Mientras que si digo water, los labios se separan directamente.». Cut
579.80–582.28: from after «boca.» and its breath (to ~579.86) to 0.30 s before les6.2's «Mientras» (both ends quiet);
no kept piece spans the join.

Removed by hand (all between silences or at a one-frame dip; cut points on the energy curve, both bands printed at the
frame grid):
  · «que usas--» in «esto sí pasa algo, que usas-- que estás us-usando tu voz» (110.93–111.50, slide 3,
    self-correction; the start is the last quiet frame before «que», ~0.1 s after «algo»; the end is a 31 dB dip, 12 dB
    above 3.5 kHz).
  · «con,» in «¿Ves la diferencia entre fff y luego con, con la voz, vvv?» (119.77–120.87: 0.75 s of silence between
    the two «con»; the start is the one-frame dip after «luego», 36/8 dB, just over QUIET: reported as a join on voice,
    check by ear).
  · «Eh,» alone between «Luego vijf, significa cinco.» and «aquí también puedes ver…» (160.98–161.84) and «Em,» alone
    between «Y veel, mucho. Veel.» and «entonces intenta practicar esto…» (186.13–189.08: ~1.4 s of student time is
    left after «Veel.»).
  · «Em,» alone between «…un poquito más.» and «pero para hacer este sonido de la W,» (219.97–221.42) and «em... También
    colocas los dientes, eh, de abajo en el labio inferior, eh, y el labio se mueve brevemente.» (224.63–238.89, slide
    4): wrong (the W is the upper teeth on the lower lip, deck 04 «como»); she says the lip part again right after.
    What is left: «…te voy a explicar esto más adelante, un poquito más. | pero para hacer este sonido de la W, | Te lo
    muestro. Como, por ejemplo, en la palabra water, agua. Water.» (the deck review proposed the single cut ~220.0–239.1;
    this keeps «pero para hacer este sonido de la W,», which leads into «Te lo muestro» better than «…más adelante»).
  · «Em, | em,» (271.26–275.30): fillers alone between «…Se abre un poquito la, la boca entonces.» and «y el sonido es
    un poquito más corto…».
  · «Con la V, em, los dientes están... Con la V, los dientes están justo atrás del labio y sí tocan el labio, y con la
    W están en el labio, eh, de abajo. Em,» (282.44–309.06, the deck review's 285.4–308.4): a false start and a
    description that contradicts slides 3–4. «Em,» runs into «y» (voice to ~309.06): the cut ends on the one quiet frame
    between them, 309.067 (28/6 dB). → «…casi un poquito más como explosivo, v. | y no hay esta fricción prolongada…»
  · «como, con como,» in «y no hay esta fricción prolongada como, con como, | como con la V.» (311.33–313.91,
    self-correction; the start is the 34/7 dB frame between «prolongada» and «como»).
  · «em,» alone in «El labio se separa casi inmediatamente, em, para pasar a la siguiente vocal.» (327.10–328.63: 1.07 s
    of silence, the «em», 0.40 s of silence; clean on both sides → ~0.65 s).
  · «¿Ves aquí que hay como...» (363.60–367.17, slide 4, false start; optional in the deck review): «O werk, trabajo.
    Werk. | Que es poquito más como explosivo: w.»
  · «Sí. Eh,» (407.21–414.55, slide 5): an aside after 5.9 s of silence, before «la, la B entonces es aún más
    explosivo…».
  · «Eh, entonces...» (469.21–473.69, slide 5, false start of «Entonces, con la doble uve correcta,»).
  · «Eh, y un, y un con--» (502.40–506.03, slide 5, false start of «y un consejo para practicar con esto…»).
  · «los movimien--» in «exagerar un poquito los movimien-- los movimientos.» (519.03–519.66, self-correction).
  · «Eh,» alone between «…los movimientos.» and «lo que suele pasar mucho también…» (521.13–526.52; slide 6 comes on
    this jump).
  · The join (above).
  · «Eh, entonces, un consejo más cuando vas a practi-- eh,» (661.12–671.15, slide 7: false start of «entonces, un
    consejo más cuando vayas a practicar esto…», the deck review's ~667.5–671.3; the 6.7 s silence before it goes with
    it; slide 7 comes on this jump, in consejo).
  · «Eh,» alone between «…la posición de la boca.» and «entonces, puedes, eh, volver a repetir…» (690.30–692.93), and
    between «…con la pronunciación.» and «y, pues esta fue la lección.» (702.37–703.99: its voice runs to ~703.96, «y,»
    starts ~704.08; slide 8 comes on this jump).
  Not cut: «Con v, la boca se abre.» (351.16: by the context «con la vvv los labios quedan juntos… con [w] la boca se
  abre» she means the W; the deck review recommends keeping it unless it is heard as «v»); «bas-bastante»,
  «us-usando», «vib-vibración», «prolon-prolongado» (stutters inside one word); «que, | que dura» (138.5: «que»
  stretched, ≥ 38 dB between), «la, la B» (415.2: ≥ 37 dB / 19 dB > 3.5 kHz between), «cierres demasiado el-- los
  labios» (406.2: ≥ 38 dB before «los»), «es que la-- que suene» (448.4: the /s/ of «es» runs into «que»), «se oye un--
  una U» (464.2: no dip), «¿Escuchas la dif-- la diferencia» (605.1: the /s/ runs into «la»), «de, de los labios» (622.0:
  no dip before the first «de»), «dientes de, de arriba» (572.6: the stretched «de,» starts on the /s/ tail of «dientes»,
  29/15 dB at 572.567, so no clean start), «con, con», «en, en», «la, la» elsewhere (they run on), the other
  mid-sentence «em / eh / mmm» and the sentence-initial ones that run into their next word (35.40, 55.80, 88.46, 214.68, 391.27, 445.87, 453.69,
  457.47 (0.13 s), 467.33, 536.21, 553.31, 607.96, 678.56, 699.40: ≤ 0.13 s of silence after them). «Hoy, Emma con baile
  zes voor module acht.» is Scribe's spelling of «Hoi, en welkom bij les zes van module acht.».

Slides: every deck slide is shown while she talks about it, in order (the deck has no exercises; 8 slides). Keys:
2 obj1 (opens in it: «Entonces, después de esta lección, sabrás pronunciar correctamente estas dos letras»), obj2 («y
sabes bien la diferencia entre la V y la W.»: «letras» runs into «y», so this one change is on the /s/ tail, 38/21 dB;
the visual change only) · 3 plain for «Empecemos con la V neerlandesa.» (the title), regel («Eh, en neerlandés, esta
letra se parece bastante a la F…»), vis («Por ejemplo, en la palabra vis, pez.»), regel («Y para producir ese sonido,
… los dientes de arriba tocan un poco el labio de abajo…»), fv («Y luego puedes empezar, em, con hacer una F, así. …
suena como fff.»), truco («Y si pones la mano en la garganta … ¿Ves la diferencia entre fff y luego con, con la voz,
vvv?»), regel («Todavía entonces colocas los dientes de arriba … esta vibración sigue por un momento.»), vader, vijf,
vakantie, veel, truco («entonces intenta practicar esto … poniendo la mano en la garganta…») · 4 plain for «Seguimos con
la W.» (the title), regel («Este sonido no existe como tal en, en castellano, … no es lo mismo que la W inglesa…»),
water («Te lo muestro. Como, por ejemplo, en la palabra water…»), como («Aquí, ¿qué pasa entonces? Es que el labio …
casi un poquito más como explosivo, v.»), corta («y no hay esta fricción prolongada como con la V. … El labio se separa
casi inmediatamente…»), wonen, wit, werk · 5 intro (opens in it: «Algunos errores comunes que suelen cometer los
hispanohablantes,»), b («eh, son, primero, que, por ejemplo, la doble uve suena demasiado como una B. …»), en («Eh, lo
que puede pasar también es que … suene demasiado como una doble uve inglesa. … relajo un poco más la boca, water?»),
consejo («y un consejo para practicar con esto es exagerar…») · 6 v (opens in it: «lo que suele pasar mucho también es
que la doble uve suena más como una V… Se abren directamente.»), plain for «Aquí tengo algunos ejemplos más. Puedes
comparar estas palabras.» (the COMPARA label has no key), veer («Por ejemplo, si digo veer o weer. ¿Escuchas la
diferencia aquí?»), imita («Eh, y puedes intentar, eh, imitar ese sonido. Intenta primero decir veer con la vibración,
… Separa los labios directamente, hay menos vibración.»), vel, vorst · 7 consejo (opens in it: «entonces, un consejo más
cuando vayas a practicar esto, eh, fíjate en la posición de la boca…»), repite («entonces, puedes, eh, volver a repetir
las palabras que he usado en esta lección. Eh, puedes practicar con la pronunciación.») · 8 plain for «y, pues esta fue
la lección.», gustado («Espero que te haya ayudado y que te haya gustado»), volgende («y nos vemos en la próxima.»),
doei («Chao.»).
Highlights / slide changes never fall inside a word nor on voice: a highlight still on voice moves to the middle of the
next silence; a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to 0.2 s before a cut
waits for the next piece. A slide starts directly in its first highlight state when that highlight would come < 0.1 s
after it, or < 0.5 s after it with no word in between (no plain flash: 2 obj1, 5 intro, 6 v, 7 consejo).
End: «Chao.» voice ends ~712.36; she smiles, then reaches for the camera (~713.3): the video ends at 712.60."""
import json, os, re, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfiltfilt

D = 0.0                     # the source is already lip-synced (les6.1 audio delayed 0.20, les6.2 0.22)
T0 = -D                     # source AUDIO time at the source's t = 0
JOIN = 580.08               # les6.1 | les6.2 (a camera jump; les6.1's last 0.1 s is the start of «Mientras...»)
START, END = 1.72, 712.60   # «Hoi» voice from 2.02 (floor before); «Chao.» voice ends ~712.36, then she smiles and
                            #   reaches for the camera from ~713.3 (the source ends 714.14)
LEAD = 0.3
QUIET = 36                  # broadband dB (not gated: floor 13–22, breaths 25–35)
HQ = 14                     # dB above 3.5 kHz (floor 5–8; a soft /s/ tail and breaths 10–35)
RAW = "m8l6.mov"
# the student's time (pronunciation): the example words / pairs she says for the student to repeat. In SLOW only gaps
# of over 2.2 s of REAL silence are shortened, to ~1.4 s (0.80 s after the voice + 0.60 s before the next word).
SLOW = [(44.8, 46.6),       # slide 3: «vis, pez.»
        (146.9, 184.7),     # slide 3: vader … «Y veel, mucho.» (not the gap after the last «Veel.»)
        (242.0, 245.0),     # slide 4: «water, agua. Water.»
        (334.6, 337.5),     # slide 4: «wonen, vivir. Wonen.»
        (356.7, 359.2),     # slide 4: «wit, blanco. Wit.»
        (601.9, 660.0)]     # slide 6: the pairs veer/weer, vel/wel, vorst/worst (not the gap after the last «worst.»)
# her sound demonstrations, which Scribe mis-times (zero-length or late tokens): no automatic silence cut in them (the
# real silences around them are all < 1.3 s)
NOCUT = [(95.0, 98.3),      # «…como fff.»: Scribe's «fff.» is a 0 s token at 95.38; the /f/ is 95.77–96.95 (26–34 dB,
                            #   20–30 dB above 3.5 kHz), breath 97.52–97.77, «Luego» 98.17
         (113.8, 116.5),    # «…como así: vvv.»: Scribe's «vvv.» is at 116.38, glued to «¿Ves»; the /v/ is 114.82–115.61
                            #   (51–63 dB)
         (348.5, 351.2)]    # «…quedan juntos. Vvv, v, v.»: «Vvv» 349.35–349.85, «v» 350.07–350.32, «v» 350.73–350.90


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the source's voice in 20 ms windows: broadband and above 3.5 kHz (the /s/ tails)"""
    cache = os.path.join(os.path.dirname(raw), "m8l6.a16.raw")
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
    """source time where lesson_video.py really cuts: it rounds the SOURCE time (t - T0) to the 30 fps grid"""
    return round((t - T0) * 30) / 30 + T0


def main():
    W = load(sys.argv[1])
    db, hb = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), RAW))
    quiet = lambda t: db(t) <= QUIET and hb(t) <= HQ
    quiet3 = lambda t, d: all(quiet(t + d * i * 0.01) for i in range(3))
    lvl = lambda t: f"{db(t):.0f}/{hb(t):.0f} dB"

    for i, x in enumerate(W):   # a word Scribe starts in silence (> 0.4 s before its voice, after ≥ 0.25 s of silence)
        if x["end"] - x["start"] <= 0.6:          # starts at the voice onset
            continue
        t = x["end"] - 0.02
        while not quiet(t - 0.01) and t > x["start"]:
            t -= 0.01
        # …and never past voice: no non-quiet frame between Scribe's start − 0.8 s (not before the previous word) and the
        # new start («Vvv,» 350.12: her «Vvv» 349.35–349.85 and «v» 350.07–350.32 come before a quiet 350.33–350.70)
        g0 = max(x["start"] - 0.8, W[i - 1]["end"] + 0.05 if i else 0.0)
        past = [u / 100 for u in range(int(g0 * 100), int((t - 0.05) * 100)) if not quiet(u / 100)]
        if past and t - x["start"] > 0.4 and all(db(t - 0.02 - i * 0.01) <= QUIET for i in range(25)):
            print(f"  start of «{x['text']}» {x['start']:.2f} kept (voice at {past[0]:.2f}–{past[-1]:.2f} before {t:.2f})",
                  file=sys.stderr)
            continue
        if t - x["start"] > 0.4 and all(db(t - 0.02 - i * 0.01) <= QUIET for i in range(25)):
            print(f"  start of «{x['text']}» {x['start']:.2f} → {t - 0.05:.2f} (voice from {t:.2f})", file=sys.stderr)
            x["start"] = round(t - 0.05, 2)

    def find(tok, t):
        for x in W:
            if abs(x["start"] - t) <= 0.06 and x["n"] == tok:
                return x
        sys.exit(f"not found: {tok} at {t}")

    def nb(x, k):
        i = W.index(x) + k
        return W[i] if 0 <= i < len(W) else None

    def voice_end(x):
        """the real end of word x (both bands; Scribe ends can be early, a final /s/ runs on above 3.5 kHz)"""
        nxt = nb(x, 1)
        lim = nxt["start"] if nxt else x["end"] + 1.0
        ve = x["end"]
        while quiet(ve) and quiet(ve - 0.01) and ve > max(x["start"], x["end"] - 0.3):
            ve -= 0.01
        while ve < lim - 0.1 and not quiet3(ve, 1):
            ve += 0.01
        while True:                    # a dip under 0.08 s (a stop closure) is not the end of the word
            q = next((ve + i * 0.01 for i in range(1, 9) if not quiet(ve + i * 0.01)), None)
            if q is None or q >= lim - 0.1:
                return ve
            ve = q
            while ve < lim - 0.1 and not quiet3(ve, 1):
                ve += 0.01

    def voice_start(x):
        """the real onset of word x (both bands: an /s/ onset is quiet broadband)"""
        prv = nb(x, -1)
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

    def f(tok, t):
        """highlight: LEAD s before the real voice onset of the word"""
        x = find(tok, t)
        return max(voice_start(x), x["start"] - 0.25) - LEAD

    def change(tok, t):
        """slide change ~0.25 s after the real end of the last word about the previous slide; in a short silence back
        to 0.15 s after it, so the new slide still comes ≥ 0.3 s before the next word (never < 0.1 s before)"""
        x = find(tok, t)
        n = nb(x, 1)
        ve, vs = voice_end(x), voice_start(n)
        return round(max(ve + 0.12, min(max(ve + 0.15, min(ve + 0.25, vs - 0.3)), vs - 0.1)), 2)

    def snap(t, lo, hi):
        """t itself when its frame is quiet (both bands); else the quiet frame of the 30 fps grid in [lo, hi] nearest
        t; else (no silence) the quietest frame there (a dip)"""
        if quiet(grid(t)):
            return round(t, 3)
        fr = [k / 30 for k in range(int(np.ceil(lo * 30)), int(np.floor(hi * 30)) + 1)]
        q = [v for v in fr if quiet(v)]
        if q:
            return round(min(q, key=lambda v: abs(v - t)), 3)
        if fr:
            v = min(fr, key=lambda v: db(v) + hb(v))
            print(f"  no quiet frame in {lo:.2f}–{hi:.2f}: dip {v:.3f} ({lvl(v)})", file=sys.stderr)
            return round(v, 3)
        return round(t, 3)

    def mcut(k1, r1, r2, k2, after=0.35, before=0.30):
        """cut the words r1 … r2 between the kept words k1 (before) and k2 (after): `after` s after the voice of k1 (never
        closer than 0.05 s to r1) … `before` s before the voice of k2 (never closer than 0.05 s to r2); both ends on a
        frame quiet in both bands (snap)"""
        e1, s1, e2, s2 = voice_end(k1), voice_start(r1), voice_end(r2), voice_start(k2)
        a = min(e1 + after, s1 - 0.05)
        b = max(s2 - before, e2 + 0.05)
        return snap(a, e1 + 0.03, s1 - 0.02), snap(b, e2 + 0.02, s2 - 0.03)

    w = find
    # ---- manual cuts (source time) ----
    manual = [
        mcut(w("más", 218.80), w("em", 220.14), w("em", 220.14), w("pero", 221.74)),
        #   «Em,» alone between «…un poquito más.» and «pero para hacer este sonido de la W,» (slide 4)
        mcut(w("w", 223.88), w("em", 225.08), w("brevemente", 237.70), w("te", 239.20)),
        #   «em... También colocas los dientes, eh, de abajo en el labio inferior, eh, y el labio se mueve brevemente.»
        #   (slide 4): wrong, the W is the upper teeth on the lower lip (deck review, deck 04 «como»); she shows and
        #   explains it right after («el labio, em, se mueve brevemente…»): «pero para hacer este sonido de la W, | Te
        #   lo muestro. Como, por ejemplo, en la palabra water…»
        mcut(w("entonces", 269.82), w("em", 271.64), w("em", 274.46), w("y", 275.64)),
        #   «Em, | em,» alone between «Se abre un poquito la, la boca entonces.» and «y el sonido es un poquito más corto…»
        (mcut(w("v", 281.90), w("con", 285.60), w("abajo", 306.72), w("y", 309.12))[0],
         snap(309.06, 309.00, 309.09)),
        #   «Con la V, em, los dientes están... Con la V, los dientes están justo atrás del labio y sí tocan el labio, y
        #   con la W están en el labio, eh, de abajo. Em,» (slide 4: a false start and a contradictory description,
        #   deck review 285.4–308.4). «Em,» runs into «y» (voice to ~309.06): the cut ends on the one quiet frame
        #   between them, 309.067
        (311.333, mcut(w("prolongada", 310.68), w("como", 311.38), w("como", 312.26), w("como", 314.24))[1]),
        #   «como, con como,» in «y no hay esta fricción prolongada como, con como, | como con la V.» (self-correction)
        mcut(w("werk", 362.86), w("ves", 363.88), w("como", 365.24), w("que", 367.47)),
        #   «¿Ves aquí que hay como...» (false start, slide 4)
        mcut(w("labios", 406.43), w("sí", 412.77), w("eh", 413.71), w("la", 414.99)),
        #   «Sí. Eh,» (slide 5): an aside after 5.9 s of silence, before «la, la B entonces es aún más explosivo…»
        mcut(w("ahí", 468.59), w("eh", 470.03), w("entonces", 470.43), w("entonces", 474.39)),
        #   «Eh, entonces...» (slide 5, false start of «Entonces, con la doble uve correcta,»)
        mcut(w("water", 501.69), w("eh", 503.99), w("con--", 504.85), w("y", 506.37)),
        #   «Eh, y un, y un con--» (slide 5, false start of «y un consejo para practicar con esto…»)
        (519.033, mcut(w("poquito", 518.43), w("los", 519.11), w("movimien--", 519.25), w("los", 519.89))[1]),
        #   «los movimien--» in «exagerar un poquito los movimien-- los movimientos.» (self-correction)
        mcut(w("movimientos", 520.07), w("eh", 524.75), w("eh", 524.75), w("lo", 526.93)),
        #   «Eh,» alone between «…los movimientos.» and «lo que suele pasar mucho también…» (slide 5 → 6)
        (110.933, 111.500),
        #   «que usas--» in «esto sí pasa algo, que usas-- que estás us-usando tu voz» (self-correction, slide 3):
        #   from the last quiet frame before «que» (26/11 dB; «algo» ends ~110.83) to the dip before the second «que»
        (119.767, 120.867),
        #   «con,» in «¿Ves la diferencia entre fff y luego con, con la voz, vvv?» (repetition, 0.75 s of silence between
        #   the two «con»): from the one-frame dip after «luego» (36/8 dB) to the last quiet frame before the second
        #   «con» (33/11 dB) → «y luego | con la voz, vvv?» (check by ear)
        (448.333, 449.867),
        #   «la... que» in «lo que puede pasar también es que la... que suene demasiado como una doble uve inglesa» (false
        #   start, render QA): from the 27 dB dip between «es» and «que» to the 16 dB frame before the second «que» →
        #   «…también es | que suene demasiado…»
        mcut(w("inmediatamente", 325.82), w("em", 327.82), w("em", 327.82), w("para", 328.92)),
        #   «em,» alone in «El labio se separa casi inmediatamente, em, para pasar a la siguiente vocal.» (1.07 s of
        #   silence, «em», 0.40 s of silence: clean on both sides) → ~0.65 s
        mcut(w("veel", 184.64), w("em", 188.36), w("em", 188.36), w("entonces", 189.28), after=1.20),
        #   «Em,» alone between «Y veel, mucho. Veel.» and «entonces intenta practicar esto…» (slide 3). «Veel.» is a
        #   word for the student to repeat and the slide stays: ~1.4 s of student time (1.20 s after it + the ~0.2 s
        #   before «entonces»; the «Em» runs to ~189.03, so the tail cannot carry more)
        mcut(w("cinco", 160.22), w("eh", 161.52), w("eh", 161.52), w("aquí", 162.20)),
        #   «Eh,» alone between «Luego vijf, significa cinco.» and «aquí también puedes ver la diferencia…»
        mcut(w("boca", 578.97), w("mientras", 579.99), w("mientras", 579.99), w("mientras", 582.60)),
        #   THE JOIN (580.08): les6.1 ends «…no abro la boca. Mientras...» (its «Mientras» is cut off by the join), les6.2
        #   restarts «Mientras que si digo water,»: from after «boca.» (and its breath, to ~579.86) to 0.30 s before
        #   les6.2's «Mientras»; no kept piece spans the join
        mcut(w("worst", 660.36), w("eh", 667.50), w("eh", 670.40), w("entonces", 671.32)),
        #   «Eh, entonces, un consejo más cuando vas a practi-- eh,» (slide 7, false start of «entonces, un consejo más
        #   cuando vayas a practicar esto…»)
        mcut(w("boca", 689.74), w("eh", 691.34), w("eh", 691.34), w("entonces", 693.26)),
        #   «Eh,» alone between «…la posición de la boca.» and «entonces, puedes, eh, volver a repetir las palabras…»
        mcut(w("pronunciación", 701.30), w("eh", 703.04), w("eh", 703.04), w("y", 704.16), before=0.10),
        #   «Eh,» alone between «…con la pronunciación.» and «y, pues esta fue la lección.» (its voice runs to ~703.96;
        #   «y,» from ~704.08: the cut ends in the 0.1 s between them)
    ]
    for a, b in manual:           # where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {lvl(grid(a))} at {grid(a):.3f} / {lvl(grid(b))} at {grid(b):.3f}",
              file=sys.stderr)
        if not (quiet(grid(a)) and quiet(grid(b))):
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)

    auto = []
    for a, b in zip(W, W[1:]):
        if any(a["end"] < m1 and b["start"] > m0 for m0, m1 in manual):
            continue                                   # the silence around a manual cut is set by that cut
        if any(a["end"] < n1 and b["start"] > n0 for n0, n1 in NOCUT):
            continue                                   # a demonstration Scribe mis-timed (NOCUT)
        g = b["start"] - a["end"]
        ve, vs = voice_end(a), voice_start(b)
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
        s1, e1 = snap(s0, ve + 0.05, vs - 0.35), snap(e0, ve + 0.35, vs - 0.05)
        if (s1, e1) != (round(s0, 3), round(e0, 3)):
            print(f"  silence cut {s0:.2f}–{e0:.2f} ({lvl(grid(s0))} / {lvl(grid(e0))}) → {s1:.3f}–{e1:.3f} "
                  f"({lvl(grid(s1))} / {lvl(grid(e1))})", file=sys.stderr)
        if e1 - s1 > 0.3:
            cuts.append((s1, e1))
            auto.append((s1, e1))
    for a, b in auto:                                  # an automatic silence cut must not hold voice: report every run
        run = []                                       # of ≥ 0.08 s that is not quiet in both bands (breaths included)
        for u in range(int(np.ceil(a * 100)), int(b * 100) + 1):
            if not quiet(u / 100):
                run.append(u / 100)
                continue
            if len(run) >= 8:
                mx = max(db(v) for v in run)
                print(f"  {'VOICE' if mx > 40 else 'breath'} in silence cut {a:.2f}–{b:.2f}: {run[0]:.2f}–{run[-1]:.2f}"
                      f" (max {mx:.0f}/{max(hb(v) for v in run):.0f} dB)", file=sys.stderr)
            run = []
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
    for (x0, x1), (y0, y1) in zip(keep, keep[1:]):   # report joins that land on voice (at the frame-grid times)
        if not (quiet(grid(x1)) and quiet(grid(y0))):
            tag = "loud join" if max(db(grid(x1)), db(grid(y0))) > 50 else "join on voice"
            print(f"  {tag}: piece ends {grid(x1):.3f} ({lvl(grid(x1))}), next starts {grid(y0):.3f} "
                  f"({lvl(grid(y0))})", file=sys.stderr)

    # ---- slides (source time of the change) ----
    S = {
        2: change("neerlandés", 17.92),          # «…la V y la W en neerlandés.» → «Entonces, después de esta lección…»
        3: change("w", 29.76),                   # «…la diferencia entre la V y la W.» → «Empecemos con la V neerlandesa.»
        4: change("correctamente", 199.00),      # «…estás haciendo una V correctamente.» → «Seguimos con la W.»
        5: change("ð", 369.65),                  # «Que es poquito más como explosivo: w.» → «Algunos errores comunes…»
        6: change("movimientos", 520.07),        # «…los movimientos.» → «lo que suele pasar mucho también…» (the
                                                 #   «Eh,» between them is cut: on the jump)
        7: change("worst", 660.36),              # «…como worst, worst.» → «entonces, un consejo más cuando vayas a
                                                 #   practicar esto…» (on the jump of the false start)
        8: change("pronunciación", 701.30),      # «Eh, puedes practicar con la pronunciación.» → «y, pues esta fue la
                                                 #   lección.» (on the jump of «Eh,»)
    }
    HL = {
        2: [(f("entonces", 20.06), "obj1"),      # «Entonces, después de esta lección, sabrás pronunciar correctamente
                                                 #   estas dos letras»
            (f("y", 25.56), "obj2")],            # «y sabes bien la diferencia entre la V y la W.»
        3: [(34.933, "regel"),                   # (before: «Empecemos con la V neerlandesa.», plain: the title) «Eh, en
                                                 #   neerlandés, esta letra se parece bastante a la F, … fuerte.»
                                                 #   (34.933, 25/10 dB: LEAD ~0.37 s before the breath at 35.30; at
                                                 #   34.97 the high band is just over HQ)
            (f("por", 43.40), "vis"),            # «Por ejemplo, en la palabra vis, pez.»
            (f("y", 47.40), "regel"),            # «Y para producir ese sonido, em, los dientes de arriba tocan un poco
                                                 #   el labio de abajo. Eh, así, entonces, vis. Se coloca los dientes…»
            (f("y", 63.08), "fv"),               # «Y luego puedes empezar, em, con hacer una F, así. … suena como fff.»
            (f("y", 82.96), "truco"),            # «Y si pones la mano en la garganta, … no usas la voz … Luego, para
                                                 #   producir la V, aquí sí se añade la voz… ¿Ves la diferencia entre fff
                                                 #   y luego con, con la voz, vvv?»
            (f("todavía", 123.46), "regel"),     # «Todavía entonces colocas los dientes de arriba en el labio de abajo …
                                                 #   esta vibración sigue por un momento.»
            (f("algunos", 144.96), "vader"),     # «Algunos ejemplos más: vader, eh, significa padre. Vader. … Vader.»
            (f("luego", 157.70), "vijf"),        # «Luego vijf, significa cinco. | aquí también puedes ver la diferencia
                                                 #   entre la V y la, la F. … Vijf, vijf.»
            (f("otro", 176.62), "vakantie"),     # «Otro ejemplo: vakantie, vacaciones. Vakantie.»
            (f("y", 182.38), "veel"),            # «Y veel, mucho. Veel.»
            (f("entonces", 189.28), "truco")],   # «entonces intenta practicar esto un poquito, em, poniendo la mano en la
                                                 #   garganta, em, y si notas esa vibración, estás haciendo una V…»
        4: [(f("este", 205.38), "regel"),        # (before: «Seguimos con la W.», plain: the title) «Este sonido no existe
                                                 #   como tal en, en castellano, em, y ojo que no es lo mismo que la W
                                                 #   inglesa. … | pero para hacer este sonido de la W,»
            (f("te", 239.20), "water"),          # «Te lo muestro. Como, por ejemplo, en la palabra water, agua. Water.»
            (f("aquí", 245.78), "como"),         # «Aquí, ¿qué pasa entonces? Es que el labio, em, se mueve brevemente …
                                                 #   Se abre un poquito la, la boca entonces. | y el sonido es un poquito
                                                 #   más, eh, corto, eh, casi un poquito más como explosivo, v.»
            (f("y", 309.12), "corta"),           # «y no hay esta fricción prolongada | como con la V. Vvv es un sonido
                                                 #   prolongado. Eso no pasa con la, la W. El labio se separa casi
                                                 #   inmediatamente, em, para pasar a la siguiente vocal. Entonces, v.»
            (f("te", 332.38), "wonen"),          # «Te doy algunos ejemplos más, como en wonen, vivir. Wonen. Y ves … Con
                                                 #   v, la boca se abre.»
            (f("otro", 355.92), "wit"),          # «Otro ejemplo, wit, blanco. Wit.»
            (f("o", 360.54), "werk")],           # «O werk, trabajo. Werk. | Que es poquito más como explosivo: w.»
        5: [(f("algunos", 375.13), "intro"),     # «Algunos errores comunes que suelen cometer los hispanohablantes,»
            (f("eh", 380.49), "b"),              # «eh, son, primero, que, por ejemplo, la doble uve suena demasiado como una B.
                                                 #   … la, la B entonces es aún más explosivo… puedes ver mis dientes…»
            (f("eh", 445.87), "en"),             # «Eh, lo que puede pasar también es que la-- que suene demasiado como
                                                 #   una doble uve inglesa. … relajo un poco más la boca, water?»
            (f("y", 506.37), "consejo")],        # «y un consejo para practicar con esto es exagerar un poquito esos
                                                 #   movimientos. Practicar en frente del espejo…»
        6: [(f("lo", 526.93), "v"),              # «lo que suele pasar mucho también es que la doble uve suena más como
                                                 #   una V … no abro la boca. | Mientras que si digo water, … Se abren
                                                 #   directamente.»
            (f("aquí", 596.08), None),           # «Aquí tengo algunos ejemplos más. Puedes comparar estas palabras.»
                                                 #   (plain: the COMPARA label has no key)
            (f("por", 600.24), "veer"),          # «Por ejemplo, si digo veer o weer. ¿Escuchas la dif-- la diferencia
                                                 #   aquí?»
            (f("eh", 607.96), "imita"),          # «Eh, y puedes intentar, eh, imitar ese sonido. Intenta primero decir
                                                 #   veer con la vibración, con la boca más cerrada … Veer. Y luego weer.
                                                 #   Separa los labios directamente, hay menos vibración.»
            (f("otro", 632.64), "vel"),          # «Otro ejemplo: vel, wel y vel, wel. Aquí ves muy bien que abro la
                                                 #   boca. Wel, wel.»
            (f("y", 644.20), "vorst")],          # «Y el último ejemplo: vorst o worst. … si digo la doble uve como
                                                 #   worst, worst.»
        7: [(f("entonces", 671.32), "consejo"),  # «entonces, un consejo más cuando vayas a practicar esto, eh, fíjate en
                                                 #   la posición de la boca. … la, la posición de la boca.»
            (f("entonces", 693.26), "repite")],  # «entonces, puedes, eh, volver a repetir las palabras que he usado en
                                                 #   esta lección. Eh, puedes practicar con la pronunciación.»
        8: [(f("espero", 706.44), "gustado"),    # (before: «y, pues esta fue la lección.», plain) «Espero que te haya
                                                 #   ayudado y que te haya gustado»
            (f("y", 709.88), "volgende"),        # «y nos vemos en la próxima.»
            (f("chao", 711.94), "doei")],        # «Chao.»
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
            silent = not any(t < x["start"] < th + LEAD and any(p0 <= x["start"] < p1 for p0, p1 in keep) for x in W)
            if dt < 0.1 or (silent and dt < 0.5):
                shots.append({"t": t, "img": f"slide-{k:02d}--{hl[0][1]}.png", "layout": "slot"})
                print(f"  slide {k} opens in {hl[0][1]} (dt {dt:.2f} s{', silent' if silent else ''})", file=sys.stderr)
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
    plan = {"raw": "../../.raw/m8-src/m8l6.mov", "slides": "../../.raw/render-m8l6",
            "out": "../../.raw/out/Modulo 8 - Leccion 6.mp4",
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
