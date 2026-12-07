// Emojis 3D (Fluent, licencia MIT). scripts/emoji.mjs copia a public/emoji los que usa cada reel.

const PICTO = /\p{Extended_Pictographic}|\p{Regional_Indicator}|⃣/u;

export const isEmoji = (grapheme: string) => PICTO.test(grapheme);

/** "👉🏻" -> "1f449-1f3fb" (sin el selector de variación fe0f). */
export const emojiKey = (grapheme: string) =>
  Array.from(grapheme)
    .map((c) => c.codePointAt(0)!.toString(16))
    .filter((h) => h !== 'fe0f')
    .join('-');

export type Chunk = { type: 'text'; value: string } | { type: 'emoji'; value: string };

export const splitEmoji = (text: string): Chunk[] => {
  const seg = new Intl.Segmenter('es', { granularity: 'grapheme' });
  const out: Chunk[] = [];
  for (const { segment } of seg.segment(text)) {
    if (isEmoji(segment)) {
      out.push({ type: 'emoji', value: segment });
    } else {
      const last = out[out.length - 1];
      if (last && last.type === 'text') last.value += segment;
      else out.push({ type: 'text', value: segment });
    }
  }
  return out;
};
