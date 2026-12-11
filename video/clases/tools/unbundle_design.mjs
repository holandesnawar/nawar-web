// Turn a Claude Design / Open Design "bundled" HTML export (one packed page per slide, unpacked by script, assets as blob:)
// into a normal deck: one <section> 1920×1080 per slide, images as data: URIs, Inter from Google Fonts.
//   node tools/unbundle_design.mjs BUNDLE_PAGES_DIR OUT_DECK.html "Title"
// BUNDLE_PAGES_DIR holds page-01.html … (extracted from the outer bundle's __bundler/manifest in page order).
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs';
import path from 'path';
const [dir, out, title] = process.argv.slice(2);
const pages = fs.readdirSync(dir).filter(f => /^page-\d+\.html$/.test(f)).sort();
const b = await chromium.launch();
const sections = [];
for (const f of pages) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.resolve(dir, f));
  await p.waitForFunction(() => !document.getElementById('__bundler_loading') && document.querySelector('[data-slide],[data-label]'), { timeout: 60000 });
  await p.waitForTimeout(500);
  const html = await p.evaluate(async () => {
    const toData = async u => { const r = await fetch(u); const bl = await r.blob(); return await new Promise(res => { const fr = new FileReader(); fr.onload = () => res(fr.result); fr.readAsDataURL(bl); }); };
    const root = [...document.querySelectorAll('div')].find(d => d.style.width === '1920px' && d.style.height === '1080px');
    for (const img of root.querySelectorAll('img')) if (img.src.startsWith('blob:')) img.setAttribute('src', await toData(img.src));
    for (const el of [root, ...root.querySelectorAll('[style*="blob:"]')]) {
      let st = el.getAttribute('style') || ''; const urls = [...st.matchAll(/url\("?(blob:[^")]+)"?\)/g)].map(m => m[1]);
      for (const u of urls) st = st.replace(u, await toData(u)); el.setAttribute('style', st);
    }
    const c = root.cloneNode(true);
    c.querySelectorAll('[data-dc-tpl]').forEach(n => n.removeAttribute('data-dc-tpl')); c.removeAttribute('data-dc-tpl');
    const lab = c.getAttribute('data-label') || '', n = c.getAttribute('data-slide') || '', notes = c.getAttribute('data-speaker-notes') || '';
    ['data-label', 'data-slide', 'data-speaker-notes'].forEach(a => c.removeAttribute(a));
    const esc = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;');
    return `<section data-label="${esc(lab)}" data-screen-label="${esc(n)}" data-speaker-notes="${esc(notes)}">\n  ${c.outerHTML}\n</section>`;
  });
  sections.push(html); await p.close();
  process.stderr.write(`${f} `);
}
await b.close();
const head = `<!DOCTYPE html>\n<html lang="nl">\n<head>\n<meta charset="utf-8">\n<title>${title}</title>\n<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">\n<style>*{box-sizing:border-box} body{margin:0;background:#0b0b1a;} strong,b{font-weight:700} section{display:block;width:1920px;height:1080px;margin:0 auto 40px;}</style>\n</head>\n<body>\n\n`;
fs.writeFileSync(out, head + sections.join('\n\n') + '\n</body>\n</html>\n');
console.log(`\n${sections.length} slides → ${out}`);
