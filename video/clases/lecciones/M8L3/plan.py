#!/usr/bin/env python3
"""Edit plan of M8 L3 «Scheidbare werkwoorden» from the transcript (Scribe, word times on the source's time base).
   python3 -I lecciones/M8L3/plan.py .raw/m8-src/m8l3.scribe.json > lecciones/M8L3/plan.json   (from video/clases)
Source = ../../.raw/m8-src/m8l3.mov: 1280×720, a real 30 fps (22008 frames, 733.6 s), ALREADY lip-synced and joined
(les3, one part, audio delayed 0.36 s), so D = 0 and T0 = 0 here. Energy from the source (cache m8l3.a16.raw next to it).
Deck: the fixed 18-slide version (old 16 «Wat heb je geleerd?» removed; exercise 2 split into 11–14).
Rules (PLAYBOOK.md §2 + Rida): no full-camera shots (cover only on slide 1 until the topic sentence ends: «…sobre los
verbos separables o, en neerlandés, scheidbare werkwoorden.»); the card / row / objective being read is highlighted
(LEAD s before the word; on a filler-cut jump with silence before the cut, 0.25 s before the cut; the plain slide when nothing specific is said: title and subtitle, a recap of several cards,
an unkeyed side card); slides change in the silence 0.15–0.4 s after the last word about the previous slide (0.25 s;
0.15 s when the silence is short), measured after the real end of the sound (voice end on the energy curve, then any
final /s/ still running above 3.5 kHz: HISS), except the answer slides (Nakijken: 7, 12, 14, 16), which arrive ~0.35 s
before she starts correcting, so the task and its pause show the exercise without answers. A change that falls in the
last 0.2 s kept before a jump cut waits for the cut (the new slide comes with the jump, 0.30 s before she speaks).
Silences over 1.3 s → ~0.65 s of real silence (voice end / start on the energy curve, QUIET dB; 0.35 s after the voice
+ 0.30 s before the next word), checked at the frame-grid time where lesson_video.py really cuts. No DRILL: she never
asks the student to repeat anything in this lesson (grammar: the conjugations and examples are explained).
The student's time: «Puedes pausar el vídeo por un momento.» (slide 6) is followed by 5.42 s → cut to 3.5 s; «Luego dos
frases más para practicar.» (13, 3.90 s) → 3.5 s; «Aquí tienes dos frases.» (11, 2.92 s) and «…formar una frase correcta
con el verbo separable.» (15, 3.24 s) are kept whole (≤ 3.8 s). She says «pausa» only on 6, but each of these is the
only beat between the task and the answers, and the slide shows the exercise without answers during it (as in M8 L1).
Removed by hand (all between silences, cut points on the energy curve, dB printed at the frame grid; `manual` in main()):
  · 58.60–66.81 (slide 3): the failed take «En la última lección hemos aprendido el verbo komen, llegar, ah, fuck,
    venir.»; the retake «En la última lección has aprendido el verbo komen, venir,» stays.
  · 84.13–86.32 (3): the filler «Eh,» alone between sentences.
  · 127.50–128.70 (4): false start «Eh, tom--» before «empezamos con el ejemplo de instappen.» (ends at 31 dB, the dip
    before «empezamos»).
  · 157.74–164.60 (4): «Para jij, u, hij y zij, se agrega la P y luego el prefijo.» (wrong: the t is added) → «Ik stap
    in. | Entonces, u stapt in, hij stapt in.»
  · 186.40–187.50 (4): «Eh,» at the start of «Eh, y aquí también…».   · 233.51–235.70 (5): «eh,» alone in «Por ejemplo,
    eh, con instappen:».   · 281.00–282.73 (6): self-correction «Aquí tengo algunos--».   · 353.12–354.13 (8): «Eh,» at
    the start of «Eh, pero existen diferentes estructuras.»
  · 356.50–366.45 (8 → 9): the first take «Por ejemplo, si usas el imperativo, eh...» (slide 9 comes with the jump).
  · 374.89–379.36 (9): «Eh,» alone + false start «pero el--» → «…o hij. | Entonces el verbo viene primero…».
  · 387.00–387.70 (9): «Eh,» before «por ejemplo: Kom op tijd aan.»   · 390.04–394.04 (9): false start «Y recuerda que
    para formar el infini--».   · 399.85–401.06 (9): «Eh,» before «Kom op tijd aan.»
  · 421.80–438.47 (10): two failed takes «Y ahí el verbo modal va conjugado y el verbo separable queda en infinitiva. Y
    ahí el verbo modal va conjugado y el ve--»; the clean «y ahí … queda en infinitivo.» stays (regel lights on the jump).
  · 463.71–466.01 (10): «Eh,» alone between sentences.
  · Not a slip: answer 1 on slide 12, «Wij stoppen … Stoppen es el verbo básico» in Scribe, is «stappen» by the vowel
    formants (/ɑ/, as her other «stappen», not the /ɔ/ of «Kom» / «morgen»), so it stays whole with r1 lit.
  · 531.95–533.27 (14): «Eh,» at the start of «Eh, esas frases…».   · 548.33–549.33 (14): repetition «va, va al final».
    · 551.91–553.04 (14): «Eh,» at the start of «Eh, y la segunda frase:» (r4 lights on the jump).
  · 569.11–576.06 (14 → 15): false start «Para hac--» (with the 6.9 s before it; slide 15 comes 0.30 s before the jump).
  · 580.40–580.83 (15): repetition «en esta, en esta lección».
  · 620.80–634.03 (16 → 17): «Aquí son todas frases con un verbo modal y el verbo separable no se separa, entonces.»
    (wrong: frase 1, «Kom je om drie uur aan?», has no modal); the exercise ends at «Otra vez, entonces, queda juntos.»
  · 647.99–649.50 (17): «Eh,» at the start of «Eh, primero está el sujeto…».   · 698.40–698.80 (17): the slip «En,» in
    «…ni se conjuga. En, por ejemplo:».
  The filler cuts keep ~0.6 s after the previous sentence and end in the dip just before the next word (≤ 31 dB).
  Not cut (not clean: no silence around them): «pero con es-- con ese prefijo» (78.8–79.4: the first «con» runs out of
  «pero» at ≥ 38 dB), «lo-los verbos» (139.0), «un, un verbo modal» (535.7–536.6: «tienen un,» and «un verbo» are both
  continuous), «en una oración, en una frase principal, en una oración principal» (641.4–645.7: «principal, en una
  oración» runs on at ≥ 50 dB), «va en la, la forma de ik» (670.9–672.2: «en la,» and «la forma» run on; the second
  «la» could only go with the /f/ of «forma»), the fillers inside sentences («esos verbos, eh, se separa», «aquí, eh, va
  de la misma manera», «y otro ejemplo, eh, subir», «infinitivo. Eh, no cambia» (runs into «no»), «Eso significa, eh,
  que», «un repaso, eh, sobre», «básico, eh, va en la»). The rest is her content («existe de un verbo básico», «queda
  juntos», «Cuando se conjuga esos verbos»: oral Spanish, not errors).
Deck keys used: 2 obj1 (opens in it: the gap before «En esta lección vas a aprender…» is cut), obj2, obj3 · 3 plain for
«Pues, ¿qué es un verbo separable exactamente?», nl («Los verbos separables en neerlandés se llaman scheidbare
werkwoorden»), def («y existe de un verbo básico y un prefijo, y ese prefijo da un nuevo significado al verbo.»), plain
for «Te voy a dar un ejemplo.», komen, aankomen, in («y otro ejemplo, eh, subir … instappen»), uit, over, def
(«Entonces, aquí cada vez tiene ese mismo verbo básico … da otro significado al verbo. Y ahora es otro verbo,»), plain
for «entonces: instappen, uitstappen, overstappen.» (the three cards) · 4 plain for «Cuando se conjuga esos verbos, eh,
se separa el verbo básico y el prefijo.» (the EL TRUCO card, not keyed), instappen (from «empezamos», on the jump),
aankomen (from «Tomamos como otro ejemplo aankomen») · 5 plain for «¿Cómo se usa correctamente en una frase, entonces?»,
regel, z1 («Por ejemplo, con instappen: ik stap de bus in.»), pos («Entonces, el verbo está en la segunda posición …
al final va el prefijo, que es in.»), z1 («Ik stap de bus in.»), z2 · 6 plain (task + pause) · 7 plain for «Y aquí
tienes las respuestas.», q1–q4 · 8 plain («Ahora sabes … pero existen diferentes estructuras.») · 9 regel (opens in it,
on the jump: «Por ejemplo, si usas el imperativo, se pierde el sujeto … también va completamente al final.»), z1, ik
(«y recuerda que para formar el imperativo … siempre se usa la forma de ik.»), z1 («Kom op tijd aan. Primero el
verbo…») · 10 plain for «Y para frases que tienen un verbo modal, recuerda esos verbos modales que son moeten, kunnen,
zullen, mogen y willen.» (the subtitle), regel (on the jump: «y ahí el verbo modal va conjugado…»), z1 (from «Por
ejemplo: Je moet op tijd aankomen.») · 11 plain (task + its 2.9 s) · 12 plain for «Y luego las respuestas.», r1 («Wij
stappen morgen in Rotterdam over. Se separa…»), r2 · 13 plain (task + its 3.5 s) · 14 plain for «Y aquí tienes las respuestas. Esas frases, eh,
ambas tienen un, un verbo modal.» (both rows), r3, r4 · 15 plain (task + its 3.2 s) · 16 s1 (opens in it: «Entonces, a
la pregunta: Kom je om drie uur aan?»), s2, s3 · 17 plain for «Un breve resumen…», res1, res2, res3 · 18 plain for «Esta
fue la lección. Espero que te haya gustado, que te haya ayudado.», oefenen («No olvides practicar y si quieres practicar
más, puedes volver a hacer los ejercicios»), volgende («y nos vemos en la próxima.»), doei («Chao.»). The side cards
with no key (4, 6, 7, 8, 10–17) are part of the plain slide.
Highlights / slide changes never fall inside a word: a highlight still on voice moves to the middle of the next
silence (and off the tail of a final /s/); a change up to 0.2 s after a jump cut (or inside a cut) goes on the cut,
and one up to 0.2 s before a cut waits for the next piece. A slide starts directly in its first highlight state when
that highlight would come < 0.1 s after it, or < 0.5 s after it with no word in between (no plain flash).
Every deck slide is talked about (none skipped)."""
import json, os, re, subprocess, sys
import numpy as np

