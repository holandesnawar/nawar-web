// Prepara un reel antes de renderizarlo:
//  1. Genera la voz con ElevenLabs (Yair por defecto) y guarda cuándo termina de hablar.
//  2. Copia a public/emoji los emojis 3D que usa el reel.
//
// Uso: node scripts/preparar.mjs [id-del-reel ...]   (sin id prepara todos)
// Necesita ELEVENLABS_API_KEY en el entorno.

import { createHash } from 'node:crypto';
import { copyFileSync, existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const REELS = join(ROOT, 'src/reels');
const GENERATED = join(ROOT, 'src/generated');
const VOICE_DIR = join(ROOT, 'public/voice');
const EMOJI_SRC = join(ROOT, 'node_modules/@lobehub/fluent-emoji-3d/assets');
const EMOJI_DIR = join(ROOT, 'public/emoji');

const YAIR = 'LP0ZBLgGaLqbDU1l9PDX';
const SETTINGS = { stability: 0.45, similarity_boost: 0.8, style: 0.25, use_speaker_boost: true, speed: 1.0 };
// El neerlandés, un poco más despacio para que se entienda bien.
const SETTINGS_NL = { ...SETTINGS, stability: 0.55, speed: 0.88 };
// Emojis que usan las plantillas aunque no estén en el JSON.
const TEMPLATE_EMOJIS = ['👉🏻'];

const apiKey = process.env.ELEVENLABS_API_KEY ?? process.env.XI_API_KEY;

const sha = (s) => createHash('sha1').update(s).digest('hex').slice(0, 16);

async function tts({ text, voiceId, lang }) {
  // Español: multilingual v2 (mejor calidad). Neerlandés: turbo v2.5 forzando el idioma "nl"
  // para que no lo pronuncie con acento español.
  const body =
    lang === 'nl'
      ? { text, model_id: 'eleven_turbo_v2_5', language_code: 'nl', voice_settings: SETTINGS_NL }
      : { text, model_id: 'eleven_multilingual_v2', voice_settings: SETTINGS };
  const key = sha(JSON.stringify({ voiceId, ...body }));
  const mp3 = join(VOICE_DIR, `${key}.mp3`);
  const meta = join(VOICE_DIR, `${key}.json`);
  if (existsSync(mp3) && existsSync(meta)) return { key, ...JSON.parse(readFileSync(meta, 'utf8')) };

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
  return { key, ...info };
}

function emojisOf(text) {
  const seg = new Intl.Segmenter('es', { granularity: 'grapheme' });
  return [...seg.segment(text)].map((s) => s.segment).filter((g) => /\p{Extended_Pictographic}|\p{Regional_Indicator}/u.test(g));
}

const emojiKey = (g) =>
  [...g].map((c) => c.codePointAt(0).toString(16)).filter((h) => h !== 'fe0f').join('-');

function copyEmojis(spec) {
  mkdirSync(EMOJI_DIR, { recursive: true });
  const all = new Set([...emojisOf(JSON.stringify(spec)), ...TEMPLATE_EMOJIS]);
  const available = new Map(readdirSync(EMOJI_SRC).map((f) => [f.replace('.webp', '').replace(/-fe0f/g, ''), f]));
  for (const g of all) {
    const k = emojiKey(g);
    const src = available.get(k) ?? available.get(k.split('-')[0]);
    if (!src) {
      console.warn(`  ⚠️  no hay emoji 3D para ${g} (${k})`);
      continue;
    }
    copyFileSync(join(EMOJI_SRC, src), join(EMOJI_DIR, `${k}.webp`));
  }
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
  spec.items?.forEach((it, i) => jobs.push([`item-${i}`, it.say ?? it.nl, nl, 'nl']));
  jobs.push(['cta', spec.cta.say, es, 'es']);

  const out = {};
  for (const [name, text, voiceId, lang] of jobs) {
    const r = await tts({ text, voiceId, lang });
    out[name] = { src: `voice/${r.key}.mp3`, speechEnd: r.speechEnd, duration: r.duration };
  }
  writeFileSync(join(GENERATED, `${spec.id}.audio.json`), JSON.stringify(out, null, 2) + '\n');
  console.log(`✔ ${spec.id}: ${jobs.length} audios`);
}

const wanted = process.argv.slice(2);
const files = readdirSync(REELS).filter((f) => f.endsWith('.json') && (!wanted.length || wanted.includes(f.replace('.json', ''))));
for (const f of files) await prepare(f);
