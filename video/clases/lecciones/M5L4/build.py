#!/usr/bin/env python3
"""M5 L4 «Bijvoeglijke naamwoorden» — the teacher's 11 slides (uploads/M5 Les 4.pdf) in the Nawar M7 look.
   python3 lecciones/M5L4/build.py
Teacher content kept as is (order, examples, both exercises with their answers). Split: the 22 opposites go on two
slides. Fixed teacher slips (to confirm with Rida): «het modern winkelcentrum» → «het moderne»; «sympatiek» →
«sympathiek»; Spanish «interesante – irrelevante» → «interesante – poco interesante», «justo – injusto» →
«correcto – incorrecto»; word bank of exercise 1: «bijzondere» → «mooie» (the answers use mooie); the template line «Oraciones con ‘om...te’ = para» left on every teacher slide is dropped."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from nawar_deck import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Modulo 5 - Leccion 4 - Bijvoeglijke naamwoorden.html")


def a(t, white=False):
    """the adjective in a Dutch phrase: accent colour + 800"""
    return f'<span style="font-weight:800;color:{"#025DC7" if white else "#9AD8FF"};">{t}</span>'


def g(t, white=False):
    """a form with no -e (rule A): green"""
    return f'<span style="font-weight:800;color:{"#0FA84B" if white else "#5BE38F"};">{t}</span>'


ARROW = '<span style="opacity:.55;font-weight:500;"> → </span>'
OBJ = [("obj1", f'Saber {strong("qué son y cómo se usan los adjetivos")} en neerlandés'),
       ("obj2", f'Saber cuándo el adjetivo {strong("añade una -e final")} y cuándo no'),
       ("obj3", f'Saber cuándo el adjetivo usa la {strong("terminación -en")}'),
       ("obj4", f'{strong("El participio como adjetivo")} (gegeten, gekocht)'),
       ("obj5", f'Formar {strong("frases cortas sobre hobbies y tiempo libre")} con adjetivos')]

S = []
S.append(cover("MODULE 5 · HOBBY'S &amp; VRIJE TIJD", "BIJVOEGLIJKE<br>NAAMWOORDEN", "Lección 4 → Los adjetivos",
               "Cuándo el adjetivo lleva -e, cuándo no y cuándo termina en -en.",
               "Bienvenida. Lección 4 del módulo 5: los adjetivos."))
S.append(objectives(2, "Wat ga je leren", "Wat ga je leren?", "Lesdoelen · los objetivos de la clase", OBJ,
                    "Los cinco objetivos de la clase."))

# 3 — what is an adjective (blue)
S.append(section(3, "Wat is een bijvoeglijk naamwoord", "Qué es un adjetivo: dice algo sobre un sustantivo, una característica o una situación.", "\n".join([
    slot(False), LOGO, title("Bijvoeglijk naamwoord (adjectief)", "¿qué es un adjetivo?", False),
    section_block(False, "DE UITLEG", "¿Qué es?"),
    side_card(False, "👀 FÍJATE", f'<strong>bijvoeglijk naamwoord</strong> = adjetivo<br><strong>zelfstandig naamwoord</strong> = sustantivo', top=470),
    rows(False, [
        ("def1", [f'Een bijvoeglijk naamwoord {a("zegt iets over")} een zelfstandig naamwoord.<div style="margin-top:10px;font-size:26px;font-weight:500;color:#EAF2FF;">Un adjetivo dice algo sobre un nombre.</div>']),
        ("def2", [f'Het geeft een {a("eigenschap of toestand")} aan van een zelfstandig naamwoord.<div style="margin-top:10px;font-size:26px;font-weight:500;color:#EAF2FF;">Indica una característica o situación de un sustantivo.</div>']),
    ], cols="1fr", fs=40, row_max=320, gap=22, pad="0 40px"),
])))

# 4 — examples (blue)
EX = [("ej1", f'een {a("moeilijke")} oefening{ARROW}de oefening is {a("moeilijk")}', "un ejercicio difícil → el ejercicio es difícil"),
      ("ej2", f'een {a("groot")} museum{ARROW}het museum is {a("groot")}', "un museo grande → el museo es grande"),
      ("ej3", f'de {a("leuke")} film{ARROW}de films zijn {a("leuk")}', "la película divertida → las películas son divertidas"),
      ("ej4", f'de {a("gouden")} medaille{ARROW}de medaille is van {a("goud")}', "la medalla de oro → la medalla es de oro"),
      ("ej5", f'het {a("groene")} park{ARROW}het park is {a("groen")}', "el parque verde → el parque es verde")]
S.append(section(4, "Enkele voorbeelden", "Cinco ejemplos: el adjetivo delante del sustantivo y después de is / zijn.", "\n".join([
    slot(False), LOGO, title("Enkele voorbeelden", "algunos ejemplos · el adjetivo antes y después del sustantivo", False),
    section_block(False, "DE UITLEG", "Voorbeelden"),
    side_card(False, "👀 FÍJATE", "El adjetivo puede ir <strong>delante del nombre</strong> o <strong>después de is / zijn</strong>.", top=470),
    rows(False, [(k, [f'{nl}<div style="margin-top:6px;font-size:25px;font-weight:500;color:#EAF2FF;">{es}</div>']) for k, nl, es in EX],
         cols="1fr", fs=34, row_max=136, pad="0 32px"),
])))

# 5/6 — exercise 1 (white pair)
BANK = ["houten", "moeilijke", "mooie", "interessante", "groene", "nieuwe", "zware", "leuke"]
Q1 = [("q1", "het", "gewicht"), ("q2", "de", "vraag"), ("q3", "de", "tekening"), ("q4", "de", "oefening"),
      ("q5", "de", "activiteit"), ("q6", "de", "tuin"), ("q7", "het", "huis"), ("q8", "het", "project")]
A1 = ["zware", "interessante", "mooie", "moeilijke", "leuke", "groene", "houten", "nieuwe"]
ES1 = ["el peso pesado", "la pregunta interesante", "el dibujo bonito", "el ejercicio difícil", "la actividad divertida",
       "el jardín verde", "la casa de madera", "el proyecto nuevo"]
bank = ('<div style="position:absolute;left:564px;top:284px;width:1296px;display:flex;flex-wrap:nowrap;gap:10px;">' + "".join(
    f'<span style="display:inline-flex;align-items:center;background:#EAF2FF;border:2px solid #CBD7F2;color:#025DC7;font-size:26px;'
    f'font-weight:700;border-radius:999px;padding:6px 18px;">{w}</span>' for w in BANK) + "</div>")
num = lambda i: f'<span style="color:#025DC7;font-weight:800;">{i}</span>&nbsp;&nbsp;'
dots = '<span style="color:#025DC7;font-weight:700;letter-spacing:2px;"> … </span>'
S.append(section(5, "Oefening 1", "Ejercicio: elige el adjetivo que mejor encaja con cada sustantivo. Pausa el vídeo.", "\n".join([
    slot(True), LOGO, title("Oefening 1", "Schrijf het bijvoeglijk naamwoord dat het beste past.", True, pill_kind="pause"),
    section_block(True, "OEFENING 1", "Kies het woord"),
    side_card(True, "🫵🏼 Nu jij!", "Pausa el vídeo y escribe el adjetivo que mejor encaja. Cada palabra, una vez.", top=470),
    bank,
    grid_cards(True, [(k, f'{num(i + 1)}{art}{dots}{n}', None) for i, (k, art, n) in enumerate(Q1)], 2, top=376, row_max=120, fs=34),
]), white=True))
S.append(section(6, "Nakijken 1", "Corrección del ejercicio 1.", "\n".join([
    slot(True), LOGO, title("De juiste antwoorden", "las respuestas correctas · oefening 1", True, pill_kind="check"),
    section_block(True, "NAKIJKEN", "Oefening 1"),
    side_card(True, "👀 FÍJATE", "Con <strong>de</strong> o <strong>het</strong> delante, el adjetivo termina en <strong>-e</strong>. Solo <strong>houten</strong> termina en <strong>-en</strong> (de madera).", top=470),
    grid_cards(True, [(f"a{i + 1}", f'{num(i + 1)}{art} {a(A1[i], True)} {n}', ES1[i]) for i, (k, art, n) in enumerate(Q1)], 2, top=262, row_max=170, fs=34),
]), white=True))

# 7 — rule A (blue)
RA = [("ra1", f'de {a("moeilijke")} oefening{ARROW}een {a("moeilijke")} oefening', "un ejercicio difícil"),
      ("ra2", f'de {a("leuke")} film{ARROW}een {a("leuke")} film', "una película divertida"),
      ("ra3", f'<u>het</u> {a("grote")} museum{ARROW}een {g("groot")} museum', "un museo grande"),
      ("ra4", f'<u>het</u> {a("groene")} park{ARROW}een {g("groen")} park', "un parque verde"),
      ("ra5", f'<u>het</u> {a("lieve")} huisdier{ARROW}een {g("lief")} huisdier', "una mascota cariñosa")]
S.append(section(7, "Regel A", "Regla A: con un het-woord y een delante, el adjetivo no lleva -e.", "\n".join([
    slot(False), LOGO, title("A · Het adjectief eindigt NIET op -e als…", "A · el adjetivo NO termina en -e cuando…", False),
    section_block(False, "DE REGELS · A", "Zonder -e"),
    side_card(False, "⚠️ LET OP", "<strong>het-woord + een</strong> → sin -e<br>een groot museum<br>een groen park", top=470),
    rule_card(False, "… het zelfstandig naamwoord een <u>het-woord</u> is en er <u>‘een’</u> voor staat. Kijk goed naar de voorbeelden.",
              "… el sustantivo es una palabra con <strong>het</strong> y lleva <strong>een</strong> delante. Mira bien los ejemplos."),
    rows(False, [(k, [nl, es]) for k, nl, es in RA], top=456, cols="1fr 330px", fs=32, fs_es=25),
])))

# 8 — rule B (blue)
RB = [("rb1", f'een medaille van goud{ARROW}een {a("gouden")} medaille', "una medalla de oro"),
      ("rb2", f'een tafel van hout{ARROW}een {a("houten")} tafel', "una mesa de madera"),
      ("rb3", f'een muur van steen{ARROW}een {a("stenen")} muur', "un muro de piedra"),
      ("rb4", f'een bal van leer{ARROW}een {a("leren")} bal', "un balón de cuero")]
S.append(section(8, "Regel B", "Regla B: si el adjetivo indica un material, termina en -en. Excepción: los materiales nuevos.", "\n".join([
    slot(False), LOGO, title("B · Het adjectief eindigt op -en als…", "B · el adjetivo termina en -en cuando…", False),
    section_block(False, "DE REGELS · B", "Op -en"),
    side_card(False, "⚠️ UITZONDERING", "Nieuwe materialen zijn de uitzondering:<br><strong>een plastic tas · een suède tas · een aluminium buis · een nylon tent</strong>"
              '<div style="margin-top:6px;font-size:24px;">Los materiales nuevos no cambian.</div>', top=470),
    rule_card(False, "… een bijvoeglijk naamwoord <u>een stof</u> aangeeft (dus waar iets van gemaakt is): dan komt er <strong>-en</strong> achter.",
              "… el adjetivo indica un material (de qué está hecho algo): entonces se añade <strong>-en</strong>."),
    rows(False, [(k, [nl, es]) for k, nl, es in RB], top=456, cols="1fr 330px", fs=32, fs_es=25),
])))

# 9/10 — exercise 2 (white pair)
Q2 = ["Gisteren heb ik voor mijn {} (lief) hond een {} (mooi), {} (leer) halsband gekocht.",
      "De {} (nieuw) bioscoop heeft een {} (fijn) café waar je ook kan eten.",
      "De {} (groot) sportschool is dichtbij het {} (modern) winkelcentrum.",
      "Fietsen is een {} (leuk) hobby en schaatsen op ijs is een {} (bijzonder) ervaring."]
A2 = [["lieve", "mooie", "leren"], ["nieuwe", "fijn"], ["grote", "moderne"], ["leuke", "bijzondere"]]
ES2 = ["Ayer le compré a mi querido perro un collar de cuero bonito.",
       "El cine nuevo tiene una cafetería agradable donde también puedes comer.",
       "El gimnasio grande está cerca del centro comercial moderno.",
       "Montar en bici es un hobby divertido y patinar sobre hielo es una experiencia especial."]
blank = '<span style="color:#025DC7;font-weight:700;letter-spacing:2px;">……</span>'
S.append(section(9, "Oefening 2", "Ejercicio: escribe el adjetivo en la forma correcta. Pausa el vídeo.", "\n".join([
    slot(True), LOGO, title("Oefening 2", "Vul de juiste vorm in · completa con la forma correcta del adjetivo", True, pill_kind="pause"),
    section_block(True, "OEFENING 2", "Vul in"),
    side_card(True, "🫵🏼 Nu jij!", "Pausa el vídeo y completa las cuatro frases: ¿con -e, sin -e o con -en?", top=470),
    grid_cards(True, [(f"q{i + 1}", f'{num(i + 1)}' + q.format(*([blank] * q.count("{}"))).replace("(", '<span style="color:#025DC7;font-weight:500;">(').replace(")", ")</span>"), None)
                      for i, q in enumerate(Q2)], 1, row_max=170, fs=32),
]), white=True))
S.append(section(10, "Nakijken 2", "Corrección del ejercicio 2.", "\n".join([
    slot(True), LOGO, title("De juiste antwoorden", "las respuestas correctas · oefening 2", True, pill_kind="check"),
    section_block(True, "NAKIJKEN", "Oefening 2"),
    side_card(True, "👀 ¡OJO!", "<strong>een fijn café</strong> → het-woord + een: sin -e.<br><strong>het moderne winkelcentrum</strong> → con het, sí lleva -e.", top=470),
    grid_cards(True, [(f"a{i + 1}", f'{num(i + 1)}' + q.replace("(", '<span style="color:#7C8DB5;font-weight:500;font-size:26px;">(').replace(")", ")</span>").format(*[a(w, True) for w in A2[i]]), ES2[i])
                      for i, q in enumerate(Q2)], 1, row_max=180, fs=32),
]), white=True))

# 11/12 — opposites (blue)
OPP = [("mooi", "lelijk", "bonito – feo"), ("leuk", "saai", "divertido – aburrido"),
       ("interessant", "oninteressant", "interesante – poco interesante"), ("sympathiek", "onsympathiek", "simpático – antipático"),
       ("warm", "koud", "caliente – frío"), ("vroeg", "laat", "temprano – tarde"), ("positief", "negatief", "positivo – negativo"),
       ("sterk", "zwak", "fuerte – débil"), ("dik", "dun", "gordo – flaco"), ("licht", "zwaar", "ligero – pesado"),
       ("nieuw", "oud", "nuevo – viejo"),
       ("prettig", "onprettig", "agradable – desagradable"), ("groot", "klein", "grande – pequeño"), ("hoog", "laag", "alto – bajo"),
       ("hard", "zacht", "duro – suave"), ("breed", "smal", "ancho – estrecho"), ("vriendelijk", "onvriendelijk", "amable – desagradable"),
       ("makkelijk", "moeilijk", "fácil – difícil"), ("druk", "rustig", "concurrido / ocupado – tranquilo"), ("vol", "leeg", "lleno – vacío"),
       ("juist", "onjuist", "correcto – incorrecto"), ("blij", "verdrietig", "contento – triste")]
for part, (n, chunk) in enumerate([(11, OPP[:11]), (12, OPP[11:])], start=1):
    S.append(section(n, f"Tegenovergestelden {part}", "Lista de contrarios: Margreet lee cada pareja.", "\n".join([
        slot(False), LOGO, title("Lijst met tegenovergestelden", f"los contrarios · parte {part} de 2", False),
        section_block(False, "TEGENOVERGESTELDEN", "Contrarios", part, 2),
        side_card(False, "👀 FÍJATE", "A veces el contrario se forma con <strong>on-</strong> delante:<br>prettig → onprettig", top=470) if part == 1 else
        side_card(False, "👀 FÍJATE", "Más contrarios con <strong>on-</strong>:<br>vriendelijk → onvriendelijk<br>juist → onjuist", top=470),
        rows(False, [(x, [f'<span style="font-weight:700;">{x}</span>', '<span style="opacity:.6;">↔</span>', f'<span style="font-weight:700;">{y}</span>', es])
                     for x, y, es in chunk], gap=10, cols="300px 40px 300px 1fr", fs=32, fs_es=25, row_max=62),
    ])))

S.append(objectives(13, "Wat heb je geleerd", "Wat heb je geleerd?", "¿Qué has aprendido?", OBJ, "Resumen: los cinco objetivos del principio."))
S.append(closing(14, f'Ya sabes cuándo el adjetivo lleva -e, cuándo no y cuándo termina en -en: {strong("een leuke hobby, een groot museum, een gouden medaille.")}',
                 ["HUISWERK · HAZ LOS EJERCICIOS DE LA LECCIÓN", "Y REPASA CON LAS FLASHCARDS"], "Despedida."))

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(deck("Modulo 5 - Leccion 4 - Bijvoeglijke naamwoorden", S))
    print(OUT)
