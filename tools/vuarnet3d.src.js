// Original procedural eyewear model + tiny multi-view renderer (one WebGL context, several 2D canvases).
import { WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, Shape, Path, ExtrudeGeometry, BufferGeometry, Float32BufferAttribute,
  MeshPhysicalMaterial, MeshStandardMaterial, MeshBasicMaterial, CylinderGeometry, SphereGeometry, PlaneGeometry, BoxGeometry, DirectionalLight,
  PMREMGenerator, CanvasTexture, Color, Vector3, AdditiveBlending, MultiplyBlending, DoubleSide, BackSide, ACESFilmicToneMapping, SRGBColorSpace,
  EquirectangularReflectionMapping } from 'three';
import { toCreasedNormals } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const TINTS = { // [colour, opacity]
  grey: ['#15171a', .9], brown: ['#351a0c', .9], blue: ['#0a2747', .9], green: ['#1d3021', .88], amber: ['#5a2c0a', .84], night: ['#0b0b0c', .94], clear: ['#b9c6cf', .13]
};
let R, scene, cam, G = {}, envs = {}, ok = null;
const CX = 3.55, wrap = x => -0.021 * x * x;

// lens outline, soft pilot / panto shape, relative to lens centre. side = 1 (temple side is +x)
const outline = (th, off = 0) => {
  const c = Math.cos(th), sn = Math.sin(th), n = 2.75, f = Math.pow(Math.pow(Math.abs(c), n) + Math.pow(Math.abs(sn), n), -1 / n);
  let x = c * f * 2.72, y = sn * f * 2.08;
  const d = (1 - y / 2.08) / 2;                 // 0 at the brow, 1 at the bottom
  x *= 1 - .24 * d * d;                         // trapezoid: wide brow, narrower bottom
  x += .2 * d;                                 // room for the nose
  y += .2 * (x / 2.72) * (1 - d) + .05 * (1 - (x / 2.72) ** 2); // lifted, slightly arched brow
  const l = Math.hypot(x, y); return [x + off * x / l, y + off * y / l];
};
const bend = g => { const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) + wrap(p.getX(i)));
  const n = g.attributes.normal, v = new Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(n, i); v.x += .042 * p.getX(i) * v.z; v.normalize(); n.setXYZ(i, v.x, v.y, v.z); } return g; };

