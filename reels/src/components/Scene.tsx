import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  interpolate,
  random,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import { C, FONT } from '../lib/brand';
import type { SfxCue, VoiceCue } from '../lib/timeline';
import type { AudioMap, Theme } from '../lib/types';
import { Emoji } from './Text';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

/**
 * Fondo de la marca: azul limpio con una luz que se mueve detrás y viñeta en los bordes.
 * Con `doodles` salen los dibujos de los reels antiguos (dan aspecto de plantilla).
 */
export const Background: React.FC<{ theme: Theme; punchAt?: number[]; doodles?: boolean }> = ({
  theme,
  punchAt = [0],
  doodles = false,
}) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const drift = interpolate(frame, [0, durationInFrames], [1.02, 1.1]);
  const punch = punchAt.reduce(
    (acc, p) => acc * (frame >= p * fps ? interpolate(frame - p * fps, [0, 10], [1.06, 1], clamp) : 1),
    1,
  );
  const gx = 50 + Math.sin(t * 0.45) * 22;
  const gy = 38 + Math.cos(t * 0.33) * 14;
  const azul = theme === 'azul';
  return (
    <AbsoluteFill
      style={{
        overflow: 'hidden',
        background: azul
          ? `linear-gradient(165deg, #1559C8 0%, ${C.azul} 45%, #0B2F86 100%)`
          : C.crema,
      }}
    >
      {doodles ? (
        <Img
          src={staticFile(`brand/bg-${theme}.jpg`)}
          style={{
            width: '100%',
            height: '100%',
            objectFit: 'cover',
            transform: `scale(${drift * punch}) translateY(${Math.sin(t * 0.25) * 10}px)`,
            opacity: azul ? 0.9 : 1,
          }}
        />
      ) : (
        // Sin dibujos: un brillo grande que respira con los golpes
        <AbsoluteFill
          style={{
            transform: `scale(${drift * punch})`,
            background: azul
              ? 'radial-gradient(ellipse 60% 40% at 50% 42%, rgba(80,150,255,.45), rgba(0,0,0,0) 75%)'
              : 'radial-gradient(ellipse 60% 40% at 50% 42%, rgba(255,255,255,.7), rgba(0,0,0,0) 75%)',
          }}
        />
      )}
      <AbsoluteFill
        style={{
          background: azul
            ? `radial-gradient(900px 900px at ${gx}% ${gy}%, rgba(120,190,255,.38), rgba(60,120,255,0) 70%)`
            : `radial-gradient(900px 900px at ${gx}% ${gy}%, rgba(255,255,255,.55), rgba(255,255,255,0) 70%)`,
          mixBlendMode: 'screen',
        }}
      />
      <AbsoluteFill
        style={{
          background: azul
            ? 'radial-gradient(ellipse 85% 70% at 50% 45%, rgba(0,0,0,0) 55%, rgba(4,14,60,.55) 100%)'
            : 'radial-gradient(ellipse 85% 70% at 50% 45%, rgba(0,0,0,0) 60%, rgba(120,100,40,.18) 100%)',
        }}
      />
    </AbsoluteFill>
  );
};

/** Destello blanco de las transiciones (suena el flash de cámara). */
export const Flash: React.FC<{ at: number[] }> = ({ at }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = Math.max(0, ...at.map((t) => interpolate(frame - t * fps, [-2, 0, 8], [0, 0.95, 0], clamp)));
  return <AbsoluteFill style={{ backgroundColor: '#fff', opacity: o, pointerEvents: 'none' }} />;
};

/**
 * Voz, efectos en su segundo exacto y música muy baja que además se aparta
 * (baja todavía más) mientras habla la voz.
 */
