// Portada del reel (1080×1920), con el mismo esquema que las de la carpeta PORTADAS - REELS:
// foto de fondo con velo de color, logo arriba, título + cápsula + subtítulo, emojis pegatina
// y el @ abajo.
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { Emoji, Rich } from '../components/Text';
import { C, FONT } from '../lib/brand';
import { loadFonts } from '../lib/fonts';
import type { CoverLine, CoverSpec } from '../lib/types';
import { LOGO_SHADOW, logoSrc } from '../lib/logo';
import { AuroraBackground, ConfettiBackground } from './Propositos';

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
      return { fontSize: 58, fontWeight: 500, color: ink, letterSpacing: -0.3 };
  }
};

export const Portada: React.FC<{ cover: CoverSpec }> = ({ cover }) => {
  const azul = cover.theme === 'azul';
  const align = cover.align ?? 'center';
  return (
    <AbsoluteFill style={{ backgroundColor: azul ? C.azul : C.crema, fontFamily: FONT }}>
      {cover.bg === 'aurora' ? (
        <AuroraBackground />
      ) : cover.bg === 'confeti' ? (
        <ConfettiBackground />
      ) : cover.photo ? (
        <>
          <Img
            src={staticFile(cover.photo)}
            style={{
              width: '100%',
              height: '100%',
              objectFit: 'cover',
              objectPosition: cover.photoPosition ?? 'center',
              filter: cover.photoFilter ?? 'saturate(0.95)',
              transform: 'scale(1.03)',
            }}
          />
          <AbsoluteFill
            style={{
              background: azul
                ? 'linear-gradient(170deg, rgba(25,80,200,.68) 0%, rgba(13,60,170,.80) 45%, rgba(20,30,150,.92) 100%)'
                : 'linear-gradient(180deg, rgba(253,248,225,.80), rgba(253,248,225,.74))',
            }}
          />
        </>
      ) : (
        // Sin foto: el fondo de dibujos de la marca, con luz en el centro.
        <>
          <Img src={staticFile(`brand/bg-${cover.theme}.jpg`)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
          <AbsoluteFill
            style={{
              background: azul
                ? 'radial-gradient(ellipse 70% 45% at 50% 45%, rgba(120,190,255,.30), rgba(0,0,0,0) 70%), radial-gradient(ellipse 90% 75% at 50% 45%, rgba(0,0,0,0) 55%, rgba(4,14,60,.5) 100%)'
                : 'radial-gradient(ellipse 90% 75% at 50% 45%, rgba(255,255,255,.4), rgba(0,0,0,0) 70%)',
            }}
          />
        </>
      )}
      <Img
        src={staticFile(logoSrc(cover.theme))}
        style={{
          position: 'absolute',
          top: cover.logoWidth ? 360 : 375,
          left: (1080 - (cover.logoWidth ?? 334)) / 2,
          width: cover.logoWidth ?? 334,
          filter: LOGO_SHADOW,
        }}
      />
      <AbsoluteFill
        style={{
          justifyContent: cover.compare ? 'flex-start' : 'center',
          alignItems: align === 'left' ? 'flex-start' : 'center',
          padding: cover.compare ? '585px 90px 0' : '0 100px',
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
            zoom: cover.scale ?? 1,
          }}
        >
          {cover.lines.map((l, i) => (
            <div key={i} style={lineStyle(l.style, cover.theme)}>
              <Rich text={l.text} />
            </div>
          ))}
        </div>
      </AbsoluteFill>
      {cover.compare && (
        <div style={{ position: 'absolute', top: 1015, left: 110, width: 860, display: 'flex', flexDirection: 'column', gap: 26 }}>
          {[
            { text: cover.compare.wrong, label: 'Así no', mark: '❌', bg: '#fff', strike: true },
            { text: cover.compare.right, label: 'Así sí', mark: '✅', bg: C.celeste, strike: false },
          ].map((c) => (
            <div
              key={c.label}
              style={{
                height: 170,
                borderRadius: 36,
                background: c.bg,
                border: c.strike ? 'none' : '5px solid #fff',
                boxShadow: '0 20px 44px rgba(0,8,50,.32)',
                display: 'flex',
                alignItems: 'center',
                gap: 26,
                padding: '0 38px',
                boxSizing: 'border-box',
                transform: c.strike ? 'rotate(-1.2deg) scale(.97)' : 'none',
              }}
            >
              <Emoji char={c.mark} size={76} style={{ verticalAlign: 'middle', flexShrink: 0 }} />
              <div>
                <div
                  style={{
                    color: c.strike ? '#FF453A' : C.marino,
                    fontSize: 28,
                    fontWeight: 800,
                    letterSpacing: 1.5,
                    textTransform: 'uppercase',
                    opacity: c.strike ? 1 : 0.75,
                  }}
                >
                  {c.label}
                </div>
                <div
                  style={{
                    position: 'relative',
                    display: 'inline-block',
                    color: C.marino,
                    fontSize: 60,
                    fontWeight: c.strike ? 700 : 900,
                    letterSpacing: -1,
                    opacity: c.strike ? 0.8 : 1,
                  }}
                >
                  {c.text}
                  {c.strike && (
                    <div
                      style={{
                        position: 'absolute',
                        left: -6,
                        right: -6,
                        top: '52%',
                        height: 8,
                        borderRadius: 4,
                        background: '#FF453A',
                        transform: 'rotate(-2deg)',
                      }}
                    />
                  )}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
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
            fontSize: 42,
            fontWeight: 500,
            fontFamily: FONT,
          }}
        >
          @holandes.nawar
        </div>
      </div>
    </AbsoluteFill>
  );
};
