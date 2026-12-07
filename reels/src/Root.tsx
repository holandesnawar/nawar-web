import React from 'react';
import { Composition, Still } from 'remotion';
import { FPS, H, W } from './lib/brand';
import { erroresTimeline } from './lib/erroresTimeline';
import { listaTimeline } from './lib/timeline';
import { reels } from './registry';
import { Errores } from './templates/Errores';
import { Lista } from './templates/Lista';
import { Portada } from './templates/Portada';

export const RemotionRoot: React.FC = () => (
  <>
    {reels.map(({ spec, audio }) => {
      const video =
        spec.template === 'errores' ? (
          (() => {
            const timeline = erroresTimeline(spec, audio);
            return (
              <Composition
                id={spec.id}
                component={Errores}
                width={W}
                height={H}
                fps={FPS}
                durationInFrames={Math.ceil(timeline.duration * FPS)}
                defaultProps={{ spec, audio, timeline }}
              />
            );
          })()
        ) : (
          (() => {
            const timeline = listaTimeline(spec, audio);
            return (
              <Composition
                id={spec.id}
                component={Lista}
                width={W}
                height={H}
                fps={FPS}
                durationInFrames={Math.ceil(timeline.duration * FPS)}
                defaultProps={{ spec, audio, timeline }}
              />
            );
          })()
        );
      return (
        <React.Fragment key={spec.id}>
          {video}
          <Still id={`${spec.id}-portada`} component={Portada} width={W} height={H} defaultProps={{ cover: spec.cover }} />
        </React.Fragment>
      );
    })}
  </>
);
