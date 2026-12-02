"""Nawar recorded-lesson deck components, shared by every lecciones/<lesson>/build.py.

The look follows the finished Claude Design lessons Rida approved (M4 L3 «Kalender en tijd», M6/M5 «Dit, deze, dat en
die», M7 L1): brand blue/white grounds, flat cards (no outer shadows), Apple emojis, titles with a soft text shadow on
blue, light-blue support cards, no badges behind numbers, no red text (red only for the PAUZEER pill and for
crossed-out wrong answers).

Each function returns an HTML string; `deck()` wraps the slides into one file (one 1920×1080 <section> per slide,
inline styles, no JavaScript) and copies the Apple emoji images it used into <deck dir>/assets/emoji/.
Elements the teacher reads aloud carry data-hl="key" (the video highlight).

Header (option 1, Rida dic 2026): a small uppercase kicker with the Spanish of the title (or the pill), then the
Dutch title alone. Never a sentence under the title."""
import html, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMOJI_SRC = os.path.join(ROOT, ".raw", "apple-emoji", "package", "img", "apple", "64")
_used_emoji = {}

BLUE = "radial-gradient(circle at 50% 50%, #025DC7 0%, #120081 100%)"
WHITE = "#FFFFFF"
LOGO = '<img src="assets/nawar.png" alt="Nawar" style="position:absolute;top:40px;right:60px;height:60px;">'
LOGO_BIG = '<img src="assets/nawar.png" alt="Nawar" style="position:absolute;top:44px;right:60px;height:66px;">'
X0, CW = 564, 1296          # content column
TOP, BOTTOM = 266, 1010     # content area: ~24px under the title (the references)
SHADOW = "text-shadow:0 4px 16px rgba(0,0,0,0.28);"   # titles on blue only
CHECK = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" style="flex:none;"><circle cx="12" cy="12" r="12" '
         'fill="#17C85D"></circle><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.4" stroke-linecap="round" '
         'stroke-linejoin="round"></path></svg>')


# ---------- Apple emoji -------------------------------------------------------------------------------------------
def _emoji_file(ch):
    code = "-".join(f"{ord(c):x}" for c in ch)
    for cand in (code, code.replace("-fe0f", ""), code + "-fe0f"):
        if os.path.exists(os.path.join(EMOJI_SRC, cand + ".png")):
            return cand + ".png"
    raise SystemExit(f"no Apple emoji image for {ch!r} ({code}) — extract emoji-datasource-apple into .raw/apple-emoji")


def emo(ch, size=34, gap=12, valign=-0.16):
    """an Apple emoji as an image (renders the same everywhere: Open Design, browsers, the video), followed by a gap"""
    f = _emoji_file(ch)
    _used_emoji[f] = True
    return (f'<img src="assets/emoji/{f}" alt="{ch}" style="display:inline-block;width:{size}px;height:{size}px;'
            f'vertical-align:{valign}em;margin-right:{gap}px;">')


def _emojify(text, size):
    """replace emoji characters in a short label by Apple images"""
    pat = re.compile("([\U0001F000-\U0001FAFF☀-➿⬀-⯿⏩-⏺](?:️)?(?:[\U0001F3FB-\U0001F3FF])?"
                     "(?:‍[\U0001F000-\U0001FAFF☀-➿](?:️)?)*)")
    return pat.sub(lambda m: emo(m.group(1), size, gap=10), text)


# ---------- colours -----------------------------------------------------------------------------------------------
class C:
    def __init__(self, white):
        self.white = white
        self.text = "#120081" if white else "#fff"
        self.accent = "#025DC7" if white else "#9AD8FF"      # kickers, numbers, Spanish on cards
        self.es = "#025DC7" if white else "#9AD8FF"
        self.card = ("background:#fff;border:2px solid #CBD7F2;" if white else
                     "background:linear-gradient(180deg,#203FAF,#202DA6);border:1.5px solid rgba(154,216,255,0.60);")
        self.num = "#120081" if white else "#9AD8FF"
        self.shadow = "" if white else SHADOW


