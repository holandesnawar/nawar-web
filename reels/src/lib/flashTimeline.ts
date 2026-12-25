// Ritmo de la plantilla "flash" (falsos amigos). Solo el gancho va rápido; después, con calma:
//   palabra (whoosh suave) → nota de voz de un holandés (voz nativa, frase real)
//   → Yair lo explica (una sola toma): cuando dice lo que crees, sale y se tacha;
//     una subida metálica corta lleva a la palabra que lo revela → traducción de la frase.
// Los momentos salen de los tiempos de cada palabra de la voz, no de números fijos.
import { VOL } from './sfx';
import type { SfxCue, VoiceCue } from './timeline';
import type { AudioMap, FlashSpec } from './types';

export type FlashTiming = {
  start: number;
  noteAt: number;
  noteEnd: number;
  narrAt: number;
  trap: number;
  strike: number;
  reveal: number;
  trans: number;
  end: number;
};

export type FlashTimeline = {
  duration: number;
  hookVoiceAt: number;
  hookOut: number;
  items: FlashTiming[];
  flashes: number[];
  outro: number;
  ctaIn: number;
  cardIn: number;
  tap: number;
  voices: VoiceCue[];
  sfx: SfxCue[];
};

const HOOK_VOICE_AT = 0.03;
const norm = (s: string) =>
  s
    .toLowerCase()
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9]/g, '');

export const flashTimeline = (spec: FlashSpec, audio: AudioMap): FlashTimeline => {
  const speech = (key: string) => audio[key]?.speechEnd ?? 1.5;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const items: FlashTiming[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });
  /** Segundo (dentro de la frase) en el que empieza/termina la palabra `w`. */
  const word = (key: string, w: string, fallback: number) => {
    const hit = audio[key]?.words?.find((x) => norm(x.w).startsWith(norm(w)));
    return hit ?? { start: fallback, end: fallback + 0.3 };
  };

  // Gancho: el único momento rápido. Golpe suave + mini zoom.
  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.25;
  sfx.push({ name: 'swish-whoosh', at: hookOut - 0.08, volume: VOL.whoosh });

  let t = hookOut + 0.1;
  spec.items.forEach((it, i) => {
    const start = t;
    if (i > 0) sfx.push({ name: 'swish-whoosh', at: start - 0.08, volume: VOL.whoosh * 0.8 });
    const noteAt = start + 0.55;
    sfx.push({ name: 'pop', at: noteAt - 0.25, volume: VOL.pop * 0.8 });
    say(`item-${i}-nl`, noteAt);
    const noteEnd = noteAt + speech(`item-${i}-nl`);
    const narrAt = noteEnd + 0.45;
    const key = `item-${i}-es`;
    say(key, narrAt);
    const tw = word(key, it.trapWord, 0.6);
    const trap = narrAt + tw.start - 0.05;
    sfx.push({ name: 'pop', at: trap, volume: VOL.pop * 0.8 });
    const strike = narrAt + tw.end + 0.15;
    const reveal = narrAt + word(key, it.revealWord, speech(key) * 0.7).start - 0.04;
    sfx.push({ name: 'metallic-riser', at: Math.max(strike, reveal - 0.7), volume: VOL.riser, maxDuration: Math.min(0.7, reveal - strike) });
    sfx.push({ name: 'pop', at: reveal, volume: VOL.pop });
    const trans = reveal + 0.5;
    const end = Math.max(narrAt + speech(key) + 0.8, trans + 1.5);
    items.push({ start, noteAt, noteEnd, narrAt, trap, strike, reveal, trans, end });
    t = end;
  });

  const outro = t + 0.1;
  flashes.push(outro);
  sfx.push({ name: 'camera-flash', at: outro - 0.05, volume: VOL.flash });
  const ctaIn = outro + 0.25;
  sfx.push({ name: 'pop', at: ctaIn, volume: VOL.pop });
  const cardIn = outro + 0.5;
  const ctaVoice = outro + 0.35;
  say('cta', ctaVoice);
  const follow = audio.cta?.words?.find((w) => /^s[ií]gu/i.test(w.w));
  const tap = Math.max(cardIn + 0.9, ctaVoice + (follow ? follow.start : speech('cta') * 0.7));
  sfx.push({ name: 'bell-ding', at: tap, volume: VOL.bell });
  const duration = Math.max(tap + 1.8, ctaVoice + speech('cta') + 0.8);

  return { duration, hookVoiceAt: HOOK_VOICE_AT, hookOut, items, flashes, outro, ctaIn, cardIn, tap, voices, sfx };
};
