#!/usr/bin/env python3
"""Generate UGC ad #7 «Propósito de año nuevo» (video A) from edit.json:

    python3 tools/edit.py && python3 tools/build_audio.py && python3 tools/gen.py

  index.html                  her (one take, cut to the chosen pieces), her framing, the music bed, the sound effects
  compositions/stock-*.html   a stock clip full frame while she names what it shows (her voice goes on)
  compositions/goals.html     the hook: three New Year's resolutions from frame 0; the third is white and gets its line on «aprender neerlandés»
  compositions/detour.html    Español / Inglés / Neerlandés: the line has to go round through the middle row; on «Pero si te explican
                              en español» that row goes, the two that stay close up and the line gets there straight away
  compositions/bakery.html    over the counter: «Mag ik een bruin brood?» / «Anders nog iets?»
  compositions/p-*.html       the product, one headline per clip: lecciones grabadas, clases en directo, grupos de conversación
  compositions/close.html     «Este año puede ser tuyo»: headline «2027 / puede ser tuyo.»
  compositions/outro.html     the CTA: only the button «Haz clic en el botón» under her captions (no shade, no logo)
  compositions/captions.html  white captions word by word (≤3–4 words a page), always on; the key words in CAPITALS

All the type over the picture is tools/linea.py («letra y línea»); there is no full-screen ground anywhere.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *          # noqa: F401,F403
from linea import CAPTION_CSS, QUIET, SKY2, WHITE, Scene

FACE = (545, 790)                       # zoom origin in the 1080×1920 take (her face is at y ≈ 520–1090)
RECUT = (round((at("con", at("nosotros")) - 0.06) * 30) * 1000 // 30) / 1000     # her framing changes here, in her pause before «con un equipo de expertos nativos»
RECUT_QUE = (int((at("que", at("ingles")) - 0.02) * 30)) * 1000 // 30 / 1000        # and here, on «que es como si estuvieras…»: the last frame before the word
RECUTS = [RECUT_QUE, RECUT]
JUMP = ED["jumps"][0]                   # the recording's own jump cut into «Pero si te explican en español…»
# Her framing per stretch: (scale, y). TOP(s) keeps the top edge of the take on the top edge of the screen, so she sits
# lower and the ceiling above her hair is free for the type; TOP(s, dx, dy) then moves her dx, dy px. Two contiguous stretches differ by ≥ 6 %. She wears a gold
# pendant at y ≈ 1340–1400 of the take, exactly where the captions go: every stretch is at ≥ 1.04, which puts it under them.
# The opening zoom is not here: tools/open_zoom.py.
TOP = lambda s, dx=0, dy=0: (s, ("top", dx, dy))
HOOK = 1.10             # 0.0 the hook: one framing, still (hair at y ≥ 524, the list ends at 454)
LOOK = [TOP(1.14),      # 8.6  «Comparado con eso…»
        TOP(1.05, 25),  # 12.4 «A muchos les cuesta…»: the first two rows
        TOP(1.18, -92, -42),     # 16.5 «…que es como si estuvieras»: a closer shot, not the same one enlarged: she sits left and higher
                        #      (her chin stays above the captions, her hair 60 px under the third row)
        TOP(1.05),      # 19.7 (the recording's jump cut) «Pero si te explican en español…»: the two rows
        TOP(1.13),      # 23.7 «Y un día te pasa algo pequeño…»
        TOP(1.13),      # 32.7 «Ese día por fin»: her smile, after the bakery
        TOP(1.05),      # 35.8 (the recording's jump cut) «Nosotros te acompañamos…»
        TOP(1.18, -80), # 38.8 «…con un equipo de expertos nativos»
        TOP(1.05)]      # 49.7 «Este año puede ser tuyo» (she leans in: hair at y 404 of the take)
CTA_LOOK = [TOP(1.13)]                   # the CTA: a small push in; it puts her pendant behind the button, not between it and the captions
OPEN_STILLS = 4


# ============================================================================== stock clips
ORIGIN = {"stock-leave": "62% 45%", "stock-alone": "55% 35%", "stock-bakery-1": "50% 40%", "stock-bakery-2": "40% 10%",
          "stock-home": "50% 45%", "stock-lesson": "45% 21%", "stock-live": "65% 20%", "stock-talk": "60% 15%"}     # keep heads in frame (and out of the type) while the clip pushes in


def stock(ins, k, whoosh=None):
    """a clip full frame, a slow push, nothing else: no shade (the captions carry their own shadow).
    whoosh: how many whooshes came before this one (the two sounds alternate); None = no sound, on a stock→stock cut."""
    P = f"s{k}"; d = ins["duration"]
    css = """
    #«P»-z { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: «ORG»; }
    #«P»-v { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; object-fit: cover; }
