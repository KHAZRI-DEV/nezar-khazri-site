// Portfolio experiences: home blocks and the Unitech, Dynvibe and Marcom Edge pages. All demos are local, no data leaves the page.
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, fr = document.documentElement.lang !== 'en';
  const root = document.currentScript.src.replace(/[^/]*$/, ''), D = $('#xpdata') ? JSON.parse($('#xpdata').textContent) : {};
  const fill = (box, o) => { for (const k in o) $$(`[data-f="${k}"]`, box).forEach(e => { e.textContent = o[k]; }); };
  const press = (list, i, a = 'aria-pressed') => list.forEach((b, j) => b.setAttribute(a, j === i));
  const seen = (el, fn, th = .35) => el && new IntersectionObserver((es, o) => { if (es.some(e => e.isIntersecting)) { o.disconnect(); fn(); } }, { threshold: th }).observe(el);
  const script = src => new Promise((ok, ko) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = ko; document.head.append(s); });
  const again = (el, c = 'go') => { el.classList.remove(c); void el.offsetWidth; el.classList.add(c); };
  const player = () => { let id = 0; return { stop() { id++; }, async run(steps) { const me = ++id; for (const [ms, fn] of steps) { if (!reduce) await new Promise(r => setTimeout(r, ms)); if (me !== id) return; fn(); } } }; };
  const num = (n, d = 0) => n.toLocaleString(fr ? 'fr-FR' : 'en-GB', { minimumFractionDigits: d, maximumFractionDigits: d });
  const eur = (n, d = 0) => (n < 0 ? '−' : '') + (fr ? num(Math.abs(n), d) + ' €' : '€' + num(Math.abs(n), d));

  // ---------------------------------------------------------------- globe (canvas 2D, orthographic)
  const CEN = { FR: [2.5, 46.5], US: [-98, 39], BR: [-52, -11], CN: [104, 35], KR: [128, 36.3], ID: [117, -2.5], IN: [79, 22], TH: [101, 15.5] }, RAD = Math.PI / 180;
  const globes = new Map();
  const makeGlobe = box => {
    const cv = $('canvas', box), ctx = cv.getContext('2d'), deco = 'deco' in box.dataset, dark = deco || !!box.closest('.dark'), N = JSON.parse(box.dataset.n.replace(/&#39;/g, "'"));
    let sel = box.dataset.sel.split(' ').filter(Boolean), lon = 20, lat = 18, tl = lon, tp = lat, S = 0, vis = false, raf = 0, drag = null, tour = 0, k = 0, pop = 0, last = 0;
    const near = (a, b) => a + ((b - a + 540) % 360 - 180);
    const aim = (o, p) => { tl = near(lon, o); tp = Math.max(-28, Math.min(38, p)); if (reduce) { lon = tl; lat = tp; } };
    const next = () => { const c = CEN[sel[k++ % sel.length]]; aim(c[0], c[1] * .6); };
    const select = list => { sel = list; pop = 0; clearInterval(tour); k = 0; let x = 0, y = 0, z = 0; for (const m of sel) { const [o, p] = CEN[m]; x += Math.cos(p * RAD) * Math.cos(o * RAD); y += Math.cos(p * RAD) * Math.sin(o * RAD); z += Math.sin(p * RAD); } x /= sel.length; y /= sel.length; z /= sel.length;
      if (Math.hypot(x, y, z) > .72 || reduce) aim(Math.atan2(y, x) / RAD, Math.asin(Math.max(-1, Math.min(1, z))) / RAD * .8); else { next(); tour = setInterval(() => vis && !drag && (next(), kick()), 2800); } kick(); };
    const draw = () => {
      const dpr = Math.min(devicePixelRatio || 1, 2), w = cv.clientWidth; if (!w) return; if (S !== w) { S = w; cv.width = cv.height = Math.round(w * dpr); }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, w, w); const G = window.GLOBE, C = w / 2, R = w * .44, sp = Math.sin(lat * RAD), cp = Math.cos(lat * RAD);
      const P = (o, p, h = 1) => { const a = (o - lon) * RAD, b = p * RAD, c = Math.cos(b), x = c * Math.sin(a), y = Math.sin(b), z = c * Math.cos(a); return [C + x * R * h, C - (y * cp - z * sp) * R * h, y * sp + z * cp]; };
      const g = ctx.createRadialGradient(C - R * .35, C - R * .4, R * .1, C, C, R); if (dark) { g.addColorStop(0, '#26262b'); g.addColorStop(1, '#101012'); } else { g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#ececef'); }
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(C, C, R, 0, 7); ctx.fill(); ctx.strokeStyle = dark ? '#34343a' : '#dfdfe3'; ctx.lineWidth = 1; ctx.stroke();
      const d = G.d, rgb = dark ? '255,255,255' : '11,11,12', r0 = Math.max(.7, w / 430);
      for (let i = 0; i < d.length; i += 2) { const [x, y, z] = P(d[i] / 10, d[i + 1] / 10); if (z < .02) continue; ctx.fillStyle = `rgba(${rgb},${.12 + z * .36})`; ctx.fillRect(x - r0, y - r0, r0 * 2, r0 * 2); }
      for (const m in G.c) { const on = sel.includes(m); if (!on) continue; ctx.beginPath(); for (const ring of G.c[m]) { let any = false; const pts = []; for (let i = 0; i < ring.length; i += 2) { let [x, y, z] = P(ring[i], ring[i + 1]); if (z > 0) any = true; else { const l = Math.hypot(x - C, y - C) || 1; x = C + (x - C) / l * R; y = C + (y - C) / l * R; } pts.push([x, y]); } if (!any) continue; pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); }
        ctx.fillStyle = `rgba(255,77,46,${.92 * pop})`; ctx.fill(); }
      // arcs from the first market, lifted above the surface
      if (sel.length > 1) { const v = ([o, p]) => [Math.cos(p * RAD) * Math.cos(o * RAD), Math.cos(p * RAD) * Math.sin(o * RAD), Math.sin(p * RAD)], a = v(CEN[sel[0]]); ctx.lineWidth = 1.6;
        for (const m of sel.slice(1)) { const b = v(CEN[m]), w0 = Math.acos(Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2])), H = .03 + w0 * .05; let pen = false; ctx.beginPath(); for (let t = 0; t <= pop; t += .025) { const s = Math.sin(w0), i = Math.sin((1 - t) * w0) / s, j = Math.sin(t * w0) / s, q = [0, 1, 2].map(n => a[n] * i + b[n] * j), h = 1 + Math.sin(Math.PI * t) * H, [x, y, z] = P(Math.atan2(q[1], q[0]) / RAD, Math.asin(Math.max(-1, Math.min(1, q[2]))) / RAD, h), ok = z > 0; ok && pen ? ctx.lineTo(x, y) : ctx.moveTo(x, y); pen = ok; } ctx.strokeStyle = dark ? 'rgba(255,138,61,.75)' : 'rgba(255,77,46,.6)'; ctx.stroke(); } }
      if (!deco) { ctx.font = `600 ${w < 340 ? 12 : 14}px Inter,sans-serif`; ctx.textAlign = 'center'; const used = []; for (const m of sel) { const [x, y, z] = P(...CEN[m]); if (z < .3 || pop < .6) continue; const tw = ctx.measureText(N[m]).width + 18; let ly = y - 24; while (used.some(u => Math.abs(u[0] - x) < (u[2] + tw) / 2 && Math.abs(u[1] - ly) < 26)) ly -= 27; used.push([x, ly, tw]); const lx = Math.max(tw / 2 + 2, Math.min(w - tw / 2 - 2, x)); ctx.fillStyle = dark ? '#fff' : '#0b0b0c'; ctx.beginPath(); ctx.roundRect ? ctx.roundRect(lx - tw / 2, ly - 12, tw, 24, 12) : ctx.rect(lx - tw / 2, ly - 12, tw, 24); ctx.fill(); ctx.fillStyle = dark ? '#0b0b0c' : '#fff'; ctx.fillText(N[m], lx, ly + 5); ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x, y, 2.6, 0, 7); ctx.fill(); } }
    };
    const loop = t => { raf = 0; const dt = Math.min(50, t - last || 16) / 16.7; last = t; if (deco && !reduce) { lon += .12 * dt; tl = lon; } const f = drag ? 1 : 1 - Math.pow(.93, dt); lon += (tl - lon) * f; lat += (tp - lat) * f; pop = reduce ? 1 : Math.min(1, pop + .03 * dt); draw(); if (vis && ((deco && !reduce) || drag || pop < 1 || Math.abs(tl - lon) + Math.abs(tp - lat) > .05)) raf = requestAnimationFrame(loop); };
    const kick = () => { if (!raf && vis) { last = 0; raf = requestAnimationFrame(loop); } };
    new IntersectionObserver(([e]) => { vis = e.isIntersecting; kick(); }).observe(cv); addEventListener('resize', kick);
    if (!deco) { cv.addEventListener('pointerdown', e => { drag = [e.clientX, e.clientY, lon, lat]; clearInterval(tour); cv.setPointerCapture(e.pointerId); }); cv.addEventListener('pointermove', e => { if (!drag) return; const s = 100 / (S * .44) * .57; tl = lon = drag[2] - (e.clientX - drag[0]) * s; tp = lat = Math.max(-60, Math.min(60, drag[3] + (e.clientY - drag[1]) * s)); kick(); }); ['pointerup', 'pointercancel'].forEach(n => cv.addEventListener(n, () => { drag = null; })); }
    select(sel); return { select };
  };
  let gl; const wantGlobe = (box, fn) => new IntersectionObserver((es, o) => { if (!es.some(e => e.isIntersecting)) return; o.disconnect(); (gl || (gl = script(box.dataset.src))).then(() => { const g = makeGlobe(box); globes.set(box, g); fn && fn(g); }).catch(() => {}); }, { rootMargin: '300px' }).observe(box);
  $$('.x-globe').forEach(b => { if (b.dataset.src) wantGlobe(b, g => { if (b._sel) g.select(b._sel); }); });
  const setGlobe = (b, list) => { b._sel = list; globes.get(b)?.select(list); };

  // ---------------------------------------------------------------- home: Unitech challenge selector
  const uh = $('#uhome');
  if (uh) { const tabs = $$('[role=tab]', uh), figs = $$('figure', uh), pans = $$('[role=tabpanel]', uh), n = tabs.length;
    const pick = (i, focus) => { press(tabs, i, 'aria-selected'); tabs.forEach((t, j) => { t.tabIndex = j === i ? 0 : -1; }); pans.forEach((p, j) => { p.hidden = j !== i; }); figs.forEach((f, k) => { const d = (k - i + n) % n; f.style.setProperty('--d', Math.min(d, 3)); f.classList.toggle('far', d > 2 && d < n - 1); f.classList.toggle('out', d === n - 1); }); if (focus) tabs[i].focus({ preventScroll: true }); const b = tabs[i], r = b.parentNode; r.scrollTo({ left: b.offsetLeft - r.offsetLeft - r.clientWidth / 2 + b.offsetWidth / 2, behavior: reduce ? 'auto' : 'smooth' }); };
    tabs.forEach((b, i) => { b.addEventListener('click', () => pick(i)); b.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); pick((i + d + n) % n, true); } }); }); figs.forEach((f, i) => f.addEventListener('click', () => pick(i))); pick(0); }

  // ---- home: Dynvibe study chips drive the globe
  const dh = $('#dhome');
  if (dh) { const b = $$('.x-hs button', dh), g = $('.x-globe', dh); b.forEach((x, i) => x.addEventListener('click', () => { press(b, i); setGlobe(g, x.dataset.c.split(' ')); })); }

  // ---- home: expertise tools
  $$('.x-et').forEach(box => { const out = $('.x-use', box), bs = $$('button', box); const show = b => { bs.forEach(x => x.classList.toggle('on', x === b)); out.textContent = b ? b.dataset.u : ''; }; bs.forEach(b => { b.addEventListener('pointerenter', e => e.pointerType === 'mouse' && show(b)); b.addEventListener('focus', () => show(b)); b.addEventListener('click', () => show(b)); }); });

  // ---- home: Vuarnet rate + portrait
  const mo = $('[data-morph]');
  if (mo) { const s = $('strong', mo), a = +s.dataset.from, b = +s.dataset.to, pct = n => fr ? n.toFixed(1).replace('.', ',') + ' %' : n.toFixed(1) + '%'; seen(mo, () => { if (reduce) return; s.textContent = pct(a); setTimeout(() => { const t0 = performance.now(), f = t => { const p = Math.min(1, Math.max(0, t - t0) / 1800); s.textContent = pct(a + (b - a) * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); }, 400); }, .4); }
  const po = $('.x-portrait');
  if (po && !reduce) seen(po, async () => { try {
    const cv = $('canvas', po), base = po.dataset.portrait, load = s => new Promise((ok, ko) => { const i = new Image(); i.onload = () => ok(i); i.onerror = ko; i.src = s; });
    const small = innerWidth < 761, [im, mp] = await Promise.all([load($('img', po).currentSrc || base + '.webp'), load(po.dataset.map || base + '-map.webp')]);
    const g = cv.getContext('webgl', { antialias: false, alpha: false }); if (!g) return;
    const sh = (t, s) => { const o = g.createShader(t); g.shaderSource(o, s); g.compileShader(o); return o; }, pr = g.createProgram();
    g.attachShader(pr, sh(g.VERTEX_SHADER, 'attribute vec2 a;varying vec2 u;void main(){u=a*.5+.5;gl_Position=vec4(a,0.,1.);}'));
    // small depth offset = a camera moving a few centimetres; the face itself is never warped
    g.attachShader(pr, sh(g.FRAGMENT_SHADER, `precision highp float;varying vec2 u;uniform sampler2D I,M;uniform vec2 o;uniform float z,l;const vec2 C=vec2(.6,.64);
      void main(){vec2 q=C+(u-C)/(1.+z),p=q;for(int i=0;i<8;i++){float d=texture2D(M,p).r;p=q-(o+(q-C)*z*.35)*(d-.62);}
      p=clamp(p,.001,.999);vec3 c=texture2D(I,p).rgb;float m=smoothstep(.35,.75,texture2D(M,p).g);
      if(m>0.){float s=p.x*.9+p.y*.5;float b=exp(-pow((s-l)*7.,2.))*.42+exp(-pow((s-l+.16)*22.,2.))*.18;vec3 sky=texture2D(I,vec2(1.-p.x-o.x*7.,.9-(p.y-.5)*.8+o.y*4.)).rgb;c+=m*(b*vec3(.86,.93,1.)+sky*.09);}
      gl_FragColor=vec4(c,1.);}`)); g.linkProgram(pr); if (!g.getProgramParameter(pr, g.LINK_STATUS)) return; g.useProgram(pr);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(pr, 0, 'a'); g.vertexAttribPointer(g.getAttribLocation(pr, 'a'), 2, g.FLOAT, false, 0, 0);
    g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, true); [im, mp].forEach((x, i) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, x); for (const [k, v] of [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR]]) g.texParameteri(g.TEXTURE_2D, k, v); });
    const U = n => g.getUniformLocation(pr, n), uo = U('o'), uz = U('z'), ul = U('l'); g.uniform1i(U('I'), 0); g.uniform1i(U('M'), 1);
    const c = { x: .022, y: 0, z: 0, l: -.3 }, T = { x: 0, y: 0, z: 0, l: .2 }; let vis = false, raf = 0, px = 0, py = 0;
    const aim = () => { const r = po.getBoundingClientRect(), k = Math.max(-1, Math.min(1, (r.top + r.height / 2 - innerHeight / 2) / innerHeight)); T.x = px * .02 + (small ? k * .02 : 0); T.y = py * .012 - k * .012; T.z = .11 * (1 - Math.min(1, Math.abs(k) * 1.6)); T.l = .75 - k * 1.1 + px * .35; kick(); };
    const loop = () => { raf = 0; let d = 0; for (const k in c) { const v = (T[k] - c[k]) * .055; c[k] += v; d += Math.abs(v); } const dpr = Math.min(devicePixelRatio || 1, 2), w = Math.min(im.naturalWidth, Math.round(cv.clientWidth * dpr)), h = Math.round(w * cv.clientHeight / cv.clientWidth); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } g.viewport(0, 0, w, h); g.uniform2f(uo, c.x, c.y); g.uniform1f(uz, c.z); g.uniform1f(ul, c.l); g.drawArrays(g.TRIANGLES, 0, 3); cv.classList.add('ready'); if (vis && d > .00004) raf = requestAnimationFrame(loop); };
    const kick = () => { if (!raf && vis) raf = requestAnimationFrame(loop); };
    cv.addEventListener('webglcontextlost', e => { e.preventDefault(); cv.classList.remove('ready'); vis = false; });
    new IntersectionObserver(([e]) => { vis = e.isIntersecting; if (vis) aim(); }).observe(po); addEventListener('scroll', () => vis && aim(), { passive: true }); addEventListener('resize', () => vis && aim());
    const card = po.closest('article'); card.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; const r = card.getBoundingClientRect(); px = (e.clientX - r.left) / r.width * 2 - 1; py = (e.clientY - r.top) / r.height * 2 - 1; aim(); }); card.addEventListener('pointerleave', () => { px = py = 0; aim(); });
  } catch (e) { /* the photo stays in place */ } }, .1);

  // ================================================================ Unitech page
  const um = $('#umeth');
  if (um) { const b = $$('button', um), box = $('.x-mp', um), ol = $('ol', um); const go = i => { press(b, i); b.forEach((x, j) => x.parentNode.classList.toggle('done', j <= i)); ol.style.setProperty('--w', i / 6 * 100 + '%'); fill(box, D.meth[i]); }; const pl = player(); b.forEach((x, i) => x.addEventListener('click', () => { pl.stop(); go(i); })); go(0); if (!reduce) seen(um, () => pl.run([0, 1, 2, 3, 4, 5, 6].map(i => [i ? 1500 : 300, () => go(i)])), .5); }

  const sm = $('#sim');
  if (sm) { const R = {}, O = {}, seg = $$('.vseg button', sm), st = $$('.x-stack i', sm); let n = 1; $$('[data-r]', sm).forEach(x => { R[x.dataset.r] = x; }); $$('[data-o]', sm).forEach(x => { O[x.dataset.o] = x; });
    const calc = () => { const v = {}; for (const k in R) v[k] = +R[k].value; const aov = v.p * n * [0, 1, .9, .85][n], cost = v.c * n, fee = 6, m = aov - cost - fee - v.a, or = Math.floor(v.b / v.a), gross = aov - cost - fee, sum = Math.max(aov, cost + fee + v.a);
      O.b.textContent = eur(v.b); O.p.textContent = eur(v.p); O.c.textContent = eur(v.c); O.a.textContent = eur(v.a); O.m.textContent = eur(m, 2); O.v.textContent = m >= 0 ? D.sim.ok : D.sim.ko; O.aov.textContent = eur(aov, 2); O.n.textContent = num(or); O.roas.textContent = num(aov / v.a, 1); O.be.textContent = gross > 0 ? num(aov / gross, 1) : '—'; O.t.textContent = eur(m * or); sm.classList.toggle('ko', m < 0); [cost, fee, v.a, Math.max(0, m)].forEach((x, i) => { st[i].style.width = x / sum * 100 + '%'; }); };
    for (const k in R) R[k].addEventListener('input', calc); seg.forEach((b, i) => b.addEventListener('click', () => { n = i + 1; press(seg, i); calc(); })); calc(); }

  const ty = $('#typo');
  if (ty) { const b = $$('.x-qs button', ty), ch = $('.x-chain', ty); $$('li b', ch).forEach((x, i) => x.style.setProperty('--i', i)); const go = i => { press(b, i); fill(ty, D.typo[i]); again(ch); }; b.forEach((x, i) => x.addEventListener('click', () => go(i))); go(0); }

  const sa = $('#sal');
  if (sa) { const sp = $('.x-sp', sa), rg = $('input', sp), seg = $$('.vseg button', sa); let cur = -1, raf = 0; const txt = i => { if (i !== cur) { cur = i; press(seg, i); fill(sa, D.sal[i]); } }; const set = v => { sp.style.setProperty('--p', v + '%'); rg.value = v; txt(v >= 50 ? 0 : 1); };
    const rot = () => sp.style.setProperty('--rot', Math.atan(.1 * sp.clientWidth / sp.clientHeight) / RAD + 'deg'); rot(); addEventListener('resize', rot);
    const to = v => { cancelAnimationFrame(raf); if (reduce) return set(v); const a = +rg.value, t0 = performance.now(); const f = t => { const p = Math.min(1, Math.max(0, t - t0) / 700); set(a + (v - a) * (1 - Math.pow(1 - p, 3))); if (p < 1) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
    rg.addEventListener('input', () => { cancelAnimationFrame(raf); set(+rg.value); }); seg.forEach((b, i) => b.addEventListener('click', () => to(i ? 14 : 86))); set(62); }

  const bb = $('#bb');
  if (bb) { const b = $$('.x-bl button', bb), ol = $('.x-bl', bb), ch = $$('.x-ch button', bb), pl = player(); let c = 1; const go = i => { press(b, i); b.forEach((x, j) => x.parentNode.classList.toggle('done', j <= i)); ol.style.setProperty('--w', i / 5 * 100 + '%'); bb.classList.toggle('pick', i > 3); const s = i === 5 ? D.bc[c] : D.bb[i]; fill(bb, { x: s.x, k: s.k + (fr ? ' %' : '%'), r: s.r || '' }); bb.style.setProperty('--k', s.k); };
    b.forEach((x, i) => x.addEventListener('click', () => { pl.stop(); go(i); })); ch.forEach((x, i) => x.addEventListener('click', () => { pl.stop(); c = i; press(ch, i); go(5); })); go(0); if (!reduce) seen(bb, () => pl.run([1, 2, 3, 4].map(i => [2600, () => go(i)])), .5); }

  const md = $('#mdm');
  if (md) { const h = $$('.x-hot', md), room = $('.x-room', md), ok = $('.x-ok', md); const go = i => { press(h, i); fill(room, D.hot[i]); ok.hidden = true; }; h.forEach((x, i) => x.addEventListener('click', () => go(i))); $('[data-rdv]', md).addEventListener('click', () => { ok.hidden = false; }); go(0);
    const li = $$('.x-rice li', md); const rank = anim => { const y = li.map(l => l.getBoundingClientRect().top); const s = li.map((l, i) => { const [a, b, c] = D.rice[i], e = +$('input', l).value; $('output', l).textContent = e; const v = a * b * c / 100 / e; $('strong', l).textContent = num(v, 1); return [v, i]; }).sort((a, b) => b[0] - a[0]); s.forEach(([, i], r) => { li[i].style.order = r; li[i].classList.toggle('top', !r); $('.rk', li[i]).textContent = r + 1; }); if (anim && !reduce) li.forEach((l, i) => { const d = y[i] - l.getBoundingClientRect().top; if (d) l.animate([{ transform: `translateY(${d}px)` }, { transform: 'none' }], { duration: 450, easing: 'cubic-bezier(.2,.8,.2,1)' }); }); };
    li.forEach(l => { $('input', l).addEventListener('input', () => rank(true)); }); rank(); }

  const pr = $('#pro');
  if (pr) { const seg = $$('.vseg button', pr), b = $$('.x-pf button', pr), ol = $('.x-pf', pr), pl = player(); let ap = false; const go = i => { press(b, i); b.forEach((x, j) => x.parentNode.classList.toggle('done', j <= i)); ol.style.setProperty('--w', i / 4 * 100 + '%'); pr.classList.toggle('sh', ap && i > 2); }; const mode = v => { ap = v; pr.classList.toggle('ap', v); press(seg, +v); fill(pr, { x: D.pro[+v] }); if (v) pl.run([0, 1, 2, 3, 4].map(i => [i ? 700 : 100, () => go(i)])); else { pl.stop(); go(0); } };
    seg.forEach((x, i) => x.addEventListener('click', () => mode(!!i))); b.forEach((x, i) => x.addEventListener('click', () => { pl.stop(); go(i); })); mode(false); }

  // ================================================================ Dynvibe page
  const ob = $('#obs');
  if (ob) { const st = $$('.x-hs button', ob), mk = $$('.x-mk button', ob), g = $('.x-globe', ob); let cur = 0; const go = (i, turn = true) => { cur = i; const s = D.stu[i]; press(st, i); press(mk, -1); fill(ob, s); $('[data-go]', ob).href = '#' + s.id; mk.forEach(b => b.classList.toggle('in', s.c.includes(b.dataset.m))); if (turn) setGlobe(g, s.c.split(' ')); };
    st.forEach((b, i) => b.addEventListener('click', () => go(i))); mk.forEach((b, i) => b.addEventListener('click', () => { if (!D.stu[cur].c.includes(b.dataset.m)) go(D.stu.findIndex(s => s.c.includes(b.dataset.m)), false); press(mk, i); setGlobe(g, [b.dataset.m]); })); go(0); }

  const ym = $('#ymeth');
  if (ym) { const seg = $$('.vseg button', ym), li = $$('li', ym), pl = player(); let cur = 0; const go = i => { cur = i; press(seg, i); li.forEach((l, j) => { l.classList.remove('on'); $('p', l).textContent = D.stu[i].m[j]; }); pl.run(li.map((l, j) => [j ? 750 : 120, () => l.classList.add('on')])); }; seg.forEach((b, i) => b.addEventListener('click', () => go(i))); $('[data-re]', ym).addEventListener('click', () => go(cur)); go(0); if (!reduce) { pl.stop(); seen(ym, () => go(cur), .3); } }

  const pf = $('#prof');
  if (pf) { const b = $$('.vseg button', pf), hp = $$('.x-hair path', pf); const go = i => { press(b, i); fill(pf, D.prof[i]); hp.forEach((p, k) => { p.style.stroke = D.prof[i].h[k % 3]; p.style.transitionDelay = k * 9 + 'ms'; }); }; b.forEach((x, i) => x.addEventListener('click', () => go(i))); go(0); }

  const sk = $('#skin');
  if (sk) { const rows = $$('.x-ir', sk), pl = player(); const open = (r, n) => $$('button', r).forEach((b, j) => b.setAttribute('aria-expanded', j <= n)); rows.forEach(r => $$('button', r).forEach((b, j) => b.addEventListener('click', () => { pl.stop(); open(r, b.getAttribute('aria-expanded') === 'true' && j ? j - 1 : Math.max(j, j ? j : 1)); }))); seen(sk, () => pl.run([1, 2, 3, 4].map(n => [800, () => open(rows[0], n)])), .4); }

  const te = $('#tea');
  if (te) { const b = $$('.x-cups button', te), ol = $('.x-tr', te); $$('p', ol).forEach((p, i) => p.style.setProperty('--i', i)); const go = i => { press(b, i); fill(te, D.tea[i]); again(ol); }; b.forEach((x, i) => x.addEventListener('click', () => go(i))); go(0); }

  const si = $('#spi');
  if (si) { const b = $$('[data-s]', si), v = $('[data-f=v]', si); const go = () => { const c = k => b.filter(x => x.dataset.s === k && x.getAttribute('aria-pressed') === 'true').length, d = c('d'), e = c('b'); si.style.setProperty('--t', (e - d) * 5 + 'deg'); $('.w0', si).setAttribute('r', 8 + d * 5); $('.w1', si).setAttribute('r', 8 + e * 5); v.textContent = D.spi[!d && !e ? 0 : d > e ? 1 : e > d ? 2 : 3]; }; b.forEach(x => x.addEventListener('click', () => { x.setAttribute('aria-pressed', x.getAttribute('aria-pressed') !== 'true'); go(); })); go(); }

  // ================================================================ Marcom Edge page
  const ga = $('#gantt');
  if (ga) { const r = $('input', ga), bars = $$('.x-gg i', ga); const go = () => { const w = +r.value; ga.style.setProperty('--w', w); $('output', ga).textContent = w + 1 + ' / 8'; fill(ga, { x: D.wk[w] }); bars.forEach(i => { const a = +i.dataset.a, l = +i.dataset.l; i.classList.toggle('on', w >= a && w < a + l); i.classList.toggle('past', w >= a + l); }); }; let t = 0; r.addEventListener('input', () => { clearInterval(t); go(); }); go(); if (!reduce) seen(ga, () => { t = setInterval(() => { if (+r.value > 6) return clearInterval(t); r.value = +r.value + 1; go(); }, 1900); }, .6); }

  const fi = $('#field');
  if (fi) { const li = $$('li', fi), ol = $('ol', fi), pl = player(); const go = () => { li.forEach(l => l.classList.remove('on')); ol.style.setProperty('--w', '0%'); pl.run(li.map((l, i) => [i ? 850 : 200, () => { l.classList.add('on'); ol.style.setProperty('--w', i / 4 * 100 + '%'); }])); }; $('[data-re]', fi).addEventListener('click', go); seen(fi, go); }

  const cu = $('#cul');
  if (cu) { const b = $$('.vseg button', cu), im = $$('.x-cul-i img', cu), ol = $('.x-tr', cu); $$('p', ol).forEach((p, i) => p.style.setProperty('--i', i)); const go = i => { press(b, i); im.forEach((x, j) => x.classList.toggle('on', j === i)); fill(cu, D.cul[i]); again(ol); }; b.forEach((x, i) => x.addEventListener('click', () => go(i))); go(0); }

  const ph = $('#phones');
  if (ph) { const th = $$('.x-thumbs button'), vid = $('video', ph), pb = $('[data-play]'), cap = $('.x-ph-c [data-f=cap]'), fb = $$('.x-ph-fb img', ph); let cur = 1, L = null; const N = D.posts.length, at = i => D.posts[(i + N) % N], url = p => /^data:/.test(p.src) ? p.src : root + 'assets/' + p.src;
    const label = () => { pb.textContent = (vid.paused ? '▶ ' : '❚❚ ') + (vid.paused ? pb.dataset.a : pb.dataset.b); }; vid.addEventListener('play', label); vid.addEventListener('pause', label);
    const go = i => { cur = (i + N) % N; press(th, cur); const p = at(cur); cap.textContent = p.cap; pb.hidden = !p.v; if (!p.v) vid.pause(); if (L) L.show(cur); else [-1, 0, 1].forEach((d, k) => { fb[k].src = url(at(cur + d)); }); };
    pb.addEventListener('click', () => { if (!vid.paused) return vid.pause(); if (!L && !vid.dataset.in) { vid.dataset.in = 1; vid.hidden = false; vid.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#0c0f14'; fb[1].after(vid); } vid.play().catch(() => {}); });
    th.forEach((b, i) => b.addEventListener('click', () => go(i))); go(1); label();
    new IntersectionObserver(([e]) => { if (!e.isIntersecting) vid.pause(); }).observe(ph);
    if (!reduce) seen(ph, () => script(root + 'phones3d.js').then(() => { L = window.PH3D.create($('canvas', ph), { posts: D.posts.map(p => ({ src: url(p), v: p.v })), video: vid, cur, pick: go }); }).catch(() => {}), .05); }

  // ---------------------------------------------------------------- chapter navigation: steps aside whenever it would cover a control
  const nav = $('.xrail');
  if (nav) { const as = $$('a', nav), secs = as.map(a => $(a.getAttribute('href'))), ctl = $$('main button,main input,main a,main summary'), end = $('.vend'); let cur = -1, q = 0; const upd = () => { q = 0; const m = innerHeight * .45, top = secs[0].getBoundingClientRect().top; let i = -1; secs.forEach((s, k) => { if (s.getBoundingClientRect().top < m) i = k; }); if (i !== cur) { cur = i; as.forEach((a, k) => { a.classList.toggle('on', k === Math.max(0, i)); k === i ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'); }); }
      const w = nav.offsetWidth / 2, x = innerWidth / 2, y = innerHeight - 78, hit = ctl.some(c => { const r = c.getBoundingClientRect(); return r.width && r.bottom > y && r.top < innerHeight && r.right > x - w - 8 && r.left < x + w + 8; }); nav.classList.toggle('show', top < m && (!end || end.getBoundingClientRect().top > innerHeight * .7) && (!hit || !!$(':focus-visible', nav))); };
    const ask = () => { if (!q) q = requestAnimationFrame(upd); }; addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); upd(); $$('button', nav).forEach(b => b.addEventListener('click', () => { const i = Math.max(0, Math.min(secs.length - 1, Math.max(0, cur) + +b.dataset.d)); secs[i].scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' }); })); }

  // ---------------------------------------------------------------- LinkedIn recommendations: short extract <-> full text
  $$('.x-rq button').forEach(b => b.addEventListener('click', () => { const o = b.parentNode.classList.toggle('open'); b.setAttribute('aria-expanded', o); b.textContent = o ? b.dataset.b : b.dataset.a; }));
})();
