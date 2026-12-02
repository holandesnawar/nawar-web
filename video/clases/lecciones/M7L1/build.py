#!/usr/bin/env python3
"""Builds the first version of the M7 L1 deck from the teacher's PPTX content (Margreet, «Het lichaam & klachten»).
   python3 lecciones/M7L1/build.py
Strictly the teacher's 9 slides (no exercises added) + the Nawar cover and closing. Every word card / complaint row /
objective carries data-hl="key" so the video can highlight what the teacher is reading
(tools/render_deck.mjs --highlights). After a manual pass in Open Design, the exported HTML replaces this output and
this script is not run again."""
import html, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Modulo 7 - Leccion 1 - Het lichaam en klachten.html")

BLUE = "radial-gradient(circle at 50% 50%, #025DC7 0%, #120081 100%)"
WHITE = "radial-gradient(circle at 50% 38%, #FBFCFF 0%, #E7EEFB 100%)"
CHECK = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" style="flex:none;"><circle cx="12" cy="12" r="12" '
         'fill="#17C85D"></circle><path d="M7 12.5l3.2 3.2L17 9" stroke="#fff" stroke-width="2.4" stroke-linecap="round" '
         'stroke-linejoin="round"></path></svg>')
LOGO = '<img src="assets/nawar.png" alt="Nawar" style="position:absolute;top:40px;right:60px;height:60px;">'
LOGO_BIG = '<img src="assets/nawar.png" alt="Nawar" style="position:absolute;top:44px;right:60px;height:66px;">'


def slot(white):
    b, f = ("rgba(18,0,129,0.10)", "rgba(2,93,199,0.05)") if white else ("rgba(255,255,255,0.10)", "rgba(255,255,255,0.05)")
    return (f'<div style="position:absolute;left:64px;top:92px;width:412px;height:230px;border:1px solid {b};'
            f'border-radius:20px;background:{f};"></div>')


def section(n, label, notes, body, white=False):
    color = "#120081" if white else "#fff"
    return (f'<section data-label="{html.escape(label)}" data-screen-label="{n:02d}" data-speaker-notes="{html.escape(notes)}">\n'
            f'  <div style="position:relative;width:1920px;height:1080px;background:{WHITE if white else BLUE};'
            f'font-family:Inter,sans-serif;color:{color};overflow:hidden;">\n{body}\n  </div>\n</section>')


def title(h1, sub, white, top=104):
    sc = "#025DC7" if white else "#9AD8FF"
    return (f'<div style="position:absolute;left:564px;top:{top}px;width:1296px;">'
            f'<h1 style="margin:0;font-size:68px;font-weight:800;letter-spacing:-1.5px;line-height:1.05;">{h1}</h1>'
            f'<div style="margin-top:10px;font-size:32px;font-weight:500;color:{sc};">{sub}</div></div>')


def side_card(white, kicker, text, top=352):
    if white:
        box = "background:#fff;border:2px solid #CBD7F2;box-shadow:0 6px 20px rgba(2,93,199,0.10);"
        kc, tc = "#025DC7", "#1B2A6B"
    else:
        box = "background:#9AD8FF;"
        kc, tc = "#025DC7", "#1B2A6B"
    return (f'<div style="position:absolute;left:64px;top:{top}px;width:412px;{box}border-radius:20px;padding:22px 26px;">'
            f'<div style="font-size:24px;font-weight:800;letter-spacing:1px;color:{kc};">{kicker}</div>'
            f'<div style="margin-top:8px;font-size:26px;font-weight:600;color:{tc};line-height:1.32;">{text}</div></div>')


def progress(white, part, name, top):
    c1, c2 = ("#025DC7", "#1B2A6B") if white else ("#9AD8FF", "#EAF2FF")
    dots = "".join(f'<span style="display:inline-block;width:{44 if i == part else 16}px;height:16px;border-radius:999px;'
                   f'background:{c1 if i <= part else ("rgba(2,93,199,0.18)" if white else "rgba(255,255,255,0.22)")};"></span>'
                   for i in range(1, 6))
    return (f'<div style="position:absolute;left:64px;top:{top}px;width:412px;">'
            f'<div style="display:flex;gap:10px;align-items:center;">{dots}</div>'
            f'<div style="margin-top:16px;font-size:24px;font-weight:800;letter-spacing:1px;color:{c1};">HET LICHAAM · {part}/5</div>'
            f'<div style="margin-top:4px;font-size:30px;font-weight:700;color:{c2};">{name}</div></div>')


