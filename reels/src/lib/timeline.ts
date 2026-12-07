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
export type VoiceCue = { key: string; at: number };

export type ItemTiming = {
  page: number;
  slot: number;
  /** Aparece la fila. */
  appear: number;
  /** Se resalta (zoom). */
  active: number;
  /** Empieza a escribirse la traducción. */
  reveal: number;
  typing: number;
  /** Deja de estar resaltada. */
  inactive: number;
};

export type ListaTimeline = {
  duration: number;
  titleIn: number;
  pages: { start: number; end: number }[];
  items: ItemTiming[];
  flashes: number[];
  outro: number;
  ctaIn: number;
  voices: VoiceCue[];
  sfx: SfxCue[];
};

// Ajustes de ritmo (segundos)
const HOOK_VOICE_AT = 0.35;
const ROW_STAGGER = 0.11;
const AFTER_HOOK = 0.3;
const VOICE_AFTER_ZOOM = 0.18;
const HOLD_AFTER_PHRASE = 1.15; // tiempo para repetir la frase
const TYPE_PER_CHAR = 0.032;
const RISER_LEAD = 1.25;
const PAGE_GAP = 0.55;
const OUTRO_GAP = 0.45;

export const listaTimeline = (spec: ListaSpec, audio: AudioMap): ListaTimeline => {
  const perPage = spec.perPage ?? 5;
  const speech = (key: string) => audio[key]?.speechEnd ?? 1.2;
  const voices: VoiceCue[] = [];
  const sfx: SfxCue[] = [];
  const flashes: number[] = [];
  const items: ItemTiming[] = [];
  const pages: { start: number; end: number }[] = [];

  // Gancho: el título entra con un golpe de bajo.
  sfx.push({ name: 'bass-impact', at: 0, volume: 0.9 });
  voices.push({ key: 'hook', at: HOOK_VOICE_AT });

  let t = HOOK_VOICE_AT + speech('hook') + AFTER_HOOK;
  const pageCount = Math.ceil(spec.items.length / perPage);
  let pageStart = 0;

  for (let p = 0; p < pageCount; p++) {
    const first = p * perPage;
    const count = Math.min(perPage, spec.items.length - first);

    if (p > 0) {
      // Revelación: subida metálica y flash de cámara al cambiar de página.
      sfx.push({ name: 'metallic-riser', at: t, volume: 0.45, maxDuration: RISER_LEAD + 0.1 });
      const flash = t + RISER_LEAD;
      sfx.push({ name: 'camera-flash', at: flash - 0.05, volume: 0.8 });
      flashes.push(flash);
      pages[p - 1].end = flash;
      pageStart = flash;
      t = flash + PAGE_GAP;
    }

    // Las filas de la página entran en cascada con un "pop" cada una.
    const rowsIn = p === 0 ? 0.32 : pageStart + 0.12;
    for (let s = 0; s < count; s++) {
      sfx.push({ name: 'pop', at: rowsIn + s * ROW_STAGGER, volume: 0.32 });
    }
    if (p === 0) t = Math.max(t, rowsIn + count * ROW_STAGGER + 0.2);
    else t = Math.max(t, rowsIn + count * ROW_STAGGER + 0.15);

    pages.push({ start: pageStart, end: 0 });

    for (let s = 0; s < count; s++) {
      const i = first + s;
      const active = t;
      sfx.push({ name: 'swish-whoosh', at: active, volume: 0.35 });
      const voiceAt = active + VOICE_AFTER_ZOOM;
      voices.push({ key: `item-${i}`, at: voiceAt });
      const phraseEnd = voiceAt + speech(`item-${i}`);
      const reveal = phraseEnd + 0.05;
      const typing = Math.min(0.95, Math.max(0.35, spec.items[i].es.length * TYPE_PER_CHAR));
      sfx.push({ name: 'keyboard-typing', at: reveal, volume: 0.45, maxDuration: typing + 0.05 });
      const next = Math.max(phraseEnd + HOLD_AFTER_PHRASE, reveal + typing + 0.5);
      items.push({ page: p, slot: s, appear: rowsIn + s * ROW_STAGGER, active, reveal, typing, inactive: next });
      t = next;
    }
  }

  // Cierre: flash, campana y llamada a la acción.
  const outro = t + OUTRO_GAP;
  pages[pages.length - 1].end = outro;
  flashes.push(outro);
  sfx.push({ name: 'camera-flash', at: outro - 0.05, volume: 0.6 });
  const ctaIn = outro + 0.35;
  sfx.push({ name: 'bell-ding', at: ctaIn, volume: 0.7 });
  voices.push({ key: 'cta', at: outro + 0.3 });
  const duration = Math.max(outro + 0.3 + speech('cta') + 1.0, outro + 3.2);

  return { duration, titleIn: 0, pages, items, flashes, outro, ctaIn, voices, sfx };
};
