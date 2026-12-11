import { continueRender, delayRender, staticFile } from 'remotion';

// SF Pro Display: primero la del sistema (Mac) y si no, los .otf de public/fonts/sf/.
const SF: Array<[string, string, number]> = [
  ['SF-Pro-Display-Medium.otf', 'SFProDisplay-Medium', 500],
  ['SF-Pro-Display-Semibold.otf', 'SFProDisplay-Semibold', 600],
  ['SF-Pro-Display-Bold.otf', 'SFProDisplay-Bold', 700],
  ['SF-Pro-Display-Heavy.otf', 'SFProDisplay-Heavy', 800],
  ['SF-Pro-Display-Black.otf', 'SFProDisplay-Black', 900],
];

const INTER: Array<[string, number]> = [
  ['Inter-Regular.otf', 400],
  ['Inter-Medium.otf', 500],
  ['Inter-SemiBold.otf', 600],
  ['Inter-Bold.otf', 700],
  ['Inter-ExtraBold.otf', 800],
  ['Inter-Black.otf', 900],
];

const QUOTES = '“”‘’„«»'.split('').map((c) => `U+${c.codePointAt(0)!.toString(16)}`).join(', ');

let loaded = false;

export const loadFonts = () => {
  if (loaded || typeof document === 'undefined') return;
  loaded = true;
  const faces: FontFace[] = [
    ...SF.map(
      ([file, ps, weight]) =>
        new FontFace('Nawar SF', `local("${ps}"), url(${staticFile(`fonts/sf/${file}`)})`, { weight: String(weight) }),
    ),
    ...INTER.map(([file, weight]) => new FontFace('Inter', `url(${staticFile(`fonts/${file}`)})`, { weight: String(weight) })),
    new FontFace('Nawar Comillas', `url(${staticFile('fonts/OpenSauceSans-Bold.woff2')})`, {
      weight: '400 750',
      unicodeRange: QUOTES,
    }),
    new FontFace('Nawar Comillas', `url(${staticFile('fonts/OpenSauceSans-Black.woff2')})`, {
      weight: '751 1000',
      unicodeRange: QUOTES,
    }),
  ];
  const handle = delayRender('Cargando fuentes');
  Promise.allSettled(
    faces.map((f) =>
      f.load().then((ok) => {
        document.fonts.add(ok);
      }),
    ),
  ).then((r) => {
    if (r.slice(0, SF.length).some((x) => x.status === 'rejected')) {
      console.warn('SF Pro no encontrada: se usa Inter. Ver README (public/fonts/sf/).');
    }
    continueRender(handle);
  });
};
