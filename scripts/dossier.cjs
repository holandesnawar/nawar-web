// Hace el PDF del dossier (public/dossier/) desde /zz-marca-q7x3k9/dossier.
//   npx astro build
//   (cd .vercel/output/static && python3 -m http.server 4417)
//   node scripts/dossier.cjs http://localhost:4417
// y otro `astro build` para que entre en la web. Si cambia el número de hojas,
// cambiar DOSSIER_PAGINAS en src/lib/homeV2.ts.
const { chromium } = require('playwright')
const { execFileSync } = require('child_process')
const path = require('path')
const base = process.argv[2] || 'http://localhost:4417'
const sale = path.join(__dirname, '..', 'public', 'dossier')
;(async () => {
  const b = await chromium.launch()
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5 })
  await p.goto(`${base}/zz-marca-q7x3k9/dossier/`, { waitUntil: 'networkidle' })
  await p.evaluate(() => document.fonts.ready)
  const hojas = await p.$$('.h')
  // Avisa si algún texto se sale de su hoja o pisa el pie.
  const mal = await p.evaluate(() => [...document.querySelectorAll('.h')].flatMap((h, i) => {
    const r = h.getBoundingClientRect()
    return [...h.querySelectorAll('p,li,td,dd,b,span')].filter((e) => { const q = e.getBoundingClientRect(); return q.bottom > r.bottom - 60 || q.right > r.right - 30 }).map((e) => `hoja ${i + 1}: ${e.textContent.slice(0, 50)}`)
  }))
  console.log(hojas.length, 'hojas', mal)
  await p.pdf({ path: path.join(sale, 'dossier-formacion-nawar-a0-a1.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true, outline: true })
  for (const n of [1, 3]) {
    const png = `/tmp/dossier-${n}.png`
    await hojas[n - 1].screenshot({ path: png })
    execFileSync('convert', [png, '-resize', '960x', '-quality', '86', path.join(sale, `pagina-${n}.webp`)])
  }
  await b.close()
})()
