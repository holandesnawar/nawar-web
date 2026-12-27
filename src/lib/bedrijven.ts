/**
 * Lo compartido por /bedrijven y sus subpáginas (10/12/2026):
 * /bedrijven (la principal), /bedrijven/subsidies y /bedrijven/contact.
 *
 * - DOSSIER_URL: el PDF «lo que puedes esperar de la formación» que prepara
 *   el usuario. Vacío = aún no está: el bloque del dossier pide los datos y
 *   el equipo lo manda a mano (le llega el aviso por correo). Con el archivo
 *   en `public/docs/`, poner aquí su ruta (p. ej. '/docs/dossier-nawar-bedrijven.pdf')
 *   y tras dejar los datos sale el botón de descarga.
 * - SUBSIDIES: las regulaciones de 2026 para formar en neerlandés a los
 *   empleados, sacadas de la información pública (resumida, con nuestras
 *   palabras, de toptaalinhetbedrijf.nl/subsidies, que dice «laatst
 *   gecontroleerd: augustus 2026»). Cambian cada año: repasarlas en enero.
 *   ⚠️ No prometer que valgan para Nawar: varios fondos solo pagan a
 *   opleiders erkend o de su lista. La página lo dice.
 */

export const WHATSAPP = '31616084212'
export const WHATSAPP_LEESBAAR = '+31 6 1608 4212'
export const MAIL = 'info@holandesnawar.com'
export const LOGO = '/img/black-friday/logo-nawar.webp'

export const DOSSIER_URL = ''

export function waLink(tekst: string): string {
  return `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(tekst)}`
}

/** Web nueva: el dossier se pide por WhatsApp (sin formulario ni PDF público). */
export const WA_DOSSIER = waLink('Hallo! Ik wil graag het dossier voor werkgevers ontvangen.')

export const ICONO: Record<string, string> = {
  wa: 'M7.9 20A9 9 0 1 0 4 16.1L2 22z',
  pijl: 'M5 12h14M12 5l7 7-7 7',
  tolk: 'M5 8l6 6M4 14l6-6 2-3M2 5h12M7 2h1M22 22l-5-10-5 10M14 18h6',
  herhaal: 'M17 1l4 4-4 4M3 11V9a4 4 0 0 1 4-4h14M7 23l-4-4 4-4M21 13v2a4 4 0 0 1-4 4H3',
  fout: 'M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0zM12 9v4M12 17h.01',
  deur: 'M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9',
  boek: 'M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5v15zM4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5',
  live: 'M23 7l-7 5 7 5V7zM14 5H3a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2z',
  groep: 'M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75',
  vraag: 'M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z',
  mobiel: 'M17 2H7a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2zM12 18h.01',
  cert: 'M12 15a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM8.2 13.9 7 23l5-3 5 3-1.2-9.1',
  klok: 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 6v6l4 2',
  check: 'M5 13l4 4L19 7',
  mail: 'M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zM22 6l-10 7L2 6',
  euro: 'M4 10h12M4 14h9M19 6a7.7 7.7 0 0 0-5.2-2A7.9 7.9 0 0 0 6 12c0 4.4 3.5 8 7.8 8 2 0 3.8-.8 5.2-2',
  dag: 'M19 4H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zM16 2v4M8 2v4M3 10h18',
  download: 'M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3',
  doc: 'M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h5',
  taal: 'M3 5h12M9 3v2c0 4.4-2.7 8-6 9M5 9c0 2.5 3 4.8 7 5M13 21l4-9 4 9M14.5 18h5',
  doel: 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12zM12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
  zoek: 'M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM21 21l-4.3-4.3',
  info: 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 16v-4M12 8h.01',
}

export interface Regeling {
  id: string
  naam: string
  voor: string
  /** Una línea corta para la tabla «¿cuál me toca?». */
  situatie: string
  hoogte: string
  periode: string
  gebruik: string
  /** Lo que hay que saber antes de pedirla. */
  let_op: string
}

