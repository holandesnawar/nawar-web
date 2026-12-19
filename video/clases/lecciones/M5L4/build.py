#!/usr/bin/env python3
"""M5 L4 «Bijvoeglijke naamwoorden» — the teacher's 11 slides (uploads/M5 Les 4.pdf) in the Nawar brand look.
   python3 lecciones/M5L4/build.py
Teacher content kept as is (order, examples, both exercises with their answers); the 22 opposites go on three slides.
Fixed teacher slips (to confirm with Rida):
  «het modern winkelcentrum» → «het moderne»; «sympatiek» → «sympathiek»; «bioskoop» → «bioscoop»; «suéde» → «suède»;
  «idat» → «dat»; cover «bijvoeglijke voornaamwoorden» → «Bijvoeglijke naamwoorden»;
  word bank of exercise 1: «bijzondere» → «mooie» (the answers use mooie);
  Spanish: «interesante – irrelevante» → «interesante – poco interesante», «justo – injusto» → «correcto – incorrecto»,
  vriendelijk «amable – desagradable» → «amable – poco amable», dik «gordo – flaco» → «gordo, grueso – delgado»,
  «el peso pesado» → «la pesa pesada»;
  the template line «Oraciones con ‘om...te’ = para» left on every teacher slide is dropped.
Objective 4 (el participio como adjetivo) is on the teacher's objectives slide but no slide teaches it: kept on the
objectives, left out of the «Wat heb je geleerd?» recap."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from nawar_deck import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Modulo 5 - Leccion 4 - Bijvoeglijke naamwoorden.html")
NB = lambda t: f'<span style="white-space:nowrap;">{t}</span>'      # keep «-en», «is / zijn» together

OBJ = [("obj1", f'Saber {strong("qué son y cómo se usan los adjetivos")} en neerlandés'),
       ("obj2", f'Saber cuándo el adjetivo {strong("añade una " + NB("-e") + " final")} y cuándo no'),
       ("obj3", f'Saber cuándo el adjetivo usa la {strong("terminación " + NB("-en"))}'),
       ("obj4", f'{strong("El participio como adjetivo")} (gegeten, gekocht)'),
       ("obj5", f'Formar {strong("frases cortas sobre hobbies y tiempo libre")} con adjetivos')]

S = []
S.append(cover("MODULE 5 · HOBBY'S &amp; VRIJE TIJD", "Bijvoeglijke naamwoorden", "Lección 4 → Los adjetivos",
               "Bienvenida. Lección 4 del módulo 5: los adjetivos."))
S.append(objectives(2, "Los objetivos", "Los objetivos", "Lesdoelen · después de esta clase", OBJ, "Los objetivos de la clase.",
                    side=("🎯 EL RETO · HET DOEL", "Describir tus hobbies con adjetivos: een leuke film, een groot museum.")))

# 3 — what is an adjective (blue)
S.append(section(3, "Wat is een bijvoeglijk naamwoord", "Qué es un adjetivo: dice algo sobre un sustantivo; indica una característica o una situación.", "\n".join([
    slot(False), LOGO, title("Bijvoeglijk naamwoord (adjectief)", "¿Qué es un adjetivo?", False),
    side_card(False, "💡 DE BEGRIPPEN", "bijvoeglijk naamwoord<br>= adjetivo<br>zelfstandig naamwoord<br>= sustantivo"),
    rows(False, [("def1", f'{emo("💬", 40, gap=16)}Een bijvoeglijk naamwoord {kw("zegt iets over")} een zelfstandig naamwoord.', "Un adjetivo dice algo sobre un nombre."),
                 ("def2", f'{emo("🎨", 40, gap=16)}Het geeft een {kw("eigenschap of toestand")} aan van een zelfstandig naamwoord.', "Indica una característica o situación de un sustantivo.")],
         es_right=False, row_h=200, gap=24, fs=38, pad="32px 44px"),
])))

# 4 — examples (white)
EX = [("ej1", "✏️", f'een {kw("moeilijke")} oefening → de oefening is {kw("moeilijk")}', "un ejercicio difícil → el ejercicio es difícil"),
      ("ej2", "🏛️", f'een {kw("groot")} museum → het museum is {kw("groot")}', "un museo grande → el museo es grande"),
      ("ej3", "🎬", f'de {kw("leuke")} film → de films zijn {kw("leuk")}', "la película divertida → las películas son divertidas"),
      ("ej4", "🥇", f'de {kw("gouden")} medaille → de medaille is van {kw("goud")}', "la medalla de oro → la medalla es de oro"),
      ("ej5", "🌳", f'het {kw("groene")} park → het park is {kw("groen")}', "el parque verde → el parque es verde")]
S.append(section(4, "Enkele voorbeelden", "Cinco ejemplos: el adjetivo delante del sustantivo y después de is / zijn.", "\n".join([
    slot(True), LOGO, title("Enkele voorbeelden", "Algunos ejemplos", True),
    side_card(True, "👀 FÍJATE", f'El adjetivo va delante del nombre o después de {NB("is / zijn")}.'),
    rows(True, [(k, emo(e, 40, gap=16) + nl, es) for k, e, nl, es in EX], es_right=False, row_h=134, gap=14, fs=36, fs_es=26, pad="16px 34px"),
]), white=True))

# 5/6 — exercise 1 (blue question, white answers, as in the reference lessons)
BANK = ["houten", "moeilijke", "mooie", "interessante", "groene", "nieuwe", "zware", "leuke"]
Q1 = [("het", "gewicht"), ("de", "vraag"), ("de", "tekening"), ("de", "oefening"),
      ("de", "activiteit"), ("de", "tuin"), ("het", "huis"), ("het", "project")]
A1 = ["zware", "interessante", "mooie", "moeilijke", "leuke", "groene", "houten", "nieuwe"]
ES1 = ["la pesa pesada", "la pregunta interesante", "el dibujo bonito", "el ejercicio difícil", "la actividad divertida",
       "el jardín verde", "la casa de madera", "el proyecto nuevo"]
DOTS = '<span style="opacity:.55;font-weight:500;">…</span>'
LABEL = lambda t, white=False: (f'<div style="position:absolute;left:{X0}px;top:{TOP}px;font-size:22px;font-weight:700;letter-spacing:3px;'
                                f'color:{"#025DC7" if white else "#9AD8FF"};">{t}</div>')
S.append(section(5, "Oefening 1", "Ejercicio: elige el adjetivo que mejor encaja con cada sustantivo. Pausa el vídeo.", "\n".join([
    slot(False), LOGO, title(emo("✍️", 64, gap=20, valign=-0.12) + "Oefening 1", "Elige el adjetivo correcto", False, kind="pause"),
    nu_jij(False, "Pausa el vídeo y escribe las 8 combinaciones. Cada palabra, una vez."),
    LABEL("SCHRIJF HET BIJVOEGLIJK NAAMWOORD DAT HET BESTE PAST"),
    chips(False, BANK, top=TOP + 44),
    grid(False, [(f"q{i + 1}", f'{num(i + 1, False)}{art} {DOTS} {n}', None) for i, (art, n) in enumerate(Q1)], 2, top=TOP + 132, row_h=96),
])))
S.append(section(6, "Nakijken 1", "Corrección del ejercicio 1.", "\n".join([
    slot(True), LOGO, title("Oefening 1", None, True, kind="answers"),
    side_card(True, "👀 ¡OJO!", f'Con de o het delante, el adjetivo termina en {NB("-e")}. Solo houten termina en {NB("-en")} (de madera).', dark=True),
    grid(True, [(f"a{i + 1}", f'{num(i + 1, True)}{art} {ans(A1[i])} {n}', ES1[i]) for i, (art, n) in enumerate(Q1)], 2, row_h=150),
]), white=True))

# 7 — rule A (blue)
RA = [("ra1", "✏️", f'de {kw("moeilijke")} oefening → een {kw("moeilijke")} oefening', "un ejercicio difícil"),
      ("ra2", "🎬", f'de {kw("leuke")} film → een {kw("leuke")} film', "una película divertida"),
      ("ra3", "🏛️", f'het {kw("grote")} museum → een {mark("groot")} museum', "un museo grande"),
      ("ra4", "🌳", f'het {kw("groene")} park → een {mark("groen")} park', "un parque verde"),
      ("ra5", "🐶", f'het {kw("lieve")} huisdier → een {mark("lief")} huisdier', "una mascota cariñosa")]
S.append(section(7, "Regel A", "Regla A: con un het-woord y een delante, el adjetivo no lleva -e.", "\n".join([
    slot(False), LOGO, title("A · Het adjectief eindigt NIET op -e als…", "A · El adjetivo NO termina en -e cuando…", False),
    side_card(False, "⚠️ LET OP", f'het-woord + een → sin {NB("-e")}<br>een groot museum<br>een groen park'),
    rule_card(False, f'… het zelfstandig naamwoord een {mark("het-woord", color="#025DC7")} is en er {mark("een", color="#025DC7")} voor staat. Kijk goed naar de voorbeelden.',
              "… el sustantivo es una palabra con het y lleva een delante. Mira bien los ejemplos."),
    rows(False, [(k, emo(e, 36, gap=16) + nl, es) for k, e, nl, es in RA], top=TOP + 218, gap=10, fs=34, fs_es=26, row_h=88),
])))

# 8 — rule B (blue)
RB = [("rb1", "🥇", f'een medaille van goud → een {mark("gouden")} medaille', "una medalla de oro"),
      ("rb2", "🪵", f'een tafel van hout → een {mark("houten")} tafel', "una mesa de madera"),
      ("rb3", "🧱", f'een muur van steen → een {mark("stenen")} muur', "un muro de piedra"),
      ("rb4", "⚽", f'een bal van leer → een {mark("leren")} bal', "un balón de cuero")]
S.append(section(8, "Regel B", "Regla B: si el adjetivo indica un material, termina en -en. Excepción: los materiales nuevos (plastic, suède, aluminium, nylon).", "\n".join([
    slot(False), LOGO, title("B · Het adjectief eindigt op -en als…", "B · El adjetivo termina en -en cuando…", False),
    side_card(False, "⚠️ UITZONDERING", f'Nieuwe materialen: sin {NB("-en")}.<br>een plastic tas<br>een suède tas<br>een aluminium buis<br>een nylon tent'),
    rule_card(False, f'… een bijvoeglijk naamwoord {mark("een stof", color="#025DC7")} aangeeft (dus waar iets van gemaakt is): dan komt er {NB("-en")} achter.',
              f'… el adjetivo indica un material (de qué está hecho algo): entonces se añade {NB("-en")}.'),
    rows(False, [(k, emo(e, 36, gap=16) + nl, es) for k, e, nl, es in RB], top=TOP + 218, gap=10, fs=34, fs_es=26, row_h=88),
])))

# 9/10 — exercise 2
Q2 = ["Gisteren heb ik voor mijn {} (lief) hond een {} (mooi), {} (leer) halsband gekocht.",
      "De {} (nieuw) bioscoop heeft een {} (fijn) café waar je ook kan eten.",
      "De {} (groot) sportschool is dichtbij het {} (modern) winkelcentrum.",
      "Fietsen is een {} (leuk) hobby en schaatsen op ijs is een {} (bijzonder) ervaring."]
A2 = [["lieve", "mooie", "leren"], ["nieuwe", "fijn"], ["grote", "moderne"], ["leuke", "bijzondere"]]
ES2 = ["Ayer le compré a mi querido perro un collar de cuero bonito.",
       "El cine nuevo tiene una cafetería agradable donde también puedes comer.",
       "El gimnasio grande está cerca del centro comercial moderno.",
       "Montar en bici es un hobby divertido y patinar sobre hielo es una experiencia especial."]
hint = lambda q: re.sub(r"\(([^)]*)\)", r'<span style="font-weight:500;">(\1)</span>', q)
S.append(section(9, "Oefening 2", "Ejercicio: escribe el adjetivo en la forma correcta. Pausa el vídeo.", "\n".join([
    slot(False), LOGO, title(emo("✍️", 64, gap=20, valign=-0.12) + "Vul de juiste vorm in", "Completa con la forma correcta", False, kind="pause"),
    nu_jij(False, f'Pausa el vídeo y completa las cuatro frases: ¿con {NB("-e")}, sin {NB("-e")} o con {NB("-en")}?'),
    rows(False, [(f"q{i + 1}", num(i + 1, False) + hint(q).format(*([DOTS] * q.count("{}"))), None) for i, q in enumerate(Q2)],
         es_right=False, row_h=118, gap=16, fs=31, pad="18px 30px"),
])))
S.append(section(10, "Nakijken 2", "Corrección del ejercicio 2.", "\n".join([
    slot(True), LOGO, title("Vul de juiste vorm in", None, True, kind="answers"),
    side_card(True, "👀 ¡OJO!", "een fijn café → het-woord + een: sin -e.<br>het moderne winkelcentrum → con het, sí lleva -e.", dark=True),
    rows(True, [(f"a{i + 1}", num(i + 1, True) + re.sub(r" ?\([^)]*\)", "", q).format(*[ans(w) for w in A2[i]]), ES2[i])
                for i, q in enumerate(Q2)], es_right=False, row_h=150, gap=16, fs=31, fs_es=24, pad="18px 30px"),
]), white=True))

# 11–13 — opposites (blue), 8/7/7 with an emoji each
OPP = [("🌸", "mooi", "lelijk", "bonito – feo"), ("😄", "leuk", "saai", "divertido – aburrido"),
       ("🤔", "interessant", "oninteressant", "interesante – poco interesante"), ("😊", "sympathiek", "onsympathiek", "simpático – antipático"),
       ("☀️", "warm", "koud", "caliente – frío"), ("🌅", "vroeg", "laat", "temprano – tarde"), ("👍", "positief", "negatief", "positivo – negativo"),
       ("💪", "sterk", "zwak", "fuerte – débil"),
       ("📚", "dik", "dun", "gordo, grueso – delgado"), ("🪶", "licht", "zwaar", "ligero – pesado"), ("✨", "nieuw", "oud", "nuevo – viejo"),
       ("😌", "prettig", "onprettig", "agradable – desagradable"), ("🦒", "groot", "klein", "grande – pequeño"), ("🏔️", "hoog", "laag", "alto – bajo"),
       ("🪨", "hard", "zacht", "duro – suave"),
       ("🛣️", "breed", "smal", "ancho – estrecho"), ("🤝", "vriendelijk", "onvriendelijk", "amable – poco amable"),
       ("👌", "makkelijk", "moeilijk", "fácil – difícil"), ("🏙️", "druk", "rustig", "concurrido / ocupado – tranquilo"), ("🔋", "vol", "leeg", "lleno – vacío"),
       ("✅", "juist", "onjuist", "correcto – incorrecto"), ("😃", "blij", "verdrietig", "contento – triste")]
pair = lambda e, x, y: (emo(e, 36, gap=18) + f'<span style="display:inline-block;width:250px;">{x}</span>'
                        f'<span style="display:inline-block;width:70px;text-align:center;">↔</span>{y}')
CARDS = ["A veces el contrario se forma con on- delante:<br>interessant → oninteressant<br>sympathiek → onsympathiek",
         "Muchos contrarios son palabras distintas:<br>groot → klein<br>hard → zacht",
         "Más contrarios con on-:<br>prettig → onprettig<br>vriendelijk → onvriendelijk<br>juist → onjuist"]
for part, chunk in enumerate([OPP[:8], OPP[8:15], OPP[15:]], start=1):
    n = 10 + part
    S.append(section(n, f"Tegenovergestelden {part}", "Lista de contrarios: el profe lee cada pareja.", "\n".join([
        slot(False), LOGO, title("Lijst met tegenovergestelden", f"Los contrarios · {part} / 3", False),
        side_card(False, "👀 FÍJATE", CARDS[part - 1]),
        rows(False, [(x, pair(e, x, y), es) for e, x, y, es in chunk], gap=12, fs=34, fs_es=26, row_h=78, pad="0 32px"),
    ])))

S.append(objectives(14, "Wat heb je geleerd", "Wat heb je geleerd?", "¿Qué has aprendido?", [o for o in OBJ if o[0] != "obj4"],
                    "Resumen: los objetivos del principio.", side=("🗣️ ZEG HET ZO", "een leuke film<br>een groot museum<br>een houten tafel")))
S.append(closing(15, "Ya sabes cuándo el adjetivo lleva -e, cuándo no y cuándo termina en -en: een leuke hobby, een groot museum, een gouden medaille.",
                 ["NO OLVIDES HACER LOS EJERCICIOS DE LA LECCIÓN", "Y REPASA CON LAS FLASHCARDS"], "Despedida."))

if __name__ == "__main__":
    print(deck("Modulo 5 - Leccion 4 - Bijvoeglijke naamwoorden", S, OUT))
