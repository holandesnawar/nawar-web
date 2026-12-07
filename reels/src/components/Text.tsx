import React from 'react';
import { Img, staticFile } from 'remotion';
import { emojiKey, splitEmoji } from '../lib/emoji';

/** Emoji de Apple. A partir de 90 px usa la versión grande (160 px). */
export const Emoji: React.FC<{ char: string; size?: number | string; style?: React.CSSProperties; sticker?: boolean }> = ({
  char,
  size = '1.08em',
  style,
  sticker,
}) => {
  const big = typeof size === 'number' && size > 90;
  return (
    <Img
      src={staticFile(`emoji/${emojiKey(char)}${big ? '-xl' : ''}.png`)}
      style={{
        width: size,
        height: size,
        display: 'inline-block',
        verticalAlign: '-0.17em',
        objectFit: 'contain',
        // Borde blanco tipo pegatina, como en las portadas actuales.
        filter: sticker
          ? 'drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 14px 22px rgba(0,0,0,.28))'
          : undefined,
        ...style,
      }}
    />
  );
};

/** Texto con emojis de Apple incrustados, y \n como salto de línea. */
export const Rich: React.FC<{ text: string; emojiSize?: number | string }> = ({ text, emojiSize }) => {
  const lines = text.split('\n');
  return (
    <>
      {lines.map((line, li) => (
        <React.Fragment key={li}>
          {li > 0 && <br />}
          {splitEmoji(line).map((c, i) =>
            c.type === 'emoji' ? <Emoji key={i} char={c.value} size={emojiSize} /> : <span key={i}>{c.value}</span>,
          )}
        </React.Fragment>
      ))}
    </>
  );
};
