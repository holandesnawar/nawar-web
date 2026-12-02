#!/usr/bin/env python3
"""Builds the edit plan of M7 L1 from the raw transcript (ElevenLabs Scribe, word timestamps):
   python3 lecciones/M7L1/plan.py ../../.raw/m7l1-stt/scribe.json > lecciones/M7L1/plan.json
Rules (PLAYBOOK.md §2, decided with Rida): no full-camera shots; a slide changes ~0.3 s after the last word about the
previous one; the highlighted card / row / objective follows the word the teacher is reading (it switches ~0.3 s
before she says it); no cuts — the raw is clean and its pauses are the students' time to repeat."""
import json, re, sys

LEAD = 0.3          # highlight / slide change this long before the word
AFTER = 0.3         # slide change this long after the last word about the previous slide


def load(path):
    w = [x for x in json.load(open(path))["words"] if x.get("type") == "word"]
    for x in w:
        x["n"] = re.sub(r"[^\wäëïöüé]", "", x["text"].lower())
    return w


def first(words, toks, t0, t1):
    toks = [toks] if isinstance(toks, str) else toks
    for x in words:
        if t0 <= x["start"] < t1 and x["n"] in toks:
            return x["start"]
    sys.exit(f"not found: {toks} in {t0}-{t1}")


def end_before(words, t):
    """end of the last word that starts before t"""
    return max(x["end"] for x in words if x["start"] < t)


def main():
    W = load(sys.argv[1])
    dur_raw = 677.93
    # slide boundaries: the first words that belong to each slide
    starts = {
        2: first(W, "wat", 18, 25),                 # «Wat ga je leren?»
        3: first(W, "en", 47, 50),                  # «En esta diapositiva ves imágenes…»
        4: first(W, "ahora", 171, 175),             # «Ahora nos tocan las partes del torso.»
        5: first(W, "seguimos", 229, 233),          # «Seguimos con las partes del brazo.»
        6: first(W, "y", 305, 308),                 # «Y ahora las partes de la pierna.»
        7: first(W, "y", 390, 393),                 # «Y por fin, las demás partes…»
        8: first(W, "en", 478, 480),                # «En esta diapositiva, primero vas a ver en negrita…»
        9: first(W, "terminamos", 656, 659),        # «Terminamos la clase aquí. Has aprendido…»
        10: first(W, "goed", 669, 671),             # «Goed gedaan. No olvides… Doei. Tot ziens.»
    }
    change = {n: end_before(W, t) + AFTER for n, t in starts.items()}
    for n, t in starts.items():
        change[n] = min(change[n], t - 0.15)       # never late
    shots = [{"t": 0.0, "img": "slide-01.png", "layout": "cover"}]
    hl = {n: [] for n in range(2, 11)}

    def mark(n, key, toks, t0=None, t1=None):
        a = change[n] if t0 is None else t0
        b = change.get(n + 1, dur_raw) if t1 is None else t1
        hl[n].append((first(W, toks, a, b) - LEAD, key))

    # objectives: she reads them at the start; summary at the end
    mark(2, "obj1", "entender", 22, 30)
    mark(2, "obj2", "expresar", 39, 46)
    mark(2, "obj3", "frases", 39, 47)
    mark(9, "obj1", "entender")
    mark(9, "obj2", "expresar")
    mark(9, "obj3", "frases")
    vocab = {
        3: [("hoofd", "hoofd"), ("oog", "oog"), ("oor", "oor"), ("neus", "neus"), ("mond", "mond"), ("lip", "lip"),
            ("tand", "tand"), ("kies", "kies")],
        4: [("nek", "nek"), ("schouder", "schouder"), ("rug", "rug"), ("keel", "keel"), ("borst", "borst"), ("buik", "buik")],
        5: [("arm", "arm"), ("hand", "hand"), ("vinger", "vinger"), ("pols", "pols"), ("elleboog", "elleboog")],
        6: [("bil", "bil"), ("been", "been"), ("knie", "knie"), ("enkel", "enkel"), ("voet", "voet"), ("teen", "teen")],
        7: [("huid", "huid"), ("bloed", "bloed"), ("hart", "hart"), ("spier", "spier"), ("long", "long"), ("maag", "maag"),
            ("darm", "darm"), ("bot", "bot")],
    }
    for n, items in vocab.items():
        for key, tok in items:
            mark(n, key, tok)
    # complaints: she reads only the ik form, twice, then the Spanish
    for key, tok in [("ziek", "ziek"), ("verkouden", "verkouden"), ("moe", "moe"), ("misselijk", "misselijk"),
                     ("koorts", "koorts"), ("pijn", "pijn"), ("jeuk", "jeuk")]:
        mark(8, key, tok)
    t_last3 = first(W, "últimas", 576, 590)               # «En las últimas tres palabras ves dos opciones…»
    hl[8].append((t_last3 - LEAD, None))                    # the explanation: no highlight
    mark(8, "hoesten", "hoest", t_last3, 590)               # ik hoest, ik nies, ik geef over (quick list)
    mark(8, "niezen", "nies", t_last3, 590)
    mark(8, "overgeven", "geef", t_last3, 590)
    mark(8, "hoesten", "hoesten", 590, 596)                 # ik moet hoesten / niezen / overgeven
    mark(8, "niezen", "niezen", 590, 597)
    mark(8, "overgeven", "overgeven", 596, 600)
    t_expl = first(W, "esta", 599, 602)                     # «Esta variante incluye la palabra moet…»
    hl[8].append((t_expl - LEAD, None))
    mark(8, "hoesten", "hoest", 617, 630)
    mark(8, "niezen", "nies", 630, 642)
    mark(8, "overgeven", "geef", 642, 655)

    for n in range(2, 11):
        shots.append({"t": round(change[n], 3), "img": f"slide-{n:02d}.png", "layout": "slot"})
        for t, key in sorted(hl[n], key=lambda x: x[0]):
            shots.append({"t": round(max(t, change[n] + 0.05), 3),
                          "img": f"slide-{n:02d}--{key}.png" if key else f"slide-{n:02d}.png", "layout": "slot"})
    shots.sort(key=lambda s: s["t"])
    plan = {"raw": "../../.raw/m7l1-bruto/m7l1.mp4", "slides": "../../.raw/render-m7l1",
            "out": "../../.raw/out/Modulo 7 - Leccion 1.mp4", "keep": [[0.0, dur_raw]], "shots": shots,
            "lufs": -19, "true_peak": -1}
    json.dump(plan, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
