#!/usr/bin/env python3
"""Generate UGC ad #8 «No es para mí» (video B) from edit.json:

    python3 tools/edit.py && python3 tools/build_audio.py && python3 tools/gen.py

  index.html                  her (one take, cut to the chosen pieces), her framing, the music bed, the sound effects
  compositions/stock-*.html   a clip full frame while she describes a situation (her voice goes on)
  compositions/quote.html     the hook: headline «“El neerlandés / no es para mí.”», there from frame 0
  compositions/hardest.html   headline «Lo más difícil / ya lo hiciste.»
  compositions/spanish.html   headline «En español, / se entiende.»
  compositions/neighbour.html rows: Tú «Blijf je eten?» / Vecina «Ja, gezellig!»
  compositions/list.html      she counts on her fingers: three rows, and the line moves down them with her voice
  compositions/close.html     the hook turned round: headline «El neerlandés / sí es para ti.»
  compositions/outro.html     the CTA: only the button «Haz clic en el botón» under her captions (no shade, no logo)
  compositions/captions.html  white captions word by word (≤3–4 words a page), always on; the key words in CAPITALS

All the type over the picture is tools/linea.py («letra y línea»); there is no full-screen ground anywhere. A second line of a
headline rises at most 0.35 s after the first (client).
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *          # noqa: F401,F403
from linea import CAPTION_CSS, Scene

FACE = (545, 780)                       # zoom origin in the 1080×1920 take (her face is at y ≈ 560–1080)
# Her framing per stretch: (scale, y). TOP(s) keeps the top edge of the take on the top edge of the screen, so she sits
# lower and the ceiling above her hair is free for the type. Two contiguous stretches differ by ≥ 6 %.
# The opening zoom is not here: tools/open_zoom.py. The hook is her plain shot.
TOP = lambda s: (s, "top")
LOOK = [TOP(1.10),      # 4.7  «Ya hiciste lo más difícil…»: headline
        (1.06, 0),      # 9.4  «Comparado con eso…»
        (1.0, 0),       # 17.2 «que es como si estuvieras aprendiendo dos idiomas…»
        TOP(1.12),      # 20.5 (the recording's jump cut) «Pero si te explican en español…»: headline
        (1.0, 0),       # 24.5 «Y un día te pasa algo pequeño…» (she leans in by herself)
        (1.08, 0),      # 29.0 «neerlandés en la panadería»
        (1.0, 0),       # 36.6 «Nosotros te acompañamos hasta que ese día llegue»
        TOP(1.12),      # 42.6 the list
        TOP(1.20),      # 46.4 (jump cut: two fingers → three) the list goes on; then the closing headline comes in
        TOP(1.10)]      # 50.4 «Este año puede ser tuyo.»: the headline goes on
CTA_LOOK = [(1.0, 0)]                    # the CTA: her plain full frame
OPEN_STILLS = 4


# ============================================================================== stock clips
ORIGIN = {"stock-boxes": "35% 20%", "stock-hug": "40% 30%", "stock-study": "45% 35%", "stock-tired": "50% 25%", "stock-door": "55% 35%",
          "stock-neighbour": "60% 0%", "stock-life": "40% 25%"}          # keep heads in frame while the clip pushes in
PUSH = {"stock-study": (1.0, 1.08), "stock-hug": (1.0, 1.02), "stock-door": (1.0, 1.02)}     # she hardly moves / the crop already moves


def stock(ins, k, whoosh=True):
    """a clip full frame, a slow push, nothing else: no shade (the captions carry their own shadow)."""
    P = f"s{k}"; d = ins["duration"]; s0, s1 = PUSH.get(ins["id"], (1.0, 1.05))
    css = """
    #«P»-z { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: «ORG»; }
    #«P»-v { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; object-fit: cover; }
"""
    body = f"""    <div id="{P}-z" data-layout-allow-overflow><video id="{P}-v" class="clip" src="{ins['src']}" muted playsinline data-start="0" data-duration="«D»" data-track-index="1"></video></div>"""
    js = """
      tl.fromTo(q("z"), { scale: «S0» }, { scale: «S1», duration: «D», ease: "none" }, 0);
