// Logo nuevo de Holandés Nawar (marca/logo/01-principal en main): versión clara para fondos
// oscuros (azul) y versión oscura para fondos claros (crema). Proporción 1200×313.
export const LOGO_RATIO = 1200 / 313;
export const logoSrc = (theme: 'azul' | 'crema' = 'azul') =>
  theme === 'crema' ? 'brand/logo-holandes-nawar-claro.png' : 'brand/logo-holandes-nawar-oscuro.png';
export const LOGO_SHADOW = 'drop-shadow(0 8px 18px rgba(0,10,60,.28))';
