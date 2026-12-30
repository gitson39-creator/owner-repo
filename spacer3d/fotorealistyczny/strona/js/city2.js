// Okolica z renderów Cycles: teren i dachy z góry (z cieniami drzew), elewacje w czterech stronach świata,
// drzewa ze skanów widziane z 64 kierunków, prawdziwe niebo. Światło jest już w obrazach, więc karta graficzna
// tylko je wyświetla. Kolory zapisane jako pierwiastek z luminancji (zakres podany przy każdej teksturze).
import * as THREE from 'three';
import { buildCars } from './auta.js';
import { buildDetails } from './bryly.js';
import { loadTreeData, treeGeometry, treeMaterial } from './drzewa.js';

const DIR = 'assets/city/', Y0 = -25.6;
const FAC = [[9.6, 12.8], [10.8, 11.2], [9, 14.4], [8.4, 14.4], [8, 13.6], [8, 14], [9.6, 12.8]];
const TINT = {   // odcienie tynku wg typu domu
  0: [[1, 1, 1], [0.90, 0.85, 0.77], [0.76, 0.78, 0.82], [0.98, 0.92, 0.82], [0.66, 0.64, 0.62], [0.9, 0.88, 0.85]],
  1: [[0.95, 0.92, 0.82], [0.84, 0.86, 0.9], [0.97, 0.84, 0.68], [0.82, 0.88, 0.8], [0.93, 0.93, 0.92], [0.78, 0.76, 0.74]],
  2: [[0.88, 0.75, 0.54], [0.92, 0.86, 0.74], [0.70, 0.69, 0.66], [0.82, 0.62, 0.50], [0.80, 0.78, 0.72], [0.66, 0.60, 0.51]],
  3: [[0.90, 0.86, 0.79], [0.80, 0.68, 0.53], [0.71, 0.70, 0.68], [0.86, 0.70, 0.58], [0.77, 0.75, 0.71], [0.90, 0.80, 0.63]],
  4: [[1, 1, 1], [0.8, 0.9, 1], [0.7, 0.78, 0.82], [1, 0.95, 0.9], [0.85, 0.95, 0.95], [0.9, 0.9, 1]],
  5: [[1, 1, 1]], 6: [[1, 1, 1]],
};
const MAPS = { near: [11, 8, 160], mid: [60, 0, 800], far: [-200, 0, 5000] };

const COMMON = `
  uniform vec3 uHaze; uniform vec3 uHazeSun; uniform vec3 uSunDir; uniform float uDens, uFr;
  vec3 haze(vec3 c, vec3 w) {
    vec3 v = w - cameraPosition; float d = length(v); v /= max(d, 1e-3);
    float s = pow(max(dot(normalize(v.xz), normalize(uSunDir.xz)), 0.0), 4.0);
    return mix(c, mix(uHaze, uHazeSun, s), 1.0 - exp(-d * uDens));
  }`;
const OUT = `
    gl_FragColor = vec4(c, 1.0);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>`;

