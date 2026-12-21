/*!
 * Nawar · fondos animados (versión suave)
 * Uso:  <canvas class="nawar-bg" data-theme="grachten"></canvas>
 *       y carga este archivo con una etiqueta script (defer) en la página.
 * Temas: grachten (casas del canal), woorden (palabras NL ↔ ES), tulpen (tulipanes), molen (molino)
 * Opcional: data-speed="1" (multiplica la velocidad), data-blur="7" (desenfoque en px, 0 = nítido)
 * Sin dependencias. Movimiento lento y continuo, sin parpadeos.
 * Se pausa fuera de pantalla y queda en un fotograma fijo con "reducir movimiento".
 */
(function () {
  'use strict';

  function rng(seed) { return function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }
  function lerp(a, b, k) { return a + (b - a) * k; }
  function vgrad(ctx, y0, y1, stops) {
    var g = ctx.createLinearGradient(0, y0, 0, y1);
    stops.forEach(function (s) { g.addColorStop(s[0], s[1]); });
    return g;
  }
  function glow(ctx, x, y, r, color, a) {
    var g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, color.replace('A', a)); g.addColorStop(1, color.replace('A', 0));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
  }
  // nubes suaves hechas con varios círculos difuminados
  function makeClouds(r, n) {
    var c = [];
    for (var i = 0; i < n; i++) c.push({ x: r(), y: 0.08 + r() * 0.3, s: 0.6 + r() * 0.8, v: 0.004 + r() * 0.006, a: 0.08 + r() * 0.1 });
    return c;
  }
  function drawClouds(ctx, W, H, clouds, t) {
    clouds.forEach(function (c) {
      var span = W + 400, x = ((c.x * span + t * c.v * W) % span) - 200, y = c.y * H, s = c.s * Math.min(W, H) * 0.22;
      for (var k = -2; k <= 2; k++) glow(ctx, x + k * s * 0.55, y + Math.abs(k) * s * 0.12, s * (0.75 - Math.abs(k) * 0.12), 'rgba(247,250,255,A)', c.a);
    });
  }

  // ---------------- 1) Casas del canal con reflejo ----------------
  function grachten() {
    var r = rng(7), houses = [], x = 0;
    while (x < 1.6) {
      var w = 0.075 + r() * 0.05;
      houses.push({ x: x, w: w, h: 0.2 + r() * 0.17, g: 0.04 + r() * 0.05, type: Math.floor(r() * 3),
        win: Array.from({ length: 24 }, function () { return { p: r() * 6.28, f: 0.15 + r() * 0.35, on: r() }; }) });
      x += w + 0.003;
    }
    var span = x, clouds = makeClouds(r, 5), off = document.createElement('canvas');
    return function (ctx, W, H, t) {
      var WL = H * 0.6, U = H; // unidad = alto
      var K = ctx.getTransform().a || 1;
      if (off.width !== Math.ceil(W * K) || off.height !== Math.ceil(WL * K)) { off.width = Math.ceil(W * K); off.height = Math.ceil(WL * K); }
      var o = off.getContext('2d'); o.setTransform(K, 0, 0, K, 0, 0);
      o.fillStyle = vgrad(o, 0, WL, [[0, '#160E70'], [0.55, '#2474E5'], [1, '#8CC4FF']]);
      o.fillRect(0, 0, W, WL);
      glow(o, W * 0.78, WL * 0.32, H * 0.28, 'rgba(255,240,220,A)', 0.35);
      glow(o, W * 0.78, WL * 0.32, H * 0.05, 'rgba(255,250,240,A)', 0.9);
      drawClouds(o, W, H, clouds, t);
      var pan = (t * 0.006 * U) % (span * U);
      for (var rep = 0; rep < 2; rep++) {
        houses.forEach(function (h) {
          var x0 = h.x * U - pan + rep * span * U, x1 = x0 + h.w * U;
          if (x1 < -5 || x0 > W + 5) return;
          var top = WL - h.h * U, gt = top - h.g * U, mid = (x0 + x1) / 2, i, yy, xx;
          o.fillStyle = '#0b0640'; o.beginPath(); o.moveTo(x0, WL); o.lineTo(x0, top);
          if (h.type === 0) { // fachada escalonada
            var st = 3;
            for (i = 0; i < st; i++) { yy = top - (h.g * U) * (i / st); xx = lerp(x0, mid, i / st) + (h.w * U) * 0.08; o.lineTo(xx, yy); o.lineTo(xx, yy - (h.g * U) / st); }
            o.lineTo(mid, gt);
            for (i = st - 1; i >= 0; i--) { yy = top - (h.g * U) * (i / st); xx = lerp(x1, mid, i / st) - (h.w * U) * 0.08; o.lineTo(xx, yy - (h.g * U) / st); o.lineTo(xx, yy); }
          } else if (h.type === 1) { // fachada de campana
            o.quadraticCurveTo(x0 + h.w * U * 0.1, gt + h.g * U * 0.2, mid - h.w * U * 0.18, gt + h.g * U * 0.15);
            o.arc(mid, gt + h.g * U * 0.15, h.w * U * 0.18, Math.PI, 0);
            o.quadraticCurveTo(x1 - h.w * U * 0.1, gt + h.g * U * 0.2, x1, top);
          } else { o.lineTo(mid, gt); }
          o.lineTo(x1, top); o.lineTo(x1, WL); o.closePath(); o.fill();
          // ventanas que se encienden y apagan despacio
          var cols = 3, rows = Math.max(3, Math.floor(h.h * 14)), ww = h.w * U / (cols * 2), wh = (h.h * U) / (rows * 2.1);
          for (var rr = 0; rr < rows; rr++) for (var cc = 0; cc < cols; cc++) {
            var wn = h.win[(rr * cols + cc) % 24], lit = wn.on > 0.45 ? 0.5 + 0.5 * Math.sin(t * wn.f + wn.p + rr) : 0;
            var wx = x0 + (cc * 2 + 0.5) * ww, wy = top + (rr * 2.1 + 0.7) * wh;
            o.fillStyle = 'rgba(30,25,110,0.9)'; o.fillRect(wx, wy, ww, wh);
            if (lit > 0.02) { o.fillStyle = 'rgba(255,214,140,' + (lit * 0.9).toFixed(3) + ')'; o.fillRect(wx, wy, ww, wh); }
          }
        });
      }
      ctx.drawImage(off, 0, 0, off.width, off.height, 0, 0, off.width / K, off.height / K);
      // agua: reflejo ondulado por franjas
      ctx.fillStyle = '#0b0640'; ctx.fillRect(0, WL, W, H - WL);
      var band = 2;
      for (var y = 0; y < H - WL; y += band) {
        var d = y / (H - WL), sy = WL - y * 1.1 - band;
        if (sy < 0) break;
        var dx = Math.sin(y * 0.09 - t * 1.4) * (1 + d * 9) + Math.sin(y * 0.031 + t * 0.6) * 3 * d;
        ctx.globalAlpha = 0.55 * (1 - d * 0.6);
        ctx.drawImage(off, 0, sy * K, off.width, band * K, dx, WL + y, off.width / K, band);
      }
      ctx.globalAlpha = 1;
      ctx.fillStyle = vgrad(ctx, WL, H, [[0, 'rgba(11,6,64,0.15)'], [1, 'rgba(11,6,64,0.85)']]);
      ctx.fillRect(0, WL, W, H - WL);
      ctx.fillStyle = '#0b0640'; ctx.fillRect(0, WL - 1, W, 3); // muelle
    };
  }

  // ---------------- 2) Palabras que flotan y cambian NL ↔ ES ----------------
  var PAIRS = [['gezellig', 'acogedor'], ['fiets', 'bici'], ['dank je wel', 'gracias'], ['goedemorgen', 'buenos días'],
    ['lekker', 'rico'], ['de gracht', 'el canal'], ['de molen', 'el molino'], ['de tulp', 'el tulipán'], ['tot ziens', 'hasta luego'],
    ['hoe gaat het?', '¿qué tal?'], ['welkom', 'bienvenido'], ['ik leer Nederlands', 'aprendo neerlandés'], ['uitwaaien', 'despejarse al viento'],
    ['de kaas', 'el queso'], ['het huis', 'la casa'], ['vrienden', 'amigos'], ['regen', 'lluvia'], ['spreken', 'hablar'], ['de zee', 'el mar'], ['samen', 'juntos']];
  function woorden() {
    var r = rng(11), items = PAIRS.map(function (p) {
      return { p: p, x: r(), y: r(), z: 0.25 + r() * 0.75, ph: r() * 20, vx: (r() - 0.5) * 0.006, vy: -(0.006 + r() * 0.01) };
    });
    items.sort(function (a, b) { return a.z - b.z; });
    return function (ctx, W, H, t) {
      ctx.fillStyle = vgrad(ctx, 0, H, [[0, '#0d0a3a'], [0.6, '#160E70'], [1, '#0b0640']]);
      ctx.fillRect(0, 0, W, H);
      glow(ctx, W * 0.25, H * 0.2, H * 0.6, 'rgba(36,116,229,A)', 0.35 + 0.08 * Math.sin(t * 0.3));
      glow(ctx, W * 0.85, H * 0.6, H * 0.5, 'rgba(77,163,255,A)', 0.18 + 0.06 * Math.sin(t * 0.23 + 2));
      var pts = [];
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      items.forEach(function (it) {
        var x = (((it.x + t * it.vx * it.z) % 1) + 1) % 1, y = (((it.y + t * it.vy * it.z) % 1.2) + 1.2) % 1.2 - 0.1;
        var px = x * (W + 160) - 80, py = y * H, edge = Math.max(0, Math.min(1, Math.min(y + 0.1, 1.1 - y) * 5));
        pts.push([px, py, it.z, edge]);
        // fundido lento entre neerlandés y español (ciclo de ~12 s)
        var c = 0.5 + 0.5 * Math.sin(t * 0.5 + it.ph), k = c * c * (3 - 2 * c);
        var size = (12 + it.z * 26) * Math.min(1.3, W / 360), base = it.z * 0.85 * edge;
        ctx.font = (it.z > 0.6 ? '600 ' : '500 ') + size.toFixed(1) + 'px Inter, system-ui, sans-serif';
        if (canFilter) ctx.filter = 'blur(' + ((1 - it.z) * 5).toFixed(1) + 'px)';
        ctx.fillStyle = 'rgba(247,250,255,' + (base * k).toFixed(3) + ')';
        ctx.fillText(it.p[0], px, py);
        ctx.fillStyle = 'rgba(140,196,255,' + (base * (1 - k)).toFixed(3) + ')';
        ctx.fillText(it.p[1], px, py);
      });
      ctx.filter = 'none';
      // líneas finas entre palabras cercanas (red de conexiones)
      ctx.lineWidth = 1;
      var lim = Math.min(W, H) * 0.45;
      for (var i = 0; i < pts.length; i++) for (var j = i + 1; j < pts.length; j++) {
        var a = pts[i], b = pts[j], dd = Math.hypot(a[0] - b[0], a[1] - b[1]);
        if (dd < lim) {
          ctx.strokeStyle = 'rgba(77,163,255,' + ((1 - dd / lim) * 0.22 * Math.min(a[3], b[3]) * Math.min(a[2], b[2])).toFixed(3) + ')';
          ctx.beginPath(); ctx.moveTo(a[0], a[1] + 14); ctx.lineTo(b[0], b[1] + 14); ctx.stroke();
        }
      }
    };
  }

  // ---------------- 3) Campo de tulipanes al atardecer ----------------
  function tulpen() {
    var r = rng(5), rows = [], COLORS = ['#e0293b', '#ff5a6e', '#c0182c', '#ff8a9a'];
    for (var k = 0; k < 7; k++) {
      var p = k / 6, n = Math.round(lerp(22, 7, p)), flowers = [];
      for (var i = 0; i < n + 2; i++) flowers.push({ x: (i + r() * 0.6 - 0.3) / n, c: COLORS[Math.floor(r() * 4)], ph: r() * 6.28, hgt: 0.8 + r() * 0.4 });
      rows.push({ y: 0.5 + Math.pow(p, 1.6) * 0.62, s: 0.012 + p * p * 0.06, f: flowers });
    }
    var clouds = makeClouds(r, 3);
    return function (ctx, W, H, t) {
      ctx.fillStyle = vgrad(ctx, 0, H * 0.55, [[0, '#1D0084'], [0.55, '#6a2a9a'], [0.85, '#e0293b'], [1, '#ffb070']]);
      ctx.fillRect(0, 0, W, H);
      glow(ctx, W * 0.3, H * 0.5, H * 0.35, 'rgba(255,190,120,A)', 0.55);
      glow(ctx, W * 0.3, H * 0.5, H * 0.06, 'rgba(255,235,200,A)', 1);
      drawClouds(ctx, W, H * 0.9, clouds, t);
      ctx.fillStyle = vgrad(ctx, H * 0.5, H, [[0, '#2a0a2a'], [1, '#10040c']]);
      ctx.fillRect(0, H * 0.5, W, H);
      rows.forEach(function (R, k) {
        var s = R.s * H, base = R.y * H;
        ctx.fillStyle = 'rgba(16,40,30,0.9)'; ctx.fillRect(0, base - s * 0.2, W, H); // franja de tierra/hojas
        R.f.forEach(function (f) {
          var x = f.x * W, wind = Math.sin(t * 0.9 - f.x * 3 + k * 0.6) * 0.6 + Math.sin(t * 0.37 + f.ph) * 0.4;
          var stem = s * 3 * f.hgt, tipX = x + wind * s * 0.7, tipY = base - stem;
          ctx.strokeStyle = '#1f5a3a'; ctx.lineWidth = Math.max(1, s * 0.16); ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(x, base + s); ctx.quadraticCurveTo(x, base - stem * 0.5, tipX, tipY); ctx.stroke();
          ctx.fillStyle = '#1a4d32'; ctx.beginPath(); // hoja
          ctx.moveTo(x, base + s); ctx.quadraticCurveTo(x - s * 0.9 + wind * s * 0.2, base - stem * 0.3, x - s * 0.2 + wind * s * 0.3, base - stem * 0.6);
          ctx.quadraticCurveTo(x - s * 0.1, base - stem * 0.2, x, base + s); ctx.fill();
          // flor: copa con tres puntas
          ctx.save(); ctx.translate(tipX, tipY); ctx.rotate(wind * 0.18);
          ctx.fillStyle = f.c; ctx.beginPath();
          ctx.moveTo(-s * 0.55, -s * 0.9); ctx.lineTo(-s * 0.25, -s * 0.5); ctx.lineTo(0, -s * 1.0); ctx.lineTo(s * 0.25, -s * 0.5); ctx.lineTo(s * 0.55, -s * 0.9);
          ctx.quadraticCurveTo(s * 0.65, s * 0.2, 0, s * 0.15); ctx.quadraticCurveTo(-s * 0.65, s * 0.2, -s * 0.55, -s * 0.9); ctx.fill();
          ctx.fillStyle = 'rgba(255,255,255,0.18)'; ctx.beginPath(); ctx.ellipse(-s * 0.2, -s * 0.35, s * 0.12, s * 0.35, 0.2, 0, 7); ctx.fill();
          ctx.restore();
        });
      });
    };
  }

  // ---------------- 4) Molino girando sobre el pólder ----------------
  function molen() {
    var r = rng(3), clouds = makeClouds(r, 6), birds = [];
    for (var i = 0; i < 4; i++) birds.push({ x: r(), y: 0.12 + r() * 0.15, v: 0.01 + r() * 0.01, ph: r() * 6 });
    function mill(ctx, cx, ground, sc, ang, col) {
      ctx.fillStyle = col; ctx.strokeStyle = col;
      var hubY = ground - sc * 1.0;
      ctx.beginPath(); ctx.moveTo(cx - sc * 0.22, ground); ctx.lineTo(cx - sc * 0.12, hubY + sc * 0.08); ctx.lineTo(cx + sc * 0.12, hubY + sc * 0.08); ctx.lineTo(cx + sc * 0.22, ground); ctx.fill();
      ctx.beginPath(); ctx.moveTo(cx - sc * 0.16, hubY + sc * 0.1); ctx.quadraticCurveTo(cx, hubY - sc * 0.2, cx + sc * 0.16, hubY + sc * 0.1); ctx.fill(); // tejado
      ctx.fillRect(cx - sc * 0.3, ground - sc * 0.42, sc * 0.6, sc * 0.03); // balcón
      ctx.save(); ctx.translate(cx, hubY); ctx.rotate(ang);
      for (var k = 0; k < 4; k++) {
        ctx.rotate(Math.PI / 2);
        ctx.lineWidth = sc * 0.025; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -sc * 0.9); ctx.stroke();
        ctx.lineWidth = Math.max(0.6, sc * 0.008); ctx.strokeRect(sc * 0.015, -sc * 0.88, sc * 0.15, sc * 0.72);
        for (var j = 1; j < 8; j++) { var y = -sc * 0.16 - j * sc * 0.09; ctx.beginPath(); ctx.moveTo(sc * 0.015, y); ctx.lineTo(sc * 0.165, y); ctx.stroke(); }
        ctx.globalAlpha = 0.35; ctx.fillRect(sc * 0.015, -sc * 0.88, sc * 0.15, sc * 0.72); ctx.globalAlpha = 1;
      }
      ctx.beginPath(); ctx.arc(0, 0, sc * 0.035, 0, 7); ctx.fill(); ctx.restore();
    }
    return function (ctx, W, H, t) {
      ctx.fillStyle = vgrad(ctx, 0, H * 0.72, [[0, '#160E70'], [0.5, '#2474E5'], [1, '#8CC4FF']]);
      ctx.fillRect(0, 0, W, H);
      glow(ctx, W * 0.2, H * 0.62, H * 0.4, 'rgba(247,250,255,A)', 0.35);
      drawClouds(ctx, W, H, clouds, t);
      birds.forEach(function (b) {
        var x = ((b.x + t * b.v) % 1.2 - 0.1) * W, y = b.y * H + Math.sin(t * 0.5 + b.ph) * 6, f = Math.sin(t * 3 + b.ph) * 4;
        ctx.strokeStyle = 'rgba(11,6,64,0.6)'; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(x - 7, y - f); ctx.quadraticCurveTo(x - 3, y - 2, x, y); ctx.quadraticCurveTo(x + 3, y - 2, x + 7, y - f); ctx.stroke();
      });
      var G = H * 0.72;
      mill(ctx, W * 0.15, G + 2, H * 0.12, -t * 0.35 + 1, 'rgba(22,14,112,0.45)');
      ctx.fillStyle = vgrad(ctx, G, H, [[0, '#1b3a7a'], [1, '#060f2b']]); ctx.fillRect(0, G, W, H - G);
      // zanjas del pólder en perspectiva, con brillo de agua
      for (var i = -6; i <= 6; i++) {
        ctx.strokeStyle = 'rgba(140,196,255,' + (0.18 + 0.08 * Math.sin(t * 0.6 + i)).toFixed(3) + ')'; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(W * 0.5 + i * W * 0.03, G); ctx.lineTo(W * 0.5 + i * W * 0.45, H); ctx.stroke();
      }
      mill(ctx, W * 0.6, G + 4, Math.min(H * 0.34, W * 0.42), -t * 0.4, '#0b0640');
    };
  }

  var THEMES = { grachten: grachten, woorden: woorden, tulpen: tulpen, molen: molen };
  // desenfoque por tema (px): da el aspecto de foto desenfocada en lugar de dibujo
  var BLUR = { grachten: 5, woorden: 1.5, tulpen: 4, molen: 5 };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canFilter = (function () { try { var c = document.createElement('canvas').getContext('2d'); c.filter = 'blur(2px)'; return c.filter === 'blur(2px)'; } catch (e) { return false; } })();

  // grano fijo (no se mueve, así no parpadea) y viñeta
  var grain = null;
  function getGrain() {
    if (grain) return grain;
    grain = document.createElement('canvas'); grain.width = grain.height = 192;
    var g = grain.getContext('2d'), d = g.createImageData(192, 192), r = rng(99);
    for (var i = 0; i < d.data.length; i += 4) { var v = 110 + r() * 100; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
    g.putImageData(d, 0, 0); return grain;
  }

  function mount(canvas) {
    if (canvas.__nawarBg) return;
    var theme = THEMES[canvas.dataset.theme] ? canvas.dataset.theme : 'grachten';
    var drawScene = THEMES[theme]();
    var speed = +canvas.dataset.speed || 1, blur = canvas.dataset.blur != null ? +canvas.dataset.blur : BLUR[theme];
    var ctx = canvas.getContext('2d'), buf = document.createElement('canvas'), bctx = buf.getContext('2d');
    var W = 0, H = 0, raf = 0, t0 = performance.now(), T0 = 8, pattern = null;
    // sin soporte de filtro (Safari antiguo): se pinta a baja resolución y se amplía, que también desenfoca
    var q = canFilter ? 0.5 : Math.max(0.12, 0.5 / (1 + blur * 0.6));
    function frame(t) {
      if (!W) return;
      bctx.setTransform(buf.width / W, 0, 0, buf.height / H, 0, 0);
      drawScene(bctx, W, H, t);
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      var k = canvas.width / W, pad = blur * k * 2;
      ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high';
      if (canFilter && blur > 0) ctx.filter = 'blur(' + (blur * k).toFixed(1) + 'px) saturate(1.08)';
      // se amplía un poco para que el desenfoque no deje bordes claros
      ctx.drawImage(buf, -pad, -pad, canvas.width + pad * 2, canvas.height + pad * 2);
      ctx.filter = 'none';
      // viñeta
      var g = ctx.createRadialGradient(canvas.width / 2, canvas.height * 0.45, Math.min(canvas.width, canvas.height) * 0.25, canvas.width / 2, canvas.height * 0.45, Math.max(canvas.width, canvas.height) * 0.75);
      g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(5,3,30,0.45)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, canvas.width, canvas.height);
      // grano de película
      if (!pattern) pattern = ctx.createPattern(getGrain(), 'repeat');
      ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.14;
      ctx.fillStyle = pattern; ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
    }
    function now() { return reduce ? T0 : (performance.now() - t0) / 1000 * speed + T0; }
    function resize() {
      var rect = canvas.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
      if (!rect.width || !rect.height) return;
      W = rect.width; H = rect.height; canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      buf.width = Math.max(2, Math.round(W * q)); buf.height = Math.max(2, Math.round(H * q));
      frame(now());
    }
    var lastF = 0;
    function loop(ts) { if (ts - lastF > 30) { lastF = ts; frame(now()); } raf = requestAnimationFrame(loop); } // ~30 fps, suficiente para movimiento lento
    canvas.__nawarBg = { frame: frame };
    new ResizeObserver(resize).observe(canvas);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) {
      cancelAnimationFrame(raf);
      if (es[0].isIntersecting && !reduce) raf = requestAnimationFrame(loop);
    }).observe(canvas);
    else if (!reduce) raf = requestAnimationFrame(loop);
    resize();
  }

  function init() { document.querySelectorAll('canvas.nawar-bg').forEach(mount); }
  window.NawarFondos = { mount: mount, init: init };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
