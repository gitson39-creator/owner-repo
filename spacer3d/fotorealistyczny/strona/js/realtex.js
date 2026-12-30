// Photographic materials for the walk, all drawn in code: tileable noise, colour, normal and roughness maps.
// Every texture covers `metres` of the world per tile (UVs are in metres).
import * as THREE from 'three';

let seed = 1;
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// ───────── tileable value noise ─────────
function grid(n) {
  const g = new Float32Array(n * n);
  for (let i = 0; i < g.length; i++) g[i] = rnd();
  return { n, g };
}
function sample({ n, g }, u, v) {
  const x = u * n, y = v * n, xi = Math.floor(x), yi = Math.floor(y);
  const xf = x - xi, yf = y - yi, sx = xf * xf * (3 - 2 * xf), sy = yf * yf * (3 - 2 * yf);
  const x0 = ((xi % n) + n) % n, y0 = ((yi % n) + n) % n, x1 = (x0 + 1) % n, y1 = (y0 + 1) % n;
  const a = g[y0 * n + x0], b = g[y0 * n + x1], c = g[y1 * n + x0], d = g[y1 * n + x1];
  return a + (b - a) * sx + (c - a) * sy + (a - b - c + d) * sx * sy;
}
function octaves(base, count) {
  const out = [];
  for (let i = 0; i < count; i++) out.push(grid(base << i));
  return out;
}
function fbm(gs, u, v, gain = 0.5) {
  let s = 0, a = 1, norm = 0;
  for (const g of gs) { s += sample(g, u, v) * a; norm += a; a *= gain; }
  return s / norm;
}

// fill a size² field with f(u, v) → height 0..1
function field(size, f) {
  const h = new Float32Array(size * size);
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) h[y * size + x] = f(x / size, y / size, x, y);
  return h;
}

function canvasFrom(size, paint) {
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const g = c.getContext('2d');
  const img = g.createImageData(size, size);
  paint(img.data);
  g.putImageData(img, 0, 0);
  return c;
}

function normalFrom(h, size, strength) {
  return canvasFrom(size, (d) => {
    for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
      const l = h[y * size + ((x - 1 + size) % size)], r = h[y * size + ((x + 1) % size)];
      const t = h[((y - 1 + size) % size) * size + x], b = h[((y + 1) % size) * size + x];
      let nx = (l - r) * strength, ny = (t - b) * strength, nz = 1;
      const k = 1 / Math.hypot(nx, ny, nz);
      const i = (y * size + x) * 4;
      d[i] = (nx * k * 0.5 + 0.5) * 255; d[i + 1] = (ny * k * 0.5 + 0.5) * 255; d[i + 2] = (nz * k * 0.5 + 0.5) * 255; d[i + 3] = 255;
    }
  });
}

function tex(canvas, metres, srgb, aniso) {
  const t = new THREE.CanvasTexture(canvas);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(1 / metres, 1 / metres);
  t.anisotropy = aniso;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

const hex = (h) => [(h >> 16) & 255, (h >> 8) & 255, h & 255];
const mixc = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];

// colour from a function of (height, u, v); roughness from another
function set(size, metres, h, colour, rough, normalStrength, aniso) {
  const map = canvasFrom(size, (d) => {
    for (let i = 0; i < size * size; i++) {
      const c = colour(h[i], (i % size) / size, Math.floor(i / size) / size, i);
      d[i * 4] = c[0]; d[i * 4 + 1] = c[1]; d[i * 4 + 2] = c[2]; d[i * 4 + 3] = 255;
    }
  });
  const out = { map: tex(map, metres, true, aniso), normalMap: tex(normalFrom(h, size, normalStrength), metres, false, aniso) };
  if (rough) {
    const r = canvasFrom(size, (d) => {
      for (let i = 0; i < size * size; i++) { const v = rough(h[i], i) * 255; d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = v; d[i * 4 + 3] = 255; }
    });
    out.roughnessMap = tex(r, metres, false, aniso);
  }
  return out;
}

