// Portada del reel (1080×1920), con el mismo esquema que las de la carpeta PORTADAS - REELS:
// foto de fondo con velo de color, logo arriba, título + cápsula + subtítulo, emojis pegatina
// y el @ abajo.
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { Emoji, Rich } from '../components/Text';
import { C, FONT } from '../lib/brand';
import { loadFonts } from '../lib/fonts';
import type { CoverLine, CoverSpec } from '../lib/types';

loadFonts();

const lineStyle = (style: CoverLine['style'], theme: CoverSpec['theme']): React.CSSProperties => {
  const ink = theme === 'azul' ? '#fff' : C.azul;
  switch (style) {
    case 'title':
      return { fontSize: 78, fontWeight: 800, color: ink, letterSpacing: -1 };
    case 'acento':
      return { fontSize: 78, fontWeight: 800, color: C.naranjaCinta, letterSpacing: -1 };
    case 'naranja':
      return {
        fontSize: 70,
        fontWeight: 800,
        color: '#fff',
        background: C.naranjaCinta,
        borderRadius: 22,
        padding: '6px 28px 12px',
        letterSpacing: -0.5,
      };
    case 'celeste':
      return {
        fontSize: 60,
        fontWeight: 800,
        color: C.azul,
        background: C.celeste,
        borderRadius: 18,
        padding: '6px 24px 10px',
      };
    case 'sub':
      return { fontSize: 60, fontWeight: 600, color: ink, letterSpacing: -0.5 };
  }
};

export const Portada: React.FC<{ cover: CoverSpec }> = ({ cover }) => {
  const azul = cover.theme === 'azul';
  const align = cover.align ?? 'center';
  return (
    <AbsoluteFill style={{ backgroundColor: azul ? C.azul : C.crema, fontFamily: FONT }}>
      <Img
        src={staticFile(cover.photo)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          objectPosition: cover.photoPosition ?? 'center',
          filter: 'blur(2px) saturate(0.9)',
          transform: 'scale(1.03)',
        }}
      />
      <AbsoluteFill
        style={{
          background: azul
            ? 'linear-gradient(170deg, rgba(25,80,200,.80) 0%, rgba(13,60,170,.86) 45%, rgba(20,30,150,.93) 100%)'
            : 'linear-gradient(180deg, rgba(253,248,225,.86), rgba(253,248,225,.80))',
        }}
      />
      <Img
        src={staticFile('brand/logo-nawar.webp')}
        style={{
          position: 'absolute',
          top: 375,
          left: (1080 - 240) / 2,
          width: 240,
          filter:
            'drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff)',
        }}
      />
      <AbsoluteFill
        style={{
          justifyContent: 'center',
          alignItems: align === 'left' ? 'flex-start' : 'center',
          padding: '0 100px',
          top: -10,
        }}
      >
        <div
          style={{
            display: 'flex',
            flexDirection: 'column',
            alignItems: align === 'left' ? 'flex-start' : 'center',
            textAlign: align,
            gap: 18,
            lineHeight: 1.12,
          }}
        >
          {cover.lines.map((l, i) => (
            <div key={i} style={lineStyle(l.style, cover.theme)}>
              <Rich text={l.text} />
            </div>
          ))}
        </div>
      </AbsoluteFill>
      {(cover.emojis ?? []).map((e, i) => {
        const size = e.size ?? 150;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: e.x - size / 2,
              top: e.y - size / 2,
              transform: `rotate(${e.rotate ?? 0}deg)`,
            }}
          >
            <Emoji char={e.char} size={size} sticker style={{ verticalAlign: 'top' }} />
          </div>
        );
      })}
      <div style={{ position: 'absolute', top: 1500, left: 0, right: 0, display: 'flex', justifyContent: 'center' }}>
        <div
          style={{
            border: `3px solid ${azul ? 'rgba(255,255,255,.85)' : C.azul}`,
            color: azul ? '#fff' : C.azul,
            borderRadius: 60,
            padding: '12px 46px 16px',
            fontSize: 46,
            fontWeight: 400,
            fontFamily: FONT,
          }}
        >
          @holandes.nawar
        </div>
      </div>
    </AbsoluteFill>
  );
};