"""
    body = f"""    <div id="{P}-z" data-layout-allow-overflow><video id="{P}-v" class="clip" src="{ins['src']}" muted playsinline data-start="0" data-duration="«D»" data-track-index="1"></video></div>"""
    js = """
      tl.fromTo(q("z"), { scale: 1.0 }, { scale: 1.05, duration: «D», ease: "none" }, 0);
"""
    sfx = [(-0.30, "whoosh-short" if whoosh % 2 == 0 else "whoosh-alt", 0.06)] if whoosh is not None else []
    return comp(ins["id"], d, P, css, body, js, {"ORG": ORIGIN.get(ins["id"], "50% 42%")}), sfx


# ============================================================================== type and line, over the picture (tools/linea.py)
def goals():
    """the list is whole from her first frame; «Aprender neerlandés» is white from the start (it says what the ad is about with no
    sound), the other two are quiet, and its line runs on its words."""
    a, b = 0.0, INS["stock-leave"]["start"]; s = Scene("goals", "go", a, b); w = at("aprender")
    s.shade()
    s.rows([(None, "Ir al gimnasio", None, ""), (None, "Ahorrar más", None, ""), (None, "Aprender neerlandés", None, "on line")], y=142, rh=104)
    s.fill(2, w, till("neerlandes", w))
    return s.build(comp)


CORNER = 28              # radius of the winding line's corners; TURN: where its straight legs end on the right
TURN = 1008 - CORNER


def road(s, i, y, x0=72, x1=1008, r=CORNER):
    """one thin sky line that winds down the rows: rounded corners and a short vertical at every turn. On the right the vertical
    stands on the margin (x1); on the left it stands r px outside the labels (x0 − r). An SVG path over the rows, drawn with
    draw(); same colour and weight as the straight line of linea.py. y: the hairlines it follows. → its length at the end of
    each leg (line, turn, line, turn, line)."""
    v = y[1] - y[0] - 2 * r; turn = r * 3.14159265 + v; d = f"M{x0} {y[0]}"; L = [0.0]; x = x0
    for k, yy in enumerate(y):
        last = k == len(y) - 1; right = k % 2 == 0; to = (x1 if last else x1 - r) if right else x0
        d += f" L{to:g} {yy}"; L.append(L[-1] + abs(to - x)); x = to
        if not last:
            o, w = (x + r, 1) if right else (x - r, 0)
            d += f" A{r:g} {r:g} 0 0 {w} {o:g} {yy + r:g} v{v:g} A{r:g} {r:g} 0 0 {w} {x:g} {y[k + 1]}"; L.append(L[-1] + turn)
    full = L[-1]; s.road = full
    s.html.append(f'<svg id="{s.P}-{i}s" viewBox="0 0 1080 700" width="1080" height="700" style="position:absolute;left:0;top:0;overflow:visible" fill="none" '
                  f'stroke="{SKY2}" stroke-width="4"><path id="{s.P}-{i}" d="{d}" stroke-dasharray="{full:.1f} {3 * full:.1f}" stroke-dashoffset="{full + 6:.1f}"/></svg>')
    return L


def draw(s, i, l0, l1, a, b, ease="none"):
    """the line runs from length l0 to l1 between edit seconds a and b (l0 = 0: its first stretch)."""
    s.tw(i, f"strokeDashoffset: {s.road - l0 + (6 if l0 == 0 else 0):.1f}", f"strokeDashoffset: {s.road - l1:.1f}", a, b - a, ease, first=l0 == 0)


def detour():
    """«…a través del INGLÉS, que es como si estuvieras aprendiendo DOS IDIOMAS a la vez»: from Spanish to Dutch the line winds all
    the way round through the English row. «Pero si te explican EN ESPAÑOL»: the English row goes, Dutch comes up next to
    Spanish, and one short straight line does it. The sentence is one where Spanish and Dutch agree and English is the odd
    one out: «tengo hambre» = «ik heb honger» (to HAVE hunger), «I’m hungry» (to BE hungry). One scene, one shade, across the
    recording's jump cut; the shade comes in with the first row, on «intentan aprenderlo», so the shot opens clean."""
    a, b = next((x["start"], x["start"] + x["duration"]) for x in ED["shots"] if x["id"] == "ingles")
    s = Scene("detour", "de", a, b); Y, RH = 150, 112
    y = [Y + (n + 1) * RH - 1 for n in range(3)]                       # the hairline under each row
    row0 = at("intentan", a) - 0.15; en, dos, vez = at("ingles", a), at("dos", a), till("vez", a); ap = at("aprenderlo", a)
    s.shade(t=row0)
    s.rows([("Español", "Tengo hambre.", row0, "on line"), ("Inglés", "I’m hungry.", en - 0.30, ""), ("Neerlandés", "Ik heb honger.", dos - 0.75, "")],
           y=Y, rh=RH, col=250)
    full = 936; short = TURN - 72                                       # the two hairlines that turn on the right end where the curve begins
    for n in (0, 1):
        k = f'id="de-h{n}" style="'; m = next(i for i, h in enumerate(s.html) if k in h); s.html[m] = s.html[m].replace(k, k + f"width:{short}px;")
    L = road(s, "far", y)
    draw(s, "far", 0, L[1], ap, en - 0.10, "power1.out")               # «aprenderlo a través del»
    draw(s, "far", L[1], L[2], en - 0.10, en + 0.08)
    draw(s, "far", L[2], L[3], en + 0.08, till("ingles", a) + 0.45)
    s.on(1, en - 0.02); s.dim(0, en - 0.02)
    draw(s, "far", L[3], L[4], dos - 0.18, dos)
    draw(s, "far", L[4], L[5], dos, vez, "power1.out")                 # «dos idiomas a la vez»
    s.on(2, dos - 0.02); s.dim(1, dos - 0.02)
    # «Pero si te explican en español»: the middle row goes, exactly with the cut
    J = JUMP
    for i in ("h1", "k1", "v1", "fars"):
        s.tw(i, "autoAlpha: 1", "autoAlpha: 0", J, 0.18)
    for i in ("h2", "k2", "v2"):
        s.tw(i, "y: 0", f"y: {-RH}", J + 0.10, 0.35, "power3.out")
    s.tw("h0", "scaleX: 1", f"scaleX: {full / short:.4f}", J, 0.18)      # its hairline is whole again
    s.dim(2, J); s.on2(0, J + 0.02)
    ex, es = at("explican", a), till("espanol", a)
    s.fill(0, ex, es); s.on2(2, es - 0.12)                             # one straight line between the two, and you are there
    s.leave(b - 0.25)                                                  # type and shade are gone when the wall goes on clean
    return s.build(comp)