# photos fill their box (cover); a few need another crop or must stay whole
FIT = {"bot": "contain"}
POS = {"hoofd": "50% 30%", "rug": "50% 40%", "hand": "50% 35%", "vinger": "50% 30%", "nek": "50% 40%"}


def word_card(white, key, art, noun, plural, es, img, img_h):
    if white:
        box = "background:#fff;border:2px solid #CBD7F2;box-shadow:0 6px 20px rgba(2,93,199,0.10);"
        c_nl, c_art, c_pl, c_es, sep = "#120081", "#025DC7", "#025DC7", "#1B2A6B", "border-top:2px solid #EAF2FF;"
    else:
        box = ("background:linear-gradient(180deg,#203FAF,#202DA6);border:1.5px solid rgba(154,216,255,0.40);"
               "box-shadow:0 6px 18px rgba(0,0,0,0.16);")
        c_nl, c_art, c_pl, c_es, sep = "#fff", "#9AD8FF", "#9AD8FF", "#EAF2FF", ""
    es = " · ".join(f'<span style="white-space:nowrap;">{part}</span>' for part in es.split(" · "))
    pl = (f'<div style="margin-top:4px;font-size:25px;font-weight:700;color:{c_pl};">{plural}</div>' if plural else "")
    return (f'<div data-hl="{key}" style="{box}border-radius:20px;overflow:hidden;display:flex;flex-direction:column;">'
            f'<div style="flex:1;min-height:0;background:#fff;"><img src="assets/m7l1_{img}.jpg" alt="{noun}" '
            f'style="width:100%;height:100%;object-fit:{FIT.get(img, "cover")};object-position:{POS.get(img, "50% 50%")};display:block;"></div>'
            f'<div style="flex:none;{sep}padding:14px 20px 16px;display:flex;flex-direction:column;justify-content:center;">'
            f'<div style="font-size:34px;font-weight:800;color:{c_nl};line-height:1.1;">'
            f'<span style="font-weight:600;color:{c_art};">{art}</span> {noun}</div>{pl}'
            f'<div style="margin-top:4px;font-size:24px;font-weight:600;color:{c_es};">{es}</div></div></div>')


def vocab_slide(n, white, part, name, sub, words, cols, notes, side=None):
    rows = (len(words) + cols - 1) // cols
    img_h = 196 if cols == 4 else 214
    cards = "".join(word_card(white, *w, img_h=img_h) for w in words)
    grid = (f'<div style="position:absolute;left:564px;top:262px;width:1296px;height:760px;display:grid;'
            f'grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr);gap:22px;">{cards}</div>')
    body = [slot(white), LOGO, title("Het menselijk lichaam", sub, white), grid]
    body.append(progress(white, part, name, 352))
    if side:
        body.append(side_card(white, *side, top=500))
    return section(n, f"Het lichaam {part} · {name}", notes, "\n".join(body), white)


OBJ = [("obj1", 'Entender y usar <strong style="font-weight:800;color:#fff;">palabras básicas para el cuerpo humano</strong>'),
       ("obj2", 'Entender y expresar <strong style="font-weight:800;color:#fff;">molestias físicas comunes</strong>'),
       ("obj3", 'Entender <strong style="font-weight:800;color:#fff;">frases simples sobre la salud</strong>')]


