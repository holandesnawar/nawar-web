"""Nawar recorded-lesson deck components (the M7 L1 look), shared by every lecciones/<lesson>/build.py.
Each function returns an HTML string; `deck()` wraps the slides into one file (one 1920×1080 <section> per slide,
inline styles, no JavaScript). Elements the teacher reads aloud carry data-hl="key" for the video highlight.

Typography (what keeps a slide calm, not «todo en negrita»):
  Dutch key text 700, the word that matters 800 (or a colour accent), Spanish 500, labels/kickers 800 small caps.
Spacing: cards pad 22–28 px, gaps 14–22 px; text lists never stretch a row beyond ROW_MAX px — a short list keeps
its natural height and sits at the top of the content area, a long one fills down to y≈1020."""
import html

BLUE = "radial-gradient(circle at 50% 50%, #025DC7 0%, #120081 100%)"
WHITE = "radial-gradient(circle at 50% 38%, #FBFCFF 0%, #E7EEFB 100%)"
CHECK = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" style="flex:none;"><circle cx="12" cy="12" r="12" '
         'fill="#17C85D"></circle><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.4" stroke-linecap="round" '
         'stroke-linejoin="round"></path></svg>')
LOGO = '<img src="assets/nawar.png" alt="Nawar" style="position:absolute;top:40px;right:60px;height:60px;">'
LOGO_BIG = '<img src="assets/nawar.png" alt="Nawar" style="position:absolute;top:44px;right:60px;height:66px;">'
X0, CW = 564, 1296          # content column
TOP, BOTTOM = 318, 1020     # content area under the title (the header has air above and below)
ROW_MAX = 104               # a text row never gets taller than this


class C:
    """colours for a ground"""
    def __init__(self, white):
        self.white = white
        self.text = "#120081" if white else "#fff"
        self.sub = "#025DC7" if white else "#9AD8FF"
        self.es = "#1B2A6B" if white else "#EAF2FF"
        self.accent = "#025DC7" if white else "#9AD8FF"
        self.card = ("background:#fff;border:2px solid #CBD7F2;box-shadow:0 6px 20px rgba(2,93,199,0.10);" if white else
                     "background:linear-gradient(180deg,#203FAF,#202DA6);border:1.5px solid rgba(154,216,255,0.40);"
                     "box-shadow:0 6px 18px rgba(0,0,0,0.16);")
        self.hi = "background:#9AD8FF;"   # the highlighted (rule) card, dark text on it
        self.green = "#0FA84B" if white else "#5BE38F"


def section(n, label, notes, body, white=False):
    c = C(white)
    return (f'<section data-label="{html.escape(label)}" data-screen-label="{n:02d}" data-speaker-notes="{html.escape(notes)}">\n'
            f'  <div style="position:relative;width:1920px;height:1080px;background:{WHITE if white else BLUE};'
            f'font-family:Inter,sans-serif;color:{c.text};overflow:hidden;">\n{body}\n  </div>\n</section>')


def slot(white):
    b, f = ("rgba(18,0,129,0.10)", "rgba(2,93,199,0.05)") if white else ("rgba(255,255,255,0.10)", "rgba(255,255,255,0.05)")
    return (f'<div style="position:absolute;left:64px;top:92px;width:412px;height:230px;border:1px solid {b};'
            f'border-radius:20px;background:{f};"></div>')


def pill(kind):
    if kind == "pause":
        return ('<span style="display:inline-flex;align-items:center;gap:10px;background:#ED4645;color:#fff;font-size:24px;'
                'font-weight:700;letter-spacing:2px;border-radius:999px;padding:8px 22px;">⏸️ PAUZEER DE VIDEO</span>')
    return ('<span style="display:inline-flex;align-items:center;gap:10px;background:#17C85D;color:#fff;font-size:24px;'
            'font-weight:700;letter-spacing:2px;border-radius:999px;padding:8px 22px;">✓ NAKIJKEN · CORREGIR</span>')


