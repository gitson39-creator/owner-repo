// Okolica z renderów Cycles: teren i dachy z góry (z cieniami drzew), elewacje w czterech stronach świata,
// drzewa ze skanów widziane z 64 kierunków, prawdziwe niebo. Światło jest już w obrazach, więc karta graficzna
// tylko je wyświetla. Kolory zapisane jako pierwiastek z luminancji (zakres podany przy każdej teksturze).
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const DIR = 'assets/city/', Y0 = -25.6;
const FAC = [[9.6, 12.8], [10.8, 11.2], [9, 14.4], [8.4, 14.4], [8, 13.6], [8, 14], [9.6, 12.8]];
const TINT = {   // odcienie tynku wg typu domu
  0: [[1, 1, 1], [0.90, 0.85, 0.77], [0.76, 0.78, 0.82], [0.98, 0.92, 0.82], [0.66, 0.64, 0.62], [0.9, 0.88, 0.85]],
  1: [[1, 0.97, 0.88], [0.93, 0.95, 1], [1, 0.9, 0.78], [0.9, 0.96, 0.88], [1, 1, 1], [0.88, 0.86, 0.84]],
  2: [[0.98, 0.88, 0.70], [1, 0.95, 0.84], [0.84, 0.83, 0.80], [0.95, 0.80, 0.70], [0.92, 0.90, 0.84], [0.80, 0.75, 0.66]],
  3: [[1, 0.96, 0.9], [0.95, 0.84, 0.7], [0.85, 0.84, 0.82], [1, 0.88, 0.78], [0.9, 0.88, 0.84], [1, 0.93, 0.8]],
  4: [[1, 1, 1], [0.8, 0.9, 1], [0.7, 0.78, 0.82], [1, 0.95, 0.9], [0.85, 0.95, 0.95], [0.9, 0.9, 1]],
  5: [[1, 1, 1]], 6: [[1, 1, 1]],
};
const MAPS = { near: [11, 8, 160], mid: [60, 0, 800], far: [-200, 0, 5000] };

