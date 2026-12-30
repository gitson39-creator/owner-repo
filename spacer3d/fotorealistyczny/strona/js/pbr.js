// Real CC0 photo materials (Poly Haven / ambientCG, JPG in assets/tex) for the staging.
// Three sizes follow the quality tier: 2048 px on the top tier (the *_2k.jpg files), 1024 on the middle one,
// 512 on the lowest and on phones. 2K files are fetched only when the top tier is used; 1K/512 are made from
// whatever source is in (a 2K source is simply drawn smaller).
// Materials are built at once and fill in when their pictures arrive; boot waits on pbrWait() before the
// "Rozpocznij spacer" button lights up. One GPU texture per file: every material that wants a different
// repeat gets a clone that shares the same image (three keys GPU textures by source, not by repeat).
//
//   pbrMaterial('walnut', { size: 1, tint: '#5A4032', roughness: 0.5, env: 0.35 })
//
// size  = metres covered by one tile (number, or [u, v]); the flat's geometry carries world UVs, 1 unit = 1 m
// tint  = the average colour the surface should land on (sRGB hex): once the picture is in, material.color is
//         set to tint / average(picture), so the photo keeps its detail and the palette stays exact
// normal / rough = false to leave that map out; normalScale; roughness (a multiplier when a rough map is used)
// Glossy floors and stone also tell the screen-space reflection pass in walk.js how much they mirror (alpha > 1).
import * as THREE from 'three';

const DIR = 'assets/tex/';
// what is loaded, and how the colour map is prepared: sat = saturation kept (0 = grey), contrast around the mean
const FILES = {
  floor_oak: { maps: ['col', 'nrm', 'rgh'], aniso: 8, sat: 0.7 },
  oak: { maps: ['col', 'nrm'], aniso: 4, sat: 0.75 },
  walnut: { maps: ['col', 'nrm'], aniso: 4, sat: 0 },
  boucle: { maps: ['col', 'nrm'], aniso: 4, sat: 0.4 },
  linen: { maps: ['col', 'nrm'], aniso: 4, sat: 0 },
  quartzite: { maps: ['col', 'nrm'], aniso: 4, sat: 0.5, contrast: 0.8 },     // marble_01: honed stone tiles with joints
  travertine: { maps: ['col', 'nrm'], aniso: 4, sat: 0.2, contrast: 0.75 },   // Travertine009: vein-cut, soft bands
};

const entries = new Map();      // 'walnut_col' → { tex, clones: [], img, hd, avg, state, mats: [] }
const SIZE = [512, 1024, 2048];
let level = 1, low = false, maxAniso = 4, total = 0, done = 0;
const waiters = [];

// level: 0 = 512 px, 1 = 1024 px, 2 = 2048 px (loads the 2K files)
export function pbrStart(renderer, { low: startLow = false, level: startLevel } = {}) {
  level = startLow ? 0 : (startLevel ?? 1);
  low = level === 0;
  maxAniso = renderer?.capabilities?.getMaxAnisotropy?.() ?? 4;
  for (const [name, f] of Object.entries(FILES)) for (const m of f.maps) entry(name, m);
}
export const pbrIsLow = () => low;
const anisoFor = (f) => (level === 0 ? Math.min(f.aniso ?? 4, maxAniso) : maxAniso);   // full anisotropic filtering above the lowest tier

function entry(name, map) {
  const key = `${name}_${map}`;
  if (entries.has(key)) return entries.get(key);
  const f = FILES[name] ?? { aniso: 4 };
  const tex = new THREE.Texture();
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.anisotropy = anisoFor(f);
  if (map === 'col') tex.colorSpace = THREE.SRGBColorSpace;
  const e = { key, name, map, f, tex, clones: [tex], img: null, hd: false, avg: null, state: 'loading', mats: [], uses: [] };
  entries.set(key, e);
  total++;
  // a picture that fails leaves its materials without that map (flat tint) instead of sampling an empty texture
  const fail = (err) => {
    console.warn('pbr: could not use', key, err);
    e.state = 'error';
    for (const [m, slot] of e.uses) {
      m[slot] = null;
      if (slot === 'roughnessMap' && m.userData.pbr?.roughFallback !== undefined) m.roughness = m.userData.pbr.roughFallback;
      m.needsUpdate = true;
    }
    finish();
  };
  const load1k = () => new THREE.ImageLoader().load(DIR + key + '.jpg', ok(false), undefined, fail);
  const ok = (hd) => (img) => {
    e.img = img; e.hd = hd;
    try { upload(e); } catch (err) { fail(err); return; }
    e.state = 'ok';
    finish();
  };
  // the top tier asks for the 2K file first; a missing one falls back to the 1K picture
  if (level === 2) new THREE.ImageLoader().load(DIR + key + '_2k.jpg', ok(true), undefined, load1k);
  else load1k();
  return e;
}
// raising the tier to 2 later: fetch the 2K picture of a map that came in at 1K, swap it in when it lands
function loadHD(e) {
  if (e.hd || e.hdLoading || e.state !== 'ok') return;
  e.hdLoading = true;
  new THREE.ImageLoader().load(DIR + e.key + '_2k.jpg', (img) => {
    e.hdLoading = false;
    if (level !== 2) return;
    e.img = img; e.hd = true;
    try { upload(e, true); } catch (err) { console.warn('pbr: 2K upload failed', e.key, err); }
  }, undefined, () => { e.hdLoading = false; e.hd = true; });     // no 2K file: stay at 1K, don't ask again
}
function finish() {
  done++;
  for (const w of waiters) w.progress?.(done / total);
  if (done >= total) for (const w of waiters.splice(0)) w.resolve();
}