export const SoundTrack: React.FC<{ voices: VoiceCue[]; sfx: SfxCue[]; audio: AudioMap; music?: string | false }> = ({
  voices,
  sfx,
  audio,
  music = 'music/lofi-1.mp3',
}) => {
  const { fps, durationInFrames } = useVideoConfig();
  const MUSIC = 0.035; // sin voz: fondo, casi ni se nota
  const DUCKED = 0.014; // con voz: muy por debajo
  const musicVolume = (f: number) => {
    const s = f / fps;
    // 0 = sin voz, 1 = voz; con rampas de 0,15 s para que no salte.
    const duck = Math.max(
      0,
      ...voices.map((v) => interpolate(s, [v.at - 0.15, v.at, v.end, v.end + 0.25], [0, 1, 1, 0], clamp)),
    );
    const fade = interpolate(f, [0, 10, durationInFrames - 30, durationInFrames], [0, 1, 1, 0], clamp);
    return (MUSIC + (DUCKED - MUSIC) * duck) * fade;
  };
  return (
    <>
      {music && <Audio src={staticFile(music)} volume={musicVolume} />}
      {voices.map((v) =>
        audio[v.key] ? (
          <Sequence
            key={`v-${v.key}`}
            from={Math.round(v.at * fps)}
            // Trozo de una toma larga: solo su parte.
            durationInFrames={audio[v.key].from !== undefined ? Math.max(1, Math.round(audio[v.key].duration * fps)) : undefined}
            layout="none"
          >
            <Audio
              src={staticFile(audio[v.key].src)}
              volume={audio[v.key].gain ?? 1}
              trimBefore={audio[v.key].from ? Math.round(audio[v.key].from! * fps) : undefined}
            />
          </Sequence>
        ) : null,
      )}
      {sfx.map((s, i) => (
        <Sequence
          key={`s-${i}`}
          from={Math.max(0, Math.round(s.at * fps))}
          durationInFrames={s.maxDuration ? Math.max(1, Math.round(s.maxDuration * fps)) : undefined}
          layout="none"
        >
          <Audio src={staticFile(`sfx/${s.name}.mp3`)} volume={s.volume} />
        </Sequence>
      ))}
    </>
  );
};

