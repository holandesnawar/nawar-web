import { defineConfig } from 'astro/config'
import react from '@astrojs/react'
import vercel from '@astrojs/vercel'
import tailwindcss from '@tailwindcss/vite'
import sitemap from '@astrojs/sitemap'
import { REDIRECCIONES } from './src/lib/redirecciones.ts'
import subdominios from './src/lib/integracionSubdominios.ts'

export default defineConfig({
  site: 'https://www.holandesnawar.com',
  output: 'server',
  adapter: vercel(),

  // Las redirecciones fijas viven en src/lib/redirecciones.ts, que también
  // las enseña /api/paginas al panel de la escuela. Las nuevas se crean desde
  // el panel y no pasan por aquí (ver src/pages/[...slug].astro).
  redirects: REDIRECCIONES,
  vite: {
    plugins: [tailwindcss()],
  },
  integrations: [
    react(),
    // blackfriday.holandesnawar.com → /black-friday (ver el archivo). Tiene
    // que ir DESPUÉS del adaptador, que es quien escribe config.json; Astro
    // pone el adaptador el primero, así que vale en cualquier sitio de aquí.
    subdominios(),
    sitemap({
      // Sólo indexamos home, /nuestra-vision, /blog, /blog/*, /guia/*
      // El resto (contacto, acceso, lista-de-espera, legales, admin, api,
      // landings de venta) NO se incluye
      filter: (page) =>
        !page.includes('/api/') &&
        // Todas las landings de venta de un tirón, con el guion incluido
        // para no cazar nada más. Antes ponía "/formacion-a0-a1" y se
        // quedaba corto dos veces: al renombrar la landing y al aparecer
        // /formacion-nawar-a0-a1, que lleva "nawar" en medio y no
        // contiene esa cadena. Cubre las tres que hay y las que vengan:
        //   /formacion-a0-a1  ·  /formacion-a0-a1-sept-ads
        //   /formacion-nawar-a0-a1
        // (gracias-pre-formacion no empieza por "/formacion-", así que
        //  no le afecta.)
        !page.includes('/formacion-') &&
        // Las páginas en pruebas y el embudo de admisión van con noindex:
        // en el sitemap le diríamos lo contrario a Google (07/10).
        !page.includes('/formacion/') &&
        !page.includes('/proceso-de-admision') &&
        !page.includes('/proceso-agendar') &&
        !page.includes('/v4/') &&
        // Páginas de pruebas internas (las que empiezan por /zz-, 20/12/2026).
        !page.includes('/zz-') &&
        // El embudo de Black Friday (29/10): ebook, landing y formulario,
        // solo por enlace y con noindex.
        !page.includes('/black-friday') &&
        // Las guías SÍ se indexan, pero su variante de anuncios no: lleva
        // noindex y la canónica apuntando a la original. Estando además en
        // el sitemap le decíamos a Google dos cosas contrarias —"indexa
        // esto" y "no indexes esto"—, y la que gana no la elegimos
        // nosotros. Casa /guia/<lo-que-sea>-a y todo lo que cuelgue de
        // ella (su página de gracias), sin tocar la original, que no
        // termina en "-a".
        !/\/guia\/[a-z0-9-]+-a(\/|$)/.test(page) &&
        // Y las páginas de gracias, que también van con noindex. Se casa el
        // segmento entero ("…/gracias/" o "…/gracias") y no la palabra
        // suelta, para no llevarse por delante /gracias-pre-formacion.
        !/\/gracias\/?$/.test(page) &&
        !page.includes('/admin/') &&
        !page.includes('/acceso') &&
        !page.includes('/contacto') &&
        !page.includes('/lista-de-espera') &&
        // Las matrículas y sus páginas de gracias son embudo, no
        // captación. La de siempre no llegaba aquí porque se renderiza
        // en servidor, pero la de anuncios sí es estática y entraría.
        !page.includes('/matricula') &&
        !page.includes('/cookies') &&
        !page.includes('/politica-de-privacidad') &&
        !page.includes('/terminos-y-condiciones') &&
        !page.includes('/condiciones-de-contratacion'),
    }),
  ],
})
