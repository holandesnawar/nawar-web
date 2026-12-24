#!/usr/bin/env python3
"""Generate UGC ad #6 «Te callas» from edit.json:

    python3 tools/edit.py && python3 tools/build_audio.py && python3 tools/gen.py

  index.html                  her (one take, cut to the chosen pieces), her framing, the music bed, the sound effects
  compositions/stock-*.html   a stock clip full frame while she describes a situation (her voice goes on)
  compositions/split.html     «en el colegio…»: the group and their Dutch in the top half, a blue band with the captions,
                              she in the bottom half (her picture is index.html's, moved down by LOOK)
  compositions/chat.html      «alguien que te traduzca o que te cambie al inglés»: the others answer, her message stays unsent
  compositions/<overlay>.html over her or over stock, always in the same zone above the heads: dots (hook), list, draft
                              («Tengo una idea…» typed and deleted), years, said («Ik heb een idee!» sent), hallo (sent)
                              + booked, the confirmation card over the phone call
  compositions/outro.html     the CTA: only the button «Haz clic en el botón» under her captions (no shade, no logo)
  compositions/captions.html  white captions word by word (≤3–4 words a page), always on; the key words in CAPITALS
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *          # noqa: F401,F403

FACE = (580, 720)                       # zoom origin in the 1080×1920 take (her face is at y ≈ 600–1090)
# Her framing per stretch: (scale, y). TOP(s) keeps the top edge of the take on the top edge of the screen, so she sits
# lower and the zone above her head (y 205–540) is free for a message. Two contiguous stretches differ by ≥ 6 %.
# The opening zoom is not here: tools/open_zoom.py. The hook is her plain shot.
TOP = lambda s: (s, "top")
SPLIT_Y = 548                           # split screen: her picture moved down, hair at the blue band, chin above y 1600
LOOK = [TOP(1.16),      # 7.4  the list
        (1.06, 0),      # 14.7 «pero hay una parte…»
        (1.0, SPLIT_Y), # 17.7 split
        TOP(1.10),      # 23.6 «cosas por decir, pero te las callas»
        TOP(1.20),      # 26.1 (the recording's jump cut) the years
        (1.0, 0),       # 32.3 «nunca te va a tocar…»
        (1.09, 0),      # 33.9 «y mereces…»
        (1.03, 0),      # 38.5 «…el mundo le escuche»
        TOP(1.10)]      # 42.1 «…en neerlandés»
CTA_LOOK = [(1.0, 0), (1.08, 0)]         # the CTA: her plain full frame; ×1.08 after the recording's own jump cut
OPEN_STILLS = 4
BAND = (892, 1016)                       # the split's blue band (captions inside), y from–to


def ins_t(iid):
    i = INS[iid]; return i["start"], round(i["start"] + i["duration"], 3)


# ============================================================================== stock clips
ORIGIN = {"stock-boxes": "40% 30%", "stock-phone": "50% 30%", "stock-quiet": "50% 0%", "stock-heard": "50% 0%", "stock-plane": "0% 40%"}


def stock(ins, k, whoosh=True):
    P = f"s{k}"; d = ins["duration"]
    css = """
    #«P»-z { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: «ORG»; }
    #«P»-v { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; display: block; object-fit: cover; }
    #«P»-scrim { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,8,34,0) 0%, rgba(10,8,34,0) 55%,
      rgba(10,8,34,0.27) 66%, rgba(10,8,34,0.27) 75%, rgba(10,8,34,0.10) 92%, rgba(10,8,34,0.10) 100%); }
"""
    body = f"""    <div id="{P}-z" data-layout-allow-overflow><video id="{P}-v" class="clip" src="{ins['src']}" muted playsinline data-start="0" data-duration="«D»" data-track-index="1"></video></div>
    <div id="{P}-scrim"></div>"""
    js = """
      tl.fromTo(q("z"), { scale: 1.0 }, { scale: 1.05, duration: «D», ease: "none" }, 0);
"""
    sfx = [(-0.30, "whoosh-short" if k % 2 == 0 else "whoosh-alt", 0.07)] if whoosh else []   # none on a stock→stock cut
    return comp(ins["id"], d, P, css, body, js, {"ORG": ORIGIN.get(ins["id"], "50% 42%")}), sfx


# ============================================================================== split screen: everyone talks, she nods
def split(ins):
    P = "sp"; d = ins["duration"]; t0 = ins["start"]
    c = dict(B0=round(at("colegio", t0) - t0 + 0.02, 3), B1=round(at("todos", t0) - t0 - 0.06, 3), B2=round(at("hablan", t0) - t0 + 0.06, 3),
             YES=round(at("solo", t0) - t0 + 0.02, 3), BT=BAND[0], BH=BAND[1] - BAND[0])
    css = """
    #sp-top { position: absolute; left: 0; top: 0; width: 1080px; height: «BT»px; overflow: hidden; background: #DCE8FB; }
    #sp-z { position: absolute; left: 0; top: 0; width: 1080px; height: 960px; transform-origin: 50% 20%; }
    #sp-v { position: absolute; left: 0; top: 0; width: 1080px; height: 960px; display: block; object-fit: cover; }
    #sp-band { position: absolute; left: 0; top: «BT»px; width: 1080px; height: «BH»px; background: «ACTION»; }
    #sp-b0 { left: 60px; top: 500px; transform-origin: 0% 100%; }
    #sp-b1 { right: 140px; top: 626px; transform-origin: 100% 100%; }
    #sp-b2 { left: 60px; top: 752px; transform-origin: 0% 100%; }
    #sp-yes { left: 30px; top: 1120px; transform-origin: 100% 100%; }
