"""«Letra y línea» (proposal A of ../ugc-nawar-diseno/SISTEMA.md, chosen by the client on 25-12-2026): type set straight on the
picture and one thin blue line that runs at the pace of the voice. The same file in ugc-nawar-5 and ugc-nawar-6.

What there is: a HEADLINE (two lines, white + light sky), ROWS (label · text · hairline), a LIST (rows without label), the
PAYOFF (small question, big answer, full line) and the captions' type. What there is not, ever: full-screen grounds, cards,
bubbles, icons, orange, bounces, scale pops, typing.

Grid: left margin x 72, measure 936 px, row text at x 244. Type starts at y ≈ 150 and ends above her hair.
Motion: ease-out only. Hairline 0.35 s left to right; type rises 12 px and fades in over 0.25 s; the blue line lasts exactly
as long as the words it goes with; everything leaves with a 0.2 s fade that ends on the frame before the cut. The shade never
blinks on one wall: it is whole from the first frame after a cut to a new picture, it holds across a cut between two scenes with
type, and it only fades (with the type) where the same picture goes on clean. Every tween is a fromTo with explicit values (immediateRender: false from the second one on the same property), so any frame renders the same whatever was seeked before.

    s = Scene("list", "li", t0, end)              # composition id, id prefix; every time is in EDIT seconds
    s.shade(); s.rows([...]); s.fill(0, a, b)
    html, t0, d = s.build(comp)
"""
NAVY, SKY, SKY2, INK = "#1D0084", "#4DA3FF", "#9AD8FF", "16,16,20"
WHITE, QUIET = "rgba(255,255,255,1)", "rgba(255,255,255,0.72)"
F = "immediateRender: false"

CSS = """
    .ln-all { position: absolute; left: 0; top: 0; width: 1080px; height: 700px; color: #FFFFFF; }
    /* neutral, only behind the type, gone (with an eased tail, no edge) above her eyes; fades with the type; never on the CTA */
    .ln-shade { position: absolute; left: 0; top: 0; width: 1080px; }
    .ln-h { position: absolute; left: 67px; width: 960px; font-family: "Poppins", sans-serif; font-weight: 600; font-size: 96px; line-height: 1.08;
      letter-spacing: -0.035em; white-space: nowrap; text-shadow: 0 2px 16px rgba(INK,0.34); }
    .ln-h div { display: block; } .ln-h .ln-b { color: SKY2; }
    .ln-q { position: absolute; left: 72px; font-family: "Inter", sans-serif; font-weight: 600; font-size: 40px; line-height: 1; letter-spacing: -0.015em;
      color: rgba(255,255,255,0.86); white-space: nowrap; text-shadow: 0 2px 16px rgba(INK,0.45); }
    .ln-row { position: absolute; left: 72px; width: 936px; }
    .ln-k { position: absolute; left: 0; font-family: "Inter", sans-serif; font-weight: 600; font-size: 36px; line-height: 1; letter-spacing: -0.01em;
      white-space: nowrap; color: rgba(255,255,255,0.72); text-shadow: 0 2px 16px rgba(INK,0.45); }
    .ln-v { position: absolute; top: 0; font-family: "Poppins", sans-serif; font-weight: 600; font-size: 56px; letter-spacing: -0.03em; white-space: nowrap;
      color: rgba(255,255,255,0.72); text-shadow: 0 2px 16px rgba(INK,0.45); }
    .ln-v.ln-on { color: #FFFFFF; } .ln-k.ln-on { color: SKY2; }
    .ln-hair, .ln-line { position: absolute; display: block; left: 0; width: 936px; transform-origin: 0 50%; }
    .ln-hair { height: 2px; background: rgba(255,255,255,0.45); }
    .ln-line { height: 4px; background: SKY2; }
    .ln-stub { width: auto; right: 0; }          /* a line that stops where its words stop */
""".replace("INK", INK).replace("SKY2", SKY2)

# the captions' type (paging and timing are gen.py's); no box, no shade behind: its own neutral shadow, tight (she wears cream)
CAPTION_CSS = """
    .cap-g { position: absolute; left: 90px; top: 1258px; width: 900px; height: 164px; display: flex; flex-wrap: wrap; align-content: center;
      align-items: baseline; justify-content: center; column-gap: 15px; row-gap: 0px; opacity: 0; }
    .cap-w { display: inline-block; font-family: "Poppins", sans-serif; font-weight: 600; font-size: 62px; line-height: 72px; letter-spacing: -0.02em;
      white-space: nowrap; color: #FFFFFF; text-shadow: 0 0 2px rgba(INK,0.75), 0 2px 5px rgba(INK,0.65), 0 4px 22px rgba(INK,0.38); }
    .cap-g .cap-big { font-weight: 700; }
""".replace("INK", INK)


def _shade(go):
    """an even slope from the very top (no plateau, so no edge where it ends)."""
    stops = [(0, 1), (12, .985), (24, .93), (36, .82), (48, .66), (60, .46), (72, .26), (84, .10), (93, .025), (100, 0)]
    return "linear-gradient(180deg, " + ", ".join(f"rgba({INK},{go * a:.3f}) {p}%" for p, a in stops) + ")"


