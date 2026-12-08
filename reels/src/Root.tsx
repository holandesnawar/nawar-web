import React from 'react';
import { Composition, Still } from 'remotion';
import { FPS, H, W } from './lib/brand';
import { chatTimeline } from './lib/chatTimeline';
import { erroresTimeline } from './lib/erroresTimeline';
import { listaTimeline } from './lib/timeline';
import { reels } from './registry';
import { Chat, ChatPortada } from './templates/Chat';
import { Errores } from './templates/Errores';
import { Lista } from './templates/Lista';
import { Portada } from './templates/Portada';

const frames = (seconds: number) => Math.ceil(seconds * FPS);

export const RemotionRoot: React.FC = () => (
  <>
    {reels.map(({ spec, audio }) => {
      let video: React.ReactNode;
      let cover: React.ReactNode;
      if (spec.template === 'chat') {
        const timeline = chatTimeline(spec, audio);
        video = (
          <Composition id={spec.id} component={Chat} width={W} height={H} fps={FPS}
            durationInFrames={frames(timeline.duration)} defaultProps={{ spec, audio, timeline }} />
        );
        cover = <Still id={`${spec.id}-portada`} component={ChatPortada} width={W} height={H} defaultProps={{ spec }} />;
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
          {cover ?? (
            <Still id={`${spec.id}-portada`} component={Portada} width={W} height={H}
              defaultProps={{ cover: (spec as Exclude<typeof spec, { template: 'chat' }>).cover }} />
          )}
        </React.Fragment>
      );
    })}
  </>
);
