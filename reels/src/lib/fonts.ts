import { continueRender, delayRender, staticFile } from 'remotion';

const WEIGHTS: Array<[string, number]> = [
  ['Inter-Regular.otf', 400],
  ['Inter-Medium.otf', 500],
  ['Inter-SemiBold.otf', 600],
  ['Inter-Bold.otf', 700],
  ['Inter-ExtraBold.otf', 800],
  ['Inter-Black.otf', 900],
];

let loaded = false;

export const loadFonts = () => {
  if (loaded || typeof document === 'undefined') return;
  loaded = true;
  const handle = delayRender('Cargando Inter');
  Promise.all(
    WEIGHTS.map(([file, weight]) => {
      const face = new FontFace('Inter', `url(${staticFile(`fonts/${file}`)})`, { weight: String(weight) });
      return face.load().then((f) => {
        document.fonts.add(f);
      });
    }),
  )
    .then(() => continueRender(handle))
    .catch((err) => {
      console.error(err);
      continueRender(handle);
    });
};