"""
    body = f"""    <div id="sp-top"><div id="sp-z" data-layout-allow-overflow><video id="sp-v" class="clip" src="assets/video/stock-school.mp4" muted playsinline data-start="0" data-duration="«D»" data-track-index="1"></video></div></div>
    <div id="sp-band"></div>
    <div id="sp-b0" class="sp-b sp-in sp-lift">Wie haalt de kinderen op?{tail(P, "l")}</div>
    <div id="sp-b1" class="sp-b sp-in sp-lift">Morgen is het studiedag, hè?{tail(P, "r")}</div>
    <div id="sp-b2" class="sp-b sp-in sp-lift">En jij, ga je ook mee?{tail(P, "l")}</div>
    <div id="sp-yes" class="sp-b sp-out sp-lift">Ja, klopt…{tail(P, "r")}</div>"""
    js = """
      tl.fromTo(q("z"), { scale: 1.0 }, { scale: 1.04, duration: «D», ease: "none" }, 0);
      const pop = (id, t) => { tl.set(q(id), { opacity: 0 }, 0); tl.fromTo(q(id), { opacity: 0, scale: 0.6, y: 26 }, { opacity: 1, scale: 1, y: 0, duration: 0.3, ease: "back.out(1.4)", immediateRender: false }, t); };
      pop("b0", «B0»); pop("b1", «B1»); pop("b2", «B2»); pop("yes", «YES»);