def section(n, label, notes, body, white=False):
    c = C(white)
    return (f'<section data-label="{html.escape(label)}" data-screen-label="{n:02d}" data-speaker-notes="{html.escape(notes)}">\n'
            f'  <div style="position:relative;width:1920px;height:1080px;background:{WHITE if white else BLUE};'
            f'font-family:Inter,sans-serif;color:{c.text};overflow:hidden;">\n{body}\n  </div>\n</section>')


def slot(white):
    b, f = ("rgba(18,0,129,0.55)", "#F2F6FC") if white else ("rgba(255,255,255,0.50)", "rgba(255,255,255,0.05)")
    return (f'<div style="position:absolute;left:64px;top:92px;width:412px;height:230px;border:1.5px solid {b};'
            f'border-radius:20px;background:{f};"></div>')


def pause_pill():
    bars = ('<span style="display:inline-flex;gap:5px;margin-right:14px;"><span style="width:6px;height:20px;border-radius:2px;'
            'background:#fff;"></span><span style="width:6px;height:20px;border-radius:2px;background:#fff;"></span></span>')
    return (f'<span style="display:inline-flex;align-items:center;background:#ED4645;color:#fff;font-size:24px;font-weight:700;'
            f'letter-spacing:2px;border-radius:999px;padding:12px 28px;">{bars}PAUZEER DE VIDEO</span>')


# ---------- header ------------------------------------------------------------------------------------------------
def title(h1, kicker, white, kind=None, top=112):
    """kind=None: kicker = the Spanish of the title, small caps in the accent colour.
       kind="pause": the red PAUZEER pill, then the kicker beside it.
       kind="answers": the green «✅ DE ANTWOORDEN · LAS RESPUESTAS» kicker (kicker text appended after it)."""
    c = C(white)
    k = (f'<span style="font-size:24px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:{c.accent};">'
         f'{kicker}</span>') if kicker else ""
    if kind == "pause":
        plain_k = re.sub(r"<[^>]+>", "", kicker or "")
        if len(plain_k) <= 30:     # short: beside the pill
            head = f'<div style="display:flex;align-items:center;gap:22px;">{pause_pill()}{k}</div>'
            top -= 22
        else:                      # long: its own line between the pill and the title (never into the logo)
            head = f'<div>{pause_pill()}</div><div style="margin-top:22px;">{k}</div>'
            top -= 58
    elif kind == "answers":
        extra = f' · {kicker}' if kicker else ""
        head = (f'<div style="font-size:24px;font-weight:700;letter-spacing:3px;color:{"#0E9F4A" if white else "#17C85D"};">{emo("✅", 30, gap=12)}'
                f'DE ANTWOORDEN · LAS RESPUESTAS{extra.upper()}</div>')
    else:
        head = k
    plain = re.sub(r"<[^>]+>", "", h1)
    size = 80 if len(plain) <= 26 else (68 if len(plain) <= 32 else 60)
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;">{head}'
            f'<h1 style="margin:18px 0 0;font-size:{size}px;font-weight:800;letter-spacing:-2px;line-height:1.05;'
            f'white-space:nowrap;{c.shadow}">{h1}</h1></div>')


# ---------- left column -------------------------------------------------------------------------------------------
def side_card(white, kicker, text, top=352, dark=False):
    """support card under the camera: light-blue on blue slides, white (or dark navy) on white slides.
       kicker starts with an emoji: it becomes an Apple emoji followed by a space. Never red."""
    if dark:
        box, kc, tc = "background:#120081;", "#9AD8FF", "#fff"
    elif white:
        box, kc, tc = "background:#fff;border:2px solid #CBD7F2;", "#025DC7", "#1B2A6B"
    else:
        box, kc, tc = "background:#9AD8FF;", "#025DC7", "#1B2A6B"
    return (f'<div style="position:absolute;left:64px;top:{top}px;width:412px;{box}border-radius:20px;padding:26px 30px;">'
            f'<div style="font-size:24px;font-weight:800;letter-spacing:1px;color:{kc};">{_emojify(kicker, 28)}</div>'
            f'<div style="margin-top:10px;font-size:27px;font-weight:500;color:{tc};line-height:1.36;text-wrap:pretty;">{text}</div></div>')


