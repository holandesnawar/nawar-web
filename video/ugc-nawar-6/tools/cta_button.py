"""The CTA button «Haz clic en el botón» (proposal A «letra y línea»), the same file in ugc-nawar-5 and ugc-nawar-6.

Flat sky #4DA3FF, navy Poppins 600, one thin arrow; no shadow, no gradient, no orange. x 200–880, y 1448–1568. It rises 16 px and
fades in over 0.3 s, then stands still: on «clic» a very small press (2 %), on «botón» the arrow dips 6 px once. Nothing else
on the picture (client: only the button and the captions). Explicit fromTo tweens only.
"""
CSS = """
    #o-btn { position: absolute; left: 200px; top: 1448px; width: 680px; height: 120px; border-radius: 24px; background: #4DA3FF; color: #1D0084;
      display: flex; align-items: center; justify-content: center; gap: 20px; font-family: "Poppins", sans-serif; font-weight: 600; font-size: 50px;
      line-height: 1; letter-spacing: -0.025em; white-space: nowrap; transform-origin: 50% 50%; }
    #o-btn svg { display: block; width: 46px; height: 46px; overflow: visible; }
"""
BODY = """    <div id="o-btn"><span>Haz clic en el botón</span><svg viewBox="3 3 18 18" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path id="o-arr" d="M12 5v14M6 13l6 6 6-6"/></svg></div>"""


def js(clic, boton, t0=0.10):
    """composition seconds: t0 the entrance, clic the press, boton the arrow's dip (6 px = 2.35 units of its viewBox)."""
    return f"""
      const B = q("btn"), A = q("arr"), F = {{ immediateRender: false }};
      tl.fromTo(B, {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.30, ease: "power2.out" }}, {t0:.3f});
      tl.fromTo(B, {{ scale: 1 }}, {{ scale: 0.98, duration: 0.09, ease: "power2.out", ...F }}, {clic:.3f});
      tl.fromTo(B, {{ scale: 0.98 }}, {{ scale: 1, duration: 0.22, ease: "power2.out", ...F }}, {clic + 0.11:.3f});
      tl.fromTo(A, {{ y: 0 }}, {{ y: 2.35, duration: 0.18, ease: "power2.out", ...F }}, {boton:.3f});
      tl.fromTo(A, {{ y: 2.35 }}, {{ y: 0, duration: 0.30, ease: "power2.out", ...F }}, {boton + 0.18:.3f});
"""
