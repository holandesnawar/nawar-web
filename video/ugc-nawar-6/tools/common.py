"""Shared helpers (edit.json, the words, the composition template). The graphic system is tools/linea.py; the button, tools/cta_button.py.
Palette (brand/logo-1/LEEME.txt): navy #1D0084, sky #4DA3FF, light sky #9AD8FF over footage, white. Poppins 600/700 + Inter 600.
"""
import json, os, re, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ED = json.load(open(os.path.join(ROOT, "edit.json")))
INS = {i["id"]: i for i in ED["inserts"]}
WORDS = ED["words"]
TOTAL = ED["total"]


def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", t)


def word(w, after=0.0, k=0):
    """the k-th word «w» at or after `after` (edit seconds)."""
    return [x for x in WORDS if x["t"] >= after - 1e-6 and norm(x["text"]) == norm(w)][k]


def at(w, after=0.0, k=0):
    return word(w, after, k)["t"]


def till(w, after=0.0, k=0):
    return word(w, after, k)["end"]


def ins_t(iid):
    i = INS[iid]; return i["start"], round(i["start"] + i["duration"], 3)


def recut(w, after=0.0):
    """a change of her framing in the pause before word w, on a frame (floored to 3 decimals like tools/edit.py)."""
    return (round((at(w, after) - 0.12) * 30) * 1000 // 30) / 1000


def sub(s, d):
    def f(m):
        v = d[m.group(1)]
        return ("%.3f" % v).rstrip("0").rstrip(".") if isinstance(v, float) else str(v)
    return re.sub(r"«([A-Z][A-Z0-9_]*)»", f, s)


FONTS = "\n".join('    @font-face { font-family: "%s"; font-weight: %d; font-style: normal; src: url("assets/fonts/%s") format("woff2"); }'
                  % (f, w, f"{f.lower()}-latin-{w}-normal.woff2") for f, w in [("Poppins", 600), ("Poppins", 700), ("Inter", 600)])

BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; font-family: "Poppins", sans-serif; color: #FFFFFF; }
"""


def comp(cid, d, P, css, body, js, cues=None):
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
""", dict(cues or {}, P=P, D=float(d), CID=cid))
