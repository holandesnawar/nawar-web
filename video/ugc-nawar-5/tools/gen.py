#!/usr/bin/env python3
"""Generate UGC ad #5 («La vida que viniste a buscar») for the variant in edit.json:

    VARIANT=1 python3 tools/edit.py && python3 tools/build_audio.py && python3 tools/gen.py   (or VARIANT=2)

  index.html                  her (one take, cut to the chosen pieces), her framing, the music bed, the sound effects
  compositions/stock-*.html   a stock clip full frame while she describes a situation (her voice goes on)
  compositions/pains.html     «porque mientras exista alguien que te traduzca…»: the three situations as rows
  compositions/hook.html      the audience chip of the hook (glass, top)
  compositions/outro.html     the closing card: she shrinks into a rounded frame; new logo, the line, the CTA button
  compositions/captions.html  white captions word by word (≤3 words a page), always on, a key word in sky blue
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *          # noqa: F401,F403

V = ED["variant"]
FACE = (580, 720)                       # her face (zoom origin) in the 1080×1920 take
ZOOM_IN = (round(ED["zoom_word_t"] - 0.25, 3), 0.24, 1.15, 1.5)  # t0, duration, scale from, to: the stop-scroll snap (7 frames)
ZOOM_SETTLE = 1.25                                                 # …then it eases back to this by the first cut
FRAME = dict(l=90, t=171, r=90, b=845, rad=44)                     # her rounded frame on the closing card (inset; below the
                                                                   # platforms' top UI band)
FRAME_LOOK = dict(scale=0.88, x=-40, y=-115)                       # her framing inside it
SHRINK = 0.45                                                      # she shrinks into the frame during the beat, before «Si»
OPEN_STILLS = 4


# ============================================================================== stock clips
ORIGIN = {"stock-workhard": "50% 22%", "stock-appt": "50% 30%"}     # keep heads in frame while the clip pushes in


def stock(ins, k, whoosh=True):
    P = f"s{k}"; d = ins["duration"]
    css = """
    #«P»-z { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: «ORG»; }
    #«P»-v { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; object-fit: cover; }
    #«P»-scrim { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(6,6,22,0.14) 0%, rgba(6,6,22,0) 16%,
      rgba(6,6,22,0) 54%, rgba(6,6,22,0.40) 68%, rgba(6,6,22,0.46) 82%, rgba(6,6,22,0.40) 100%); }
"""
    body = f"""    <div id="{P}-z" data-layout-allow-overflow><video id="{P}-v" class="clip" src="{ins['src']}" muted playsinline data-start="0" data-duration="«D»" data-track-index="1"></video></div>
    <div id="{P}-scrim"></div>"""
    js = """
      tl.fromTo(q("z"), { scale: 1.12, filter: "blur(7px)" }, { scale: 1.02, filter: "blur(0px)", duration: 0.32, ease: "power3.out" }, 0);
      tl.set(q("z"), { filter: "none" }, 0.33);
      tl.fromTo(q("z"), { scale: 1.02 }, { scale: 1.075, duration: «D» - 0.34, ease: "none", immediateRender: false }, 0.34);
