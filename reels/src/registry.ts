// Carga todos los reels de src/reels/*.json y el audio generado en src/generated/*.audio.json.
import type { AudioMap, ReelSpec } from './lib/types';

declare const require: {
  context: (dir: string, deep: boolean, re: RegExp) => { keys: () => string[]; (k: string): unknown };
};

const specs = require.context('./reels', false, /\.json$/);
const audios = require.context('./generated', false, /\.audio\.json$/);

const audioById: Record<string, AudioMap> = {};
for (const k of audios.keys()) {
  const id = k.replace('./', '').replace('.audio.json', '');
  audioById[id] = audios(k) as AudioMap;
}

export const reels: Array<{ spec: ReelSpec; audio: AudioMap }> = specs
  .keys()
  .filter((k) => !k.startsWith('reels/'))
  .map((k) => {
    const spec = specs(k) as ReelSpec;
    return { spec, audio: audioById[spec.id] ?? {} };
  });