def bakery():
    """the small thing that changes everything: you order in Dutch and they answer in Dutch."""
    a, b = ins_t("stock-bakery-2"); s = Scene("bakery", "ba", a, b); y = at("y", at("vecina"))
    s.shade(0.46)
    s.rows([("Tú", "Mag ik een bruin brood?", None, "on line"), ("Ellos", "Anders nog iets?", y - 0.05, "on line")])
    s.fill(0, a + 0.05, till("vecina", a))
    s.off(0, y)
    s.fill(1, at("en", y), till("neerlandes", y))
    return s.build(comp)


def product(cid, P, ins, l1, l2, out=None):
    def f():
        a, b = ins_t(ins); s = Scene(cid, P, a, b)
        s.shade(0.46 if ins == "stock-talk" else 0.36); s.headline(l1, l2)
        if out: s.leave(out)
        return s.build(comp)
    return f


def close():
    a, b = ins_t("stock-talk")[1], ED["outro"]; s = Scene("close", "cl", a, b)
    s.shade(); s.headline("2027", "puede ser tuyo.", ta=a + 0.05, tb=a + 0.35)
    s.leave(b - 0.24)
    return s.build(comp)


SCENES = (("goals", goals), ("detour", detour), ("bakery", bakery),
          ("p-lessons", product("p-lessons", "pl", "stock-lesson", "Lecciones", "grabadas", out=till("estudies") + 0.25)),
          ("p-live", product("p-live", "pv", "stock-live", "Clases", "en directo")),
          ("p-group", product("p-group", "pg", "stock-talk", "Grupos de", "conversación", out=till("conversaciones") + 0.75)),
          ("close", close))


