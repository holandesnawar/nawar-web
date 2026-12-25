"""The CTA button «Haz clic en el botón» (review v4), the same file in ugc-nawar-5 and ugc-nawar-6.

An ink bar with one Dutch-orange tile holding the arrow. In: the tile pops, the bar unrolls from it, the words rise. On the
spoken «clic» it is pressed: the orange floods the whole bar and the label turns to ink exactly at the moving edge; it holds,
then goes back to the tile. A second press on the last words leaves it orange on the last frame. Nothing else on the picture
(client: only the button and the captions). y 1444–1592, x 128–952.
All the geometry comes from three CSS variables GSAP tweens (--w width, --g tile inset, --h flood 0–1): no callbacks, so any
frame renders the same whatever was seeked before.
"""
INK, ORANGE = "#0F0A36", "#FF5A1F"
W, H, R, TILE = 824, 148, 42, 124

CSS = """
    #o-btn { --w: 824px; --g: 12px; --h: 0; --x: calc((824px - var(--w)) / 2); position: absolute; left: 128px; top: 1444px; width: 824px; height: 148px; transform-origin: 50% 50%; }
    #o-sh, #o-edge { position: absolute; top: 0; bottom: 0; left: var(--x); right: var(--x); border-radius: 42px; }
    #o-sh { box-shadow: 0 2px 3px rgba(18,10,45,0.30), 0 9px 16px -6px rgba(18,10,45,0.36), 0 20px 30px -14px rgba(18,10,45,0.38); }
    #o-edge { box-shadow: inset 0 0 0 1.5px rgba(255,255,255,0.18); }
    #o-face { position: absolute; inset: 0; background: INK; clip-path: inset(0 var(--x) round 42px); }
    #o-tile { position: absolute; inset: 0; background: ORANGE;
      clip-path: inset(var(--g) calc(var(--x) + var(--g)) var(--g) calc(var(--x) + var(--w) - var(--g) - 124px - var(--h) * (var(--w) - 124px - 2 * var(--g))) round calc(42px - var(--g))); }
    .o-txt { position: absolute; left: 58px; top: 0; height: 148px; font-family: "Poppins", sans-serif; font-weight: 700; font-size: 60px; letter-spacing: -0.021em; line-height: 148px; white-space: nowrap;
      transform: translateX(var(--x)); color: #FFFFFF; }
    #o-tile .o-txt { color: INK; }
    .o-txt i { display: inline-block; overflow: hidden; font-style: normal; height: 96px; line-height: 96px; vertical-align: middle; margin-right: 0.225em; }
    .o-txt i:last-child { margin-right: 0; }
    .o-txt span { display: inline-block; }
    #o-arr { position: absolute; left: 0; top: 0; width: 124px; height: 124px; overflow: hidden; transform: translate(calc(var(--x) + var(--w) - 136px), 12px); }
    #o-arr svg { position: absolute; left: 28px; top: 28px; overflow: visible; display: block; }
""".replace("INK", INK).replace("ORANGE", ORANGE)

_w = "".join("<i><span>%s</span></i>" % w for w in "Haz clic en el botón".split())
_a = '<path d="M34 4V60 M9 35.5 L34 60.5 L59 35.5"/>'
BODY = f"""    <div id="o-btn"><div id="o-sh"></div>
      <div id="o-face"><div class="o-txt" id="o-t1">{_w}</div><div id="o-tile"><div class="o-txt" id="o-t2" aria-hidden="true">{_w}</div></div>
        <div id="o-arr"><svg width="68" height="68" viewBox="0 0 68 68" fill="none" stroke="{INK}" stroke-width="10"><g id="o-a1">{_a}</g><g id="o-a2">{_a}</g></svg></div></div>
      <div id="o-edge"></div></div>"""


def js(clic, last):
    """clic, last: composition seconds of the two presses (the second one holds the orange to the end)."""
    t0 = 0.12                                         # button in
    out = [f"""
      const words = document.querySelectorAll("#o-t1 span"), B = q("btn"), F = {{ immediateRender: false }};
      tl.fromTo(B, {{ scale: 0 }}, {{ scale: 1, duration: 0.34, ease: "back.out(1.5)" }}, {t0});
      tl.fromTo(B, {{ "--w": "148px" }}, {{ "--w": "824px", duration: 0.52, ease: "expo.inOut" }}, {t0 + 0.20:.3f});
      tl.fromTo(q("a1"), {{ y: -96 }}, {{ y: 0, duration: 0.34, ease: "expo.out" }}, {t0 + 0.12:.3f});
      tl.set(q("a2"), {{ y: -96 }}, 0);
      tl.fromTo(words, {{ yPercent: 108 }}, {{ yPercent: 0, duration: 0.40, ease: "expo.out", stagger: 0.04 }}, {t0 + 0.46:.3f});
      tl.set(q("t2"), {{ autoAlpha: 0 }}, 0);
      tl.set(q("t2"), {{ autoAlpha: 1 }}, {t0 + 1.0:.3f});"""]

    def drop(t):
        out.append(f"""
      tl.fromTo(q("a1"), {{ y: 0 }}, {{ y: 96, duration: 0.20, ease: "power2.in", ...F }}, {t:.3f});
      tl.fromTo(q("a2"), {{ y: -96 }}, {{ y: 0, duration: 0.36, ease: "expo.out", ...F }}, {t + 0.18:.3f});
      tl.set(q("a1"), {{ y: 0 }}, {t + 0.60:.3f}); tl.set(q("a2"), {{ y: -96 }}, {t + 0.60:.3f});""")

    def press(t, hold):
        out.append(f"""
      tl.fromTo(B, {{ scale: 1, y: 0 }}, {{ scale: 0.955, y: 5, duration: 0.10, ease: "power2.out", ...F }}, {t:.3f});
      tl.fromTo(B, {{ scale: 0.955, y: 5 }}, {{ scale: 1, y: 0, duration: 0.42, ease: "back.out(2.2)", ...F }}, {t + 0.14:.3f});
      tl.fromTo(B, {{ "--h": 0, "--g": "12px" }}, {{ "--h": 1, "--g": "-1px", duration: 0.30, ease: "power2.inOut", ...F }}, {t:.3f});
      tl.fromTo(q("edge"), {{ opacity: 1 }}, {{ opacity: 0, duration: 0.22, ease: "none", ...F }}, {t + 0.05:.3f});""")
        drop(t + 0.02)
        if hold:
            out.append(f"""
      tl.fromTo(B, {{ "--h": 1, "--g": "-1px" }}, {{ "--h": 0, "--g": "12px", duration: 0.46, ease: "power3.inOut", ...F }}, {t + 0.30 + hold:.3f});
      tl.fromTo(q("edge"), {{ opacity: 0 }}, {{ opacity: 1, duration: 0.26, ease: "none", ...F }}, {t + 0.42 + hold:.3f});""")
    press(clic, 0.75)
    drop(clic + (last - clic) / 2)
    press(last, 0)
    return "".join(out) + "\n"
