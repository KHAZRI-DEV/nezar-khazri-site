import * as T from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
const W = 1.02, H = 2.1, SW = .94, SH = 2.02;
const rr = (w, h, r) => { const s = new T.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s; };
export function create(cv, o) {
  let R; try { R = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true }); } catch (e) { return null; }
  R.toneMapping = T.ACESFilmicToneMapping; const S = new T.Scene(), cam = new T.PerspectiveCamera(28, 1, .1, 30), pm = new T.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture; pm.dispose();
  const key = new T.DirectionalLight(0xffffff, 2); key.position.set(2, 3, 4); S.add(key);
  const root = new T.Group(); S.add(root);
  const bg = new T.ExtrudeGeometry(rr(W, H, .16), { depth: .07, bevelEnabled: true, bevelSize: .018, bevelThickness: .018, bevelSegments: 4, curveSegments: 16 }); bg.center();
  const body = new T.MeshPhysicalMaterial({ color: 0x1a1a1e, metalness: .85, roughness: .32, clearcoat: .6 });
  const sg = new T.ShapeGeometry(rr(SW, SH, .125), 16), p = sg.attributes.position, uv = sg.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / SW + .5, p.getY(i) / SH + .5);
  const ng = new T.ShapeGeometry(rr(.26, .07, .034), 8), nm = new T.MeshBasicMaterial({ color: 0x000000 }), cg = new T.CylinderGeometry(.012, .012, .2, 10);
  const mxA = R.capabilities.getMaxAnisotropy();
  const tex = o.posts.map(() => null), draw = i => { if (tex[i]) return tex[i]; const c = document.createElement('canvas'); c.width = 560; c.height = 1204; const x = c.getContext('2d'); x.fillStyle = '#0c0f14'; x.fillRect(0, 0, 560, 1204); const t = tex[i] = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = mxA; const im = new Image(); im.onload = () => { const a = Math.max(560 / im.width, 1204 / im.height) * 1.25; x.filter = 'blur(38px) brightness(.5)'; x.drawImage(im, 280 - im.width * a / 2, 602 - im.height * a / 2, im.width * a, im.height * a); x.filter = 'none'; const s = Math.min(560 / im.width, 1040 / im.height), w = im.width * s, h = im.height * s; x.drawImage(im, 280 - w / 2, 610 - h / 2, w, h); t.needsUpdate = true; kick(); }; im.src = o.posts[i].src; return t; };
  const vt = new T.VideoTexture(o.video); vt.colorSpace = T.SRGBColorSpace; const vm = new T.Mesh(new T.PlaneGeometry(SW, SW * 792 / 540), new T.MeshBasicMaterial({ map: vt, toneMapped: false })); vm.position.set(0, -.013, .058); vm.visible = false;
  const sc = document.createElement('canvas'); sc.width = sc.height = 128; const sx = sc.getContext('2d'), gr = sx.createRadialGradient(64, 64, 4, 64, 64, 62); gr.addColorStop(0, 'rgba(0,0,0,.4)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); sx.fillStyle = gr; sx.fillRect(0, 0, 128, 128); const sm = new T.MeshBasicMaterial({ map: new T.CanvasTexture(sc), transparent: true, depthWrite: false });
  const N = o.posts.length, ph = o.posts.map((q, i) => { const g = new T.Group(); g.add(new T.Mesh(bg, body)); const s = new T.Mesh(sg, new T.MeshBasicMaterial({ toneMapped: false })); s.position.z = .0545; g.add(s); const n = new T.Mesh(ng, nm); n.position.set(0, SH / 2 - .085, .0605); g.add(n); const b = new T.Mesh(cg, body); b.position.set(W / 2 + .02, .35, 0); g.add(b); const h = new T.Mesh(new T.PlaneGeometry(1.7, .5), sm); h.rotation.x = -Math.PI / 2; h.position.y = -H / 2 - .1; g.add(h); g.userData = { i, s, x: 0, z: 0, r: 0, k: 0 }; root.add(g); if (q.v) g.add(vm); return g; });
  let cur = o.cur, rx = 0, ry = 0, tx = 0, ty = 0, vis = false, raf = 0, drag = null, moved = 0;
  const off = i => { let d = (i - cur + N) % N; if (d > N / 2) d -= N; return d; };
  const goal = g => { const d = off(g.userData.i), a = Math.abs(d); return { x: Math.sign(d) * (a ? 1.42 + (a - 1) * .95 : 0), z: a ? -.5 - a * .45 : .25, r: -Math.sign(d) * (a ? .55 : 0) - (a ? 0 : .22), k: a < 2 ? 1 : a < 3 && wide() ? 1 : 0 }; };
  const wide = () => cam.aspect > 1.5;
  ph.forEach(g => { const q = goal(g); Object.assign(g.userData, q, { r: q.r + 1.4, k: q.k }); });
  const size = () => { const w = cv.clientWidth, h = cv.clientHeight; R.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); R.setSize(w, h, false); cam.aspect = w / h; cam.position.set(0, .12, cam.aspect < .95 ? 6.1 : 5.7); cam.lookAt(0, -.02, 0); cam.updateProjectionMatrix(); };
  const loop = () => { raf = 0; let d = 0; if (!drag) tx *= .94, ty *= .94; for (const [a, b] of [[tx, rx], [ty, ry]]) d += Math.abs(a - b); rx += (tx - rx) * .12; ry += (ty - ry) * .12;
    for (const g of ph) { const u = g.userData, q = goal(g); for (const k in q) { const v = (q[k] - u[k]) * .085; u[k] += v; d += Math.abs(v); } g.visible = u.k > .03; g.position.set(u.x, 0, u.z); g.rotation.set(off(u.i) ? 0 : ry, u.r + (off(u.i) ? rx * .25 : rx), 0); g.scale.setScalar(.6 + .4 * u.k); if (g.visible && !u.s.material.map) { u.s.material.map = draw(u.i); u.s.material.needsUpdate = true; } }
    vm.visible = !o.video.paused || o.video.currentTime > 0; try { R.render(S, cam); } catch (e) { vis = false; cv.classList.remove('ready'); return; } cv.classList.add('ready'); if (vis && (d > .0006 || drag || !o.video.paused || Math.abs(tx) + Math.abs(ty) > .002)) raf = requestAnimationFrame(loop); };
  const kick = () => { if (!raf && vis) raf = requestAnimationFrame(loop); };
  new ResizeObserver(() => { size(); kick(); }).observe(cv); new IntersectionObserver(([e]) => { vis = e.isIntersecting; kick(); }).observe(cv); o.video.addEventListener('play', kick);
  cv.addEventListener('pointerdown', e => { drag = [e.clientX, e.clientY]; moved = 0; cv.setPointerCapture(e.pointerId); kick(); });
  cv.addEventListener('pointermove', e => { if (!drag) return; const dx = e.clientX - drag[0]; moved = Math.max(moved, Math.abs(dx)); tx = Math.max(-1.1, Math.min(1.1, dx * .006)); ty = Math.max(-.3, Math.min(.3, (e.clientY - drag[1]) * .003)); });
  cv.addEventListener('pointerup', e => { const w = cv.getBoundingClientRect(); if (drag && moved < 6) { const f = (e.clientX - w.left) / w.width - .5; if (Math.abs(f) > (wide() ? .13 : .28)) o.pick(cur + Math.sign(f)); } drag = null; }); cv.addEventListener('pointercancel', () => { drag = null; });
  cv.addEventListener('webglcontextlost', () => { vis = false; cv.classList.remove('ready'); });
  size(); return { show(i) { cur = (i + N) % N; kick(); } };
}