function frontGeometry() {
  const RIM = .17, a = 2.3, b = 3.2, pts = [], N = 90;                         // angles where the bridge leaves the rim
  for (let i = 0; i <= N; i++) { const th = a - (a - (b - Math.PI * 2)) * i / N, [x, y] = outline(th, RIM + .2 * Math.max(0, Math.sin(th)) + .34 * Math.exp(-(((th - .5) / .3) ** 2))); pts.push([x + CX, y]); }
  const s = new Shape(); s.moveTo(-pts[0][0], pts[0][1]);
  s.bezierCurveTo(-pts[0][0] * .5, pts[0][1] - .1, pts[0][0] * .5, pts[0][1] - .1, pts[0][0], pts[0][1]);
  pts.forEach(p => s.lineTo(p[0], p[1]));
  const e = pts[N]; s.bezierCurveTo(e[0] * .7, e[1] + .85, -e[0] * .7, e[1] + .85, -e[0], e[1]);
  for (let i = N; i >= 0; i--) s.lineTo(-pts[i][0], pts[i][1]);
  for (const k of [1, -1]) { const h = new Path(); for (let i = 0; i <= 96; i++) { const [x, y] = outline(k * i / 96 * Math.PI * 2, -.02); i ? h.lineTo(k * (x + CX), y) : h.moveTo(k * (x + CX), y); } s.holes.push(h); }
  const g = new ExtrudeGeometry(s, { depth: .34, bevelEnabled: true, bevelThickness: .15, bevelSize: .13, bevelSegments: 8, curveSegments: 24 });
  g.translate(0, 0, -.17); return bend(toCreasedNormals(g, .6));
}
function lensGeometry(k) {
  const NR = 14, NT = 72, pos = [], idx = [];
  const put = (r, t, face) => { const [x, y] = outline(t / NT * Math.PI * 2, .05), X = k * (x * r + CX), Y = y * r;
    pos.push(X, Y, wrap(X) + (1 - r * r) * .34 + (face ? -.07 : .07)); };
  for (const f of [0, 1]) for (let r = 0; r <= NR; r++) for (let t = 0; t <= NT; t++) put(r / NR, t, f);
  const W = NT + 1, off = W * (NR + 1), q = (a, b, c, d, flip) => flip ? idx.push(a, c, b, b, c, d) : idx.push(a, b, c, b, d, c);
  for (const f of [0, 1]) for (let r = 0; r < NR; r++) for (let t = 0; t < NT; t++) { const i = f * off + r * W + t; q(i, i + 1, i + W, i + W + 1, (k > 0) !== (f === 1)); }
  for (let t = 0; t < NT; t++) { const i = NR * W + t; q(i, i + 1, i + off, i + off + 1, k > 0); }
  const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
function templeGeometry(k) {
  const L = 60, S = 20, pos = [], idx = [];
  for (let i = 0; i <= L; i++) {
    const u = i / L, z = -u * 13.2, ear = Math.max(0, (u - .7) / .3), y = -ear * ear * 3.1 + .02 * u, x = k * (-.55 * u * u + Math.sin(u * Math.PI) * .22);
    const h = .62 - .3 * Math.min(1, u * 2.1) + ear * .12, w = .19 - .04 * u, end = u > .97 ? Math.sqrt(Math.max(0.02, 1 - ((u - .97) / .03) ** 2)) : 1, sl = ear * .9;
    for (let j = 0; j <= S; j++) { const t = j / S * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), n = 3.2, f = Math.pow(Math.abs(c) ** n + Math.abs(s) ** n, -1 / n);
      pos.push(x + c * f * w * end, y + s * f * h * end * Math.cos(sl * .6), z + s * f * h * end * Math.sin(sl)); }
  }
  const W = S + 1; for (let i = 0; i < L; i++) for (let j = 0; j < S; j++) { const a = i * W + j; idx.push(a, a + 1, a + W, a + 1, a + W + 1, a + W); }
  for (const i of [0, L]) { const c = pos.length / 3, b = i * W; let x = 0, y = 0, z = 0; for (let j = 0; j < S; j++) { x += pos[(b + j) * 3]; y += pos[(b + j) * 3 + 1]; z += pos[(b + j) * 3 + 2]; }
    pos.push(x / S, y / S, z / S); for (let j = 0; j < S; j++) i ? idx.push(c, b + j + 1, b + j) : idx.push(c, b + j, b + j + 1); }
  const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(pos, 3)); g.setIndex(idx); return toCreasedNormals(g, .8);
}
// environments -------------------------------------------------------------
const cv = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return c; };
const equi = f => { const t = new CanvasTexture(cv(1024, 512, f)); t.colorSpace = SRGBColorSpace; t.mapping = EquirectangularReflectionMapping; const p = new PMREMGenerator(R), e = p.fromEquirectangular(t).texture; t.dispose(); p.dispose(); return e; };
const grad = (c, w, h, st) => { const g = c.createLinearGradient(0, 0, 0, h); st.forEach(([o, k]) => g.addColorStop(o, k)); c.fillStyle = g; c.fillRect(0, 0, w, h); };
const ridge = (c, w, h, y, a, col, seed) => { c.fillStyle = col; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w; x += 8) c.lineTo(x, y - a * Math.abs(Math.sin(x * .013 + seed) * .6 + Math.sin(x * .037 + seed * 2) * .4)); c.lineTo(w, h); c.fill(); };
const ENV = {
  studio: (c, w, h) => { grad(c, w, h, [[0, '#dcdce0'], [.5, '#8d8d93'], [1, '#3a3a3e']]); c.fillStyle = '#fff'; c.fillRect(60, 60, 250, 120); c.fillRect(400, 30, 230, 80); c.fillRect(740, 90, 60, 230); c.fillStyle = '#0b0b0c'; c.fillRect(330, 130, 40, 260); c.fillRect(660, 120, 50, 260); },
  mountain: (c, w, h) => { grad(c, w, h, [[0, '#2f6fb8'], [.45, '#bcdcf4'], [1, '#fff']]); ridge(c, w, h, 270, 130, '#7d9cba', 1); ridge(c, w, h, 300, 90, '#fff', 3); c.fillStyle = '#fff'; c.beginPath(); c.arc(300, 90, 34, 0, 7); c.fill(); },
  glacier: (c, w, h) => { grad(c, w, h, [[0, '#123e7a'], [.45, '#8fc2ea'], [1, '#eef6fc']]); ridge(c, w, h, 290, 190, '#dcebf7', 2); ridge(c, w, h, 310, 80, '#fff', 5); c.fillStyle = '#fff'; c.beginPath(); c.arc(700, 80, 34, 0, 7); c.fill(); },
  sea: (c, w, h) => { grad(c, w, h, [[0, '#3f8fd6'], [.49, '#d6eefb'], [.5, '#0f5f97'], [1, '#0b3c66']]); c.fillStyle = 'rgba(255,255,255,.85)'; for (let i = 0; i < 260; i++) c.fillRect((i * 137) % w, 258 + (i * 53) % 150, 14 + i % 22, 2); c.beginPath(); c.arc(360, 110, 32, 0, 7); c.fill(); },
  city: (c, w, h) => { grad(c, w, h, [[0, '#9fb9cf'], [.5, '#f3e6d6'], [1, '#6f6f76']]); for (let i = 0; i < 40; i++) { const b = 50 + (i * 71) % 90; c.fillStyle = i % 2 ? '#4a4a52' : '#77777f'; c.fillRect(i * 27, 270 - b, 24, b + 40); } },
  heat: (c, w, h) => { grad(c, w, h, [[0, '#e88a3a'], [.5, '#ffe3b0'], [1, '#8a4a22']]); c.fillStyle = '#fff'; c.beginPath(); c.arc(420, 120, 60, 0, 7); c.fill(); }
};
const env = n => envs[n] || (envs[n] = equi(ENV[n]));

