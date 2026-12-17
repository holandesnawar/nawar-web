#!/usr/bin/env python3
"""Edit plan of M8 L4 «Voorzetsels van plaats» from the source transcript (Scribe, word times on the source's base).
   python3 -I lecciones/M8L4/plan.py .raw/m8-src/m8l4.scribe.json > lecciones/M8L4/plan.json   (from video/clases)
Source = ../../.raw/m8-src/m8l4.mov (861.9 s, 1280×720, a real 30 fps), already lip-synced and joined: les4.1 (0–171.0 s,
audio delayed 0.22) + les4.2 (171.0–861.9, recorded 1024×576 and upscaled, audio delayed 0.22). So D = 0, T0 = 0. The
transcript is on the source's audio in both parts (Scribe start − voice onset after ≥ 1 s of silence: median +0.01 s
over 13 onsets in les4.1, +0.02 s over 36 in les4.2; main() prints it again). The take is the «repasar … de tas» one,
which matches the deck; the older .raw/m8-bruto/les4.mp4 («de kat zit op de stoel», «aprender») is another take and is
not used. The audio is NOT gated: the room is at 15–25 dB, but 30–39 dB on 695–735 s, so QUIET = 40 (her softest
fillers and word tails are ≥ 40; voice 50–65).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until the topic sentence ends: «En esta lección
vamos a repasar las preposiciones de lugar.»); the card / row / objective being read is highlighted (LEAD s before the
word; the plain slide when nothing specific is said: title and subtitle, an unkeyed side card); slides change in the
silence 0.15–0.4 s after the last word about the previous slide (0.25 s; 0.15 s when the silence is short), measured
after the real end of the sound (voice end on the energy curve, then any final /s/ or /t/ release still running above
3.5 kHz: HISS, also one that starts up to 0.15 s after a short quiet stretch),
except the answer slides (Nakijken, 9 and 14), which arrive ~0.35 s before «Y vamos a ver las respuestas juntos.» /
«Y aquí tienes las respuestas.», so the task and its pause show the exercise without answers. A change that falls in
the last 0.2 s kept before a jump cut waits for the cut (the new slide comes with the jump); where she speaks right
after the jump (slides 7, 8, 10, 12, 15, 22), the cut keeps 0.55 s after the last word so the slide comes 0.25 s after
it, before the jump.
Silences over 1.3 s → ~0.65 s of real silence (voice end / start on the energy curve; the cut leaves 0.35 s after the
voice, and ≥ 0.25 s after a final /s/ or /t/ release, + 0.30 s before the next word), checked at the frame-grid time where lesson_video.py really cuts. No DRILL: she
never asks the student to repeat.
The student's time: «Puedes pausar el vídeo por un momento para hacer el ejercicio.» (slide 8) is followed by 3.2 s of
silence (408.44–411.66) and «Puedes pasar [pausar] el vídeo un momento, otra vez.» (slide 13) by 2.8 s (695.44–698.28):
both ≤ 3.8 s, kept whole.

THE JOIN (171.0, a camera jump): les4.1 ends in the middle of the «tussen» sentence («Aquí tengo algunos ejemplos en la
estación. Si quieres decir que una cosa está...», the audio stops dead at 171.02) and les4.2 restarts with «Luego, de tas
staat naast het bankje.»: the tussen sentence was lost between the parts. One cut from 0.55 s after «estación.» to the
frame in the 0.02 s stop closure between «Luego,» and «de» (173.767, 30 dB): no kept piece spans 171.0, and the naast
highlight comes on that jump. Tussen is never read in the video: its card on slide 5 stays un-highlighted.

Removed by hand (all between silences or at a dip, cut points on the energy curve, dB printed at the frame grid):
  · «em,» (30.14) in «Después de esa lección, em, sabrás…», «em,» (35.46) after «…preposiciones de lugar,» and «em,»
    (63.18) in «esa mochila, em, que en la…»: alone between silences.
  · «Y el boven,» (129.76–130.78): she restarts the sentence as «la palabra boven se usa cuando…».
  · The join (above): «Si quieres decir que una cosa está...» + «Luego,».
  · «Eh,» (229.34) after «…la preposición bij.»; «y en algunos,» (232.50): said twice («y en algunos, y en algunos
    casos»); «Eh,» (236.92) in «…se puede usar ambos. Eh, entonces, la, la diferencia» (ends in the 37 dB dip before
    «entonces»); «Eh, y,» (245.00–247.22) between «…al lado de.» and «y describe una posición más exacta.».
  · «Eh,» (270.72) before «puede estar al lado…»: the cut ends in the 34 dB /p/ closure.
  · «eh, la,» (292.00–293.14) in «de tas staat bij de deur, eh, la, la bolsa…».
  · «se usa, pues» (317.56–318.62): «La palabra voor se usa, pues significa delante de» → «La palabra voor significa
    delante de y se usa cuando…» (ends in the 28–30 dB dip before «significa»).
  · «se,» (326.84) in «Y tegenover se, se usa…»; «mmm, los dos,» (329.52–330.40) in «cuando normalmente, mmm, los dos,
    los dos objetos» (ends in the 33 dB dip before the second «los»).
  · «Eh,» (347.42) before «y también existe la preposición aan.».
  · «Tengo un-- tengo aquí un pequeño ejercicio para practicar.» (390.44–393.00): false start of the next sentence.
  · «Die jas hangt...» + the 5 s pause (428.26–434.38): she starts the q2 answer, stops, and says it again.
  · «La autobús está al lado, naast het hotel.» (446.38–450.48): «la autobús» is a slip and the rest repeats the answer.
  · 470.20–500.46: «Pero si quieres decir que vas en tren, que lo vas a usar como medio de transporte, entonces, eh,
    sería op. No, dat is niet waar. Okay. Eh... Okay, olvida esa segunda parte. Eh... Se dice in de trein, in de bus, in
    de auto.» (a wrong rule, taken back on camera) → «…in de auto. | Salvo si quieres decir que estás en la bicicleta…».
  · «Eh,» (512.00) alone between «Ik zit op de fiets.» and «para decir en la estación…».
  · «que estás,» (545.58) said twice; «de, de la,» (552.84–553.62) in «cerca de, de, de la, de la parada».
  · «em,» (570.04) and «mmm,» (576.66) in «…en neerlandés, em, cuando en español usarías estar, generalmente, en
    neerlandés, mmm, distinguimos…» (they end in the 36 / 32 dB closure of «cuando» / «distinguimos»); «Mmm,» (597.52)
    before «por ejemplo, het ticket…» (ends in the 38 dB /p/ closure).
  · «La mapa está en el suelo porque está acostado, digamos. Eh, el ob--» (608.08–613.90): «la mapa» is a slip and «el
    ob--» a false start → «De plattegrond ligt op de grond. | el objeto entonces está sobre una superficie plana.» (ends in
    the 33 dB dip before «el»; the review's optional cut, extended to «ob--»).
  · «mmm, pues,» (621.80–622.48) in «Staan se usa cuando el objeto está, mmm, pues, está de pie» (the first «está,»
    stays: «objeto» runs into it, and the 31 dB dip at 620.77 is its /t/ closure, not a gap).
  · «Eh,» (651.88) before «y zitten…» (28 dB dip).
  · «o un,» (672.30–672.66) in «cuando alguien o un, o un animal también» (ends in the 38 dB dip before the second «o»).
  · «Eh, aquí tienes que elegir entre liggen o staan.» (689.30–692.36): wrong (the exercise is liggen, staan or zitten;
    the deck review's cut).
  · «Em,» (723.18) before «sin embargo…», «em,» (727.84) before «dónde está algo» (36 dB dip), «Eh,» (761.88) before
    «y si preguntas…» (29 dB dip), «em,» (786.64) before «que está de pie» (35 dB dip).
  · «de qué estás, de qué es--» (752.72–753.88): false starts of «de qué está haciendo».
  · «o que, mmm,» (787.98–788.80): false start of «que asumes que ese hombre está de pie»; «mmm,» (797.38) in «el
    ticket, mmm, esté acostado» (from the 18 dB silence after the /t/ of «ticket,», merged with the silence after it).
  · «en,» (833.86) in «y luego en, en la página después» (starts in the 38 dB tail of «luego»); «en-- y luego en la vía
    después, eh,» (837.14–840.14): she says it twice (ends in the ~40 dB /p/ closure of «puedes»).
  · «Em,» (843.52) before «entonces, esta fue la lección.» and «Em,» (856.62) before «y nos vemos en la próxima.»
  Not cut (not clean: no silence to cut in): «en el contexto de, de viajar» (38.4: the only dip, 38.27, is the /t/
  closure inside «contex-to»; the /s/ before it runs above 3.5 kHz), «que en la pri-- la primera imagen» (64.4), «Hay, eh, contacto» (117.3), «con,
  con la mochila» (121.0), «está, eh, encima» (123.3), «Em, algunas preposiciones más» (162.7: «Em» runs into «algunas»),
  «de reiziger, de reiziger» (189.2), «y luego, mmm, las otras» (209.6), «esa co-- otra, esa otra cosa» (268.2), «está, mmm, al lado» (304.4), «al, eh, al otro lado» (337.8), «Eso, eh,
  generalmente» / «hangen, eh, estar» (352.8 / 356.4), «ejemplo, eh, het schilderij» (378.0), «Eh, te he dado la, la
  frase» (397.9), «Eh, si, por ejemplo» (461.0), «bicicleta, eh, se usa op» (506.9), «calle, eh, también» (519.9),
  «significa, eh, estar» (584.7), «eh, porque es un objeto» (634.4), «y zitten, eh, normalmente» (653.5), «Eh, o hij zit»
  (664.4), «un, un objeto» (730.4), «Porque no, no sabes» (745.4), «eh, es una pregunta»
  (768.9), «en, en algún sitio» (800.7), «más, em, al final» (825.8). Kept as said: «la
  chaqueta está colgada en el perchero, el perchero» (emphasis), «Die jas hangt aan de kapstok» (434.4: «die» for «de»;
  it is the answer), «Puedes pasar el vídeo» (Scribe for «pausar»), «de kaartautomaat, de automaat» (a clarification), and «Y fíjate que
  aquí no se usa artículo. Para en la calle se dice en neerlandés op.» (526.6: it comes right after «…op het station, op
  het vliegveld, op straat.», so «aquí» is op straat, which has no article; ask Rida if she meant all three).
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next silence
(and off the tail of a final /s/); a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut, and one up to
0.2 s before a cut waits for the next piece. A slide starts directly in its first highlight state when that highlight
would come < 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash).
Deck keys used: 2 obj1 («Ya las has aprendido en una lección anterior y … vamos a repasarlas…»: opens in it), obj2
(«Después de esa lección, sabrás hacer frases sencillas…»), obj3 («y sabrás decir dónde está una persona o una cosa…»),
obj4 («y sabrás hacer preguntas sobre la ubicación…») · 3 plain for «Empezamos con un breve repaso de esas
preposiciones.», op («Tomamos como ejemplo esa mochila… Se usa aquí op.»), onder, voor, achter · 4 plain for «Las
preposiciones op y boven… ¿cuál es la diferencia exactamente?» (title), regel («Pues op se usa cuando una cosa está
encima de otra. Hay, eh, contacto físico…»: the op line of the rule card), op («Por ejemplo, con, con la mochila… de tas
ligt op de stoel.»), regel («la palabra boven se usa cuando una cosa está más alta que la otra, pero no necesariamente hay
contacto.»: its boven line, read word for word), boven («Como aquí en esta imagen, het bord hangt boven de deur…» to
«…encima de otra cosa.») · 5 plain for «Em, algunas preposiciones más. Aquí tengo algunos ejemplos en la estación.»
(title, subtitle, the EN LA ESTACIÓN card), naast (on the jump of the join), tegenover, rond; tussen never (its sentence
is lost) · 6 plain for «También existe en neerlandés la preposición bij. y parece un poco al naast, y en algunos casos se
puede usar ambos. entonces, la, la diferencia exacta es que,» (title), naast («pues el naast se puede traducir
directamente como al lado de…» to «Ahí se usa naast.»), bij («Y el bij, eh, describe una posición más general…» and its
example «de tas staat bij de deur»), voor, tegenover · 7 plain for «y también existe la preposición aan.» (title), regel
(«Eso, eh, generalmente va con el verbo hangen, eh, estar colgado.»), jas («Por ejemplo, hangt aan. De jas hangt aan de
kapstok…»), e2, regel («Aan se usa cuando algo está colgado.») · 8 plain (the task and its pause) · 9 plain for «Y vamos
a ver las respuestas juntos.», q1, nota («Dus, si estás hablando que algo está sobre la mesa … siempre es op. Si hay
contacto físico…»), q1 («Op de tafel.»), q2, q3, q4 · 10 plain for «Y también hay algunas combinaciones fijas en
neerlandés.» (title), in, op («Salvo si quieres decir que estás en la bicicleta…» to «op straat.»), bij («Y, por
ejemplo, si estás esperando en la parada del autobús…» to «Ik ben bij de bushalte.»); te (te voet) never (she never says
it; the key exists so that card dims with the others) · 11 plain for «Para describir una ubicación … de la posición del
objeto.» (title + the EN ESPAÑOL card), liggen («Usamos liggen, que significa, eh, estar acostado,»: its header), staan
(«staan, que es como estar de pie,»), plain for «y zitten, estar sentado.» (no zitten card), liggen, l1, l2, liggen («el objeto entonces está sobre
una superficie plana.»), staan, s1, s2, staan («Entonces, el objeto se mantiene de pie.») · 12 regel («y zitten, eh,
normalmente se usa para personas y animales.»: opens in it), z1, z2, regel («Se usa entonces cuando alguien o un, o un
animal también,»), z3 · 13 plain (the task and its pause) · 14 plain for «Y aquí tienes las respuestas.», l1–l6 · 15 regel
(«sin embargo, si quieres preguntar en general, dónde está algo … el verbo general para ser o estar en neerlandés.»: its
«Waar is…? = pregunta general» line; opens in it), w0 («Para preguntar dónde estás, se dice waar ben je?…» to «Waar ben je?»), regel («y si
preguntas, por ejemplo, waar ligt o waar zit la cosa, eh, es una pregunta más específica.»), w1 (zit), w2 (staat), w3
(ligt), regel («Entonces, en resumen, … el verbo también indica la posición del objeto o de la persona…») · 16–21 plain,
in the order she talks about them: «Si quieres practicar un poquito más, em, al final he puesto dos ejercicios» = 16,
17 (exercise 3), «donde tienes que rellenar» = 20 (exercise 4), «la preposición correcta» stays on 20, «y luego | en la
página después, | puedes encontrar las respuestas.» = 18, 19, 21 (the answers): no answer slide while she describes the
exercises · 22 plain for «entonces, esta fue la lección. Espero que te haya gustado y que te haya ayudado.» ·
23 ejercicios («No olvides hacer esos ejercicios»: opens in it), frases («y | practicar con las preposiciones y hacer
frases con ellas.»: in the gap after «y», the first silence), plain for «y nos vemos en la próxima.» (the subtitle), chao («Chao.»). Every deck slide is shown
while she talks about it."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the source is already lip-synced (les4.1 and les4.2 audio +0.22)
T0 = -D                     # source AUDIO time at the source's t = 0
JOIN = 171.0                # les4.1 | les4.2 (a camera jump; the audio of les4.1 stops dead at 171.02)
START, END = 2.10, 860.20   # «Hoi» voice from 2.40 (room ≤ 21 dB before); «Chao.» voice ends ~860.00 (the source ends 861.9)
LEAD = 0.3
QUIET = 40                  # room 15–25 dB (30–39 on 695–735 s), her softest fillers / tails ≥ 40
HISS = 8                    # dB above 3.5 kHz: the room is at 3–4 dB, a final /s/ at 10–45 dB
DRILL = []                  # no repetition drills in this lesson
RAW = "m8l4.mov"


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower())
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the source's voice in 20 ms windows (snap cuts to real silence), and the same above 3.5 kHz (a final /s/
    is quiet broadband but runs on up there)"""
    cache = os.path.join(os.path.dirname(raw), "m8l4.a16.raw")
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
    back to the onset stops only at 3 quiet windows in a row, and the 0.4 s before it may hold 1–2 loud windows (a click
    or breath)"""
    for x in W:
        if x["end"] - x["start"] <= 0.8:
            continue
        t = x["end"] - 0.02                           # the voiced stretch that ends the word, back to its onset
        while not all(db(t - 0.01 - i * 0.01) <= QUIET for i in range(3)) and t > x["start"]:
            t -= 0.01
        if sum(db(t + i * 0.01) > QUIET for i in range(10)) < 5:
            continue                                  # no voice there: the word ends before its Scribe end
        if t - x["start"] > 0.6 and sum(db(t - 0.02 - i * 0.01) > QUIET for i in range(40)) <= 2:   # ≥ 0.4 s of silence
            print(f"  start of «{x['text']}» {x['start']:.2f} → {t - 0.05:.2f} (voice from {t:.2f})", file=sys.stderr)
            x["start"] = round(t - 0.05, 2)


def main():
    W = load(sys.argv[1])
    src_dir = os.path.dirname(os.path.abspath(sys.argv[1]))
    db, hiss = energy(os.path.join(src_dir, RAW))

    # the transcript is on the source's audio in both parts: voice onsets after ≥ 1 s of silence vs Scribe word starts
    for lo, hi, name in ((START, JOIN, "les4.1"), (JOIN, END, "les4.2")):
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
        """voice_end, then on over a final /s/ that is still running above 3.5 kHz (max +0.4 s). A short quiet stretch is
        not the end yet: a /s/ can start after 3 quiet windows (817.47–817.52) and a final /t/ releases after its closure
        (221.10–221.22), so it looks on 0.15 s past it for two windows of hiss in a row"""
        t = t0 = voice_end(t)
        while t < t0 + 0.4:
            while not all(hiss(t + i * 0.01) <= HISS for i in range(3)) and t < t0 + 0.4:
                t += 0.01
            nxt = next((t + i * 0.01 for i in range(3, 16)
                        if hiss(t + i * 0.01) > HISS and hiss(t + (i + 1) * 0.01) > HISS
                        and db(t + i * 0.01) <= QUIET), None)
            if nxt is None:
                break
            t = nxt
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
        after the sound of k1 (its final /s/ included) (never closer than 0.05 s to r1) … `before` s before the voice of k2 (never closer than
        0.05 s to r2)"""
        a = min(sound_end(k1) + after, voice_start(r1) - 0.05)
        b = max(voice_start(k2) - before, voice_end(r2) + 0.05)
        return round(a, 3), round(b, 3)

    def cut_from(k1, r1, after=0.35):
        """start of a cut: `after` s after the sound of k1, never closer than 0.05 s to the cut word r1"""
        return round(min(sound_end(k1) + after, voice_start(r1) - 0.05), 3)

    def dip(lo, hi):
        """the quietest frame of the 30 fps grid in [lo, hi] (a cut point between two words with no real silence)"""
        fr = [k / 30 for k in range(int(np.ceil(lo * 30)), int(np.floor(hi * 30)) + 1)]
        return round(min(fr, key=db), 3)

    # ---- manual cuts (source time) ----
    manual = [
        mcut(e("lección", 28.84), f("em", 30.14), e("em", 30.14), f("sabrás", 31.48)),
        #   «em,» in «Después de esa lección, em, sabrás hacer frases…»
        mcut(e("lugar", 34.52), f("em", 35.46), e("em", 35.46), f("sobre", 37.46)),
        #   «em,» after «…preposiciones de lugar,»
        mcut(e("mochila", 62.16), f("em", 63.18), e("em", 63.18), f("que", 64.12)),
        #   «em,» in «esa mochila, em, que en la…»
        mcut(e("stoel", 128.54), f("y", 129.76), e("boven", 130.10), f("la", 131.48)),
        #   «Y el boven,» (restarted as «la palabra boven se usa cuando…»)
        (cut_from(e("estación", 168.10), f("si", 169.36), after=0.55), dip(173.76, 173.84)),
        #   THE JOIN: «Si quieres decir que una cosa está...» (les4.1 stops dead at 171.02) + les4.2's «Luego,»; the end
        #   is the frame in the stop closure between «Luego,» and «de» (the naast highlight comes on this jump)
        mcut(e("bij", 228.20), f("eh", 229.34), e("eh", 229.34), f("y", 229.94)),
        #   «Eh,» after «…la preposición bij.»
        mcut(e("naast", 231.28), f("y", 232.50), e("algunos", 232.86), f("y", 233.72)),
        #   «y en algunos,» (said twice)
        (cut_from(e("ambos", 235.64), f("eh", 236.92)), dip(237.20, 237.24)),
        #   «Eh,» in «…se puede usar ambos. Eh, entonces, la, la diferencia» (the end: the 37 dB dip before «entonces»)
        mcut(e("de", 243.74), f("eh", 245.00), e("y", 247.18), f("y", 249.40)),
        #   «Eh, y,» between «…al lado de.» and «y describe una posición más exacta.»
        (cut_from(e("cosa", 269.68), f("eh", 270.72)), dip(271.06, 271.14)),
        #   «Eh,» before «puede estar al lado…» (the end: the /p/ closure)
        mcut(e("deur", 290.26), f("eh", 292.00), e("la", 292.92), f("la", 293.94)),
        #   «eh, la,» in «de tas staat bij de deur, eh, la, la bolsa…»
        (cut_from(e("voor", 316.48), f("se", 317.56)), dip(318.64, 318.72)),
        #   «se usa, pues» → «La palabra voor | significa delante de…» (the end: the dip before «significa»)
        mcut(e("tegenover", 324.96), f("se", 326.84), e("se", 326.84), f("se", 327.24)),
        #   «se,» in «Y tegenover se, se usa…»
        (cut_from(e("normalmente", 328.42), f("mmm", 329.52)), dip(330.46, 330.54)),
        #   «mmm, los dos,» in «cuando normalmente, mmm, los dos, los dos objetos»
        mcut(e("objeto", 342.48), f("eh", 347.42), e("eh", 347.42), f("y", 348.86), after=0.55),
        #   «Eh,» before «y también existe la preposición aan.»; 0.55 s so slide 7 comes before the jump
        mcut(e("colgado", 386.58), f("tengo", 390.44), e("practicar", 392.58), f("tengo", 394.44), after=0.55),
        #   «Tengo un-- tengo aquí un pequeño ejercicio para practicar.» (false start); slide 8 before the jump
        mcut(e("tafel", 426.70), f("die", 428.26), e("hangt", 428.76), f("die", 434.38)),
        #   «Die jas hangt...» and the 5 s pause before she says it again
        mcut(e("hotel", 445.00), f("la", 446.38), e("hotel", 450.14), f("y", 457.28), after=0.55),
        #   «La autobús está al lado, naast het hotel.» (a slip + the answer again); slide 10 before the jump
        mcut(e("auto", 469.08), f("pero", 470.20), e("auto", 500.16), f("salvo", 501.10)),
        #   «Pero si quieres decir que vas en tren … sería op. No, dat is niet waar. … Okay, olvida esa segunda parte. …
        #    Se dice in de trein, in de bus, in de auto.» (a wrong rule, taken back)
        mcut(e("fiets", 509.86), f("eh", 512.00), e("eh", 512.00), f("para", 514.50)),
        #   «Eh,» between «Ik zit op de fiets.» and «para decir en la estación…»
        #   (not cut: «Y fíjate que aquí no se usa artículo. Para en la calle se dice en neerlandés op.» comes right after
        #    «…op straat.»: «aquí» is op straat, which has no article, and «en la calle» → op is right)
        mcut(e("ejemplo", 544.60), f("que", 545.58), e("estás", 545.64), f("que", 546.18)),
        #   «que estás,» (said twice)
        mcut(e("de", 551.68), f("de", 552.84), e("la", 553.54), f("de", 553.90)),
        #   «de, de la,» in «cerca de, de, de la, de la parada»
        (cut_from(e("neerlandés", 568.64), f("em", 570.04)), dip(570.55, 570.59)),
        #   «em,» in «…en neerlandés, em, cuando en español…» (the end: the dip before «cuando»)
        (cut_from(e("neerlandés", 575.14), f("mmm", 576.66)), dip(577.24, 577.34)),
        #   «mmm,» in «…en neerlandés, mmm, distinguimos…»
        (cut_from(e("horizontal", 595.94), f("mmm", 597.52)), dip(597.80, 597.86)),
        #   «Mmm,» before «por ejemplo, het ticket ligt op tafel…»
        (cut_from(e("grond", 607.34), f("la", 608.08)), dip(613.92, 614.00)),
        #   «La mapa está en el suelo porque está acostado, digamos. Eh, el ob--» (a slip + a false start)
        mcut(e("está", 620.62), f("mmm", 621.80), e("pues", 622.30), f("está", 623.40)),
        #   «mmm, pues,» in «cuando el objeto está, mmm, pues, está de pie» («objeto» runs into «está,»: the first
        #   «está» cannot go; the 31 dB dip at 620.77 is its /t/ closure)
        (cut_from(e("pie", 648.40), f("eh", 651.88), after=0.55), dip(652.24, 652.31)),
        #   «Eh,» before «y zitten…»; 0.55 s so slide 12 comes before the jump
        (cut_from(e("alguien", 671.48), f("o", 672.30)), dip(672.62, 672.64)),
        #   «o un,» in «cuando alguien o un, o un animal también» (the end: the 38 dB dip before the second «o»)
        mcut(e("eso", 688.42), f("eh", 689.30), e("staan", 692.08), f("puedes", 693.38)),
        #   «Eh, aquí tienes que elegir entre liggen o staan.» (wrong: liggen, staan or zitten; deck review)
        mcut(e("tafel", 717.10), f("em", 723.18), e("em", 723.18), f("sin", 724.60), after=0.55),
        #   «Em,» before «sin embargo…»; 0.55 s so slide 15 comes before the jump
        (cut_from(e("general", 726.44), f("em", 727.84)), dip(728.40, 728.48)),
        #   «em,» in «…en general, em, dónde está algo»
        (dip(752.54, 752.74), round(voice_start(f("de", 754.34)) - 0.30, 3)),
        #   «de qué estás, de qué es--» (false starts of «de qué está haciendo»)
        (cut_from(e("je", 759.96), f("eh", 761.88)), dip(762.18, 762.26)),
        #   «Eh,» before «y si preguntas, por ejemplo, waar ligt…»
        (cut_from(e("implica", 785.20), f("em", 786.64)), dip(786.84, 786.94)),
        #   «em,» in «implica, em, que está de pie»
        mcut(e("pie", 787.32), f("o", 787.98), e("mmm", 788.60), f("que", 789.74)),
        #   «o que, mmm,» (false start of «que asumes que ese hombre está de pie»)
        (cut_from(e("ticket", 796.66), f("mmm", 797.38), after=0.15), round(voice_start(f("esté", 799.86)) - 0.30, 3)),
        #   «mmm,» and the 1.9 s after it in «Es probable que el ticket, mmm, esté acostado» (the start: the 15–19 dB
        #   silence after the /t/ of «ticket,»)
        (dip(833.70, 833.78), round(voice_start(f("en", 835.60)) - 0.30, 3)),
        #   «en,» in «y luego en, en la página después» (the start: the tail of «luego»)
        (cut_from(e("después", 836.24), f("en--", 837.14), after=0.55), dip(840.20, 840.26)),
        #   «en-- y luego en la vía después, eh,» (said twice; the end: the /p/ closure of «puedes»)
        mcut(e("respuestas", 841.70), f("em", 843.52), e("em", 843.52), f("entonces", 844.28), after=0.55),
        #   «Em,» before «entonces, esta fue la lección.»; 0.55 s so slide 22 comes before the jump
        (cut_from(e("ellas", 855.08), f("em", 856.62)), dip(856.96, 857.02)),
        #   «Em,» before «y nos vemos en la próxima.»
    ]
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
        if db(grid(a)) > QUIET or db(grid(b)) > QUIET:
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice", file=sys.stderr)
        if b <= a:
            print(f"  manual cut {a:.2f}–{b:.2f} IS EMPTY", file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {e("ejercicio", 407.84): "«Puedes pausar el vídeo por un momento para hacer el ejercicio.» (slide 8)",
              e("vez", 695.20): "«Puedes pasar el vídeo un momento, otra vez.» (slide 13)"}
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
                s0, e0 = max(ve + 0.35, sound_end(a["end"]) + 0.25), vs - 0.30   # keeps ~0.65 s of real silence
                #   (and ≥ 0.25 s after a final /s/ or /t/ release: a slide that comes with the jump is not late)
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

    def mid(prev_end, next_start):
        """slide change in a silence too short for change(): its middle, after any final /s/"""
        ve, vs = sound_end(prev_end), voice_start(next_start)
        return round(max(ve + 0.03, (ve + vs) / 2), 2)

    def answers(next_start):
        """answer slide (Nakijken): ~0.35 s before she starts correcting (the pause stays on the question slide)"""
        return round(voice_start(next_start) - 0.35, 2)

    def piece_start(t):
        """the frame-grid start of the kept piece that starts at t (a slide that comes with a jump)"""
        return grid(min((a for a, b in keep), key=lambda a: abs(a - t)))

    # ---- slides (source time of the change) ----
    S = {
        2: change(e("lugar", 12.18), f("ya", 13.36)),                 # «…las preposiciones de lugar.» → «Ya las has
                                                                      #   aprendido…» (the cover ends with the topic sentence)
        3: change(e("neerlandés", 51.94), f("empezamos", 56.36)),     # «…de personas y objetos en neerlandés.» → «Empezamos
                                                                      #   con un breve repaso…»
        4: change(e("achter", 96.02), f("las", 101.28)),              # «Achter.» → «Las preposiciones op y boven…»
        5: change(e("cosa", 155.92), f("em", 162.74)),                # «…encima de otra cosa.» → «Em, algunas preposiciones
                                                                      #   más.»
        6: change(e("informatiepunt", 220.40), f("también", 226.06)), # «De reizigers staan rond het informatiepunt.» →
                                                                      #   «También existe en neerlandés la preposición bij.»
        7: change(e("objeto", 342.48), f("y", 348.86)),               # «…del otro objeto.» → «y también existe la
                                                                      #   preposición aan.» (before the jump of the «Eh» cut)
        8: change(e("colgado", 386.58), f("tengo", 394.44)),          # «Aan se usa cuando algo está colgado.» → «Tengo aquí
                                                                      #   un pequeño ejercicio…» (before the jump)
        9: answers(f("y", 411.66)),                                   # after the pause: «Y vamos a ver las respuestas
                                                                      #   juntos.»
        10: change(e("hotel", 445.00), f("y", 457.28)),               # «De bus staat naast het hotel.» → «Y también hay
                                                                      #   algunas combinaciones fijas…» (before the jump)
        11: change(e("bushalte", 558.26), f("para", 565.80)),         # «Ik ben bij de bushalte.» → «Para describir una
                                                                      #   ubicación…»
        12: change(e("pie", 648.40), f("y", 652.34)),                 # «…se mantiene de pie.» → «y zitten…» (before the jump)
        13: change(e("silla", 681.18), f("aquí", 686.08)),            # «…en la silla.» → «Aquí tengo un breve ejercicio…»
        14: answers(f("y", 698.28)),                                  # after the pause: «Y aquí tienes las respuestas.»
        15: change(e("tafel", 717.10), f("sin", 724.60)),             # «De zonnebril ligt op tafel.» → «sin embargo, si
                                                                      #   quieres preguntar en general…» (before the jump)
        16: change(e("neerlandés", 817.20), f("si", 823.60)),         # «…de la persona en neerlandés.» → «Si quieres
                                                                      #   practicar un poquito más…»
        17: mid(e("ejercicios", 827.28), f("donde", 828.42)),         # «…dos ejercicios» → (exercise 3, second half); the
                                                                      #   /s/ of «ejercicios» runs to ~828.26 and «donde»
                                                                      #   starts 828.36: the middle of that 0.1 s
        20: change(e("rellenar", 829.74), f("la", 830.82)),           # «donde tienes que rellenar» → «la preposición
                                                                      #   correcta» (exercise 4)
        18: change(e("después", 836.24), f("puedes", 840.22)),        # «…en la página después,» → «puedes encontrar las
                                                                      #   respuestas.» (before the jump). Render QA: she
                                                                      #   never corrects exercises 3 and 4, so only ONE
                                                                      #   answers page (the first, Nakijken 3) is shown,
                                                                      #   while she says where the answers are; Ejercicio 4
                                                                      #   stays up through «y luego en la página después».
                                                                      #   Slides 19 and 21 are not shown in the video.
        22: change(e("respuestas", 841.70), f("entonces", 844.28)),   # «…las respuestas.» → «entonces, esta fue la
                                                                      #   lección.» (before the jump)
        23: change(e("ayudado", 848.00), f("no", 850.04)),            # «…que te haya ayudado.» → «No olvides hacer esos
                                                                      #   ejercicios…»
    }
    HL = {
        2: [(f("ya", 13.36) - LEAD, "obj1"),                 # «Ya las has aprendido en una lección anterior y en esta lección,
                                                              #   pues vamos a repasarlas y también ponerlas en contexto…»
            (f("después", 28.06) - LEAD, "obj2"),            # «Después de esa lección, sabrás hacer frases sencillas…»
            (f("y", 42.08) - LEAD, "obj3"),                  # «y sabrás decir dónde está una persona o una cosa, un objeto,»
            (f("y", 47.34) - LEAD, "obj4")],                 # «y sabrás hacer preguntas sobre la ubicación…»
        3: [(f("tomamos", 60.68) - LEAD, "op"),              # (before: «Empezamos con un breve repaso de esas preposiciones.»,
                                                              #   plain) «Tomamos como ejemplo esa mochila … Se usa aquí op.»
            (f("luego", 74.44) - LEAD, "onder"),             # «Luego, para decir que está debajo de, se dice onder…»
            (f("para", 82.14) - LEAD, "voor"),               # «Para decir que está delante de la silla…»
            (f("y", 89.48) - LEAD, "achter")],               # «Y para decir que está detrás de algo…»
        4: [(f("pues", 111.02) - LEAD, "regel"),             # (before: «Las preposiciones op y boven … ¿cuál es la diferencia
                                                              #   exactamente?», plain) «Pues op se usa cuando una cosa está
                                                              #   encima de otra. Hay, eh, contacto físico entre los dos objetos.»
            (f("por", 120.32) - LEAD, "op"),                 # «Por ejemplo, con, con la mochila … de tas ligt op de stoel.»
            (f("la", 131.48) - LEAD, "regel"),               # «la palabra boven se usa cuando una cosa está más alta que la
                                                              #   otra, pero no necesariamente hay contacto.» (on the jump)
            (f("como", 139.94) - LEAD, "boven")],            # «Como aquí en esta imagen, het bord hangt boven de deur. …
                                                              #   Entonces, eso es boven, que algo está encima de otra cosa.»
        5: [(f("de", 173.84) - LEAD, "naast"),               # (before: «Em, algunas preposiciones más. Aquí tengo algunos
                                                              #   ejemplos en la estación.», plain) «de tas staat naast het
                                                              #   bankje…» (on the jump of the join)
            (f("para", 184.48) - LEAD, "tegenover"),         # «Para decir que algo está en frente de otra cosa, se usa
                                                              #   tegenover…»
            (f("y", 197.36) - LEAD, "rond")],                # «Y en la última imagen, de reizigers staan rond…»
        6: [(f("es", 240.02) - LEAD, "naast"),               # (before: «También existe … bij. y parece un poco al naast … Eh,
                                                              #   entonces, la, la diferencia exacta», plain) «es que, pues el
                                                              #   naast se puede traducir directamente como al lado de…» (she
                                                              #   runs «es que, pues» together: the lead goes before «es»)
            (f("y", 261.82) - LEAD, "bij"),                  # «Y el bij, eh, describe una posición más general…» (and its
                                                              #   example «de tas staat bij de deur»)
            (f("la", 315.80) - LEAD, "voor"),                # «La palabra voor | significa delante de…»
            (f("y", 324.84) - LEAD, "tegenover")],           # «Y tegenover | se usa cuando normalmente…»
        7: [(f("eso", 352.16) - LEAD, "regel"),              # (before: «y también existe la preposición aan.», plain) «Eso, eh,
                                                              #   generalmente va con el verbo hangen, eh, estar colgado.»
            (f("por", 358.46) - LEAD, "jas"),                # «Por ejemplo, hangt aan. De jas hangt aan de kapstok…»
            (f("o", 376.80) - LEAD, "e2"),                   # «O, por ejemplo, eh, het schilderij hangt aan de muur…»
            (f("aan", 384.70) - LEAD, "regel")],             # «Aan se usa cuando algo está colgado.»
        9: [(f("het", 414.46) - LEAD, "q1"),                 # (before: «Y vamos a ver las respuestas juntos.», plain)
            (f("dus", 417.46) - LEAD, "nota"),               # «Dus, si estás hablando que algo está sobre la mesa … siempre
                                                              #   es op. Si hay contacto físico entre el objeto y la mesa.»
            (f("op", 426.26) - LEAD, "q1"),                  # «Op de tafel.»
            (f("die", 434.38) - LEAD, "q2"),                 # «Die jas hangt aan de kapstok.» (on the jump)
            (f("de", 438.20) - LEAD, "q3"),
            (f("de", 443.06) - LEAD, "q4")],
        10: [(f("eh", 460.98) - LEAD, "in"),                 # (before: «Y también hay algunas combinaciones fijas en
                                                              #   neerlandés.», plain) «Eh, si, por ejemplo, quieres decir que
                                                              #   estás en el tren … se usa in. In de trein…»
             (f("salvo", 501.10) - LEAD, "op"),              # «Salvo si quieres decir que estás en la bicicleta … op straat.»
                                                              #   (on the jump of the wrong-rule cut)
             (f("y", 535.96) - LEAD, "bij")],                # «Y, por ejemplo, si estás esperando en la parada del autobús …
                                                              #   Ik ben bij de bushalte.» (on the jump)
        11: [(f("liggen", 582.94) - LEAD, "liggen"),         # (before: «Para describir una ubicación … de la posición del
                                                              #   objeto.», plain) «Usamos liggen, que significa, eh, estar
                                                              #   acostado,» (the liggen card's header)
             (f("staan", 586.44) - LEAD, "staan"),           # «staan, que es como estar de pie,» (the staan card's header)
             (f("y", 588.92) - LEAD, None),                  # «y zitten, estar sentado.» (no zitten card here: plain)
             (f("liggen", 591.88) - LEAD, "liggen"),         # «Liggen se usa cuando algo está tumbado…»
             (f("por", 597.84) - LEAD, "l1"),                # «por ejemplo, het ticket ligt op tafel…» (on the jump)
             (f("o", 604.76) - LEAD, "l2"),                  # «O de plattegrond ligt op de grond.»
             (f("el", 614.04) - LEAD, "liggen"),             # «el objeto entonces está sobre una superficie plana.» (on the
                                                              #   jump)
             (f("staan", 619.16) - LEAD, "staan"),           # «Staan se usa cuando el objeto | está de pie…»
             (f("por", 626.14) - LEAD, "s1"),                # «Por ejemplo, de koffer staat naast de deur…»
             (f("o", 639.86) - LEAD, "s2"),                  # «O de bus staat voor het station…»
             (f("entonces", 646.58) - LEAD, "staan")],       # «Entonces, el objeto se mantiene de pie.»
        12: [(f("y", 652.34) - LEAD, "regel"),               # «y zitten, eh, normalmente se usa para personas y animales.»
             (f("por", 656.46) - LEAD, "z1"),                # «Por ejemplo, de reiziger zit op de stoel…»
             (f("eh", 664.38) - LEAD, "z2"),                 # «Eh, o hij zit op de bank…»
             (f("se", 670.26) - LEAD, "regel"),              # «Se usa entonces cuando alguien o un, o un animal también,»
             (f("por", 674.50) - LEAD, "z3")],               # «por ejemplo, de kat zit op de stoel…»
        14: [(f("de", 701.50) - LEAD, "l1"),                 # (before: «Y aquí tienes las respuestas.», plain)
             (f("de", 704.16) - LEAD, "l2"),
             (f("de", 706.80) - LEAD, "l3"),
             (f("de", 709.94) - LEAD, "l4"),
             (f("de", 712.54) - LEAD, "l5"),
             (f("de", 715.70) - LEAD, "l6")],
        15: [(f("sin", 724.60) - LEAD, "regel"),             # «sin embargo, si quieres preguntar en general, dónde está
                                                              #   algo … ahí sí se usa el verbo zijn. … el verbo general para
                                                              #   ser o estar en neerlandés.» (the regel card's «Waar is…? =
                                                              #   pregunta general»; on the jump: the slide opens in it)
             (f("para", 740.74) - LEAD, "w0"),               # «Para preguntar dónde estás, se dice waar ben je? …»
             (f("y", 762.30) - LEAD, "regel"),               # «y si preguntas, por ejemplo, waar ligt o waar zit la cosa,
                                                              #   eh, es una pregunta más específica.» (on the jump)
             (f("por", 771.32) - LEAD, "w1"),                # «Por ejemplo, si dices waar zit de reiziger…»
             (f("o", 780.60) - LEAD, "w2"),                  # «O waar staat de man…»
             (f("waar", 793.40) - LEAD, "w3"),               # «Waar ligt het ticket?…»
             (f("entonces", 808.52) - LEAD, "regel")],       # «Entonces, en resumen, … el verbo también indica la posición…»
        23: [(f("no", 850.04) - LEAD, "ejercicios"),         # «No olvides hacer esos ejercicios»
             (851.80, "frases"),                             # «y | practicar con las preposiciones y hacer frases con
                                                              #   ellas.» («ejercicios» runs into «y»: the first silence is
                                                              #   the 33–37 dB gap after it, 851.78–851.82)
             (f("y", 857.10) - LEAD, None),                  # «y nos vemos en la próxima.» (the subtitle: plain)
             (f("chao", 859.58) - LEAD, "chao")],            # «Chao.»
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
            #   (words in a cut are not heard)
            if dt < 0.1 or (silent and dt < 0.5) or k in OPEN_IN_HL:
                shots.append({"t": t, "img": f"slide-{k:02d}--{hl[0][1]}.png", "layout": "slot", "k": k})
                print(f"  slide {k} opens in {hl[0][1]} (dt {dt:.2f} s{', silent' if silent else ''})", file=sys.stderr)
                hl = hl[1:]
            else:
                shots.append({"t": t, "img": f"slide-{k:02d}.png", "layout": "slot", "k": k})
        else:
            shots.append({"t": t, "img": f"slide-{k:02d}.png", "layout": "slot", "k": k})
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
        if q is None:                                 # the /s/ decays straight into the next word (656.30–656.46): its
            c = []                                    # quietest point above 3.5 kHz before the next voice onset
            for i in range(21):
                if db(t + i * 0.01) > QUIET:
                    break
                c.append(t + i * 0.01)
            c = c[:-1] if len(c) > 1 else c           # not on the very frame where the voice rises
            q = min(c, key=hiss) if c else None
            if q is not None and hiss(q) > hiss(t) - 3:
                q = None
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
    for s in shots:                                   # slide changes must land in silence, after any final /s/ (or on
        if "k" not in s:                              # a jump cut), where they really are after the moves above
            continue
        k, t = s.pop("k"), s["t"]
        on_cut = any(abs(t - grid(a)) < 1e-6 for a, b in keep)
        print(f"  slide {k:2d} at {t:7.2f} ({db(t):.0f} dB, {hiss(t):.0f} dB > 3.5 kHz{', on a jump' if on_cut else ''})",
              file=sys.stderr)
        if not on_cut and (db(t) > QUIET or hiss(t) > HISS):
            print(f"  slide {k} change at {t:.2f} is on voice / hiss", file=sys.stderr)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if db(s["t"]) > QUIET and not any(abs(s["t"] - grid(a)) < 1e-6 for a, b in keep):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({db(s['t']):.0f} dB)", file=sys.stderr)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m8-src/m8l4.mov", "slides": "../../.raw/render-m8l4",
            "out": "../../.raw/out/Modulo 8 - Leccion 4.mp4",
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