"""
    sfx = [(-0.30, "whoosh-alt", 0.07)] + [(c[k], "pop", v) for k, v in (("B0", 0.05), ("B1", 0.05), ("B2", 0.05), ("YES", 0.09))]
    return comp(ins["id"], d, P, css, body, js, c), sfx


# ============================================================================== the chat: the others answer, she never sends
def keyboard():
    """the phone's keyboard, no letters: four rows of keys, a tone darker than the blue; the captions run in the strip above it.
    → (html, ids of the keys that light up while she types, id of the delete key)."""
    W, G, H, Y0 = 92, 13, 112, 246; rows = []; ids = []
    for r, (n, x0) in enumerate([(10, 21), (9, 73)]):
        rows += [(f"r{r}{k}", x0 + k * (W + G), Y0 + r * (H + 20), W) for k in range(n)]
    y = Y0 + 2 * (H + 20)
    rows += [("sh", 21, y, 131)] + [(f"r2{k}", 178 + k * (W + G), y, W) for k in range(7)] + [("del", 928, y, 131)]
    y += H + 20
    rows += [("a", 21, y, 236), ("sp", 270, y, 540), ("b", 823, y, 236)]
    return "".join(f'<i id="ch-key-{i}" class="ch-key" style="left:{x}px;top:{y}px;width:{w}px"></i>' for i, x, y, w in rows)


def chat(ins):
    """The GP: «Goedemorgen! Zegt u het maar.» She starts typing «Ik wil graag…»; on «traduzca» her partner answers for her and
    her draft fades; the GP types (three dots) and on «inglés» switches to English, and her draft is deleted. Below, the
    phone's keyboard in blue: the captions' ground."""
    P = "ch"; d = ins["duration"]; t0 = ins["start"]; txt = "Ik wil graag…"; n = len(txt)
    c = dict(TRA=round(at("traduzca", t0) - t0 - 0.04, 3), ING=round(at("cambie", t0) - t0 - 0.15, 3))
    c["DOT"] = round(c["ING"] - 0.62, 3)
    css = """
    #ch-bg { position: absolute; inset: 0; background: #E6EFFD; }
    #ch-head { position: absolute; left: 0; top: 0; width: 1080px; height: 332px; background: #FFFFFF; box-shadow: 0 2px 0 rgba(29,0,132,0.07), 0 10px 30px rgba(16,8,82,0.07); }
    #ch-sb { position: absolute; left: 0; top: 0; width: 1080px; height: 332px; }
    #ch-av { position: absolute; left: 60px; top: 198px; width: 108px; height: 108px; border-radius: 50%; background: «ACTION»; color: #FFFFFF; display: flex; align-items: center; justify-content: center; }
    #ch-av svg { width: 66px; height: 66px; display: block; }
    #ch-name { position: absolute; left: 196px; top: 196px; font-weight: 700; font-size: 56px; line-height: 64px; letter-spacing: -0.015em; }
    #ch-sub { position: absolute; left: 196px; top: 258px; font-family: "Inter", sans-serif; font-weight: 500; font-size: 40px; line-height: 48px; color: rgba(29,0,132,0.66); }
    .ch-b { border-radius: 58px; padding: 27px 38px 28px; font-size: 53px; }
    #ch-b0 { left: 60px; top: 384px; transform-origin: 0% 100%; }
    #ch-who { position: absolute; left: 184px; top: 538px; font-weight: 700; font-size: 44px; line-height: 52px; letter-spacing: -0.01em; white-space: nowrap; }
    #ch-pa { position: absolute; left: 60px; top: 608px; width: 104px; height: 104px; border-radius: 50%; background: #FFFFFF; color: «NAVY»; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 20px rgba(16,8,82,0.16); }
    #ch-pa svg { width: 68px; height: 68px; display: block; }
    #ch-b1 { left: 184px; top: 600px; padding: 27px 34px 28px; font-size: 53px; background: «NAVY»; color: #FFFFFF; transform-origin: 0% 100%; }
    #ch-b1 .ch-tail { color: «NAVY»; }
    #ch-b2 { left: 60px; top: 776px; display: flex; align-items: center; gap: 22px; transform-origin: 0% 100%; }
    #ch-b3 { left: 60px; top: 776px; width: 216px; height: 118px; padding: 0; display: flex; align-items: center; justify-content: center; gap: 18px; transform-origin: 0% 100%; }
    .ch-d { width: 26px; height: 26px; border-radius: 50%; background: «NAVY»; }
    #ch-bar { position: absolute; left: 60px; top: 1012px; width: 880px; height: 140px; border-radius: 999px; background: #FFFFFF; box-shadow: 0 10px 30px rgba(16,8,82,0.13); }
    #ch-txt { position: absolute; left: 52px; top: 0; height: 140px; line-height: 138px; font-family: "Inter", sans-serif; font-weight: 600; font-size: 57px; letter-spacing: -0.012em; white-space: nowrap; }
    #ch-ph { position: absolute; left: 70px; top: 0; line-height: 138px; font-family: "Inter", sans-serif; font-weight: 500; font-size: 54px; color: rgba(29,0,132,0.42); }
    #ch-go { position: absolute; right: 18px; top: 18px; width: 104px; height: 104px; border-radius: 50%; background: «ACTION»; color: #FFFFFF; display: flex; align-items: center; justify-content: center; }
    #ch-go svg { width: 60px; height: 60px; display: block; }
    #ch-kb { position: absolute; left: 0; top: 1212px; width: 1080px; height: 708px; background: «ACTION»; }
    .ch-key { position: absolute; display: block; height: 112px; border-radius: 20px; background: #1C62C8; box-shadow: 0 4px 0 rgba(16,14,96,0.22); }
"""
    person = '<svg viewBox="0 0 48 48"><circle cx="24" cy="17" r="8.4" fill="currentColor"/><path d="M8 41 C8 31 15 28 24 28 C33 28 40 31 40 41 Z" fill="currentColor"/></svg>'
    status = ('<svg id="ch-sb" viewBox="0 0 1080 332"><g fill="#1D0084"><text x="86" y="98" font-family="Inter" font-weight="600" font-size="42">9:41</text>'
              '<rect x="826" y="84" width="9" height="14" rx="3"/><rect x="841" y="77" width="9" height="21" rx="3"/><rect x="856" y="70" width="9" height="28" rx="3"/><rect x="871" y="63" width="9" height="35" rx="3"/>'
              '<rect x="916" y="68" width="54" height="25" rx="7"/></g><rect x="909" y="61" width="68" height="39" rx="12" fill="none" stroke="#1D0084" stroke-opacity="0.45" stroke-width="4"/><rect x="982" y="73" width="6" height="15" rx="3" fill="#1D0084" fill-opacity="0.45"/></svg>')
    body = f"""    <div id="ch-bg"></div>
    <div id="ch-head">{status}<div id="ch-av">{ICON['care']}</div><div id="ch-name">Huisarts</div><div id="ch-sub">Tu cita médica</div></div>
    <div id="ch-b0" class="ch-b ch-in ch-lift">Goedemorgen! Zegt u het maar.{tail(P, "l")}</div>
    <div id="ch-who">Tu pareja responde por ti</div>
    <div id="ch-pa">{person}</div>
    <div id="ch-b1" class="ch-b ch-lift">Zij wil een afspraak maken.{tail(P, "l")}</div>
    <div id="ch-b3" class="ch-b ch-in ch-lift"><i id="ch-d0" class="ch-d"></i><i id="ch-d1" class="ch-d"></i><i id="ch-d2" class="ch-d"></i>{tail(P, "l")}</div>
    <div id="ch-b2" class="ch-b ch-in ch-lift"><span class="ch-flag">{FLAG_GB}</span><span>Oh, English is fine!</span>{tail(P, "l")}</div>
    <div id="ch-bar"><div id="ch-txt">{typed(P, "k", txt)}</div><div id="ch-ph">Mensaje</div><div id="ch-go">{ICON['send']}</div></div>
    <div id="ch-kb">{keyboard()}</div>"""
    e0, e1 = c["ING"] + 0.30, c["ING"] + 0.64
    keys = ["r07", "r17", "sp", "r01", "r07", "r18", "sp", "r14", "r03", "r10", "r10", "r14", "b"]      # I k _ w i l _ g r a a g …
    js = type_js("k", n, 0.06, 0.72) + "\n" + erase_js("k", n, e0, e1) + "\n"
    for k, key in enumerate(keys):
        t = 0.06 + 0.66 * k / (n - 1)
        js += f'      tl.set(q("key-{key}"), {{ backgroundColor: "#5C9BF2" }}, {t:.3f}); tl.set(q("key-{key}"), {{ backgroundColor: "#1C62C8" }}, {t + 0.05:.3f});\n'
    js += f'      tl.set(q("key-del"), {{ backgroundColor: "#5C9BF2" }}, {e0:.3f}); tl.set(q("key-del"), {{ backgroundColor: "#1C62C8" }}, {e1 + 0.04:.3f});\n'
    js += """
      const pop = (id, t, o) => { tl.set(q(id), { opacity: 0 }, 0); tl.fromTo(q(id), { opacity: 0, scale: 0.6, y: 26 }, { opacity: 1, scale: 1, y: 0, duration: 0.3, ease: "back.out(1.4)", immediateRender: false }, t); };
      pop("b1", «TRA»); pop("pa", «TRA»); pop("b3", «DOT»);
      tl.set(q("b3"), { opacity: 0 }, «ING»);                         // the three dots become the answer
      tl.set(q("b2"), { opacity: 0 }, 0); tl.fromTo(q("b2"), { opacity: 1, scale: 0.72 }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(1.5)", immediateRender: false }, «ING»);
      [0, 1, 2].forEach((k) => tl.fromTo(q("d" + k), { y: 0 }, { keyframes: [{ y: -11, duration: 0.12, ease: "sine.out" }, { y: 0, duration: 0.14, ease: "sine.in" }], immediateRender: false }, «DOT» + 0.14 + k * 0.09));
      tl.set(q("who"), { opacity: 0 }, 0); tl.fromTo(q("who"), { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.2, ease: "power2.out", immediateRender: false }, «TRA» + 0.04);
      tl.fromTo(q("txt"), { opacity: 1 }, { opacity: 0.45, duration: 0.25, ease: "power1.out", immediateRender: false }, «TRA» + 0.12);
      tl.fromTo(q("go"), { backgroundColor: "#2474E5" }, { backgroundColor: "#B9CDEE", duration: 0.25, immediateRender: false }, «TRA» + 0.12);
      tl.set(q("ph"), { opacity: 0 }, 0); tl.set(q("ph"), { opacity: 1 }, «E1»); tl.set(q("kc"), { display: "none" }, «E1»);
"""
    c["E1"] = round(e1 + 0.03, 3)
    sfx = [(-0.30, "whoosh-short", 0.07), (0.06, "typing", 0.05, 0.7), (c["TRA"], "pop", 0.08), (c["ING"], "pop", 0.08), (e0, "backspace", 0.05, 0.36)]
    return comp(ins["id"], d, P, css, body, js, c), sfx


# ============================================================================== overlays, in the zone above the heads
def dots():
    """the hook, on «te callas»: her message starts typing (three dots)… and right after the word it is taken back, bubble and
    dots together, into its own tail (the bubble is never seen empty)."""
    P = "dt"; t0 = 0.4; d = 1.22
    c = dict(E=round(WORDS[[norm(w["text"]) for w in WORDS].index("callas")]["end"] - t0 + 0.03, 3))
    css = """
    #dt-b { position: absolute; left: 694px; top: 202px; width: 226px; height: 132px; border-radius: 66px; background: «ACTION»; display: flex; align-items: center;
      justify-content: center; gap: 20px; transform-origin: 0% 100%; }
    #dt-b .dt-tail { color: «ACTION»; width: 52px; height: 47px; left: -10px; bottom: 2px; }
    .dt-d { width: 30px; height: 30px; border-radius: 50%; background: #FFFFFF; }
"""
    body = f"""    <div id="dt-b" class="dt-lift"><i id="dt-d0" class="dt-d"></i><i id="dt-d1" class="dt-d"></i><i id="dt-d2" class="dt-d"></i>{tail(P, "l")}</div>"""
    js = """
      tl.fromTo(q("b"), { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.28, ease: "back.out(1.6)" }, 0);
      [0, 1, 2].forEach((k) => {
        tl.fromTo(q("d" + k), { y: 0, opacity: 0.55 }, { keyframes: [{ y: -13, opacity: 1, duration: 0.13, ease: "sine.out" }, { y: 0, opacity: 0.55, duration: 0.15, ease: "sine.in" },
          { y: 0, duration: 0.10 }, { y: -13, opacity: 1, duration: 0.13, ease: "sine.out" }, { y: 0, opacity: 1, duration: 0.15, ease: "sine.in" }] }, 0.10 + k * 0.09);
      });
      tl.fromTo(q("b"), { scale: 1, opacity: 1 }, { scale: 0.12, duration: 0.18, ease: "power2.in", immediateRender: false }, «E»);
      tl.set(q("b"), { opacity: 0 }, «E» + 0.18);
"""
    return comp("dots", d, P, css, body, js, c), t0, d, [(0.02, "pop", 0.07), (c["E"], "backspace", 0.05, 0.2)]


def lista():
    """«estabilidad y un futuro mejor para ti y toda tu familia»: what she came for, ticked as she counts on her fingers."""
    P = "li"; t0 = ins_t("stock-plane")[1]; end = INS["stock-kitchen"]["start"]; d = round(end - t0, 3)
    T = [round(at(w, t0) - t0 + 0.05, 3) for w in ("estabilidad", "futuro", "familia")]
    rows = ["Estabilidad", "Un futuro mejor", "Para toda tu familia"]
    c = dict(T0=T[0], T1=T[1], T2=T[2])
    css = """
    #li-card { position: absolute; left: 160px; top: 204px; width: 760px; height: 322px; border-radius: 44px; }
    .li-r { position: absolute; left: 40px; height: 90px; display: flex; align-items: center; gap: 28px; white-space: nowrap; }
    #li-r0 { top: 26px; } #li-r1 { top: 116px; } #li-r2 { top: 206px; }
    .li-o { position: relative; width: 62px; height: 62px; flex: 0 0 62px; border-radius: 50%; box-shadow: inset 0 0 0 5px #BFD3F4; }
    .li-f { position: absolute; inset: 0; border-radius: 50%; background: «ACTION»; color: #FFFFFF; display: flex; align-items: center; justify-content: center; }
    .li-f svg { width: 46px; height: 46px; display: block; }
    .li-t { font-weight: 600; font-size: 50px; line-height: 1; letter-spacing: -0.02em; padding-top: 4px; }
"""
    body = '    <div id="li-card" class="li-card">' + "".join(
        f'<div id="li-r{k}" class="li-r"><div class="li-o"><div id="li-f{k}" class="li-f">{ICON["check"]}</div></div><div id="li-t{k}" class="li-t">{t}</div></div>' for k, t in enumerate(rows)) + "</div>"
    js = """
      tl.fromTo(q("card"), { opacity: 0, y: -36, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.26, ease: "power3.out" }, 0);
      [«T0», «T1», «T2»].forEach((t, k) => {
        tl.fromTo(q("t" + k), { opacity: 0.45 }, { opacity: 1, duration: 0.15 }, t);
        tl.fromTo(q("f" + k), { scale: 0 }, { scale: 1, duration: 0.28, ease: "back.out(1.7)" }, t);
      });
"""
    return comp("list", d, P, css, body, js, c), t0, d, [(t, "tick", 0.13) for t in T]


def draft():
    """«tienes muchas cosas por decir, pero te las callas»: the message bar types «Tengo una idea…» over the stock; on her
    (she zips her lips) it is deleted letter by letter and the empty field stays until the next cut."""
    P = "dr"; t0 = round(INS["stock-quiet"]["start"], 3); end = min(j for j in ED["jumps"] if j > t0); d = round(end - t0, 3)
    txt = "Tengo una idea…"; n = len(txt)
    a0, a1 = at("muchas", t0) - t0 - 0.35, at("decir", t0) - t0 - 0.1
    e0, e1 = at("te", t0 + 2.5) - t0 + 0.04, at("callas", t0) - t0 + 0.34
    c = dict(IN=0.3, A=round(a0 - 0.02, 3), E1=round(e1 + 0.03, 3))
    css = """
    #dr-bar { position: absolute; left: 140px; top: 206px; width: 800px; height: 128px; border-radius: 999px; }
    #dr-txt { position: absolute; left: 52px; top: 0; line-height: 126px; font-family: "Inter", sans-serif; font-weight: 600; font-size: 56px; letter-spacing: -0.015em; white-space: nowrap; }
    #dr-ph { position: absolute; left: 70px; top: 0; line-height: 126px; font-family: "Inter", sans-serif; font-weight: 500; font-size: 50px; color: rgba(29,0,132,0.42); }
    #dr-go { position: absolute; right: 16px; top: 16px; width: 96px; height: 96px; border-radius: 50%; background: «ACTION»; color: #FFFFFF; display: flex; align-items: center; justify-content: center; }
    #dr-go svg { width: 56px; height: 56px; display: block; }
"""
    body = f"""    <div id="dr-bar" class="dr-card"><div id="dr-txt">{typed(P, "k", txt)}</div><div id="dr-ph">Mensaje</div><div id="dr-go">{ICON['send']}</div></div>"""
    js = type_js("k", n, a0, a1) + "\n" + erase_js("k", n, e0, e1) + """
      tl.fromTo(q("bar"), { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, «IN»);
      tl.set(q("ph"), { opacity: 1 }, 0); tl.set(q("ph"), { opacity: 0 }, «A»); tl.set(q("ph"), { opacity: 1 }, «E1»);
      tl.fromTo(q("go"), { backgroundColor: "#B9CDEE" }, { backgroundColor: "#2474E5", duration: 0.15 }, «A» + 0.05);
      tl.fromTo(q("go"), { backgroundColor: "#2474E5" }, { backgroundColor: "#B9CDEE", duration: 0.15, immediateRender: false }, «E1» - 0.1);
"""
    return comp("draft", d, P, css, body, js, c), t0, d, [(a0, "typing", 0.055, round(a1 - a0, 2)), (e0, "backspace", 0.06, round(e1 - e0, 2))]


def years():
    """«y eso no se arregla con los años»: the years go up, the bar «Tu neerlandés» does not move: «sigue igual» from the
    first change on, and the last state held until «mientras»."""
    P = "yr"; t0 = next(j for j in ED["jumps"] if j > INS["stock-quiet"]["start"]); d = round(at("mientras", t0) - t0 + 0.58, 3)
    c = dict(N1=round(at("no", t0) - t0, 3), N2=round(at("arregla", t0) - t0 + 0.02, 3), N3=round(at("anos", t0) - t0 - 0.05, 3), OUT=round(d - 0.17, 3))
    css = """
    #yr-card { position: absolute; left: 140px; top: 206px; width: 800px; height: 276px; border-radius: 44px; }
    #yr-ano { position: absolute; left: 48px; top: 48px; font-weight: 600; font-size: 46px; line-height: 1; letter-spacing: -0.01em; color: rgba(29,0,132,0.62); }
    #yr-win { position: absolute; left: 46px; top: 100px; width: 130px; height: 140px; overflow: hidden; }
    #yr-col { position: absolute; left: 0; top: 0; }
    #yr-col b { display: block; height: 140px; line-height: 140px; font-weight: 800; font-size: 148px; letter-spacing: -0.04em; color: «NAVY»; }
    #yr-sep { position: absolute; left: 206px; top: 48px; width: 3px; height: 190px; border-radius: 2px; background: #DCE7FA; }
    #yr-lab { position: absolute; left: 250px; top: 52px; font-weight: 700; font-size: 50px; line-height: 1; letter-spacing: -0.015em; word-spacing: 0.08em; white-space: nowrap; }
    #yr-same { position: absolute; left: 250px; top: 184px; font-weight: 700; font-size: 50px; line-height: 1.1; letter-spacing: -0.015em; color: «ACTION»; white-space: nowrap; }
    #yr-bar { position: absolute; left: 250px; top: 126px; width: 500px; height: 34px; border-radius: 17px; background: #DCE7FA; }
    #yr-fill { position: absolute; left: 0; top: 0; width: 96px; height: 34px; border-radius: 17px; background: «ACTION»; }
"""
    body = """    <div id="yr-card" class="yr-card"><div id="yr-ano" data-layout-allow-overlap>Año</div><div id="yr-win"><div id="yr-col" data-layout-allow-overflow><b data-layout-allow-overlap>1</b><b data-layout-allow-overlap>3</b><b data-layout-allow-overlap>5</b><b data-layout-allow-overlap>8</b></div></div>
      <div id="yr-sep"></div><div id="yr-lab">Tu neerlandés</div><div id="yr-bar"><div id="yr-fill"></div></div><div id="yr-same">sigue igual</div></div>"""
    js = """
      tl.fromTo(q("card"), { opacity: 0, y: -40, scale: 0.97 }, { opacity: 1, y: 0, scale: 1, duration: 0.26, ease: "power3.out" }, 0);
      [«N1», «N2», «N3»].forEach((t, k) => {
        tl.fromTo(q("col"), { y: -140 * k }, { y: -140 * (k + 1), duration: 0.22, ease: "power3.inOut", immediateRender: k === 0 }, t - 0.06);
        tl.fromTo(q("fill"), { width: 96 }, { keyframes: [{ width: 108, duration: 0.09, ease: "power2.out" }, { width: 96, duration: 0.12, ease: "power2.in" }], immediateRender: false }, t);
      });
      tl.fromTo(q("same"), { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.18, ease: "power2.out" }, «N1» + 0.02);
      tl.fromTo(q("card"), { opacity: 1, y: 0 }, { opacity: 0, y: -30, duration: 0.17, ease: "power2.in", immediateRender: false }, «OUT»);
"""
    return comp("years", d, P, css, body, js, c), t0, d, [(c[k], "tick", 0.12) for k in ("N1", "N2", "N3")]


def booked():
    """«el que agende las citas»: over the phone call, the confirmation, under the captions (over her shirt: her face, her smile
    and the phone stay free)."""
    P = "bk"; s0, t1 = ins_t("stock-phone"); t0 = round(at("agende", s0) - 0.06, 3); d = round(t1 - t0, 3)
    css = """
    #bk-row { top: 1452px; }
    #bk-card { height: 148px; padding: 0 48px 0 24px; border-radius: 44px; display: flex; align-items: center; gap: 28px; white-space: nowrap; }
    #bk-ico { width: 100px; height: 100px; flex: 0 0 100px; border-radius: 28px; background: «ACTION»; color: #FFFFFF; display: flex; align-items: center; justify-content: center; }
    #bk-ico svg { width: 68px; height: 68px; display: block; }
    #bk-a { font-weight: 700; font-size: 50px; line-height: 58px; letter-spacing: -0.02em; }
    #bk-b { font-family: "Inter", sans-serif; font-weight: 500; font-size: 38px; line-height: 46px; color: rgba(29,0,132,0.72); }
"""
    body = f"""    <div id="bk-row" class="bk-row"><div id="bk-card" class="bk-card"><div id="bk-ico">{ICON['cal']}</div><div><div id="bk-a">Afspraak gemaakt</div><div id="bk-b">dinsdag, 10.30 uur</div></div></div></div>"""
    js = """
      tl.fromTo(q("card"), { opacity: 0, y: 46, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(1.3)" }, 0);
"""
    return comp("booked", d, P, css, body, js), t0, d, [(0.0, "pop", 0.08)]


def sent(cid, P, t0, end, text, font, left, dot_t, send_t, read_t):
    """a message that does go out: (three dots →) the blue bubble, then the double check."""
    d = round(end - t0, 3); c = dict(SEND=round(send_t - t0, 3), READ=round(read_t - t0, 3), FS=font, PX=int(font * 0.86), PY=int(font * 0.5), LEFT=left)
    css = """
    #«P»-b, #«P»-w { position: absolute; left: «LEFT»px; top: 204px; border-radius: 66px; background: «ACTION»; color: #FFFFFF; transform-origin: 0% 100%; }
    #«P»-b { padding: «PY»px «PX»px; display: flex; align-items: center; gap: 22px; font-family: "Poppins", sans-serif; font-weight: 700; font-size: «FS»px; line-height: 1.1; letter-spacing: -0.02em; white-space: nowrap; }
    #«P»-w { width: 226px; height: 132px; display: flex; align-items: center; justify-content: center; gap: 20px; }
    #«P»-b .«P»-tail, #«P»-w .«P»-tail { color: «ACTION»; width: 52px; height: 47px; left: -10px; bottom: 2px; }
    #«P»-ck { width: 72px; height: 45px; flex: 0 0 72px; color: #FFFFFF; } #«P»-ck svg { width: 72px; height: 45px; display: block; }
    .«P»-d { width: 30px; height: 30px; border-radius: 50%; background: #FFFFFF; }
"""
    wait = f"""    <div id="{P}-w" class="{P}-lift"><i id="{P}-d0" class="{P}-d"></i><i id="{P}-d1" class="{P}-d"></i><i id="{P}-d2" class="{P}-d"></i>{tail(P, "l")}</div>\n""" if dot_t is not None else ""
    body = wait + f"""    <div id="{P}-b" class="{P}-lift"><span>{text}</span><span id="{P}-ck">{ICON['check2']}</span>{tail(P, "l")}</div>"""
    js = """
      tl.set(q("b"), { opacity: 0 }, 0);
      tl.fromTo(q("b"), { opacity: 0, scale: 0.55 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.5)", immediateRender: false }, «SEND»);
      tl.fromTo(q("ck"), { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.22, ease: "back.out(1.6)" }, «READ»);
"""
    if dot_t is not None:
        js += """
      tl.fromTo(q("w"), { opacity: 1, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(1.4)" }, 0);
      [0, 1, 2].forEach((k) => tl.fromTo(q("d" + k), { y: 0 }, { keyframes: [{ y: -13, duration: 0.12, ease: "sine.out" }, { y: 0, duration: 0.14, ease: "sine.in" }] }, 0.10 + k * 0.08));
      tl.set(q("w"), { opacity: 0 }, «SEND»);
"""
    return comp(cid, d, P, css, body, js, c), t0, d, [(c["SEND"], "send", 0.13), (c["READ"], "click-soft", 0.10)]


def said():
    s0, t1 = ins_t("stock-heard")
    return sent("said", "sd", s0, t1, "Ik heb een idee!", 58, 200, None, at("que", s0) - 0.02, at("trabajo", s0) - 0.1)


def hallo():
    s0 = ins_t("stock-life")[1]; ne = at("neerlandes", s0)
    return sent("hallo", "hl", s0, ED["outro"], "Hallo!", 84, 440, s0, ne - 0.02, ne + 0.30)


# ============================================================================== the closing overlay
def outro():
    """The CTA (review v3: «deja solo el botón y subtítulos»): she stays full frame, nothing behind, no shade, no logo; the
    captions stay in their place and under them only the button «Haz clic en el botón», with the arrow inside: in right after
    «Si», pressed on «clic», the arrow bounces from «abajo». Inside the Meta/TikTok safe zone (y 1456–1580, x 140–940)."""
    P = "o"; t0 = ED["outro"]; d = round(TOTAL - t0, 3)
    c = dict(CLIC=round(at("clic", t0) - t0, 3), ABA=round(at("abajo", t0) - t0, 3), FORM=round(at("formulario", t0) - t0, 3),
             END=round(ED["speech_end"] - t0, 3))
    css = """
    #o-btnrow { top: 1456px; }
    #o-btn { position: relative; width: 760px; height: 124px; border-radius: 999px; background: «ACTION»; overflow: hidden;
      box-shadow: inset 0 0 0 3px rgba(255,255,255,0.95), 0 10px 30px rgba(10,6,40,0.38);
      display: flex; align-items: center; justify-content: center; gap: 24px;
      font-weight: 800; font-size: 50px; line-height: 1; letter-spacing: -0.015em; color: #FFFFFF; white-space: nowrap; }
    #o-btn span { padding-top: 3px; }
    #o-arr { width: 68px; height: 68px; flex: 0 0 68px; border-radius: 50%; background: #FFFFFF; color: «ACTION»; display: flex; align-items: center; justify-content: center; }
    #o-arr svg { display: block; width: 42px; height: 42px; }
    #o-shine { position: absolute; left: -220px; top: 0; width: 160px; height: 124px;
      background: linear-gradient(100deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.35) 50%, rgba(255,255,255,0) 100%); }
"""
    body = f"""    <div id="o-btnrow" class="o-row"><div id="o-btn"><div id="o-shine" data-layout-allow-overflow></div><span>Haz clic en el botón</span><div id="o-arr"><div id="o-arr-in">{ICON['down']}</div></div></div></div>"""
    js = """
      tl.fromTo(q("btnrow"), { opacity: 0, y: 40, scale: 0.86 }, { opacity: 1, y: 0, scale: 1, duration: 0.42, ease: "back.out(1.7)" }, 0.25);
      tl.fromTo(q("btn"), { scale: 1 }, { keyframes: [{ scale: 0.93, duration: 0.09, ease: "power2.out" }, { scale: 1.04, duration: 0.16, ease: "power2.out" }, { scale: 1, duration: 0.2, ease: "power2.out" }],
        immediateRender: false }, «CLIC» - 0.02);
      tl.fromTo(q("arr-in"), { y: 0 }, { keyframes: [{ y: 7, duration: 0.28, ease: "sine.inOut" }, { y: -3, duration: 0.28, ease: "sine.inOut" },
        { y: 7, duration: 0.28, ease: "sine.inOut" }, { y: -3, duration: 0.28, ease: "sine.inOut" }, { y: 7, duration: 0.28, ease: "sine.inOut" },
        { y: 0, duration: 0.28, ease: "sine.inOut" }], immediateRender: false }, «ABA» - 0.05);
      tl.fromTo(q("shine"), { x: 0 }, { x: 1240, duration: 0.8, ease: "power2.inOut" }, «FORM»);
      tl.fromTo(q("btn"), { scale: 1 }, { keyframes: [{ scale: 1.05, duration: 0.22, ease: "sine.inOut" }, { scale: 1, duration: 0.26, ease: "sine.inOut" }],
        immediateRender: false }, «END» - 0.55);
"""
    sfx = [(0.25, "pop", 0.09), (c["CLIC"] - 0.02, "click-soft", 0.22)]
    return comp("outro", d, P, css, body, js, c), t0, d, sfx


# ============================================================================== captions
KEEP = [["te", "callas"], ["en", "holanda"], ["toda", "tu", "familia"], ["tus", "hijos"], ["solo", "asientes"], ["las", "citas"], ["al", "ingles"],
        ["a", "ti"], ["los", "anos"], ["un", "futuro", "mejor"], ["gran", "esfuerzo"], ["te", "las", "callas"], ["en", "neerlandes"], ["el", "boton"],
        ["el", "formulario"], ["nuestro", "equipo"], ["te", "atendera"], ["escucha", "esto"], ["ser", "tu"], ["le", "escuche"], ["desde", "afuera"],
        ["todo", "el", "mundo"], ["todos", "hablan"]]
GLUE = {"y", "que", "con", "los", "las", "la", "el", "de", "del", "por", "en", "un", "una", "te", "tu", "tus", "cuando", "si", "a", "al",
        "lo", "ni", "es", "para", "mas", "muy", "se", "o", "quien", "ese", "esa", "nunca", "no", "pero", "porque", "mientras"}
ARTICLE = {"el", "la", "los", "las", "un", "una", "del", "al", "tus", "tu", "ese", "esa"}
CLITIC = {"te", "me", "se", "le", "les", "nos", "os", "lo"}


def captions():
    P = "cap"
    bounds = sorted({0.0, ED["outro"]} | set(ED["jumps"]) | {s["start"] for s in ED["shots"]} | {i["start"] for i in ED["inserts"]}
                    | {round(i["start"] + i["duration"], 3) for i in ED["inserts"]})
    bounds = [b for b in bounds if abs(b - ins_t("stock-heard")[1]) > 1e-3]     # «TODO EL MUNDO» is said across that cut: its page stays
    sp, ch = ins_t("split"), ins_t("chat")
    def region(t):
        return max(b for b in bounds if b <= t + 0.06)        # a word a hair before a cut (Scribe lag) belongs after it
    nw = [norm(w["text"]) for w in WORDS]; inside = set()
    big = set(ED["caps"])                             # in CAPITALS and larger (review v3: always white, no colour)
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
        up = " cap-band" if sp[0] - 0.06 <= t0 < sp[1] - 0.06 else " cap-chat" if ch[0] - 0.06 <= t0 < ch[1] - 0.06 else ""
        body.append('    <div id="cap-g%d" class="cap-g%s">%s</div>' % (k, up, spans))
        # fully on at t0 itself (a 0.01 s fade from t0 left the first frame of a shot at ~7 %: boundaries sit a hair before it)
        js.append('      tl.fromTo(q("g%d"), { opacity: %d }, { opacity: 1, duration: 0.0003 }, %.4f);' % (k, 1 if k == 0 else 0, max(0.0, t0 - 0.0004)))
        js.append('      tl.set(q("g%d"), { opacity: 0 }, %.3f);' % (k, t1))
        on_cut = k and abs(t0 - r0) < 1e-6 and r0 > 0       # a page that opens a new shot: its first word is already whole on
        for n, i in enumerate(pg if k else []):            # the shot's first frame (the page itself is hidden until then)
            a = (t0 - 0.13 if on_cut else t0) if n == 0 else max(t0, WORDS[i]["t"] - 0.05)
            js.append('      tl.fromTo(q("w%d-%d"), { opacity: 0, y: 10, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.12, ease: "power2.out" }, %.3f);' % (k, n, a))
    css = """
    .cap-g { position: absolute; left: 140px; top: 1258px; width: 800px; height: 164px; display: flex; flex-wrap: wrap; align-content: center;
      align-items: baseline; justify-content: center; column-gap: 17px; row-gap: 0px; opacity: 0; }
    .cap-w { display: inline-block; font-weight: 800; font-size: 66px; line-height: 78px; letter-spacing: -0.015em; white-space: nowrap;
      color: #FFFFFF; transform-origin: 50%% 70%%;
      text-shadow: 0 2px 5px rgba(10,6,40,0.80), 0 4px 22px rgba(10,6,40,0.62), 0 0 3px rgba(10,6,40,0.60); }     /* no shade behind her: only this */
    .cap-band { left: 60px; top: %dpx; width: 960px; height: %dpx; }       /* in the split screen: inside its blue band */
    .cap-band .cap-w { text-shadow: none; }
    .cap-chat .cap-w { text-shadow: 0 2px 6px rgba(10,6,60,0.30); }                          /* on the chat's blue ground */
    .cap-g .cap-big { font-weight: 900; font-size: 80px; line-height: 82px; letter-spacing: -0.02em; }
""" % (BAND[0], BAND[1] - BAND[0])
    return comp("captions", TOTAL, P, css, "\n".join(body), "\n".join(js) + "\n"), len(body)


# ============================================================================== her framing
def zooms():
    """her framing (#zwc, origin FACE), all fromTo with explicit values so any frame renders the same whatever was seeked
    before: plain (×1) until the first cut; then each stretch of her (a shot, or the part of it between inserts, split
    again on the recording's own jump cuts) its own LOOK, set exactly on its first frame, with an almost invisible push
    (+2 %; none in the split); no punch-ins. On the CTA the CTA_LOOKs."""
    G = ED["girl"]; Z = []; shots = ED["shots"]; outro = ED["outro"]; jumps = ED.get("jumps", []); looks = iter(LOOK)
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
                tw(x, z, s0, s0 + (0 if g.get("split") else 0.02), y); log.append((x, s0, y))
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
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #F7FAFF; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; background: #E6EFFD; }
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
        if ins["kind"] == "stock":
            html, sfx = stock(ins, k, whoosh=abs(ins["start"] - prev_end) > 1e-3); k += 1
        else:
            html, sfx = {"split": split, "chat": chat}[ins["kind"]](ins)
        prev_end = round(ins["start"] + ins["duration"], 3)
        open(os.path.join(ROOT, "compositions", f"{ins['id']}.html"), "w").write(html)
        sfx_all += [(ins["start"] + t, name, vol, *rest) for t, name, vol, *rest in sfx]
    overlays = []
    for cid, fn in (("dots", dots), ("list", lista), ("draft", draft), ("years", years), ("booked", booked), ("said", said), ("hallo", hallo), ("outro", outro)):
        html, t0, d, osfx = fn()
        open(os.path.join(ROOT, "compositions", f"{cid}.html"), "w").write(html)
        sfx_all += [(t0 + t, name, vol, *rest) for t, name, vol, *rest in osfx]
        overlays.append((cid, t0, d))
    caps, npages = captions()
    open(os.path.join(ROOT, "compositions", "captions.html"), "w").write(caps)
    index(sorted(sfx_all, key=lambda x: x[0]), overlays)
    print(f"index.html + {len(ED['inserts'])} inserts + {len(overlays)} overlays + captions ({npages} pages) · total {TOTAL}s · {len(sfx_all)} sfx")


if __name__ == "__main__":
    main()