class Scene(Scene):
    """linea.py's Scene plus two moves this ad needs (the shared file stays the same in every project)."""
    def dim(self, n, t):
        """quiet again, no line of its own to take away."""
        for i, c in ([(f"k{n}", SKY2)] if self.lab[n] else []) + [(f"v{n}", WHITE)]:
            self.tw(i, f'color: "{c}"', f'color: "{QUIET}"', t, 0.20)

    on2 = Scene.on


# ============================================================================== the CTA
def outro():
    """she stays full frame, nothing behind, no shade, no logo; the captions in their place and under them only the button."""
    import cta_button as B
    P = "o"; t0 = ED["outro"]; d = round(TOTAL - t0, 3)
    clic, boton = round(at("clic", t0) - t0, 3), round(at("boton", t0) - t0, 3)
    enter = round(at("haz", t0) - 0.29 - t0, 3)      # the cut lands on her alone; the button is whole just as she says «haz clic»
    return comp("outro", d, P, B.CSS, B.BODY, B.js(clic, boton, enter)), t0, d, [(clic, "click-soft", 0.18)]


# ============================================================================== captions
KEEP = [["este", "ano"], ["aprender", "neerlandes"], ["escucha", "esto"], ["ya", "hiciste"], ["tu", "pais"], ["desde", "cero"], ["tu", "familia"],
        ["con", "eso"], ["el", "neerlandes"], ["lo", "mas", "dificil"], ["mucho", "mas", "cerca"], ["a", "muchos"], ["les", "cuesta"], ["del", "ingles"], ["dos", "idiomas"],
        ["a", "la", "vez"], ["en", "espanol"], ["mucho", "mas", "sentido"], ["un", "dia"], ["algo", "pequeno"], ["lo", "cambia", "todo"],
        ["la", "panaderia"], ["tu", "vecina"], ["te", "contestan"], ["en", "neerlandes"], ["ese", "dia"], ["por", "fin"], ["de", "verdad"], ["te", "acompanamos"], ["un", "equipo"],
        ["expertos", "nativos"], ["que", "hablan"], ["tu", "idioma"], ["tu", "puedas"], ["en", "directo"], ["el", "miedo"], ["a", "hablar"], ["ser", "tuyo"],
        ["el", "boton"], ["de", "abajo"], ["un", "formulario"], ["nuestro", "equipo"], ["te", "contactara"]]
GLUE = {"y", "que", "con", "los", "las", "la", "el", "de", "del", "por", "en", "un", "una", "te", "tu", "tus", "cuando", "si", "a", "al",
        "lo", "ni", "es", "para", "mas", "muy", "se", "o", "quien", "ese", "esa", "nunca", "no", "pero", "porque", "mientras"}
ARTICLE = {"el", "la", "los", "las", "un", "una", "del", "al", "tus", "tu", "ese", "esa"}
CLITIC = {"te", "me", "se", "le", "les", "nos", "os", "lo"}