// async so the loader can breathe between sheets; progress(0..1) after each
export async function makeRealTextures(renderer, progress = () => {}) {
  const A = renderer.capabilities.getMaxAnisotropy();          // full anisotropic filtering: floors and facades seen at a slant stay sharp
  const T = {};
  let done = 0;
  const tick = () => { progress(++done / 16); return new Promise((r) => setTimeout(r, 0)); };

  // cement screed, as in the photos: grey, cloudy, a little darker where it dried slower
  {
    const S = 512, low = octaves(3, 3), mid = octaves(8, 4), fine = octaves(64, 2);
    const h = field(S, (u, v) => fbm(mid, u, v) * 0.55 + fbm(fine, u, v) * 0.35 + rnd() * 0.1);
    const cloud = field(S, (u, v) => fbm(low, u, v, 0.6));
    const dark = hex(0x7f7d78), light = hex(0xb3b0aa);
    T.screed = set(S, 2.4, h,
      (hh, u, v, i) => { const c = mixc(dark, light, 0.25 + cloud[i] * 0.55 + (hh - 0.5) * 0.3); return c; },
      (hh, i) => 0.78 + cloud[i] * 0.16, 1.4, A);
  }
  await tick();
  // white plaster: almost flat, a faint trowel cloud
  {
    const S = 512, mid = octaves(8, 4), fine = octaves(64, 3);
    const h = field(S, (u, v) => fbm(mid, u, v) * 0.6 + fbm(fine, u, v) * 0.3 + rnd() * 0.1);
    T.plaster = set(S, 2.5, h, (hh) => { const k = 238 + (hh - 0.5) * 10; return [k, k - 1, k - 4]; }, (hh) => 0.9, 0.6, A);
  }
  await tick();
  // the façade: light speckled stone-like render (terrazzo look from the loggia photos)
  {
    const S = 512, mid = octaves(16, 2);
    const h = field(S, (u, v) => fbm(mid, u, v) * 0.3 + rnd() * 0.15);
    const c = canvasFrom(S, (d) => {
      for (let i = 0; i < S * S; i++) { const k = 196 + (h[i] - 0.3) * 30; d[i * 4] = k; d[i * 4 + 1] = k - 2; d[i * 4 + 2] = k - 7; d[i * 4 + 3] = 255; }
    });
    const g = c.getContext('2d');
    for (let i = 0; i < 9000; i++) {
      const r = 0.4 + rnd() * rnd() * 1.8, x = rnd() * S, y = rnd() * S, t = rnd();
      g.fillStyle = t < 0.55 ? `rgba(40,38,36,${0.55 + rnd() * 0.4})` : t < 0.8 ? `rgba(120,116,110,.7)` : `rgba(250,248,244,.8)`;
      g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
    }
    T.speckle = { map: tex(c, 0.8, true, A), normalMap: tex(normalFrom(h, S, 2), 0.8, false, A) };
  }
  await tick();
  // loggia floor: dark grey 60 × 60 tiles
  T.tilesDark = tiles(512, 1.2, 2, 2, 0x55575a, 0.07, 0x3b3d3f, A);
  // roof deck from the renders: large pale stone tiles, 60 × 120
  T.tilesLight = tiles(512, 2.4, 2, 4, 0xcfc9bd, 0.05, 0xa8a297, A);
  // light oak window frames
  {
    const S = 512, g = octaves(4, 3);
    const h = field(S, (u, v) => { const w = fbm(g, u * 0.15, v * 3); return 0.5 + 0.5 * Math.sin((v * 40 + w * 12) * Math.PI); });
    const a = hex(0xb07a45), b = hex(0xd3a46b);
    T.oak = set(S, 0.6, h, (hh) => mixc(a, b, hh * 0.8 + 0.1), (hh) => 0.55 + hh * 0.15, 0.8, A);
  }
  await tick();
  // teak for the roof table and screens
  {
    const S = 512, g = octaves(4, 3);
    const h = field(S, (u, v) => { const w = fbm(g, u * 0.2, v * 2); return 0.5 + 0.5 * Math.sin((v * 55 + w * 14) * Math.PI); });
    const a = hex(0x6b4a33), b = hex(0x9a7150);
    T.teak = set(S, 0.8, h, (hh) => mixc(a, b, hh), (hh) => 0.6, 1, A);
    // the same grain, weathered silver-beige like the outdoor teak in the renders
    T.teakWeathered = set(S, 0.8, h, (hh) => mixc(hex(0x84735f), hex(0xb2a28c), hh), (hh) => 0.75, 1, A);
  }
  await tick();
  // linen and bouclé for the pavilion
  {
    const S = 256, f = octaves(32, 2);
    const h = field(S, (u, v, x, y) => fbm(f, u, v) * 0.4 + ((x % 3 === 0) !== (y % 3 === 0) ? 0.35 : 0) + rnd() * 0.25);
    T.boucle = set(S, 0.25, h, (hh) => { const k = 222 + hh * 22; return [k, k - 3, k - 8]; }, (hh) => 0.95, 3, A);
    const lin = field(S, (u, v, x, y) => (x % 2 ? 0.5 : 0.2) + (y % 2 ? 0.3 : 0) + rnd() * 0.2);
    T.linen = set(S, 0.15, lin, (hh) => { const k = 230 + hh * 14; return [k, k - 2, k - 7]; }, (hh) => 0.9, 0.8, A);
    // a basket weave: strands alternating over and under every few pixels
    const wick = field(S, (u, v, x, y) => { const c = ((x >> 3) + (y >> 3)) & 1, w = c ? Math.sin((x % 8) / 8 * Math.PI) : Math.sin((y % 8) / 8 * Math.PI); return 0.25 + 0.6 * w + rnd() * 0.15; });
    T.wicker = set(S, 0.25, wick, (hh) => { const k = 62 + hh * 70; return [k, k - 3, k - 6]; }, (hh) => 0.85, 5, A);
    const jute = field(S, (u, v, x, y) => 0.5 + 0.5 * Math.sin(x * 1.2 + Math.sin(y * 0.6) * 2) + rnd() * 0.2);
    T.jute = set(S, 0.3, jute, (hh) => mixc(hex(0x9c8a6a), hex(0xc4b18e), hh), (hh) => 0.95, 2, A);
  }
  await tick();
  // leaves, bark, hedge
  {
    const S = 256, f = octaves(24, 2);
    const h = field(S, (u, v) => fbm(f, u, v) * 0.5 + rnd() * 0.5);
    T.foliage = set(S, 0.8, h, (hh) => mixc([200, 200, 200], [255, 255, 255], hh), (hh) => 0.85, 6, A);
    const bo = octaves(3, 2);
    const b = field(S, (u, v) => fbm(bo, u * 6, v * 0.5) * 0.6 + rnd() * 0.4);
    T.bark = set(S, 0.6, b, (hh) => mixc(hex(0x4a3f35), hex(0x7a6c5c), hh), (hh) => 0.9, 4, A);
  }
  await tick();
  // grass, asphalt, gravel roof
  {
    const S = 512, low = octaves(4, 3), f = octaves(48, 2);
    const cl = field(S, (u, v) => fbm(low, u, v, 0.6));
    const h = field(S, (u, v) => fbm(f, u, v) * 0.4 + rnd() * 0.6);
    T.grass = set(S, 6, h, (hh, u, v, i) => mixc(mixc(hex(0x4f6b2c), hex(0x7d8a3a), cl[i]), hex(0x9a8a4a), hh * 0.35), (hh) => 0.95, 1.5, A);
    const ao = octaves(8, 3);
    T.asphalt = set(512, 3, field(512, (u, v) => rnd() * 0.7 + fbm(ao, u, v) * 0.3),
      (hh) => { const k = 70 + hh * 30; return [k, k, k + 2]; }, (hh) => 0.9, 1, A);
    T.gravel = set(256, 1.5, field(256, () => rnd()), (hh) => { const k = 120 + hh * 70; return [k, k - 3, k - 8]; }, (hh) => 0.95, 6, A);
  }
  await tick();
  // the photographed building and its neighbours, as façade sheets
  await tick();
  T.ourFacade = facade(A, { w: 6, h: 6.4, base: 0xc7c3bb, speck: true, bands: true });
  T.blocks = facade(A, { w: 6, h: 8.4, base: 0xd8d0bf, rows: 3, cols: 4, win: [1.3, 1.45], frame: 0xf2efe8 });
  T.prewar = facade(A, { w: 7, h: 7.2, base: 0xd9c49a, rows: 2, cols: 3, win: [1.2, 2.0], frame: 0xf0e8d8, cornice: true });
  T.prewar2 = facade(A, { w: 7, h: 7.2, base: 0xbfb6a8, rows: 2, cols: 3, win: [1.2, 2.0], frame: 0xe8e2d8, cornice: true });
  T.tower = facade(A, { w: 6, h: 8, base: 0x6f8494, rows: 2, cols: 4, win: [1.4, 3.6], frame: 0x9fb0bc, glass: true });
  T.pkin = facade(A, { w: 4, h: 6, base: 0xd6ccb8, rows: 2, cols: 3, win: [0.7, 1.8], frame: 0xd6ccb8, cornice: true });
  await tick();
  T.ground = groundMap();
  await tick();
  T.clouds = clouds();
  progress(1);
  return T;
}