def title(h1, es, white, pill_kind=None, top=96):
    """the header: [pill] + the Spanish of the title, small and grey, on one line; the Dutch title below it, alone.
    No sentence under the title (Rida, dic 2026): it looked cramped."""
    grey = "#5A6A92" if white else "rgba(234,242,255,0.72)"
    p = pill(pill_kind) if pill_kind else ""
    import re as _re
    size = 72 if len(_re.sub(r"<[^>]+>", "", h1)) <= 34 else 60     # a long title stays on one line
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;">'
            f'<div style="display:flex;align-items:center;gap:18px;min-height:46px;">{p}'
            f'<span style="font-size:26px;font-weight:500;color:{grey};">{es}</span></div>'
            f'<h1 style="margin:22px 0 0;font-size:{size}px;font-weight:800;letter-spacing:-1.5px;line-height:1.05;white-space:nowrap;">{h1}</h1></div>')


def kw(t, white=False):
    """a key word inside a sentence: weight only, same colour (no colour changes mid-sentence)"""
    return f'<span style="font-weight:800;">{t}</span>'


def mark(t, white=False, color=None):
    """a form the slide is about (e.g. the adjective without -e): bold + coloured underline, same text colour"""
    col = color or ("#025DC7" if white else "#9AD8FF")
    return (f'<span style="font-weight:800;text-decoration:underline;text-decoration-color:{col};text-decoration-thickness:4px;'
            f'text-underline-offset:8px;">{t}</span>')


def ans(t, white=True):
    """an answer on a NAKIJKEN slide: bold + green underline"""
    return mark(t, white, "#17C85D")


def badge(i, white=True):
    bg, fg = ("#EAF2FF", "#025DC7") if white else ("rgba(154,216,255,0.18)", "#9AD8FF")
    return (f'<span style="flex:none;display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;'
            f'border-radius:50%;background:{bg};color:{fg};font-size:24px;font-weight:800;">{i}</span>')


def side_card(white, kicker, text, top=352, tone="light"):
    """support card under the camera. tone light = #9AD8FF card (on blue) / white card (on white)"""
    if white:
        box, kc, tc = "background:#fff;border:2px solid #CBD7F2;box-shadow:0 6px 20px rgba(2,93,199,0.10);", "#025DC7", "#1B2A6B"
    else:
        box, kc, tc = "background:#9AD8FF;", "#025DC7", "#1B2A6B"
    if kicker.startswith("⚠️"):
        kc = "#ED4645"
    return (f'<div style="position:absolute;left:64px;top:{top}px;width:412px;{box}border-radius:20px;padding:22px 26px;">'
            f'<div style="font-size:24px;font-weight:800;letter-spacing:1px;color:{kc};">{kicker}</div>'
            f'<div style="margin-top:8px;font-size:26px;font-weight:500;color:{tc};line-height:1.35;">{text}</div></div>')


def section_block(white, kicker, name, part=None, total=None, top=352):
    """the block right under the camera: where we are in the lesson"""
    c = C(white)
    dots = ""
    if part and total:
        off = "rgba(2,93,199,0.18)" if white else "rgba(255,255,255,0.22)"
        dots = ('<div style="display:flex;gap:10px;align-items:center;margin-bottom:16px;">' + "".join(
            f'<span style="display:inline-block;width:{44 if i == part else 16}px;height:16px;border-radius:999px;'
            f'background:{c.sub if i <= part else off};"></span>' for i in range(1, total + 1)) + "</div>")
    return (f'<div style="position:absolute;left:64px;top:{top}px;width:412px;">{dots}'
            f'<div style="font-size:24px;font-weight:800;letter-spacing:1px;color:{c.sub};">{kicker}</div>'
            f'<div style="margin-top:4px;font-size:30px;font-weight:700;color:{c.es};">{name}</div></div>')


def rule_card(white, nl, es, top=TOP):
    """the highlighted rule (light-blue card, dark text)"""
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;background:#9AD8FF;border-radius:20px;padding:24px 32px;">'
            f'<div style="font-size:32px;font-weight:600;color:#120081;line-height:1.3;">{nl}</div>'
            f'<div style="margin-top:8px;font-size:25px;font-weight:500;color:#1B2A6B;line-height:1.35;">{es}</div></div>')