D = 0.0                     # the source is already in lip sync (les3 audio delayed 0.36 s when it was joined)
T0 = -D                     # source AUDIO time at the source's t = 0
START, END = 5.20, 728.95   # «Hoi» 5.46 (voice from ~5.45, digital silence before); «Chao.» voice ends ~728.75 (digital
                            #   silence after; the source ends 733.60)
LEAD = 0.3
QUIET = 30                  # gated audio (as M8 L2): pauses are 0 dB, her soft phrase endings 25–40 dB run on
                            #   above 30, so the ~0.65 s of silence is measured after the real tail of the word
HISS = 8                    # dB above 3.5 kHz: the room is digital silence here, a final /s/ at 10–45 dB

# No repetition drills in this lesson: she never asks the student to repeat (the conjugations of slide 4 and the
# example sentences are explained, not drilled), so every gap follows the normal rule.
DRILL = []


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüéáíóúñ'-]", "", x["text"].lower()).strip("-")
    return [x for x in w if START <= x["start"] <= END]


def energy(raw):
    """dB of the voice in 20 ms windows (Scribe word ends can be ~0.3–0.8 s early: snap cuts to real silence), and the
    same above 3.5 kHz (a final /s/ is quiet broadband but runs on up there)"""
    cache = os.path.join(os.path.dirname(raw), "m8l3.a16.raw")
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
    """a word Scribe starts in silence (> 0.3 s before any voice) starts at the voice onset. The walk back to the onset
    stops only at 3 quiet windows in a row, and the 0.4 s before it may hold 1–2 loud windows (a click or breath)"""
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
    db, hiss = energy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "m8l3.mov"))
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

    # ---- manual cuts (source time) ----
    eh401 = (round(voice_end(e("ik", 399.2, 399.3)) + 0.6, 2), 401.06)
    manual = [
        mcut(e("ejemplo", 57.9, 58.0), f("en", 59.1, 59.2), e("venir", 64.1, 64.2), f("en", 67.1, 67.2)),
        #   slide 3: the failed first take «En la última lección hemos aprendido el verbo komen, llegar, ah, fuck,
        #   venir.» (merges with the 2.7 s after it) → «Te voy a dar un ejemplo. | En la última lección has aprendido
        #   el verbo komen, venir,»
        mcut(e("significado", 83.1, 83.2), f("eh", 85.6, 85.7), e("eh", 85.6, 85.7), f("y", 86.6, 86.7)),
        #   slide 3: the filler «Eh,» alone between sentences (a drawn-out 0.7 s at ~42 dB, digital silence around it)
        (127.50, 128.70),
        #   slide 4: the false start «Eh, tom--» before «empezamos con el ejemplo de instappen.» Silence before it (the
        #   cut starts at 127.50, after a breath, ~0.65 s after «prefijo.»); «tom--» runs on at ~31 dB into «empezamos»
        #   (voice from ~128.74): the cut ends on the frame 128.700, the lowest point
        (mcut(e("in", 157.3, 157.4), f("para", 158.6, 158.7), e("prefijo", 163.8, 163.9), f("entonces", 164.9, 165.0))[0],
         164.60),
        #   slide 4: «Para jij, u, hij y zij, se agrega la P y luego el prefijo.» (wrong: the T is added) → «Ik stap in. |
        #   Entonces, u stapt in, hij stapt in.» «Entonces,» is soft (≤ 42 dB, voice from ~164.90), so the cut ends by
        #   hand 0.30 s before it
        (round(voice_end(e("llegar", 185.4, 185.5)) + 0.6, 2), 187.50),
        #   slide 4: the filler «Eh,» alone at the start of «Eh, y aquí también, eh, para encontrar la forma de ik…»
        #   (silence before; 12–17 dB at 187.48–187.52 before «y», voice from ~187.53)
        mcut(e("ejemplo", 232.7, 232.8), f("eh", 233.9, 234.0), e("eh", 233.9, 234.0), f("con", 235.9, 236.0)),
        #   slide 5: the filler «eh,» alone between silences in «Por ejemplo, eh, con instappen:» (1 s at ~40 dB)
        (281.00, 282.73),
        #   slide 6: self-correction «Aquí tengo algunos--» → «Vamos a practicar un poquito con esto. | aquí tengo
        #   algunas frases para ti…» («esto.» runs into «Aquí» with a 10–12 dB dip at 280.98–281.00; «algunos--» trails
        #   off to ~282.66; 0.2 s kept before «aquí», as she runs on in the raw)
        (round(voice_end(e("presente", 352.2, 352.3)) + 0.6, 2), 354.13),
        #   slide 8: the filler «Eh,» alone at the start of «Eh, pero existen diferentes estructuras.» (silence before;
        #   19–23 dB at 354.08–354.14, before «pero»)
        mcut(e("estructuras", 355.3, 355.4), f("por", 358.5, 358.6), e("eh", 361.8, 361.9), f("por", 366.7, 366.8),
             after=0.5),
        #   slide 8 → 9: the first take «Por ejemplo, si usas el imperativo, eh...» (the «eh...» drawn out to ~362.6;
        #   merges with the 4.9 s after it); 0.5 s kept after «estructuras.» (its /s/ runs to ~356.34). Slide 9 comes
        #   with the jump, 0.30 s before the clean take «Por ejemplo, si usas el imperativo, se pierde el sujeto.»
        (round(voice_end(e("hij", 373.9, 374.0)) + 0.6, 2), 379.60),
        #   slide 9: the filler «Eh,» alone (0.8 s at 40 dB, silence around it) + the false start «pero el--» → «…ese ik o
        #   jij o hij. | Entonces el verbo viene primero, el verbo básico…» («el--» fades to 23 dB at 379.36, the frame
        #   379.367, before «entonces»). A second «eh» follows at 379.38–379.60 (48–56 dB; Scribe hears it in the render),
        #   so the cut ends at 379.60, the frame of the 23–34 dB dip right before «entonces» (379.63) — render QA
        (387.00, 387.70),
        #   slide 9: the filler «Eh,» at the start of «Eh, por ejemplo: Kom op tijd aan.» (the breathy 21–27 dB tail of
        #   «final.» runs to ~386.96, so the cut starts at 387.00, 7 dB; 12 dB at 387.70 before «por»)
        mcut(e("aan", 389.7, 389.8), f("y", 390.9, 391.0), e("infini", 392.6, 392.7), f("y", 394.3, 394.4)),
        #   slide 9: false start «Y recuerda que para formar el infini--» → «y recuerda que para formar el imperativo…»
        eh401,
        #   slide 9: the filler «Eh,» alone before «Kom op tijd aan.» (silence before; 14 dB at 401.06, the /k/ closure)
        mcut(e("willen", 421.1, 421.2), f("y", 422.8, 422.9), e("ve", 434.6, 434.7), f("y", 438.8, 438.9)),
        #   slide 10: «Y ahí el verbo modal va conjugado y el verbo separable queda en infinitiva. Y ahí el verbo modal va
        #   conjugado y el ve--» (two failed takes; merges with the 4 s after them) → the clean «y ahí el verbo modal va
        #   conjugado y el verbo separable queda en infinitivo.»
        mcut(e("conjuga", 462.9, 463.0), f("eh", 465.1, 465.2), e("eh", 465.1, 465.2), f("luego", 466.3, 466.4)),
        #   slide 10: the filler «Eh,» alone between sentences (silence around it)
        #   (slide 12: answer 1 «Wij stappen morgen in Rotterdam over. Se separa, entonces. Stappen es el verbo básico,
        #   over es el prefijo.» stays whole: Scribe writes «stoppen», but the stressed vowel is /ɑ/ (F1 ~620–720 Hz,
        #   F2 ~1050–1500 Hz, as her «stappen» at 105.2 / 174.6 / 310.3), not the /ɔ/ of her «Kom» / «morgen» (F1
        #   ~500–570, F2 ~850–960). Its silences follow the normal gap rule.)
        (round(voice_end(e("respuestas", 530.6, 530.7)) + 0.6, 2), 533.27),
        #   slide 14: the filler «Eh,» at the start of «Eh, esas frases, eh, ambas tienen…» (silence before; a 15 dB dip at
        #   533.26 before «esas»)
        mcut(e("separa", 547.2, 547.3), f("va", 549.0, 549.1), e("va", 549.0, 549.1), f("va", 549.4, 549.5),
             after=0.6, before=0.10),
        #   slide 14: repetition «va, va al final» → «Y en este caso no se separa, | va al final de la frase…» (8–14 dB at
        #   549.30–549.38 before the second «va»)
        (round(voice_end(e("infinitivo", 551.1, 551.2)) + 0.6, 2), 553.04),
        #   slide 14: the filler «Eh,» at the start of «Eh, y la segunda frase:» (silence before; 21 dB at 553.04)
        (mcut(e("uitstappen", 568.0, 568.1), f("para", 575.4, 575.5), e("hac", 575.6, 575.7), f("para", 576.1, 576.2),
              after=0.55)[0], 576.06),
        #   slide 15: false start «Para hac--» (merges with the 6.9 s before it; «hac--» trails on at 36–48 dB to
        #   ~576.00, so the cut ends by hand on the frame 576.067, 10–15 dB, just before «para»); 0.55 s kept after the voice of «…uitstappen?» so slide 15 comes 0.30 s before the jump, ~0.34 s before she speaks
        (580.40, 581.167),
        #   slide 15: repetition «en esta, en esta lección» → «hasta ahora | en esta lección» (9 dB at 580.40 after
        #   «ahora»; the first «esta,» drags on at 40–45 dB to 581.10, so the cut ends on the 16–22 dB dip at 581.167,
        #   just before the second «en» at 581.21 — render QA)
        (621.16, mcut(e("juntos", 620.3, 620.4), f("aquí", 621.2, 621.3), e("entonces", 627.8, 627.9),
                      f("un", 634.3, 634.4))[1]),
        #   slide 16 → 17: «Aquí son todas frases con un verbo modal y el verbo separable no se separa, entonces.» (wrong:
        #   frase 1, «Kom je om drie uur aan?», has no modal; merges with the 6 s after it). Exercise 3 ends at «Otra
        #   vez, entonces, queda juntos.»; slide 17 comes with the jump, 0.30 s before «Un breve resumen». The cut starts
        #   by hand at 621.16 (7 dB at the frame 621.167, «Aquí» from ~621.20): her soft inhale after «juntos.»
        #   (620.84–621.10, ~30 dB) stays whole instead of being cut in the middle, so ~0.38 s pass before the jump
        (round(voice_end(e("separa", 646.9, 647.0)) + 0.6, 2), 649.50),
        #   slide 17: the filler «Eh,» alone at the start of «Eh, primero está el sujeto…» (0.7 s at ~43 dB; ~20 dB at
        #   649.50 before «primero»)
        (698.40, 698.80),
        #   slide 17: the slip «En,» in «…ni se conjuga. En, por ejemplo:» (2 dB at 698.40, 7 dB at 698.80)
    ]
    for a, b in manual:           # dB where the renderer really cuts (keep times rounded to the 30 fps source grid)
        print(f"  manual cut {a:.2f}–{b:.2f}: {db(grid(a)):.0f} dB at {grid(a):.3f} / {db(grid(b)):.0f} dB at {grid(b):.3f}",
              file=sys.stderr)
        if db(grid(a)) > QUIET or db(grid(b)) > QUIET:
            print(f"  manual cut {a:.2f}–{b:.2f} is on voice" + (" (expected: «tom--» runs into «empezamos», 31 dB is its lowest"
                  " frame)" if (a, b) == (127.50, 128.70) else ""), file=sys.stderr)
    cuts = list(manual)
    # the student's time: after these words the silence is kept (cut to ~3.5 s only when longer than 3.8 s)
    pauses = {e("momento", 288.7, 288.9): "«Puedes pausar el vídeo por un momento.» (slide 6)",
              e("frases", 485.6, 485.7): "«Aquí tienes dos frases.» (slide 11)",
              e("practicar", 525.5, 525.6): "«Luego dos frases más para practicar.» (slide 13)",
              e("separable", 590.0, 590.2): "«…formar una frase correcta con el verbo separable.» (slide 15)"}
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
            drill = any(x0 <= ve < x1 for x0, x1 in DRILL) and re.search(r"[.,;:?!\"»]$", a["text"])
            if drill:                                  # the student repeats: keep ~1.2 s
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

    def answers(next_start):
        """answer slide (Nakijken): ~0.35 s before she starts correcting (the task and its pause stay on the exercise)"""
        return round(voice_start(next_start) - 0.35, 2)

    # ---- slides (source time of the change) ----
    S = {
        2: change(e("werkwoorden", 20.2, 20.3), f("en", 22.2, 22.3)),            # «…scheidbare werkwoorden.» → «En esta lección
                                                                                  #   vas a aprender qué es…»
        3: change(e("frases", 36.3, 36.4), f("pues", 39.9, 40.1)),               # «…en diferentes frases.» → «Pues, ¿qué es un
                                                                                  #   verbo separable exactamente?»
        4: change(e("overstappen", 115.7, 115.8), f("cuando", 121.1, 121.2)),    # «…uitstappen, overstappen.» → «Cuando se
                                                                                  #   conjuga esos verbos…»
        5: change(e("aan", 214.3, 214.4), f("cómo", 214.5, 218.4)),              # «Wij, jullie, zij komen aan.» → «¿Cómo se usa
                                                                                  #   correctamente en una frase, entonces?»
        6: change(e("uit", 273.5, 273.6), f("vamos", 279.3, 279.4)),             # «…el prefijo uit.» → «Vamos a practicar…»
        7: answers(f("y", 294.7, 294.8)),                                         # after the pause: «Y aquí tienes las respuestas.»
        8: change(e("verbo", 341.3, 341.4), f("ahora", 344.3, 344.4)),           # «Wegrijden es el verbo.» → «Ahora sabes
                                                                                  #   entonces… pero existen diferentes estructuras.»
        9: change(e("estructuras", 355.3, 355.4), f("por", 366.7, 366.8)),       # → «Por ejemplo, si usas el imperativo…» (on the
                                                                                  #   jump of the cut first take)
        10: change(e("final", 406.6, 406.7), f("y", 410.6, 410.7)),              # «…prefijo al final.» → «Y para frases que tienen
                                                                                  #   un verbo modal…»
        11: change(e("aankomen", 475.4, 475.5), f("y", 481.0, 481.1)),           # «Je moet op tijd aankomen.» → «Y tengo un
                                                                                  #   ejercicio para practicar…»
        12: answers(f("y", 489.0, 489.1)),                                        # after the task's 2.9 s: «Y luego las respuestas.»
        13: change(e("estación", 519.7, 519.8), f("luego", 524.1, 524.2)),       # «Haz el checkout en la estación.» → «Luego dos
                                                                                  #   frases más para practicar.»
        14: answers(f("y", 529.8, 529.9)),                                        # after the task's 3.5 s: «Y aquí tienes las
                                                                                  #   respuestas.»
        15: change(e("uitstappen", 568.0, 568.1), f("para", 576.1, 576.2)),      # «Moet ik bij deze halte uitstappen?» → «para
                                                                                  #   hacer un repaso…» (before the jump)
        16: answers(f("entonces", 593.8, 593.9)),                                 # after the task's 3.2 s: «Entonces, a la pregunta:
                                                                                  #   Kom je om drie uur aan?»
        17: change(e("juntos", 620.3, 620.4), f("un", 634.3, 634.4)),            # «…queda juntos.» → «Un breve resumen…» (on the
                                                                                  #   jump of the cut «Aquí son todas frases…»)
        18: change(e("aankomen", 701.7, 701.8), f("esta", 715.0, 715.1)),        # «Je moet op tijd aankomen.» → «Esta fue la
                                                                                  #   lección.»
    }
    HL = {
        2: [(f("en", 22.2, 22.3) - LEAD, "obj1"),                  # «En esta lección vas a aprender qué es exactamente un verbo
                                                                   #   separable,»
            (f("vas", 27.8, 27.9) - LEAD, "obj2"),                 # «vas a aprender cómo se conjuga estos verbos»
            (f("y", 32.2, 32.3) - LEAD, "obj3")],                  # «y vas a aprender cómo se usa un verbo separable en
                                                                   #   diferentes frases.»
        3: [(f("los", 43.3, 43.4) - LEAD, "nl"),                   # (before: «Pues, ¿qué es un verbo separable exactamente?» =
                                                                   #   the subtitle, plain) «Los verbos separables en neerlandés se
                                                                   #   llaman scheidbare werkwoorden»
            (f("y", 47.8, 47.9) - LEAD, "def"),                    # «y existe de un verbo básico y un prefijo, y ese prefijo da un
                                                                   #   nuevo significado al verbo.»
            (f("te", 56.7, 56.8) - LEAD, None),                    # «Te voy a dar un ejemplo.»: plain
            (f("en", 67.1, 67.2) - LEAD, "komen"),                 # «En la última lección has aprendido el verbo komen, venir,»
            (f("y", 72.5, 72.6) - LEAD, "aankomen"),               # «y también existe el verbo aankomen, que tiene el mismo verbo
                                                                   #   básico … pero con es-- con ese prefijo tiene un nuevo
                                                                   #   significado.»
            (f("y", 86.6, 86.7) - LEAD, "in"),                     # «y otro ejemplo, eh, subir en neerlandés se traduce como
                                                                   #   instappen»
            (f("y", 93.4, 93.5) - LEAD, "uit"),                    # «y bajar se traduce como uitstappen.»
            (f("y", 96.9, 97.0) - LEAD, "over"),                   # «Y también existe overstappen, que es hacer transbordo.»
            (f("entonces", 101.4, 101.5) - LEAD, "def"),           # «Entonces, aquí cada vez tiene ese mismo verbo básico … y el
                                                                   #   prefijo da otro significado al verbo. Y ahora es otro verbo,»
            (f("instappen", 113.8, 113.9) - LEAD, None)],          # «entonces: instappen, uitstappen, overstappen.» (the three
                                                                   #   cards): plain
        4: [(127.50 - 0.25, "instappen"),                         # 0.25 s before the cut of «Eh, tom--» (silence), so with the
                                                                   #   jump it leads «empezamos» by ~0.29 s, not 0.04 s    # (before: «Cuando se conjuga esos verbos, eh, se separa el verbo
                                                                   #   básico y el prefijo.» = the EL TRUCO card, not keyed: plain)
                                                                   #   «empezamos con el ejemplo de instappen.» … «zij stappen in.»
            (f("tomamos", 181.3, 181.4) - LEAD, "aankomen")],      # «Tomamos como otro ejemplo aankomen…» … «zij komen aan.»
        5: [(f("pues", 221.5, 221.6) - LEAD, "regel"),             # (before: «¿Cómo se usa correctamente en una frase, entonces?»
                                                                   #   = the subtitle, plain) «Pues en una frase en presente, el
                                                                   #   verbo se separa…»
            (f("por", 232.6, 232.7) - LEAD, "z1"),                 # «Por ejemplo, con instappen: ik stap de bus in. Subo al
                                                                   #   autobús.»
            (f("entonces", 242.8, 242.9) - LEAD, "pos"),           # «Entonces, el verbo está en la segunda posición … y
                                                                   #   completamente al final va el prefijo, que es in.»
            (f("ik", 257.0, 257.1) - LEAD, "z1"),                  # «Ik stap de bus in.»
            (f("y", 261.0, 261.1) - LEAD, "z2")],                  # «Y, por ejemplo, para uitstappen: ik stap de trein uit. El
                                                                   #   sujeto, verbo básico, stap, … y al final el prefijo uit.»
        7: [(f("ik", 296.8, 296.9) - LEAD, "q1"),                  # (before: «Y aquí tienes las respuestas.», plain)
            (f("wij", 310.0, 310.1) - LEAD, "q2"),
            (f("de", 319.4, 319.5) - LEAD, "q3"),
            (f("y", 330.8, 330.9) - LEAD, "q4")],                  # «Y zij rijdt na het werk weg. … Wegrijden es el verbo.»
        9: [(f("por", 366.7, 366.8) - LEAD, "regel"),              # «Por ejemplo, si usas el imperativo, se pierde el sujeto. …
                                                                   #   Entonces el verbo viene primero, el verbo básico, y luego el
                                                                   #   prefijo, eh, también va completamente al final.»
            (f("por", 387.7, 387.8) - LEAD, "z1"),                 # «por ejemplo: Kom op tijd aan.»
            (f("y", 394.3, 394.4) - LEAD, "ik"),                   # «y recuerda que para formar el imperativo en neerlandés,
                                                                   #   siempre se usa la forma de ik.»
            (eh401[0] - 0.25, "z1")],                             # (0.25 s before the cut of «Eh,», in silence: ~0.28 s lead)                # «Kom op tijd aan. Primero el verbo, resto de la frase,
                                                                   #   prefijo al final.»
        10: [(f("y", 438.8, 438.9) - LEAD, "regel"),               # (before: «Y para frases que tienen un verbo modal, recuerda
                                                                   #   esos verbos modales que son moeten, kunnen, zullen, mogen y
                                                                   #   willen.» = the subtitle, plain) «y ahí el verbo modal va
                                                                   #   conjugado y el verbo separable queda en infinitivo. Eh, no
                                                                   #   cambia… va al final sin separar…»
             (f("por", 457.1, 457.2) - LEAD, "z1")],               # «Por ejemplo: Je moet op tijd aankomen. Aquí el moet es el
                                                                   #   verbo modal… Je moet op tijd aankomen.»
        12: [(f("wij", 490.7, 490.8) - LEAD, "r1"),                # (before: «Y luego las respuestas.», plain) «Wij stappen
                                                                   #   morgen in Rotterdam over. Se separa, entonces. Stappen es el
                                                                   #   verbo básico, over es el prefijo.»
             (f("y", 501.1, 501.2) - LEAD, "r2")],                 # «Y la segunda frase está en imperativo: Check bij het station
                                                                   #   uit. … Haz el checkout en la estación.»
        14: [(f("kun", 538.1, 538.2) - LEAD, "r3"),                # (before: «Y aquí tienes las respuestas. Esas frases, eh, ambas
                                                                   #   tienen un, un verbo modal.» = both rows, plain)
             (f("eh", 552.8, 552.9) - LEAD, "r4")],                # «y la segunda frase: Moet ik bij deze halte uitstappen? …»
        16: [(f("entonces", 593.8, 593.9) - LEAD, "s1"),           # «Entonces, a la pregunta: Kom je om drie uur aan? Ja, ik kom om
                                                                   #   drie uur aan.»
             (f("moeten", 602.1, 602.2) - LEAD, "s2"),             # «Moeten jullie…? Ja, we moeten … Aquí el verbo separable
                                                                   #   queda juntos, no se separa.»
             (f("y", 613.5, 613.6) - LEAD, "s3")],                 # «Y: Ga je op het station inchecken? … Otra vez, entonces,
                                                                   #   queda juntos.»
        17: [(f("cuando", 639.8, 639.9) - LEAD, "res1"),           # (before: «Un breve resumen, sobre todo lo que has visto en
                                                                   #   esta lección.», plain) «Cuando un verbo separable está en
                                                                   #   una … oración principal, se separa. … Ik kom op tijd aan.»
             (f("cuando", 662.5, 662.6) - LEAD, "res2"),           # «Cuando haces una frase usando el imperativo… Kom op tijd aan.»
             (f("y", 682.8, 682.9) - LEAD, "res3")],               # «Y en una frase donde hay un verbo modal con un infinitivo…
                                                                   #   Je moet op tijd aankomen.»
        18: [(f("no", 720.4, 720.5) - LEAD, "oefenen"),            # (before: «Esta fue la lección. Espero que te haya gustado, que
                                                                   #   te haya ayudado.», plain) «No olvides practicar y si quieres
                                                                   #   practicar más, puedes volver a hacer los ejercicios»
             (f("y", 726.0, 726.1) - LEAD, "volgende"),            # «y nos vemos en la próxima.»
             (f("chao", 728.3, 728.4) - LEAD, "doei")],            # «Chao.»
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

    OPEN_IN_HL = set()       # (2 opens in obj1 by the rule: the gap before «En esta lección vas a aprender…» is cut,
                             #   so obj1 would come 0.13 s after the slide, with nothing said in between)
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
    on_cut = lambda t: any(abs(t - grid(a)) < 1e-6 for a, b in keep)
    for k in S:                                       # slide changes (where they finally landed) must be in silence, after
        t = min(s["t"] for s in shots if s["img"].startswith(f"slide-{k:02d}"))   # any final /s/, or on a jump cut
        print(f"  slide {k:2d} at {t:8.3f} ({db(t):.0f} dB, {hiss(t):.0f} dB > 3.5 kHz{', on a cut' if on_cut(t) else ''})",
              file=sys.stderr)
        if (db(t) > QUIET or hiss(t) > HISS) and not on_cut(t):
            print(f"  slide {k} change at {t:.2f} is on voice / hiss", file=sys.stderr)
    for s in shots[1:]:                               # every state change in silence (or on a cut)
        if db(s["t"]) > QUIET and not on_cut(s["t"]):
            print(f"  {s['img']} at {s['t']:.2f} is on voice ({db(s['t']):.0f} dB)", file=sys.stderr)
    for s in shots:
        s["t"] = round(s["t"] - T0, 3)
    plan = {"raw": "../../.raw/m8-src/m8l3.mov", "slides": "../../.raw/render-m8l3",
            "out": "../../.raw/out/Modulo 8 - Leccion 3.mp4",
            "keep": [[round(a - T0, 3), round(b - T0, 3)] for a, b in keep], "shots": shots, "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)
    kept = sum(b - a for a, b in keep)
    speech = sum(max(0.0, min(x["end"], b) - max(x["start"], a)) for x in W for a, b in keep)
    print(f"{len(keep)} pieces, {kept:.1f} s kept of {END - START:.1f} s, {len(shots)} shots, "
          f"speaking {100 * speech / kept:.0f} % (Scribe words)", file=sys.stderr)


if __name__ == "__main__":
    main()