// the picture as it goes to the GPU: halved on low, colour maps toned (saturation, contrast) once here
function prepare(e) {
  const img = e.img, f = e.f;
  const w0 = img.naturalWidth || img.width, h0 = img.naturalHeight || img.height;
  const max = Math.min(SIZE[level], THREE.MathUtils.ceilPowerOfTwo(Math.max(w0, h0) - 64));   // never upscale a 1K source
  const tone = e.map === 'col' && (f.sat !== undefined || f.contrast !== undefined);
  // sources are about 1K or 2K square (bouclé 2018×2048, linen 2052×2048): squared to a power of two, which mipmaps cleanly anywhere
  const w = max, h = max;
  if (!tone && w === w0 && h === h0) return img;
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const g = c.getContext('2d', { willReadFrequently: tone });
  g.imageSmoothingQuality = 'high';
  g.drawImage(img, 0, 0, w, h);
  if (tone) {
    const d = g.getImageData(0, 0, w, h), p = d.data;
    const sat = f.sat ?? 1, k = f.contrast ?? 1;
    let mean = 0;
    for (let i = 0; i < p.length; i += 16) mean += p[i] * 0.2126 + p[i + 1] * 0.7152 + p[i + 2] * 0.0722;
    mean /= p.length / 16;
    for (let i = 0; i < p.length; i += 4) {
      const l = p[i] * 0.2126 + p[i + 1] * 0.7152 + p[i + 2] * 0.0722, l2 = mean + (l - mean) * k;
      for (let c2 = 0; c2 < 3; c2++) p[i + c2] = l2 + (p[i + c2] - l) * sat;
    }
    g.putImageData(d, 0, 0);
  }
  return c;
}
// average linear colour of a prepared colour map, for the tint calibration
const toLin = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
function average(src) {
  const c = document.createElement('canvas');
  c.width = c.height = 64;
  const g = c.getContext('2d', { willReadFrequently: true });
  g.imageSmoothingQuality = 'high';
  g.drawImage(src, 0, 0, 64, 64);
  const p = g.getImageData(0, 0, 64, 64).data;
  const a = [0, 0, 0];
  for (let i = 0; i < p.length; i += 4) for (let k = 0; k < 3; k++) a[k] += toLin(p[i + k]);
  const n = p.length / 4;
  return new THREE.Color().setRGB(a[0] / n, a[1] / n, a[2] / n, THREE.LinearSRGBColorSpace);
}
function upload(e, resize = false) {
  const src = prepare(e);
  // a new size needs fresh GPU storage (WebGL2 storage is immutable): drop the old one first
  if (resize) for (const t of e.clones) t.dispose();
  e.tex.image = src;                        // shared Source: every clone sees the new picture
  for (const t of e.clones) { t.anisotropy = anisoFor(e.f); t.needsUpdate = true; }
  if (e.map === 'col') {
    if (!e.avg) e.avg = average(src);
    for (const m of e.mats) calibrate(m);
  }
}
function calibrate(m) {
  const { avg, tint } = m.userData.pbr;
  if (!avg || !tint) return;
  m.color.setRGB(tint.r / Math.max(avg.r, 0.02), tint.g / Math.max(avg.g, 0.02), tint.b / Math.max(avg.b, 0.02), THREE.LinearSRGBColorSpace);
}

function texture(name, map, size) {
  const e = entry(name, map);
  if (e.state === 'error') return { t: null, e };
  const t = e.tex.clone();
  e.clones.push(t);
  if (e.state === 'ok') t.needsUpdate = true;
  const [su, sv] = Array.isArray(size) ? size : [size, size];
  t.repeat.set(1 / su, 1 / sv);
  return { t, e };
}