/** Corazones ❤️ que suben por los lados después de pulsar "Seguir". */
export const Hearts: React.FC<{ from: number }> = ({ from }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - from * fps;
  if (local < 0) return null;
  return (
    <AbsoluteFill style={{ pointerEvents: 'none' }}>
      {Array.from({ length: 18 }).map((_, i) => {
        const side = i % 2 === 0 ? 'l' : 'r';
        const delay = random(`d${i}`) * 30;
        const t = local - delay;
        if (t < 0) return null;
        const speed = 10 + random(`s${i}`) * 8;
        const size = 60 + random(`z${i}`) * 60;
        const x0 = side === 'l' ? 20 + random(`x${i}`) * 160 : 1080 - 20 - size - random(`x${i}`) * 160;
        const y = 1800 - t * speed;
        const sway = Math.sin(t / 9 + i) * 20;
        const scale = interpolate(t, [0, 8], [0.3, 1], clamp);
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: x0 + sway,
              top: y,
              transform: `scale(${scale}) rotate(${(random(`r${i}`) - 0.5) * 30}deg)`,
              opacity: interpolate(y, [200, 500], [0, 1], clamp),
            }}
          >
            <Emoji char="❤️" size={size} style={{ verticalAlign: 'top' }} />
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

/** Cinta de color girada, como las del cierre de los reels actuales. */
const Band: React.FC<{ text: string; bg: string; color: string; progress: number; from: 1 | -1 }> = ({
  text,
  bg,
  color,
  progress,
  from,
}) => (
  <div
    style={{
      fontFamily: FONT,
      fontWeight: 900,
      fontSize: 56,
      letterSpacing: -0.5,
      color,
      background: bg,
      padding: '12px 30px 16px',
      borderRadius: 10,
      boxShadow: '0 14px 30px rgba(0,0,0,.22)',
      transform: `translateX(${(1 - progress) * 1000 * from}px) rotate(-2.5deg)`,
    }}
  >
    {text}
  </div>
);

/**
 * Cierre: las dos cintas de la llamada a la acción y la tarjeta del perfil de Instagram.
 * Un dedo pulsa "Seguir", el botón pasa a "Siguiendo" y suena la campana.
 */
export const Outro: React.FC<{
  at: number;
  ctaIn: number;
  cardIn: number;
  tap: number;
  top: string;
  bottom: string;
  theme: Theme;
}> = ({ at, ctaIn, cardIn, tap, top, bottom, theme }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame < at * fps) return null;
  const sp = (t: number, config = { damping: 14, stiffness: 130 }) => spring({ frame: frame - t * fps, fps, config });
  const b1 = sp(ctaIn);
  const b2 = sp(ctaIn + 0.12);
  const card = sp(cardIn, { damping: 13, stiffness: 120 });
  const tapF = frame - tap * fps;
  // Dedo: entra 0,7 s antes, pulsa y se va.
  const hand = interpolate(tapF, [-21, -4], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  const press = interpolate(tapF, [-4, 0, 5], [0, 1, 0], clamp);
  const handOut = interpolate(tapF, [12, 24], [0, 1], clamp);
  const followed = tapF >= 0;
  const ripple = interpolate(tapF, [0, 14], [0, 1], clamp);

  return (
    <AbsoluteFill>
      <Background theme={theme} punchAt={[at, tap]} />
      <Hearts from={tap + 0.05} />
      <div style={{ position: 'absolute', top: 440, width: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6 }}>
        <Band text={top} bg={C.celeste} color={C.marino} progress={b1} from={-1} />
        <Band text={bottom} bg={C.marino} color="#fff" progress={b2} from={1} />
      </div>
      <div
        style={{
          position: 'absolute',
          top: 790,
          left: 150,
          width: 780,
          borderRadius: 56,
          background: 'rgba(255,255,255,.97)',
          boxShadow: '0 40px 90px rgba(3,15,70,.45), 0 0 0 1px rgba(255,255,255,.6)',
          padding: '56px 56px 52px',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          fontFamily: FONT,
          transform: `translateY(${(1 - card) * 260}px) scale(${0.85 + 0.15 * card})`,
          opacity: Math.min(1, card * 1.5),
        }}
      >
        <div
          style={{
            width: 236,
            height: 236,
            borderRadius: '50%',
            padding: 9,
            background: 'conic-gradient(from 210deg, #FEDA75, #FA7E1E, #D62976, #962FBF, #4F5BD5, #FEDA75)',
          }}
        >
          <div style={{ width: '100%', height: '100%', borderRadius: '50%', padding: 7, background: '#fff' }}>
            <Img src={staticFile('brand/avatar-nawar.png')} style={{ width: '100%', height: '100%', borderRadius: '50%' }} />
          </div>
        </div>
        <div style={{ marginTop: 26, fontSize: 54, fontWeight: 800, color: '#111', letterSpacing: -0.6 }}>Holandés Nawar</div>
        <div style={{ marginTop: 4, fontSize: 36, fontWeight: 500, color: '#8E8E93' }}>@holandes.nawar</div>
        <div style={{ marginTop: 14, fontSize: 34, fontWeight: 600, color: '#3A3A3C', textAlign: 'center', lineHeight: 1.3 }}>
          Aprende neerlandés desde el español 🇳🇱
        </div>
        <div style={{ position: 'relative', marginTop: 40, width: '100%' }}>
          <div
            style={{
              height: 108,
              borderRadius: 26,
              background: followed ? C.iosGris : C.iosAzul,
              color: followed ? '#111' : '#fff',
              fontSize: 44,
              fontWeight: 700,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: 14,
              transform: `scale(${1 - 0.05 * press})`,
              overflow: 'hidden',
              position: 'relative',
            }}
          >
            {followed ? 'Siguiendo ✓' : 'Seguir'}
            {followed && ripple < 1 && (
              <div
                style={{
                  position: 'absolute',
                  left: '50%',
                  top: '50%',
                  width: 900,
                  height: 900,
                  marginLeft: -450,
                  marginTop: -450,
                  borderRadius: '50%',
                  background: C.iosAzul,
                  opacity: 0.35 * (1 - ripple),
                  transform: `scale(${ripple})`,
                }}
              />
            )}
          </div>
        </div>
      </div>
      {hand > 0 && handOut < 1 && (
        <div
          style={{
            position: 'absolute',
            left: interpolate(hand, [0, 1], [900, 560]),
            top: interpolate(hand, [0, 1], [1780, 1465]) + handOut * 300,
            transform: `scale(${1 - 0.12 * press}) rotate(-12deg)`,
            opacity: 1 - handOut,
          }}
        >
          <Emoji char="👆🏻" size={150} style={{ verticalAlign: 'top', filter: 'drop-shadow(0 12px 18px rgba(0,0,0,.3))' }} />
        </div>
      )}
    </AbsoluteFill>
  );
};