def captions():
    P = "cap"
    bounds = sorted({0.0, ED["outro"], *RECUTS} | set(ED["jumps"]) | {s["start"] for s in ED["shots"]} | {i["start"] for i in ED["inserts"]}
                    | {round(i["start"] + i["duration"], 3) for i in ED["inserts"]})
    def region(t):
        return max(b for b in bounds if b <= t + 0.06)        # a word a hair before a cut (Scribe lag) belongs after it
    nw = [norm(w["text"]) for w in WORDS]; inside = set()
    big = set(ED["caps"])                             # in CAPITALS (always white, no colour)
    for ph in KEEP:
        for i in range(len(nw) - len(ph) + 1):
            if nw[i:i + len(ph)] == ph:
                inside.update(range(i, i + len(ph) - 1))
    secs = []
    for i, w in enumerate(WORDS):
        if secs and region(w["t"]) == region(WORDS[secs[-1][0]]["t"]):
            secs[-1].append(i)
        else:
            secs.append([i])
    def cost(pg, whole):
        chars = sum(len(WORDS[j]["text"]) * (1.35 if j in big else 1) + 1 for j in pg) - 1      # CAPITALS are wider
        if chars > 22 or len(pg) > 4 or (len(pg) == 4 and chars > 18) or (pg[-1] in inside and pg[-1] != whole[-1]):
            return 1e9
        c = abs(len(pg) - 3) * 1.0 + max(0, chars - 15) * 0.6
        if len(pg) == 1 and len(whole) > 1: c += 4
        if nw[pg[-1]] in GLUE and pg[-1] != whole[-1]: c += 60      # never leave «a», «en», «la», «o», «que»… dangling
        return c
    def split(ph):
        best = {0: (0.0, [])}
        for b in range(1, len(ph) + 1):
            best[b] = min(((best[a][0] + cost(ph[a:b], ph), best[a][1] + [ph[a:b]]) for a in range(max(0, b - 4), b)), key=lambda x: x[0])
        return best[len(ph)][1]
    pages = []
    for sec in secs:
        ph = []
        for i in sec:
            ph.append(i)
            if any(ch in (WORDS[i].get("punct") or "") for ch in ".?!,:"):
                pages += split(ph); ph = []
        if ph: pages += split(ph)
    body, js = [], []
    end_all = TOTAL                             # always on, to the very last frame
    for k, pg in enumerate(pages):
        r0 = region(WORDS[pg[0]]["t"])
        t0 = 0.0 if k == 0 else max(0.0, WORDS[pg[0]]["t"] - 0.05, r0)
        if k and r0 > 0 and WORDS[pg[0]]["t"] - r0 < 0.35 and (k == 0 or region(WORDS[pages[k - 1][0]]["t"]) != r0):
            t0 = r0                                   # a new shot never opens without its caption (no blank frame)
        t1 = (WORDS[pages[k + 1][0]]["t"] - 0.05) if k + 1 < len(pages) else end_all
        nxt = min([x for x in bounds if x > r0 + 1e-6], default=None)
        if nxt is not None and nxt < t1 and not (r0 >= ED["outro"] - 1e-3):
            t1 = nxt
        elif nxt is not None and k + 1 < len(pages) and region(WORDS[pages[k + 1][0]]["t"]) != r0 and nxt - t1 < 0.35:
            t1 = nxt                                  # the last page of a shot stays until the cut itself
        if k + 1 < len(pages):
            t1 = max(t1, t0 + 0.05)
        spans = " ".join('<span id="cap-w%d-%d" class="cap-w%s">%s</span>' % (
            k, n, " cap-big" if i in big else "", (WORDS[i]["text"].upper() if i in big else WORDS[i]["text"]) + (WORDS[i].get("punct") or "").replace(":", "").replace(";", ""))
            for n, i in enumerate(pg))
        body.append('    <div id="cap-g%d" class="cap-g">%s</div>' % (k, spans))
        # fully on at t0 itself (a 0.01 s fade from t0 left the first frame of a shot at ~7 %: boundaries sit a hair before it)
        js.append('      tl.fromTo(q("g%d"), { opacity: %d }, { opacity: 1, duration: 0.0003 }, %.4f);' % (k, 1 if k == 0 else 0, max(0.0, t0 - 0.0004)))
        js.append('      tl.set(q("g%d"), { opacity: 0 }, %.3f);' % (k, t1))
        on_cut = k and abs(t0 - r0) < 1e-6 and r0 > 0       # a page that opens a new shot: its first word is already whole on
        for n, i in enumerate(pg if k else []):            # the shot's first frame (the page itself is hidden until then)
            a = (t0 - 0.13 if on_cut else t0) if n == 0 else max(t0, WORDS[i]["t"] - 0.05)
            js.append('      tl.fromTo(q("w%d-%d"), { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.07, ease: "power2.out" }, %.3f);' % (k, n, a))
    return comp("captions", TOTAL, P, CAPTION_CSS, "\n".join(body), "\n".join(js) + "\n"), len(body)


