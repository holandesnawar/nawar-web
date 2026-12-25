// Ritmo de "Holandés por piezas" (unos 8 s por palabra, sale de la duración real de la voz):
//   aparece cada pieza (pop) y Yair la dice ("kerst" … "de boom") → sale la traducción literal
//   en pantalla y tiempo para adivinar → encajan (clic de marca) y Yair dice la palabra en
//   neerlandés → pausa → se revela qué es (Yair) y queda en pantalla para leerlo → el emoji
//   vuela a su hueco del álbum.
import { VOL } from './sfx';
import type { SfxCue, VoiceCue } from './timeline';
import type { AudioMap, PiezasSpec } from './types';

export type PiezasTiming = {
  start: number;
  drops: number[];
  literal: number;
  snap: number;
  reveal: number;
  collect: number;
  end: number;
};

export type PiezasTimeline = {
  duration: number;
  hookVoiceAt: number;
  hookOut: number;
  /** Cuándo sale la frase del gancho bajo el título (tras la pausa). */
  hookSubAt: number;
  items: PiezasTiming[];
  /** Mensaje a la comunidad (si lo hay): entra y sale. */
  message?: { in: number; out: number };
  flashes: number[];
  outro: number;
  ctaIn: number;
  cardIn: number;
  tap: number;
  voices: VoiceCue[];
  sfx: SfxCue[];
};

const HOOK_VOICE_AT = 0.03;
/** Pausa entre una pieza y la siguiente (cada una la dice Yair al aparecer). */
const BETWEEN = 0.35;
/** Tiempo para leer la traducción literal y adivinar antes de que encajen las piezas. */
const GUESS = 1.6;
/** Pausa entre la palabra en neerlandés y lo que significa. */
const AFTER_NL = 1.4;
/** Tiempo mínimo con la traducción en pantalla para leerla. */
const READ = 2.4;

export const piezasTimeline = (spec: PiezasSpec, audio: AudioMap): PiezasTimeline => {
  const speech = (key: string) => audio[key]?.speechEnd ?? 1;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const items: PiezasTiming[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });

  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass });
  // Zoom de entrada de toda la pantalla, con su whoosh.
  sfx.push({ name: 'swish-whoosh', at: 0, volume: VOL.whoosh });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.4;
  // La frase sale cuando Yair la empieza, tras la pausa del título ("Kerst por piezas…").
  const hw = audio.hook?.words ?? [];
  const pauseAt = hw.findIndex((w, k) => k > 0 && /[….!?]$/.test(hw[k - 1].w));
  const hookSubAt = HOOK_VOICE_AT + (pauseAt > 0 ? hw[pauseAt].start : 0.8);
  sfx.push({ name: 'swish-whoosh', at: hookOut - 0.08, volume: VOL.whoosh });

  let t = hookOut;
  spec.items.forEach((it, i) => {
    const start = t;
    // Cada pieza aparece y Yair la dice; un segundo entre una y otra.
    const drops: number[] = [];
    let d = start + 0.15;
    it.pieces.forEach((_, k) => {
      drops.push(d);
      sfx.push({ name: 'pop', at: d, volume: VOL.pop });
      const key = `item-${i}-p${k}`;
      if (audio[key]) say(key, d + 0.05);
      d += 0.05 + (audio[key] ? speech(key) : 0.2) + BETWEEN;
    });
    // Luego la traducción literal en pantalla (sin voz) y tiempo para adivinar.
    const literal = d - BETWEEN + 0.5;
    const snap = literal + GUESS;
    sfx.push({ name: 'snap', at: snap, volume: VOL.snap });
    // Yair dice la palabra en cuanto sale y luego unos segundos de pausa.
    say(`item-${i}-nl`, snap + 0.1);
    const reveal = snap + 0.1 + speech(`item-${i}-nl`) + AFTER_NL;
    sfx.push({ name: 'pop', at: reveal, volume: VOL.pop * 1.2 });
    say(`item-${i}-b`, reveal + 0.05);
    const collect = reveal + Math.max(READ, speech(`item-${i}-b`) + 1.2);
    sfx.push({ name: 'swish-whoosh', at: collect, volume: VOL.whoosh * 0.7 });
    const end = collect + 0.3;
    items.push({ start, drops, literal, snap, reveal, collect, end });
    t = end;
  });

  let message: PiezasTimeline['message'];
  if (spec.message) {
    const mIn = t + 0.15;
    say('message', mIn + 0.35);
    let m = mIn + 0.35 + speech('message');
    if (audio['message-nl']) {
      say('message-nl', m + 0.3);
      m += 0.3 + speech('message-nl');
    }
    if (audio['message-end']) {
      say('message-end', m + 0.2);
      m += 0.2 + speech('message-end');
    }
    const out = m + (spec.outro === false ? 1.6 : 0.7);
    message = { in: mIn, out };
    t = out;
  }

  if (spec.outro === false) {
    // Sin cierre: el vídeo acaba con el mensaje en pantalla.
    const end = message ? message.out : t + 0.5;
    return { duration: end, hookVoiceAt: HOOK_VOICE_AT, hookOut, hookSubAt, items, message, flashes, outro: end + 99, ctaIn: end + 99, cardIn: end + 99, tap: end + 99, voices, sfx };
  }

  const outro = t + 0.15;
  flashes.push(outro);
  sfx.push({ name: 'camera-flash', at: outro - 0.05, volume: VOL.flash });
  const ctaIn = outro + 0.25;
  sfx.push({ name: 'pop', at: ctaIn, volume: VOL.pop });
  const cardIn = outro + 0.5;
  const ctaVoice = outro + 0.3;
  say('cta', ctaVoice);
  const follow = audio.cta?.words?.find((w) => /^s[ií]gu/i.test(w.w));
  const tap = Math.max(cardIn + 0.6, ctaVoice + (follow ? follow.start : speech('cta') * 0.7));
  sfx.push({ name: 'bell-ding', at: tap, volume: VOL.bell });
  const duration = Math.max(tap + 1.3, ctaVoice + speech('cta') + 0.5);

  return { duration, hookVoiceAt: HOOK_VOICE_AT, hookOut, hookSubAt, items, message, flashes, outro, ctaIn, cardIn, tap, voices, sfx };
};
