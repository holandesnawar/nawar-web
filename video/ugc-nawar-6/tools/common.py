"""Shared design system + helpers for UGC ad #5 (both videos), on the NEW Holandés Nawar brand (logo 1, Dec 2026).

Palette (brand/logo-1/LEEME.txt): navy #1D0084, background navy #160E70, action blue #2474E5, sky #4DA3FF / #8CC4FF,
white #F7FAFF. Type: Poppins (display, 600–900) + Inter (UI, 500–700). Surfaces: deep-blue grounds with one soft sky
glow, glass cards (white at 7 %, a hairline edge), one solid action-blue element at a time; radius 28 (cards) / 999 (pills).
Flat: no outer drop shadows except the soft text shadow of the captions over footage. No yellow, no black grounds.
Logo: only the new one (assets/img/logo-*.png from tools/brand_logos.py).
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
    #root { position: absolute; inset: 0; overflow: hidden; font-family: "Poppins", sans-serif; color: «WHITE»; }
    .«P»-full { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
    .«P»-deep { background: radial-gradient(ellipse 120% 80% at 50% 28%, #2B1FA8 0%, «DEEP» 48%, #0C0748 100%); }
    .«P»-glow { position: absolute; border-radius: 50%; background: radial-gradient(circle, rgba(77,163,255,0.30) 0%, rgba(77,163,255,0.10) 42%, rgba(77,163,255,0) 70%); }
    .«P»-glass { background: rgba(247,250,255,0.07); box-shadow: inset 0 0 0 1.5px rgba(247,250,255,0.16); }
    .«P»-row { position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; align-items: center; }
    .«P»-flag { display: block; width: 44px; height: 44px; border-radius: 50%; overflow: hidden; flex: 0 0 44px; box-shadow: 0 0 0 2px rgba(247,250,255,0.9); }
    .«P»-flag svg { display: block; width: 44px; height: 44px; }
"""

FLAG_NL = '<svg viewBox="0 0 30 30"><rect width="30" height="10" fill="#AE1C28"/><rect y="10" width="30" height="10" fill="#FFFFFF"/><rect y="20" width="30" height="10" fill="#21468B"/></svg>'
FLAG_GB = ('<svg viewBox="0 0 60 60"><rect width="60" height="60" fill="#012169"/><path d="M0 0 L60 60 M60 0 L0 60" stroke="#FFFFFF" stroke-width="12"/>'
           '<path d="M0 0 L60 60 M60 0 L0 60" stroke="#C8102E" stroke-width="5"/><path d="M30 0 V60 M0 30 H60" stroke="#FFFFFF" stroke-width="18"/>'
           '<path d="M30 0 V60 M0 30 H60" stroke="#C8102E" stroke-width="10"/></svg>')

ICON = {
    "school": '<svg viewBox="0 0 48 48"><g fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"><path d="M6 20 L24 9 L42 20"/><path d="M10 18 V40 H38 V18"/><path d="M20 40 V30 H28 V40"/><circle cx="24" cy="21.5" r="3.2"/></g></svg>',
    "work": '<svg viewBox="0 0 48 48"><g fill="none" stroke="currentColor" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"><rect x="6" y="15" width="36" height="25" rx="5"/><path d="M17 15 V11 A3 3 0 0 1 20 8 H28 A3 3 0 0 1 31 11 V15"/><path d="M6 25 H42"/></g></svg>',
    "trans": '<svg viewBox="0 0 48 48"><g fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 10 H24 M15 6 V10 M10 10 C11 17 16 22 22 24 M20 10 C19 17 14 22 8 25"/><path d="M26 42 L33 24 L40 42 M28.5 36 H37.5"/></g></svg>',
    "arrow": '<svg viewBox="0 0 48 48"><path d="M10 24 H36 M27 15 L36 24 L27 33" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "down": '<svg viewBox="0 0 48 48"><path d="M24 8 V38 M12 27 L24 39 L36 27" fill="none" stroke="currentColor" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}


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