export async function loadCity(renderer, SUN, { small = false } = {}) {
  const aniso = Math.min(8, renderer.capabilities.getMaxAnisotropy());
  const tex = (f, o = {}) => new Promise((ok, no) => new THREE.TextureLoader().load(DIR + f, (t) => {
    t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = o.mip !== false; t.minFilter = o.mip === false ? THREE.LinearFilter : THREE.LinearMipmapLinearFilter;
    t.anisotropy = o.aniso ?? 1; if (o.repeat) t.wrapS = THREE.RepeatWrapping; ok(t);
  }, undefined, () => no(new Error(f))));
  const s = small ? '_s' : '';
  const [L, near, mid, far, sky, fac, TD, ...trees] = await Promise.all([
    fetch(DIR + 'layout.json').then((r) => r.json()),
    tex(`near${s}.webp`, { aniso }), tex(`mid${s}.webp`, { aniso }), tex(`far${s}.webp`, { aniso }), tex('sky.jpg', { mip: false, repeat: true }),
    facades(aniso, small), loadTreeData(aniso), ...[0, 1, 2, 3, 4, 5, 6, 7].map((k) => tex(`d${k}${s}.webp`)),
  ]);
  const U = {
    uHaze: { value: new THREE.Color().setRGB(0.62, 0.72, 0.92, THREE.LinearSRGBColorSpace) },
    uHazeSun: { value: new THREE.Color().setRGB(1.0, 0.98, 1.0, THREE.LinearSRGBColorSpace) },
    uSunDir: { value: SUN.clone().normalize() }, uDens: { value: 1 / 5200 }, uFr: { value: 0 },
  };
  const root = new THREE.Group();
  root.name = 'okolica';
  const mat = (o) => new THREE.ShaderMaterial({ ...o, uniforms: { ...U, ...o.uniforms }, fragmentShader: COMMON + o.fragmentShader });

  // ── teren i dachy: jedno zdjęcie z góry w trzech dokładnościach
  const top = mat({
    side: THREE.DoubleSide,
    uniforms: { tNear: { value: near }, tMid: { value: mid }, tFar: { value: far } },
    vertexShader: 'varying vec3 vW; void main() { vec4 w = modelMatrix * vec4(position, 1.0); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
    fragmentShader: `uniform sampler2D tNear, tMid, tFar; varying vec3 vW;
      vec2 at(vec3 m) { vec2 u = (vW.xz - m.xy) / m.z + 0.5; return vec2(u.x, 1.0 - u.y); }
      float inside(vec2 u, float b) { vec2 e = smoothstep(vec2(0.0), vec2(b), u) * smoothstep(vec2(0.0), vec2(b), 1.0 - u); return e.x * e.y; }
      void main() {
        vec2 a = at(vec3(${MAPS.near.map((v) => v.toFixed(1)).join(',')})), b = at(vec3(${MAPS.mid.map((v) => v.toFixed(1)).join(',')})), d = at(vec3(${MAPS.far.map((v) => v.toFixed(1)).join(',')}));
        vec3 cn = texture2D(tNear, a).rgb, cm = texture2D(tMid, b).rgb, cf = texture2D(tFar, clamp(d, 0.002, 0.998)).rgb;
        vec3 c = mix(cf, cm, inside(b, 0.03)); c = mix(c, cn, inside(a, 0.02));
        c = haze(c * c * 3.0, vW);${OUT}
      }`,
  });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(16000, 16000).rotateX(-Math.PI / 2), top);
  ground.position.y = Y0; root.add(ground);

  // ── domy: ściany z kafli elewacji, dachy ze zdjęcia z góry
  const P = [], N = [], R = [], T = [], I = [], rp = [], ri = [];
  const wall = (ax, az, bx, bz, y0, y1, type, face, tint, sa, sb) => {
    const [w, h] = FAC[type], n = P.length / 3, len = Math.hypot(bx - ax, bz - az), nu = Math.max(1, Math.round(len / w * 3) / 3);
    // okna równo od góry, ostatni kafel ucięty przy ziemi
    for (const [x, z, u, s0] of [[ax, az, 0, sa], [bx, bz, nu, sb]]) for (const y of [y0, y1]) {
      P.push(x, y, z); N.push(type * 4 + face, u, (y - y1) / h); R.push(s0 + Y0); T.push(...tint);
    }
    I.push(n, n + 2, n + 3, n, n + 3, n + 1);
  };
  const box = (x0, x1, z0, z1, y0, y1, t, tint, e0 = 0, e1 = 0, n0 = 0, n1 = 0) => {
    // strony: 0 wschód, 1 zachód, 2 południe, 3 północ; kolejność rogów daje front na zewnątrz
    wall(x1, z1, x1, z0, y0, y1, t, 0, tint, e1, e0); wall(x0, z0, x0, z1, y0, y1, t, 1, tint, 0, 0);
    wall(x0, z1, x1, z1, y0, y1, t, 2, tint, 0, 0); wall(x1, z0, x0, z0, y0, y1, t, 3, tint, n1, n0);
  };
  const poly = (...p) => { const n = rp.length / 3; for (const q of p) rp.push(...q); for (let i = 1; i < p.length - 1; i++) ri.push(n, n + i, n + i + 1); };
  for (let i = 0; i < L.B.length; i += 12) {
    const [x0, x1, z0, z1, h, t, ti, rf, e0, e1, n0, n1] = L.B.slice(i, i + 12), y = Y0 + h, tt = TINT[t][ti % TINT[t].length];
    box(x0, x1, z0, z1, Y0, y, t, tt, e0, e1, n0, n1);
    if (rf === 2) continue;                                        // nasz budynek: dach jest częścią mieszkania
    if (!rf) { poly([x0, y, z0], [x0, y, z1], [x1, y, z1], [x1, y, z0]); continue; }
    const o = 0.45, X0 = x0 - o, X1 = x1 + o, Z0 = z0 - o, Z1 = z1 + o, w = X1 - X0, d = Z1 - Z0, H = y + Math.min(x1 - x0, z1 - z0) * 0.3, cx = (X0 + X1) / 2, cz = (Z0 + Z1) / 2;
    const a = [X0, y, Z0], b = [X1, y, Z0], c = [X1, y, Z1], e = [X0, y, Z1];
    if (w >= d) { const p = [X0 + d * 0.45, H, cz], q = [X1 - d * 0.45, H, cz]; poly(b, a, p, q); poly(c, b, q); poly(e, c, q, p); poly(a, e, p); }
    else { const p = [cx, H, Z0 + w * 0.45], q = [cx, H, Z1 - w * 0.45]; poly(b, a, p); poly(c, b, p, q); poly(e, c, q); poly(a, e, q, p); }
  }
  for (let i = 0; i < L.SK.length; i += 7) {
    const [x0, x1, z0, z1, h0, h1, t] = L.SK.slice(i, i + 7);
    box(x0, x1, z0, z1, Y0 + h0, Y0 + h1, t, TINT[t][(i / 7) % TINT[t].length]);
    poly([x0, Y0 + h1, z0], [x0, Y0 + h1, z1], [x1, Y0 + h1, z1], [x1, Y0 + h1, z0]);
  }
  { // iglica Pałacu Kultury: cienki ostrosłup w kolorze kamienia
    const [x0, x1, z0, z1, , h1] = L.SK.slice(35, 42), x = (x0 + x1) / 2, z = (z0 + z1) / 2, y = Y0 + h1;
    box(x - 1.6, x + 1.6, z - 1.6, z + 1.6, y, y + 14, 5, [1, 1, 1]); box(x - 0.6, x + 0.6, z - 0.6, z + 0.6, y + 14, y + 32, 5, [1, 1, 1]);
  }
  const wg = new THREE.BufferGeometry();
  wg.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); wg.setAttribute('aT', new THREE.Float32BufferAttribute(N, 3));
  wg.setAttribute('aS', new THREE.Float32BufferAttribute(R, 1)); wg.setAttribute('aC', new THREE.Float32BufferAttribute(T, 3)); wg.setIndex(I);
  const walls = new THREE.Mesh(wg, mat({
    uniforms: { tFac: { value: fac } },
    vertexShader: `attribute vec3 aT, aC; attribute float aS; varying vec3 vW, vC; varying vec2 vU; varying float vS; flat varying int vL;
      void main() { vW = position; vU = aT.yz; vL = int(aT.x + 0.5); vC = aC; vS = aS; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `precision highp sampler2DArray; uniform sampler2DArray tFac; float hs(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
      float ns(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(hs(i), hs(i + vec2(1.0, 0.0)), f.x), mix(hs(i + vec2(0.0, 1.0)), hs(i + 1.0), f.x), f.y); } varying vec3 vW, vC; varying vec2 vU; varying float vS; flat varying int vL;
      void main() {
        vec3 c = texture(tFac, vec3(vU, float(vL))).rgb;
        int f = vL % 4;
        if (f == 0 || f == 3) {   // ściana w słońcu: niżej leży cień sąsiedniego domu
          vec3 d = texture(tFac, vec3(vU, float(vL - f + (f == 0 ? 1 : 2)))).rgb;
          c = mix(d, c, smoothstep(vS - 0.35, vS + 0.35, vW.y));
        }
        c = c * c * 3.0;
        float l = dot(c, vec3(0.3, 0.6, 0.1));
        c *= mix(vec3(0.95), vC * vC * 0.80, smoothstep(0.05, 0.3, l));
        // zacieki i nierówny, zabrudzony tynk; każdy dom trochę inny
        float al = vW.x + vW.z, st = ns(vec2(al * 0.9, vW.y * 0.07)) * 0.6 + ns(vec2(al * 3.1, vW.y * 0.16 + 9.0)) * 0.4, sp = ns(vec2(al * 0.16, vW.y * 0.21 + 3.0));
        c *= mix(1.0, 0.74 + 0.22 * st + 0.18 * sp, smoothstep(0.05, 0.3, l));             // odcień tynku, szyby bez zmian
        if (vL / 4 == 4) {        // szklany wieżowiec: niebo odbite mocniej u góry, stropy, piętra techniczne i pojedyncze zasłonięte okna
          float fl = floor((vW.y + 25.6) / 3.8), bay = floor(al / 2.9), up = (vW.y + 25.6) / 230.0, px = fwidth(vW.y);
          c *= mix(vec3(0.62, 0.68, 0.76), vec3(1.10, 1.16, 1.24), smoothstep(0.0, 1.0, up)) * (0.80 + 0.40 * ns(vec2(al * 0.05, vW.y * 0.022)));
          c *= mix(1.0, 0.72 + 0.56 * hs(vec2(fl, bay)), 0.8 * clamp(2.2 / px, 0.0, 1.0));
          c *= mod(fl, 17.0) < 1.5 ? 0.62 : 1.0; c *= 1.0 - 0.35 * step(0.86, fract(al / 8.7));
        }
        c *= mix(0.62, 1.0, smoothstep(0.0, 11.0, vW.y - (${Y0.toFixed(1)})));   // przy ziemi mniej nieba
        c = haze(c, vW);${OUT}
      }`,
  }));
  walls.frustumCulled = false; root.add(walls);
  const rg = new THREE.BufferGeometry();
  rg.setAttribute('position', new THREE.Float32BufferAttribute(rp, 3)); rg.setIndex(ri);
  const roofs = new THREE.Mesh(rg, top); roofs.frustumCulled = false; root.add(roofs);

  // ── drzewa: blisko prawdziwa geometria (dwie dokładności), dalej obrazki zrobione z tych samych drzew
  const NT = L.T.length / 7, near0 = [], MESH = [], IMP = [];
  const tree = (i) => ({ x: L.T[i * 7], z: L.T[i * 7 + 1], h: L.T[i * 7 + 2], k: L.T[i * 7 + 3], t: L.T[i * 7 + 4], s: L.T[i * 7 + 5], w: L.T[i * 7 + 6] });
  for (let i = 0; i < NT; i++) { const a = tree(i); if (Math.hypot(a.x - 11, a.z - 8) < 330) near0.push(i); }
  TD.shapes.forEach((sh, k) => {
    MESH.push(sh.lod.map((l) => {
      const g = treeGeometry(l, 160), m = new THREE.Mesh(g, treeMaterial({ tex: TD.tex, sp: sh.sp, common: COMMON, uniforms: U, out: OUT, Y0 }));
      m.frustumCulled = false; m.userData.drzewo = true; root.add(m); return g;
    }));
  });
  trees.forEach((map, k) => {
    const list = []; for (let i = 0; i < NT; i++) if (L.T[i * 7 + 3] === k) list.push(i);
    const g = new THREE.InstancedBufferGeometry(), n = list.length, a = new Float32Array(n * 4), b = new Float32Array(n * 4), at = new Map();
    list.forEach((i, j) => { const q = tree(i); a.set([q.x, q.z, q.h, q.t], j * 4); b.set([q.s, 1, q.w, 0], j * 4); at.set(i, j); });
    g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
    g.setAttribute('iP', new THREE.InstancedBufferAttribute(a, 4)); const ic = new THREE.InstancedBufferAttribute(b, 4); ic.setUsage(THREE.DynamicDrawUsage); g.setAttribute('iC', ic); g.instanceCount = n;
    IMP.push({ ic, at });
    const m = new THREE.Mesh(g, mat({
      side: THREE.DoubleSide, uniforms: { tT: { value: map }, uR: { value: TD.shapes[k].r }, uPx: { value: (small ? 128 : 256) } },
      vertexShader: `attribute vec4 iP, iC; uniform float uR; varying vec3 vW, vTint; varying vec2 v0, v1, v2; varying float vY; flat varying vec3 vWt; flat varying vec2 f0, f1, f2; flat varying vec2 vSh;
        vec3 dirOf(vec2 f) { vec2 u = f / 7.0 * 2.0 - 1.0; float p = (u.x + u.y) * 0.5, q = (u.x - u.y) * 0.5; return normalize(vec3(p, max(1.0 - abs(p) - abs(q), 0.0), q)); }
        void basis(vec3 d, out vec3 x, out vec3 y) { x = d.y < 0.999 ? normalize(cross(vec3(0.0, 1.0, 0.0), d)) : vec3(1.0, 0.0, 0.0); y = cross(d, x); }
        vec2 onFrame(vec2 f, vec3 cam, vec3 q, float r) {
          vec3 d = dirOf(f), x, y; basis(d, x, y);
          vec3 v = q - cam; float t = -dot(cam, d) / min(dot(v, d), -1e-3);
          vec3 h = cam + v * t; return vec2(dot(h, x), dot(h, y)) / (2.0 * r) + 0.5;
        }
        void main() {
          if (iC.y <= 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
          float r = uR * iP.z; vec3 sq = vec3(iC.z, 1.0, iC.z);             // korona ściśnięta przy ścianach
          vec3 c = vec3(iP.x, ${Y0.toFixed(1)} + iP.z * 0.52, iP.y), cam = (cameraPosition - c) / sq, d = normalize(cam), x, y;
          basis(d, x, y);
          vec3 q = x * position.x * r + y * position.y * r;
          vec3 e = vec3(d.x, max(d.y, 0.001), d.z); e /= abs(e.x) + abs(e.y) + abs(e.z);
          vec2 g = clamp((vec2(e.x + e.z, e.x - e.z) * 0.5 + 0.5) * 7.0, 0.0, 6.9999), i = floor(g), f = g - i;
          f0 = i; f2 = i + 1.0;
          if (f.x > f.y) { f1 = i + vec2(1.0, 0.0); vWt = vec3(1.0 - f.x, f.x - f.y, f.y); } else { f1 = i + vec2(0.0, 1.0); vWt = vec3(1.0 - f.y, f.y - f.x, f.x); }
          vWt = pow(vWt, vec3(3.0)); vWt /= vWt.x + vWt.y + vWt.z;
          v0 = onFrame(f0, cam, q, r); v1 = onFrame(f1, cam, q, r); v2 = onFrame(f2, cam, q, r);
          vW = c + (q + d * r * 0.35) * sq; vY = position.y; vSh = iC.xy;
          float k = iP.w;                                                   // ten sam odcień co w geometrii (obrazek ma k = 0.5)
          vTint = mix(vec3(0.88, 1.00, 0.76), vec3(1.26, 1.14, 0.62), k) / vec3(1.07, 1.07, 0.69) * (0.76 + 0.40 * fract(k * 7.31)) / 1.022;
          gl_Position = projectionMatrix * viewMatrix * vec4(vW, 1.0);
        }`,
      fragmentShader: `uniform sampler2D tT; uniform float uPx; varying vec3 vW, vTint; varying vec2 v0, v1, v2; varying float vY; flat varying vec3 vWt; flat varying vec2 f0, f1, f2; flat varying vec2 vSh;
        vec4 tap(vec2 u, vec2 f, vec2 dx, vec2 dy) {
          if (u.x < 0.004 || u.y < 0.004 || u.x > 0.996 || u.y > 0.996) return vec4(0.0);
          return textureGrad(tT, vec2((f.x + u.x) / 8.0, 1.0 - (f.y + 1.0 - u.y) / 8.0), dx, dy);
        }
        void main() {
          float ign = fract(52.9829189 * fract(dot(gl_FragCoord.xy + uFr, vec2(0.06711056, 0.00583715))));
          if (vSh.y < 0.999 && ign <= 1.0 - vSh.y) discard;
          vec2 dx = dFdx(v0) / 8.0, dy = dFdy(v0) / 8.0;
          vec4 a = tap(v0, f0, dx, dy), b = tap(v1, f1, dx, dy), e = tap(v2, f2, dx, dy);
          float A = a.a * vWt.x + b.a * vWt.y + e.a * vWt.z;
          vec3 c = (a.rgb * a.a * vWt.x + b.rgb * b.a * vWt.y + e.rgb * e.a * vWt.z) / max(A, 1e-3);
          float lod = max(0.0, 0.5 * log2(max(dot(dx, dx), dot(dy, dy)) * uPx * uPx * 64.0));
          vec2 cell = floor(v0 * uPx / exp2(floor(lod))); float h = fract(sin(dot(cell, vec2(12.989, 78.233)) + f0.x * 3.1 + f0.y * 7.7) * 43758.5453);
          if (A < 0.18 + 0.64 * h) discard;                                  // prześwity między liśćmi zamiast gładkiego obrysu
          c = c * c * 1.6 * vTint;
          float sh = smoothstep(vSh.x - 0.10, vSh.x + 0.10, vY * 0.7 + 0.52);      // cień domu pada na dolną część drzewa
          c *= mix(vec3(0.34, 0.42, 0.62), vec3(1.0), vSh.x > 0.0 ? sh : 1.0);
          c = haze(c, vW);${OUT}
        }`,
    }));
    m.frustumCulled = false; root.add(m);
  });
  // co bliżej, to dokładniej: przydział drzew do geometrii i obrazków, gdy kamera się przesunie
  const RANGE = [[0, 26], [26, 62], [48, 115]], last = new THREE.Vector3(1e9, 0, 0); let level = -1;
  const updateTrees = (cam, q) => {
    if (level === q && last.distanceToSquared(cam) < 1.5) return false;
    last.copy(cam); level = q;
    const [r0, r1] = RANGE[q], cnt = MESH.map(() => [0, 0]), band = 0.12;
    const put = (k, l, a, v) => { const g = MESH[k][l], j = cnt[k][l]; if (j >= 160) return; g.attributes.iP.setXYZW(j, a.x, a.z, a.h, a.t); g.attributes.iC.setXYZW(j, a.s, v, a.w, 0); cnt[k][l]++; };
    for (const i of near0) {
      const a = tree(i), d = Math.hypot(a.x - cam.x, a.z - cam.z, Math.max(0, cam.y - (Y0 + a.h * 0.9))) * (a.h < 5 ? 1.5 : 1);
      const f1 = Math.min(Math.max((r1 - d) / (r1 * band), 0), 1), f0 = r0 ? Math.min(Math.max((r0 - d) / (r0 * band), 0), 1) : 0;   // 1 = całkiem geometria
      if (f1 > 0) {
        if (f0 >= 1) put(a.k, 0, a, 1);
        else if (f0 > 0) { put(a.k, 0, a, f0); put(a.k, 1, a, -f0); }
        else put(a.k, 1, a, f1);
      }
      const I = IMP[a.k]; I.ic.setY(I.at.get(i), f0 > 0 ? 0 : 1 - f1);
    }
    MESH.forEach((p, k) => p.forEach((g, l) => { g.instanceCount = cnt[k][l]; g.attributes.iP.needsUpdate = g.attributes.iC.needsUpdate = true; }));
    IMP.forEach((I) => { I.ic.needsUpdate = true; });
    return true;
  };
  updateTrees(new THREE.Vector3(11, 1.6, 8), small ? 0 : 1);

  // ── staw i Wisła: gładka woda odbijająca niebo
  const water = mat({
    uniforms: { tSky: { value: sky }, uTime: { value: 0 } },
    vertexShader: 'varying vec3 vW; void main() { vec4 w = modelMatrix * vec4(position, 1.0); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
    fragmentShader: `uniform sampler2D tSky; varying vec3 vW;
      void main() {
        vec3 v = normalize(vW - cameraPosition);
        vec2 p = vW.xz; float far = 1.0 / (1.0 + length(vW - cameraPosition) * 0.01);
        vec3 n = normalize(vec3((sin(p.x * 1.7 + p.y * 0.6) + sin(p.x * 4.1 - p.y * 2.7)) * 0.012 * far, 1.0, (sin(p.y * 1.9 - p.x * 0.5) + sin(p.y * 3.7 + p.x * 2.1)) * 0.012 * far));
        vec3 r = reflect(v, n); float el = degrees(asin(clamp(r.y, 0.0, 1.0)));
        vec3 s = texture2D(tSky, vec2(atan(r.z, r.x) / 6.2831853 + 0.5, (el + 10.0) / 100.0)).rgb; s = s * s * 10.0;
        float F = 0.03 + 0.97 * pow(1.0 - max(dot(-v, n), 0.0), 5.0);
        vec3 c = haze(vec3(0.035, 0.05, 0.035) + min(s, vec3(3.0)) * F, vW);${OUT}
      }`,
  });
  const pond = (x, z) => { const a = Math.atan2(z, x); return (x / (48 * (1 + 0.1 * Math.sin(3 * a)))) ** 2 + (z / (24 * (1 + 0.16 * Math.cos(2 * a + 1)))) ** 2; };
  const sh = new THREE.Shape();
  for (let i = 0; i <= 160; i++) { const a = i / 160 * Math.PI * 2, r = 1 / Math.sqrt(pond(Math.cos(a), Math.sin(a))); sh[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r, -Math.sin(a) * r); }
  const pm = new THREE.Mesh(new THREE.ShapeGeometry(sh).rotateX(-Math.PI / 2), water); pm.position.set(150, Y0 + 0.04, -40); root.add(pm);
  const rv = new THREE.Mesh(new THREE.PlaneGeometry(360, 12000).rotateX(-Math.PI / 2), water); rv.position.set(980, Y0 + 0.06, 0); root.add(rv);

  // balkony, gzymsy, lukarny, kominy: bez nich domy byłyby pudełkami; gdy plik się nie wczyta, miasto zostaje bez nich
  await buildDetails(DIR + 'domy.bin', { mat, Y0, sky, small, tint: (a, b) => TINT[a][b % TINT[a].length] }).then((d) => root.add(d)).catch((e) => console.warn('okolica się wczytała bez balkonów:', e.message));

  root.add(buildCars(L.C, { mat, sky, out: OUT, Y0 }));

  // ── niebo
  const dome = new THREE.Mesh(new THREE.SphereGeometry(4500, 48, 32), new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: true, uniforms: { ...U, tSky: { value: sky } },
    vertexShader: 'varying vec3 vD; void main() { vD = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D tSky; uniform vec3 uHaze, uHazeSun, uSunDir; varying vec3 vD;
      void main() {
        vec3 d = normalize(vD); float el = degrees(asin(d.y));
        vec2 u = vec2(atan(d.z, d.x) / 6.2831853 + 0.5, (max(el, 0.4) + 10.0) / 100.0);
        vec3 c = textureLod(tSky, u, 0.0).rgb; c += (fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) - 0.5) / 200.0; c = c * c * 10.0;
        float s = pow(max(dot(normalize(d.xz), normalize(uSunDir.xz)), 0.0), 4.0);
        c = mix(mix(uHaze, uHazeSun, s), c, smoothstep(-0.5, 5.0, el) * 0.9 + 0.1 * smoothstep(0.0, 14.0, el));${OUT}
      }`,
  }));
  dome.name = 'niebo'; dome.frustumCulled = false; dome.renderOrder = -10;
  return { root, dome, haze: U, updateTrees };
}

// kafle elewacji jako tablica tekstur: każdy typ i strona świata to osobna warstwa, którą można powtarzać
async function facades(aniso, small) {
  const S = small ? 256 : 512, img = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('fac')); i.src = DIR + 'fac.webp'; });
  const cv = document.createElement('canvas'); cv.width = cv.height = S;
  const g = cv.getContext('2d', { willReadFrequently: true }), data = new Uint8Array(S * S * 4 * 28);
  g.translate(0, S); g.scale(1, -1);
  for (let l = 0; l < 28; l++) { g.drawImage(img, (l % 4) * 512, (l >> 2) * 512, 512, 512, 0, 0, S, S); data.set(g.getImageData(0, 0, S, S).data, l * S * S * 4); }
  const t = new THREE.DataArrayTexture(data, S, S, 28);
  t.format = THREE.RGBAFormat; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = aniso; t.needsUpdate = true;
  return t;
}
