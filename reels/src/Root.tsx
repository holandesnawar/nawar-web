import React from 'react';
import { Composition, Still } from 'remotion';
import { FPS, H, W } from './lib/brand';
import { listaTimeline } from './lib/timeline';
import { reels } from './registry';
import { Lista } from './templates/Lista';
import { Portada } from './templates/Portada';

export const RemotionRoot: React.FC = () => (
  <>
    {reels.map(({ spec, audio }) => {
      const timeline = listaTimeline(spec, audio);
      return (
        <React.Fragment key={spec.id}>
          <Composition
            id={spec.id}
            component={Lista}
            width={W}
            height={H}
            fps={FPS}
            durationInFrames={Math.ceil(timeline.duration * FPS)}
            defaultProps={{ spec, audio, timeline }}
          />
          <Still id={`${spec.id}-portada`} component={Portada} width={W} height={H} defaultProps={{ cover: spec.cover }} />
        </React.Fragment>
      );
    })}
  </>
);