export function pbrMaterial(name, o = {}, extra = {}) {
  const f = FILES[name] ?? { maps: ['col'] };
  const size = o.size ?? 1;
  const { t: map, e: colE } = texture(name, 'col', size);
  const p = { map, roughness: o.roughness ?? 0.8, envMapIntensity: o.env ?? 0.3, ...extra };
  const uses = [[colE, 'map']];
  if (o.normal !== false && f.maps.includes('nrm')) {
    const n = texture(name, 'nrm', size);
    p.normalMap = n.t;
    p.normalScale = new THREE.Vector2(o.normalScale ?? 1, o.normalScale ?? 1);
    uses.push([n.e, 'normalMap']);
  }
  if (o.rough !== false && f.maps.includes('rgh')) {
    const r = texture(name, 'rgh', size);
    p.roughnessMap = r.t;
    uses.push([r.e, 'roughnessMap']);
  }
  // without its rough map the roughness is a plain value again
  if (!p.roughnessMap && o.roughFallback !== undefined) p.roughness = o.roughFallback;
  if (o.ao) p.aoMap = o.ao;
  const m = new THREE.MeshStandardMaterial(p);
  for (const [e, slot] of uses) e.uses.push([m, slot]);
  ssrTag(m, name, o);
  const tint = o.tint ? new THREE.Color(o.tint) : null;
  if (tint) m.color.copy(tint);
  m.userData.vary = name === 'oak' || name === 'walnut' || name === 'travertine';   // bez widocznego powtarzania rysunku
  m.userData.pbr = { tint, roughFallback: o.roughFallback, get avg() { return colE.avg; } };
  colE.mats.push(m);
  if (colE.avg) calibrate(m);
  return m;
}

// How much a surface mirrors its surroundings in the screen-space reflection pass (walk.js), 0..1: the oiled
// oak floor and polished stone. Written into the alpha of the beauty buffer as 1 + strength (opaque surfaces
// write 1, nothing reads it otherwise). o.ssr overrides the guess.
function ssrTag(m, name, o) {
  let k = o.ssr;
  if (k === undefined) {
    const r = o.roughFallback ?? o.roughness ?? 0.8;
    if (name === 'floor_oak') k = 0.6;
    else if (name === 'quartzite') k = 0.45;
    else if (name === 'travertine' && r <= 0.4) k = clampK(1.15 - r * 1.6);
  }
  if (!k || m.transparent) return;
  const v = (1 + clampK(k)).toFixed(3);
  m.onBeforeCompile = (sh) => { sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `#include <opaque_fragment>
	gl_FragColor.a = ${v};`); };
  m.customProgramCacheKey = () => 'ssr' + v;
}
const clampK = (k) => Math.min(1, Math.max(0, k));

// joints for slab walls and tiles: a tiny mask used as aoMap (darkens the bounce light along the joints)
export function jointMask(su, sv, width = 0.004, depth = 0.55) {
  const W = 128, H = Math.max(8, Math.round((128 * sv) / su));
  const c = document.createElement('canvas');
  c.width = W; c.height = THREE.MathUtils.ceilPowerOfTwo(H);
  const g = c.getContext('2d');
  g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
  const v = Math.round(255 * depth);
  g.fillStyle = `rgb(${v},${v},${v})`;
  const px = Math.max(1, Math.round((width / su) * W)), py = Math.max(1, Math.round((width / sv) * c.height));
  g.fillRect(0, 0, px, c.height);
  g.fillRect(0, 0, c.width, py);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(1 / su, 1 / sv);
  t.anisotropy = 4;
  return t;
}

// boot: resolves once every requested picture has arrived (or failed), reporting 0..1
export function pbrWait(progress) {
  if (done >= total) { progress?.(1); return Promise.resolve(); }
  progress?.(done / total);
  return new Promise((resolve) => waiters.push({ resolve, progress }));
}

// a quality tier change: every map re-uploaded at that tier's size (no shader change); tier 2 fetches the 2K files
export function pbrSetLevel(q) {
  if (q === level) return;
  level = q; low = q === 0;
  for (const e of entries.values()) {
    if (e.state !== 'ok') continue;
    upload(e, true);
    if (q === 2) loadHD(e);
  }
}
export const pbrSetLow = () => pbrSetLevel(0);

// rough GPU memory of what is loaded, in MB (RGBA8 + mipmaps)
export function pbrMemoryMB() {
  let b = 0;
  for (const e of entries.values()) {
    const s = e.tex.image;
    if (s) b += (s.width || s.naturalWidth) * (s.height || s.naturalHeight) * 4 * 4 / 3;
  }
  return +(b / 1048576).toFixed(1);
}
