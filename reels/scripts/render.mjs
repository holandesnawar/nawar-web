// Renderiza el vídeo (mp4) y la portada (png) de uno o varios reels en out/.
// Uso: node scripts/render.mjs [id-del-reel ...]   (sin id renderiza todos)
// Opcional: REMOTION_BROWSER=/ruta/a/chrome-headless-shell para usar un navegador ya instalado.

import { bundle } from '@remotion/bundler';
import { renderMedia, renderStill, selectComposition, getCompositions } from '@remotion/renderer';
import { mkdirSync, renameSync, rmSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const OUT = join(ROOT, 'out');
mkdirSync(OUT, { recursive: true });

const ffmpeg = (args) =>
  spawnSync('npx', ['remotion', 'ffmpeg', '-hide_banner', ...args], { cwd: ROOT, encoding: 'utf8', shell: process.platform === 'win32' });

function normalize(input, output) {
  const target = 'I=-14:TP=-1.5:LRA=11';
  const pass1 = ffmpeg(['-i', input, '-vn', '-af', `loudnorm=${target}:print_format=json`, '-f', 'null', '-']);
  const json = (pass1.stderr || '').match(/\{[^{}]*"input_i"[^{}]*\}/);
  if (!json) return false;
  const m = JSON.parse(json[0]);
  const af = `loudnorm=${target}:measured_I=${m.input_i}:measured_TP=${m.input_tp}:measured_LRA=${m.input_lra}:measured_thresh=${m.input_thresh}:offset=${m.target_offset}:linear=true`;
  const pass2 = ffmpeg(['-y', '-v', 'error', '-i', input, '-c:v', 'copy', '-af', af, '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', output]);
  if (pass2.status !== 0) console.error(pass2.stderr);
  return pass2.status === 0;
}

const browserExecutable = process.env.REMOTION_BROWSER || null;
const serveUrl = await bundle({ entryPoint: join(ROOT, 'src/index.ts') });
const all = await getCompositions(serveUrl, { browserExecutable });
const wanted = process.argv.slice(2);
const ids = all.map((c) => c.id).filter((id) => !id.endsWith('-portada') && (!wanted.length || wanted.includes(id)));

for (const id of ids) {
  const video = await selectComposition({ serveUrl, id, browserExecutable });
  const file = join(OUT, `${id}.mp4`);
  const raw = join(OUT, `${id}.raw.mp4`);
  let last = -1;
  await renderMedia({
    composition: video,
    serveUrl,
    codec: 'h264',
    crf: 16,
    audioBitrate: '192k',
    outputLocation: raw,
    browserExecutable,
    onProgress: ({ progress }) => {
      const p = Math.floor(progress * 10);
      if (p !== last) process.stdout.write(`\r  ${id}: ${p * 10}%`), (last = p);
    },
  });
  // Volumen estándar de Instagram (-14 LUFS, en dos pasadas) sin recodificar el vídeo.
  if (normalize(raw, file)) rmSync(raw);
  else {
    console.warn('\n  (no se pudo normalizar el volumen; se deja el audio tal cual)');
    renameSync(raw, file);
  }
  console.log(`\n✔ ${file} (${(video.durationInFrames / video.fps).toFixed(1)} s)`);

  if (!all.some((c) => c.id === `${id}-portada`)) {
    console.log('  (sin portada todavía)');
    continue;
  }
  const still = await selectComposition({ serveUrl, id: `${id}-portada`, browserExecutable });
  const png = join(OUT, `${id}-portada.png`);
  await renderStill({ composition: still, serveUrl, output: png, browserExecutable, imageFormat: 'png' });
  console.log(`✔ ${png}`);
}
