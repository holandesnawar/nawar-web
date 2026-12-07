// Calcula, a partir del guion y de la duración real de cada audio de voz,
// en qué segundo pasa cada cosa y qué efecto de sonido suena.
import type { AudioMap, ListaSpec } from './types';

export type Sfx =
  | 'bass-impact'
  | 'swish-whoosh'
  | 'keyboard-typing'
  | 'camera-flash'
  | 'pop'
  | 'metallic-riser'
  | 'bell-ding';

export type SfxCue = { name: Sfx; at: number; volume: number; maxDuration?: number };
export type VoiceCue = { key: string; at: number; end: number };

export type ItemTiming = {
  page: number;
  slot: number;
  /** Aparece la fila (borrosa). */
  appear: number;
  /** Se resalta (zoom) y se desenfoca. */
  active: number;
  /** Empieza la voz. */
  voiceAt: number;
  /** Sale la traducción (se escribe muy rápido). */
  reveal: number;
  typing: number;
  /** Deja de estar resaltada. */
  inactive: number;
};

export type ListaTimeline = {
  duration: number;
  hookVoiceAt: number;
  /** El gancho sale y entra la lista. */
  hookOut: number;
  pages: { start: number; end: number }[];
  items: ItemTiming[];
  flashes: number[];
  outro: number;
  ctaIn: number;
  cardIn: number;
  tap: number;
  voices: VoiceCue[];
  sfx: SfxCue[];
};

// Ajustes de ritmo (segundos)
const HOOK_VOICE_AT = 0.3;
const ROW_STAGGER = 0.1;
const VOICE_AFTER_ZOOM = 0.3;
const HOLD_AFTER_PHRASE = 1.9; // tiempo para leerla y repetirla en voz alta
const TYPE_TIME = 0.35; // la traducción sale casi a la vez que la frase
const RISER_LEAD = 1.2;
const PAGE_GAP = 0.7;
const OUTRO_GAP = 0.5;

// Volumen de cada efecto respecto a la voz (1).
// (medido: el bass impact viene muy alto y la campana y el tecleo, bajos).
const VOL = {
  bass: 0.09,
  pop: 0.12,
  whoosh: 0.12,
  typing: 0.4,
  riser: 0.22,
  flash: 0.22,
  bell: 0.4,
};

export const listaTimeline = (spec: ListaSpec, audio: AudioMap): ListaTimeline => {
  const perPage = spec.perPage ?? 5;
  const speech = (key: string) => audio[key]?.speechEnd ?? 1.2;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const items: ItemTiming[] = [];
  const pages: { start: number; end: number }[] = [];
  const say = (key: string, at: number) => voices.push({ key, at, end: at + speech(key) });

  // Gancho: golpe de bajo y el texto palabra a palabra.
  sfx.push({ name: 'bass-impact', at: 0, volume: VOL.bass });
  say('hook', HOOK_VOICE_AT);
  const hookOut = HOOK_VOICE_AT + speech('hook') + 0.5;
  sfx.push({ name: 'swish-whoosh', at: hookOut - 0.08, volume: VOL.whoosh });

  let t = hookOut;
  const pageCount = Math.ceil(spec.items.length / perPage);
  let pageStart = hookOut;

  for (let p = 0; p < pageCount; p++) {
    const first = p * perPage;
    const count = Math.min(perPage, spec.items.length - first);

    if (p > 0) {
      // Revelación: subida metálica y flash de cámara al cambiar de página.
      sfx.push({ name: 'metallic-riser', at: t, volume: VOL.riser, maxDuration: RISER_LEAD + 0.1 });
      const flash = t + RISER_LEAD;
      sfx.push({ name: 'camera-flash', at: flash - 0.05, volume: VOL.flash });
      flashes.push(flash);
      pages[p - 1].end = flash;
      pageStart = flash;
      t = flash + PAGE_GAP;
    }

    // Las filas de la página entran en cascada con un "pop" cada una.
    const rowsIn = pageStart + (p === 0 ? 0.35 : 0.12);
    for (let s = 0; s < count; s++) sfx.push({ name: 'pop', at: rowsIn + s * ROW_STAGGER, volume: VOL.pop });
    t = Math.max(t, rowsIn + count * ROW_STAGGER + 0.25);
    pages.push({ start: pageStart, end: 0 });

    for (let s = 0; s < count; s++) {
      const i = first + s;
      const active = t;
      sfx.push({ name: 'swish-whoosh', at: active - 0.05, volume: VOL.whoosh });
      const voiceAt = active + VOICE_AFTER_ZOOM;
      say(`item-${i}`, voiceAt);
      const phraseEnd = voiceAt + speech(`item-${i}`);
      // La traducción se escribe enseguida, junto con la frase.
      const reveal = active + 0.12;
      const typing = TYPE_TIME;
      sfx.push({ name: 'keyboard-typing', at: reveal, volume: VOL.typing, maxDuration: typing + 0.05 });
      const next = Math.max(phraseEnd + HOLD_AFTER_PHRASE, reveal + typing + 1.5);
      items.push({ page: p, slot: s, appear: rowsIn + s * ROW_STAGGER, active, voiceAt, reveal, typing, inactive: next });
      t = next;
    }
  }

  // Cierre: flash, cintas, perfil de la cuenta y el toque en "Seguir" con la campana.
  const outro = t + OUTRO_GAP;
  pages[pages.length - 1].end = outro;
  flashes.push(outro);
  sfx.push({ name: 'camera-flash', at: outro - 0.05, volume: VOL.flash });
  const ctaIn = outro + 0.25;
  sfx.push({ name: 'pop', at: ctaIn, volume: VOL.pop }, { name: 'pop', at: ctaIn + 0.12, volume: VOL.pop });
  const cardIn = outro + 0.5;
  const ctaVoice = outro + 0.3;
  say('cta', ctaVoice);
  // El dedo pulsa "Seguir" cuando la voz dice "síguenos" (o casi al final si no se encuentra).
  const follow = audio.cta?.words?.find((w) => /^s[ií]gu/i.test(w.w));
  const tap = Math.max(cardIn + 0.9, ctaVoice + (follow ? follow.start : speech('cta') * 0.6));
  sfx.push({ name: 'bell-ding', at: tap, volume: VOL.bell });
  const duration = Math.max(tap + 2.0, ctaVoice + speech('cta') + 1.0);

  return { duration, hookVoiceAt: HOOK_VOICE_AT, hookOut, pages, items, flashes, outro, ctaIn, cardIn, tap, voices, sfx };
};
