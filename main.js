(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // mobile nav
  const nav = document.querySelector('.nav'), burger = document.querySelector('.burger');
  burger && burger.addEventListener('click', () => {
    const o = nav.classList.toggle('open'); burger.setAttribute('aria-expanded', o);
  });
  document.querySelectorAll('.links a').forEach(a => a.addEventListener('click', () => nav.classList.remove('open')));

  // counters
  const count = el => {
    const n = +el.dataset.count, dec = (el.dataset.count.split(".")[1] || "").length, fr = document.documentElement.lang !== "en", pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    if (reduce) return;
    const t0 = performance.now(), d = 1600;
    const step = t => {
      const p = Math.min(1, (t - t0) / d), x = (n * (1 - Math.pow(1 - p, 3))).toFixed(dec), v = fr ? x.replace(".", ",") : x;
      el.textContent = pre + v + suf; if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  // reveal on scroll
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in');
    e.target.querySelectorAll('[data-count]').forEach(count);
    io.unobserve(e.target);
  }), { threshold: .12 });
  document.querySelectorAll('.rv').forEach((el, i) => { el.style.transitionDelay = (i % 4) * 70 + 'ms'; io.observe(el); });

  // scroll spy
  const links = [...document.querySelectorAll('.links a')];
  const spy = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) links.forEach(a => a.classList.toggle('on', a.getAttribute('href').endsWith('#' + e.target.id)));
  }), { rootMargin: '-45% 0px -50% 0px' });
  document.querySelectorAll('section[id]').forEach(s => spy.observe(s));

  if (!reduce && matchMedia('(hover: hover)').matches) {
    // 3D tilt on cards
    document.querySelectorAll('.cert, .mini').forEach(c => {
      c.addEventListener('mousemove', ev => {
        const r = c.getBoundingClientRect(), x = (ev.clientX - r.left) / r.width - .5, y = (ev.clientY - r.top) / r.height - .5;
        c.style.transform = `perspective(900px) rotateY(${x * 8}deg) rotateX(${-y * 8}deg) translateY(-4px)`;
      });
      c.addEventListener('mouseleave', () => { c.style.transform = ''; });
    });
    // hero parallax
    const stage = document.querySelector('.stage');
    stage && addEventListener('scroll', () => {
      const y = Math.min(scrollY, 700);
      stage.style.transform = `translateY(${y * -0.08}px)`;
    }, { passive: true });
  }

  // n8n lab animation
  const flow = document.getElementById('flow');
  if (flow) {
    const nodes = flow.querySelectorAll('.node'), pipes = flow.querySelectorAll('.pipe'),
      lis = flow.querySelectorAll('.wf li'), ms = document.querySelectorAll('.m'),
      evt = flow.querySelector('.evt'), bubble = flow.querySelector('.bubble');
    const spots = ['Chamonix · UV 8', 'Nice · UV 7', 'Zermatt · UV 9'];
    let turn = 0, started = false;
    const wait = t => new Promise(r => setTimeout(r, t));
    const reset = () => {
      nodes.forEach(n => n.classList.remove('act', 'sent')); pipes.forEach(p => p.classList.remove('run'));
      lis.forEach(l => l.classList.remove('done')); ms.forEach(m => m.classList.remove('on'));
    };
    const cycle = async () => {
      reset();
      evt.textContent = `forecast · ${spots[turn]}`;
      bubble.textContent = bubble.getAttribute('data-' + turn);
      nodes[0].classList.add('act'); await wait(900);
      pipes[0].classList.add('run'); await wait(900); nodes[0].classList.remove('act');
      nodes[1].classList.add('act');
      for (const l of lis) { await wait(550); l.classList.add('done'); }
      await wait(400); pipes[1].classList.add('run'); await wait(900); nodes[1].classList.remove('act');
      nodes[2].classList.add('act', 'sent');
      for (const m of ms) { await wait(350); m.classList.add('on'); }
      await wait(2600); turn = (turn + 1) % spots.length;
    };
    if (reduce) { nodes[2].classList.add('sent'); lis.forEach(l => l.classList.add('done')); ms.forEach(m => m.classList.add('on')); }
    else new IntersectionObserver(async ([e]) => {
      if (!e.isIntersecting || started) return; started = true;
      for (;;) await cycle();
    }, { threshold: .3 }).observe(flow);
  }

  // dotted globe with 8 markets
  const cv = document.getElementById('globe');
  if (cv) {
    const ctx = cv.getContext('2d'), W = cv.width, R = W * 0.42, C = W / 2;
    const markets = JSON.parse(cv.dataset.markets);
    // evenly spaced dots over the whole sphere (Fibonacci lattice)
    const pts = [], N = 900, ga = Math.PI * (3 - Math.sqrt(5));
    for (let i = 0; i < N; i++) {
      const y = 1 - (i / (N - 1)) * 2, th = ga * i;
      pts.push([Math.asin(y) * 180 / Math.PI, ((th * 180 / Math.PI) % 360) - 180]);
    }
    const tilt = -0.35;
    const proj = (la, lo, rot) => {
      const p = la * Math.PI / 180, l = (lo + rot) * Math.PI / 180;
      const x = Math.cos(p) * Math.sin(l), y = Math.sin(p), z = Math.cos(p) * Math.cos(l);
      const y2 = y * Math.cos(tilt) - z * Math.sin(tilt), z2 = y * Math.sin(tilt) + z * Math.cos(tilt);
      return [C + x * R, C - y2 * R, z2];
    };
    let rot = 20, t = 0, visible = true;
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(cv);
    const draw = () => {
      ctx.clearRect(0, 0, W, W);
      const g = ctx.createRadialGradient(C - R * .3, C - R * .3, R * .1, C, C, R);
      g.addColorStop(0, '#fbfbfb'); g.addColorStop(1, '#e9e9ec');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(C, C, R, 0, 7); ctx.fill();
      for (const [la, lo] of pts) {
        const [x, y, z] = proj(la, lo, rot); if (z < 0) continue;
        ctx.fillStyle = `rgba(11,11,12,${0.08 + z * 0.35})`; ctx.beginPath(); ctx.arc(x, y, 1.2 + z * 1.2, 0, 7); ctx.fill();
      }
      const vis = markets.map(([la, lo]) => proj(la, lo, rot)).filter(p => p[2] > 0.05);
      ctx.strokeStyle = 'rgba(255,77,46,.35)'; ctx.lineWidth = 1.4;
      for (let i = 1; i < vis.length; i++) {
        const a = vis[0], b = vis[i];
        ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo((a[0] + b[0]) / 2, Math.min(a[1], b[1]) - 50, b[0], b[1]); ctx.stroke();
      }
      const pulse = (t % 70) / 70;
      for (const [x, y, z] of vis) {
        ctx.fillStyle = `rgba(255,77,46,${(1 - pulse) * 0.35 * z})`; ctx.beginPath(); ctx.arc(x, y, 6 + pulse * 16, 0, 7); ctx.fill();
        ctx.fillStyle = '#ff4d2e'; ctx.beginPath(); ctx.arc(x, y, 6, 0, 7); ctx.fill();
        ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x, y, 2.2, 0, 7); ctx.fill();
      }
      ctx.fillStyle = '#0b0b0c'; ctx.font = '600 22px Inter, sans-serif'; ctx.textAlign = 'center';
      ctx.fillText(cv.dataset.label || '', C, W - 8);
    };
    const loop = () => { if (visible) { rot -= 0.18; t++; draw(); } requestAnimationFrame(loop); };
    reduce ? draw() : loop();
  }
})();
