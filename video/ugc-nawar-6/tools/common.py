"""Shared design system + helpers for UGC ad #6 «Te callas», on the new Holandés Nawar brand (logo 1, Dec 2026).

The look is a **chat**: light surfaces (#F7FAFF, #EAF2FE), navy ink #1D0084, one action-blue element at a time (#2474E5).
What she thinks and does not say is always the same object, a message in the zone over the heads (y 205–540): typed and
deleted in the body, sent at the end. Bubbles: blue + tail = yours; white + tail = the others. Poppins (display) + Inter (messages).
Smallest text on screen 34 px. Safe zone: y 200–1600, x up to 940.
"""
import json, os, re, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ED = json.load(open(os.path.join(ROOT, "edit.json")))
INS = {i["id"]: i for i in ED["inserts"]}
WORDS = ED["words"]
TOTAL = ED["total"]

PAL = dict(NAVY="#1D0084", DEEP="#160E70", ACTION="#2474E5", SKY="#4DA3FF", SKY2="#8CC4FF", WHITE="#F7FAFF",
           INK="#0E0A3C", SHADE="rgba(8,5,48,1)")


def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", t)


def at(word, after=0.0, k=0):
    """edit time of the k-th «word» at or after `after`."""
    return [w["t"] for w in WORDS if w["t"] >= after - 1e-6 and norm(w["text"]) == norm(word)][k]


def sub(s, d):
    def f(m):
        v = {**PAL, **d}[m.group(1)]
        return ("%.3f" % v).rstrip("0").rstrip(".") if isinstance(v, float) else str(v)
    return re.sub(r"«([A-Z][A-Z0-9_]*)»", f, s)


FONTS = "\n".join('    @font-face { font-family: "%s"; font-weight: %d; font-style: normal; src: url("assets/fonts/%s") format("woff2"); }'
                  % (f, w, f"{f.lower()}-latin-{w}-normal.woff2") for f, w in
                  [("Poppins", 500), ("Poppins", 600), ("Poppins", 700), ("Poppins", 800), ("Poppins", 900),
                   ("Inter", 500), ("Inter", 600), ("Inter", 700)])

BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; font-family: "Poppins", sans-serif; color: «NAVY»; }
    .«P»-row { position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; align-items: center; }
    .«P»-lift { filter: drop-shadow(0 14px 26px rgba(16,8,82,0.24)) drop-shadow(0 2px 5px rgba(16,8,82,0.16)); }
    .«P»-card { background: #FFFFFF; box-shadow: 0 18px 44px rgba(16,8,82,0.24), 0 3px 8px rgba(16,8,82,0.12); }
    .«P»-b { position: absolute; border-radius: 50px; padding: 24px 40px 25px; font-family: "Inter", sans-serif; font-weight: 600; font-size: 46px;
      line-height: 1.18; letter-spacing: -0.012em; white-space: nowrap; }
    .«P»-in { background: #FFFFFF; color: «NAVY»; }
    .«P»-out { background: «ACTION»; color: #FFFFFF; }
    .«P»-tail { position: absolute; bottom: 0; width: 44px; height: 40px; display: block; }
    .«P»-tail.r { right: -15px; } .«P»-tail.l { left: -15px; }
    .«P»-in .«P»-tail { color: #FFFFFF; } .«P»-out .«P»-tail { color: «ACTION»; }
    .«P»-flag { display: block; width: 52px; height: 52px; border-radius: 50%; overflow: hidden; flex: 0 0 52px; }
    .«P»-flag svg { display: block; width: 52px; height: 52px; }
    .«P»-caret { display: inline-block; width: 5px; height: 1.02em; margin-left: 5px; border-radius: 3px; background: «ACTION»; vertical-align: -0.17em; }
"""

FLAG_GB = ('<svg viewBox="0 0 60 60"><rect width="60" height="60" fill="#012169"/><path d="M0 0 L60 60 M60 0 L0 60" stroke="#FFFFFF" stroke-width="12"/>'
           '<path d="M0 0 L60 60 M60 0 L0 60" stroke="#C8102E" stroke-width="5"/><path d="M30 0 V60 M0 30 H60" stroke="#FFFFFF" stroke-width="18"/>'
           '<path d="M30 0 V60 M0 30 H60" stroke="#C8102E" stroke-width="10"/></svg>')

_S = 'fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"'
ICON = {
    "down": f'<svg viewBox="0 0 48 48"><path d="M24 8 V38 M12 27 L24 39 L36 27" {_S} stroke-width="4.6"/></svg>',
    "send": f'<svg viewBox="0 0 48 48"><path d="M24 39 V10 M12 21 L24 9 L36 21" {_S} stroke-width="5"/></svg>',
    "check": f'<svg viewBox="0 0 48 48"><path class="ck" d="M13 25 L21 33 L36 16" {_S} stroke-width="5.6"/></svg>',
    "check2": f'<svg viewBox="0 0 64 40"><path d="M6 21 L16 31 L36 9 M28 27 L32 31 L52 9" {_S} stroke-width="5"/></svg>',
    "cal": f'<svg viewBox="0 0 48 48"><g {_S} stroke-width="3.8"><rect x="7" y="10" width="34" height="31" rx="7"/><path d="M16 6 V13 M32 6 V13"/><path d="M16 27 L22 33 L33 21"/></g></svg>',
    "care": f'<svg viewBox="0 0 48 48"><g {_S} stroke-width="3.8"><path d="M12 8 V18 A9 9 0 0 0 30 18 V8"/><path d="M21 27 V31 A9 9 0 0 0 39 31 V27"/><circle cx="39" cy="22" r="4.4"/></g></svg>',
}


def tail(P, side):
    d = "M0 0 H26 V6 C26 22 32 32 44 37 C30 43 10 40 0 28 Z" if side == "r" else "M44 0 H18 V6 C18 22 12 32 0 37 C14 43 34 40 44 28 Z"
    return f'<svg class="{P}-tail {side}" viewBox="0 0 44 40"><path d="{d}" fill="currentColor"/></svg>'


def typed(P, key, text):
    """`text` as one span per character plus a caret; type_js/erase_js show and hide them."""
    return "".join(f'<span id="{P}-{key}{n}" class="{P}-ch">{"&nbsp;" if c == " " else c}</span>' for n, c in enumerate(text)) + f'<i id="{P}-{key}c" class="{P}-caret"></i>'


def type_js(key, n, t0, t1):
    """characters 0..n−1 appear between t0 and t1 (display, so the caret follows them)."""
    return "\n".join(f'      tl.set(q("{key}{k}"), {{ display: "none" }}, 0); tl.set(q("{key}{k}"), {{ display: "inline" }}, {t0 + (t1 - t0) * k / max(1, n - 1):.3f});' for k in range(n))


def erase_js(key, n, t0, t1):
    return "\n".join(f'      tl.set(q("{key}{k}"), {{ display: "none" }}, {t0 + (t1 - t0) * (n - 1 - k) / max(1, n - 1):.3f});' for k in reversed(range(n)))


def comp(cid, d, P, css, body, js, cues=None):
    cues = dict(cues or {}, P=P, D=float(d))
    return sub("""<template>
  <script src="assets/vendor/gsap.min.js"></script>
  <style>
""" + FONTS + BASE + css + """
  </style>
  <div id="root" data-composition-id="«CID»" data-width="1080" data-height="1920" data-duration="«D»">
""" + body + """
  </div>
  <script>
    (function () {
      const tl = gsap.timeline({ paused: true });
      const q = (id) => document.getElementById("«P»-" + id);
""" + js + """
      window.__timelines["«CID»"] = tl;
    })();
  </script>
</template>
""", dict(cues, CID=cid))