const COMMON = `
  uniform vec3 uHaze; uniform vec3 uHazeSun; uniform vec3 uSunDir; uniform float uDens;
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
  const [L, near, mid, far, sky, fac, ...trees] = await Promise.all([
    fetch(DIR + 'layout.json').then((r) => r.json()),
    tex(`near${s}.webp`, { aniso }), tex(`mid${s}.webp`, { aniso }), tex(`far${s}.webp`, { aniso }), tex('sky.jpg', { mip: false, repeat: true }),
    facades(aniso, small), tex(`lipa${s}.webp`), tex(`dab${s}.webp`), tex(`klon${s}.webp`),
  ]);
  const U = {
    uHaze: { value: new THREE.Color().setRGB(0.62, 0.72, 0.92, THREE.LinearSRGBColorSpace) },
    uHazeSun: { value: new THREE.Color().setRGB(1.0, 0.98, 1.0, THREE.LinearSRGBColorSpace) },
    uSunDir: { value: SUN.clone().normalize() }, uDens: { value: 1 / 5200 },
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
    fragmentShader: `precision highp sampler2DArray; uniform sampler2DArray tFac; varying vec3 vW, vC; varying vec2 vU; varying float vS; flat varying int vL;
      void main() {
        vec3 c = texture(tFac, vec3(vU, float(vL))).rgb;
        int f = vL % 4;
        if (f == 0 || f == 3) {   // ściana w słońcu: niżej leży cień sąsiedniego domu
          vec3 d = texture(tFac, vec3(vU, float(vL - f + (f == 0 ? 1 : 2)))).rgb;
          c = mix(d, c, smoothstep(vS - 0.35, vS + 0.35, vW.y));
        }
        c = c * c * 3.0;
        float l = dot(c, vec3(0.3, 0.6, 0.1));
        c *= mix(vec3(0.95), vC * vC * 0.80, smoothstep(0.05, 0.3, l));             // odcień tynku, szyby bez zmian
        c *= mix(0.62, 1.0, smoothstep(0.0, 11.0, vW.y - (${Y0.toFixed(1)})));   // przy ziemi mniej nieba
        c = haze(c, vW);${OUT}
      }`,
  }));
  walls.frustumCulled = false; root.add(walls);
  const rg = new THREE.BufferGeometry();
  rg.setAttribute('position', new THREE.Float32BufferAttribute(rp, 3)); rg.setIndex(ri);
  const roofs = new THREE.Mesh(rg, top); roofs.frustumCulled = false; root.add(roofs);

  // ── drzewa
  const RAD = [0.6986, 0.6563, 0.6991], by = [[], [], []];
  for (let i = 0; i < L.T.length; i += 6) by[L.T[i + 3]].push(i);
  trees.forEach((map, k) => {
    const g = new THREE.InstancedBufferGeometry(), n = by[k].length, a = new Float32Array(n * 4), b = new Float32Array(n * 2);
    by[k].forEach((i, j) => { a.set([L.T[i], L.T[i + 1], L.T[i + 2], j], j * 4); b.set([L.T[i + 4], L.T[i + 5]], j * 2); });
    g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
    g.setAttribute('iP', new THREE.InstancedBufferAttribute(a, 4)); g.setAttribute('iC', new THREE.InstancedBufferAttribute(b, 2)); g.instanceCount = n;
    const m = new THREE.Mesh(g, mat({
      side: THREE.DoubleSide, uniforms: { tT: { value: map }, uR: { value: RAD[k] }, uPx: { value: (small ? 192 : 384) } },
      vertexShader: `attribute vec4 iP; attribute vec2 iC; uniform float uR; varying vec3 vW, vTint; varying vec2 v0, v1, v2; varying float vY; flat varying vec3 vWt; flat varying vec2 f0, f1, f2; flat varying float vSh;
        vec3 dirOf(vec2 f) { vec2 u = f / 7.0 * 2.0 - 1.0; float p = (u.x + u.y) * 0.5, q = (u.x - u.y) * 0.5; return normalize(vec3(p, max(1.0 - abs(p) - abs(q), 0.0), q)); }
        void basis(vec3 d, out vec3 x, out vec3 y) { x = d.y < 0.999 ? normalize(cross(vec3(0.0, 1.0, 0.0), d)) : vec3(1.0, 0.0, 0.0); y = cross(d, x); }
        vec2 onFrame(vec2 f, vec3 cam, vec3 q, float r) {
          vec3 d = dirOf(f), x, y; basis(d, x, y);
          vec3 v = q - cam; float t = -dot(cam, d) / min(dot(v, d), -1e-3);
          vec3 h = cam + v * t; return vec2(dot(h, x), dot(h, y)) / (2.0 * r) + 0.5;
        }
        void main() {
          float r = uR * iP.z; vec3 c = vec3(iP.x, ${Y0.toFixed(1)} + iP.z * 0.52, iP.y), cam = cameraPosition - c, d = normalize(cam), x, y;
          basis(d, x, y);
          vec3 q = x * position.x * r + y * position.y * r;
          vec3 e = vec3(d.x, max(d.y, 0.001), d.z); e /= abs(e.x) + abs(e.y) + abs(e.z);
          vec2 g = clamp((vec2(e.x + e.z, e.x - e.z) * 0.5 + 0.5) * 7.0, 0.0, 6.9999), i = floor(g), f = g - i;
          f0 = i; f2 = i + 1.0;
          if (f.x > f.y) { f1 = i + vec2(1.0, 0.0); vWt = vec3(1.0 - f.x, f.x - f.y, f.y); } else { f1 = i + vec2(0.0, 1.0); vWt = vec3(1.0 - f.y, f.y - f.x, f.x); }
          vWt = pow(vWt, vec3(2.5)); vWt /= vWt.x + vWt.y + vWt.z;
          v0 = onFrame(f0, cam, q, r); v1 = onFrame(f1, cam, q, r); v2 = onFrame(f2, cam, q, r);
          vW = c + q + d * r * 0.35; vY = position.y; vSh = iC.y;
          vTint = mix(mix(vec3(1.25, 1.45, 1.1), vec3(1.55, 1.6, 1.0), smoothstep(0.0, 0.6, iC.x)), vec3(1.95, 1.6, 0.85), smoothstep(0.86, 1.0, iC.x)) * (0.88 + 0.24 * fract(iC.x * 7.3));
          gl_Position = projectionMatrix * viewMatrix * vec4(vW, 1.0);
        }`,
      fragmentShader: `uniform sampler2D tT; uniform float uPx; varying vec3 vW, vTint; varying vec2 v0, v1, v2; varying float vY; flat varying vec3 vWt; flat varying vec2 f0, f1, f2; flat varying float vSh;
        vec4 tap(vec2 u, vec2 f, vec2 dx, vec2 dy) {
          if (u.x < 0.004 || u.y < 0.004 || u.x > 0.996 || u.y > 0.996) return vec4(0.0);
          return textureGrad(tT, vec2((f.x + u.x) / 8.0, 1.0 - (f.y + 1.0 - u.y) / 8.0), dx, dy);
        }
        void main() {
          vec2 dx = dFdx(v0) / 8.0, dy = dFdy(v0) / 8.0;
          vec4 a = tap(v0, f0, dx, dy), b = tap(v1, f1, dx, dy), e = tap(v2, f2, dx, dy);
          float A = a.a * vWt.x + b.a * vWt.y + e.a * vWt.z;
          vec3 c = (a.rgb * a.a * vWt.x + b.rgb * b.a * vWt.y + e.rgb * e.a * vWt.z) / max(A, 1e-3);
          float lod = max(0.0, 0.5 * log2(max(dot(dx, dx), dot(dy, dy)) * uPx * uPx * 64.0));
          A *= 1.0 + lod * 0.28;
          A = clamp((A - 0.42) / max(fwidth(A), 1e-3) + 0.5, 0.0, 1.0);
          if (A < 0.5) discard;
          c = c * c * vTint; { float g = dot(c, vec3(0.3, 0.6, 0.1)); c = max(mix(vec3(g), c, 1.12), 0.0) * (0.72 + 1.6 * min(g, 0.35)); }
          float sh = smoothstep(vSh - 0.12, vSh + 0.12, vY * 0.7 + 0.52);      // cień domu pada na dolną część drzewa
          c *= mix(vec3(0.36, 0.44, 0.58), vec3(1.0), vSh > 0.0 ? sh : 1.0);
          c = haze(c, vW);${OUT}
        }`,
    }));
    m.frustumCulled = false; root.add(m);
  });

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

  root.add(cars(L.C));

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
  return { root, dome, haze: U };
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

// auto z przekrojów wzdłuż długości: nadwozie, szyby, koła
function cars(C) {
  const build = (st) => {
    const pos = [], col = [], paint = [1, 1, 1], glass = [0.02, 0.025, 0.03], dark = [0.03, 0.03, 0.03];
    const tri = (a, b, c, k) => { pos.push(...a, ...b, ...c); for (let i = 0; i < 3; i++) col.push(...k); };
    const quad = (a, b, c, d, k) => { tri(a, b, c, k); tri(a, c, d, k); };
    const ring = ([z, w, yb, ym, yt, wt]) => [[w * 0.96, yb, z], [w, (yb + ym) / 2, z], [w * 0.97, ym, z], [wt, yt, z], [-wt, yt, z], [-w * 0.97, ym, z], [-w, (yb + ym) / 2, z], [-w * 0.96, yb, z]];
    for (let i = 0; i < st.length - 1; i++) {
      const a = ring(st[i]), b = ring(st[i + 1]), up = Math.max(st[i][4] - st[i][3], st[i + 1][4] - st[i + 1][3]) > 0.2, slope = Math.abs(st[i][4] - st[i + 1][4]) > 0.2;
      for (let j = 0; j < 7; j++) quad(a[j], b[j], b[j + 1], a[j + 1], j === 3 ? (slope ? glass : paint) : (j === 2 || j === 4) && up ? glass : paint);
    }
    for (const [s, f] of [[st[0], 1], [st[st.length - 1], -1]]) { const r = ring(s); for (let j = 1; j < 7; j++) f > 0 ? tri(r[0], r[j], r[j + 1], paint) : tri(r[0], r[j + 1], r[j], paint); }
    for (const z of [-1.35, 1.32]) for (const x of [-0.84, 0.84]) {
      const g = new THREE.CylinderGeometry(0.32, 0.32, 0.2, 14).rotateZ(Math.PI / 2).translate(x, 0.32, z).toNonIndexed(), p = g.attributes.position;
      for (let i = 0; i < p.count; i++) { pos.push(p.getX(i), p.getY(i), p.getZ(i)); col.push(...dark); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g;
  };
  const kinds = [
    build([[-2.2, 0.68, 0.36, 0.56, 0.6, 0.6], [-2.02, 0.86, 0.24, 0.74, 0.78, 0.74], [-1.05, 0.9, 0.2, 0.9, 0.95, 0.78], [-0.3, 0.9, 0.2, 0.93, 1.4, 0.6], [0.75, 0.9, 0.2, 0.95, 1.42, 0.6], [1.55, 0.89, 0.2, 0.96, 1.04, 0.7], [2.05, 0.85, 0.24, 0.9, 0.95, 0.72], [2.2, 0.72, 0.36, 0.7, 0.74, 0.62]]),
    build([[-2.15, 0.7, 0.4, 0.66, 0.7, 0.62], [-1.98, 0.88, 0.28, 0.88, 0.93, 0.76], [-1.15, 0.92, 0.25, 1.02, 1.07, 0.8], [-0.5, 0.92, 0.25, 1.04, 1.6, 0.66], [1.5, 0.92, 0.25, 1.06, 1.63, 0.66], [2.0, 0.9, 0.28, 1.05, 1.12, 0.74], [2.12, 0.8, 0.4, 0.85, 0.9, 0.7]]),
  ];
  const cols = ['#e8e8e6', '#17181a', '#6d7277', '#b4b8bb', '#1c2f52', '#7c1c1a', '#3a3d40', '#d9d5cb', '#20352c'].map((c) => new THREE.Color(c));
  const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.28, metalness: 0.1, envMapIntensity: 0.9, side: THREE.DoubleSide });
  const root = new THREE.Group(), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), one = new THREE.Vector3(1, 1, 1);
  kinds.forEach((g, k) => {
    const list = []; for (let i = 0; i < C.length; i += 5) if (C[i + 4] === k) list.push(i);
    const im = new THREE.InstancedMesh(g, mat, list.length);
    list.forEach((i, j) => { m4.compose(new THREE.Vector3(C[i], Y0, C[i + 1]), q.setFromAxisAngle(up, C[i + 2] * Math.PI / 180), one); im.setMatrixAt(j, m4); im.setColorAt(j, cols[C[i + 3]].clone().multiplyScalar(0.55 + (i % 7) * 0.06)); });
    im.frustumCulled = false; root.add(im);
  });
  return root;
}