def nu_jij(white, text, top=352):
    return (f'<div style="position:absolute;left:64px;top:{top}px;width:412px;background:#9AD8FF;border-radius:20px;padding:24px 30px;">'
            f'<div style="font-size:32px;font-weight:900;color:#120081;">{emo("🫵🏼", 40, gap=12, valign=-0.2)}Nu jij!</div>'
            f'<div style="margin-top:8px;font-size:26px;font-weight:500;color:#1B2A6B;line-height:1.36;text-wrap:pretty;">{text}</div></div>')


# ---------- content blocks ----------------------------------------------------------------------------------------
def kw(t, white=False):
    """a key word inside a sentence: weight only, same colour"""
    return f'<span style="font-weight:800;">{t}</span>'


def mark(t, white=False, color=None):
    """the form the slide is about: bold + coloured underline, same text colour"""
    col = color or ("#025DC7" if white else "#9AD8FF")
    return (f'<span style="font-weight:800;text-decoration:underline;text-decoration-color:{col};text-decoration-thickness:4px;'
            f'text-underline-offset:9px;">{t}</span>')


def ans(t, white=True):
    """an answer on a correction slide: bold + green underline"""
    return mark(t, white, "#17C85D")


def num(i, white):
    return f'<span style="font-weight:800;color:{C(white).num};">{i} ·</span> '


def rule_card(white, nl, es=None, top=None, label=None):
    """the key rule: light-blue card, dark text (the reference «op + dag» / «S + V + rest» card)"""
    lab = (f'<div style="font-size:22px;font-weight:700;letter-spacing:3px;color:#025DC7;margin-bottom:10px;">{label}</div>'
           if label else "")
    top = TOP if top is None else top
    sub = f'<div style="margin-top:10px;font-size:27px;font-weight:500;color:#1B2A6B;line-height:1.35;">{es}</div>' if es else ""
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;background:#9AD8FF;border-radius:20px;padding:30px 36px;">'
            f'{lab}<div style="font-size:34px;font-weight:700;color:#120081;line-height:1.3;text-wrap:balance;">{nl}</div>{sub}</div>')


def rows(white, items, top=TOP, gap=16, fs=38, fs_es=28, row_h=96, pad="0 36px", es_right=True):
    """a list of cards, one per row: items = [(key, nl_html, es_html_or_None)]. Dutch 700, Spanish 400 in the accent
    colour, right-aligned (es_right) or under the Dutch. Rows keep their own height (no stretching)."""
    c = C(white)
    out = []
    for key, nl, es in items:
        hl = f' data-hl="{key}"' if key else ""
        if es and es_right:
            inner = (f'<span style="flex:1;font-size:{fs}px;font-weight:700;color:{c.text};">{nl}</span>'
                     f'<span style="font-size:{fs_es}px;font-weight:400;color:{c.es};text-align:right;">{es}</span>')
            out.append(f'<div{hl} style="{c.card}border-radius:20px;min-height:{row_h}px;display:flex;align-items:center;gap:24px;padding:{pad};">{inner}</div>')
        else:
            sub = f'<div style="margin-top:8px;font-size:{fs_es}px;font-weight:500;color:{c.es};">{es}</div>' if es else ""
            out.append(f'<div{hl} style="{c.card}border-radius:20px;min-height:{row_h}px;display:flex;flex-direction:column;'
                       f'justify-content:center;padding:{pad};"><div style="font-size:{fs}px;font-weight:700;color:{c.text};line-height:1.3;text-wrap:balance;">{nl}</div>{sub}</div>')
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;display:flex;flex-direction:column;gap:{gap}px;">'
            + "".join(out) + "</div>")