// cols × rows tiles per sheet, each tile its own slight shade, 3 px joints
function tiles(S, metres, cols, rows, base, vary, joint, A) {
  const f = octaves(16, 3), cw = S / cols, ch = S / rows;
  const shade = Array.from({ length: cols * rows }, () => 1 + (rnd() - 0.5) * vary * 2);
  const h = field(S, (u, v, x, y) => (x % cw < 3 || y % ch < 3 ? 0 : 0.6 + fbm(f, u, v) * 0.3 + rnd() * 0.1));
  const b = hex(base), j = hex(joint);
  return set(S, metres, h, (hh, u, v, i) => {
    if (hh === 0) return j;
    const k = shade[Math.floor(Math.floor(i / S) / ch) * cols + Math.floor((i % S) / cw)] * (0.94 + hh * 0.1);
    return [b[0] * k, b[1] * k, b[2] * k];
  }, (hh) => (hh === 0 ? 0.95 : 0.68 + hh * 0.2), 1.2, A);
}

// a façade sheet: w × h metres of storeys and windows
function facade(A, o) {
  const S = 512, c = document.createElement('canvas');
  c.width = c.height = S;
  const g = c.getContext('2d');
  const px = S / o.w, py = S / o.h;
  const b = hex(o.base);
  g.fillStyle = `rgb(${b})`; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 4000; i++) { g.fillStyle = `rgba(0,0,0,${rnd() * 0.05})`; g.fillRect(rnd() * S, rnd() * S, 2, 2); }
  if (o.speck) for (let i = 0; i < 9000; i++) { g.fillStyle = rnd() < 0.6 ? 'rgba(40,38,36,.5)' : 'rgba(255,255,255,.5)'; g.fillRect(rnd() * S, rnd() * S, 1.2, 1.2); }
  if (o.bands) {
    // two storeys of 3.2 m: glass band with oak mullions, mustard spandrels here and there, glass balustrade
    for (let s = 0; s < 2; s++) {
      const y0 = s * 3.2 * py;
      g.fillStyle = 'rgb(58,70,78)'; g.fillRect(0, y0 + 0.35 * py, S, 2.3 * py);
      const grd = g.createLinearGradient(0, y0 + 0.35 * py, 0, y0 + 2.65 * py);
      grd.addColorStop(0, 'rgba(170,190,205,.55)'); grd.addColorStop(1, 'rgba(40,50,58,.2)');
      g.fillStyle = grd; g.fillRect(0, y0 + 0.35 * py, S, 2.3 * py);
      g.fillStyle = 'rgb(176,128,74)';
      for (let x = 0; x < o.w; x += 1.5) g.fillRect(x * px, y0 + 0.35 * py, 0.07 * px, 2.3 * py);
      g.fillRect(0, y0 + 0.35 * py, S, 0.06 * py);
      if (s === 0) { g.fillStyle = 'rgb(214,170,62)'; g.fillRect(0.2 * px, y0 + 2.7 * py, 1.6 * px, 0.45 * py); }
      g.fillStyle = 'rgba(200,220,225,.25)'; g.fillRect(0, y0 + 1.7 * py, S, 0.95 * py);
    }
  } else {
    const [ww, wh] = o.win, cw = o.w / o.cols, rh = o.h / o.rows;
    for (let r = 0; r < o.rows; r++) for (let k = 0; k < o.cols; k++) {
      const x = (k * cw + (cw - ww) / 2) * px, y = (r * rh + (rh - wh) * 0.45) * py;
      g.fillStyle = `rgb(${hex(o.frame)})`; g.fillRect(x - 3, y - 3, ww * px + 6, wh * py + 6);
      const lit = rnd();
      const glass = o.glass ? [120 + rnd() * 40, 145 + rnd() * 30, 160 + rnd() * 30] : lit < 0.08 ? [205, 190, 150] : [40 + rnd() * 25, 48 + rnd() * 25, 56 + rnd() * 25];
      const grd = g.createLinearGradient(x, y, x, y + wh * py);
      grd.addColorStop(0, `rgb(${glass.map((q) => q + 30)})`); grd.addColorStop(1, `rgb(${glass})`);
      g.fillStyle = grd; g.fillRect(x, y, ww * px, wh * py);
      if (!o.glass && rnd() < 0.5) { g.fillStyle = 'rgba(235,230,220,.75)'; g.fillRect(x, y, ww * px * (0.2 + rnd() * 0.3), wh * py); }
      g.fillStyle = `rgb(${hex(o.frame)})`; g.fillRect(x + ww * px / 2 - 1.5, y, 3, wh * py);
    }
    if (o.cornice) { g.fillStyle = 'rgba(255,255,255,.35)'; for (let r = 0; r < o.rows; r++) g.fillRect(0, r * rh * py, S, 5); }
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(1 / o.w, 1 / o.h);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = A;
  return t;
}