"""
    sfx = [(-0.30, "whoosh-short" if k % 2 == 0 else "whoosh-alt", 0.09)] if whoosh else []   # none on a stock→stock cut
    return comp(ins["id"], d, P, css, body, js, {"ORG": ORIGIN.get(ins["id"], "50% 42%")}), sfx


# ============================================================================== the three situations
def pains(ins):
    """«…alguien que te traduzca o que te cambie el inglés»: the two situations she has named, as a quick recap, then on
    «traduzca» the third in action blue (the other two dim); NL → GB badge on «inglés». Her payoff «nunca te va a tocar
    hablar a ti» is left to her (back on camera). Block centred in the space above the captions (y 520–1156)."""
    P = "pn"; d = ins["duration"]; t0 = ins["start"]
    c = dict(TRA=round(at("traduzca", t0) - t0, 3), ING=round(at("ingles", t0) - t0, 3))
    rows = [("school", "En el colegio", "Solo asientes"), ("work", "En el trabajo", "Te las callas"),
            ("trans", "Te traducen", "o te cambian al inglés")]
    css = """
    #pn-g1 { left: -260px; top: 40px; width: 1100px; height: 1100px; }
    #pn-g2 { left: 420px; top: 1000px; width: 900px; height: 900px; opacity: 0.6; }
    #pn-kick { top: 516px; }
    #pn-kick span { font-family: "Inter", sans-serif; font-weight: 700; font-size: 26px; letter-spacing: 0.18em; text-transform: uppercase;
      color: «SKY2»; display: flex; align-items: center; gap: 18px; }
    #pn-kick i { display: block; width: 44px; height: 2px; background: rgba(140,196,255,0.6); }
    .pn-card { position: absolute; left: 140px; width: 800px; height: 168px; border-radius: 28px; display: flex; align-items: center; gap: 30px;
      padding: 0 34px; box-sizing: border-box; }
    .pn-ico { width: 100px; height: 100px; flex: 0 0 100px; border-radius: 26px; background: «ACTION»; color: #FFFFFF; display: flex;
      align-items: center; justify-content: center; }
    .pn-ico svg { width: 56px; height: 56px; display: block; }
    .pn-txt { display: flex; flex-direction: column; gap: 6px; min-width: 0; }
    .pn-lab { font-family: "Inter", sans-serif; font-weight: 600; font-size: 29px; line-height: 1.15; color: rgba(247,250,255,0.72); white-space: nowrap; }
    .pn-main { font-weight: 700; font-size: 46px; line-height: 1.1; letter-spacing: -0.015em; color: «WHITE»; white-space: nowrap; }
    #pn-c0 { top: 590px; } #pn-c1 { top: 778px; } #pn-c2 { top: 966px; height: 190px; }
    #pn-c2 .pn-main { font-size: 42px; }
    #pn-c2 .pn-lab { color: rgba(255,255,255,0.86); }
    #pn-hl { position: absolute; left: 140px; top: 966px; width: 800px; height: 190px; border-radius: 28px; background: «ACTION»; }
    #pn-c2 .pn-ico { background: «WHITE»; color: «ACTION»; }
    #pn-flags { position: absolute; right: 168px; top: 934px; height: 62px; padding: 0 12px; border-radius: 999px; display: flex;
      align-items: center; gap: 6px; color: «WHITE»; background: «DEEP»; box-shadow: inset 0 0 0 1.5px rgba(247,250,255,0.28); }
    #pn-flags .pn-flag { width: 42px; height: 42px; flex: 0 0 42px; border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 2px rgba(247,250,255,0.95); }
    #pn-flags .pn-flag svg { width: 42px; height: 42px; display: block; }
    #pn-flags .pn-arr svg { width: 30px; height: 30px; display: block; }