def rows(white, items, top=TOP, bottom=BOTTOM, gap=14, cols="1fr 360px", fs=34, fs_es=26, row_max=ROW_MAX, pad="0 30px"):
    """a list of rows: items = [(key, [cell html…])]; the first cell is Dutch (fs, 600), the last Spanish (fs_es, 500)"""
    c = C(white)
    n = len(items)
    h = min(row_max, (bottom - top - gap * (n - 1)) / n)
    out = []
    for key, cells in items:
        tds = []
        for i, cell in enumerate(cells):
            last = i == len(cells) - 1 and len(cells) > 1
            st = (f"font-size:{fs_es}px;font-weight:500;color:{'#5A6A92' if white else 'rgba(234,242,255,0.72)'};" if last else
                  f"font-size:{fs}px;font-weight:600;color:{c.text};")
            tds.append(f'<span style="{st}">{cell}</span>')
        hl = f' data-hl="{key}"' if key else ""
        out.append(f'<div{hl} style="{c.card}border-radius:16px;height:{h:.0f}px;display:grid;grid-template-columns:{cols};'
                   f'align-items:center;gap:20px;padding:{pad};">{"".join(tds)}</div>')
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;display:flex;flex-direction:column;gap:{gap}px;">'
            + "".join(out) + "</div>")


def grid_cards(white, items, cols, top=TOP, bottom=BOTTOM, gap=18, fs=32, fs_es=24, row_max=150, numbered=True):
    """short items in a grid (exercise items, answers): items = [(key, nl_html, es_html_or_None)]; a number badge each"""
    c = C(white)
    grey = "#5A6A92" if white else "rgba(234,242,255,0.72)"
    nrows = (len(items) + cols - 1) // cols
    h = min(row_max, (bottom - top - gap * (nrows - 1)) / nrows)
    cards = "".join(
        f'<div data-hl="{k}" style="{c.card}border-radius:18px;height:{h:.0f}px;padding:0 32px;display:flex;align-items:center;gap:24px;">'
        + (badge(i + 1, white) if numbered else "") +
        f'<div><div style="font-size:{fs}px;font-weight:600;color:{c.text};line-height:1.4;">{nl}</div>'
        + (f'<div style="margin-top:4px;font-size:{fs_es}px;font-weight:500;color:{grey};">{es}</div>' if es else "") + "</div></div>"
        for i, (k, nl, es) in enumerate(items))
    return (f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;display:grid;'
            f'grid-template-columns:repeat({cols},1fr);gap:{gap}px;">{cards}</div>')


def word_card(white, key, art, noun, plural, es, img, fit="cover", pos="50% 50%"):
    c = C(white)
    sep = "border-top:2px solid #EAF2FF;" if white else ""
    es = " · ".join(f'<span style="white-space:nowrap;">{part}</span>' for part in es.split(" · "))
    pl = f'<div style="margin-top:4px;font-size:25px;font-weight:700;color:{c.accent};">{plural}</div>' if plural else ""
    return (f'<div data-hl="{key}" style="{c.card}border-radius:20px;overflow:hidden;display:flex;flex-direction:column;">'
            f'<div style="flex:1;min-height:0;background:#fff;"><img src="{img}" alt="{noun}" '
            f'style="width:100%;height:100%;object-fit:{fit};object-position:{pos};display:block;"></div>'
            f'<div style="flex:none;{sep}padding:14px 20px 16px;display:flex;flex-direction:column;justify-content:center;">'
            f'<div style="font-size:34px;font-weight:800;color:{c.text};line-height:1.1;">'
            f'<span style="font-weight:600;color:{c.accent};">{art}</span> {noun}</div>{pl}'
            f'<div style="margin-top:4px;font-size:24px;font-weight:600;color:{c.es};">{es}</div></div></div>')


def objectives(n, label, h1, sub, items, notes, img=None):
    """items = [(key, html)] — 3 to 5 objectives, blue slide"""
    k = len(items)
    pad = {3: 50, 4: 36, 5: 26}.get(k, 26)
    gap = 22 if k <= 4 else 16
    rows_ = "".join(
        f'<div data-hl="{key}" style="display:flex;align-items:center;gap:22px;background:linear-gradient(180deg,#203FAF,#202DA6);'
        f'border:1.5px solid rgba(154,216,255,0.40);border-radius:20px;padding:{pad}px 38px;">{CHECK}'
        f'<span style="font-size:32px;font-weight:500;color:#EAF2FF;line-height:1.3;">{t}</span></div>' for key, t in items)
    left = (f'<div style="position:absolute;left:64px;top:352px;width:412px;height:290px;background:#fff;border-radius:20px;overflow:hidden;">'
            f'<img src="{img}" alt="" style="width:100%;height:100%;object-fit:cover;display:block;"></div>') if img else ""
    top = 180 if k <= 3 else 120
    body = "\n".join([
        slot(False), left, LOGO,
        f'<div style="position:absolute;left:{X0}px;top:{top}px;width:{CW}px;">'
        f'<div style="font-size:26px;font-weight:500;color:rgba(234,242,255,0.72);">{sub}</div>'
        f'<h1 style="margin:18px 0 0;font-size:80px;font-weight:800;letter-spacing:-1.5px;line-height:1.0;">{h1}</h1>'
        f'<div style="display:flex;flex-direction:column;gap:{gap}px;margin-top:{56 if k <= 3 else 44}px;">{rows_}</div></div>'])
    return section(n, label, notes, body)


