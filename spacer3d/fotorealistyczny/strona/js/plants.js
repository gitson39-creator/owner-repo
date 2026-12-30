// Plants: procedural trees and shrubs built from alpha-tested leaf cards, and real scanned pot plants (glTF).
// Leaf cards: a small canvas atlas per species (four sprig variants, colour + soft normal, a mip chain that keeps
// the leaf coverage at a distance), crossed quads around branch tips inside a crown envelope, tapered branches.
// Everything goes through kit.add, so flat.js's bake() merges it per material: a handful of draw calls in all.
// Crown normals point out of the crown (not along the card), so a crown shades like a volume, dark inside.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const UP = V(0, 1, 0);
const ALPHA_TEST = 0.45;

// ───────── leaf atlases ─────────
export function rng(s) { return () => (s = (s * 16807) % 2147483647) / 2147483647; }
function hex(h) { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
function mixc(a, b, t) { const A = hex(a), B = hex(b); return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * t)).join(',')})`; }

// a leaf blade pointing up (-y) from (0,0): `w` half width, `serr` adds a toothed edge
function bladePath(c, len, w, serr = 0, shape = 0.8) {
  c.beginPath();
  const steps = serr ? 14 : 8;
  c.moveTo(0, 0);
  for (let side = 1; side >= -1; side -= 2) {
    for (let i = 1; i <= steps; i++) {
      const t = side > 0 ? i / steps : 1 - i / steps;
      let ww = w * Math.pow(Math.sin(Math.PI * Math.min(1, t * 1.05)), shape);
      if (serr && i % 2 && t > 0.15 && t < 0.95) ww += serr;
      c.lineTo(side * ww, -len * t);
    }
  }
  c.closePath();
}
function leaf(c, h, x, y, ang, len, w, fill, o = {}) {
  for (const [ctx, isH] of [[c, false], [h, true]]) {
    ctx.save();
    ctx.translate(x, y); ctx.rotate(ang);
    bladePath(ctx, len, w, o.serr || 0, o.shape ?? 0.8);
    ctx.fillStyle = isH ? '#8a8a8a' : fill;
    ctx.fill();
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -len * 0.92);
    ctx.lineWidth = Math.max(0.8, w * 0.18);
    ctx.strokeStyle = isH ? '#ffffff' : o.rib || 'rgba(255,255,240,0.18)';
    ctx.stroke();
    ctx.restore();
  }
}
function twig(c, h, pts, w0, w1, col = '#5b4a3a') {
  for (const [ctx, isH] of [[c, false], [h, true]]) {
    ctx.strokeStyle = isH ? '#b0b0b0' : col;
    ctx.lineCap = 'round';
    for (let i = 1; i < pts.length; i++) {
      ctx.lineWidth = w0 + (w1 - w0) * (i / (pts.length - 1));
      ctx.beginPath(); ctx.moveTo(pts[i - 1][0], pts[i - 1][1]); ctx.lineTo(pts[i][0], pts[i][1]); ctx.stroke();
    }
  }
}
// points along a gently curving twig from (x0,y0) going up by `len`
function twigPts(r, x0, y0, len, bend, n = 6, ang = 0) {
  const pts = [];
  let a = ang;
  let x = x0, y = y0;
  pts.push([x, y]);
  for (let i = 1; i <= n; i++) {
    a += (r() - 0.5) * 0.25 + bend / n;
    x += Math.sin(a) * len / n; y -= Math.cos(a) * len / n;
    pts.push([x, y]);
  }
  return pts;
}
const along = (pts, t) => {
  const f = t * (pts.length - 1), i = Math.min(pts.length - 2, Math.floor(f)), k = f - i;
  const [ax, ay] = pts[i], [bx, by] = pts[i + 1];
  return [ax + (bx - ax) * k, ay + (by - ay) * k, Math.atan2(bx - ax, -(by - ay))];
};

const DRAW = {
  // olive: a twig with opposite pairs of narrow leaves, grey-green above, silvery below
  olive(c, h, T, r) {
    const main = twigPts(r, T * (0.42 + r() * 0.16), T - 6, T * 0.82, (r() - 0.5) * 0.6, 7, (r() - 0.5) * 0.3);
    const sides = [];
    for (let k = 0; k < 2; k++) {
      const [sx, sy, sa] = along(main, 0.3 + k * 0.25 + r() * 0.1);
      sides.push(twigPts(r, sx, sy, T * (0.35 + r() * 0.15), (k ? 1 : -1) * 0.5, 5, sa + (k ? 0.7 : -0.7)));
    }
    for (const p of [main, ...sides]) twig(c, h, p, p === main ? 2.6 : 1.6, 0.8);
    for (const p of [main, ...sides]) {
      const n = p === main ? 11 : 6;
      for (let i = 0; i < n; i++) {
        const t = 0.12 + (i / n) * 0.88;
        const [lx, ly, la] = along(p, t);
        for (const side of [-1, 1]) {
          const under = r() < 0.33;
          const fill = under ? mixc('#9ea58c', '#bfc2b0', r()) : mixc('#4f5d3a', '#74825a', r());
          const len = T * (0.13 + r() * 0.07) * (1 - t * 0.3);
          leaf(c, h, lx, ly, la + side * (0.55 + r() * 0.35), len, len * (0.12 + r() * 0.04), fill, { shape: 0.9 });
        }
      }
      const [tx, ty, ta] = along(p, 1);
      leaf(c, h, tx, ty, ta, T * 0.12, T * 0.016, mixc('#6a7a50', '#8a9670', r()));
    }
  },
  // umbrella pine: tufts of long needles fanning up out of a point
  pine(c, h, T, r) {
    for (let k = 0; k < 3; k++) {
      const bx = T * (0.3 + k * 0.2 + (r() - 0.5) * 0.08), by = T * (0.92 - (k % 2) * 0.12);
      twig(c, h, [[bx, T], [bx + (r() - 0.5) * 6, by]], 3, 2.2, '#5a4636');
      for (let i = 0; i < 110; i++) {
        const a = (r() - 0.5) * 2.6 * (0.6 + r() * 0.4), len = T * (0.3 + r() * 0.32);
        const ox = bx + (r() - 0.5) * 6, oy = by - r() * T * 0.12;
        const ex = ox + Math.sin(a) * len, ey = oy - Math.cos(a) * len * (0.85 + r() * 0.15);
        const col = mixc('#30482a', '#5f7a42', r() * r() + r() * 0.3);
        for (const [ctx, isH] of [[c, false], [h, true]]) {
          ctx.strokeStyle = isH ? '#ffffff' : col;
          ctx.lineWidth = 1.5; ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(ox, oy);
          ctx.quadraticCurveTo(ox + Math.sin(a) * len * 0.5, oy - Math.cos(a) * len * 0.55 - 4, ex, ey);
          ctx.stroke();
        }
      }
    }
  },
  // pęd sosny: igły wokół gałązki, ku górze coraz bardziej do przodu
  sosna(c, h, T, r) {
    const p = twigPts(r, T * 0.5, T - 3, T * 0.62, (r() - 0.5) * 0.4, 6);
    twig(c, h, p, 2.6, 1.4, '#6a5140');
    for (let i = 0; i < 150; i++) {
      const t = Math.pow(r(), 0.75), [x, y, a0] = along(p, t), a = a0 + (r() < 0.5 ? -1 : 1) * (0.12 + (1.25 - 0.75 * t) * r()), len = T * (0.26 + r() * 0.16);
      const ex = x + Math.sin(a) * len, ey = y - Math.cos(a) * len, col = mixc('#33492b', '#7f9a55', r() * 0.65 + 0.35 * t * r());
      for (const [ctx, isH] of [[c, false], [h, true]]) {
        ctx.strokeStyle = isH ? '#ffffff' : col; ctx.lineWidth = 1.15; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + Math.sin(a) * len * 0.5, y - Math.cos(a) * len * 0.5 - 3, ex, ey - 2); ctx.stroke();
      }
    }
  },
  // gałązka bukszpanu: krótkie pędy z parami drobnych, owalnych listków, młode jaśniejsze na końcach
  bukszpan(c, h, T, r) {
    const m = twigPts(r, T * (0.44 + r() * 0.12), T - 4, T * 0.78, (r() - 0.5) * 0.5, 6), all = [m];
    for (let k = 0; k < 5; k++) { const [x, y, a] = along(m, 0.12 + k * 0.17); all.push(twigPts(r, x, y, T * (0.40 - k * 0.045), (k % 2 ? -1 : 1) * -0.35, 5, a + (k % 2 ? 1 : -1) * (0.75 + r() * 0.3))); }
    for (const p of all) twig(c, h, p, 1.8, 0.9, '#5d5a35');
    for (const p of all) {
      const n = p === m ? 13 : 8;
      for (let i = 0; i <= n; i++) {
        const t = 0.06 + 0.94 * i / n, [x, y, a] = along(p, t), young = t > 0.78 && r() < 0.6;
        for (const s of i === n ? [0] : [-1, 1]) {
          const l = T * (0.105 + r() * 0.03) * (1.08 - 0.3 * t);
          leaf(c, h, x, y, a + s * (0.65 + r() * 0.45), l, l * (0.27 + r() * 0.05), young ? mixc('#6f8c3c', '#9db55c', r()) : mixc('#2b4420', '#587640', r()), { shape: 0.62, rib: 'rgba(235,245,200,0.22)' });
        }
      }
    }
  },
  // Japanese maple: palmate, deeply cut, toothed leaves on fine red twigs, held flat
  maple(c, h, T, r) {
    const main = twigPts(r, T * 0.5, T - 4, T * 0.7, (r() - 0.5) * 0.8, 6, (r() - 0.5) * 0.4);
    twig(c, h, main, 2, 0.8, '#5e2a22');
    const spots = [];
    for (let i = 0; i < 7; i++) spots.push(along(main, 0.25 + (i / 7) * 0.75));
    for (const [px, py, pa] of spots) {
      for (const side of [-1, 1]) {
        if (r() < 0.25) continue;
        const pet = T * (0.06 + r() * 0.05), aa = pa + side * (0.7 + r() * 0.5);
        const lx = px + Math.sin(aa) * pet, ly = py - Math.cos(aa) * pet;
        twig(c, h, [[px, py], [lx, ly]], 1, 0.7, '#6e2e24');
        const size = T * (0.13 + r() * 0.06), lobes = 7, base = mixc('#6f2a20', '#a6533a', r());
        for (let l = 0; l < lobes; l++) {
          const la = aa + (l - (lobes - 1) / 2) * 0.42;
          const len = size * (1 - Math.abs(l - 3) * 0.16);
          leaf(c, h, lx, ly, la, len, len * 0.2, base, { serr: 1.1, shape: 0.7, rib: 'rgba(60,10,5,0.25)' });
        }
      }
    }
    const [tx, ty, ta] = along(main, 1);
    for (let l = 0; l < 7; l++) leaf(c, h, tx, ty, ta + (l - 3) * 0.42, T * 0.12 * (1 - Math.abs(l - 3) * 0.16), T * 0.022, mixc('#8a3a2c', '#b0603c', r()), { serr: 1.1, shape: 0.7 });
  },
  // boxwood: a dense clump of small oval leaves, a few fresh light ones
  box(c, h, T, r) {
    for (let i = 0; i < 300; i++) {
      const a = r() * Math.PI * 2, d = Math.sqrt(r()) * T * 0.44;
      const x = T / 2 + Math.cos(a) * d, y = T / 2 + Math.sin(a) * d * 0.95;
      const fresh = r() < 0.12;
      const fill = fresh ? mixc('#6f8a3c', '#93a856', r()) : mixc('#2c4321', '#557038', r());
      leaf(c, h, x, y, r() * Math.PI * 2, T * (0.06 + r() * 0.03), T * (0.022 + r() * 0.008), fill, { shape: 0.6, rib: 'rgba(255,255,220,0.08)' });
    }
  },
  // herbs (rosemary, thyme): upright stems, short needle leaves, grey-green
  herb(c, h, T, r) {
    for (let k = 0; k < 6; k++) {
      const p = twigPts(r, T * (0.3 + r() * 0.4), T - 2, T * (0.6 + r() * 0.3), (r() - 0.5) * 0.9, 5, (k - 2.5) * 0.18);
      twig(c, h, p, 1.6, 0.8, '#5d5a3c');
      for (let i = 0; i < 18; i++) {
        const t = 0.1 + (i / 18) * 0.9, [lx, ly, la] = along(p, t);
        leaf(c, h, lx, ly, la + (i % 2 ? 1 : -1) * (0.6 + r() * 0.4), T * (0.07 + r() * 0.04), T * 0.012, mixc('#4c6236', '#8a9a6a', r()));
      }
    }
  },
};

// alpha coverage above the cutoff, for alpha scaled by s
function coverage(d, s) { let n = 0; const cut = ALPHA_TEST * 255; for (let i = 3; i < d.length; i += 4) if (d[i] * s > cut) n++; return n / (d.length / 4); }
function mipChain(base, N) {
  const levels = [{ data: base, width: N, height: N }];
  const c0 = coverage(base, 1);
  let src = base, n = N;
  while (n > 1) {
    const m = n >> 1, dst = new Uint8Array(m * m * 4);
    for (let y = 0; y < m; y++) for (let x = 0; x < m; x++) {
      for (let ch = 0; ch < 4; ch++) {
        const i = (y * 2 * n + x * 2) * 4 + ch;
        dst[(y * m + x) * 4 + ch] = (src[i] + src[i + 4] + src[i + n * 4] + src[i + n * 4 + 4] + 2) >> 2;
      }
    }
    // keep the leaves from thinning out with distance: scale alpha until coverage matches the full-size level
    let lo = 1, hi = 6;
    for (let k = 0; k < 10; k++) { const mid = (lo + hi) / 2; if (coverage(dst, mid) < c0) lo = mid; else hi = mid; }
    for (let i = 3; i < dst.length; i += 4) dst[i] = Math.min(255, dst[i] * hi);
    levels.push({ data: dst, width: m, height: m });
    src = dst; n = m;
  }
  return levels;
}

const atlases = {};
export function atlas(kind) {
  if (atlases[kind]) return atlases[kind];
  const N = kind === 'herb' ? 256 : 512, T = N / 2;
  const mk = () => { const cv = document.createElement('canvas'); cv.width = cv.height = N; return cv.getContext('2d', { willReadFrequently: true }); };
  const c = mk(), h = mk();
  h.fillStyle = '#000'; h.fillRect(0, 0, N, N);
  const r = rng(1000 + kind.length * 97 + kind.charCodeAt(0));
  for (let t = 0; t < 4; t++) {
    const ox = (t % 2) * T, oy = Math.floor(t / 2) * T;
    for (const ctx of [c, h]) { ctx.save(); ctx.beginPath(); ctx.rect(ox + 3, oy + 3, T - 6, T - 6); ctx.clip(); ctx.translate(ox, oy); }
    DRAW[kind](c, h, T, r);
    c.restore(); h.restore();
  }
  const cd = c.getImageData(0, 0, N, N).data, hd = h.getImageData(0, 0, N, N).data;
  // average leaf colour, bled into the empty pixels so mips do not fringe dark
  let ar = 0, ag = 0, ab = 0, an = 0;
  for (let i = 0; i < cd.length; i += 4) if (cd[i + 3] > 200) { ar += cd[i]; ag += cd[i + 1]; ab += cd[i + 2]; an++; }
  an = Math.max(an, 1); ar /= an; ag /= an; ab /= an;
  // blurred height for soft leaf bevels and ribs
  let H = new Float32Array(N * N);
  for (let i = 0; i < N * N; i++) H[i] = hd[i * 4] / 255;
  for (let pass = 0; pass < 2; pass++) {
    const O = new Float32Array(N * N);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      let s = 0;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) s += H[Math.min(N - 1, Math.max(0, y + dy)) * N + Math.min(N - 1, Math.max(0, x + dx))];
      O[y * N + x] = s / 9;
    }
    H = O;
  }
  const col = new Uint8Array(N * N * 4), nor = new Uint8Array(N * N * 4);
  const hAt = (x, y) => H[Math.min(N - 1, Math.max(0, y)) * N + Math.min(N - 1, Math.max(0, x))];
  const S = kind === 'pine' ? 1.5 : 3;
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const i = (y * N + x) * 4, o = ((N - 1 - y) * N + x) * 4;      // flipped: v runs up the card
    const a = cd[i + 3];
    const k = a / 255;
    col[o] = cd[i] * k + ar * (1 - k); col[o + 1] = cd[i + 1] * k + ag * (1 - k); col[o + 2] = cd[i + 2] * k + ab * (1 - k); col[o + 3] = a;
    const nx = -(hAt(x + 1, y) - hAt(x - 1, y)) * S, ny = (hAt(x, y + 1) - hAt(x, y - 1)) * S;
    const l = Math.hypot(nx, ny, 1);
    nor[o] = (nx / l * 0.5 + 0.5) * 255; nor[o + 1] = (ny / l * 0.5 + 0.5) * 255; nor[o + 2] = (1 / l * 0.5 + 0.5) * 255; nor[o + 3] = 255;
  }
  const map = new THREE.DataTexture(col, N, N, THREE.RGBAFormat, THREE.UnsignedByteType);
  map.mipmaps = mipChain(col, N);
  map.colorSpace = THREE.SRGBColorSpace;
  map.generateMipmaps = false;
  map.minFilter = THREE.LinearMipmapLinearFilter; map.magFilter = THREE.LinearFilter;
  map.anisotropy = 4;
  map.needsUpdate = true;
  const normalMap = new THREE.DataTexture(nor, N, N, THREE.RGBAFormat, THREE.UnsignedByteType);
  normalMap.generateMipmaps = true;
  normalMap.minFilter = THREE.LinearMipmapLinearFilter; normalMap.magFilter = THREE.LinearFilter;
  normalMap.needsUpdate = true;
  return (atlases[kind] = { map, normalMap });
}

// Leaf material: alpha-tested (no sorting, correct shadows: the shadow pass reads map + alphaTest), two-sided,
// and the crown normal is kept on the back faces too, so a crown does not light up inside out.
const noFlip = (sh) => {
  sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>',
    THREE.ShaderChunk.normal_fragment_begin.replace('normal *= faceDirection;', ''));
};
function leafMat(kind, color, env = 0.7, rough = 0.78) {
  const { map, normalMap } = atlas(kind);
  const m = new THREE.MeshStandardMaterial({
    map, normalMap, normalScale: new THREE.Vector2(0.7, 0.7), color, roughness: rough, metalness: 0,
    alphaTest: ALPHA_TEST, side: THREE.DoubleSide, envMapIntensity: env,
  });
  m.name = `leaf-${kind}`;
  m.onBeforeCompile = noFlip;
  m.customProgramCacheKey = () => 'leaf-noflip';
  return m;
}

// ───────── card geometry ─────────
export class Cards {
  constructor() { this.p = []; this.n = []; this.u = []; }
  // a quad from its bottom centre `a`, growing along `up`, `side` across, lit with normal `ln`, atlas tile 0..3
  quad(a, up, side, w, h, ln, tile) {
    const u0 = (tile & 1) * 0.5 + 0.01, v0 = (tile >> 1) * 0.5 + 0.01, du = 0.48;
    const A = a.clone().addScaledVector(side, -w / 2), B = a.clone().addScaledVector(side, w / 2);
    const C = B.clone().addScaledVector(up, h), D = A.clone().addScaledVector(up, h);
    for (const [P, u, v] of [[A, u0, v0], [B, u0 + du, v0], [C, u0 + du, v0 + du], [A, u0, v0], [C, u0 + du, v0 + du], [D, u0, v0 + du]]) {
      this.p.push(P.x, P.y, P.z); this.n.push(ln.x, ln.y, ln.z); this.u.push(u, v);
    }
  }
  get count() { return this.p.length / 18; }
  geometry() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3));
    g.setAttribute('uv', new THREE.Float32BufferAttribute(this.u, 2));
    return g;
  }
}

// a tube that thins from r0 to r1 (TubeGeometry rings sit at curve.getPointAt(i / seg))
export function taperTube(pts, r0, r1, seg = 8, radial = 5) {
  const curve = new THREE.CatmullRomCurve3(pts);
  const g = new THREE.TubeGeometry(curve, seg, 1, radial, false);
  const p = g.attributes.position, c = V(), v = V();
  for (let i = 0; i <= seg; i++) {
    curve.getPointAt(i / seg, c);
    const r = r0 + (r1 - r0) * Math.pow(i / seg, 0.85);
    for (let j = 0; j <= radial; j++) {
      const k = i * (radial + 1) + j;
      v.fromBufferAttribute(p, k).sub(c).multiplyScalar(r).add(c);
      p.setXYZ(k, v.x, v.y, v.z);
    }
  }
  g.computeVertexNormals();
  return { g, curve };
}

export function makePlants(kit) {
  const { add, M } = kit;
  const rnd = rng(4242);
  const NC = { collide: false, uv: false };
  const L = {
    oliveOut: leafMat('olive', '#ffffff', 0.75),
    oliveIn: leafMat('olive', '#a3a596', 0.5),
    pineOut: leafMat('pine', '#ffffff', 0.7),
    pineIn: leafMat('pine', '#8f998a', 0.45),
    mapleDeep: leafMat('maple', '#c9b3ad', 0.6, 0.7),
    mapleWarm: leafMat('maple', '#ffffff', 0.6, 0.7),
    boxOut: leafMat('box', '#ffffff', 0.6),
    boxIn: leafMat('box', '#9da393', 0.45),
    herb: leafMat('herb', '#ffffff', 0.6),
  };
  const stats = { cards: 0, barkTris: 0 };
  const randUnit = () => { const z = rnd() * 2 - 1, a = rnd() * Math.PI * 2, s = Math.sqrt(1 - z * z); return V(Math.cos(a) * s, z, Math.sin(a) * s); };
  const inBall = () => { let v; do v = V(rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1); while (v.lengthSq() > 1); return v; };

  // the crown envelope: an ellipsoid (centre c, radii r) the leaves never leave; `yMax` caps it flat if given
  const env = (E) => ({
    norm: (p) => Math.hypot((p.x - E.c.x) / E.r.x, (p.y - E.c.y) / E.r.y, (p.z - E.c.z) / E.r.z),
    out: (p) => V((p.x - E.c.x) / (E.r.x * E.r.x), (p.y - E.c.y) / (E.r.y * E.r.y), (p.z - E.c.z) / (E.r.z * E.r.z)).normalize(),
    ok(p) { return this.norm(p) <= 1 && (E.yMax == null || p.y <= E.yMax) && (E.yMin == null || p.y >= E.yMin); },
  });

  // `n` crossed card pairs around `tip`, kept inside the envelope; inner cards go to the darker material
  function cluster(out, inner, E, tip, n, o) {
    const en = env(E);
    const tn = en.norm(tip);
    if (tn > 0.85) tip = E.c.clone().lerp(tip, 0.85 / tn);
    for (let i = 0; i < n; i++) {
      const hgt = o.size[0] + rnd() * (o.size[1] - o.size[0]), w = hgt * (o.aspect ?? 0.85);
      const off = inBall().multiplyScalar(o.r); off.y *= o.flat ?? 1;
      let a = tip.clone().add(off);
      const dir = en.out(a);
      let grow;
      if (o.lay) { grow = V(dir.x, 0, dir.z).normalize().multiplyScalar(0.8).add(randUnit().multiplyScalar(0.5)); grow.y = grow.y * 0.25 + 0.08; grow.normalize(); }
      else grow = dir.clone().multiplyScalar(o.outward ?? 0.7).add(randUnit().multiplyScalar(0.6)).addScaledVector(UP, o.up ?? 0.3).normalize();
      const side = new THREE.Vector3().crossVectors(grow, o.lay ? UP : randUnit()).normalize();
      if (side.lengthSq() < 0.5) continue;
      let cn = new THREE.Vector3().crossVectors(side, grow).normalize();
      if (cn.dot(dir) < 0) cn.negate();
      // keep all corners inside: pull the card toward the crown centre, or drop it
      let fits = false;
      for (let k = 0; k < 5 && !fits; k++) {
        const base = a.clone().addScaledVector(grow, -hgt * 0.15);
        const corners = [base.clone().addScaledVector(side, w / 2), base.clone().addScaledVector(side, -w / 2)];
        corners.push(corners[0].clone().addScaledVector(grow, hgt), corners[1].clone().addScaledVector(grow, hgt));
        const c2 = [base.clone().addScaledVector(cn, w / 2), base.clone().addScaledVector(cn, -w / 2)];
        corners.push(...c2, c2[0].clone().addScaledVector(grow, hgt), c2[1].clone().addScaledVector(grow, hgt));
        fits = corners.every((p) => en.ok(p));
        if (!fits) a.lerp(E.c, 0.18);
      }
      if (!fits) continue;
      const d = en.norm(a);
      const tgt = d < (o.innerAt ?? 0.62) ? inner : out;
      const base = a.clone().addScaledVector(grow, -hgt * 0.15);
      const ln1 = dir.clone().multiplyScalar(0.8).addScaledVector(cn, 0.35).addScaledVector(UP, 0.15).normalize();
      tgt.quad(base, grow, side, w, hgt, ln1, Math.floor(rnd() * 4));
      const side2 = cn.clone();
      let cn2 = side.clone(); if (cn2.dot(dir) < 0) cn2.negate();
      const ln2 = dir.clone().multiplyScalar(0.8).addScaledVector(cn2, 0.35).addScaledVector(UP, 0.15).normalize();
      tgt.quad(base, grow, side2, w, hgt, ln2, Math.floor(rnd() * 4));
    }
  }
  function flushCards(cards, mat) {
    if (!cards.count) return;
    stats.cards += cards.count;
    add(cards.geometry(), mat, NC);
  }
  function flushBark(list) {
    if (!list.length) return;
    const g = mergeGeometries(list);
    stats.barkTris += g.index ? g.index.count / 3 : g.attributes.position.count / 3;
    add(g, M.bark, { collide: false });
  }

  // ── olive: two sinuous stems, 7 tapering limbs, 2 twigs each, an airy silvery crown ──
  // crown inside a 0.9·s radius, from 1.64·s to 2.8·s above the pot base (the same footprint as before)
  const outdoor = [], note = (y, ...a) => { if (y > 2.5) outdoor.push([a[0], plants.phase, ...a.slice(1)]); };
  function olive(x, yb, z, s) {
    note(yb, 'olive', x, yb, z, s);
    const bark = [], out = new Cards(), inn = new Cards();
    const E = { c: V(x, yb + 2.22 * s, z), r: V(0.9 * s, 0.58 * s, 0.9 * s) };
    const stems = [];
    for (let k = 0; k < 2; k++) {
      const pts = [];
      for (let i = 0; i <= 5; i++) pts.push(V(x + Math.sin(i * 1.3 + k * 2) * 0.11 * s + k * 0.06 * s, yb + 0.6 * s + i * 0.27 * s, z + Math.cos(i * 0.9 + k) * 0.09 * s));
      const t = taperTube(pts, (0.075 - k * 0.02) * s, (0.032 - k * 0.008) * s, 20, 7);
      bark.push(t.g); stems.push(t.curve);
    }
    const tips = [];
    const NL = 7, a0 = rnd() * 6;
    for (let i = 0; i < NL; i++) {
      const a = a0 + (i / NL) * Math.PI * 2 + (rnd() - 0.5) * 0.4;
      const st = stems[i % 2].getPointAt(0.72 + rnd() * 0.28);
      const el = rnd() * 0.75 - 0.15;
      const end = V(E.c.x + Math.cos(a) * 0.6 * E.r.x, E.c.y + el * E.r.y, E.c.z + Math.sin(a) * 0.6 * E.r.z);
      const mid = st.clone().lerp(end, 0.5); mid.y += 0.12 * s;
      const limb = taperTube([st, mid, end], 0.026 * s, 0.009 * s, 8, 5);
      bark.push(limb.g); tips.push(end);
      for (let j = 0; j < 2; j++) {
        const from = limb.curve.getPointAt(0.55 + rnd() * 0.25);
        const aa = a + (j ? 0.55 : -0.55) + (rnd() - 0.5) * 0.3, ee = el + (rnd() - 0.3) * 0.5;
        const tip = V(E.c.x + Math.cos(aa) * 0.8 * E.r.x, E.c.y + Math.max(-0.5, Math.min(0.55, ee)) * E.r.y, E.c.z + Math.sin(aa) * 0.8 * E.r.z);
        const tw = taperTube([from, from.clone().lerp(tip, 0.5).add(V(0, 0.05 * s, 0)), tip], 0.01 * s, 0.004 * s, 6, 4);
        bark.push(tw.g); tips.push(tip, tw.curve.getPointAt(0.55));
      }
    }
    for (const t of tips) cluster(out, inn, E, t, 10, { r: 0.22 * s, size: [0.22 * s, 0.34 * s], up: 0.35, aspect: 0.8 });
    flushBark(bark); flushCards(out, L.oliveOut); flushCards(inn, L.oliveIn);
  }

  // ── umbrella pine: four slender trunks splaying out of the planter, branches out to a broad flat canopy of
  // needle tufts, from 2.44·s to 3.16·s above the deck, within 1.6·s of the centre ──
  function pine(x, yb, z, s) {
    note(yb, 'pine', x, yb, z, s);
    const bark = [], out = new Cards(), inn = new Cards();
    const E = { c: V(x, yb + 2.8 * s, z), r: V(1.6 * s, 0.36 * s, 1.6 * s) };
    const tips = [];
    for (let k = 0; k < 4; k++) {
      const a = k * 1.7 + 0.4, ex = x + Math.cos(a) * 0.75 * s, ez = z + Math.sin(a) * 0.75 * s;
      const st = V(x + Math.cos(a) * 0.08, yb + 0.7, z + Math.sin(a) * 0.08), end = V(ex, yb + 2.5 * s, ez);
      const mid = V((st.x + ex) / 2 + Math.cos(a + 1.2) * 0.06, yb + 1.6 * s, (st.z + ez) / 2 + Math.sin(a + 1.2) * 0.06);
      bark.push(taperTube([st, mid, end], 0.06 * s, 0.032 * s, 14, 6).g);
      for (let j = 0; j < 5; j++) {
        const aa = a + (j - 2) * 0.6 + (rnd() - 0.5) * 0.2, rho = j === 2 ? 0.2 + rnd() * 0.2 : 0.5 + rnd() * 0.35;
        const tip = V(x + Math.cos(aa) * rho * E.r.x, E.c.y + (rnd() * 0.5 - 0.15) * E.r.y, z + Math.sin(aa) * rho * E.r.z);
        const b = taperTube([end, end.clone().lerp(tip, 0.5).add(V(0, 0.12 * s, 0)), tip], 0.026 * s, 0.008 * s, 7, 5);
        bark.push(b.g); tips.push(tip, b.curve.getPointAt(0.6));
      }
    }
    for (let i = 0; i < 6; i++) { const a = rnd() * 6.28, rho = rnd() * 0.35; tips.push(V(x + Math.cos(a) * rho * E.r.x, E.c.y + 0.25 * E.r.y, z + Math.sin(a) * rho * E.r.z)); }
    for (const t of tips) cluster(out, inn, E, t, 15, { r: 0.3 * s, flat: 0.4, size: [0.24 * s, 0.36 * s], up: 0.6, outward: 0.6, aspect: 0.95, innerAt: 0.55 });
    flushBark(bark); flushCards(out, L.pineOut); flushCards(inn, L.pineIn);
  }

  // ── Japanese maple: five slender stems from the pot, fine twigs, flat layered pads of red leaves ──
  // (same stems and pads as before: tips 0.5 m out at 1.7–1.85 m, an upper tier at 2.15 m)
  function maple(x, yb, z) {
    note(yb, 'maple', x, yb, z);
    const bark = [], deep = new Cards(), warm = new Cards();
    const E = { c: V(x, yb + 1.95, z), r: V(1.0, 0.52, 1.0) };
    const pads = [];
    for (let k = 0; k < 5; k++) {
      const a = k * 1.26 + 0.3, top = 1.7 + (k % 2) * 0.15;
      const st = taperTube([V(x + Math.cos(a) * 0.06, yb + 0.5, z + Math.sin(a) * 0.06), V(x + Math.cos(a) * 0.22, yb + 1.1, z + Math.sin(a + 0.2) * 0.22),
        V(x + Math.cos(a) * 0.5, yb + top, z + Math.sin(a + 0.3) * 0.5)], 0.022 - k * 0.0015, 0.007, 14, 6);
      bark.push(st.g);
      const end = V(x + Math.cos(a) * 0.5, yb + top, z + Math.sin(a + 0.3) * 0.5);
      for (let j = 0; j < 3; j++) {
        const aa = a + (j - 1) * 0.6, tip = V(x + Math.cos(aa) * 0.72, yb + top + 0.05 + (rnd() - 0.5) * 0.1, z + Math.sin(aa + 0.3) * 0.72);
        bark.push(taperTube([st.curve.getPointAt(0.8), end.clone().lerp(tip, 0.4), tip], 0.007, 0.003, 6, 4).g);
        pads.push([tip, 0.24, 16]);
      }
      pads.push([V(x + Math.cos(a) * 0.55, yb + top + 0.05, z + Math.sin(a + 0.3) * 0.55), 0.3, 18]);
    }
    for (let k = 0; k < 3; k++) {
      const a = k * 2.1 + 1.0, tip = V(x + Math.cos(a) * 0.22, yb + 2.15 + rnd() * 0.12, z + Math.sin(a) * 0.22);
      bark.push(taperTube([V(x + Math.cos(a) * 0.12, yb + 1.3, z + Math.sin(a) * 0.12), tip], 0.009, 0.003, 6, 4).g);
      pads.push([tip, 0.26, 22]);
    }
    for (const [t, r, n] of pads) {
      // two reds mixed: the deep one also takes the inside of the crown
      const o = { r, flat: 0.3, size: [0.16, 0.26], lay: true, aspect: 1, innerAt: 0.55 };
      cluster(warm, deep, E, t, Math.round(n * 0.4), o);
      cluster(deep, deep, E, t, Math.round(n * 0.6), o);
    }
    flushBark(bark); flushCards(deep, L.mapleDeep); flushCards(warm, L.mapleWarm);
  }

  // ── shrub: an ellipsoid of leaf cards (box / olive / herb), radii are hard limits ──
  function shrub(cx, cy, cz, rx, ry, rz, kind = 'box', density = 1) {
    const out = new Cards(), inn = new Cards();
    const E = { c: V(cx, cy, cz), r: V(rx, ry, rz) };
    const area = 4 * Math.PI * Math.pow((Math.pow(rx * ry, 1.6) + Math.pow(rx * rz, 1.6) + Math.pow(ry * rz, 1.6)) / 3, 1 / 1.6);
    const per = { box: 120, olive: 80, herb: 200 }[kind] * density;
    const size = { box: [0.13, 0.2], olive: [0.18, 0.26], herb: [0.1, 0.16] }[kind];
    const lim = Math.min(rx, ry, rz);
    const sz = [Math.min(size[0], lim * 0.9), Math.min(size[1], lim * 1.3)];
    const n = Math.max(8, Math.round(area * per / 2));
    for (let i = 0; i < n; i++) {
      const d = 0.35 + 0.55 * Math.sqrt(rnd()), u = randUnit();
      const tip = V(cx + u.x * rx * d, cy + u.y * ry * d, cz + u.z * rz * d);
      cluster(out, inn, E, tip, 1, { r: lim * 0.15, size: sz, up: kind === 'herb' ? 0.9 : 0.35, aspect: 0.9 });
    }
    const [mo, mi] = kind === 'olive' ? [L.oliveOut, L.oliveIn] : kind === 'herb' ? [L.herb, L.herb] : [L.boxOut, L.boxIn];
    flushCards(out, mo); flushCards(inn, mi);
  }

  // ── hedge: a shell of boxwood cards on a box's top and sides, sticking out at most ~4 cm ──
  function hedge(x0, x1, y0, y1, z0, z1, density = 60) {
    note(y0, 'hedge', x0, x1, y0, y1, z0, z1);
    const out = new Cards();
    const faces = [
      { n: V(0, 1, 0), area: (x1 - x0) * (z1 - z0), at: () => V(x0 + rnd() * (x1 - x0), y1, z0 + rnd() * (z1 - z0)) },
      { n: V(1, 0, 0), area: (z1 - z0) * (y1 - y0), at: () => V(x1, y0 + rnd() * (y1 - y0), z0 + rnd() * (z1 - z0)) },
      { n: V(-1, 0, 0), area: (z1 - z0) * (y1 - y0), at: () => V(x0, y0 + rnd() * (y1 - y0), z0 + rnd() * (z1 - z0)) },
      { n: V(0, 0, 1), area: (x1 - x0) * (y1 - y0), at: () => V(x0 + rnd() * (x1 - x0), y0 + rnd() * (y1 - y0), z1) },
      { n: V(0, 0, -1), area: (x1 - x0) * (y1 - y0), at: () => V(x0 + rnd() * (x1 - x0), y0 + rnd() * (y1 - y0), z0) },
    ];
    const P = 0.035;
    const inside = (p) => p.x >= x0 - P && p.x <= x1 + P && p.z >= z0 - P && p.z <= z1 + P && p.y <= y1 + 0.06 && p.y >= y0 - 0.02;
    for (const f of faces) {
      const n = Math.round(f.area * density);
      for (let i = 0; i < n; i++) {
        let sz = 0.16 + rnd() * 0.08;
        const c = f.at().addScaledVector(f.n, -0.03);
        const cn = f.n.clone().add(randUnit().multiplyScalar(0.45)).normalize();
        const ref = Math.abs(cn.y) > 0.8 ? V(rnd() - 0.5, 0, rnd() - 0.5).normalize() : UP;
        const side = new THREE.Vector3().crossVectors(ref, cn).normalize();
        const grow = new THREE.Vector3().crossVectors(cn, side).normalize();
        for (let k = 0; k < 3; k++) {
          const base = c.clone().addScaledVector(grow, -sz / 2);
          const pts = [base.clone().addScaledVector(side, sz / 2), base.clone().addScaledVector(side, -sz / 2)];
          pts.push(pts[0].clone().addScaledVector(grow, sz), pts[1].clone().addScaledVector(grow, sz));
          if (pts.every(inside)) {
            const ln = f.n.clone().multiplyScalar(0.75).addScaledVector(cn, 0.25).addScaledVector(UP, 0.2).normalize();
            out.quad(base, grow, side, sz, sz, ln, Math.floor(rnd() * 4));
            break;
          }
          sz *= 0.7;
        }
      }
    }
    flushCards(out, L.boxOut);
  }

  const plants = { olive, pine, maple, shrub, hedge, materials: L, stats, outdoor, phase: 'root' };
  return plants;
}

// ───────── scanned pot plants (Poly Haven, CC0), loaded after the flat is built ─────────
// Usage: placeModel(kit, name, { x, y, z, yaw, scale, keep, drop, soil, center, footprint, collider, cast })
//  keep / drop: node names to keep or remove (a model file holding several variants, a dense dirt scan)
//  soil: { r, y } a simple soil disc (model units) in place of a dropped dirt mesh
//  footprint: { x0, x1, z0, z1 } in world metres: the model is scaled down, if needed, to stay inside it
//  collider: { r, h } a pot-sized box (model units), pushed now, so walking is right before the model arrives
//  look: { [materialName | '*']: { color, emissive, emissiveIntensity, glowMap, roughness, metalness, env } } per-material
//    tweaks (a subtle palette tint, a lit lamp shade); `color` multiplies the scan's colour map, `glowMap` reuses
//    the colour map as the emissive map. Tweaked materials are cloned once per model + look and shared.
//  label: object name prefix (default 'plant')
// The model is added through kit.later into the staged group, so the furnished / empty toggle covers it.
const loader = new GLTFLoader();
const cache = new Map();
function loadModel(name) {
  if (!cache.has(name)) {
    cache.set(name, loader.loadAsync(`assets/models/${name}/${name}.gltf`).then((gltf) => {
      const swap = new Map();
      gltf.scene.traverse((o) => {
        if (!o.isMesh) return;
        const m = o.material;
        if (!swap.has(m)) {
          // KHR_materials_specular / ior make a MeshPhysicalMaterial: a standard one is cheaper and looks the same here
          const s = new THREE.MeshStandardMaterial({
            name: m.name, color: m.color, map: m.map, normalMap: m.normalMap, normalScale: m.normalScale,
            roughnessMap: m.roughnessMap, metalnessMap: m.metalnessMap, roughness: m.roughness, metalness: m.metalness,
            alphaTest: m.alphaTest, transparent: false, side: m.side, envMapIntensity: 0.35,
            emissive: m.emissive, emissiveMap: m.emissiveMap, emissiveIntensity: m.emissiveIntensity,
          });
          if (s.map) s.map.anisotropy = 4;
          swap.set(m, s);
          m.dispose();
        }
        o.material = swap.get(m);
      });
      return gltf.scene;
    }));
  }
  return cache.get(name);
}

const looks = new Map();
function lookMaterial(name, look, mat) {
  const t = look[mat.name] || look['*'];
  if (!t) return mat;
  const key = `${name}|${JSON.stringify(look)}`;
  if (!looks.has(key)) looks.set(key, new Map());
  const done = looks.get(key);
  if (!done.has(mat)) {
    const m = mat.clone();
    if (t.color) m.color.multiply(new THREE.Color(t.color));
    if (t.emissive) m.emissive.set(t.emissive);
    if (t.emissiveIntensity !== undefined) m.emissiveIntensity = t.emissiveIntensity;
    if (t.glowMap) m.emissiveMap = m.map;
    if (t.roughness !== undefined) m.roughness = t.roughness;
    if (t.metalness !== undefined) m.metalness = t.metalness;
    if (t.env !== undefined) m.envMapIntensity = t.env;
    done.set(mat, m);
  }
  return done.get(mat);
}

export function placeModel(kit, name, o) {
  const { x, y = 0, z, yaw = 0, scale = 1, keep, drop, soil, center = false, footprint, collider, cast = false, look, label = 'plant' } = o;
  if (collider) {
    const r = collider.r * scale;
    kit.colliders.push({ min: V(x - r, y, z - r), max: V(x + r, y + collider.h * scale, z + r), glass: false, staged: true });
  }
  const clipRef = kit.M.soil;      // walk.js sets the overview cut plane on the flat's materials; follow it
  kit.later(async (group) => {
    const src = await loadModel(name);
    const model = src.clone(true);
    for (const c of [...model.children]) {
      if ((keep && !keep.includes(c.name)) || (drop && drop.includes(c.name))) model.remove(c);
    }
    if (center) {
      model.updateMatrixWorld(true);
      const b = new THREE.Box3().setFromObject(model);
      model.position.x -= (b.min.x + b.max.x) / 2;
      model.position.z -= (b.min.z + b.max.z) / 2;
      model.position.y -= b.min.y;
    }
    const obj = new THREE.Group();
    obj.add(model);
    if (soil) {
      const d = new THREE.Mesh(new THREE.CylinderGeometry(soil.r, soil.r, 0.012, 28), kit.M.soil);
      d.position.y = soil.y - 0.006;
      obj.add(d);
    }
    obj.rotation.y = yaw;
    obj.scale.setScalar(scale);
    obj.position.set(x, y, z);
    if (footprint) {
      obj.updateMatrixWorld(true);
      const b = new THREE.Box3().setFromObject(obj);
      const f = Math.min(1,
        b.min.x < x ? (x - footprint.x0) / (x - b.min.x) : 1, b.max.x > x ? (footprint.x1 - x) / (b.max.x - x) : 1,
        b.min.z < z ? (z - footprint.z0) / (z - b.min.z) : 1, b.max.z > z ? (footprint.z1 - z) / (b.max.z - z) : 1);
      if (f < 1) obj.scale.multiplyScalar(Math.max(0.5, f));
    }
    obj.traverse((m) => {
      if (!m.isMesh) return;
      if (look) m.material = lookMaterial(name, look, m.material);
      m.castShadow = cast;
      m.receiveShadow = true;
      const mat = m.material;
      m.onBeforeRender = () => {
        if (mat.clippingPlanes !== clipRef.clippingPlanes) { mat.clippingPlanes = clipRef.clippingPlanes; mat.needsUpdate = true; }
      };
    });
    obj.name = `${label}:${name}`;
    group.add(obj);
  });
}
