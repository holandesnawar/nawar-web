#!/usr/bin/env node
// render_deck.mjs — render every <section> of a Claude Design deck (*.dc.html) or a
// plain <deck-stage> HTML deck to 1920x1080 PNGs, headlessly, without running any of
// the deck's own JavaScript (support.js / deck-stage.js / image-slot.js are NOT executed).
//
//   node tools/render_deck.mjs DECK.html OUTDIR [--slides 1,5,7-9] [--no-webfonts] [--scale 1]
//                              [--fallback-root DIR ...] [--highlights]
//   --highlights: also render one extra PNG per [data-hl="key"] element of each slide, with that element
//         highlighted (ring + slight lift) and the slide's other [data-hl] elements dimmed:
//         OUTDIR/slide-NN--key.png. Used by the lesson video to follow the word the teacher is reading.
//         An element with data-reveal="key1 key2" (e.g. the answer card) is hidden in every render except
//         the highlight renders of those keys.
//   --fallback-root: extra folder(s) searched (same relative path) when a file is missing next to
//   the deck, e.g. images recovered from the teacher PPTX into DIR/assets/m6/l3_x.png.
//
// Output: OUTDIR/slide-NN.png (NN = 1-based position of the <section> in the deck)
//         OUTDIR/slides.json   (label, screen label, speaker notes, missing images per slide)
//
// Why not just open the file:// URL?  The Claude Design runtime (support.js) loads React
// and Babel from unpkg.com (blocked here) and fetch()es its own file (blocked on file://),
// so a .dc.html shows nothing outside Claude Design. Instead this script:
//   1. serves the deck's folder read-only on 127.0.0.1 (so relative paths such as
//      assets/m6/x.png and the .image-slots.state.json sidecar resolve),
//   2. loads a neutral shell page, parses the deck text with DOMParser, strips every
//      <script> and on* attribute, copies the deck's <link rel=stylesheet>/<style> tags,
//   3. re-creates what deck-stage does for a slide (1920x1080 box, white canvas,
//      inherited color #fff) and what <image-slot> does (src or sidecar image, fit
//      cover/contain, saved pan/zoom s/x/y, shape radius, dashed placeholder if empty),
//   4. shows one section at a time and screenshots the 1920x1080 viewport.
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

function usage(msg) {
  if (msg) console.error('error: ' + msg);
  console.error('usage: node render_deck.mjs DECK.html OUTDIR [--slides 1,3,5-7] [--no-webfonts] [--scale 1] [--fallback-root DIR]');
  process.exit(2);
}

const args = process.argv.slice(2);
let highlights = false;
const pos = [];
let only = null, webfonts = true, scale = 1;
const fallbackRoots = [];
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a === '--slides') {
    only = new Set();
    for (const part of String(args[++i] || '').split(',').filter(Boolean)) {
      const m = part.match(/^(\d+)(?:-(\d+))?$/);
      if (!m) usage('bad --slides value ' + part);
      for (let n = +m[1]; n <= +(m[2] || m[1]); n++) only.add(n);
    }
  } else if (a === '--no-webfonts') webfonts = false;
  else if (a === '--scale') scale = parseFloat(args[++i]) || 1;
  else if (a === '--fallback-root') fallbackRoots.push(path.resolve(String(args[++i] || '')));
  else if (a === '--highlights') highlights = true;
  else if (a.startsWith('--')) usage('unknown option ' + a);
  else pos.push(a);
}
if (pos.length !== 2) usage();
const deckPath = path.resolve(pos[0]);
const outDir = path.resolve(pos[1]);
if (!fs.existsSync(deckPath)) usage('deck not found: ' + deckPath);
const root = path.dirname(deckPath);
const deckText = fs.readFileSync(deckPath, 'utf8');
fs.mkdirSync(outDir, { recursive: true });

const W = 1920, H = 1080;
const MIME = {
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif',
  '.webp': 'image/webp', '.svg': 'image/svg+xml', '.avif': 'image/avif', '.css': 'text/css',
  '.json': 'application/json', '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf',
  '.otf': 'font/otf', '.html': 'text/html; charset=utf-8',
};