def strong(t, white=False):
    return f'<strong style="font-weight:800;color:{"#120081" if white else "#fff"};">{t}</strong>'


def cover(module, h1, lesson, desc, notes, h1_size=100):
    body = "\n".join([
        '<div style="position:absolute;right:-120px;bottom:-180px;width:560px;height:560px;border-radius:50%;background:rgba(255,255,255,0.04);"></div>',
        '<div style="position:absolute;left:0;top:0;width:632px;height:1080px;background:#fff;"></div>',
        '<div style="position:absolute;left:632px;top:0;width:4px;height:1080px;background:#9AD8FF;"></div>',
        '<div style="position:absolute;left:0;bottom:74px;width:632px;text-align:center;font-size:30px;font-weight:800;color:#120081;">Holandés Nawar</div>',
        LOGO_BIG,
        f'<div style="position:absolute;left:732px;top:{270 if h1_size <= 100 else 286}px;width:1120px;">'
        f'<div style="font-style:italic;font-size:30px;font-weight:700;letter-spacing:6px;color:#9AD8FF;">{module}</div>'
        f'<h1 style="margin:18px 0 0;font-size:{h1_size}px;font-weight:900;letter-spacing:-3px;line-height:0.94;">{h1}</h1>'
        f'<div style="margin-top:24px;font-size:44px;font-weight:600;color:#EAF2FF;">{lesson}</div>'
        f'<div style="margin-top:16px;font-size:30px;font-weight:500;color:#9AD8FF;line-height:1.35;">{desc}</div>'
        '<div style="display:flex;align-items:center;gap:18px;margin-top:48px;"><span style="font-size:44px;">👨🏻‍💻</span>'
        '<span style="font-size:24px;font-weight:700;letter-spacing:2px;color:#fff;line-height:1.4;">SILENCIA EL MÓVIL, CIERRA PESTAÑAS<br>Y TOMA APUNTES</span></div></div>'])
    return section(1, "Portada", notes, body)


def closing(n, summary, pills, notes):
    pl = "".join(
        f'<div style="display:inline-flex;align-items:center;margin-top:{46 if i == 0 else 16}px;'
        f'{"background:#9AD8FF;" if i == 0 else "border:2px solid #9AD8FF;"}border-radius:999px;padding:14px 30px;">'
        f'<span style="font-size:26px;font-weight:800;letter-spacing:2px;color:{"#120081" if i == 0 else "#9AD8FF"};">{p}</span></div><br>'
        for i, p in enumerate(pills))
    body = "\n".join([
        '<div style="position:absolute;right:-120px;bottom:-180px;width:560px;height:560px;border-radius:50%;background:rgba(255,255,255,0.04);"></div>',
        LOGO_BIG,
        '<div style="position:absolute;left:560px;top:300px;width:1240px;">'
        '<h1 style="margin:0;font-size:118px;font-weight:900;letter-spacing:-3px;line-height:0.95;"><span style="font-size:84px;">👋</span> Tot ziens!</h1>'
        '<div style="margin-top:20px;font-size:48px;font-weight:700;color:#9AD8FF;">¡Hasta la próxima clase!</div>'
        f'<div style="margin-top:36px;font-size:36px;font-weight:500;color:#EAF2FF;max-width:1040px;line-height:1.35;">{summary}</div>'
        f'{pl}</div>'])
    return section(n, "Cierre", notes, body)


def deck(title_text, slides):
    head = f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<title>{html.escape(title_text)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}} body{{margin:0;background:#0b0b1a;}} section{{display:block;width:1920px;height:1080px;margin:0 auto 40px;}}</style>
</head>
<body>
"""
    return head + "\n".join(slides) + "\n</body>\n</html>\n"
