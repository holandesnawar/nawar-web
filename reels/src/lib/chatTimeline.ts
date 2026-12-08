// Ritmo de la plantilla "chat", calculado con la duración real de cada audio.
//
// Gancho (bass impact) → se abre el chat (whoosh) → mensajes:
//   ellos: "escribiendo…" → llega el mensaje (pop) → su voz → traducción
//   tú:    se teclea en la caja (keyboard typing) → se envía (pop) → voz → traducción
// En el mensaje clave: zoom (whoosh), se marca el trozo, subida metálica y la explicación.
import { VOL } from './sfx';
import type { SfxCue, VoiceCue } from './timeline';
import type { AudioMap, ChatSpec } from './types';

export type MsgTiming = {
  /** Empieza "escribiendo…" (ellos) o a teclear en la caja (tú). */
  typing: number;
  /** Aparece el mensaje. */
  appear: number;
  voiceAt: number;
  /** Sale la traducción. */
  trans: number;
};

export type ChatTimeline = {
  duration: number;
  hookVoiceAt: number;
  hookOut: number;
  chatIn: number;
  messages: MsgTiming[];
  reveal: { zoom: number; mark: number; card: number; voiceAt: number; out: number };
  flashes: number[];
  outro: number;
  ctaIn: number;
  cardIn: number;
  tap: number;
  voices: VoiceCue[];
  sfx: SfxCue[];
};

const HOOK_VOICE_AT = 0.05;
const DOTS = 0.75; // "escribiendo…"
const READ = 0.9; // tiempo para leer la traducción

export const chatTimeline = (spec: ChatSpec, audio: AudioMap): ChatTimeline => {
  const speech = (key: string) => audio[key]?.speechEnd ?? 1;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const messages: MsgTiming[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });

  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.2;
  sfx.push({ name: 'swish-whoosh', at: hookOut - 0.05, volume: VOL.whoosh });
  const chatIn = hookOut;

  let t = chatIn + 0.45;
  let reveal = { zoom: 0, mark: 0, card: 0, voiceAt: 0, out: 0 };
  spec.messages.forEach((m, i) => {
    const typing = t;
    let appear: number;
    if (m.from === 'them') {
      appear = typing + DOTS;
    } else {
      const dur = Math.min(1.3, Math.max(0.5, m.nl.length * 0.028));
      sfx.push({ name: 'keyboard-typing', at: typing, volume: VOL.typing, maxDuration: dur });
      appear = typing + dur + 0.15;
    }
    sfx.push({ name: 'pop', at: appear, volume: VOL.pop * 1.4 });
    const voiceAt = appear + 0.12;
    say(`msg-${i}`, voiceAt);
    const trans = voiceAt + speech(`msg-${i}`) * 0.55;
    messages.push({ typing, appear, voiceAt, trans });
    t = Math.max(voiceAt + speech(`msg-${i}`) + 0.25, trans + READ);

    if (i === spec.reveal.message) {
      const zoom = t + 0.1;
      sfx.push({ name: 'swish-whoosh', at: zoom, volume: VOL.whoosh });
      const mark = zoom + 0.35;
      sfx.push({ name: 'metallic-riser', at: mark, volume: VOL.riser, maxDuration: 1.0 });
      const card = mark + 0.95;
      sfx.push({ name: 'camera-flash', at: card - 0.04, volume: VOL.flash * 0.7 });
      const voiceAt2 = card + 0.2;
      say('reveal', voiceAt2);
      const out = voiceAt2 + speech('reveal') + 1.3;
      sfx.push({ name: 'swish-whoosh', at: out, volume: VOL.whoosh });
      reveal = { zoom, mark, card, voiceAt: voiceAt2, out };
      t = out + 0.45;
    }
  });

  const outro = t + 0.5;
  flashes.push(outro);
  sfx.push({ name: 'camera-flash', at: outro - 0.05, volume: VOL.flash });
  const ctaIn = outro + 0.25;
  sfx.push({ name: 'pop', at: ctaIn, volume: VOL.pop }, { name: 'pop', at: ctaIn + 0.12, volume: VOL.pop });
  const cardIn = outro + 0.5;
  const ctaVoice = outro + 0.3;
  say('cta', ctaVoice);
  const follow = audio.cta?.words?.find((w) => /^s[ií]gu/i.test(w.w));
  const tap = Math.max(cardIn + 0.9, ctaVoice + (follow ? follow.start : speech('cta') * 0.6));
  sfx.push({ name: 'bell-ding', at: tap, volume: VOL.bell });
  const duration = Math.max(tap + 1.8, ctaVoice + speech('cta') + 0.8);

  return { duration, hookVoiceAt: HOOK_VOICE_AT, hookOut, chatIn, messages, reveal, flashes, outro, ctaIn, cardIn, tap, voices, sfx };
};