def grid(white, items, cols, top=TOP, gap=18, fs=36, fs_es=26, row_h=96):
    """short items in a grid: items = [(key, nl_html, es_html_or_None)]"""
    c = C(white)
    cards = "".join(
        f'<div data-hl="{k}" style="{c.card}border-radius:20px;min-height:{row_h}px;padding:18px 32px;display:flex;'
        f'flex-direction:column;justify-content:center;"><div style="font-size:{fs}px;font-weight:700;color:{c.text};line-height:1.3;">{nl}</div>'
        + (f'<div style="margin-top:6px;font-size:{fs_es}px;font-weight:400;color:{c.es};">{es}</div>' if es else "") + "</div>"
        for k, nl, es in items)
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;display:grid;'
            f'grid-template-columns:repeat({cols},1fr);gap:{gap}px;">{cards}</div>')


def chips(white, words, top=TOP):
    c = C(white)
    bg = "#EAF2FF" if white else "rgba(154,216,255,0.16)"
    bd = "#CBD7F2" if white else "rgba(154,216,255,0.45)"
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;display:flex;flex-wrap:wrap;gap:10px;">' + "".join(
        f'<span style="display:inline-flex;align-items:center;background:{bg};border:1.5px solid {bd};color:{c.text};font-size:26px;'
        f'font-weight:600;border-radius:999px;padding:6px 20px;">{w}</span>' for w in words) + "</div>")


def word_card(white, key, art, noun, plural, es, img, fit="cover", pos="50% 50%"):
    c = C(white)
    sep = "border-top:2px solid #EAF2FF;" if white else ""
    es = " · ".join(f'<span style="white-space:nowrap;">{part}</span>' for part in es.split(" · "))
    pl = f'<div style="margin-top:4px;font-size:25px;font-weight:700;color:{c.accent};">{plural}</div>' if plural else ""
    return (f'<div data-hl="{key}" style="{c.card}border-radius:20px;overflow:hidden;display:flex;flex-direction:column;">'
            f'<div style="flex:1;min-height:0;background:#fff;"><img src="{img}" alt="{noun}" '
            f'style="width:100%;height:100%;object-fit:{fit};object-position:{pos};display:block;"></div>'
            f'<div style="flex:none;{sep}padding:14px 20px 16px;"><div style="font-size:34px;font-weight:800;color:{c.text};line-height:1.1;">'
            f'<span style="font-weight:600;color:{c.accent};">{art}</span> {noun}</div>{pl}'
            f'<div style="margin-top:4px;font-size:24px;font-weight:500;color:{c.es};">{es}</div></div></div>')


# ---------- whole slides ------------------------------------------------------------------------------------------
def objectives(n, label, h1, kicker, items, notes, side=None):
    """items = [(key, html)], 3–5 objectives (the reference «Los objetivos» slide)"""
    k = len(items)
    pad = {3: 30, 4: 26, 5: 22}.get(k, 22)
    rows_ = "".join(
        f'<div data-hl="{key}" style="display:flex;align-items:center;gap:26px;background:linear-gradient(180deg,#203FAF,#202DA6);'
        f'border:1.5px solid rgba(154,216,255,0.40);border-radius:20px;padding:{pad}px 36px;">{CHECK}'
        f'<span style="font-size:34px;font-weight:400;color:#fff;line-height:1.3;">{t}</span></div>' for key, t in items)
    body = [slot(False), LOGO, title(h1, kicker, False),
            f'<div style="position:absolute;left:{X0}px;top:{TOP}px;width:{CW}px;display:flex;flex-direction:column;gap:18px;">{rows_}</div>']
    if side:
        body.append(side_card(False, *side))
    return section(n, label, notes, "\n".join(body))


def strong(t, white=False):
    return f'<strong style="font-weight:700;">{t}</strong>'