# ============================================================================== her framing
def zooms():
    """her framing (#zwc, origin FACE), all fromTo with explicit values so any frame renders the same whatever was seeked
    before: HOOK, still, until the first cut; then each stretch of her (a shot, or the part of it between inserts, split
    again on the recording's own jump cuts) its own LOOK, set exactly on its first frame, with an almost invisible push
    (+2 %); no punch-ins. On the CTA the CTA_LOOKs."""
    G = ED["girl"]; Z = []; shots = ED["shots"]; outro = ED["outro"]; jumps = sorted(ED["jumps"] + RECUTS); looks = iter(LOOK)
    def tw(t0, t1, s0, s1, y):
        _, dx, dy = y; ty = lambda s: round(FACE[1] * (s - 1) + dy, 2)
        assert -dx <= 535 * (s0 - 1) and dx <= 545 * (s0 - 1) and dy <= 0, "this framing shows an edge of the take"
        Z.append((round(t0, 3), round(t1 - t0 - 0.004, 3), "none", {"scale": round(s1, 3), "x": dx, "y": ty(s1)}, {"scale": round(s0, 3), "x": dx, "y": ty(s0)}))
    tw(0.0, G[0]["end"], HOOK, *TOP(HOOK))           # the hook: one still framing (the opening zoom is tools/open_zoom.py)
    cta = iter(CTA_LOOK); log = []
    for g in G:
        for sh in shots:
            a0, b0 = max(g["start"], sh["start"]), min(g["end"], sh["start"] + sh["duration"])
            if sh is shots[-1]:
                b0 = g["end"] if g["end"] >= ED["clip_end"] - 1e-3 else b0
            if b0 - a0 <= 0.05 or sh["n"] == 1:
                continue
            cuts = [a0] + [j for j in jumps if a0 + 0.05 < j < b0 - 0.05] + [b0]
            for x, z in zip(cuts, cuts[1:]):
                s0, y = next(cta) if x >= outro - 1e-3 else next(looks)
                tw(x, z, s0, s0 + 0.02, y); log.append((x, s0, y))
    assert next(looks, None) is None, "LOOK has more entries than stretches of her"
    print("  her framing:", log)
    return Z


def lead_silence(path):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.abs(np.frombuffer(raw, np.float32)); on = np.flatnonzero(x > x.max() * 0.05)
    return round(max(0.0, on[0] / 48000 - 0.01), 3) if len(on) else 0.0


def media_len(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return round(float(out.strip()), 3)


def still(n, png):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(ROOT, "assets/video/take.mp4"), "-vf", f"select=eq(n\\,{n})",
                    "-frames:v", "1", png], check=True)
    from PIL import Image
    Image.open(png).convert("RGB").save(png)


def roomtone(bt, out):
    """the room tone right after end-vida (take seconds bt["room"]), mirrored and crossfaded to the beat's length, 10 ms fades."""
    import numpy as np, soundfile as sf
    a, b = bt["room"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", os.path.join(ROOT, "assets/video/take.mp4"),
                          "-vn", "-ac", "2", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).copy(); n = int(round(bt["duration"] * 48000)); xf = 1440
    y, i, r = x, 1, np.linspace(0, 1, xf)[:, None]
    while len(y) < n:
        z = x[::-1] if i % 2 else x; i += 1
        y = np.concatenate([y[:-xf], y[-xf:] * (1 - r) + z[:xf] * r, z[xf:]])
    y = y[:n]; f = 480; r = np.linspace(0, 1, f)[:, None]
    y[:f] *= r; y[-f:] *= r[::-1]
    sf.write(out, y, 48000)