function init() {
  if (ok !== null) return ok;
  try {
    R = new WebGLRenderer({ antialias: true, powerPreference: 'low-power' });
    R.toneMapping = ACESFilmicToneMapping; R.toneMappingExposure = 1.05; R.setPixelRatio(1); R.autoClear = false;
  } catch (e) { return ok = false; }
  R.domElement.addEventListener('webglcontextlost', e => { e.preventDefault(); ok = false; views.forEach(v => v.cv.classList.remove('ready')); });
  scene = new Scene(); cam = new PerspectiveCamera(24, 1, .1, 200); scene.environment = env('studio');
  const key = new DirectionalLight('#fff', 1.6); key.position.set(6, 10, 9); scene.add(key);
  const acetate = new MeshPhysicalMaterial({ color: '#0c0c0d', roughness: .22, clearcoat: 1, clearcoatRoughness: .06, envMapIntensity: 1.15 });
  const steel = new MeshStandardMaterial({ color: '#d6d6da', metalness: 1, roughness: .25 });
  const root = G.root = new Group(); scene.add(root);
  root.add(G.front = new Group());
  G.front.add(new Mesh(frontGeometry(), acetate));
  for (const k of [1, -1]) {                                        // nose pads
    const n = new Mesh(new SphereGeometry(1, 24, 16), acetate); n.scale.set(.15, .5, .3); n.position.set(k * 1.0, -.62, -.34); n.rotation.set(.2, k * .5, k * -.34); G.front.add(n);
  }
  G.lenses = []; G.temples = []; G.tint = new MeshBasicMaterial({ transparent: true, depthWrite: false, side: DoubleSide });
  G.gloss = new MeshPhysicalMaterial({ color: '#000', roughness: .02, ior: 1.55, blending: AdditiveBlending, transparent: true, depthWrite: false });
  for (const k of [1, -1]) {
    const L = new Group(), g = lensGeometry(k), a = new Mesh(g, G.tint), b = new Mesh(g, G.gloss); a.renderOrder = 2; b.renderOrder = 3; L.add(a, b); L.userData.k = k; root.add(L); G.lenses.push(L);
    const T = new Group(), x = k * 6.5; T.position.set(x, 1.05, wrap(6.5) - .1); T.userData = { k, x, z: T.position.z };
    const arm = new Mesh(templeGeometry(k), acetate); arm.position.z = -.12; T.add(arm);
    const lug = new Mesh(new BoxGeometry(.4, .5, .4), acetate); lug.position.set(k * .06, 0, .04); G.front.add(lug.clone().translateX(x).translateY(1.05).translateZ(wrap(6.5) - .05));
    for (const y of [-.26, 0, .26]) { const h = new Mesh(new CylinderGeometry(.09, .09, .2, 20), steel); h.position.set(k * -.24, y, -.16); T.add(h); }
    const dot = new Mesh(new CylinderGeometry(.07, .07, .05, 20), steel); dot.rotation.z = Math.PI / 2; dot.position.set(k * .2, 0, -.7); T.add(dot);
    root.add(T); G.temples.push(T);
  }
  const sh = new CanvasTexture(cv(256, 128, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.save(); c.scale(1, .5); const g = c.createRadialGradient(128, 128, 0, 128, 128, 124); g.addColorStop(0, 'rgba(0,0,0,.42)'); g.addColorStop(.5, 'rgba(0,0,0,.16)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, 256, 256); c.restore(); }));
  G.shadow = new Mesh(new PlaneGeometry(19, 5.2), new MeshBasicMaterial({ map: sh, blending: MultiplyBlending, premultipliedAlpha: true, transparent: true, depthWrite: false, toneMapped: false })); G.shadow.position.set(0, -3.5, -4); scene.add(G.shadow);
  return ok = true;
}

// views ----------------------------------------------------------------------
const views = new Set(), num = ['rx', 'ry', 'zoom', 'px', 'py', 'ex', 'fold', 'split', 'op'], reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const v3 = new Vector3();
function paint(v) {
  const r = v.cv.getBoundingClientRect(); if (!r.width) return;
  const mobile = innerWidth < 760, dpr = mobile ? Math.min(devicePixelRatio || 1, 1.75) : Math.max(1.5, Math.min(devicePixelRatio || 1, 2)), w = Math.round(r.width * dpr), h = Math.round(r.height * dpr);
  if (v.cv.width !== w || v.cv.height !== h) { v.cv.width = w; v.cv.height = h; }
  const cw = R.domElement.width, ch = R.domElement.height; if (cw !== w || ch !== h) R.setSize(w, h, false);
  const s = v.s, fit = Math.max(1, 1.6 / (w / h)); cam.aspect = w / h; const d = 29 * fit / s.zoom; cam.position.set(s.px, s.py, d); cam.lookAt(s.px, s.py, 0); cam.updateProjectionMatrix();
  const q = G.root; q.rotation.set(s.rx, s.ry, 0); q.position.set(0, 0, 0); G.shadow.rotation.z = 0; G.shadow.scale.set(.55 + .45 * Math.abs(Math.cos(s.ry)), 1, 1); G.shadow.visible = v.o.shadow !== false && !v.o.dark && s.zoom < 1.6;
  for (const L of G.lenses) { const k = L.userData.k; L.position.set(k * s.ex * .7, 0, s.ex * 4.4); L.rotation.y = k * s.ex * .22; }
  for (const T of G.temples) { const { k, x, z } = T.userData; T.position.set(x + k * s.ex * .9, 1.05, z - s.ex * 2.2); T.rotation.y = -k * s.fold * 1.45; }
  G.gloss.envMap = env(v.o.env || 'studio'); G.gloss.envMapIntensity = v.o.dark ? 1.1 : 1.35;
  const pass = (col, op, x0, x1) => { G.tint.color.copy(col); G.tint.opacity = op; R.setScissor(x0, 0, x1 - x0, h); R.setClearColor(v.bg, 1); R.clear(); R.render(scene, cam); };
  R.setScissorTest(true); R.setViewport(0, 0, w, h);
  if (v.o.split) { const m = Math.round(w * s.split); if (m > 0) pass(v.col, s.op, 0, m); if (m < w) pass(new Color(TINTS.clear[0]), TINTS.clear[1], m, w); } else pass(v.col, s.op, 0, w);
  v.ctx.drawImage(R.domElement, 0, 0, w, h, 0, 0, w, h);
  if (v.o.anchor && v.o.onAnchor) { v3.set(...v.o.anchor).applyEuler(q.rotation).project(cam); v.o.onAnchor((v3.x + 1) / 2 * r.width, (1 - v3.y) / 2 * r.height); }
  if (!v.cv.classList.contains('ready')) v.cv.classList.add('ready');
}
let raf = 0, last = 0;
function tick(t) {
  raf = 0; const dt = Math.min(.05, (t - last) / 1000 || .016); last = t; let more = false;
  for (const v of views) {
    if (!v.vis || !v.dirty) continue; const k = reduce ? 1 : 1 - Math.exp(-dt * v.speed); let mv = 0;
    for (const n of num) { const goal = v.t[n] + (n === 'ry' ? v.off[0] : n === 'rx' ? v.off[1] : 0), d = goal - v.s[n]; if (Math.abs(d) > .0008) { v.s[n] += d * k; mv = 1; } else v.s[n] = goal; }
    const c = v.tc; const dc = Math.abs(c.r - v.col.r) + Math.abs(c.g - v.col.g) + Math.abs(c.b - v.col.b); if (dc > .002) { v.col.lerp(c, k); mv = 1; } else v.col.copy(c);
    paint(v); if (!mv) v.dirty = false; else more = true;
  }
  if (more) kick();
}
const kick = () => { if (!raf && ok) raf = requestAnimationFrame(t => { if (t - last > 200) last = t - 16; tick(t); }); };

export function create(canvas, o = {}) {
  if (!init()) return null;
  const base = { rx: .12, ry: -.5, zoom: 1, px: 0, py: 0, ex: 0, fold: 0, split: .5, op: .9, ...o.pose }, v = { cv: canvas, ctx: canvas.getContext('2d'), o, bg: new Color(o.bg || '#ffffff'), t: { ...base }, s: { ...base, ...(reduce ? {} : o.from) }, off: [0, 0], col: new Color(), tc: new Color(), vis: false, dirty: true, speed: o.speed || 5 };
  const dirt = () => { v.dirty = true; kick(); };
  const api = {
    set(p) { if (p.env) o.env = p.env; if (p.tint) { v.tc.set(TINTS[p.tint][0]); v.t.op = TINTS[p.tint][1]; } if ('anchor' in p) o.anchor = p.anchor; for (const n of num) if (n in p) v.t[n] = p[n]; dirt(); return api; },
    snap() { Object.assign(v.s, v.t); v.col.copy(v.tc); dirt(); return api; },
    turn(y, x = 0) { v.off = [y, x]; dirt(); }, state: v
  };
  api.set({ tint: o.tint || 'grey' }); v.col.copy(v.tc); v.s.op = v.t.op;
  new IntersectionObserver(([e]) => { v.vis = e.isIntersecting; if (v.vis) dirt(); }, { rootMargin: '80px' }).observe(canvas);
  new ResizeObserver(dirt).observe(canvas);
  if (o.drag !== false) {
    let sx, sy, by, bx, on = false; canvas.style.touchAction = 'pan-y';
    canvas.addEventListener('pointerdown', e => { on = true; sx = e.clientX; sy = e.clientY; by = v.t.ry; bx = v.t.rx; canvas.setPointerCapture(e.pointerId); canvas.classList.add('grab'); v.speed = 14; });
    canvas.addEventListener('pointermove', e => {
      if (on) { v.t.ry = by + (e.clientX - sx) * .009; v.t.rx = Math.max(-.7, Math.min(.9, bx + (e.clientY - sy) * .005)); dirt(); }
      else if (!reduce && e.pointerType === 'mouse') { const r = canvas.getBoundingClientRect(); api.turn(((e.clientX - r.left) / r.width - .5) * .36, ((e.clientY - r.top) / r.height - .5) * .2); }
    });
    const up = () => { on = false; v.speed = o.speed || 5; canvas.classList.remove('grab'); };
    canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up); canvas.addEventListener('pointerleave', () => { if (!on) api.turn(0, 0); });
    canvas.tabIndex = 0; canvas.addEventListener('keydown', e => { const d = { ArrowLeft: [-.25, 0], ArrowRight: [.25, 0], ArrowUp: [0, -.12], ArrowDown: [0, .12] }[e.key]; if (d) { e.preventDefault(); v.t.ry += d[0]; v.t.rx = Math.max(-.7, Math.min(.9, v.t.rx + d[1])); dirt(); } });
  }
  views.add(v); return api;
}
