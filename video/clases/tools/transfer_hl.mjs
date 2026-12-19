// Copy data-hl keys from an older version of a deck to a newer one, slide by slide, matching elements by their text
// (and image alts). Prints what it could not place.
//   node tools/transfer_hl.mjs OLD_DECK.html NEW_DECK.html OUT_DECK.html
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs';
import path from 'path';
const [oldF, newF, out] = process.argv.slice(2);
const b = await chromium.launch();
const load = async f => { const p = await b.newPage(); await p.goto('file://' + path.resolve(f)); return p; };
const po = await load(oldF), pn = await load(newF);
const sig = `(el)=>{const t=(el.textContent||'').replace(/\\s+/g,' ').trim();const alts=[...el.querySelectorAll('img')].map(i=>i.alt).filter(a=>a&&!/^[^\\w]+$/.test(a)&&a!=='Nawar').join('|');return t+'#'+alts}`;
const olds = await po.evaluate(s => { const sig = eval(s); return [...document.querySelectorAll('section')].map(sec => [...sec.querySelectorAll('[data-hl]')].map(el => ({ key: el.getAttribute('data-hl'), sig: sig(el), tag: el.tagName }))); }, sig);
const report = await pn.evaluate(([olds, s]) => {
  const sig = eval(s); const secs = [...document.querySelectorAll('section')]; const miss = [];
  const norm = x => x.toLowerCase().replace(/[^\p{L}\p{N}#|]+/gu, '');
  secs.forEach((sec, i) => {
    const used = new Set();
    for (const o of (olds[i] || [])) {
      const all = [...sec.querySelectorAll('*')].filter(e => !used.has(e));
      let c = all.filter(e => sig(e) === o.sig);
      if (!c.length) c = all.filter(e => norm(sig(e)) === norm(o.sig));
      if (!c.length) { const t = norm(o.sig.split('#')[0]); if (t.length > 3) c = all.filter(e => { const n = norm(sig(e).split('#')[0]); return n.length > 3 && (n.startsWith(t.slice(0, Math.max(8, Math.floor(t.length * .6)))) && Math.abs(n.length - t.length) < t.length * .5); }); }
      if (!c.length) { miss.push(`${i + 1}:${o.key} «${o.sig.slice(0, 60)}»`); continue; }
      // the outermost element with that signature that is not a whole column/grid: prefer same tag, then the largest box
      c.sort((a, b) => (b.tagName === o.tag) - (a.tagName === o.tag) || (b.getBoundingClientRect().width * b.getBoundingClientRect().height) - (a.getBoundingClientRect().width * a.getBoundingClientRect().height));
      const el = c[0]; el.setAttribute('data-hl', o.key); used.add(el); el.querySelectorAll('*').forEach(x => used.add(x));
    }
  });
  return { miss, count: document.querySelectorAll('[data-hl]').length };
}, [olds, sig]);
const html = await pn.evaluate(() => '<!DOCTYPE html>\n' + document.documentElement.outerHTML);
fs.writeFileSync(out, html);
console.log(`keys placed: ${report.count}; not placed: ${report.miss.length}`); report.miss.forEach(m => console.log('  ' + m));
await b.close();