"""
    sfx = [(-0.30, "whoosh-short" if k % 2 == 0 else "whoosh-alt", 0.06)] if whoosh else []   # none on a stock→stock cut
    return comp(ins["id"], d, P, css, body, js, {"ORG": ORIGIN.get(ins["id"], "50% 35%"), "S0": s0, "S1": s1}), sfx


# ============================================================================== type and line, over the picture (tools/linea.py)
def quote():
    """the hook: what the viewer has thought, in her own words; there from frame 0, gone before «escucha esto»."""
    b = ED["shots"][1]["start"]; s = Scene("quote", "qu", 0.0, b)
    s.shade(); s.headline("“El neerlandés", "no es para mí.”")
    s.leave(at("escucha") - 0.10)
    return s.build(comp)


def hardest():
    a, b = ED["shots"][1]["start"], INS["stock-boxes"]["start"]; s = Scene("hardest", "ha", a, b); t = at("ya", a)
    s.shade(t=a + 0.03); s.headline("Lo más difícil", "ya lo hiciste.", ta=t - 0.03, tb=t + 0.30)
    return s.build(comp)


def spanish():
    a = next(j for j in ED["jumps"]); b = next(x["start"] for x in ED["shots"] if x["start"] > a + 0.1)
    s = Scene("spanish", "sp", a, b); t = at("en", a)
    s.shade(t=t - 0.10); s.headline("En español,", "se entiende.", ta=t - 0.05, tb=t + 0.28)
    s.leave(b - 0.24)
    return s.build(comp)


def neighbour():
    """«con tu vecina»: you ask her to stay for dinner, what people say on that sofa; «y te contestan en neerlandés»: she answers, in Dutch."""
    a, b = ins_t("stock-neighbour"); s = Scene("neighbour", "ne", a, b); te = at("te", a)
    s.shade(0.52)
    s.rows([("Tú", "Blijf je eten?", a, "on line"), ("Vecina", "Ja, gezellig!", te, "on line")])
    s.fill(0, at("con", a), till("vecina", a))
    s.off(0, te - 0.05)
    s.fill(1, at("contestan", a), till("neerlandes", a))
    return s.build(comp)


def lista():
    """«Lecciones grabadas… clases en directo y grupos de conversación»: the three rows are there from her first frame, quiet; each
    turns white on its words and the line moves down to it, as she counts on her fingers."""
    a = INS["stock-teacher-3"]["start"] + INS["stock-teacher-3"]["duration"]; a = round(a, 3)
    out = till("conversacion", a) + 0.30; s = Scene("list", "li", a, out + 0.25)
    s.shade()
    s.rows([(None, "Lecciones grabadas", None, "line"), (None, "Clases en directo", None, "line"), (None, "Grupos de conversación", None, "line")], y=142, rh=104)
    T = [(at("lecciones", a), till("grabadas", a)), (at("clases", a), till("directo", a)), (at("grupos", a), till("conversacion", a))]
    for n, (x, y) in enumerate(T):
        s.on(n, x - 0.05); s.fill(n, x, y)
        if n < 2:
            s.off(n, T[n + 1][0] - 0.10)
    s.leave(out)
    return s.build(comp)


def close():
    """the hook turned round. It comes in on her «neerlandés» and goes on across the cut to «Este año puede ser TUYO»."""
    b = ED["outro"]; t = at("neerlandes", at("miedo")); a = round(t - 0.15, 3); s = Scene("close", "cl", a, b)
    s.shade(t=a); s.headline("El neerlandés", "sí es para ti.", ta=t - 0.05, tb=t + 0.28)
    s.leave(b - 0.24)
    return s.build(comp)


# ============================================================================== the CTA
def outro():
    """she stays full frame, nothing behind, no shade, no logo; the captions in their place and under them only the button."""
    import cta_button as B
    P = "o"; t0 = ED["outro"]; d = round(TOTAL - t0, 3)
    clic, boton = round(at("clic", t0) - t0, 3), round(at("boton", t0) - t0, 3)
    enter = round(at("haz", t0) - 0.29 - t0, 3)      # the cut lands on her alone; the button is whole just as she says «haz clic»
    return comp("outro", d, P, B.CSS, B.BODY, B.js(clic, boton, enter)), t0, d, [(clic, "click-soft", 0.18)]


# ============================================================================== captions
KEEP = [["para", "ti"], ["no", "es", "para"], ["escucha", "esto"], ["lo", "mas", "dificil"], ["tu", "pais"], ["de", "cero"], ["tus", "seres", "queridos"], ["con", "eso"],
        ["mucho", "mas", "cerca"], ["de", "lo", "que", "crees"], ["a", "muchos"], ["del", "ingles"], ["dos", "idiomas"], ["a", "la", "vez"], ["en", "espanol"],
        ["mucho", "mas", "sentido"], ["un", "dia"], ["algo", "pequeno"], ["la", "panaderia"], ["tu", "vecina"], ["en", "neerlandes"], ["ese", "dia"], ["por", "fin"],
        ["vives", "aqui"], ["de", "verdad"], ["un", "equipo"], ["tu", "idioma"], ["cuando", "tu", "puedas"], ["en", "directo"], ["de", "conversacion"],
        ["el", "miedo"], ["este", "ano"], ["el", "boton"], ["de", "abajo"], ["el", "formulario"], ["nuestro", "equipo"], ["te", "atendera"], ["una", "persona"]]
GLUE = {"y", "que", "con", "los", "las", "la", "el", "de", "del", "por", "en", "un", "una", "te", "tu", "tus", "cuando", "si", "a", "al",
        "lo", "ni", "es", "para", "mas", "muy", "se", "o", "quien", "ese", "esa", "nunca", "no", "pero", "porque", "mientras"}
ARTICLE = {"el", "la", "los", "las", "un", "una", "del", "al", "tus", "tu", "ese", "esa"}
CLITIC = {"te", "me", "se", "le", "les", "nos", "os", "lo"}


def captions():
    P = "cap"
    bounds = sorted({0.0, ED["outro"]} | set(ED["jumps"]) | {s["start"] for s in ED["shots"]} | {i["start"] for i in ED["inserts"]}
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
    before: plain (×1) until the first cut; then each stretch of her (a shot, or the part of it between inserts, split
    again on the recording's own jump cuts) its own LOOK, set exactly on its first frame, with an almost invisible push
    (+2 %); no punch-ins. On the CTA the CTA_LOOKs."""
    G = ED["girl"]; Z = []; shots = ED["shots"]; outro = ED["outro"]; jumps = sorted(ED["jumps"]); looks = iter(LOOK)
    def tw(t0, t1, s0, s1, y):
        ty = lambda s: round(FACE[1] * (s - 1), 2) if y == "top" else y
        Z.append((round(t0, 3), round(t1 - t0 - 0.004, 3), "none", {"scale": round(s1, 3), "x": 0, "y": ty(s1)}, {"scale": round(s0, 3), "x": 0, "y": ty(s0)}))
    tw(0.0, 0.1, 1.0, 1.0, 0)                          # the hook: her plain shot (the opening zoom is tools/open_zoom.py)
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
      // her framing: plain on the hook (the opening zoom is added by tools/open_zoom.py); each later stretch of her its own look, set on its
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
    k = 0; prev_end = -1.0
    for ins in ED["inserts"]:
        html, sfx = stock(ins, k, whoosh=abs(ins["start"] - prev_end) > 1e-3); k += 1
        prev_end = round(ins["start"] + ins["duration"], 3)
        open(os.path.join(ROOT, "compositions", f"{ins['id']}.html"), "w").write(html)
        sfx_all += [(ins["start"] + t, name, vol, *rest) for t, name, vol, *rest in sfx]
    overlays = []
    for cid, fn in (("quote", quote), ("hardest", hardest), ("spanish", spanish), ("neighbour", neighbour), ("list", lista), ("close", close), ("outro", outro)):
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