def objectives_slide(n, label, h1, sub, img, notes):
    items = "".join(
        f'<div data-hl="{k}" style="display:flex;align-items:center;gap:22px;background:linear-gradient(180deg,#203FAF,#202DA6);'
        f'border:1.5px solid rgba(154,216,255,0.40);border-radius:20px;padding:50px 38px;">{CHECK}'
        f'<span style="font-size:34px;font-weight:500;color:#EAF2FF;">{t}</span></div>' for k, t in OBJ)
    body = "\n".join([
        slot(False),
        f'<div style="position:absolute;left:64px;top:352px;width:412px;height:290px;background:#fff;border-radius:20px;overflow:hidden;">'
        f'<img src="assets/m7l1_{img}.jpg" alt="" style="width:100%;height:100%;object-fit:cover;display:block;"></div>',
        LOGO,
        f'<div style="position:absolute;left:564px;top:200px;width:1296px;">'
        f'<h1 style="margin:0;font-size:80px;font-weight:800;letter-spacing:-1.5px;line-height:1.0;">{h1}</h1>'
        f'<div style="margin-top:14px;font-size:32px;font-weight:500;color:#9AD8FF;">{sub}</div>'
        f'<div style="display:flex;flex-direction:column;gap:22px;margin-top:52px;">{items}</div></div>'])
    return section(n, label, notes, body)


COVER = section(1, "Portada", "Bienvenida de Margreet: módulo 7, la salud. Hoy, el cuerpo humano y las molestias físicas.", "\n".join([
    '<div style="position:absolute;right:-120px;bottom:-180px;width:560px;height:560px;border-radius:50%;background:rgba(255,255,255,0.04);"></div>',
    '<div style="position:absolute;left:0;top:0;width:632px;height:1080px;background:#fff;"></div>',
    '<div style="position:absolute;left:632px;top:0;width:4px;height:1080px;background:#9AD8FF;"></div>',
    '<div style="position:absolute;left:0;bottom:74px;width:632px;text-align:center;font-size:30px;font-weight:800;color:#120081;">Holandés Nawar</div>',
    LOGO_BIG,
    '<div style="position:absolute;left:732px;top:270px;width:1120px;">'
    '<div style="font-style:italic;font-size:30px;font-weight:700;letter-spacing:6px;color:#9AD8FF;">MODULE 7 · GEZONDHEID</div>'
    '<h1 style="margin:18px 0 0;font-size:100px;font-weight:900;letter-spacing:-3px;line-height:0.94;">HET LICHAAM<br>&amp; KLACHTEN</h1>'
    '<div style="margin-top:24px;font-size:44px;font-weight:600;color:#EAF2FF;">Lección 1 → El cuerpo y las molestias</div>'
    '<div style="margin-top:16px;font-size:30px;font-weight:500;color:#9AD8FF;line-height:1.35;">Las partes del cuerpo más importantes y cómo decir qué te pasa.</div>'
    '<div style="display:flex;align-items:center;gap:18px;margin-top:48px;"><span style="font-size:44px;">👨🏻‍💻</span>'
    '<span style="font-size:24px;font-weight:700;letter-spacing:2px;color:#fff;line-height:1.4;">SILENCIA EL MÓVIL, CIERRA PESTAÑAS<br>Y TOMA APUNTES</span></div></div>']))

HOOFD = [("hoofd", "het", "hoofd", "", "la cabeza", "hoofd"),
         ("oog", "het", "oog", "de ogen", "el ojo · los ojos", "oog"),
         ("oor", "het", "oor", "de oren", "la oreja, el oído · las orejas, los oídos", "oor"),
         ("neus", "de", "neus", "", "la nariz", "neus"),
         ("mond", "de", "mond", "", "la boca", "mond"),
         ("lip", "de", "lip", "de lippen", "el labio · los labios", "lip"),
         ("tand", "de", "tand", "de tanden", "el diente · los dientes", "tand"),
         ("kies", "de", "kies", "de kiezen", "la muela · las muelas", "kies")]
ROMP = [("nek", "de", "nek", "", "el cuello", "nek"),
        ("schouder", "de", "schouder", "de schouders", "el hombro · los hombros", "schouder"),
        ("rug", "de", "rug", "", "la espalda", "rug"),
        ("keel", "de", "keel", "", "la garganta", "keel"),
        ("borst", "de", "borst", "", "el pecho", "borst"),
        ("buik", "de", "buik", "", "la barriga", "buik")]