// Powiśle from above, 1 px ≈ 0.5 m: park with a pond, streets, pavements (world x -500..500, z -500..500)
export const GROUND = { size: 1000, x0: -500, z0: -500 };
function groundMap() {
  const S = 2048, c = document.createElement('canvas');
  c.width = c.height = S;
  const g = c.getContext('2d');
  const k = S / GROUND.size, P = (x, z) => [(x - GROUND.x0) * k, (z - GROUND.z0) * k];
  g.fillStyle = '#8a8780'; g.fillRect(0, 0, S, S);                     // paving everywhere
  for (let i = 0; i < 60000; i++) { g.fillStyle = `rgba(0,0,0,${rnd() * 0.08})`; g.fillRect(rnd() * S, rnd() * S, 2, 2); }
  const rect = (x0, z0, x1, z1, col) => { const [a, b] = P(x0, z0), [cc, d] = P(x1, z1); g.fillStyle = col; g.fillRect(a, b, cc - a, d - b); };
  // park east of the building, with lawn, paths and the pond
  rect(46, -220, 340, 200, '#5d7433');
  for (let i = 0; i < 9000; i++) { const [a, b] = P(46 + rnd() * 294, -220 + rnd() * 420); g.fillStyle = rnd() < 0.5 ? 'rgba(120,130,50,.25)' : 'rgba(40,60,20,.25)'; g.fillRect(a, b, 6, 6); }
  g.strokeStyle = '#b9b2a2'; g.lineWidth = 3.5 * k;
  g.beginPath(); g.moveTo(...P(50, 40)); g.bezierCurveTo(...P(120, -30), ...P(200, 60), ...P(330, -40)); g.stroke();
  g.beginPath(); g.moveTo(...P(150, -210)); g.bezierCurveTo(...P(110, -80), ...P(230, -10), ...P(210, 190)); g.stroke();
  g.beginPath(); g.moveTo(...P(60, -160)); g.lineTo(...P(300, 150)); g.stroke();
  // streets (asphalt) and kerbs
  rect(28, -500, 44, 500, '#4b4b4d');
  rect(-500, -40, 500, -26, '#4b4b4d');
  rect(-500, 60, 28, 74, '#4b4b4d');
  rect(-34, -500, -22, 500, '#4b4b4d');
  g.strokeStyle = 'rgba(230,230,230,.7)'; g.lineWidth = 0.15 * k; g.setLineDash([3 * k, 3 * k]);
  g.beginPath(); g.moveTo(...P(36, -500)); g.lineTo(...P(36, 500)); g.stroke();
  g.beginPath(); g.moveTo(...P(-500, -33)); g.lineTo(...P(500, -33)); g.stroke();
  g.setLineDash([]);
  // courtyards and lawns between the blocks to the north and west
  for (let i = 0; i < 30; i++) { const x = -400 + rnd() * 380, z = -460 + rnd() * 380; rect(x, z, x + 20 + rnd() * 50, z + 15 + rnd() * 40, rnd() < 0.6 ? '#62773a' : '#7b7a72'); }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 16;
  return t;
}

// a band of fair-weather cumulus on a transparent canvas, wrapped round a dome
function clouds() {
  const W = 1024, H = 256, c = document.createElement('canvas');
  c.width = W; c.height = H;
  const g = c.getContext('2d'), img = g.createImageData(W, H), d = img.data;
  const f = octaves(4, 5);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const u = x / W, v = y / H;
    const n = fbm(f, u * 2, v * 0.5, 0.55);
    const band = Math.sin(v * Math.PI) ** 0.6 * (1 - v * 0.6);
    const a = Math.max(0, Math.min(1, (n - 0.5) * 4.5)) * band;
    const i = (y * W + x) * 4, shade = 255 - (1 - v) * 20 - a * 30;
    d[i] = shade; d[i + 1] = shade; d[i + 2] = shade + 4; d[i + 3] = a * 235;
  }
  g.putImageData(img, 0, 0);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.wrapS = THREE.RepeatWrapping;
  return t;
}
