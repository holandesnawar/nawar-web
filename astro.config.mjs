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
      // Lo que queremos en Google, y nada más (27/12/2026). Lo demás (embudos,
      // guías, empresas, legales, pruebas, la web anterior…) va con noindex: una
      // página nueva solo entra aquí si se quiere indexar.
      filter: (page) => {
        const ruta = new URL(page).pathname.replace(/\/+$/, '') || '/'
        return ['/', '/formacion', '/nuestra-vision', '/blog', '/contacto'].includes(ruta) || ruta.startsWith('/blog/')
      },
      // Sin barra final, como la canónica de cada página.
      serialize: (item) => ({ ...item, url: item.url.replace(/(?<=\.com\/.+)\/+$/, '') }),
    }),
  ],
})