"""
    cards = []
    for n, (ic, lab, main) in enumerate(rows):
        cards.append(f'    <div id="pn-c{n}" class="pn-card pn-glass"><div class="pn-ico">{ICON[ic]}</div>'
                     f'<div class="pn-txt"><div class="pn-lab">{lab}</div><div class="pn-main">{main}</div></div></div>')
    body = f"""    <div class="pn-full pn-deep"><div id="pn-g1" class="pn-glow" data-layout-allow-overflow></div><div id="pn-g2" class="pn-glow" data-layout-allow-overflow></div></div>
    <div id="pn-kick" class="pn-row"><span><i></i>Lo que vives hoy<i></i></span></div>
    <div id="pn-hl"></div>
{chr(10).join(cards)}
    <div id="pn-flags"><div class="pn-flag">{FLAG_NL}</div><div class="pn-arr">{ICON['arrow']}</div><div class="pn-flag">{FLAG_GB}</div></div>"""
    js = """
      tl.fromTo(q("g1"), { x: 0, y: 0 }, { x: 60, y: 40, duration: «D», ease: "none" }, 0);
      tl.fromTo(q("kick"), { opacity: 0.35, y: 10 }, { opacity: 1, y: 0, duration: 0.22, ease: "power2.out" }, 0);
      tl.fromTo(q("c0"), { opacity: 0.2, x: 50 }, { opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }, 0);
      tl.fromTo(q("c1"), { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.32, ease: "power3.out" }, 0.16);
      tl.fromTo(q("c2"), { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.38, ease: "power3.out" }, «TRA» - 0.15);
      tl.fromTo(q("hl"), { opacity: 0, scaleX: 0.92 }, { opacity: 1, scaleX: 1, duration: 0.4, ease: "power3.out" }, «TRA» - 0.05);
      tl.to([q("c0"), q("c1")], { opacity: 0.42, duration: 0.35, ease: "power2.out" }, «TRA» - 0.05);
      tl.fromTo(q("flags"), { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }, «ING» - 0.1);
"""
    sfx = [(-0.30, "whoosh-short", 0.09), (0.16, "pop", 0.06), (c["TRA"] - 0.15, "pop", 0.09), (c["ING"] - 0.1, "click-soft", 0.12)]
    return comp("pains", d, P, css, body, js, c), sfx


# ============================================================================== the hook chip
def hook():
    P = "h"; sh1 = ED["shots"][0]; t0 = 0.0          # on screen from frame 0: who this is for, before she finishes the hook
    end = min([i["start"] for i in ED["inserts"]] + [sh1["start"] + sh1["duration"]]); d = round(end - t0, 3)
    css = """
    #h-row { top: 206px; }
    #h-chip { display: flex; align-items: center; gap: 18px; height: 90px; padding: 0 38px 0 20px; border-radius: 999px;
      background: rgba(22,14,112,0.66); box-shadow: inset 0 0 0 1.5px rgba(247,250,255,0.30); backdrop-filter: blur(16px);
      font-family: "Inter", sans-serif; font-weight: 600; font-size: 37px; line-height: 1; color: «WHITE»; white-space: nowrap; }
    #h-chip b { font-weight: 700; color: «SKY2»; }
    #h-chip .h-flag { width: 52px; height: 52px; flex: 0 0 52px; }
    #h-chip .h-flag svg { width: 52px; height: 52px; }
"""
    body = f"""    <div id="h-row" class="h-row"><div id="h-chip"><div class="h-flag">{FLAG_NL}</div><span>Para hispanohablantes en <b>Holanda</b></span></div></div>"""
    js = """
      tl.fromTo(q("chip"), { opacity: 1, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.35, ease: "power2.out" }, 0);
      tl.to(q("chip"), { opacity: 0, y: -10, duration: 0.2, ease: "power2.in" }, «D» - 0.22);