export const REGELINGEN: Regeling[] = [
  {
    id: 'slim',
    naam: 'SLIM-regeling',
    voor: 'Mkb-bedrijven in alle sectoren. Grote bedrijven alleen samen met mkb-bedrijven (behalve in landbouw, horeca en recreatie).',
    situatie: 'Je bent een mkb-bedrijf en wilt investeren in de ontwikkeling van je mensen',
    hoogte: '60% van de kosten, tot €\u00a024.999 per aanvraag',
    periode: 'Met vaste aanvraagperiodes. In 2026: 7 april t/m 4 mei en 19 augustus t/m 7 september (samenwerkingsverbanden: 22 juni t/m 20 juli).',
    gebruik: 'Leren en ontwikkelen in brede zin, ook taaltrajecten als onderdeel van een opleidingsplan.',
    let_op: 'SLIM vraagt een onderbouwd plan voor leren en ontwikkelen in je organisatie. Het budget is beperkt: vroeg aanvragen helpt.',
  },
  {
    id: 'doorzaam',
    naam: 'Doorzaam (uitzendbranche)',
    voor: 'Uitzendbureaus en inleners, voor uitzendkrachten die het Nederlands nog onvoldoende beheersen.',
    situatie: 'Je werkt met uitzendkrachten',
    hoogte: 'Nederlands Taalbudget tot €\u00a01.500 (excl. btw) per uitzendkracht',
    periode: 'In rondes. In 2026: 12 januari, 13 april en 7 september.',
    gebruik: 'Een Nederlandse taalcursus, in een groep of één-op-één.',
    let_op: 'Je organisatie moet afdragen aan SFU. Wie het eerst komt, het eerst maalt: is een ronde op, dan wacht je op de volgende.',
  },
  {
    id: 'ras',
    naam: 'RAS (schoonmaak en glazenwassers)',
    voor: 'Werkgevers in de schoonmaak- en glazenwassersbranche.',
    situatie: 'Je zit in de schoonmaak of bent glazenwasser',
    hoogte: 'Tot €\u00a03.950 per deelnemer per traject (2026)',
    periode: 'Doorlopend. Het traject moet in het kalenderjaar starten.',
    gebruik: 'Taaltrajecten om beter Nederlands te spreken, lezen en schrijven op het werk.',
    let_op: 'Vraag de bijdrage aan vóór of bij de start van het traject (via mijn.ras.nl). Begin je eerder, dan vervalt de bijdrage.',
  },
  {
    id: 'colland',
    naam: 'Colland Arbeidsmarkt (agrarisch en groen)',
    voor: 'Werkgevers in glastuinbouw, hoveniers, dierhouderij, open teelten, bos en natuur, paddenstoelenteelt en bloembollengroothandel.',
    situatie: 'Je zit in de agrarische of groene sector',
    hoogte: 'Verschilt per sector: van €\u00a01.000 tot €\u00a01.800 per medewerker per jaar',
    periode: 'Doorlopend.',
    gebruik: 'Cursussen uit het cursusoverzicht van jouw sector.',
    let_op: 'Percentages en bedragen staan per sector in een eigen overzicht. De declaratie moet binnen twee maanden na de laatste cursusdag binnen zijn.',
  },
  {
    id: 'sol',
    naam: 'SOL (levensmiddelenindustrie)',
    voor: 'Werkgevers in de levensmiddelenindustrie.',
    situatie: 'Je zit in de voedingsindustrie',
    hoogte: 'Bijdrage in de kosten; via ESF+ 40% op opleidingskosten voor medewerkers tot en met mbo-4',
    periode: 'Doorlopend, via het sectorfonds.',
    gebruik: 'Vakkennis en basisvaardigheden, waaronder Nederlands op de werkvloer.',
    let_op: 'Vraag bij het fonds na welke route voor jouw situatie geldt.',
  },
  {
    id: 'oom',
    naam: 'OOM (metaalbewerking)',
    voor: 'Bedrijven in de metaalbewerking.',
    situatie: 'Je zit in de metaalbewerking',
    hoogte: 'Verschilt per regeling (o.a. Persoonlijke Trainingstoelage en Ontwikkelbudget)',
    periode: 'Doorlopend, via mijnoom.nl.',
    gebruik: 'Opleiding en ontwikkeling van medewerkers, ook taal en communicatie.',
    let_op: 'Voor medewerkers die sinds 1 juli 2025 in dienst zijn is er daarnaast Kickstart (€\u00a04.000 per medewerker). OOM bepaalt het bedrag per regeling.',
  },
  {
    id: 'handel',
    naam: 'Handel Groeit (groothandel)',
    voor: 'Groothandels, onder andere in aardappelen, groenten en fruit.',
    situatie: 'Je hebt een groothandel',
    hoogte: '40% voor een Nederlandse taaltraining',
    periode: 'Doorlopend.',
    gebruik: 'Taaltrainingen als onderdeel van leven lang ontwikkelen.',
    let_op: 'Handel Groeit werkt met een lijst van goedgekeurde opleiders. Staat de opleider er niet op, vraag dan eerst goedkeuring aan, vóórdat het traject begint.',
  },
  {
    id: 'sowis',
    naam: 'SOWIS (statushouders in dienst)',
    voor: 'Werkgevers die statushouders duurzaam in dienst nemen.',
    situatie: 'Je neemt statushouders in dienst',
    hoogte: '€\u00a03.000 per statushouder, tot €\u00a024.000 per aanvraag',
    periode: 'In 2026: 8 juni t/m 30 september.',
    gebruik: 'Begeleiding op de werkvloer: inwerken, vaktaal, werkcultuur en coaching.',
    let_op: 'Maximaal 8 statushouders per aanvraag, met een contract van minstens een jaar en minstens 20 uur per week.',
  },
]

export const ALTIJD = [
  {
    naam: 'Fiscale vrijstelling',
    tekst: 'Voor alle werkgevers: opleidingskosten die gericht zijn op het werk mag je onbelast vergoeden. Geen aanvraag nodig; stem het af met je salarisadministratie of accountant.',
  },
  {
    naam: 'Sectorfondsen en regionale routes',
    tekst: 'Staat je branche er niet bij? Kijk bij het opleidingsfonds van je cao, het UWV en het regionale werkcentrum. Ook gemeenten hebben eigen middelen voor volwasseneneducatie.',
  },
]