ARM = [("arm", "de", "arm", "de armen", "el brazo · los brazos", "arm"),
       ("hand", "de", "hand", "de handen", "la mano · las manos", "hand"),
       ("vinger", "de", "vinger", "de vingers", "el dedo · los dedos", "vinger"),
       ("pols", "de", "pols", "de polsen", "la muñeca · las muñecas", "pols"),
       ("elleboog", "de", "elleboog", "de ellebogen", "el codo · los codos", "elleboog")]
BEEN = [("bil", "de", "bil", "de billen", "la nalga · las nalgas", "bil"),
        ("been", "het", "been", "de benen", "la pierna · las piernas", "been"),
        ("knie", "de", "knie", "de knieën", "la rodilla · las rodillas", "knie"),
        ("enkel", "de", "enkel", "de enkels", "el tobillo · los tobillos", "enkel"),
        ("voet", "de", "voet", "de voeten", "el pie · los pies", "voet"),
        ("teen", "de", "teen", "de tenen", "el dedo del pie · los dedos del pie", "teen")]
BINNEN = [("huid", "de", "huid", "", "la piel", "huid"),
          ("bloed", "het", "bloed", "", "la sangre", "bloed"),
          ("hart", "het", "hart", "", "el corazón", "hart"),
          ("spier", "de", "spier", "de spieren", "el músculo · los músculos", "spier"),
          ("long", "de", "long", "de longen", "el pulmón · los pulmones", "long"),
          ("maag", "de", "maag", "", "el estómago", "maag"),
          ("darm", "de", "darm", "de darmen", "el intestino · los intestinos", "darm"),
          ("bot", "het", "bot", "de botten", "el hueso · los huesos", "bot")]

KLACHTEN = [("ziek", "Ziek zijn", "Ik ben ziek.", "Estar enfermo/a"),
            ("verkouden", "Verkouden zijn", "Ik ben verkouden.", "Estar resfriado/a"),
            ("moe", "Moe zijn", "Ik ben moe.", "Estar cansado/a"),
            ("misselijk", "Misselijk zijn", "Ik ben misselijk.", "Estar mareado/a"),
            ("koorts", "Koorts hebben", "Ik heb koorts.", "Tener fiebre"),
            ("jeuk", "Jeuk hebben", "Ik heb jeuk.", "Tener una picazón"),
            ("pijn", "Pijn hebben (aan/in …)", "Ik heb pijn (aan/in …).", "Tener dolor (de/en …)"),
            ("hoesten", "Hoesten", "Ik hoest / moet hoesten.", "Toser"),
            ("niezen", "Niezen", "Ik nies / moet niezen.", "Estornudar"),
            ("overgeven", "Overgeven", "Ik geef over / moet overgeven.", "Vomitar")]


def klachten_slide(n):
    rows = "".join(
        f'<div data-hl="{k}" style="display:grid;grid-template-columns:400px 1fr 290px;align-items:center;gap:20px;'
        f'background:linear-gradient(180deg,#203FAF,#202DA6);border:1.5px solid rgba(154,216,255,0.40);border-radius:16px;padding:0 28px;">'
        f'<span style="font-size:30px;font-weight:800;color:#fff;">{inf}</span>'
        f'<span style="font-size:30px;font-weight:600;color:#9AD8FF;">{ik}</span>'
        f'<span style="font-size:26px;font-weight:600;color:#EAF2FF;">{es}</span></div>' for k, inf, ik, es in KLACHTEN)
    body = "\n".join([
        slot(False), LOGO,
        title("Veel voorkomende klachten", "molestias físicas comunes · el verbo, la forma con <strong style=\"color:#fff;\">ik</strong> y el español", False),
        f'<div style="position:absolute;left:564px;top:262px;width:1296px;height:760px;display:grid;grid-template-rows:repeat(10,1fr);gap:10px;">{rows}</div>',
        '<div style="position:absolute;left:64px;top:352px;width:412px;height:300px;background:#fff;border-radius:20px;overflow:hidden;">'
        '<img src="assets/m7l1_klachten.jpg" alt="" style="width:100%;height:100%;object-fit:cover;display:block;"></div>',
        side_card(False, "👀 FÍJATE · MOET",
                  'Con <strong>hoesten, niezen</strong> y <strong>overgeven</strong> se usa más <strong>moet</strong>: es algo involuntario.'
                  '<br><span style="font-weight:800;color:#120081;">Ik moet hoesten.</span>', top=676)])
    return section(n, "Veel voorkomende klachten", "Margreet lee solo la forma con ik, dos veces, y luego el español. Pijn hebben aan/in se verá en la próxima clase. Explica la variante con moet para toser, estornudar y vomitar.", body)


