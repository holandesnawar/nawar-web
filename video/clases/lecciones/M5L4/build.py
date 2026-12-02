#!/usr/bin/env python3
"""M5 L4 «Bijvoeglijke naamwoorden» — the teacher's 11 slides (uploads/M5 Les 4.pdf) in the Nawar brand look.
   python3 lecciones/M5L4/build.py
Teacher content kept as is (order, examples, both exercises with their answers); the 22 opposites go on two slides.
Fixed teacher slips (to confirm with Rida): «het modern winkelcentrum» → «het moderne»; «sympatiek» → «sympathiek»;
Spanish «interesante – irrelevante» → «interesante – poco interesante», «justo – injusto» → «correcto – incorrecto»;
word bank of exercise 1: «bijzondere» → «mooie» (the answers use mooie); the template line «Oraciones con ‘om...te’
= para» left on every teacher slide is dropped."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from nawar_deck import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Modulo 5 - Leccion 4 - Bijvoeglijke naamwoorden.html")
AR = '<span style="opacity:.6;font-weight:500;"> → </span>'

OBJ = [("obj1", f'Saber {strong("qué son y cómo se usan los adjetivos")} en neerlandés'),
       ("obj2", f'Saber cuándo el adjetivo {strong("añade una -e final")} y cuándo no'),
       ("obj3", f'Saber cuándo el adjetivo usa la {strong("terminación -en")}'),
       ("obj4", f'{strong("El participio como adjetivo")} (gegeten, gekocht)'),
       ("obj5", f'Formar {strong("frases cortas sobre hobbies y tiempo libre")} con adjetivos')]

S = []
S.append(cover("MODULE 5 · HOBBY'S &amp; VRIJE TIJD", "Bijvoeglijke naamwoorden", "Lección 4 → Los adjetivos",
               "Bienvenida. Lección 4 del módulo 5: los adjetivos."))
S.append(objectives(2, "Los objetivos", "Los objetivos", "Lesdoelen · después de esta clase", OBJ, "Los cinco objetivos de la clase.",
                    side=("🎯 EL RETO · HET DOEL", "Describir tus hobbies con adjetivos: een leuke film, een groot museum.")))

# 3 — what is an adjective (blue)
S.append(section(3, "Wat is een bijvoeglijk naamwoord", "Qué es un adjetivo: dice algo sobre un sustantivo, una característica o una situación.", "\n".join([
    slot(False), LOGO, title("Bijvoeglijk naamwoord (adjectief)", "¿Qué es un adjetivo?", False),
    side_card(False, "💡 DE BEGRIPPEN", "bijvoeglijk naamwoord = adjetivo<br>zelfstandig naamwoord = sustantivo"),
    rows(False, [("def1", f'Een bijvoeglijk naamwoord {kw("zegt iets over")} een zelfstandig naamwoord.', "Un adjetivo dice algo sobre un nombre."),
                 ("def2", f'Het geeft een {kw("eigenschap of toestand")} aan van een zelfstandig naamwoord.', "Indica una característica o situación de un sustantivo.")],
         es_right=False, row_h=180, gap=22, pad="28px 40px"),
])))

# 4 — examples (white)
EX = [("ej1", "🏋️", f'een {kw("moeilijke", True)} oefening{AR}de oefening is {kw("moeilijk", True)}', "un ejercicio difícil → el ejercicio es difícil"),
      ("ej2", "🏛️", f'een {kw("groot", True)} museum{AR}het museum is {kw("groot", True)}', "un museo grande → el museo es grande"),
      ("ej3", "🎬", f'de {kw("leuke", True)} film{AR}de films zijn {kw("leuk", True)}', "la película divertida → las películas son divertidas"),
      ("ej4", "🥇", f'de {kw("gouden", True)} medaille{AR}de medaille is van {kw("goud", True)}', "la medalla de oro → la medalla es de oro"),
      ("ej5", "🌳", f'het {kw("groene", True)} park{AR}het park is {kw("groen", True)}', "el parque verde → el parque es verde")]
S.append(section(4, "Enkele voorbeelden", "Cinco ejemplos: el adjetivo delante del sustantivo y después de is / zijn.", "\n".join([
    slot(True), LOGO, title("Enkele voorbeelden", "Algunos ejemplos", True),
    side_card(True, "👀 FÍJATE", "El adjetivo va <strong>delante del nombre</strong> o <strong>después de is / zijn</strong>."),
    rows(True, [(k, emo(e, 40, gap=16) + nl, es) for k, e, nl, es in EX], es_right=False, row_h=128, gap=14, fs=36, fs_es=26, pad="16px 34px"),
]), white=True))

# 5/6 — exercise 1 (blue question, white answers, as in the reference lessons)
BANK = ["houten", "moeilijke", "mooie", "interessante", "groene", "nieuwe", "zware", "leuke"]
Q1 = [("het", "gewicht"), ("de", "vraag"), ("de", "tekening"), ("de", "oefening"),
      ("de", "activiteit"), ("de", "tuin"), ("het", "huis"), ("het", "project")]
A1 = ["zware", "interessante", "mooie", "moeilijke", "leuke", "groene", "houten", "nieuwe"]
ES1 = ["el peso pesado", "la pregunta interesante", "el dibujo bonito", "el ejercicio difícil", "la actividad divertida",
       "el jardín verde", "la casa de madera", "el proyecto nuevo"]
DOTS = '<span style="opacity:.55;font-weight:500;">…</span>'
S.append(section(5, "Oefening 1", "Ejercicio: elige el adjetivo que mejor encaja con cada sustantivo. Pausa el vídeo.", "\n".join([
    slot(False), LOGO, title("Oefening 1", "Schrijf het bijvoeglijk naamwoord dat het beste past", False, kind="pause"),
    nu_jij(False, "Pausa el vídeo y escribe el adjetivo que mejor encaja. Cada palabra, una vez."),
    chips(False, BANK),
    grid(False, [(f"q{i + 1}", f'{num(i + 1, False)}{art} {DOTS} {n}', None) for i, (art, n) in enumerate(Q1)], 2, top=TOP + 96, row_h=92),
])))
S.append(section(6, "Nakijken 1", "Corrección del ejercicio 1.", "\n".join([
    slot(True), LOGO, title("Oefening 1", None, True, kind="answers"),
    side_card(True, "👀 ¡OJO!", "Con <strong>de</strong> o <strong>het</strong> delante, el adjetivo termina en -e. Solo <strong>houten</strong> termina en -en (de madera).", dark=True),
    grid(True, [(f"a{i + 1}", f'{num(i + 1, True)}{art} {ans(A1[i])} {n}', ES1[i]) for i, (art, n) in enumerate(Q1)], 2, row_h=128),
]), white=True))

# 7 — rule A (blue)
RA = [("ra1", f'de {kw("moeilijke")} oefening{AR}een {kw("moeilijke")} oefening', "un ejercicio difícil"),
      ("ra2", f'de {kw("leuke")} film{AR}een {kw("leuke")} film', "una película divertida"),
      ("ra3", f'het {kw("grote")} museum{AR}een {mark("groot")} museum', "un museo grande"),
      ("ra4", f'het {kw("groene")} park{AR}een {mark("groen")} park', "un parque verde"),
      ("ra5", f'het {kw("lieve")} huisdier{AR}een {mark("lief")} huisdier', "una mascota cariñosa")]
S.append(section(7, "Regel A", "Regla A: con un het-woord y een delante, el adjetivo no lleva -e.", "\n".join([
    slot(False), LOGO, title("A · Het adjectief eindigt NIET op -e als…", "A · El adjetivo NO termina en -e cuando…", False),
    side_card(False, "⚠️ LET OP", "<strong>het-woord + een</strong> → sin -e<br>een groot museum<br>een groen park"),
    rule_card(False, "… het zelfstandig naamwoord een <u>het-woord</u> is en er <u>een</u> voor staat. Kijk goed naar de voorbeelden.",
              "… el sustantivo es una palabra con het y lleva een delante. Mira bien los ejemplos."),
    rows(False, [(k, nl, es) for k, nl, es in RA], top=TOP + 214, gap=12, fs=34, fs_es=26, row_h=84),
])))

# 8 — rule B (blue)
RB = [("rb1", "🥇", f'een medaille van goud{AR}een {mark("gouden")} medaille', "una medalla de oro"),
      ("rb2", "🪵", f'een tafel van hout{AR}een {mark("houten")} tafel', "una mesa de madera"),
      ("rb3", "🧱", f'een muur van steen{AR}een {mark("stenen")} muur', "un muro de piedra"),
      ("rb4", "⚽", f'een bal van leer{AR}een {mark("leren")} bal', "un balón de cuero")]
S.append(section(8, "Regel B", "Regla B: si el adjetivo indica un material, termina en -en. Excepción: los materiales nuevos.", "\n".join([
    slot(False), LOGO, title("B · Het adjectief eindigt op -en als…", "B · El adjetivo termina en -en cuando…", False),
    side_card(False, "⚠️ UITZONDERING", "Nieuwe materialen zijn de uitzondering: een plastic tas, een suède tas, een aluminium buis, een nylon tent."
              '<div style="margin-top:8px;font-weight:500;">Los materiales nuevos no cambian.</div>'),
    rule_card(False, "… een bijvoeglijk naamwoord <u>een stof</u> aangeeft (dus waar iets van gemaakt is): dan komt er <strong>-en</strong> achter.",
              "… el adjetivo indica un material (de qué está hecho algo): entonces se añade -en."),
    rows(False, [(k, emo(e, 38, gap=16) + nl, es) for k, e, nl, es in RB], top=TOP + 214, gap=12, fs=34, fs_es=26, row_h=96),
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
BLANK = '<span style="opacity:.55;font-weight:500;">……</span>'
hint = lambda q: re.sub(r"\(([^)]*)\)", r'<span style="font-weight:500;opacity:.7;">(\1)</span>', q)
S.append(section(9, "Oefening 2", "Ejercicio: escribe el adjetivo en la forma correcta. Pausa el vídeo.", "\n".join([
    slot(False), LOGO, title("Oefening 2", "Vul de juiste vorm in", False, kind="pause"),
    nu_jij(False, "Pausa el vídeo y completa las cuatro frases: ¿con -e, sin -e o con -en?"),
    rows(False, [(f"q{i + 1}", num(i + 1, False) + hint(q).format(*([BLANK] * q.count("{}"))), None) for i, q in enumerate(Q2)],
         es_right=False, row_h=120, gap=16, fs=34, pad="20px 36px"),
])))
S.append(section(10, "Nakijken 2", "Corrección del ejercicio 2.", "\n".join([
    slot(True), LOGO, title("Oefening 2", None, True, kind="answers"),
    side_card(True, "👀 ¡OJO!", "een fijn café → het-woord + een: sin -e.<br>het moderne winkelcentrum → con het, sí lleva -e.", dark=True),
    rows(True, [(f"a{i + 1}", num(i + 1, True) + re.sub(r" ?\([^)]*\)", "", q).format(*[ans(w) for w in A2[i]]), ES2[i])
                for i, q in enumerate(Q2)], es_right=False, row_h=140, gap=16, fs=33, fs_es=25, pad="20px 36px"),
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
pair = lambda x, y: (f'<span style="display:inline-block;width:300px;">{x}</span>'
                     f'<span style="display:inline-block;width:60px;opacity:.55;font-weight:500;">↔</span>{y}')
for part, (n, chunk) in enumerate([(11, OPP[:11]), (12, OPP[11:])], start=1):
    S.append(section(n, f"Tegenovergestelden {part}", "Lista de contrarios: el profe lee cada pareja.", "\n".join([
        slot(False), LOGO, title("Lijst met tegenovergestelden", f"Los contrarios · {part} / 2", False),
        side_card(False, "👀 FÍJATE", "A veces el contrario se forma con on- delante:<br>prettig → onprettig" if part == 1 else
                  "Más contrarios con on-:<br>vriendelijk → onvriendelijk<br>juist → onjuist"),
        rows(False, [(x, pair(x, y), es) for x, y, es in chunk], gap=8, fs=31, fs_es=25, row_h=56, pad="0 32px"),
    ])))

S.append(objectives(13, "Wat heb je geleerd", "Wat heb je geleerd?", "¿Qué has aprendido?", OBJ, "Resumen: los cinco objetivos del principio.",
                    side=("💬 ZEG HET ZO", "een leuke film<br>een groot museum<br>een houten tafel")))
S.append(closing(14, f'Ya sabes cuándo el adjetivo lleva -e, cuándo no y cuándo termina en -en: <strong style="font-weight:700;">een leuke hobby, een groot museum, een gouden medaille.</strong>',
                 ["NO OLVIDES HACER LOS EJERCICIOS DE LA LECCIÓN", "Y REPASA CON LAS FLASHCARDS"], "Despedida."))

if __name__ == "__main__":
    print(deck("Modulo 5 - Leccion 4 - Bijvoeglijke naamwoorden", S, OUT))
