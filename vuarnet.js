// Vuarnet experience: interactions for the homepage block and the case study. All demos are local.
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, fr = document.documentElement.lang !== 'en';
  const root = document.currentScript.src.replace(/[^/]*$/, ''), D = $('#vudata') ? JSON.parse($('#vudata').textContent) : null;
  const pct = n => fr ? n.toFixed(1).replace('.', ',') + ' %' : n.toFixed(1) + '%';
  const fill = (box, o) => { for (const k in o) $$(`[data-f="${k}"]`, box).forEach(e => { e.textContent = o[k]; }); };
  const press = (list, i, a = 'aria-pressed') => list.forEach((b, j) => b.setAttribute(a, j === i));
  const tween = (from, to, ms, fn) => { if (reduce) return fn(to); const t0 = performance.now(); let dead = false; const f = t => { if (dead) return; const p = Math.min(1, Math.max(0, t - t0) / ms), e = 1 - Math.pow(1 - p, 3); fn(from + (to - from) * e); if (p < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); return () => { dead = true; }; };
  const seen = (el, fn, th = .3) => el && new IntersectionObserver((es, o) => { if (es.some(e => e.isIntersecting)) { o.disconnect(); fn(); } }, { threshold: th }).observe(el);
  // cancellable sequences: a new run stops the previous one; pause() freezes it
  const player = () => { let id = 0, paused = false; return { get paused() { return paused; }, pause(v) { paused = v; }, stop() { id++; }, async run(steps) { const me = ++id; paused = false; for (const [ms, fn] of steps) { let left = reduce ? 0 : ms; while (left > 0 || paused) { await new Promise(r => setTimeout(r, 50)); if (me !== id) return; if (!paused) left -= 50; } if (me !== id) return; fn(); } } }; };

  // ---- 3D: loaded only when a stage gets close to the screen ----
  let lib; const load = () => lib || (lib = new Promise((ok, ko) => { const s = document.createElement('script'); s.src = root + 'vuarnet3d.js'; s.onload = () => ok(window.VU3D); s.onerror = ko; document.head.append(s); }));
  const V = {}, wait3d = {}, with3d = (n, fn) => { if (V[n]) fn(V[n]); else (wait3d[n] = wait3d[n] || []).push(fn); };
  const CONF = {
    home: { bg: '#ffffff', tint: 'grey', pose: { rx: .14, ry: -.55 }, from: { ry: -2.2, zoom: .8 }, speed: 3 },
    hero: { bg: '#ffffff', tint: 'grey', pose: { rx: .14, ry: -.55, zoom: .98, px: innerWidth > 1180 ? 1.1 : 0 }, from: { ry: .9, zoom: .85 }, speed: 3 },
    weather: { bg: '#17171a', dark: true, tint: 'brown', env: 'mountain', pose: { rx: .1, ry: -.35, zoom: 1.3 } },
    split: { bg: '#f5f5f6', split: true, tint: 'night', pose: { rx: .06, ry: -.12, split: .5, zoom: 1.05 }, speed: 12 },
    explode: { bg: '#ffffff', tint: 'brown', env: 'glacier', pose: { rx: .16, ry: -.6 }, speed: 3.2 },
    nose: { bg: '#f5f5f6', tint: 'grey', pose: { rx: .1, ry: -.45, zoom: .95 }, speed: 3.2 }
  };
  $$('[data-3d]').forEach(box => {
    const n = box.dataset['3d'], c = $('canvas', box);
    new IntersectionObserver((es, o) => { if (!es.some(e => e.isIntersecting)) return; o.disconnect();
      load().then(L => { const conf = { ...CONF[n] }; if (n === 'nose') { const s = $('.spot', box); conf.anchor = [0, .55, .3]; conf.onAnchor = (x, y) => { s.style.transform = `translate(${x}px,${y}px)`; }; }
        const v = L.create(c, conf); if (!v) return; V[n] = v; (wait3d[n] || []).forEach(f => f(v)); }).catch(() => {});
    }, { rootMargin: '300px' }).observe(box);
  });

  // ---- homepage: the original rate turns into the optimised one ----
  const morph = $('[data-morph]');
  if (morph) { const s = $('strong', morph), a = +s.dataset.from, b = +s.dataset.to; seen(morph, () => { if (reduce) return; s.textContent = pct(a); setTimeout(() => tween(a, b, 2000, x => { s.textContent = pct(x); }), 500); }, .4); }
  if (!D) return;

  // ---- hero scope: each responsibility turns the product ----
  const POSE = [[.14, -.55, 'grey'], [.05, -.05, 'grey'], [.1, .6, 'blue'], [.02, -.15, 'clear'], [.35, -.9, 'brown'], [.2, .95, 'green'], [.5, 0, 'amber'], [.1, -1.35, 'night']];
  $$('.vscope a').forEach(a => { const go = on => with3d('hero', v => { const p = POSE[on ? a.dataset.pose : 0]; v.set({ rx: p[0], ry: p[1], tint: p[2] }); a.classList.toggle('on', on); });
    a.addEventListener('pointerenter', e => e.pointerType === 'mouse' && go(true)); a.addEventListener('pointerleave', () => go(false)); a.addEventListener('focus', () => go(true)); a.addEventListener('blur', () => go(false)); });

  // ---- impact: 1,000 dots ----
  { const box = $('#vimpact'), cv = $('#vdots'), ctx = cv.getContext('2d'), btn = $$('.vseg button', box), big = $('.vbig span'), COL = 50, N = 1000;
    const rank = [...Array(N).keys()]; let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; for (let i = N - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [rank[i], rank[j]] = [rank[j], rank[i]]; }
    let cur = 227, stop;
    const draw = () => { const w = cv.clientWidth, dpr = Math.min(devicePixelRatio || 1, 2), h = w * 20.6 / 50; if (cv.width !== Math.round(w * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); } ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, w, h); const s = w / COL;
      for (let i = 0; i < N; i++) { const k = Math.max(0, Math.min(1, cur - rank[i])), x = (i % COL + .5) * s, y = (Math.floor(i / COL) + .5) * s; ctx.fillStyle = k > .5 ? '#ff4d2e' : '#2f2f34'; ctx.beginPath(); ctx.arc(x, y, s * (.22 + .13 * k), 0, 7); ctx.fill(); } };
    const go = i => { press(btn, i); stop && stop(); stop = tween(cur, i ? 53 : 227, 1500, v => { cur = v; draw(); }); };
    btn.forEach((b, i) => b.addEventListener('click', () => go(i))); new ResizeObserver(draw).observe(cv); press(btn, 0); draw();
    seen(box, () => { setTimeout(() => go(1), reduce ? 0 : 900); tween(0, 76.7, 1800, v => { big.textContent = '−' + pct(v); }); }, .45); }

  // ---- journey list: auto highlight follows the scroll ----
  { const li = $$('.vjl li'), up = () => { const m = innerHeight * .5; let b = 0, d = 1e9; li.forEach((l, i) => { const r = l.getBoundingClientRect(), k = Math.abs((r.top + r.bottom) / 2 - m); if (k < d) { d = k; b = i; } }); li.forEach((l, i) => l.classList.toggle('on', i === b)); };
    let on = false; new IntersectionObserver(([e]) => { on = e.isIntersecting; if (on) up(); }).observe($('.vjl')); let q = 0; addEventListener('scroll', () => { if (on && !q) q = requestAnimationFrame(() => { q = 0; up(); }); }, { passive: true }); up(); }

  // ---- chapter rail ----
  { const nav = $('.vrail'), as = $$('a', nav), secs = as.map(a => $(a.getAttribute('href'))); let cur = -1, q = 0; const ctl = $$('main button,main input,main a,main summary');
    // the bar steps aside whenever it would cover a control
    const hit = () => { const w = nav.offsetWidth / 2 + 8, x = innerWidth / 2, y = innerHeight - 78; return !$(':focus-visible', nav) && ctl.some(e => { const r = e.getBoundingClientRect(); return r.width && r.bottom > y && r.top < innerHeight && r.right > x - w && r.left < x + w; }); };
    const up = () => { q = 0; const m = innerHeight * .45; let c = -1; secs.forEach((s, i) => { if (s.getBoundingClientRect().top <= m) c = i; }); const end = secs[6].getBoundingClientRect().bottom < m; nav.classList.toggle('show', c >= 0 && !end && !hit()); if (c !== cur) { cur = c; as.forEach((a, i) => { a.classList.toggle('on', i === c); i === c ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'); }); } };
    addEventListener('scroll', () => { if (!q) q = requestAnimationFrame(up); }, { passive: true }); up();
    $$('button', nav).forEach(b => b.addEventListener('click', () => { const s = secs[Math.max(0, Math.min(6, cur + +b.dataset.d))]; s.scrollIntoView(); })); }

  // ---- 01 acquisition ----
  { const box = $('#d1'), scr = $('.vscr', box), ph = $('.vph', box), rail = $$('.d1-rail button', box), seg = $$('.vseg button', box), sys = $$('.d1-sys span', box), pipe = $$('.d1-sys>i', box), nx = $('[data-next]', box); let i = 0, p = 0;
    rail.forEach(b => { b.dataset.l = b.textContent; b.setAttribute('aria-label', b.textContent); });
    const show = () => { const s = D.d1[i]; scr.dataset.step = i; fill(box, { a: s.a, ev: s.ev[p], ga: s.ga, k: s.k, b: s.b }); rail.forEach((b, j) => { b.classList.toggle('done', j < i); j === i ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'); });
      [i <= 1, i >= 1, i >= 1].forEach((v, j) => sys[j].classList.toggle('on', v || (j === 0 && i >= 1))); pipe[0].classList.toggle('run', i >= 1); pipe[1].classList.toggle('run', i >= 1); nx.disabled = i === 5; nx.style.opacity = i === 5 ? .35 : 1; };
    rail.forEach((b, j) => b.addEventListener('click', () => { i = j; show(); })); nx.addEventListener('click', () => { if (i < 5) i++; show(); });
    $('[data-re]', box).addEventListener('click', () => { i = 0; show(); });
    seg.forEach((b, j) => b.addEventListener('click', () => { p = j; press(seg, j); box.classList.toggle('tt', !!j); ph.classList.toggle('tt', !!j); show(); })); show(); }

  // ---- 02 weather ----
  { const box = $('#d2'), tabs = $$('[role=tab]', box), pins = $$('.pin', box), fl = $$('#f2 li'), pl = player(), sky = $('.sky', box), pb = $('[data-pause]', box); let i = 0, vis = false, raf = 0, T = 0, auto = !reduce;
    const label = () => { pb.textContent = auto ? D.ui.pause : D.ui.play; };
    const flow = () => { fl.forEach(l => l.classList.remove('on')); label(); pl.run(fl.map((l, k) => [k ? 650 : 150, () => l.classList.add('on')])); };
    const pick = (k, focus) => { i = k; const c = D.d2[k]; press(tabs, k, 'aria-selected'); tabs.forEach((t, j) => { t.tabIndex = j === k ? 0 : -1; }); if (focus) tabs[k].focus(); pins.forEach(p => p.classList.toggle('on', +p.dataset.c === k)); pins.find(p => +p.dataset.c === k).parentNode.append(pins.find(p => +p.dataset.c === k));
      fill(box, { n: c.n, w: c.w, uv: c.uv, tc: (c.tc < 0 ? '−' : '') + Math.abs(c.tc) + ' °C', p: c.p, l: c.l, s: c.s, o: c.o }); $('.uv', box).style.setProperty('--u', c.uv * 9 + '%');
      with3d('weather', v => v.set({ tint: c.tint, env: c.env, ry: [-.35, .4, -.2, .55, -.5][k], rx: .08 + k % 2 * .08 })); paint(); flow(); };
    // sky: discreet particles behind the product, one behaviour per weather
    const ctx = sky.getContext('2d'), P = [...Array(46)].map((_, k) => [(k * 97 % 100) / 100, (k * 61 % 100) / 100, .4 + (k * 37 % 60) / 100]);
    const paint = () => { const w = sky.clientWidth, h = sky.clientHeight; if (sky.width !== w) { sky.width = w; sky.height = h; } ctx.clearRect(0, 0, w, h); const k = D.d2[i].sky; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, w, h);
      for (const [x, y, s] of P) { if (k === 'snow') { ctx.fillStyle = `rgba(255,255,255,${s * .7})`; ctx.beginPath(); ctx.arc(((x + T * .02 * s) % 1) * w, ((y + T * .05 * s) % 1) * h, 1 + s * 1.8, 0, 7); ctx.fill(); }
        else if (k === 'sea') { ctx.fillStyle = `rgba(140,200,240,${s * .55})`; const l = 18 + s * 46; ctx.fillRect(x * w + Math.sin(T * .8 + y * 9) * 14, h * (.55 + y * .45), l, 2); }
        else { ctx.strokeStyle = `rgba(255,${k === 'heat' ? 120 : 190},${k === 'heat' ? 70 : 110},${s * .32})`; ctx.lineWidth = 1.5; ctx.beginPath(); const y0 = h * y; for (let q = 0; q <= 6; q++) { const X = x * w + q * 12, Y = y0 + (k === 'heat' ? Math.sin(q * 1.1 + T * 2 + x * 9) * 5 : -q * 7); q ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); } ctx.stroke(); } } };
    const loop = () => { raf = 0; if (!vis || reduce || pl.paused) return; T += .033; paint(); raf = requestAnimationFrame(loop); }; new IntersectionObserver(([e]) => { vis = e.isIntersecting; if (vis && !raf) loop(); }).observe(sky);
    // cities rotate on their own until someone chooses one: that choice stays until another choice or "play"
    const hand = (k, f) => { auto = false; pick(k, f); if (!raf) loop(); }; setInterval(() => { if (auto && vis && !pl.paused) pick((i + 1) % 5); }, 7000);
    tabs.forEach((b, k) => { b.addEventListener('click', () => hand(k)); b.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); hand((k + d + 5) % 5, true); } }); });
    pins.forEach(p => p.addEventListener('click', () => hand(+p.dataset.c)));
    pb.addEventListener('click', () => { auto = !auto; pl.pause(!auto); label(); if (auto) { pick((i + 1) % 5); if (!raf) loop(); } });
    $('[data-re]', box).addEventListener('click', () => { flow(); if (!raf) loop(); }); pick(0); pl.stop(); fl.forEach(l => l.classList.remove('on')); seen($('#f2'), flow, .5); }

  // ---- 03 A/B ----
  { const box = $('#d3'), cmp = $('.cmp', box), r = $('.cmp input', box), seg = $$('.vseg button', box), out = $('[data-f=rate]', box); let cur = -1, val = 22.7, stop, st2;
    const state = b => { if (b === cur) return; cur = b; const d = D.d3[b]; press(seg, b); box.classList.toggle('isb', !!b); fill(box, { lab: d.lab, txt: d.txt }); stop && stop(); stop = tween(val, d.r, 800, v => { val = v; out.textContent = pct(v); }); };
    const set = v => { cmp.style.setProperty('--p', v + '%'); $('.lb.a', box).style.opacity = v > 22 ? 1 : 0; $('.lb.b', box).style.opacity = v < 78 ? 1 : 0; state(v > 50 ? 0 : 1); };
    r.addEventListener('input', () => { st2 && st2(); set(+r.value); });
    const slide = v => { st2 && st2(); st2 = tween(+r.value, v, 900, x => { r.value = x; set(x); }); };
    seg.forEach((b, i) => b.addEventListener('click', () => slide(i ? 0 : 100))); r.value = 100; set(100); seen(cmp, () => setTimeout(() => slide(42), reduce ? 0 : 1200), .6);
    const ti = $('#d3tint'); ti.addEventListener('input', () => with3d('split', v => v.set({ split: 1 - ti.value / 100 }))); }

  // ---- 04 orders ----
  { const box = $('#d4'), b = $$('.d4-ord>button', box), li = $$('.d4-route li', box), doc = $('.d4-doc', box), bk = $('.back2', box), pl = player(); let i = 0;
    const go = k => { i = k; const o = D.d4[k]; press(b, k); doc.dataset.d = o.d; doc.classList.remove('go'); li.forEach(l => { l.className = ''; }); bk.classList.remove('on'); fill(box, { x: o.x });
      const seq = []; [...o.path].forEach((c, n) => { if (c === '-') return; seq.push([n === 2 ? 1500 : 550, () => { li[n].className = c; if (n === 1 && c === 'o') { void doc.offsetWidth; doc.classList.add('go'); } if (c === 'x') setTimeout(() => i === k && bk.classList.add('on'), 350); }]); }); pl.run(seq); };
    b.forEach((x, k) => x.addEventListener('click', () => go(k))); $('[data-re]', box).addEventListener('click', () => go(i)); fill(box, { x: D.d4[0].x }); seen(box, () => go(0)); }

  // ---- 05 CRM ----
  { const box = $('#d5'), b = $$('.d5-line button', box);
    const P = [{ ex: 0, rx: .16, ry: -.6, zoom: 1.02, py: 0, tint: 'brown' }, { ex: 0, rx: .1, ry: .5, zoom: .84, py: 0, tint: 'brown' }, { ex: 1, rx: .22, ry: -.85, zoom: .74, py: -.6, tint: 'brown' }];
    const go = k => { box.dataset.t = k; press(b, k); fill(box, D.d5[k]); with3d('explode', v => v.set(innerWidth < 760 ? { ...P[k], zoom: P[k].zoom * (k === 2 ? .72 : .92) } : P[k])); };
    b.forEach((x, k) => x.addEventListener('click', () => go(k))); $$('[data-tint]', box).forEach(x => x.addEventListener('click', () => with3d('explode', v => v.set({ tint: x.dataset.tint })))); go(0); }

  // ---- 06 clienteling ----
  { const box = $('#d6'), g = $('[data-go]', box), eur = $('[data-eur]', box), col = $('[data-col]', box), sl = $('.slack', box), out = $('[data-out]', box);
    let used = false; const flip = () => { const on = box.classList.toggle('go'); g.textContent = on ? g.dataset.b : g.dataset.a; }; g.addEventListener('click', () => { used = true; flip(); });
    seen($('.d6-f', box), () => setTimeout(() => { if (!used) flip(); }, reduce ? 0 : 1500), .7);
    const up = () => { const v = +eur.value; out.textContent = fr ? v.toLocaleString('fr-FR') + ' €' : '€' + v.toLocaleString('en-GB'); sl.dataset.on = v > 1000 || col.checked ? 1 : 0; }; eur.addEventListener('input', up); col.addEventListener('change', up); up(); }

  // ---- 07 reviews ----
  { const box = $('#d7'), g = $('[data-go]', box), st = $$('.d7-s button', box), cnt = $$('.cnt>i', box), n = $('[data-f=n]', box), fit = $('.fit', box), fb = $$('.fit .vseg button', box), pl = player(); let ts = [];
    st.forEach(b => { b.dataset.l = b.textContent; b.setAttribute('aria-label', b.textContent); });
    const step = k => { ts.forEach(clearTimeout); ts = []; box.dataset.s = k; st.forEach((b, i) => { b.classList.toggle('done', i < k - 1); b.classList.toggle('cur', i === k - 1); });
      const c = v => { n.textContent = v; cnt.forEach((x, i) => x.classList.toggle('on', i < v)); }; if (k < 6) c(0); else if (k === 6 && !reduce) [1, 2, 3].forEach(v => ts.push(setTimeout(() => c(v), v * 350))); else c(3);
      with3d('nose', v => v.set(k >= 6 ? { zoom: 2.3, ry: -.22, rx: .08, py: .2 } : { zoom: .95, ry: -.45 + k * .12, rx: .1, py: 0 })); };
    const run = () => { step(1); g.textContent = g.dataset.b; pl.run([2, 3, 4, 5, 6, 7, 8].map(k => [k === 7 ? 1700 : 950, () => step(k)])); };
    let used = false; box.addEventListener('click', () => { used = true; }, true); seen(box, () => setTimeout(() => { if (!used) run(); }, 900), .5); g.addEventListener('click', run); st.forEach((b, i) => b.addEventListener('click', () => { pl.stop(); g.textContent = g.dataset.b; step(i + 1); }));
    fb.forEach((b, i) => b.addEventListener('click', () => { press(fb, i); fit.classList.toggle('b', !!i); })); fit.classList.add('b'); step(1); }

  // ---- ecosystem ----
  { const box = $('#eco'), g = $('.eco-g', box), svg = $('svg', box), tabs = $$('[data-u]', box), nodes = $$('.lay button', box), x = $('.eco-x', box), pl = player(); let cur = 0, shown = 0;
    const path = () => tabs[cur].dataset.path.split('|').map(l => l.split(' ').map(k => $('#e-' + k)));
    const links = () => { const P = path().slice(0, shown), G = g.getBoundingClientRect(), col = getComputedStyle(g).gridTemplateColumns.split(' ').length > 1; let h = '';
      for (let i = 1; i < P.length; i++) for (const a of P[i - 1]) for (const b of P[i]) { const A = a.getBoundingClientRect(), B = b.getBoundingClientRect(); if (!col && a !== P[i - 1].at(-1) && b !== P[i][0]) continue; let x1, y1, x2, y2;
        if (col) { x1 = A.right - G.left; y1 = A.top + A.height / 2 - G.top; x2 = B.left - G.left; y2 = B.top + B.height / 2 - G.top; const m = (x2 - x1) / 2; h += `<path d="M${x1} ${y1}C${x1 + m} ${y1} ${x2 - m} ${y2} ${x2} ${y2}"/>`; }
        else { x1 = A.left + A.width / 2 - G.left; y1 = A.bottom - G.top; x2 = B.left + B.width / 2 - G.left; y2 = B.top - G.top; const m = (y2 - y1) / 2; h += `<path d="M${x1} ${y1}C${x1} ${y1 + m} ${x2} ${y2 - m} ${x2} ${y2}"/>`; } }
      svg.innerHTML = h; };
    const go = k => { cur = k; shown = 0; press(tabs, k); nodes.forEach(n => { n.classList.remove('lit'); n.setAttribute('aria-pressed', false); }); svg.innerHTML = ''; x.textContent = tabs[k].dataset.x;
      const P = path(); pl.run(P.map((l, i) => [i ? 600 : 100, () => { shown = i + 1; l.forEach(n => n.classList.add('lit')); links(); }])); };
    tabs.forEach((b, k) => b.addEventListener('click', () => go(k))); $('[data-re]', box).addEventListener('click', () => go(cur));
    nodes.forEach(n => n.addEventListener('click', () => { const on = n.getAttribute('aria-pressed') !== 'true'; nodes.forEach(m => m.setAttribute('aria-pressed', on && m === n)); x.textContent = on ? n.dataset.x : tabs[cur].dataset.x; }));
    new ResizeObserver(links).observe(g); x.textContent = tabs[0].dataset.x; seen(box, () => go(0), .25); }
})();
