// Widok 3D z góry: obracana makieta z gotowych kadrów policzonych w Blenderze ze śledzeniem promieni.
// Karta graficzna nic tu nie liczy (scena spaceru stoi), więc widok działa płynnie także na słabym sprzęcie.
// W pamięci trzymane są skompresowane pliki i tylko kilka rozpakowanych kadrów wokół aktualnego kąta.
import * as THREE from 'three';

const DIR = 'assets/widok/', SETS = { flat: 48, roof: 48, flat_b: 24, roof_b: 24 }, TARGET = { flat: 0.8, roof: 1.5 };
const RATIO = 25 / 32, DIST = 94, ELEV = THREE.MathUtils.degToRad(50), KEEP = 12;

export function createView({ phone, onMove }) {
  const box = document.getElementById('ov-view'), cv = document.getElementById('ov-c'), g = cv.getContext('2d', { alpha: false });
  const BG = getComputedStyle(box).backgroundColor, small = phone || Math.max(innerWidth, innerHeight) * devicePixelRatio < 1100;
  const cam = new THREE.PerspectiveCamera(THREE.MathUtils.radToDeg(2 * Math.atan(Math.tan(THREE.MathUtils.degToRad(20.9 / 2)) * RATIO)), 1 / RATIO, 1, 900);
  const files = {}, bitmaps = new Map(), pending = new Map();
  let set = 'flat', a = 0, va = 0, zoom = 1, tz = 1, px = 0, py = 0, open = false, raf = 0, last = 0, shown = '', shownI = 0, shownN = 48, dirty = true, tick = 0;
  const N = () => SETS[set], floor = () => set.split('_')[0], wrap = (i) => ((i % N()) + N()) % N();
  // i całkowite: pełny kadr; i + 0,5: kadr pośredni, lżejszy, widoczny tylko w ruchu
  const name = (s, i) => (i % 1 ? `${s}_m${String(Math.floor(i)).padStart(3, '0')}` : `${s}_${String(i).padStart(3, '0')}${small ? '_s' : ''}`);

  // pierwszy kadr to zwykły obrazek, reszta leży w paczkach: co czwarty, parzyste, nieparzyste, pośrednie
  const packs = {}, pack = (s, g) => packs[`${s}|${g}`] ??= fetch(DIR + s + (small && g !== 'm' ? '_s' : '') + `_${g}.json`).then((r) => { if (!r.ok) throw new Error(s + g); return r.json(); }).then((o) => {
    for (const k in o) { const b = atob(o[k]), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); files[k] = Promise.resolve(new Blob([u], { type: 'image/webp' })); }
  }).catch((e) => { delete packs[`${s}|${g}`]; throw e; });
  const group = (i) => (i % 1 ? 'm' : i % 4 === 0 ? 0 : i % 2 === 0 ? 1 : 2);
  const file = (k, s, i) => files[k] ??= (i === 0 ? fetch(DIR + k + '.webp').then((r) => { if (!r.ok) throw new Error(k); return r.blob(); }) : pack(s, group(i)).then(() => files[k])).catch((e) => { delete files[k]; throw e; });
  function bitmap(s, i) {
    const k = name(s, i);
    const have = bitmaps.get(k); if (have) { have.t = ++tick; return Promise.resolve(have.b); }
    if (!pending.has(k)) pending.set(k, file(k, s, i).then((f) => createImageBitmap(f)).then((b) => {
      bitmaps.set(k, { b, t: ++tick }); pending.delete(k); dirty = true;
      while (bitmaps.size > KEEP) { let old = null; for (const [q, v] of bitmaps) if (q !== shown && (!old || v.t < old[1])) old = [q, v.t]; bitmaps.get(old[0]).b.close(); bitmaps.delete(old[0]); }
      return b;
    }).catch((e) => { pending.delete(k); throw e; }));
    return pending.get(k);
  }
  const loaded = {};
  async function fetchAll(s) {
    if (loaded[s]?.busy) return;
    const L = loaded[s] ??= new Set([0]); L.busy = true;
    for (const g of [0, 1, 2, 'm']) {
      if (!open) break;
      try { await pack(s, g); for (let i = 0; i < SETS[s]; i += 0.5) if (group(i) === g) L.add(i); dirty = true; } catch { /* bez tej paczki obrót jest tylko mniej płynny */ }
    }
    L.busy = false;
  }
  const nearest = (i) => {                                             // najbliższy pobrany kadr
    const L = loaded[set]; if (!L || L.has(i) || !L.size) return i;
    for (let d = 0.5; d < N() / 2; d += 0.5) { if (L.has(wrap(i + d))) return wrap(i + d); if (L.has(wrap(i - d))) return wrap(i - d); }
    return i;
  };

  const fit = () => Math.min((innerHeight - 92) / 0.92, innerWidth * RATIO * 1.14);   // wysokość kadru na ekranie; brzegi kadru to samo tło
  const geom = () => { const h = fit() * zoom, w = h / RATIO; return { w, h, x: innerWidth / 2 - w / 2 + px, y: innerHeight / 2 - h / 2 + py - (33 + fit() * 0.015) }; };
  function limit() { const h = fit() * zoom, w = h / RATIO, mx = Math.max(0, w * 0.86 - innerWidth) / 2 + 40, my = Math.max(0, h * 0.86 - innerHeight) / 2 + 40; px = Math.min(mx, Math.max(-mx, px)); py = Math.min(my, Math.max(-my, py)); }
  function resize() { const r = Math.min(devicePixelRatio, 2); cv.width = Math.round(innerWidth * r); cv.height = Math.round(innerHeight * r); dirty = true; }
  function draw() {
    const want = nearest(wrap(ptr.size || va ? Math.round(a * 2) / 2 : Math.round(a))), k = name(set, want);
    if (!bitmaps.has(k)) bitmap(set, want).catch(() => {}); else if (shown !== k) { bitmaps.get(k).t = ++tick; shown = k; shownI = want; shownN = N(); }
    for (const d of [0.5, 1, -0.5, 1.5]) { const i = wrap(want + d * (va < 0 ? -1 : 1)); if (loaded[set]?.has(i) && pending.size < 2 && !bitmaps.has(name(set, i))) bitmap(set, i).catch(() => {}); }
    const b = bitmaps.get(shown)?.b, r = cv.width / innerWidth, q = geom();
    g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = BG; g.fillRect(0, 0, cv.width, cv.height);
    if (!b) return;
    g.imageSmoothingQuality = 'high'; g.drawImage(b, q.x * r, q.y * r, q.w * r, q.h * r);
    const A = 2 * Math.PI * shownI / shownN, T = new THREE.Vector3(11.4, TARGET[floor()], 8.2);
    cam.position.set(Math.sin(A) * Math.cos(ELEV), Math.sin(ELEV), -Math.cos(A) * Math.cos(ELEV)).multiplyScalar(DIST).add(T);
    cam.lookAt(T); cam.updateMatrixWorld();
    onMove((v) => { v.project(cam); return [q.x + (v.x + 1) / 2 * q.w, q.y + (1 - v.y) / 2 * q.h]; });
  }
  function loop(t) {
    if (!open) return;
    raf = requestAnimationFrame(loop);
    const dt = Math.min((t - last) / 1000 || 0.016, 0.05); last = t;
    if (!ptr.size && Math.abs(va) > 0.02) { a += va * dt; va *= Math.exp(-dt * 3.4); if (Math.abs(va) < 1.2) va = 0; dirty = true; }
    else if (!ptr.size && a !== Math.round(a)) { const r = Math.round(a), d = r - a; a = Math.abs(d) < 0.02 ? r : a + d * (1 - Math.exp(-dt * 16)); dirty = true; }
    if (Math.abs(tz - zoom) > 0.002) { const z = zoom + (tz - zoom) * (1 - Math.exp(-dt * 14)), k = z / zoom, cx = zx - innerWidth / 2, cy = zy - innerHeight / 2; px = cx - (cx - px) * k; py = cy - (cy - py) * k; zoom = z; limit(); dirty = true; }
    if (dirty) { dirty = false; draw(); }
  }

  // przeciąganie obraca, kółko i dwa palce przybliżają, prawy przycisk lub dwa palce przesuwają
  const ptr = new Map(); let zx = 0, zy = 0, pinch = 0, lt = 0;
  const step = () => N() / Math.max(520, innerWidth * 0.9);            // przeciągnięcie przez ekran = pełny obrót
  const grab = (e) => { box.setPointerCapture(e.pointerId); ptr.set(e.pointerId, { x: e.clientX, y: e.clientY, pan: e.button === 2 || e.shiftKey }); va = 0; pinch = 0; lt = performance.now(); box.classList.add('drag'); };
  box.addEventListener('pointerdown', grab);
  box.addEventListener('pointermove', (e) => {
    const p = ptr.get(e.pointerId); if (!p) return;
    const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY;
    if (ptr.size === 2) {
      const [u, v] = [...ptr.values()], d = Math.hypot(u.x - v.x, u.y - v.y); zx = (u.x + v.x) / 2; zy = (u.y + v.y) / 2;
      if (pinch) { const z = Math.min(2.8, Math.max(1, zoom * d / pinch)), k = z / zoom, cx = zx - innerWidth / 2, cy = zy - innerHeight / 2; px = cx - (cx - px) * k; py = cy - (cy - py) * k; zoom = tz = z; }
      pinch = d; px += dx / 2; py += dy / 2;
    } else if (p.pan) { px += dx; py += dy; }
    else { const n = performance.now(), s = -dx * step(); a += s; va = va * 0.6 + s / Math.max(n - lt, 8) * 1000 * 0.4; lt = n; if (zoom > 1.02) py += dy; }
    limit(); dirty = true;
  });
  const up = (e) => { if (!ptr.delete(e.pointerId)) return; pinch = 0; if (performance.now() - lt > 80) va = 0; dirty = true; if (!ptr.size) box.classList.remove('drag'); };
  box.addEventListener('pointerup', up); box.addEventListener('pointercancel', up);
  box.addEventListener('contextmenu', (e) => e.preventDefault());
  const wheel = (e) => { e.preventDefault(); zx = e.clientX; zy = e.clientY; tz = Math.min(2.8, Math.max(1, tz * Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.0016)))); };
  box.addEventListener('wheel', wheel, { passive: false });
  // etykiety pokoi nie blokują kółka ani przeciągania zaczętego na nich
  const lab = document.getElementById('labels'); let hold = null;
  lab.addEventListener('wheel', (e) => { if (open) wheel(e); }, { passive: false });
  lab.addEventListener('pointerdown', (e) => { if (open) hold = { id: e.pointerId, x: e.clientX, y: e.clientY }; });
  addEventListener('pointermove', (e) => { if (hold?.id === e.pointerId && Math.hypot(e.clientX - hold.x, e.clientY - hold.y) > 7) { hold = null; if (open) grab(e); } });
  addEventListener('pointerup', () => { hold = null; }); addEventListener('pointercancel', () => { hold = null; });
  box.addEventListener('dblclick', (e) => { zx = e.clientX; zy = e.clientY; tz = tz > 1.3 ? 1 : 2.2; });
  addEventListener('keydown', (e) => { if (!open) return; const d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (d) { a = Math.round(a) + d; va = 0; dirty = true; } });
  addEventListener('resize', () => { if (open) { resize(); limit(); } });

  async function show(s) {                                             // zmiana piętra zachowuje kąt
    const turn = a / N(), old = set; set = s; a = turn * N();
    try { await bitmap(s, nearest(wrap(Math.round(a)))); } catch (e) {
      if (s.endsWith('_b')) { set = old; a = turn * SETS[old]; return show(s.slice(0, -2)); }   // brak kadrów stanu deweloperskiego: wersja urządzona
      if (open) { set = old; a = turn * N(); } throw e; }
    dirty = true; va = 0; fetchAll(s);
  }
  return {
    preload(s = 'flat') { file(name(s, 0), s, 0).catch(() => {}); },
    async enter(s) { a = 0; va = 0; zoom = tz = 1; px = py = 0; resize(); await show(s); open = true; fetchAll(set); last = 0; cancelAnimationFrame(raf); raf = requestAnimationFrame(loop); },
    show,
    leave() { open = false; cancelAnimationFrame(raf); for (const v of bitmaps.values()) v.b.close(); bitmaps.clear(); shown = ''; },
    stan: () => ({ set, a, zoom, shown, rozpakowane: bitmaps.size, pobrane: loaded[set]?.size ?? 0 }),
    turn(d) { a += d; dirty = true; },
  };
}