CLOSING = section(10, "Cierre", "Despedida: goed gedaan, repasa con los ejercicios. Doei, tot ziens.", "\n".join([
    '<div style="position:absolute;right:-120px;bottom:-180px;width:560px;height:560px;border-radius:50%;background:rgba(255,255,255,0.04);"></div>',
    LOGO_BIG,
    '<div style="position:absolute;left:560px;top:320px;width:1240px;">'
    '<h1 style="margin:0;font-size:118px;font-weight:900;letter-spacing:-3px;line-height:0.95;"><span style="font-size:84px;">👋</span> Tot ziens!</h1>'
    '<div style="margin-top:20px;font-size:48px;font-weight:700;color:#9AD8FF;">¡Hasta la próxima clase!</div>'
    '<div style="margin-top:36px;font-size:36px;font-weight:500;color:#EAF2FF;max-width:1040px;line-height:1.35;">'
    'Ya sabes nombrar las partes del cuerpo y decir qué te pasa: <strong style="color:#fff;">Ik ben ziek. Ik heb koorts.</strong></div>'
    '<div style="display:inline-flex;align-items:center;gap:16px;margin-top:46px;background:#9AD8FF;border-radius:999px;padding:16px 30px;">'
    '<span style="font-size:26px;font-weight:800;letter-spacing:2px;color:#120081;">HUISWERK · REPASA TODO CON LOS EJERCICIOS</span></div></div>']))

SLIDES = [
    COVER,
    objectives_slide(2, "Wat ga je leren", "Wat ga je leren?", "¿Qué vas a aprender?", "objetivos",
                     "Los tres objetivos: el cuerpo humano, las molestias físicas y frases simples sobre la salud."),
    vocab_slide(3, False, 1, "La cabeza y la cara", "el cuerpo humano · la cabeza y la cara", HOOFD, 4,
                "Margreet lee cada palabra dos veces, el alumno repite, y luego da la traducción. Con las partes que tenemos dos o más, también el plural.",
                side=("👂 LET OP", "Escucha cada palabra <strong>dos veces</strong> y repítela imitando la pronunciación.")),
    vocab_slide(4, True, 2, "El torso", "el cuerpo humano · el torso", ROMP, 3, "Las partes del torso."),
    vocab_slide(5, True, 3, "El brazo", "el cuerpo humano · el brazo", ARM, 3, "Las partes del brazo, con plural."),
    vocab_slide(6, False, 4, "La pierna", "el cuerpo humano · la pierna", BEEN, 3, "Las partes de la pierna, con plural."),
    vocab_slide(7, False, 5, "Otras partes y órganos", "el cuerpo humano · otras partes y los órganos internos", BINNEN, 4,
                "Las demás partes importantes del cuerpo y los órganos internos."),
    klachten_slide(8),
    objectives_slide(9, "Wat heb je geleerd", "Wat heb je geleerd?", "¿Qué has aprendido?", "resumen",
                     "Resumen: los tres objetivos del principio. Goed gedaan!"),
    CLOSING,
]

HEAD = """<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<title>Modulo 7 - Leccion 1 - Het lichaam en klachten</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>*{box-sizing:border-box} body{margin:0;background:#0b0b1a;} section{display:block;width:1920px;height:1080px;margin:0 auto 40px;}</style>
</head>
<body>
"""

if __name__ == "__main__":
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(HEAD + "\n".join(SLIDES) + "\n</body>\n</html>\n")
    print(OUT)