HEAD = """<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #101014; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; background: #101014; }
      .shot { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
      .zw { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; will-change: transform; }
      .zw video, .zw img { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
«FONTS»    </style>
  </head>
"""


def index(sfx_all, overlays):
    T = TOTAL
    hosts = []
    for k, i in enumerate(ED["inserts"]):
        hosts.append(f'    <div id="{i["id"]}" data-composition-id="{i["id"]}" data-composition-src="compositions/{i["id"]}.html" data-start="{i["start"]}" data-duration="{i["duration"]}" data-track-index="{20 + k}" data-width="1080" data-height="1920"></div>')
    for k, (cid, t0, d) in enumerate(overlays):
        hosts.append(f'    <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{t0}" data-duration="{d}" data-track-index="{40 + k}" data-width="1080" data-height="1920"></div>')
    hosts.append(f'    <div id="captions" data-track-kind="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{T}" data-track-index="50" data-width="1080" data-height="1920"></div>')
    auds = [f'    <audio id="music" src="assets/audio/music-bed.wav" data-start="0" data-duration="{T}" data-track-index="51" data-volume="1"></audio>']
    for k, (t, name, vol, *rest) in enumerate(sfx_all):
        src = f"assets/sfx/{name}.mp3"; head = lead_silence(os.path.join(ROOT, src))
        dd = min(rest[0] if rest else 99, media_len(os.path.join(ROOT, src)) - head)
        t = max(0.0, round(t, 3)); dd = round(min(dd, T - t), 3)
        auds.append(f'    <audio id="sfx{k}" src="{src}" data-start="{t}" data-duration="{dd}" data-media-start="{head}" data-track-index="{60 + k}" data-volume="{vol}"></audio>')
    jsd = lambda dct: "{ " + ", ".join(f"{k}: {v}" for k, v in dct.items())
    ztl = []
    for (t, du, ease, to, frm) in sorted(zooms(), key=lambda z: z[0]):
        du = max(0.01, round(du, 3))
        if frm is not None:
            ir = "true" if t <= 0 else "false"      # frame 0 renders its framing at once (it is never «seeked into»)
            ztl.append(f'      tl.fromTo("#zwc", {jsd(frm)} }}, {jsd(to)}, duration: {du}, ease: "{ease}", immediateRender: {ir} }}, {round(t, 3)});')
        else:
            ztl.append(f'      tl.to("#zwc", {jsd(to)}, duration: {du}, ease: "{ease}" }}, {round(t, 3)});')
    shots = ED["shots"]; vids = []
    for n, sh in enumerate(shots):
        dd = sh["duration"]; last = n == len(shots) - 1
        fin = 0.006 if sh["id"] == "end-cta" else 0.012
        out = 0.05 if last else 0.012
        pts = [(0, 0), (fin, 1), (dd - out, 1), (dd, 0)]
        auto = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": round(t, 3), "v": v} for t, v in pts]}]})
        vids.append(f'      <video id="v{sh["n"]}" class="clip" src="assets/video/take.mp4" data-start="{sh["start"]}" data-duration="{dd}" data-media-start="{sh["media_start"]}" data-track-index="{sh["n"] - 1}" playsinline data-has-audio="true" data-automation=\'{auto}\'></video>')
    sh0 = shots[0]
    for k in range(OPEN_STILLS):                 # her first frames as stills: the render never shows an unseeked frame
        nsrc = int(round(sh0["media_start"] * 30)) + k
        still(nsrc, os.path.join(ROOT, "assets", "img", f"open-{k}.png"))
        vids.append(f'      <img id="open{k}" class="clip" src="assets/img/open-{k}.png" alt="" data-start="{max(0.0, round(k / 30 - 0.002, 4))}" data-duration="0.0333" data-track-index="{10 + k}" />')
    for k, fz in enumerate(ED.get("freeze", [])):   # a jump cut of the recording just inside a shot edge: that frame, held
        still(fz["frame"], os.path.join(ROOT, "assets", "img", f"freeze-{k}.png"))
        vids.append(f'      <img id="freeze{k}" class="clip" src="assets/img/freeze-{k}.png" alt="" data-start="{fz["start"]}" data-duration="{fz["duration"]}" data-track-index="{14 + k}" />')
    hold = ED["hold"]
    if hold["duration"] > 0:                     # her last frame, held under the closing overlay
        nlast = int(round(shots[-1]["media_end"] * 30)) - 1
        still(nlast, os.path.join(ROOT, "assets", "img", "last.png"))
        vids.append(f'      <img id="hold" class="clip" src="assets/img/last.png" alt="" data-start="{hold["start"]}" data-duration="{hold["duration"]}" data-track-index="{len(shots)}" />')
    bt = ED.get("beat")
    if bt:                                       # the beat before the CTA: her last frame of «…neerlandés.» held, room tone under it
        still(bt["frame"], os.path.join(ROOT, "assets", "img", "beat.png"))
        vids.append(f'      <img id="beat" class="clip" src="assets/img/beat.png" alt="" data-start="{bt["start"]}" data-duration="{bt["duration"]}" data-track-index="{len(shots) + 1}" />')
        roomtone(bt, os.path.join(ROOT, "assets", "audio", "roomtone.wav"))
        auds.append(f'    <audio id="room" src="assets/audio/roomtone.wav" data-start="{bt["start"]}" data-duration="{bt["duration"]}" data-track-index="52" data-volume="1"></audio>')
    html = HEAD.replace("«FONTS»", FONTS + "\n") + f"""  <body>
    <div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{T}">
    <div id="shotbox" class="shot"><div id="zwc" class="zw" data-layout-allow-overflow style="transform-origin: {FACE[0]}px {FACE[1]}px;">
{chr(10).join(vids)}
    </div></div>
{chr(10).join(hosts)}
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // her framing: still on the hook (the opening zoom is added by tools/open_zoom.py); each later stretch of her its own look, set on its
      // first frame (a cut or a jump cut of the recording), with a +2 % drift. On the CTA she stays full frame.
{chr(10).join(ztl)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(os.path.join(ROOT, "index.html"), "w").write(html)


def main():
    os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, "compositions")):
        if f.endswith(".html"):
            os.remove(os.path.join(ROOT, "compositions", f))
    sfx_all = []                                      # no sound on the opening zoom: the reference has none, only the voice
    k = nw = 0; prev_end = -1.0
    for ins in ED["inserts"]:
        after_her = abs(ins["start"] - prev_end) > 1e-3; html, sfx = stock(ins, k, nw if after_her else None); k += 1; nw += after_her
        prev_end = round(ins["start"] + ins["duration"], 3)
        open(os.path.join(ROOT, "compositions", f"{ins['id']}.html"), "w").write(html)
        sfx_all += [(ins["start"] + t, name, vol, *rest) for t, name, vol, *rest in sfx]
    overlays = []
    for cid, fn in SCENES + (("outro", outro),):
        html, t0, d, *osfx = fn()
        open(os.path.join(ROOT, "compositions", f"{cid}.html"), "w").write(html)
        sfx_all += [(t0 + t, name, vol) for t, name, vol in (osfx[0] if osfx else [])]
        overlays.append((cid, t0, d))
    caps, npages = captions()
    open(os.path.join(ROOT, "compositions", "captions.html"), "w").write(caps)
    index(sorted(sfx_all, key=lambda x: x[0]), overlays)
    print(f"index.html + {len(ED['inserts'])} inserts + {len(overlays)} overlays + captions ({npages} pages) · total {TOTAL}s · {len(sfx_all)} sfx")


if __name__ == "__main__":
    main()
