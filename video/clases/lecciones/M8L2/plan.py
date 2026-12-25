#!/usr/bin/env python3
"""Edit plan of M8 L2 «Verplaatsing» (Margreet) from the source transcript (Scribe, word times on the source's base).
   python3 -I lecciones/M8L2/plan.py .raw/m8-src/m8l2.scribe.json > lecciones/M8L2/plan.json   (from video/clases)
Source = ../../.raw/m8-src/m8l2.mov (956.07 s, 1280×720, a real 30 fps), already lip-synced and joined: les2.1 (0–666.53 s,
audio delayed 0.40) + les2.2 (666.53–956.07, audio delayed 0.37). So D = 0, T0 = 0. The audio is gated: every pause is
digital silence (0 dB) and the gate tails stay < 30 dB, so QUIET = 30 (not the 42 of the M7 rooms).
TRANSCRIPT OFFSET IN les2.2: the Scribe times after the join are LATE by 0.70 s against the source's audio (onsets after
≥ 1 s of silence: 0.65–0.77 s late, median 0.70, 19 onsets; in les2.1 they are on time, median +0.02). The lip check
(tools/bilabial_sync.py over 680–950 s) gives +0.07 s with the transcript moved back 0.70 s, like les2.1 (+0.03 s):
the source's sound and picture agree, only the transcript is off. load() moves every word after the join back
SCRIBE22 = 0.70 s and main() prints the median offset it still measures (≈ 0). All les2.2 times below are on the audio
(= Scribe − 0.70), so the deck review's cut times for les2.2 (taken from the raw transcript) are 0.70 s later than here.
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until the topic sentence ends: «…la palabra
para movimiento es verplaatsing.»); the card / row / objective being read is highlighted (LEAD s before the word; the
plain slide when nothing specific is said, i.e. title and subtitle); slides change in the silence 0.15–0.4 s after the
last word about the previous slide (0.25 s; 0.15 s when the silence is short), measured after the real end of the sound
(voice end on the energy curve, then any final /s/ still running above 3.5 kHz: HISS), except the answer slides
(Nakijken, 10 and 15), which arrive ~0.35 s before «Y vamos a ver las respuestas.» / «Y luego, eh, tienes aquí las
respuestas.», so the task and its pause show the exercise without answers. A change that falls in the last 0.2 s kept
before a jump cut waits for the cut (the new slide comes with the jump, ~0.3 s before she speaks); where she speaks
less than 0.3 s after the jump (5, 6, 7), the cut keeps 0.55 s after the last word so the slide comes 0.25 s after it,
before the jump.
Silences over 1.3 s → ~0.65 s of real silence (voice end / start on the energy curve; the cut leaves 0.35 s after the
voice + 0.30 s before the next word), checked at the frame-grid time where lesson_video.py really cuts. No DRILL: she
never asks the student to repeat (the conjugations and examples are read once, with the translation).
The student's time: «Puedes pausar el vídeo un momento para hacer el ejercicio.» (slide 9) is followed by 1.4 s of
silence + «Y» (574.70–577.05) and «…puedes pausar el vídeo un momento y haz el ejercicio.» (slide 14) by 2.8 s
(877.92–880.70): both ≤ 3.8 s, kept whole.

THE JOIN (666.53, a camera jump): les2.1 ends with «Hoe es cómo, daarheen, ahí. ¿Cómo vas ahí?» (voice to ~659.45) and
16 s of silence; les2.2 restarts with «Y en la última lección has aprend-- | y en la última lección has aprendido…»
(audio 674.57–676.55 | 676.95…). One cut from 0.35 s after «ahí?» to the 0.2 s pause after «aprend--» (676.75–676.93,
0–5 dB): no kept piece spans 666.53, and slide 12 comes on that jump, 0.29 s before «y en la última lección».

Removed by hand (all between silences or at a dip, cut points on the energy curve, dB printed at the frame grid):
  · «ehm,» (33.62–34.55, slide 2) between «…a dónde vas,» and «y después de esta lección…».
  · «en ir y bicicleta, eh,» (136.15–139.10, slide 4): the slip «conducir en ir y bicicleta» → «conducir | y ir | en
    bicicleta» (the 1.7 s before «en bicicleta» goes to ~0.65 s). The end is the frame in the 12–36 dB dip between «eh»
    and «y» (139.167); the review's 139.2 is on the «y» (46 dB).
  · «eh,» (172.34–172.52) in «Y para las formas plurales, eh, queda igual.» and «ehm,» (217.03–217.50) in «Y las formas
    plurales, ehm, el verbo queda así…»: alone between short silences.
  · «Y para fietsen, para la forma de ik, se quita la -en. Ik fiets. Okey, sigo aquí otra vez con fietsen. Entonces,
    ehm, a ver.» (177.80–196.50): the first take of fietsen; she restarts «Y para fietsen, eh, ir en bicicleta…».
  · «Y fíjate que cuando el verbo--» (224.75–228.1): false start of «y fíjate que cuando el jij está después del verbo…».
  · «Seguimos con los verbos irregulares.» (265.75–268.20): wrong (lopen, reizen, vertrekken and gaan follow the regular
    endings; the deck says «cambios de ortografía»). The jump lands in the 0.1 s dip before «Primero lopen…».
  · «Eh,» (285.98–286.30, slide 5) alone between «…se agrega una -o.» and «entonces, la forma de ik es loop…».
  · «y luego, eh, termina en una -zete--» (321.57–324.15): false start of «y luego termina en una -z.».
  · «Seguimos con los verbos,» (364.00–365.92): repeated at once as «seguimos con los verbos vertrekken, salir, y gaan».
  · «Cuando se quita la E-N y al final quedan dos consonantes, se quita una.» (382.30–389.50): a false rule (only two
    equal consonants lose one: the r-vertrek card).
  · «y termi--» (393.90–394.45): false start of «y termina en una sola K.» The end is the frame in the 4–16 dB dip.
  · «Y para gaan, termina en--» (411.30–413.60): false start of «y para gaan, termina en A-N.».
  · «Si,» (454.20–454.70): false start of «si quieres hablar en holandés de "¿A dónde vas?"…».
  · «eh, esos verbos de movimiento,» (495.95–497.65): she says it twice («esos verbos de movimientos, eh, esos verbos de
    movimiento»); only the first is clean to keep (the «eh» runs into the second «esos»).
  · «Entonces, recuerda, si quieres hablar de, de dónde vienes, puedes usar van. Ah, no, al revés tenía más sentido.»
    (538.94–547.4): she starts the recap the other way round and restarts it with naar first.
  · «Waar ga je naartoe? Mmm, no, ese ya no. Entonces, hij vertrekt van kantoor.» (596.80–608.2, slide 10): she reads
    the next slide's question as item 7, takes it back and repeats item 6.
  · «Entonces, ¿a dónde? Enton-entonces, ¿a dónde? Se puede traducir como... Entonces, ¿a dónde? Se puede traducir como
    naartoe. Waar ga je naartoe? Se dice como naartoe. ¿A dónde vas? Waar ga je naartoe?» (624.50–646.5, slide 11): the
    tangled naartoe passage («a dónde» = naartoe is imprecise; the uitleg card writes «waar … naartoe = adónde»).
  · The join (above).
  · «Y si quieres--» (742.70–743.70): false start of «y para el verbo tomar…».
  · «Eh, si--» (774.45–776.00, slide 13): filler + false start of «o si quieres contar, por ejemplo, una pequeña
    historia…». The end is the frame in the 17–26 dB dip before «o» (776.000).
  · «Eh, puedes decir--» (786.40–787.80): false start of «primero en neerlandés es eerst».
  · «Finalmente llego a Gentes.» (827.40–829.70): a wrong gloss (Gent is Gante; the i4 row writes «Por último llego a
    Gante.»). The cut starts in the 0.2 s pause after «Gent» (827.20–827.35).
  · «eh,» (834.64–835.30) in «Y las palabras daarna o dan, eh, significan…» and «Eh,» (843.22–843.96) between «…después
    de eso.» and «y dan es más lenguaje cotidiano».
  · «Y para terminar, tengo un ejercicio para hablar. Eh,» (857.94–861.40): she restarts it as «y para terminar, tengo
    un ejercicio para practicar con esto».
  · «Mijn ouders rijden met de--» (902.95–904.65, slide 15): false start of item 5.
  · «Esta fue la lección. Espero que te haya ayudado otra vez. Mmm.» (930.05–937.7): the first goodbye; she starts again
    «Esta fue la lección. Espero que te haya ayudado. No olvides practicar…».
  Not cut (not clean: no silence to cut in): «que se conjuga de-- según las reglas regulares» (60.86–61.15, «de» runs on
  from «conjuga»), «la f-- la forma de ik es loop» (288.20–288.50, ≥ 28 dB on both sides), «Eh, empezamos con rijden»,
  «Ehm, lo único es que, eh, se agrega una -o», «muchas veces, eh, puedes», «pero también, eh, conjugar», «Y luego, eh,
  tienes aquí» (each «eh» runs into its next word). «ik rijdt» (159.4: she says «rijd», Scribe spells it like jij's
  form). «O en neerlandés, la palabra para movimiento es verplaatsing.» stays: it is the topic sentence that names the
  cover's title (the review calls it an optional nit; verplaatsing is closer to «desplazamiento» than to «movimiento»).
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next silence
(and off the tail of a final /s/); a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to
0.2 s before a cut waits for the next piece. A slide starts directly in its first highlight state when that highlight
would come < 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash). The tail check (> 3.5 kHz)
covers a final /t/ burst too («Komt.» → the tab at 101.28, not 101.20). Three highlights are set by hand after the
automatic moves (obj2 before the «ehm» cut, the slide 4 tab and n1 off the end of the previous word; see main()).
Cut points that land in a breath, a click or the gate tail of a removed word (> 6 dB, though < QUIET) move to the
nearest frame of real silence (≤ 3 dB) before the next voice (settle()): 169.43, 217.67, 324.40, 366.07, 454.87,
495.60, 516.23, 676.73, 785.80, 835.53, 843.13. The two dip cuts (139.167, 776.000) have no such frame and stay.
Deck keys used: 2 obj1 («En esta lección vas a aprender a hablar de a dónde vas,»), obj2 («y después de esta lección
sabes explicar cómo vas a un lugar…»), obj3 («y puedes hablar de viajes, itinerarios y medios de transporte.») ·
3 plain for «Empezamos con algunos verbos de movimiento… según las reglas regulares.» (title + subtitle), tab («Entonces,
primero el verbo komen, que significa venir…»), regel («La conjugación es para verbos regulares va así: … kom más una
-t. Komt.»), tab («Jij komt, u komt, hij/zij komt.»), regel («Y para las formas plurales … queda en infinitivo.
Entonces, no cambia.»), tab («Wij komen, jullie komen y zij komen.»), vb1 («Y como ejemplo, ik kom naar huis…») ·
4 plain for «Esos verbos también son verbos regulares, rijden y fietsen… sigue estas reglas regulares.» (title,
subtitle, the RIJDEN note), tab («Eh, empezamos con rijden.» … «Fietsen, wij fietsen.»), jij («y fíjate que cuando el jij
está después del verbo…» … «nunca se agrega la -t al verbo.») · 5 tab («Primero lopen, que significa andar.»: opens in
it), r-lopen («Aquí va más o menos de la misma manera…» … «una -o larga.»), tab («Y luego para las formas de jij…» …
«Wij lopen, jullie lopen.»), r-reizen («Y para el verbo reizen, viajar…» … «ik reis.»), tab («Y luego, pasa lo mismo…» …
«wij reizen.») · 6 plain for «seguimos con los verbos vertrekken, salir, y gaan, ir.» (title), r-vertrek («Vertrekken
también va más o menos de la misma manera…» … «termina en una sola K.»), tab («Y luego las formas de jij…» … «wij,
jullie, zij vertrekken.»), r-gaan («y para gaan, termina en A-N.» … «Wij gaan, jullie gaan.»: the card holds ik ga, gaat
and gaan) · 7 plain for «si quieres hablar en holandés de "¿A dónde vas?"… se usa para indicar a dónde vas.» (title +
subtitle), n1 («Por ejemplo, ik ga naar school…»), n2, n3, regel («Entonces, muchas veces, eh, puedes usar esta palabra
después de verbos como…» … «para hablar de un destino.») · 8 plain for «Y la palabra van significa de o desde…» (title +
subtitle), v1 («Por ejemplo, ik kom van school…»), v2, v3, r1 («Entonces, recuerda, si quieres hablar de a dónde vas,
puedes usar naar.»), r2 («Y si quieres hablar de dónde vienes, puedes usar van.») · 9 plain (the task and its pause) ·
10 plain for «Y vamos a ver las respuestas.», q1–q7 · 11 w1 («Y si quieres hacer la pregunta "¿A dónde vas?", puedes
decir Waar ga je naartoe?»: opens in it), w2 («Y para preguntar "¿Cómo vas ahí?", Hoe ga je daarheen?»), uitleg («Hoe es
cómo, daarheen, ahí. ¿Cómo vas ahí?») · 12 plain for «y en la última lección has aprendido … cuando estás hablando de un
medio de transporte.» (title + subtitle; «voy en autobús, voy en tren, voy en avión» is the subtitle), m1, m2, m3, art
(«Y también se dice el artículo. Entonces, ik ga met de bus. Met de bus, met de auto, met de fiets, etcétera.»), lopend
(«La única excepción es ir andando. Para eso se dice ik ga lopend.»), r-nemen («y para el verbo tomar … se dice nemen. Y
esto se conjuga de la misma manera que lopen… es la e.»), n1, n2 · 13 plain for «Y si quieres hablar de tu itinerario…
y por último.» (title + subtitle), i1 («primero en neerlandés es eerst. Por ejemplo, eerst ga ik naar het station…»),
i2 («Después es daarna…»), i3 («Luego, entonces, en neerlandés es dan…»), i4 («Y por último, finalmente, en neerlandés es
ten slotte…»), daarnadan («Y las palabras daarna o dan…» … «básicamente lo mismo.») · 14 plain (the task and its
pause) · 15 plain for «Y luego, eh, tienes aquí las respuestas.», c1–c7, traduce («Y si quieres practicar un poquito más,
intenta traducir cada frase por tu cuenta.») · 16 plain («Esta fue la lección. Espero que te haya ayudado.») ·
17 oefenen («No olvides practicar»: opens in it), volgende («y nos vemos en la próxima.», 0.12 s before it: the silence
after «practicar» is that short), doei («Chao.»). Every deck slide
is shown while she talks about it (none skipped)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the source is already lip-synced (les2.1 audio +0.40, les2.2 audio +0.37)
T0 = -D                     # source AUDIO time at the source's t = 0
JOIN = 666.53               # les2.1 | les2.2 (a camera jump)
SCRIBE22 = 0.70             # the transcript is this much LATE after the join (measured on the energy onsets)
START, END = 7.90, 950.35   # «Hoi» voice from 8.20 (digital silence before); «Chao.» voice ends ~950.10 (then she
                            #   smiles and reaches for the camera at ~951.7; the source's audio ends 955.24)
LEAD = 0.3
QUIET = 30                  # gated audio: pauses are 0 dB, gate tails < 30 dB, her softest «ehm» ~40 dB
HISS = 8                    # dB above 3.5 kHz: 0 in the gated pauses, a final /s/ at 10–45 dB
DRILL = []                  # no repetition drills in this lesson (she never asks the student to repeat)
RAW = "m8l2.mov"


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
        if x["start"] > JOIN:                         # les2.2: the transcript is 0.70 s late (see the docstring)
            x["start"] = round(x["start"] - SCRIBE22, 3)
            x["end"] = round(x["end"] - SCRIBE22, 3)
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the source's voice in 20 ms windows (snap cuts to real silence), and the same above 3.5 kHz (a final /s/
    is quiet broadband but runs on up there)"""
    cache = os.path.join(os.path.dirname(raw), "m8l2.a16.raw")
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
    """a word Scribe starts in silence (> 0.3 s before any voice) starts at the voice onset (words over 0.8 s: «"Ik» of
    c1 is 0.86 s long, 0.79 s of it silence). The walk back to the onset
    stops only at 3 quiet windows in a row, and the 0.4 s before it may hold 1–2 loud windows (a click or breath)"""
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

    # check the les2.2 transcript offset: voice onsets after ≥ 1 s of silence vs Scribe word starts (≈ 0 once moved)
    for lo, hi, name in ((START, JOIN, "les2.1"), (JOIN, END, "les2.2")):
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
        return settle(a, voice_start(r1) - 0.05), settle(b, voice_start(k2) - 0.05, back=0.1)

    def settle(t, limit, back=0.0):
        """a cut point in a breath, a click or the gate tail of a removed word (> 6 dB at the frame grid; all < QUIET)
        moves to the nearest frame of real silence (≤ 3 dB): forward, never past `limit` (0.05 s before the next voice),
        or for a cut end up to `back` s back (a click just before the next word: «y luego termina», 324.43 → 324.40);
        with no such frame it stays"""
        if db(grid(t)) <= 6:
            return round(t, 3)
        fr = [k / 30 + T0 for k in range(int(np.ceil((t - back - T0) * 30)), int(np.floor((limit - T0) * 30)) + 1)]
        q = min((x for x in fr if db(x) <= 3), key=lambda x: abs(x - t), default=None)
        if q is None:
            return round(t, 3)
        print(f"  cut point {t:.3f} ({db(grid(t)):.0f} dB) → {q:.3f} ({db(q):.0f} dB)", file=sys.stderr)
        return round(q, 3)

    def dip(lo, hi):
        """the quietest frame of the 30 fps grid in [lo, hi] (a cut point between two words with no real silence)"""
        fr = [k / 30 for k in range(int(np.ceil(lo * 30)), int(np.floor(hi * 30)) + 1)]
        return round(min(fr, key=db), 3)

    # ---- manual cuts (source time; les2.2 = Scribe − 0.70) ----
    manual = [
        mcut(e("vas", 32.10), f("ehm", 33.70), e("ehm", 33.70), f("y", 34.72)),
        #   «ehm,» between «…a dónde vas,» and «y después de esta lección…»
        (round(min(voice_end(e("conducir", 135.18)) + 0.35, voice_start(f("en", 136.32)) - 0.05), 3), dip(139.08, 139.18)),
        #   «en ir y bicicleta, eh,» → «conducir | y ir | en bicicleta» (the end: the dip between «eh» and «y»)
        mcut(e("plurales", 171.14), f("eh", 172.40), e("eh", 172.40), f("queda", 172.64)),
        #   «eh,» in «Y para las formas plurales, eh, queda igual.»
        mcut(e("rijden", 176.16), f("y", 177.82), e("ver", 196.30), f("y", 198.28)),
        #   the first take of fietsen: «Y para fietsen, para la forma de ik, se quita la -en. Ik fiets. Okey, sigo aquí
        #   otra vez con fietsen. Entonces, ehm, a ver.»
        mcut(e("plurales", 215.92), f("ehm", 217.10), e("ehm", 217.10), f("el", 217.84)),
        #   «ehm,» in «Y las formas plurales, ehm, el verbo queda así…»
        mcut(e("fietsen", 221.38), f("y", 224.76), e("verbo--", 227.72), f("y", 231.06)),
        #   «Y fíjate que cuando el verbo--» (false start)
        mcut(e("verbo", 261.40), f("seguimos", 265.80), e("irregulares", 267.18), f("primero", 268.30), after=0.55),
        #   «Seguimos con los verbos irregulares.» (wrong); 0.55 s after «verbo.» so slide 5 comes before the jump
        mcut(e("-o", 284.18), f("eh", 286.02), e("eh", 286.02), f("entonces", 287.66)),
        #   «Eh,» between «…se agrega una -o.» and «entonces, la forma de ik es loop…»
        mcut(e("ik", 321.00), f("y", 321.58), e("-zete--", 323.46), f("y", 324.76)),
        #   «y luego, eh, termina en una -zete--» (false start of «y luego termina en una -z.»)
        mcut(e("reizen", 357.16), f("seguimos", 364.10), e("verbos", 365.08), f("seguimos", 366.20), after=0.55),
        #   «Seguimos con los verbos,» (said twice); 0.55 s after «reizen.» so slide 6 comes before the jump
        mcut(e("k", 380.70), f("cuando", 382.32), e("una", 389.22), f("entonces", 390.16)),
        #   «Cuando se quita la E-N y al final quedan dos consonantes, se quita una.» (a false rule)
        (round(min(voice_end(e("vertrek", 392.70)) + 0.35, voice_start(f("y", 393.92)) - 0.05), 3), dip(394.42, 394.58)),
        #   «y termi--» (false start of «y termina en una sola K.»; the end: the dip before the second «y»)
        mcut(e("vertrekken", 409.18), f("y", 411.32), e("en--", 413.28), f("y", 414.18)),
        #   «Y para gaan, termina en--» (false start)
        mcut(e("gaan", 445.84), f("si", 454.22), e("si", 454.22), f("si", 455.02), after=0.55),
        #   «Si,» (false start); 0.55 s after «gaan.» so slide 7 comes before the jump
        mcut(e("movimientos", 494.36), f("eh", 496.00), e("movimiento", 496.92), f("eh", 498.76)),
        #   «eh, esos verbos de movimiento,» (the phrase said twice; the «eh» runs into the second one)
        mcut(e("estación", 537.00), f("entonces", 538.98), e("sentido", 547.00), f("entonces", 549.58)),
        #   «Entonces, recuerda, si quieres hablar de, de dónde vienes, puedes usar van. Ah, no, al revés tenía más
        #   sentido.» (the recap the other way round, restarted with naar first)
        mcut(e("kantoor", 595.10), f("waar", 596.84), e("kantoor", 607.74), f("ik", 610.18)),
        #   «Waar ga je naartoe? Mmm, no, ese ya no. Entonces, hij vertrekt van kantoor.» (slide 11's question read as
        #   item 7, taken back, item 6 again)
        mcut(e("naartoe", 622.92), f("entonces", 624.56), e("naartoe", 646.12), f("y", 648.44)),
        #   the tangled naartoe passage («Entonces, ¿a dónde? … Waar ga je naartoe?»)
        mcut(e("ahí", 659.14), f("y", 674.60), e("aprend--", 676.12), f("y", 676.96)),
        #   THE JOIN: the 16 s of silence after «¿Cómo vas ahí?», the camera jump at 666.53 and les2.2's false start
        #   «Y en la última lección has aprend--»
        mcut(e("lopend", 740.52), f("y", 742.74), e("quieres--", 743.14), f("y", 744.20)),
        #   «Y si quieres--» (false start of «y para el verbo tomar…»)
        (round(min(voice_end(e("útiles", 773.10)) + 0.45, voice_start(f("eh", 774.52)) - 0.05), 3), dip(775.96, 776.03)),
        #   «Eh, si--» (filler + false start of «o si quieres contar…»; the end: the dip before «o»; 0.45 s after
        #   «útiles.» as «o» follows 0.04 s after the jump)
        mcut(e("último", 784.74), f("eh", 786.44), e("decir--", 787.20), f("primero", 789.66)),
        #   «Eh, puedes decir--» (false start)
        mcut(e("gent", 826.72), f("finalmente", 827.38), e("gentes", 829.18), f("y", 831.62)),
        #   «Finalmente llego a Gentes.» (a wrong gloss: Gante)
        mcut(e("dan", 833.54), f("eh", 834.68), e("eh", 834.68), f("significan", 835.64)),
        #   «eh,» in «Y las palabras daarna o dan, eh, significan…»
        mcut(e("eso", 842.22), f("eh", 843.26), e("eh", 843.26), f("y", 844.54)),
        #   «Eh,» between «…después de eso.» and «y dan es más lenguaje cotidiano.»
        mcut(e("mismo", 852.98), f("y", 857.94), e("eh", 860.72), f("y", 862.18)),
        #   «Y para terminar, tengo un ejercicio para hablar. Eh,» (restarted as «…para practicar con esto.»)
        mcut(e("fiets", 901.02), f("mijn", 902.90), e("de--", 904.50), f("mijn", 906.44)),
        #   «Mijn ouders rijden met de--» (false start of item 5; Scribe stretches «Mijn» from 901.36, fix_starts
        #   moves it to its voice)
        mcut(e("cuenta", 926.56), f("esta", 930.04), e("mmm", 936.74), f("esta", 943.22)),
        #   the first goodbye: «Esta fue la lección. Espero que te haya ayudado otra vez. Mmm.»
    ]
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
        if db(grid(a)) > QUIET or db(grid(b)) > QUIET:
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {e("ejercicio", 574.12): "«Puedes pausar el vídeo un momento para hacer el ejercicio.» (slide 9)",
              e("ejercicio", 877.32): "«…puedes pausar el vídeo un momento y haz el ejercicio.» (slide 14)"}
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
            if db(grid(s0)) > 6:                       # a click / breath at the cut start: the nearest silent frame
                fr = [grid(s0) + i / 30 for i in range(-3, 4)]   #   within ±0.1 s
                q = min((x for x in fr if db(x) <= 3 and ve < x < e0), key=lambda x: abs(x - s0), default=None)
                if q is not None:
                    print(f"  silence cut start {s0:.3f} ({db(grid(s0)):.0f} dB) → {q:.3f} ({db(q):.0f} dB)", file=sys.stderr)
                    s0 = q
            e0 = settle(e0, vs - 0.05, back=0.1)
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

    ayudado, no = sound_end(e("ayudado", 945.34)), voice_start(f("no", 946.28))
    # ---- slides (source time of the change) ----
    S = {
        2: change(e("verplaatsing", 24.28), f("en", 28.74)),         # «…es verplaatsing.» → «En esta lección vas a aprender…»
        3: change(e("transporte", 44.18), f("empezamos", 50.78)),     # «…medios de transporte.» → «Empezamos con algunos verbos…»
        4: change(e("casa", 123.90), f("esos", 130.52)),              # «…vengo a casa.» → «Esos verbos también son regulares…»
        5: change(e("verbo", 261.40), f("primero", 268.30)),          # «…la -t al verbo.» → «Primero lopen…» (before the jump
                                                                      #   of the «irregulares» cut)
        6: change(e("reizen", 357.16), f("seguimos", 366.20)),        # «Reizen, wij reizen.» → «seguimos con los verbos
                                                                      #   vertrekken…» (before the jump)
        7: change(e("gaan", 445.84), f("si", 455.02)),                # «Wij gaan, jullie gaan.» → «si quieres hablar en
                                                                      #   holandés de "¿A dónde vas?"…» (before the jump)
        8: change(e("destino", 506.46), f("y", 511.14)),              # «…para hablar de un destino.» → «Y la palabra van…»
        9: change(e("van", 560.28), f("ahora", 564.98)),              # «…puedes usar van.» → «Ahora tengo un ejercicio…»
        10: answers(f("y", 576.18)),                                  # after the pause: «Y vamos a ver las respuestas.»
        11: change(e("ziekenhuis", 611.92), f("y", 616.94)),          # «Ik moet naar het ziekenhuis.» → «Y si quieres hacer
                                                                      #   la pregunta "¿A dónde vas?"…»
        12: change(e("ahí", 659.14), f("y", 676.96)),                 # «¿Cómo vas ahí?» → (the join) «y en la última
                                                                      #   lección has aprendido…»: on the jump
        13: change(e("trein", 763.74), f("y", 769.62)),               # «ik neem de trein.» → «Y si quieres hablar de tu
                                                                      #   itinerario…»
        14: change(e("mismo", 852.98), f("y", 862.18)),               # «…básicamente lo mismo.» → «y para terminar, tengo un
                                                                      #   ejercicio para practicar…»: on the jump
        15: answers(f("y", 880.68)),                                  # after the pause: «Y luego, eh, tienes aquí las
                                                                      #   respuestas.»
        16: change(e("cuenta", 926.56), f("esta", 943.22)),           # «…por tu cuenta.» → «Esta fue la lección.»: on the jump
        17: round(max(ayudado + 0.05, (ayudado + no) / 2), 2),        # «Espero que te haya ayudado.» → «No olvides
                                                                      #   practicar…»: only ~0.15 s of silence, the middle
    }
    HL = {
        2: [(f("en", 28.74) - LEAD, "obj1"),                 # «En esta lección vas a aprender a hablar de a dónde vas,»
            (f("y", 34.72) - LEAD, "obj2"),                  # «y después de esta lección sabes explicar cómo vas a un lugar…»
            (f("y", 40.56) - LEAD, "obj3")],                 # «y puedes hablar de viajes, itinerarios y medios de transporte.»
        3: [(f("primero", 65.12) - LEAD, "tab"),             # (before: «Empezamos con algunos verbos de movimiento … según las
                                                              #   reglas regulares. Entonces,», plain) «primero el verbo komen,
                                                              #   que significa venir en neerlandés.»
            (f("la", 70.32) - LEAD, "regel"),                # «La conjugación es para verbos regulares va así: para encontrar
                                                              #   la forma de ik, se quita la -an o la -en … kom más una -t. Komt.»
            (f("jij", 101.46) - LEAD, "tab"),                # «Jij komt, u komt, hij/zij komt.»
            (f("y", 106.94) - LEAD, "regel"),                # «Y para las formas plurales … queda en infinitivo. Entonces, no
                                                              #   cambia.»
            (f("wij", 114.46) - LEAD, "tab"),                # «Wij komen, jullie komen y zij komen.»
            (f("y", 119.50) - LEAD, "vb1")],                 # «Y como ejemplo, ik kom naar huis, significa vengo a casa.»
        4: [(f("eh", 150.58) - LEAD, "tab"),                 # (before: «Esos verbos también son verbos regulares, rijden y
                                                              #   fietsen … sigue estas reglas regulares.», plain) «Eh, empezamos
                                                              #   con rijden.» … «Fietsen, wij fietsen.»
            (f("y", 231.06) - LEAD, "jij")],                 # «y fíjate que cuando el jij está después del verbo, no se agrega
                                                              #   la -t. … nunca se agrega la -t al verbo.»
        5: [(f("primero", 268.30) - LEAD, "tab"),            # «Primero lopen, que significa andar.»
            (f("aquí", 271.82) - LEAD, "r-lopen"),           # «Aquí va más o menos de la misma manera … loop, con una -o doble,
                                                              #   una -o larga.»
            (f("y", 298.10) - LEAD, "tab"),                  # «Y luego para las formas de jij … Wij lopen, jullie lopen.»
            (f("y", 314.46) - LEAD, "r-reizen"),             # «Y para el verbo reizen, viajar … La forma de ik, entonces, es
                                                              #   ik reis.»
            (f("y", 338.86) - LEAD, "tab")],                 # «Y luego, pasa lo mismo … Reizen, wij reizen.»
        6: [(f("vertrekken", 371.98) - LEAD, "r-vertrek"),   # (before: «seguimos con los verbos vertrekken, salir, y gaan,
                                                              #   ir.», plain) «Vertrekken también va más o menos de la misma
                                                              #   manera … y termina en una sola K.»
            (f("y", 397.38) - LEAD, "tab"),                  # «Y luego las formas de jij … wij, jullie, zij vertrekken.»
            (f("y", 414.18) - LEAD, "r-gaan")],              # «y para gaan, termina en A-N … Wij gaan, jullie gaan.»
        7: [(f("por", 465.94) - LEAD, "n1"),                 # (before: «si quieres hablar en holandés de "¿A dónde vas?" …
                                                              #   se usa para indicar a dónde vas.», plain) «Por ejemplo, ik ga
                                                              #   naar school, significa voy a la escuela.»
            (f("zij", 472.34) - LEAD, "n2"),                 # «Zij reizen naar Spanje, ellos viajan a España.»
            (f("wij", 477.08) - LEAD, "n3"),                 # «Wij lopen naar huis, caminamos a casa.»
            (f("entonces", 481.86) - LEAD, "regel")],        # «Entonces, muchas veces, eh, puedes usar esta palabra después de
                                                              #   verbos como ir, viajar … para hablar de un destino.»
        8: [(f("por", 520.10) - LEAD, "v1"),                 # (before: «Y la palabra van significa de o desde … de dónde
                                                              #   vienes.», plain) «Por ejemplo, ik kom van school…»
            (f("hij", 525.84) - LEAD, "v2"),                 # «Hij komt van zijn werk, viene del trabajo.»
            (f("wij", 532.24) - LEAD, "v3"),                 # «Wij vertrekken van het station, salimos de la estación.»
            (f("entonces", 549.58) - LEAD, "r1"),            # «Entonces, recuerda, si quieres hablar de a dónde vas, puedes usar
                                                              #   naar.»
            (f("y", 556.30) - LEAD, "r2")],                  # «Y si quieres hablar de dónde vienes, puedes usar van.»
        10: [(f("ik", 579.80) - LEAD, "q1"),                 # (before: «Y vamos a ver las respuestas.», plain)
             (f("hij", 582.34) - LEAD, "q2"),
             (f("wij", 585.14) - LEAD, "q3"),
             (f("ik", 587.86) - LEAD, "q4"),
             (f("wij", 590.60) - LEAD, "q5"),
             (f("hij", 593.74) - LEAD, "q6"),
             (f("ik", 610.18) - LEAD, "q7")],                # «Ik moet naar het ziekenhuis.» (after the misread item 7 cut)
        11: [(f("y", 616.94) - LEAD, "w1"),                  # «Y si quieres hacer la pregunta "¿A dónde vas?", puedes decir
                                                              #   Waar ga je naartoe?»
             (f("y", 648.44) - LEAD, "w2"),                  # «Y para preguntar "¿Cómo vas ahí?", Hoe ga je daarheen?»
             (f("hoe", 654.10) - LEAD, "uitleg")],           # «Hoe es cómo, daarheen, ahí. ¿Cómo vas ahí?»
        12: [(f("ik", 710.74) - LEAD, "m1"),                 # (before: «y en la última lección has aprendido … cuando estás
                                                              #   hablando de un medio de transporte.», plain) «Ik ga met de
                                                              #   bus, voy en autobús.»
             (f("ik", 714.86) - LEAD, "m2"),                 # «Ik ga met de trein, voy en tren.»
             (f("ik", 718.38) - LEAD, "m3"),                 # «Ik ga met het vliegtuig, voy en avión.»
             (f("y", 722.88) - LEAD, "art"),                 # «Y también se dice el artículo. Entonces, ik ga met de bus. Met de
                                                              #   bus, met de auto, met de fiets, etcétera.»
             (f("la", 732.90) - LEAD, "lopend"),             # «La única excepción es ir andando. Para eso se dice ik ga lopend.
                                                              #   Ik ga lopend.»
             (f("y", 744.20) - LEAD, "r-nemen"),             # «y para el verbo tomar … se dice nemen. Y esto se conjuga de la
                                                              #   misma manera que lopen … que en ese caso es la e.»
             (f("ik", 760.86) - LEAD, "n1"),                 # «Ik neem de bus,»
             (f("ik", 762.66) - LEAD, "n2")],                # «ik neem de trein.»
        13: [(f("primero", 789.66) - LEAD, "i1"),            # (before: «Y si quieres hablar de tu itinerario … y por
                                                              #   último.», plain) «primero en neerlandés es eerst. Por ejemplo,
                                                              #   eerst ga ik naar het station. Primero voy a la estación.»
             (f("después", 798.66) - LEAD, "i2"),            # «Después es daarna. Daarna neem ik de trein naar Antwerpen…»
             (f("luego", 809.18) - LEAD, "i3"),              # «Luego, entonces, en neerlandés es dan. Dan stap ik over…»
             (f("y", 819.94) - LEAD, "i4"),                  # «Y por último, finalmente, en neerlandés es ten slotte. Ten slotte
                                                              #   kom ik aan in Gent.» (its gloss is cut)
             (f("y", 831.62) - LEAD, "daarnadan")],          # «Y las palabras daarna o dan … básicamente lo mismo.»
        15: [(f("ik", 884.08) - LEAD, "c1"),                 # (before: «Y luego, eh, tienes aquí las respuestas.», plain)
                                                              #   «Ik fiets…» (Scribe starts «Ik» at 883.34, in the 0.7 s of
                                                              #   silence after «respuestas.»: fix_starts moves it)
             (f("wij", 888.21) - LEAD, "c2"),                # (c2, c3, c4, c6: Scribe starts these words in the silence
                                                              #   before them; fix_starts moved them to their voice)
             (f("de", 892.47) - LEAD, "c3"),
             (f("hoe", 898.18) - LEAD, "c4"),                # «¿Hoe ga jij naar school? Met de bus of met de fiets?»
             (f("mijn", 906.44) - LEAD, "c5"),               # «mijn ouders rijden met de auto naar Frankrijk.» (on the cut of
                                                              #   the false start)
             (f("zij", 910.65) - LEAD, "c6"),
             (f("en", 915.34) - LEAD, "c7"),                 # «En "Wij reizen van Amsterdam naar Utrecht met de trein".»
             (f("y", 922.96) - LEAD, "traduce")],            # «Y si quieres practicar un poquito más, intenta traducir cada
                                                              #   frase por tu cuenta.»
        17: [(f("no", 946.28) - LEAD, "oefenen"),            # «No olvides practicar»
             (947.45, "volgende"),                           # «y nos vemos en la próxima.»: «practicar» runs to ~947.42
                                                              #   (≥ 30 dB) and «y» starts 947.57, so 0.12 s before it, in
                                                              #   that silence (5–13 dB)
             (f("chao", 949.70) - LEAD, "doei")],            # «Chao.»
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
            #   (words in a cut are not heard: slide 5 comes 0.3 s before the jump of the «irregulares» cut and opens
            #   in tab, which starts on that jump)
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
    for s in shots[1:]:                               # …nor on the tail of a final /s/ or the burst of a final /t/ (quiet
        t = s["t"]                                    # broadband, but still running above 3.5 kHz): wait until it ends
        prev = [x for x in W if x["end"] <= t + 0.01 and t - x["end"] < 0.4]   # (max 0.2 s)
        if t in slide_t or not prev or not re.sub(r"\W", "", prev[-1]["text"].lower()).endswith(("s", "z", "t")):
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
    # set by hand, after the automatic moves (img, the time it had, the new time)
    for img, near, new in (
            ("slide-02--obj2.png", 34.60, 32.667),   # on the «ehm» jump it came only 0.11 s before «y después…»; before
                                                     #   the cut instead (0.1 s after the /s/ of «vas,», 3 dB): 0.14 s +
                                                     #   0.12 s ≈ 0.26 s of lead in the output
            ("slide-04--tab.png", 150.28, 150.333),  # 150.28 is the voiced end of «regulares.» (31 dB at 150.26): 12 dB,
                                                     #   0.17 s before «Eh, empezamos con rijden»
            ("slide-07--n1.png", 465.70, 465.75)):   # 465.70 is the end of the /s/ of «vas.» (8 dB > 3.5 kHz): 1 dB,
                                                     #   0.2 s before «Por ejemplo»
        s = next(s for s in shots if s["img"] == img and abs(s["t"] - near) < 0.06)
        print(f"  {img} {s['t']:.3f} ({db(s['t']):.0f} dB) → {new:.3f} ({db(new):.0f} dB) by hand", file=sys.stderr)
        s["t"] = new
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
    plan = {"raw": "../../.raw/m8-src/m8l2.mov", "slides": "../../.raw/render-m8l2",
            "out": "../../.raw/out/Modulo 8 - Leccion 2.mp4",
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