const SHELL = `<!doctype html><html><head><meta charset="utf-8">
${webfonts ? '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap">' : ''}
<style>
  html, body { margin: 0; padding: 0; background: #000; width: ${W}px; height: ${H}px; overflow: hidden; }
  /* what deck-stage's .canvas + ::slotted(*) give a slide */
  #rd-canvas { position: relative; width: ${W}px; height: ${H}px; background: #fff; color: #fff; overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif; }
  #rd-canvas > .rd-slide { position: absolute !important; inset: 0 !important; width: 100% !important; height: 100% !important;
    box-sizing: border-box !important; overflow: hidden; display: none; }
  #rd-canvas > .rd-slide.rd-on { display: block; }
  /* what <image-slot>'s :host / shadow styles give a slot */
  image-slot { display: block; position: relative; width: 100%; height: 100%; aspect-ratio: 3/2;
    font: 13px/1.3 system-ui, -apple-system, sans-serif; }
  image-slot > .rd-frame { position: absolute; inset: 0; overflow: hidden; background: rgba(127,127,127,.08); }
  image-slot > .rd-frame > img { position: absolute; max-width: none; transform: translate(-50%,-50%); }
  .rd-slide [data-reveal]:not(.rd-revealed) { visibility: hidden; }
  image-slot > .rd-ring { position: absolute; inset: 0; pointer-events: none; border: 1.5px dashed currentColor; opacity: .35; }
  image-slot > .rd-empty { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
    text-align: center; padding: 12px; box-sizing: border-box; }
  image-slot > .rd-empty span { opacity: .75; font-weight: 500; max-width: 90%; }
</style></head><body><div id="rd-canvas"></div></body></html>`;

