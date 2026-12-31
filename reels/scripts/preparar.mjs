// Prepara un reel antes de renderizarlo:
//  1. Genera la voz con ElevenLabs (Yair por defecto) y guarda cuándo termina de hablar.
//  2. Copia a public/emoji los emojis de Apple que usa el reel.
//
// Uso: node scripts/preparar.mjs [id-del-reel ...]   (sin id prepara todos)
// Necesita ELEVENLABS_API_KEY en el entorno.

import { createHash } from 'node:crypto';
import { copyFileSync, existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const REELS = join(ROOT, 'src/reels');
const GENERATED = join(ROOT, 'src/generated');
const VOICE_DIR = join(ROOT, 'public/voice');
// Emojis de Apple: diseño actual a 64 px (emoji-datasource-apple, con tonos de piel) y,
// para los grandes, la versión de 160 px de emoji-image.
const APPLE_64 = join(ROOT, 'node_modules/emoji-datasource-apple');
const APPLE_160 = join(ROOT, 'node_modules/emoji-image/images');
const EMOJI_DIR = join(ROOT, 'public/emoji');

const YAIR = 'LP0ZBLgGaLqbDU1l9PDX';
// Voz holandesa nativa de la biblioteca de ElevenLabs.
const HANNEKE = 'tfweP7lGJyLeNV9dH1Rm';
// Yair es una voz profesional (no entrenada para v3). Siempre con Eleven v4 y sus propios
// ajustes guardados, también para las palabras en neerlandés (misma voz en todo el vídeo).
// v4 no respeta la velocidad: el ritmo se ajusta después con atempo (ver *_TEMPO más abajo).
const YAIR_MODEL = 'eleven_v4';
const NL_CONTEXT = 'Ik spreek Nederlands. Luister goed, dit woord is:';
const YAIR_SETTINGS = { stability: 0.9, similarity_boost: 0.91, style: 0.07, use_speaker_boost: false };
// El resto de voces (la holandesa nativa) con Eleven v3 (estabilidad solo 0, 0,5 o 1).
const MODEL = 'eleven_v3';
const SETTINGS = { stability: 0.5, similarity_boost: 0.8, use_speaker_boost: true, speed: 1.12 };
// El español, con ritmo de reel (algo más rápido); el neerlandés, a velocidad normal.
const SETTINGS_NL = { ...SETTINGS, speed: 0.95 };
// Emojis que usan las plantillas aunque no estén en el JSON.
const TEMPLATE_EMOJIS = ['👉🏻', '👆🏻', '❤️', '✅', '❌', '💡', '🔊', '⭐'];

const apiKey = process.env.ELEVENLABS_API_KEY ?? process.env.XI_API_KEY;

const sha = (s) => createHash('sha1').update(s).digest('hex').slice(0, 16);

// Por si una voz no respeta la velocidad (Eleven v3): el audio se acelera después (sin cambiar el tono)
// con el filtro atempo de ffmpeg y los tiempos por letra se escalan igual.
function withTempo(r, tempo) {
  if (!tempo || tempo === 1) return r;
  const key = `${r.key}-x${tempo}`;
  const mp3 = join(VOICE_DIR, `${key}.mp3`);
  if (!existsSync(mp3)) {
    const res = spawnSync(
      'npx',
      ['remotion', 'ffmpeg', '-v', 'error', '-y', '-i', join(VOICE_DIR, `${r.key}.mp3`), '-filter:a', `atempo=${tempo}`, '-b:a', '128k', mp3],
      { cwd: ROOT, shell: process.platform === 'win32' },
    );
    if (res.status !== 0) throw new Error(`atempo: ${res.stderr}`);
  }
  const sc = (x) => +(x / tempo).toFixed(3);
  const al = r.alignment && {
    ...r.alignment,
    character_start_times_seconds: r.alignment.character_start_times_seconds.map(sc),
    character_end_times_seconds: r.alignment.character_end_times_seconds.map(sc),
  };
  return {
    ...r,
    key,
    speechEnd: sc(r.speechEnd),
    duration: sc(r.duration),
    alignment: al,
    words: r.words.map((w) => ({ w: w.w, start: sc(w.start), end: sc(w.end) })),
  };
}

async function tts({ text, voiceId, lang, speed, tempo, prev }) {
  return withTempo(await ttsRaw({ text, voiceId, lang, speed, prev }), tempo);
}

async function ttsRaw({ text, voiceId, lang, speed, prev }) {
  // El neerlandés forzando el idioma "nl" para que no lo pronuncie con acento español.
  const body =
    voiceId === YAIR
      ? {
          text,
          model_id: YAIR_MODEL,
          language_code: lang === 'nl' ? 'nl' : 'es',
          // Contexto en neerlandés (no se oye): sin él, palabras cortas como "borrel" salen
          // con fonética española.
          ...(lang === 'nl' ? { previous_text: NL_CONTEXT } : prev ? { previous_text: prev } : {}),
          voice_settings: YAIR_SETTINGS,
        }
      : {
          text,
          model_id: MODEL,
          language_code: lang === 'nl' ? 'nl' : 'es',
          voice_settings: { ...(lang === 'nl' ? SETTINGS_NL : SETTINGS), ...(speed ? { speed } : {}) },
        };
  const key = sha(JSON.stringify({ voiceId, ...body }));
  const mp3 = join(VOICE_DIR, `${key}.mp3`);
  const meta = join(VOICE_DIR, `${key}.json`);
  if (existsSync(mp3) && existsSync(meta)) {
    const cached = JSON.parse(readFileSync(meta, 'utf8'));
    return { key, ...cached, words: words(cached.alignment) };
  }

  if (!apiKey) throw new Error('Falta ELEVENLABS_API_KEY');
  const res = await fetch(
    `https://api.elevenlabs.io/v1/text-to-speech/${voiceId}/with-timestamps?output_format=mp3_44100_128`,
    { method: 'POST', headers: { 'xi-api-key': apiKey, 'content-type': 'application/json' }, body: JSON.stringify(body) },
  );
  if (!res.ok) throw new Error(`ElevenLabs ${res.status}: ${await res.text()}`);
  const data = await res.json();
  const audio = Buffer.from(data.audio_base64, 'base64');
  const al = data.alignment;
  const ends = al.character_end_times_seconds;
  // Fin del habla: último carácter que no es espacio ni puntuación.
  let last = ends.length - 1;
  while (last > 0 && /[\s.,!?¿¡«»"]/.test(al.characters[last])) last--;
  const info = { speechEnd: Math.round(ends[last] * 1000) / 1000, duration: Math.round(ends[ends.length - 1] * 1000) / 1000, text, lang };
  writeFileSync(mp3, audio);
  writeFileSync(meta, JSON.stringify({ ...info, alignment: al }, null, 1));
  console.log(`  voz ${lang} ${info.speechEnd.toFixed(2)}s  «${text}»`);
  return { key, ...info, alignment: al, words: words(al) };
}

function emojisOf(text) {
  const seg = new Intl.Segmenter('es', { granularity: 'grapheme' });
  return [...seg.segment(text)].map((s) => s.segment).filter((g) => /\p{Extended_Pictographic}|\p{Regional_Indicator}/u.test(g));
}

const emojiKey = (g) =>
  [...g].map((c) => c.codePointAt(0).toString(16)).filter((h) => h !== 'fe0f').join('-');

let appleIndex;
function apple(k) {
  if (!appleIndex) {
    appleIndex = new Map();
    const strip = (u) => u.toLowerCase().replace(/-fe0f/g, '');
    for (const e of JSON.parse(readFileSync(join(APPLE_64, 'emoji.json'), 'utf8'))) {
      const entry = { file: e.image, names: e.short_names };
      appleIndex.set(strip(e.unified), entry);
      for (const v of Object.values(e.skin_variations ?? {})) appleIndex.set(strip(v.unified), { file: v.image, names: [] });
    }
  }
  return appleIndex.get(k);
}

function copyEmojis(spec) {
  mkdirSync(EMOJI_DIR, { recursive: true });
  const all = new Set([...emojisOf(JSON.stringify(spec)), ...TEMPLATE_EMOJIS]);
  for (const g of all) {
    const k = emojiKey(g);
    const e = apple(k);
    if (!e) {
      console.warn(`  ⚠️  no hay emoji de Apple para ${g} (${k})`);
      continue;
    }
    const small = join(APPLE_64, 'img/apple/64', e.file);
    copyFileSync(small, join(EMOJI_DIR, `${k}.png`));
    const big = e.names.map((n) => join(APPLE_160, `${n}.png`)).find((f) => existsSync(f));
    copyFileSync(big ?? small, join(EMOJI_DIR, `${k}-xl.png`));
  }
}

// Palabras con su segundo de inicio y fin, a partir de los tiempos por letra de ElevenLabs.
function words(al) {
  const out = [];
  let cur = null;
  al.characters.forEach((ch, i) => {
    if (/\s/.test(ch)) {
      cur = null;
      return;
    }
    if (!cur) out.push((cur = { w: '', start: al.character_start_times_seconds[i], end: 0 }));
    cur.w += ch;
    cur.end = al.character_end_times_seconds[i];
  });
  return out.map((x) => ({ w: x.w, start: +x.start.toFixed(3), end: +x.end.toFixed(3) }));
}

// Nivel de la voz (dB, solo las partes con sonido) para igualar todas las frases:
// el español y el neerlandés salen de ElevenLabs con volúmenes distintos.
const VOICE_TARGET_DB = -22;
function voiceGain(mp3) {
  const r = spawnSync('npx', ['remotion', 'ffmpeg', '-v', 'error', '-i', mp3, '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', '-f', 'wav', '-'], {
    cwd: ROOT,
    maxBuffer: 64 * 1024 * 1024,
    shell: process.platform === 'win32',
  });
  if (r.status !== 0 || !r.stdout?.length) return 1;
  const data = r.stdout.indexOf('data') + 8; // saltar la cabecera WAV
  const bytes = r.stdout.subarray(data, data + ((r.stdout.length - data) & ~1));
  const pcm = new Int16Array(bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.length));
  let sum = 0;
  let n = 0;
  for (let i = 0; i < pcm.length; i += 800) {
    let w = 0;
    const end = Math.min(pcm.length, i + 800);
    for (let j = i; j < end; j++) w += (pcm[j] / 32768) ** 2;
    const rms = Math.sqrt(w / (end - i));
    if (rms > 0.003) (sum += rms * rms), n++;
  }
  if (!n) return 1;
  const db = 20 * Math.log10(Math.sqrt(sum / n));
  return Math.round(Math.min(1, 10 ** ((VOICE_TARGET_DB - db) / 20)) * 1000) / 1000;
}

const clean = (raw) =>
  raw.replace(/[\p{Extended_Pictographic}\p{Regional_Indicator}\u{FE0F}\u{200D}]/gu, '').replace(/\s+/g, ' ').trim();

// Varias frases en UNA sola toma de voz (mismo tono y ritmo de principio a fin) y luego se
// corta en trozos con los tiempos por letra. Cada trozo se coloca por separado en el vídeo.
// Velocidad normal: el cuerpo del vídeo va con calma; solo el gancho va rápido.
// Ritmo de Yair (atempo sobre v4): el gancho más rápido; el resto, ágil pero claro; el
// neerlandés, algo más lento para que se entienda bien.
const HOOK_TEMPO = 1.15;
const BODY_TEMPO = 1.08;
const NL_TEMPO = 0.9;
// Para las voces que sí respetan la velocidad (no Yair).
const BODY_SPEED = 1.1;
async function take(parts, voiceId) {
  const texts = parts.map(([, raw]) => clean(raw));
  const text = texts.join(' ');
  const r = await tts({ text, voiceId, lang: 'es', tempo: voiceId === YAIR ? BODY_TEMPO : undefined, speed: voiceId === YAIR ? undefined : BODY_SPEED });
  const al = r.alignment;
  if (al.characters.length !== text.length) throw new Error('La alineación de la toma no cuadra con el texto');
  const st = al.character_start_times_seconds;
  const en = al.character_end_times_seconds;
  const gain = voiceGain(join(VOICE_DIR, `${r.key}.mp3`));
  // Inicio/fin de habla de cada trozo (sin espacios ni puntuación de los bordes).
  let pos = 0;
  const spans = texts.map((t) => {
    let a = pos;
    let b = pos + t.length - 1;
    pos += t.length + 1;
    while (a < b && /[\s.,!?¿¡«»"…:]/.test(text[a])) a++;
    while (b > a && /[\s.,!?¿¡«»"…:]/.test(text[b])) b--;
    return { a: st[a], b: en[b] };
  });
  const out = {};
  spans.forEach((sp, i) => {
    // Corte a mitad del silencio con el trozo anterior/siguiente.
    const from = i === 0 ? 0 : Math.max(0, sp.a - Math.min(0.12, (sp.a - spans[i - 1].b) / 2));
    const to = i === spans.length - 1 ? r.duration : Math.min(sp.b + 0.25, (sp.b + spans[i + 1].a) / 2);
    const words = r.words
      .filter((w) => (w.start + w.end) / 2 >= from && (w.start + w.end) / 2 <= to)
      .map((w) => ({ w: w.w, start: +Math.max(0, w.start - from).toFixed(3), end: +(w.end - from).toFixed(3) }));
    out[parts[i][0]] = {
      src: `voice/${r.key}.mp3`,
      gain,
      from: +from.toFixed(3),
      speechEnd: +(sp.b - from).toFixed(3),
      duration: +(to - from).toFixed(3),
      words,
    };
  });
  return out;
}

async function prepare(file) {
  const spec = JSON.parse(readFileSync(join(REELS, file), 'utf8'));
  console.log(`▶ ${spec.id}`);
  mkdirSync(VOICE_DIR, { recursive: true });
  mkdirSync(GENERATED, { recursive: true });
  copyEmojis(spec);

  const es = spec.voice?.es ?? YAIR;
  const nl = spec.voice?.nl ?? es;
  const jobs = [['hook', spec.hook.say, es, 'es']];
  let takeOut = {};
  if (spec.template === 'flash') {
    // Notas de voz (también Yair, en neerlandés); la explicación de Yair y el cierre, en una sola toma.
    spec.items.forEach((it, i) => jobs.push([`item-${i}-nl`, it.note, nl, 'nl']));
    takeOut = await take([...spec.items.map((it, i) => [`item-${i}-es`, it.say]), ['cta', spec.cta.say]], es);
  } else if (spec.template === 'piezas') {
    // La palabra montada, también con Yair (en neerlandés, algo lento). En una sola toma, lo
    // que significa (la traducción literal solo sale en pantalla), el mensaje final y el cierre.
    // Cada pieza al aparecer ("kerst." … "de boom.", con artículo en la última) y la palabra entera.
    spec.items.forEach((it, i) => {
      it.pieces.forEach((p, k) => {
        const art = k === it.pieces.length - 1 && p.art ? `${p.art} ` : '';
        jobs.push([`item-${i}-p${k}`, `${art}${p.nl.toLowerCase()}.`, nl, 'nl']);
      });
      jobs.push([`item-${i}-nl`, `${it.art ? `${it.art} ` : ''}${it.word}.`, nl, 'nl']);
    });
    if (spec.message?.nl) jobs.push(['message-nl', spec.message.nl, nl, 'nl']);
    // El final del mensaje, en su propio audio y con lo anterior como contexto (no se oye),
    // para que suene tranquilo, como continuación, y no como frase nueva entusiasmada.
    if (spec.message?.sayAfter)
      jobs.push(['message-end', spec.message.sayAfter, es, 'es', `${spec.message.say} ${spec.message.nl ?? ''}`.trim()]);
    takeOut = await take(
      [
        ...spec.items.map((it, i) => [`item-${i}-b`, it.meansSay]),
        ...(spec.message ? [['message', spec.message.say]] : []),
        ...(spec.outro === false ? [] : [['cta', spec.cta.say]]),
      ],
      es,
    );
  } else if (spec.template === 'propositos') {
    // Cada propósito en neerlandés (Yair, despacio); en una sola toma, los propósitos en
    // español, la regla y el mensaje final (nada en neerlandés dentro de la toma).
    spec.items.forEach((it, i) => jobs.push([`item-${i}-nl`, it.nl, nl, 'nl']));
    if (spec.message?.nl) jobs.push(['message-nl', spec.message.nl, nl, 'nl']);
    takeOut = await take(
      [
        // Con punto al final (sin el emoji) para que haga pausa entre uno y otro.
        ...spec.items.map((it, i) => [`item-${i}-es`, `${clean(it.es).replace(/[.!?]$/, '')}.`]),
        ['rule', spec.rule.say],
        ...(spec.message ? [['message', spec.message.say]] : []),
      ],
      es,
    );
  } else if (spec.template === 'chat') {
    // La otra persona con una voz holandesa nativa; "tú" con Yair.
    const them = spec.voice?.them ?? HANNEKE;
    const me = spec.voice?.me ?? es;
    spec.messages.forEach((m, i) => jobs.push([`msg-${i}`, m.nl, m.from === 'them' ? them : me, 'nl']));
    if (spec.reveal) jobs.push(['reveal', spec.reveal.say, es, 'es']);
    if (spec.quiz) jobs.push(['quiz', spec.quiz.say, es, 'es']);
  } else if (spec.template === 'errores') {
    spec.items.forEach((it, i) => {
      jobs.push([`item-${i}-es`, it.esSay ?? it.es, es, 'es']);
      jobs.push([`item-${i}-wrong`, it.wrong, nl, 'nl']);
      jobs.push([`item-${i}-right`, it.right, nl, 'nl']);
    });
  } else {
    spec.items?.forEach((it, i) => jobs.push([`item-${i}`, it.say ?? it.nl, nl, 'nl']));
  }
  if (!takeOut.cta && spec.outro !== false) jobs.push(['cta', spec.cta.say, es, 'es']);

  const out = { ...takeOut };
  for (const [name, raw, voiceId, lang, prev] of jobs) {
    // La voz no lee los emojis.
    const text = clean(raw);
    const yair = voiceId === YAIR;
    const tempo = yair ? (lang === 'nl' ? NL_TEMPO : name === 'hook' ? HOOK_TEMPO : BODY_TEMPO) : undefined;
    const r = await tts({ text, voiceId, lang, tempo, prev });
    const gain = voiceGain(join(VOICE_DIR, `${r.key}.mp3`));
    out[name] = { src: `voice/${r.key}.mp3`, gain, speechEnd: r.speechEnd, duration: r.duration, words: r.words };
  }
  writeFileSync(join(GENERATED, `${spec.id}.audio.json`), JSON.stringify(out, null, 2) + '\n');
  console.log(`✔ ${spec.id}: ${Object.keys(out).length} audios`);
}

const wanted = process.argv.slice(2);
const files = readdirSync(REELS).filter((f) => f.endsWith('.json') && (!wanted.length || wanted.includes(f.replace('.json', ''))));
for (const f of files) await prepare(f);