"""
    return comp("hook", d, P, css, body, js), t0, d, []


# ============================================================================== the closing card
def outro():
    P = "o"; t0 = ED["card"]; d = round(TOTAL - t0, 3)     # from the beat before the CTA: she shrinks, the card forms
    c = dict(HAZ=round(at("haz", t0) - t0, 3), CLIC=round(at("clic", t0) - t0, 3), ABA=round(at("abajo", t0) - t0, 3),
             FORM=round(at("formulario", t0) - t0, 3), END=round(ED["speech_end"] - t0, 3))
    F = FRAME
    css = f"""
    #o-ring {{ position: absolute; left: {F['l']}px; top: {F['t']}px; width: {1080 - F['l'] - F['r']}px; height: {1920 - F['t'] - F['b']}px;
      border-radius: {F['rad']}px; box-shadow: 0 0 0 2px rgba(140,196,255,0.55), 0 0 0 10px rgba(77,163,255,0.10); }}
    #o-logo {{ top: 1139px; }}
    #o-logo img {{ display: block; width: 500px; height: auto; }}
    #o-line {{ top: 1301px; }}
    #o-line div {{ font-weight: 600; font-size: 44px; line-height: 58px; letter-spacing: -0.01em; text-align: center; color: «WHITE»; }}
    #o-line b {{ font-weight: 800; color: «SKY2»; }}
    #o-btnrow {{ top: 1463px; }}
    #o-btn {{ position: relative; width: 780px; height: 116px; border-radius: 999px; background: «ACTION»; overflow: hidden;
      box-shadow: inset 0 0 0 2px rgba(255,255,255,0.22), inset 0 -8px 18px rgba(14,10,90,0.22);
      display: flex; align-items: center; justify-content: center; gap: 20px;
      font-weight: 700; font-size: 46px; line-height: 1; letter-spacing: -0.01em; color: #FFFFFF; white-space: nowrap; }}
    #o-btn span {{ padding-top: 3px; }}
    #o-shine {{ position: absolute; left: -220px; top: 0; width: 160px; height: 116px;
      background: linear-gradient(100deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.35) 50%, rgba(255,255,255,0) 100%); }}
    #o-arrow {{ top: 1601px; }}
    #o-arrow svg {{ display: block; width: 62px; height: 62px; color: «SKY2»; }}
