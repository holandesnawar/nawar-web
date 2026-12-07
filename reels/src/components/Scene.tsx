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

/** Fondo con los dibujos de la marca y un zoom muy lento para que no se vea estático. */
export const Background: React.FC<{ theme: Theme; punchAt?: number }> = ({ theme, punchAt = 0 }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const drift = interpolate(frame, [0, durationInFrames], [1.0, 1.05]);
  const punch = interpolate(frame - punchAt * fps, [0, 9], [1.05, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill style={{ overflow: 'hidden', backgroundColor: theme === 'azul' ? C.azul : C.crema }}>
      <Img
        src={staticFile(`brand/bg-${theme}.jpg`)}
        style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${drift * punch})` }}
      />
    </AbsoluteFill>
  );
};

/** Destello blanco de las transiciones (suena el flash de cámara). */
export const Flash: React.FC<{ at: number[] }> = ({ at }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const o = Math.max(
    0,
    ...at.map((t) =>
      interpolate(frame - t * fps, [-3, 0, 7], [0, 0.92, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }),
    ),
  );
  return <AbsoluteFill style={{ backgroundColor: '#fff', opacity: o, pointerEvents: 'none' }} />;
};

/** Voz y efectos de sonido colocados en su segundo exacto. */
export const SoundTrack: React.FC<{ voices: VoiceCue[]; sfx: SfxCue[]; audio: AudioMap; music?: string | false }> = ({
  voices,
  sfx,
  audio,
  music = 'music/lofi-1.mp3',
}) => {
  const { fps, durationInFrames } = useVideoConfig();
  return (
    <>
      {music && (
        <Audio
          src={staticFile(music)}
          volume={(f) =>
            0.11 *
            interpolate(f, [0, 12, durationInFrames - 30, durationInFrames], [0, 1, 1, 0], {
              extrapolateLeft: 'clamp',
              extrapolateRight: 'clamp',
            })
          }
        />
      )}
      {voices.map((v) =>
        audio[v.key] ? (
          <Sequence key={`v-${v.key}`} from={Math.round(v.at * fps)} layout="none">
            <Audio src={staticFile(audio[v.key].src)} />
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

const Heart: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 100 100">
    <circle cx="50" cy="50" r="48" fill={C.corazon} stroke="#fff" strokeWidth="3" />
    <path
      d="M50 74 C 22 55, 24 34, 38 31 C 45 30, 49 35, 50 39 C 51 35, 55 30, 62 31 C 76 34, 78 55, 50 74 Z"
      fill="#fff"
    />
  </svg>
);

/** Corazones que suben por los lados, como en el cierre actual. */
export const Hearts: React.FC<{ from: number }> = ({ from }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - from * fps;
  if (local < 0) return null;
  return (
    <AbsoluteFill style={{ pointerEvents: 'none' }}>
      {Array.from({ length: 16 }).map((_, i) => {
        const side = i % 2 === 0 ? 'l' : 'r';
        const delay = random(`d${i}`) * 40;
        const t = local - delay;
        if (t < 0) return null;
        const speed = 9 + random(`s${i}`) * 7;
        const size = 70 + random(`z${i}`) * 70;
        const x0 = side === 'l' ? 10 + random(`x${i}`) * 170 : 1080 - 10 - size - random(`x${i}`) * 170;
        const y = 1950 - t * speed;
        const sway = Math.sin(t / 9 + i) * 18;
        const scale = interpolate(t, [0, 8], [0.3, 1], { extrapolateRight: 'clamp' });
        return (
          <div
            key={i}
            style={{ position: 'absolute', left: x0 + sway, top: y, transform: `scale(${scale})`, opacity: 0.95 }}
          >
            <Heart size={size} />
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

/** Cierre: avatar de la cuenta, corazones y las dos cintas de la llamada a la acción. */
export const Outro: React.FC<{ at: number; ctaIn: number; top: string; bottom: string; theme: Theme }> = ({
  at,
  ctaIn,
  top,
  bottom,
  theme,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - at * fps;
  if (local < 0) return null;
  const pop = spring({ frame: local, fps, config: { damping: 11, stiffness: 140 } });
  const band = (delay: number) =>
    spring({ frame: frame - (ctaIn + delay) * fps, fps, config: { damping: 14, stiffness: 120 } });
  const b1 = band(0);
  const b2 = band(0.12);
  return (
    <AbsoluteFill>
      <Background theme={theme} />
      <Hearts from={at + 0.1} />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ position: 'relative', top: -40, transform: `scale(${pop})` }}>
          <div
            style={{
              width: 360,
              height: 360,
              borderRadius: '50%',
              border: '16px solid #fff',
              overflow: 'hidden',
              boxShadow: '0 20px 60px rgba(0,0,0,.25)',
            }}
          >
            <Img src={staticFile('brand/avatar-nawar.png')} style={{ width: '100%', height: '100%' }} />
          </div>
        </div>
        <div style={{ position: 'absolute', top: 1110, width: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
          <div
            style={{
              fontFamily: FONT,
              fontWeight: 900,
              fontSize: 50,
              color: C.marino,
              background: C.celeste,
              padding: '10px 26px',
              transform: `translateX(${(1 - b1) * -900}px) rotate(-2.5deg)`,
            }}
          >
            {top}
          </div>
          <div
            style={{
              marginTop: 8,
              fontFamily: FONT,
              fontWeight: 900,
              fontSize: 50,
              color: '#fff',
              background: C.naranjaCinta,
              padding: '10px 26px',
              transform: `translateX(${(1 - b2) * 900}px) rotate(-2.5deg)`,
            }}
          >
            {bottom}
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