def cover(module, h1, lesson, notes):
    """exactly the approved cover: white camera panel + light-blue line, kicker in italic, title in mixed case with a
    soft shadow, «Lección N → …», the 👨🏻‍💻 line. No description, no decorative circle."""
    body = "\n".join([
        '<div style="position:absolute;left:0;top:0;width:632px;height:1080px;background:#fff;"></div>',
        '<div style="position:absolute;left:632px;top:0;width:4px;height:1080px;background:#9AD8FF;"></div>',
        LOGO_BIG,
        '<div style="position:absolute;left:732px;top:0;width:1120px;height:1080px;display:flex;flex-direction:column;justify-content:center;">'
        f'<div style="font-style:italic;font-size:34px;font-weight:400;color:#EAF2FF;{SHADOW}">{module}</div>'
        f'<h1 style="margin:34px 0 0;font-size:104px;font-weight:800;letter-spacing:-3px;line-height:1.0;{SHADOW}">{h1}</h1>'
        f'<div style="margin-top:34px;font-size:56px;font-weight:700;line-height:1.2;{SHADOW}">{lesson}</div>'
        f'<div style="display:flex;align-items:center;gap:34px;margin-top:56px;">{emo("👨🏻‍💻", 88, gap=0)}'
        '<span style="font-size:34px;font-weight:600;line-height:1.45;">SILENCIA EL MÓVIL, CIERRA PESTAÑAS<br>Y TOMA APUNTES</span></div></div>'])
    return section(1, "Portada", notes, body)


def closing(n, summary, pills, notes):
    """the reference «Tot ziens» slide: big title with 👋, light-blue line, summary, two pills"""
    pl = "".join(
        f'<div style="margin-top:{40 if i == 0 else 16}px;"><span style="display:inline-flex;align-items:center;'
        + ("background:#9AD8FF;color:#120081;" if i == 0 else "background:rgba(255,255,255,0.10);border:1.5px solid rgba(255,255,255,0.45);color:#fff;")
        + f'border-radius:999px;padding:14px 28px;font-size:24px;font-weight:700;letter-spacing:1px;">{p}</span></div>'
        for i, p in enumerate(pills))
    body = "\n".join([
        '<div style="position:absolute;right:-120px;bottom:-160px;width:520px;height:520px;border-radius:50%;background:rgba(255,255,255,0.05);"></div>',
        LOGO_BIG,
        '<div style="position:absolute;left:560px;top:0;width:1240px;height:1080px;display:flex;flex-direction:column;justify-content:center;">'
        f'<h1 style="margin:0;font-size:118px;font-weight:800;letter-spacing:-3px;line-height:1.0;{SHADOW}">{emo("👋", 100, gap=26, valign=-0.08)}Tot ziens!</h1>'
        f'<div style="margin-top:22px;font-size:46px;font-weight:700;color:#9AD8FF;">¡Hasta la próxima clase!</div>'
        f'<div style="margin-top:30px;font-size:34px;font-weight:400;color:#fff;max-width:1100px;line-height:1.5;">{summary}</div>'
        f'{pl}</div>'])
    return section(n, "Cierre", notes, body)


ARROW = ('<svg viewBox="0 0 24 16" style="display:inline-block;width:0.78em;height:0.52em;margin:0 0.26em;vertical-align:0.04em;" '
         'fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 8h19M14 2l7 6-7 6"/></svg>')
ARROW2 = ('<svg viewBox="0 0 24 16" style="display:inline-block;width:0.78em;height:0.52em;margin:0 0.26em;vertical-align:0.04em;" '
          'fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h18M8 3L3 8l5 5M16 3l5 5-5 5"/></svg>')


def _arrows(htm):
    """→ and ↔ in text (not inside tags/attributes) become bold SVG arrows in the text colour"""
    return re.sub(r">([^<]*)<", lambda m: ">" + m.group(1).replace("→", ARROW).replace("↔", ARROW2) + "<", htm)


def deck(title_text, slides, out_path):
    """write the deck and copy the Apple emoji images it uses next to it"""
    d = os.path.join(os.path.dirname(os.path.abspath(out_path)), "assets", "emoji")
    os.makedirs(d, exist_ok=True)
    for f in _used_emoji:
        shutil.copy(os.path.join(EMOJI_SRC, f), os.path.join(d, f))
    head = f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<title>{html.escape(title_text)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}} body{{margin:0;background:#0b0b1a;}} strong,b{{font-weight:700}} section{{display:block;width:1920px;height:1080px;margin:0 auto 40px;}}</style>
</head>
<body>
"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(head + _arrows("\n".join(slides)) + "\n</body>\n</html>\n")
    return out_path