"""
    body = f"""    <div id="o-ring"></div>
    <div id="o-logo" class="o-row"><img src="assets/img/logo-principal-oscuro.png" alt="Holandés Nawar" /></div>
    <div id="o-line" class="o-row"><div>La vida que viniste a buscar<br/>se habla en <b>neerlandés</b></div></div>
    <div id="o-btnrow" class="o-row"><div id="o-btn"><div id="o-shine" data-layout-allow-overflow></div><span>Rellena el formulario</span></div></div>
    <div id="o-arrow" class="o-row"><div id="o-arrow-in">{ICON['down']}</div></div>"""
    js = """
      tl.fromTo(q("ring"), { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out" }, 0.3);
      tl.fromTo(q("logo"), { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.4);
      tl.fromTo(q("line"), { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.62);
      tl.fromTo(q("btnrow"), { opacity: 0, y: 30, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.42, ease: "back.out(1.6)" }, Math.max(0.9, «HAZ» - 0.12));
      tl.fromTo(q("btn"), { scale: 1 }, { keyframes: [{ scale: 0.95, duration: 0.09, ease: "power2.out" }, { scale: 1, duration: 0.22, ease: "back.out(2)" }],
        immediateRender: false }, «CLIC» - 0.02);
      tl.fromTo(q("arrow"), { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }, «ABA» - 0.1);
      tl.fromTo(q("arrow-in"), { y: 0 }, { keyframes: [{ y: 14, duration: 0.3, ease: "sine.inOut" }, { y: 0, duration: 0.3, ease: "sine.inOut" },
        { y: 14, duration: 0.3, ease: "sine.inOut" }, { y: 0, duration: 0.3, ease: "sine.inOut" }, { y: 14, duration: 0.3, ease: "sine.inOut" },
        { y: 0, duration: 0.3, ease: "sine.inOut" }], immediateRender: false }, «ABA» + 0.15);
      tl.fromTo(q("shine"), { x: 0 }, { x: 1200, duration: 0.8, ease: "power2.inOut" }, «FORM»);
      tl.fromTo(q("shine"), { x: 0 }, { x: 1200, duration: 0.8, ease: "power2.inOut", immediateRender: false }, «END» - 0.3);
"""
    sfx = [(-0.12, "whoosh-alt", 0.12), (max(0.9, c["HAZ"] - 0.12), "pop", 0.09), (c["CLIC"] - 0.02, "click-soft", 0.22), (c["ABA"] - 0.1, "pop", 0.06)]
    return comp("outro", d, P, css, body, js, c), t0, d, sfx


# ============================================================================== captions
KEEP = [["no", "te", "sientes"], ["en", "casa"], ["te", "callas"], ["en", "holanda"], ["toda", "tu", "familia"], ["trabajo", "duro"], ["tus", "hijos"],
        ["solo", "asientes"], ["las", "citas"], ["el", "ingles"], ["a", "ti"], ["los", "anos"], ["un", "futuro", "mejor"],
        ["gran", "esfuerzo"], ["te", "las", "callas"], ["en", "neerlandes"], ["el", "boton"], ["el", "formulario"], ["nuestro", "equipo"],
        ["te", "atendera"], ["escucha", "esto"], ["ser", "tu"], ["le", "escuche"], ["lo", "escuchen"], ["te", "cuesta"]]
GLUE = {"y", "que", "con", "los", "las", "la", "el", "de", "del", "por", "en", "un", "una", "te", "tu", "tus", "cuando", "si", "a", "al",
        "lo", "ni", "es", "para", "mas", "muy", "se", "o", "quien", "ese", "esa", "nunca", "no", "pero", "porque", "mientras"}
ARTICLE = {"el", "la", "los", "las", "un", "una", "del", "al", "tus", "tu", "ese", "esa"}
CLITIC = {"te", "me", "se", "le", "les", "nos", "os", "lo"}


def captions():
    P = "cap"
    bounds = sorted({0.0, ED["outro"], ED["card"]} | {s["start"] for s in ED["shots"]} | {i["start"] for i in ED["inserts"]}
                    | {round(i["start"] + i["duration"], 3) for i in ED["inserts"]})
    def region(t):
        return max(b for b in bounds if b <= t + 0.06)        # a word a hair before a cut (Scribe lag) belongs after it
    nw = [norm(w["text"]) for w in WORDS]; inside = set()
    hl = {i for grp in ED["hl"] for i in grp}
    for ph in KEEP + [[nw[i] for i in grp] for grp in ED["hl"]]:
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
        chars = sum(len(WORDS[j]["text"]) + 1 for j in pg) - 1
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
    end_all = round(min(TOTAL, ED["speech_end"] + 0.5), 3)
    first_up = True
    for k, pg in enumerate(pages):
        r0 = region(WORDS[pg[0]]["t"])
        t0 = 0.0 if k == 0 else max(0.0, WORDS[pg[0]]["t"] - 0.05, r0)
        if k and r0 > 0 and WORDS[pg[0]]["t"] - r0 < 0.35 and (k == 0 or region(WORDS[pages[k - 1][0]]["t"]) != r0):
            t0 = r0                                   # a new shot never opens without its caption (no blank frame)
        if WORDS[pg[0]]["t"] >= ED["outro"] - 0.06 and first_up:
            t0 = max(t0, round(ED["card"] + SHRINK, 3)); first_up = False   # the CTA captions start once she is in her frame
        t1 = (WORDS[pages[k + 1][0]]["t"] - 0.05) if k + 1 < len(pages) else end_all
        nxt = min([x for x in bounds if x > r0 + 1e-6], default=None)
        if nxt is not None and nxt < t1 and not (r0 >= ED["outro"] - 1e-3):
            t1 = nxt
        if k + 1 < len(pages):
            t1 = max(t1, t0 + 0.05)
        spans = " ".join('<span id="cap-w%d-%d" class="cap-w%s">%s</span>' % (
            k, n, " cap-hl" if i in hl else "", WORDS[i]["text"] + (WORDS[i].get("punct") or "").replace(":", "").replace(";", ""))
            for n, i in enumerate(pg))
        up = " cap-up" if WORDS[pg[0]]["t"] >= ED["outro"] - 0.06 else ""
        body.append('    <div id="cap-g%d" class="cap-g%s">%s</div>' % (k, up, spans))
        js.append('      tl.fromTo(q("g%d"), { opacity: %d }, { opacity: 1, duration: 0.01 }, %.3f);' % (k, 1 if k == 0 else 0, t0))
        js.append('      tl.set(q("g%d"), { opacity: 0 }, %.3f);' % (k, t1))
        for n, i in enumerate(pg if k else []):
            a = t0 if n == 0 else max(t0, WORDS[i]["t"] - 0.05)
            js.append('      tl.fromTo(q("w%d-%d"), { opacity: 0, y: 10, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.12, ease: "power2.out" }, %.3f);' % (k, n, a))
    css = """
    .cap-g { position: absolute; left: 140px; top: 1258px; width: 800px; height: 164px; display: flex; flex-wrap: wrap; align-content: center;
      justify-content: center; column-gap: 17px; row-gap: 0px; opacity: 0; }
    .cap-up { top: 917px; height: 140px; }
    .cap-w { display: inline-block; font-weight: 800; font-size: 66px; line-height: 78px; letter-spacing: -0.015em; white-space: nowrap;
      color: #FFFFFF; transform-origin: 50% 70%;
      text-shadow: 0 2px 4px rgba(10,6,60,0.62), 0 4px 18px rgba(10,6,60,0.50), 0 0 2px rgba(10,6,60,0.45); }
    .cap-up .cap-w { font-size: 60px; line-height: 70px; }
    .cap-g .cap-hl { color: «SKY2»; }
"""
    return comp("captions", TOTAL, P, css, "\n".join(body), "\n".join(js) + "\n"), len(body)


# ============================================================================== her framing
def zooms():
    G = ED["girl"]; Z = []; shots = ED["shots"]; outro = ED["outro"]
    def push(t0, t1, s0, s1):
        Z.append((round(t0, 3), round(t1 - t0 - 0.004, 3), "none", {"scale": round(s1, 3)}, {"scale": round(s0, 3)}))
    def punch(t, s, d=0.22):
        Z.append((round(t - 0.05, 3), d, "power3.out", {"scale": round(s, 3)}, None))
    z0, zd, zs0, zs1 = ZOOM_IN
    first_cut = min([i["start"] for i in ED["inserts"]] + [shots[0]["duration"]])
    push(0.0, z0, zs0 - 0.03, zs0)                                   # frame 0 already framed a touch closer, alive
    Z.append((z0, zd, "expo.out", {"scale": zs1}, {"scale": zs0}))   # the snap onto her face
    Z.append((round(z0 + zd, 3), round(first_cut - z0 - zd - 0.004, 3), "sine.inOut", {"scale": ZOOM_SETTLE}, {"scale": zs1}))
    PUNCH = {"cuesta": 0.09, "afuera": 0.09, "anos": 0.08, "tu": 0.08, "neerlandes": 0.12, "callas": 0.08, "escuchen": 0.06, "escuche": 0.06}
    LOOK = [1.08, 1.0, 1.15, 1.04, 1.12, 1.02, 1.17, 1.06]
    used = [0]; prev = [None, -1.0]
    def stretch(a, b):
        s0 = LOOK[used[0] % len(LOOK)]; used[0] += 1
        while prev[0] is not None and abs(a - prev[1]) < 0.06 and abs(s0 - prev[0]) < 0.06:
            s0 = LOOK[used[0] % len(LOOK)]; used[0] += 1
        pw = [w for w in WORDS if a + 0.25 <= w["t"] < b - 0.3 and norm(w["text"]) in PUNCH]
        if pw:
            t = pw[0]["t"]; k = PUNCH[norm(pw[0]["text"])]
            push(a, t - 0.05, s0, s0 + 0.015); punch(t, s0 + k); push(t + 0.2, b, s0 + k, s0 + k + 0.02)
            prev[:] = [s0 + k + 0.02, b]
        else:
            push(a, b, s0, s0 + 0.04); prev[:] = [s0 + 0.04, b]
    for g in G:
        for sh in shots:
            a0, b0 = max(g["start"], sh["start"]), min(g["end"], sh["start"] + sh["duration"])
            if sh is shots[-1]:
                b0 = g["end"] if g["end"] >= ED["clip_end"] - 1e-3 else b0
            if b0 - a0 <= 0.05 or sh["n"] == 1:
                continue
            if a0 >= outro - 1e-3:
                continue                                   # the closing card: framed below
            stretch(a0, b0)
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
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #160E70; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; background: #160E70; }
      #ground { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px;
        background: radial-gradient(ellipse 120% 70% at 50% 30%, #2B1FA8 0%, #160E70 50%, #0C0748 100%); }
      #ground-glow { position: absolute; left: 140px; top: 960px; width: 800px; height: 800px; border-radius: 50%;
        background: radial-gradient(circle, rgba(77,163,255,0.22) 0%, rgba(77,163,255,0.06) 45%, rgba(77,163,255,0) 70%); }
      .shot { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
      .zw { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; will-change: transform; }
      .zw video, .zw img { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
      #scrim { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px;
        background: linear-gradient(180deg, rgba(6,6,22,0) 0%, rgba(6,6,22,0) 58%, rgba(6,6,22,0.30) 70%, rgba(6,6,22,0.32) 84%, rgba(6,6,22,0.24) 100%); }
«FONTS»    </style>
  </head>
"""


def index(sfx_all, overlays):
    T = TOTAL; F = FRAME
    hosts = []
    for k, i in enumerate(ED["inserts"]):
        hosts.append(f'    <div id="{i["id"]}" data-composition-id="{i["id"]}" data-composition-src="compositions/{i["id"]}.html" data-start="{i["start"]}" data-duration="{i["duration"]}" data-track-index="{20 + k}" data-width="1080" data-height="1920"></div>')
    for k, (cid, t0, d) in enumerate(overlays):
        hosts.append(f'    <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{t0}" data-duration="{d}" data-track-index="{40 + k}" data-width="1080" data-height="1920"></div>')
    hosts.append(f'    <div id="captions" data-track-kind="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{T}" data-track-index="50" data-width="1080" data-height="1920"></div>')
    auds = [f'    <audio id="music" src="assets/audio/music-bed-v{V}.wav" data-start="0" data-duration="{T}" data-track-index="51" data-volume="1"></audio>']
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
            ztl.append(f'      tl.fromTo("#zwc", {jsd(frm)} }}, {jsd(to)}, duration: {du}, ease: "{ease}", immediateRender: false }}, {round(t, 3)});')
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
        still(nsrc, os.path.join(ROOT, "assets", "img", f"open-v{V}-{k}.png"))
        vids.append(f'      <img id="open{k}" class="clip" src="assets/img/open-v{V}-{k}.png" alt="" data-start="{max(0.0, round(k / 30 - 0.002, 4))}" data-duration="0.0333" data-track-index="{10 + k}" />')
    hold = ED["hold"]
    if hold["duration"] > 0:                     # her last frame, held on the closing card
        nlast = int(round(shots[-1]["media_end"] * 30)) - 1
        still(nlast, os.path.join(ROOT, "assets", "img", f"last-v{V}.png"))
        vids.append(f'      <img id="hold" class="clip" src="assets/img/last-v{V}.png" alt="" data-start="{hold["start"]}" data-duration="{hold["duration"]}" data-track-index="{len(shots)}" />')
    bt = ED.get("beat")
    if bt:                                       # the beat before the CTA: her last frame of «…neerlandés.» held, room tone under it
        still(bt["frame"], os.path.join(ROOT, "assets", "img", f"beat-v{V}.png"))
        vids.append(f'      <img id="beat" class="clip" src="assets/img/beat-v{V}.png" alt="" data-start="{bt["start"]}" data-duration="{bt["duration"]}" data-track-index="{len(shots) + 1}" />')
        roomtone(bt, os.path.join(ROOT, "assets", "audio", "roomtone.wav"))
        auds.append(f'    <audio id="room" src="assets/audio/roomtone.wav" data-start="{bt["start"]}" data-duration="{bt["duration"]}" data-track-index="52" data-volume="1"></audio>')
    o = ED["card"]
    clip0 = "inset(0px 0px 0px 0px round 0px)"
    clip1 = f"inset({F['t']}px {F['r']}px {F['b']}px {F['l']}px round {F['rad']}px)"
    fl = FRAME_LOOK
    html = HEAD.replace("«FONTS»", FONTS + "\n") + f"""  <body>
    <div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-duration="{T}">
    <div id="ground"><div id="ground-glow"></div></div>
    <div id="shotbox" class="shot" style="clip-path: {clip0};"><div id="zwc" class="zw" data-layout-allow-overflow style="transform-origin: {FACE[0]}px {FACE[1]}px;">
{chr(10).join(vids)}
    </div></div>
    <div id="scrim"></div>
{chr(10).join(hosts)}
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // her framing: frame 0 is her plain shot; the stop-scroll zoom on her face; then each stretch its own look, a slow
      // push and a punch on the key word (origin = her face). On the CTA she shrinks into the rounded frame of the card.
{chr(10).join(ztl)}
      tl.fromTo("#zwc", {{ filter: "blur(0px)" }}, {{ filter: "blur(4px)", duration: 0.05, ease: "power1.out", immediateRender: false }}, {ZOOM_IN[0]});
      tl.to("#zwc", {{ filter: "blur(0px)", duration: 0.12, ease: "power2.out" }}, {round(ZOOM_IN[0] + 0.05, 3)});
      tl.set("#zwc", {{ filter: "none" }}, {round(ZOOM_IN[0] + 0.18, 3)});
      tl.fromTo("#shotbox", {{ clipPath: "{clip0}" }}, {{ clipPath: "{clip1}", duration: {SHRINK}, ease: "power3.inOut", immediateRender: false }}, {round(o, 3)});
      tl.to("#zwc", {{ scale: {fl['scale']}, x: {fl['x']}, y: {fl['y']}, duration: {SHRINK}, ease: "power3.inOut" }}, {round(o, 3)});
      tl.fromTo("#zwc", {{ scale: {fl['scale']} }}, {{ scale: {fl['scale'] + 0.05}, duration: {round(T - o - SHRINK - 0.01, 3)}, ease: "none", immediateRender: false }}, {round(o + SHRINK + 0.005, 3)});
      tl.to("#scrim", {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {round(o, 3)});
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
    sfx_all = [(ZOOM_IN[0] - 0.17, "zoom", 0.2)]      # its peak (0.2 s into the sound) on the fastest frames of the snap
    k = 0; prev_end = -1.0
    for ins in ED["inserts"]:
        if ins["kind"] == "pains":
            html, sfx = pains(ins)
        else:
            html, sfx = stock(ins, k, whoosh=abs(ins["start"] - prev_end) > 1e-3); k += 1
        prev_end = round(ins["start"] + ins["duration"], 3)
        open(os.path.join(ROOT, "compositions", f"{ins['id']}.html"), "w").write(html)
        sfx_all += [(ins["start"] + t, name, vol, *rest) for t, name, vol, *rest in sfx]
    overlays = []
    for cid, fn in (("hook", hook), ("outro", outro)):
        html, t0, d, osfx = fn()
        open(os.path.join(ROOT, "compositions", f"{cid}.html"), "w").write(html)
        sfx_all += [(t0 + t, name, vol) for t, name, vol in osfx]
        overlays.append((cid, t0, d))
    caps, npages = captions()
    open(os.path.join(ROOT, "compositions", "captions.html"), "w").write(caps)
    index(sorted(sfx_all, key=lambda x: x[0]), overlays)
    print(f"VIDEO {V}: index.html + {len(ED['inserts'])} inserts + hook/outro + captions ({npages} pages) · total {TOTAL}s · {len(sfx_all)} sfx")


if __name__ == "__main__":
    main()
