import React from 'react';
import { Composition, Still } from 'remotion';
import { FPS, H, W } from './lib/brand';
import { chatTimeline } from './lib/chatTimeline';
import { flashTimeline } from './lib/flashTimeline';
import { piezasTimeline } from './lib/piezasTimeline';
import { propositosTimeline } from './lib/propositosTimeline';
import { erroresTimeline } from './lib/erroresTimeline';
import { listaTimeline } from './lib/timeline';
import { reels } from './registry';
import { Chat, ChatPortada } from './templates/Chat';
import { Errores } from './templates/Errores';
import { FlashCards } from './templates/FlashCards';
import { Lista } from './templates/Lista';
import { Piezas } from './templates/Piezas';
import { Portada } from './templates/Portada';
import { Propositos } from './templates/Propositos';

const frames = (seconds: number) => Math.ceil(seconds * FPS);

export const RemotionRoot: React.FC = () => (
  <>
    {reels.map(({ spec, audio }) => {
      let video: React.ReactNode;
      let cover: React.ReactNode;
      if (spec.template === 'piezas') {
        const timeline = piezasTimeline(spec, audio);
        video = (
          <Composition id={spec.id} component={Piezas} width={W} height={H} fps={FPS}
            durationInFrames={frames(timeline.duration)} defaultProps={{ spec, audio, timeline }} />
        );
        cover = spec.cover ? (
          <Still id={`${spec.id}-portada`} component={Portada} width={W} height={H} defaultProps={{ cover: spec.cover }} />
        ) : null;
      } else if (spec.template === 'flash') {
        const timeline = flashTimeline(spec, audio);
        video = (
          <Composition id={spec.id} component={FlashCards} width={W} height={H} fps={FPS}
            durationInFrames={frames(timeline.duration)} defaultProps={{ spec, audio, timeline }} />
        );
        // Portada: cuando se apruebe el vídeo (si el JSON no trae "cover", no se genera).
        cover = spec.cover ? (
          <Still id={`${spec.id}-portada`} component={Portada} width={W} height={H} defaultProps={{ cover: spec.cover }} />
        ) : null;
      } else if (spec.template === 'chat') {
        const timeline = chatTimeline(spec, audio);
        video = (
          <Composition id={spec.id} component={Chat} width={W} height={H} fps={FPS}
            durationInFrames={frames(timeline.duration)} defaultProps={{ spec, audio, timeline }} />
        );
        cover = spec.cover ? (
          <Still id={`${spec.id}-portada`} component={ChatPortada} width={W} height={H} defaultProps={{ spec }} />
        ) : null;
      } else if (spec.template === 'propositos') {
        const timeline = propositosTimeline(spec, audio);
        video = (
          <Composition id={spec.id} component={Propositos} width={W} height={H} fps={FPS}
            durationInFrames={frames(timeline.duration)} defaultProps={{ spec, audio, timeline }} />
        );
        cover = spec.cover ? (
          <Still id={`${spec.id}-portada`} component={Portada} width={W} height={H} defaultProps={{ cover: spec.cover }} />
        ) : null;
      } else if (spec.template === 'errores') {
        const timeline = erroresTimeline(spec, audio);
        video = (
          <Composition id={spec.id} component={Errores} width={W} height={H} fps={FPS}
            durationInFrames={frames(timeline.duration)} defaultProps={{ spec, audio, timeline }} />
        );
      } else {
        const timeline = listaTimeline(spec, audio);
        video = (
          <Composition id={spec.id} component={Lista} width={W} height={H} fps={FPS}
            durationInFrames={frames(timeline.duration)} defaultProps={{ spec, audio, timeline }} />
        );
      }
      return (
        <React.Fragment key={spec.id}>
          {video}
          {cover !== undefined
            ? cover
            : 'cover' in spec && spec.cover && (
                <Still id={`${spec.id}-portada`} component={Portada} width={W} height={H}
                  defaultProps={{ cover: spec.cover as import('./lib/types').CoverSpec }} />
              )}
        </React.Fragment>
      );
    })}
  </>
);
