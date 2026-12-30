// Auta: gładka karoseria z przekrojów, a szyby, lampy, listwy i szczeliny drzwi liczone w shaderze, z odbiciem nieba.
import * as THREE from 'three';
import { SUNL, SKYL } from './drzewa.js';

const KIND = [   // [z, wysokość dachu/maski, pół szerokości, linia szyb]
  { L: 2.14, top: [[-2.14, 0.58], [-2.02, 0.74], [-1.6, 0.86], [-0.95, 0.965], [-0.75, 1.03], [-0.05, 1.40], [0.35, 1.455], [1.05, 1.43], [1.55, 1.27], [1.95, 1.0], [2.08, 0.86], [2.14, 0.62]], w: 0.89, belt: 0.93, side: [-0.62, 1.72], roof: [-0.1, 1.3], rear: [1.34, 1.92] },
  { L: 2.32, top: [[-2.32, 0.56], [-2.18, 0.72], [-1.7, 0.85], [-0.95, 0.95], [-0.75, 1.01], [0.0, 1.37], [0.4, 1.42], [1.0, 1.38], [1.7, 1.04], [1.85, 1.01], [2.2, 0.96], [2.32, 0.64]], w: 0.91, belt: 0.92, side: [-0.62, 1.42], roof: [-0.05, 1.05], rear: [1.08, 1.68] },
  { L: 2.24, top: [[-2.24, 0.68], [-2.12, 0.86], [-1.7, 1.0], [-1.0, 1.10], [-0.8, 1.17], [-0.2, 1.58], [0.2, 1.655], [1.45, 1.63], [1.8, 1.45], [2.08, 1.12], [2.18, 0.95], [2.24, 0.7]], w: 0.94, belt: 1.07, side: [-0.66, 1.9], roof: [-0.22, 1.6], rear: [1.66, 2.06] },
];
const curve = (p, z) => {   // monotoniczna krzywa przez punkty
  let i = 0; while (i < p.length - 2 && z > p[i + 1][0]) i++;
  const m = (j) => (j <= 0 || j >= p.length - 1 ? 0 : ((a, b) => (a * b <= 0 ? 0 : (2 * a * b) / (a + b)))((p[j][1] - p[j - 1][1]) / (p[j][0] - p[j - 1][0]), (p[j + 1][1] - p[j][1]) / (p[j + 1][0] - p[j][0])));
  const h = p[i + 1][0] - p[i][0], t = Math.min(Math.max((z - p[i][0]) / h, 0), 1), t2 = t * t, t3 = t2 * t;
  return (2 * t3 - 3 * t2 + 1) * p[i][1] + (t3 - 2 * t2 + t) * h * m(i) + (3 * t2 - 2 * t3) * p[i + 1][1] + (t3 - t2) * h * m(i + 1);
};
function body(k) {
  const K = KIND[k], pos = [], kind = [], idx = [], NZ = 56, NS = 12;
  for (let i = 0; i <= NZ; i++) {
    const u = i / NZ * 2 - 1, z = K.L * Math.sign(u) * (1 - (1 - Math.abs(u)) ** 1.35), e = Math.abs(z / K.L), yt = curve(K.top, z);
    const w = K.w * (1 - 0.20 * e ** 7) * (e > 0.985 ? 0.94 : 1), sill = 0.23 + 0.10 * Math.max(0, e - 0.82) / 0.18, belt = Math.min(K.belt, yt - 0.06);
    for (let s = -NS; s <= NS; s++) {
      const t = 1 - Math.abs(s) / NS; let x, y;                     // t: 0 = próg, 1 = środek dachu
      if (t < 0.4) { const q = t / 0.4; y = sill + (belt - sill) * q; x = w * (0.945 + 0.055 * Math.sin(Math.PI * Math.min(q * 1.15, 1)) - 0.02 * q); }
      else { const a = (t - 0.4) / 0.6 * Math.PI / 2, hi = Math.min(1, (yt - belt) / 0.45); x = w * 0.925 * Math.cos(a) ** (0.30 + 0.12 * hi) * (1 - 0.20 * hi * Math.sin(a)); y = belt + (yt - belt) * Math.sin(a) ** (0.62 + 0.25 * hi); }
      pos.push(Math.sign(s) * x, y, z); kind.push(0);
    }
  }
  const m = 2 * NS + 1;
  for (let i = 0; i < NZ; i++) for (let j = 0; j < m - 1; j++) { const a = i * m + j, b = a + m; idx.push(a, b, b + 1, a, b + 1, a + 1); }
  for (const [i, f] of [[0, 1], [NZ, 0]]) for (let j = 1; j < m - 1; j++) f ? idx.push(i * m, i * m + j, i * m + j + 1) : idx.push(i * m, i * m + j + 1, i * m + j);
  let n = pos.length / 3; const g0 = (g, c, x, y, z) => { g.translate(x, y, z); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { pos.push(p.getX(i), p.getY(i), p.getZ(i)); kind.push(c); } for (const v of g.index.array) idx.push(v + n); n += p.count; };
  for (const z of [-0.62 * K.L, 0.60 * K.L]) for (const x of [-1, 1]) { g0(new THREE.CylinderGeometry(0.325, 0.325, 0.2, 24, 1, true).rotateZ(Math.PI / 2), 1, x * (K.w - 0.09), 0.325, z); g0(new THREE.CircleGeometry(0.325, 24).rotateY(x * Math.PI / 2), 1, x * (K.w + 0.012), 0.325, z); }
  for (const x of [-1, 1]) g0(new THREE.SphereGeometry(0.1, 10, 8).scale(0.95, 0.7, 0.62), 2, x * (K.w + 0.07), K.belt + 0.06, -0.62);
  const g = new THREE.InstancedBufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('aM', new THREE.Float32BufferAttribute(kind, 1)); g.setIndex(idx); g.computeVertexNormals();
  return g;
}
const COL = ['#d9dad8', '#0e0f11', '#5b6065', '#a3a7aa', '#16264a', '#6d1210', '#2b2e31', '#c9c4b8', '#12241d'].map((c) => new THREE.Color(c));

