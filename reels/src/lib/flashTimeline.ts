// Ritmo de la plantilla "flash": unos 2 segundos por palabra.
//   palabra enorme (whoosh + pop, voz nativa) → lo que crees (pop) se tacha
//   → subida metálica corta → corte de color con el significado de verdad (flash, voz de Yair)
import { VOL } from './sfx';
import type { SfxCue, VoiceCue } from './timeline';
import type { AudioMap, FlashSpec } from './types';

export type FlashTiming = { start: number; trap: number; strike: number; reveal: number; end: number };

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

export const flashTimeline = (spec: FlashSpec, audio: AudioMap): FlashTimeline => {
  const speech = (key: string) => audio[key]?.speechEnd ?? 0.6;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const items: FlashTiming[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });

  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass * 0.7 });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.12;

  let t = hookOut;
  spec.items.forEach((_, i) => {
    const start = t;
    sfx.push({ name: 'swish-whoosh', at: start - 0.06, volume: VOL.whoosh }, { name: 'pop', at: start, volume: VOL.pop });
    say(`item-${i}-nl`, start + 0.06);
    const trap = start + Math.max(0.5, speech(`item-${i}-nl`) + 0.12);
    sfx.push({ name: 'pop', at: trap, volume: VOL.pop });
    const strike = trap + 0.3;
    sfx.push({ name: 'metallic-riser', at: trap, volume: VOL.riser, maxDuration: 0.55 });
    const reveal = strike + 0.22;
    sfx.push({ name: 'camera-flash', at: reveal - 0.03, volume: VOL.flash * 0.6 });
    flashes.push(reveal);
    say(`item-${i}-es`, reveal + 0.05);
    const end = Math.max(reveal + 0.85, reveal + 0.05 + speech(`item-${i}-es`) + 0.35);
    items.push({ start, trap, strike, reveal, end });
    t = end;
  });

  const outro = t + 0.15;
  flashes.push(outro);
  sfx.push({ name: 'camera-flash', at: outro - 0.05, volume: VOL.flash });
  const ctaIn = outro + 0.2;
  sfx.push({ name: 'pop', at: ctaIn, volume: VOL.pop }, { name: 'pop', at: ctaIn + 0.1, volume: VOL.pop });
  const cardIn = outro + 0.4;
  const ctaVoice = outro + 0.2;
  say('cta', ctaVoice);
  const follow = audio.cta?.words?.find((w) => /^s[ií]gu/i.test(w.w));
  const tap = Math.max(cardIn + 0.7, ctaVoice + (follow ? follow.start : speech('cta') * 0.6));
  sfx.push({ name: 'bell-ding', at: tap, volume: VOL.bell });
  const duration = Math.max(tap + 1.5, ctaVoice + speech('cta') + 0.6);

  return { duration, hookVoiceAt: HOOK_VOICE_AT, hookOut, items, flashes, outro, ctaIn, cardIn, tap, voices, sfx };
};