class Scene:
    def __init__(self, cid, P, t0, end):
        self.cid, self.P, self.t0, self.d = cid, P, t0, round(end - t0, 3)
        self.ground, self.html, self.js, self.lab = [], [], [], []

    def T(self, t):
        return f"{max(0.0, t - self.t0):.3f}"

    def tw(self, i, a, b, t, dur, ease="power2.out", first=False):
        f = "" if first else f", {F}"
        self.js.append(f'      tl.fromTo(q("{i}"), {{ {a} }}, {{ {b}, duration: {dur:.3f}, ease: "{ease}"{f} }}, {self.T(t)});')

    def rise(self, i, t):
        self.tw(i, "opacity: 0, y: 12", "opacity: 1, y: 0", t, 0.25, first=True)

    # ---- ground
    def shade(self, go=0.36, h=700, t=None):
        """t None: whole from the scene's first frame (after a cut to a new picture, or going on from the scene before)."""
        self.ground.append(f'<div id="{self.P}-shade" class="ln-shade" style="height:{h}px;background:{_shade(go)}"></div>')
        if t is not None:
            self.tw("shade", "opacity: 0", "opacity: 1", t, 0.25, first=True)

    # ---- headline
    def headline(self, a, b, ta=None, tb=None, y=156):
        """two lines, white + light sky; ta / tb: when each rises (None: there from the first frame)."""
        self.html.append(f'<div class="ln-h" style="top:{y}px"><div id="{self.P}-ha" data-layout-allow-overlap>{a}</div>' + (f'<div id="{self.P}-hb" class="ln-b" data-layout-allow-overlap>{b}</div>' if b else "") + "</div>")
        for i, t in (("ha", ta), ("hb", tb)):
            if t is not None:
                self.rise(i, t)

    def question(self, text, t=None, y=154):
        self.html.append(f'<div class="ln-q" id="{self.P}-q" style="top:{y}px">{text}</div>')
        if t is not None:
            self.rise("q", t)

    def rule(self, y, a, b):
        """a single full-width line that fills from a to b."""
        self.html.append(f'<i class="ln-line" id="{self.P}-rule" style="left:72px;top:{y - 1}px"></i>')
        self.tw("rule", "scaleX: 0", "scaleX: 1", a, b - a, "power1.out", first=True)

    # ---- rows
    def rows(self, rows, y=150, rh=112, col=172):
        """rows: (label | None, text, t, flags). t: when the row comes in (its hairline draws, then its type rises); None: there
        from the first frame. Flags: "on" = active (white, sky label) from the start, else quiet; "line" = it has a blue line
        (moved by fill()); "stub" = that line stops where the row's words stop."""
        P = self.P; self.lab = [r[0] is not None for r in rows]
        base = rh / 2 + 56 * 0.348                           # the baseline of Poppins in its line box: the label sits on it too
        for n, (k, v, t, flags) in enumerate(rows):
            on = " ln-on" if "on" in flags.split() else ""; x = col if k is not None else 0
            lab = f'<span class="ln-k{on}" id="{P}-k{n}" style="top:{base - 36 * 0.862:.1f}px">{k}</span>' if k is not None else ""
            full = f'<i class="ln-line" id="{P}-l{n}" style="top:{rh - 3}px"></i>' if "line" in flags else ""
            stub = f'<i class="ln-line ln-stub" id="{P}-l{n}" style="left:-{x}px;top:{rh - 3}px"></i>' if "stub" in flags else ""
            self.html.append(f'<div class="ln-row" style="top:{y + n * rh}px;height:{rh}px"><i class="ln-hair" id="{P}-h{n}" style="top:{rh - 2}px"></i>{lab}'
                             f'<span class="ln-v{on}" id="{P}-v{n}" style="left:{x}px;line-height:{rh}px">{v}{stub}</span>{full}</div>')
            if t is not None:
                self.tw(f"h{n}", "scaleX: 0", "scaleX: 1", t, 0.35, first=True)
                for i in ([f"k{n}"] if lab else []) + [f"v{n}"]:
                    self.rise(i, t + 0.10)

    def on(self, n, t):
        for i, c in ([(f"k{n}", SKY2)] if self.lab[n] else []) + [(f"v{n}", WHITE)]:
            self.tw(i, f'color: "{QUIET}"', f'color: "{c}"', t, 0.15)

    def off(self, n, t, line=True):
        """quiet again: its words dim and its blue line goes (one bright blue line on screen at a time; line=False keeps it, dimmed:
        the stub that shows where her words stopped)."""
        for i, c in ([(f"k{n}", SKY2)] if self.lab[n] else []) + [(f"v{n}", WHITE)]:
            self.tw(i, f'color: "{c}"', f'color: "{QUIET}"', t, 0.20)
        self.tw(f"l{n}", "opacity: 1", f"opacity: {0 if line else 0.45}", t, 0.20)

    def fill(self, n, a, b, ease="power1.out"):
        """the blue line of row n, from a to b: the words as she says them."""
        self.tw(f"l{n}", "scaleX: 0", "scaleX: 1", a, b - a, ease, first=True)

    # ---- out
    def leave(self, t, dur=0.2, shade=True):
        """shade=False: only the type goes (the next scene goes on with the same shade)."""
        self.tw("all" if shade else "type", "opacity: 1", "opacity: 0", t, dur, "power1.in")

    def build(self, comp):
        body = "\n      ".join(self.ground + [f'<div id="{self.P}-type">'] + self.html + ["</div>"])
        html = comp(self.cid, self.d, self.P, CSS, f'    <div id="{self.P}-all" class="ln-all">\n      {body}\n    </div>', "\n".join(self.js) + "\n")
        return html, self.t0, self.d
