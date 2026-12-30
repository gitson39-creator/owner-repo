// Rośliny na tarasie od nowa: drobne liście i igły na prawdziwych gałązkach, słońce prześwieca przez liście, w głębi korony ciemniej.
// Stare, kanciaste wersje znikają po podpięciu światła (mapa światła mieszkania rozpoznaje siatki po liczbie wierzchołków).
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { Cards, taperTube, atlas, V, rng } from './plants.js';

const ROOF = 3.12, UP = V(0, 1, 0);

function leafMat(kind, color, trans) {
  const { map, normalMap } = atlas(kind);
  map.wrapS = map.wrapT = normalMap.wrapS = normalMap.wrapT = THREE.RepeatWrapping; map.needsUpdate = normalMap.needsUpdate = true;
  const m = new THREE.MeshStandardMaterial({ map, normalMap, normalScale: new THREE.Vector2(0.8, 0.8), color, roughness: 0.62, metalness: 0, alphaTest: 0.45, side: THREE.DoubleSide, envMapIntensity: 0.55 });
  m.name = 'taras-' + kind;
  m.onBeforeCompile = (sh) => {
    // całkowita część uv niesie zacienienie karty w koronie (0..15)
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying float vAo;').replace('#include <uv_vertex>', '#include <uv_vertex>\nvAo = floor(uv.x) / 15.0;');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying float vAo;')
      .replace('#include <lights_physical_pars_fragment>', `#include <lights_physical_pars_fragment>
        void RE_Direct_Leaf(const in IncidentLight L, const in vec3 p, const in vec3 n, const in vec3 v, const in vec3 cn, const in PhysicalMaterial mt, inout ReflectedLight r) {
          RE_Direct_Physical(L, p, n, v, cn, mt, r);
          float b = max(-dot(n, L.direction), 0.0) * 0.75 + 0.18;
          r.directDiffuse += L.color * b * BRDF_Lambert(mt.diffuseColor) * vec3(${trans.join(',')});
        }
        #undef RE_Direct
        #define RE_Direct RE_Direct_Leaf`)
      .replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace('normal *= faceDirection;', ''))
      .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
        { vec3 wn = inverseTransformDirection(normal, viewMatrix);
          reflectedLight.indirectDiffuse = reflectedLight.indirectDiffuse * vAo * 1.1 + diffuseColor.rgb * vec3(0.62, 0.72, 0.95) * vAo * (0.62 + 0.38 * wn.y) * 0.9;
          reflectedLight.indirectSpecular *= vAo; reflectedLight.directSpecular *= 0.6; }`);
  };
  m.customProgramCacheKey = () => 'taras-' + trans.join();
  return m;
}

export function buildTerrace(list, M, soft, small) {
  const r = rng(977), k0 = small ? 0.5 : 1;
  const L = {
    pine: leafMat('sosna', '#a8b596', [0.40, 0.50, 0.22]), olive: leafMat('olive', '#eef0dc', [0.9, 1.05, 0.55]),
    box: leafMat('bukszpan', '#cfd8b4', [0.7, 0.9, 0.28]), maple: leafMat('maple', '#a37b72', [0.85, 0.32, 0.2]),
  };
  const bark = M.bark.clone(), core = new THREE.MeshStandardMaterial({ color: '#1b2612', roughness: 1, envMapIntensity: 0.15 });
  const G = {}, grp = (w) => (G[w] ??= { root: new THREE.Group(), cards: {}, bark: [], core: [] });
  const unit = () => { const z = r() * 2 - 1, a = r() * 6.2832, s = Math.sqrt(1 - z * z); return V(Math.cos(a) * s, z, Math.sin(a) * s); };
  // dwie skrzyżowane karty z gałązką: rosną w kierunku d, światło jak dla objętości korony
  const sprig = (C, p, d, w, h, out, ao, one) => {
    const s1 = new THREE.Vector3().crossVectors(d, unit()).normalize(), s2 = new THREE.Vector3().crossVectors(d, s1).normalize();
    for (const [s, n] of one ? [[s1, s2]] : [[s1, s2], [s2, s1]]) {
      const f = n.clone(); if (f.dot(out) < 0) f.negate();
      const ln = out.clone().multiplyScalar(0.75).addScaledVector(f, 0.55).normalize(), i = C.u.length;
      C.quad(p, d, s, w, h, ln, Math.floor(r() * 4));
      const a = Math.max(1, Math.min(15, Math.round(ao * 15))); for (let j = i; j < C.u.length; j += 2) C.u[j] += a;
    }
  };
  const tube = (g, pts, a, b, seg, rad) => { const t = taperTube(pts, a, b, seg, rad); g.bark.push(t.g.index ? t.g.toNonIndexed() : t.g); return t.curve; };
  const cards = (g, k) => (g.cards[k] ??= new Cards());

  // chmura liści: spłaszczona elipsoida pełna gałązek, u góry jasna, od spodu i w środku ciemna
  const cloud = (C, c, R, n, w, h, o = {}) => {
    for (let i = 0; i < n * k0; i++) {
      const u = unit(), q = Math.cbrt(r()) * 0.4 + 0.6 * r() ** 0.35, p = V(c.x + u.x * R.x * q, c.y + u.y * R.y * q, c.z + u.z * R.z * q);
      const out = V(u.x / R.x, u.y / R.y, u.z / R.z).normalize(), sc = 0.75 + r() * 0.5;
      const d = out.clone().multiplyScalar(o.out ?? 0.7).add(unit().multiplyScalar(0.55)).addScaledVector(UP, o.up ?? 0.4).normalize();
      sprig(C, p.addScaledVector(d, -h * sc * 0.45), d, w * sc / Math.sqrt(k0), h * sc / Math.sqrt(k0), out, 0.22 + 0.55 * q * q * (0.6 + 0.4 * u.y) + 0.23 * Math.max(u.y, 0));
    }
  };

  const make = {
    pine(g, x, yb, z, s) {
      const C = cards(g, 'pine'), top = yb + 2.72 * s;
      for (let k = 0; k < 4; k++) {
        const a = k * 1.7 + 0.4, ex = x + Math.cos(a) * 0.72 * s, ez = z + Math.sin(a) * 0.72 * s, b0 = V(x + Math.cos(a) * 0.08, yb + 0.68, z + Math.sin(a) * 0.08);
        const bend = (q, m) => V(b0.x + (ex - b0.x) * q + Math.cos(a + 1.3) * m, b0.y + (yb + 2.42 * s - b0.y) * q, b0.z + (ez - b0.z) * q + Math.sin(a + 1.3) * m);
        const tr = tube(g, [b0, bend(0.3, 0.05), bend(0.62, -0.03), bend(1, 0)], 0.055 * s, 0.03 * s, 22, 10);
        for (let j = 0; j < 7; j++) {
          const aa = a + (j - 3) * 0.47 + (r() - 0.5) * 0.25, rho = j % 3 === 1 ? 0.25 + r() * 0.2 : 0.62 + r() * 0.3;
          const tip = V(x + Math.cos(aa) * rho * 1.3 * s, top + (0.16 * (1 - rho) + (r() - 0.5) * 0.10) * s, z + Math.sin(aa) * rho * 1.3 * s), st = tr.getPointAt(0.80 + r() * 0.2);
          const mid = st.clone().lerp(tip, 0.55); mid.y += 0.02 * s; const lim = tube(g, [st, mid, tip], 0.02 * s, 0.006 * s, 9, 6);
          for (let t = 0; t < 4; t++) {                              // rozwidlenia tuż pod igłami
            const f = lim.getPointAt(0.55 + r() * 0.4), e = f.clone().add(V((r() - 0.5) * 0.34 * s, (0.05 + r() * 0.10) * s, (r() - 0.5) * 0.34 * s));
            tube(g, [f, f.clone().lerp(e, 0.5).add(V(0, 0.015, 0)), e], 0.006 * s, 0.0025 * s, 4, 4);
          }
          cloud(C, V(tip.x, tip.y + 0.07 * s, tip.z), V((0.27 + r() * 0.08) * s, (0.12 + r() * 0.04) * s, (0.27 + r() * 0.08) * s), 300, 0.105 * s, 0.115 * s, { up: 1.0, out: 0.45 });
        }
      }
    },
    olive(g, x, yb, z, s) {
      const C = cards(g, 'olive'), cy = yb + 2.2 * s, st = [];
      for (let k = 0; k < 2; k++) {
        const pts = []; for (let i = 0; i <= 6; i++) pts.push(V(x + Math.sin(i * 1.15 + k * 2) * 0.085 * s + k * 0.05 * s, yb + 0.58 * s + i * 0.215 * s, z + Math.cos(i * 0.9 + k) * 0.075 * s));
        st.push(tube(g, pts, (0.07 - k * 0.02) * s, (0.026 - k * 0.006) * s, 30, 12));
      }
      for (let i = 0; i < 13; i++) {
        const a = i * 2.4 + r() * 0.5, f = st[i % 2].getPointAt(0.62 + r() * 0.38), rho = 0.25 + 0.42 * Math.sqrt(r()), y = cy + (r() - 0.42) * 0.66 * s;
        const tip = V(x + Math.cos(a) * rho * s, y, z + Math.sin(a) * rho * s), mid = f.clone().lerp(tip, 0.5); mid.y += 0.07 * s;
        const lim = tube(g, [f, mid, tip], 0.018 * s, 0.005 * s, 10, 6);
        for (let t = 0; t < 4; t++) { const q = lim.getPointAt(0.45 + r() * 0.5), e = q.clone().addScaledVector(unit(), 0.2 * s); e.y += 0.06 * s; tube(g, [q, q.clone().lerp(e, 0.5).add(V(0, 0.02, 0)), e], 0.005 * s, 0.002 * s, 4, 4); }
        cloud(C, tip, V((0.21 + r() * 0.09) * s, (0.17 + r() * 0.07) * s, (0.21 + r() * 0.09) * s), 62, 0.15 * s, 0.19 * s, { up: 0.3 });
      }
    },
    maple(g, x, yb, z) {
      const C = cards(g, 'maple');
      for (let k = 0; k < 5; k++) {
        const a = k * 1.26 + 0.3, top = 1.62 + (k % 2) * 0.2, P = (q, h) => V(x + Math.cos(a + q * 0.4) * q, yb + h, z + Math.sin(a + q * 0.4) * q);
        const s = tube(g, [P(0.05, 0.48), P(0.16, 0.95), P(0.34, 1.35), P(0.5, top)], 0.021, 0.006, 20, 8);
        for (let j = 0; j < 6; j++) {
          const f = s.getPointAt(0.5 + j * 0.09), b = a + (r() - 0.5) * 2.6, l = 0.22 + r() * 0.25, e = V(f.x + Math.cos(b) * l, f.y + 0.08 + r() * 0.18, f.z + Math.sin(b) * l);
          tube(g, [f, f.clone().lerp(e, 0.5).add(V(0, 0.03, 0)), e], 0.006, 0.002, 6, 5);
          cloud(C, e, V(0.21, 0.06, 0.21), 44, 0.15, 0.16, { up: 0.05, out: 0.9 });
        }
      }
    },
    // żywopłot: ciemny środek i gęsta skorupa drobnych listków, przycięta, ale nierówna
    hedge(g, x0, x1, y0, y1, z0, z1) {
      const C = cards(g, 'box'), q = 0.13, bx = new THREE.BoxGeometry(x1 - x0 - 2 * q, y1 - y0 + 0.02, z1 - z0 - 2 * q); bx.translate((x0 + x1) / 2, (y0 + y1) / 2 - q, (z0 + z1) / 2); g.core.push(bx);
      const wob = (a, b) => 0.022 * Math.sin(a * 5.1 + b * 3.7) + 0.018 * Math.sin(a * 11.3 - b * 7.9 + 1.3);
      const face = (n, area, at) => {
        for (let i = 0; i < area * 430 * k0; i++) {
          const p = at(), hgt = n.y ? 1 : (p.y - y0) / (y1 - y0), deep = r(), s = (0.11 + r() * 0.05) / Math.sqrt(k0);
          p.addScaledVector(n, wob(p.x + p.z, p.y + p.z * 0.6) - 0.075 * deep + 0.015);
          const d = n.clone().multiplyScalar(0.75).add(unit().multiplyScalar(0.75)).addScaledVector(UP, 0.45).normalize();
          sprig(C, p.addScaledVector(d, -s * 0.5), d, s, s, n.clone().addScaledVector(UP, 0.25).normalize(), (n.y ? 1 : 0.42 + 0.45 * hgt) * (1.05 - 0.6 * deep), true);
        }
      };
      const X = x1 - x0, Y = y1 - y0, Z = z1 - z0, a = () => x0 + r() * X, b = () => y0 + r() * Y, c = () => z0 + r() * Z;
      face(V(0, 1, 0), X * Z, () => V(a(), y1, c())); face(V(1, 0, 0), Y * Z, () => V(x1, b(), c())); face(V(-1, 0, 0), Y * Z, () => V(x0, b(), c()));
      face(V(0, 0, 1), X * Y, () => V(a(), b(), z1)); face(V(0, 0, -1), X * Y, () => V(a(), b(), z0));
    },
  };
  for (const [kind, where, ...a] of list) make[kind](grp(where), ...a);
  for (const g of Object.values(G)) {
    for (const b of g.bark) { const u = b.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getY(i) * 0.35, u.getX(i) * 0.9); }
    const put = (geo, m) => { const o = new THREE.Mesh(geo, m); o.castShadow = o.receiveShadow = true; g.root.add(o); };
    for (const [k, C] of Object.entries(g.cards)) put(C.geometry(), L[k]);
    if (g.bark.length) put(mergeGeometries(g.bark), bark);
    if (g.core.length) put(mergeGeometries(g.core), core);
  }
  const li = new THREE.Mesh(mergeGeometries(soft), M.wickerLight.clone()); li.castShadow = li.receiveShadow = true; grp('staged').root.add(li);
  return Object.fromEntries(Object.entries(G).map(([k, g]) => [k, g.root]));
}

// usuwa z połączonych siatek trójkąty leżące na dachu (zostaje to, co w mieszkaniu i na loggiach)
export function dropRoof(root, mats) {
  root.traverse((o) => {
    if (!o.isMesh || Array.isArray(o.material) || !mats(o.material)) return;
    const p = o.geometry.attributes.position, ix = o.geometry.index, n = ix ? ix.count : p.count, keep = [];
    for (let i = 0; i < n; i += 3) { const t = [0, 1, 2].map((j) => (ix ? ix.getX(i + j) : i + j)); if (Math.min(...t.map((j) => p.getY(j))) < ROOF) keep.push(...t); }
    if (keep.length === n) return;
    if (!keep.length) { o.visible = false; o.userData.pusta = true; return; }
    o.geometry.setIndex(keep);
  });
}