const usedFallback = new Set();
const server = http.createServer((req, res) => {
  try {
    const u = new URL(req.url, 'http://x');
    if (u.pathname === '/__render__.html') {
      res.writeHead(200, { 'content-type': MIME['.html'], 'cache-control': 'no-store' });
      return res.end(SHELL);
    }
    const rel = '.' + decodeURIComponent(u.pathname);
    let p = null;
    for (const r of [root, ...fallbackRoots]) {
      const c = path.resolve(r, rel);
      if (c !== r && !c.startsWith(r + path.sep)) { res.writeHead(403); return res.end(); }
      if (fs.existsSync(c) && fs.statSync(c).isFile()) { p = c; if (r !== root) usedFallback.add(rel.slice(2)); break; }
    }
    if (!p) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'content-type': MIME[path.extname(p).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(p).pipe(res);
  } catch (e) { res.writeHead(500); res.end(String(e)); }
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}/`;

const browser = await chromium.launch();
let exitCode = 0;
try {
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: scale });
  const failed = new Set();
  page.on('requestfailed', (r) => failed.add(r.url()));
  page.on('response', (r) => { if (r.status() >= 400) failed.add(r.url()); });
  await page.goto(base + '__render__.html', { waitUntil: 'load' });

  // Build the slides inside the shell (this is our code, the deck's scripts never run).
  const meta = await page.evaluate(async ({ src, webfonts }) => {
    const doc = new DOMParser().parseFromString(src, 'text/html');
    doc.querySelectorAll('script').forEach((s) => s.remove());
    doc.querySelectorAll('*').forEach((el) => {
      for (const a of [...el.attributes]) {
        if (/^on/i.test(a.name) || /^\s*javascript:/i.test(a.value)) el.removeAttribute(a.name);
      }
    });
    // Deck-level CSS (Claude Design puts it in <helmet>; plain decks in <head>).
    for (const el of doc.querySelectorAll('link[rel~="stylesheet"], style')) {
      if (el.closest('section')) continue;
      if (!webfonts && el.tagName === 'LINK' && /^https?:/i.test(el.getAttribute('href') || '')) continue;
      document.head.appendChild(document.importNode(el, true));
    }
    // ⏸ (U+23F8) & co. have *text* presentation by default; without U+FE0F Linux picks a
    // monochrome glyph (FreeSans) while macOS/Claude Design shows the colour emoji.
    // Add the emoji variation selector so the render matches what the designer saw.
    const tw = doc.createTreeWalker(doc.body || doc, NodeFilter.SHOW_TEXT);
    for (let t = tw.nextNode(); t; t = tw.nextNode()) {
      const v = t.nodeValue.replace(/([⏭-⏯⏸-⏺⚠])(?!️)/g, '$1️');
      if (v !== t.nodeValue) t.nodeValue = v;
    }
    const container = doc.querySelector('x-import[component-from-global-scope="deck-stage"], deck-stage');
    let sections = container ? [...container.children].filter((e) => e.tagName === 'SECTION') : [];
    if (!sections.length) sections = [...doc.querySelectorAll('section')].filter((s) => !s.parentElement.closest('section'));

    let state = {};
    try { const r = await fetch('.image-slots.state.json'); if (r.ok) state = await r.json(); } catch (e) {}

    const canvas = document.getElementById('rd-canvas');
    const out = [];
    const loads = [];
    sections.forEach((sec, i) => {
      const node = document.importNode(sec, true);
      node.classList.add('rd-slide');
      node.dataset.rdIndex = String(i + 1);
      canvas.appendChild(node);
      const info = {
        n: i + 1,
        label: sec.getAttribute('data-label') || '',
        screenLabel: sec.getAttribute('data-screen-label') || '',
        notes: sec.getAttribute('data-speaker-notes') || '',
        skipped: sec.hasAttribute('data-deck-skip'),
        images: [], slots: [],
      };
      node.querySelectorAll('img[src]').forEach((im) => info.images.push(im.getAttribute('src')));
      node.querySelectorAll('image-slot').forEach((slot) => {
        const id = slot.id;
        let st = id ? state[id] : null;
        if (typeof st === 'string') st = { u: st, s: 1, x: 0, y: 0 };
        const stored = st && st.u && /^data:image\//i.test(st.u) ? st.u : null;
        const url = stored || slot.getAttribute('src') || '';
        const view = { s: (st && st.s) || 1, x: (st && st.x) || 0, y: (st && st.y) || 0 };
        const fit = (slot.getAttribute('fit') || 'cover').toLowerCase();
        const shape = (slot.getAttribute('shape') || 'rounded').toLowerCase();
        const mask = slot.getAttribute('mask');
        let radius = '';
        if (shape === 'circle') radius = '50%';
        else if (shape === 'pill') radius = '9999px';
        else if (shape === 'rounded') { const r = parseFloat(slot.getAttribute('radius')); radius = (Number.isFinite(r) ? r : 12) + 'px'; }
        slot.textContent = '';
        const frame = document.createElement('div'); frame.className = 'rd-frame';
        frame.style.borderRadius = mask ? '' : radius; frame.style.clipPath = mask || '';
        slot.appendChild(frame);
        const rec = { id, src: slot.getAttribute('src') || null, fromState: !!stored, ok: false };
        info.slots.push(rec);
        const empty = () => {
          const ring = document.createElement('div'); ring.className = 'rd-ring';
          ring.style.borderRadius = mask ? '' : radius; if (mask) ring.style.display = 'none';
          const e = document.createElement('div'); e.className = 'rd-empty';
          const c = document.createElement('span'); c.textContent = slot.getAttribute('placeholder') || 'Drop an image';
          e.appendChild(c); slot.appendChild(ring); slot.appendChild(e);
        };
        if (!url) { empty(); return; }
        const img = document.createElement('img');
        img.style.cssText = 'width:100%;height:100%;left:50%;top:50%;object-fit:' + (fit === 'contain' ? 'contain' : 'cover');
        frame.appendChild(img);
        loads.push(new Promise((resolve) => {
          img.onload = () => { rec.ok = true; resolve(); };
          img.onerror = () => { img.remove(); empty(); resolve(); };
          img.src = url;
        }).then(() => ({ img, slot, fit, view, rec })));
      });
      out.push(info);
    });
    const slotsLoaded = await Promise.all(loads);
    // plain <img> tags
    await Promise.all([...canvas.querySelectorAll('img')].map((im) => im.complete ? 0 :
      new Promise((r) => { im.addEventListener('load', r, { once: true }); im.addEventListener('error', r, { once: true }); })));
    window.__rdSlots = slotsLoaded;
    window.__rdApplyView = (idx) => {
      // geometry needs layout, so apply image-slot framing once the slide is visible
      for (const { img, slot, fit, view, rec } of window.__rdSlots) {
        if (!rec.ok || slot.closest('.rd-slide').dataset.rdIndex !== String(idx)) continue;
        const iw = img.naturalWidth, ih = img.naturalHeight, fw = slot.clientWidth, fh = slot.clientHeight;
        if (!iw || !ih || !fw || !fh) continue;
        const b = fit === 'contain' ? Math.min(fw / iw, fh / ih) : Math.max(fw / iw, fh / ih);
        const k = b * view.s;
        Object.assign(img.style, { objectFit: '', width: (iw * k / fw * 100) + '%', height: (ih * k / fh * 100) + '%',
          left: (50 + view.x) + '%', top: (50 + view.y) + '%' });
      }
    };
    // broken plain <img>
    const broken = new Set([...canvas.querySelectorAll('img')].filter((im) => !im.closest('image-slot') && im.complete && !im.naturalWidth)
      .map((im) => im.getAttribute('src')));
    for (const info of out) {
      info.missing = [...new Set([...info.images.filter((s) => broken.has(s)),
        ...info.slots.filter((s) => !s.ok).map((s) => s.src || ('(empty slot ' + s.id + ')'))])];
    }
    return out;
  }, { src: deckText, webfonts });

  await page.evaluate(() => document.fonts.ready);
  const fontsOk = await page.evaluate(() => document.fonts.check('900 40px Inter'));

  let rendered = 0;
  for (const info of meta) {
    if (only && !only.has(info.n)) continue;
    await page.evaluate((n) => {
      document.querySelectorAll('.rd-slide').forEach((s) => s.classList.toggle('rd-on', s.dataset.rdIndex === String(n)));
      window.__rdApplyView(n);
    }, info.n);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(30);
    const file = path.join(outDir, `slide-${String(info.n).padStart(2, '0')}.png`);
    await page.screenshot({ path: file, clip: { x: 0, y: 0, width: W, height: H } });
    rendered++;
    if (highlights) {
      const keys = await page.evaluate((n) => {
        const sl = document.querySelector(`.rd-slide[data-rd-index="${n}"]`);
        return [...new Set([...sl.querySelectorAll('[data-hl]')].map((e) => e.dataset.hl))];
      }, info.n);
      info.highlights = keys;
      for (const key of keys) {
        if (!/^[a-z0-9_-]+$/i.test(key)) { console.log(`skipping highlight key ${JSON.stringify(key)} (slide ${info.n})`); continue; }
        await page.evaluate(({ n, key }) => {
          const sl = document.querySelector(`.rd-slide[data-rd-index="${n}"]`);
          const white = /FBFCFF/i.test(sl.innerHTML.slice(0, 600));
          for (const e of sl.querySelectorAll('[data-hl]')) {
            e.dataset.rdSaved = e.getAttribute('style') || '';
            if (e.dataset.hl === key) {
              e.style.boxShadow = white ? '0 0 0 5px #025DC7' : '0 0 0 5px #9AD8FF';   // a ring only: no outer shadows (brand)
              e.style.transform = e.offsetWidth > 800 ? 'scale(1.006)' : 'scale(1.015)'; e.style.zIndex = '5'; if (!e.style.position) e.style.position = 'relative';
            } else e.style.opacity = '0.42';
          }
          for (const e of sl.querySelectorAll('[data-reveal]')) e.classList.toggle('rd-revealed', e.dataset.reveal.split(/\s+/).includes(key));
        }, { n: info.n, key });
        await page.waitForTimeout(20);
        await page.screenshot({ path: path.join(outDir, `slide-${String(info.n).padStart(2, '0')}--${key}.png`), clip: { x: 0, y: 0, width: W, height: H } });
        await page.evaluate((n) => {
          const sl = document.querySelector(`.rd-slide[data-rd-index="${n}"]`);
          for (const e of sl.querySelectorAll('[data-hl]')) { e.setAttribute('style', e.dataset.rdSaved); delete e.dataset.rdSaved; }
          for (const e of sl.querySelectorAll('[data-reveal]')) e.classList.remove('rd-revealed');
        }, info.n);
      }
    }
  }

  const summary = {
    deck: path.basename(deckPath), slides: meta.length, rendered, width: W, height: H, scale,
    interFontAvailable: fontsOk, webfonts, servedFromFallback: [...usedFallback],
    failedRequests: [...failed].map((u) => decodeURIComponent(u.replace(base, ''))),
    perSlide: meta.map(({ images, slots, ...rest }) => ({ ...rest, images: [...new Set(images)], slots })),
  };
  fs.writeFileSync(path.join(outDir, 'slides.json'), JSON.stringify(summary, null, 2));
  const missing = meta.flatMap((m) => m.missing.map((x) => `  slide ${m.n}: ${x}`));
  console.log(`${summary.deck}: ${meta.length} sections, ${rendered} rendered -> ${outDir}`);
  if (!fontsOk) console.log('WARNING: Inter not available (neither Google Fonts nor a local install)');
  if (missing.length) { console.log('MISSING IMAGES:\n' + [...new Set(missing)].join('\n')); }
} catch (e) {
  console.error(e); exitCode = 1;
} finally {
  await browser.close();
  server.close();
}
process.exit(exitCode);