// C: x, z, obrót, kolor, typ, ile słońca
export function buildCars(C, { mat, sky, out, Y0 }) {
  const root = new THREE.Group();
  for (let k = 0; k < 3; k++) {
    const list = []; for (let i = 0; i < C.length; i += 6) if ((C[i + 4] ? 2 : (i / 6) % 2) === k) list.push(i);
    const g = body(k), a = new Float32Array(list.length * 4), b = new Float32Array(list.length * 3), K = KIND[k];
    list.forEach((i, j) => { a.set([C[i], C[i + 1], C[i + 2] * Math.PI / 180, C[i + 5]], j * 4); const c = COL[C[i + 3]]; b.set([c.r, c.g, c.b], j * 3); });
    g.setAttribute('iP', new THREE.InstancedBufferAttribute(a, 4)); g.setAttribute('iC', new THREE.InstancedBufferAttribute(b, 3)); g.instanceCount = list.length;
    const m = new THREE.Mesh(g, mat({
      side: THREE.DoubleSide, uniforms: { tSky: { value: sky }, uS: { value: new THREE.Vector4(...K.side, ...K.rear) }, uK: { value: new THREE.Vector4(K.L, K.w, K.belt, K.roof[0]) }, uR: { value: K.roof[1] } },
      vertexShader: `attribute vec4 iP; attribute vec3 iC; attribute float aM; varying vec3 vW, vO, vN, vC; varying float vM, vS;
        void main() { float c = cos(iP.z), s = sin(iP.z); mat3 R = mat3(c, 0.0, -s, 0.0, 1.0, 0.0, s, 0.0, c); vO = position; vN = R * normal; vC = iC; vM = aM; vS = iP.w;
          vW = R * position + vec3(iP.x, ${Y0.toFixed(1)}, iP.y); gl_Position = projectionMatrix * viewMatrix * vec4(vW, 1.0); }`,
      fragmentShader: `uniform sampler2D tSky; uniform vec4 uS, uK; uniform float uR; varying vec3 vW, vO, vN, vC; varying float vM, vS;
        const vec3 SUNL = vec3(${SUNL.join(',')}), SKYL = vec3(${SKYL.map((v) => v.toFixed(3)).join(',')});
        float box(vec2 p, vec2 a, vec2 b, float r) { vec2 c = (a + b) * 0.5, h = (b - a) * 0.5 - r, d = abs(p - c) - h; return length(max(d, 0.0)) + min(max(d.x, d.y), 0.0) - r; }
        float in0(float d) { float w = fwidth(d) + 1e-4; return 1.0 - smoothstep(-w, w, d); }
        vec3 skyAt(vec3 r) { float el = degrees(asin(clamp(r.y, 0.0, 1.0))); vec3 s = textureLod(tSky, vec2(atan(r.z, r.x) / 6.2831853 + 0.5, (el + 10.0) / 100.0), 2.0).rgb; return min(s * s * 10.0, vec3(4.0)); }
        void main() {
          vec3 V = normalize(cameraPosition - vW), N = normalize(vN), S = normalize(uSunDir); if (dot(N, V) < 0.0) N = -N;
          float ax = abs(vO.x), side = step(uK.y * 0.62, ax); vec2 q = vO.zy;
          vec3 alb = vC; float glass = 0.0, gloss = 0.6, emi = 0.0;
          if (vM < 0.5) {
            float up = smoothstep(uK.z + 0.02, uK.z + 0.03, vO.y);
            // boczne szyby: między słupkami, pochylone jak przednia i tylna
            float lean = (vO.y - uK.z), d0 = q.x - (uS.x + lean * 1.35), d1 = (uS.y - lean * 1.1) - q.x;
            float sg = up * side * smoothstep(0.0, 0.02, d0) * smoothstep(0.0, 0.02, d1) * smoothstep(0.028, 0.042, abs(q.x - 0.42)) * (1.0 - smoothstep(uK.z + 0.34 * (uK.z / 0.93), uK.z + 0.355 * (uK.z / 0.93), vO.y));
            float wf = uK.y * 0.80;
            float front = step(uK.z + 0.03, vO.y) * in0(box(vec2(vO.x, q.x), vec2(-wf, -0.80), vec2(wf, uK.w - 0.02), 0.08)) * (1.0 - side * step(0.0, d0));
            float back = step(uK.z + 0.05, vO.y) * in0(box(vec2(vO.x, q.x), vec2(-wf * 0.92, uS.z), vec2(wf * 0.92, uS.w), 0.07)) * (1.0 - side * step(0.0, d1));
            glass = clamp(sg + front + back, 0.0, 1.0);
            float seam = 0.0;                                       // szczeliny: drzwi, maska, klapa
            if (vO.y > 0.32) { seam = max(seam, side * (1.0 - smoothstep(0.004, 0.012, min(abs(q.x + 0.55), min(abs(q.x - 0.42), abs(q.x - 1.18)))))); seam = max(seam, (1.0 - side) * step(vO.y, uK.z + 0.12) * (1.0 - smoothstep(0.005, 0.014, abs(q.x + 0.86)))); }
            alb = mix(alb, vec3(0.012), seam * (1.0 - glass) * 0.85);
            float low = 1.0 - smoothstep(0.30, 0.33, vO.y); alb = mix(alb, vec3(0.02), low); gloss = mix(gloss, 0.1, low);
            float e = abs(vO.z) / uK.x;
            for (int i = 0; i < 2; i++) { float zc = i == 0 ? -0.62 * uK.x : 0.60 * uK.x, r = length(q - vec2(zc, 0.33)); if (ax > uK.y * 0.72) { float a = in0(r - 0.375); alb = mix(alb, vec3(0.006), a); gloss *= 1.0 - a; } }
            float lampY = uK.z - 0.22, lp = in0(box(vec2(ax, vO.y), vec2(uK.y * 0.52, lampY - 0.075), vec2(uK.y * 1.1, lampY + 0.075), 0.04)) * step(0.90, e);
            if (vO.z < 0.0) { alb = mix(alb, vec3(0.75, 0.78, 0.80), lp); float gr = in0(box(vec2(vO.x, vO.y), vec2(-0.42, 0.36), vec2(0.42, 0.56), 0.03)) * step(0.93, e); alb = mix(alb, vec3(0.012), gr); }
            else alb = mix(alb, vec3(0.42, 0.012, 0.01), lp);
            float pl = in0(box(vec2(vO.x, vO.y), vec2(-0.26, 0.45), vec2(0.26, 0.555), 0.01)) * step(0.95, e); alb = mix(alb, vec3(0.75), pl);
          } else if (vM < 1.5) {
            float zc = vO.z < 0.0 ? -0.62 * uK.x : 0.60 * uK.x; vec2 r2 = vec2(vO.z - zc, vO.y - 0.325); float r = length(r2), an = atan(r2.y, r2.x);
            alb = vec3(0.014); gloss = 0.05; float rim = in0(r - 0.225) * smoothstep(-0.15, 0.25, cos(an * 5.0) + (0.10 - r) * 6.0 + smoothstep(0.19, 0.21, r) * 2.0); alb = mix(alb, vec3(0.42, 0.43, 0.44), rim * step(uK.y, ax)); gloss = mix(gloss, 0.5, rim);
          } else gloss = 0.5;
          float ao = mix(0.35, 1.0, smoothstep(0.15, 0.95, vO.y)), nl = max(dot(N, S), 0.0) * vS;
          alb = mix(alb, vec3(0.010, 0.012, 0.014), glass);
          vec3 c = alb * (SUNL * nl + SKYL * ao * (0.55 + 0.45 * N.y) * mix(0.8, 1.0, vS) + vec3(0.10, 0.10, 0.09) * (0.5 - 0.5 * N.y) * ao);
          vec3 r = reflect(-V, N); float F = 0.04 + 0.96 * pow(1.0 - max(dot(N, V), 0.0), 5.0), g = mix(gloss, 1.0, glass);
          vec3 env = r.y > 0.0 ? mix(vec3(0.16, 0.18, 0.12), skyAt(r), smoothstep(0.02, 0.35, r.y)) : vec3(0.12, 0.12, 0.11);
          c += env * F * g * mix(0.75, 1.0, vS); c += SUNL * pow(max(dot(r, S), 0.0), 600.0) * 9.0 * g * vS;
          c = haze(c, vW);${out}
        }`,
    }));
    m.frustumCulled = false; root.add(m);
  }
  return root;
}
