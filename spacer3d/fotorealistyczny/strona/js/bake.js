// Światło policzone w Blenderze (Cycles) i zapisane w plikach assets/bake:
//   lm_F.webp / lm_B.webp   mapa światła odbitego i nieba: mieszkanie urządzone / stan deweloperski (pierwiastek z wartości, zakres 0..max)
//   uv.bin                  współrzędne tej mapy, po dwie liczby uint16 na każdy róg trójkąta
//   vl_F.bin / vl_B.bin     to samo światło zapisane w wierzchołkach, dla gęstych mebli i roślin
//   light.json              która siatka czego używa (klucz = liczba wierzchołków i suma położeń)
// Bezpośrednie słońce zostaje na żywo (ostre cienie), wypalone jest wszystko poza nim.
import * as THREE from 'three';

const DIR = 'assets/bake/';
const keyOf = (o) => {
  const p = o.geometry.attributes.position, v = new THREE.Vector3();
  let x = 0, y = 0, z = 0;
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(o.matrixWorld); x += v.x; y += v.y; z += v.z; }
  return [p.count, o.geometry.index ? o.geometry.index.count : p.count, x.toFixed(0), y.toFixed(0), z.toFixed(0)].join('_');
};

// wspólne dla wszystkich materiałów: mapa, zakres, sonda odbić
const U = { tLM: { value: null }, uLM: { value: 2 }, uLMGain: { value: 1 } };
let info = null, uv = null, off = null, sets = {}, maps = {}, state = 'F';
const out = new Set();
const vlMeshes = [], done = new WeakSet();

export async function loadBake(small, onProgress = () => {}) {
  const get = async (f, t) => { const r = await fetch(DIR + f); if (!r.ok) throw new Error(f + ' ' + r.status); return r[t](); };
  const tex = (f) => new Promise((ok, no) => new THREE.TextureLoader().load(DIR + f, (t) => {
    t.colorSpace = THREE.NoColorSpace; t.flipY = true; t.generateMipmaps = false; t.minFilter = t.magFilter = THREE.LinearFilter; ok(t);
  }, undefined, no));
  const s = small ? '_2k' : '';
  const [j, a, vf, vb, lf, of] = await Promise.all([get('light.json', 'json'), get('uv.bin', 'arrayBuffer'), get('vl_F.bin', 'arrayBuffer'), get('vl_B.bin', 'arrayBuffer'), tex(`lm_F${s}.webp`), get('off.bin', 'arrayBuffer')]);
  info = new Map(j.meshes.map((m) => [m.k, m]));
  uv = new Uint16Array(a); off = new Uint8Array(of); sets = { F: new Uint8Array(vf), B: new Uint8Array(vb) }; maps.F = lf;
  U.uLM.value = j.max; U.tLM.value = lf;
  tex(`lm_B${s}.webp`).then((t) => { maps.B = t; if (state === 'B') U.tLM.value = t; }, (e) => console.warn('brak mapy stanu deweloperskiego', e));
  return true;
}

const CHUNK = `
  {
    vec3 L = BAKE_LIGHT;
    L *= L * uLM * uLMGain;
    // mapa światła zna tylko płaską ściankę: drobny relief z mapy normalnych przyciemnia ją lub rozjaśnia
    #ifdef USE_NORMALMAP
      vec3 kw = normalize( ( viewMatrix * vec4( 0.45, 0.8, -0.4, 0.0 ) ).xyz );
      L *= clamp( ( 1.0 + 0.9 * dot( normal, kw ) ) / ( 1.0 + 0.9 * dot( nonPerturbedNormal, kw ) ), 0.6, 1.4 );
    #endif
    irradiance = L * PI;
    #if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
      iblIrradiance = vec3( 0.0 );
      float occ = clamp( dot( L, vec3( 0.333 ) ) * 3.2, 0.0, 1.0 ) * smoothstep( 0.0, 0.05, abs( dot( nonPerturbedNormal, geometryViewDir ) ) );   // ścianka widziana z boku nie błyszczy niebem
      radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness ) * occ;
    #endif
  }`;

// materiał zmieniany na miejscu (pbr.js i przekrój w Widoku 3D trzymają do niego uchwyt); kopia tylko wtedy,
// gdy ten sam materiał jest potrzebny w obu odmianach
const patched = new Map();
// kafel tekstury przesuwany płynnie w różnych miejscach: słoje i żyły nie powtarzają się co metr
const VARY = `
  #ifdef USE_MAP
  {
    vec2 q = vMapUv * 0.55, qi = floor(q), qf = fract(q); qf = qf * qf * (3.0 - 2.0 * qf);
    #define H2( p ) fract( sin( dot( p, vec2( 127.1, 311.7 ) ) ) * 43758.5453 )
    float k = mix( mix( H2( qi ), H2( qi + vec2( 1, 0 ) ), qf.x ), mix( H2( qi + vec2( 0, 1 ) ), H2( qi + vec2( 1, 1 ) ), qf.x ), qf.y ) * 6.0;
    float ia = floor( k ), f = fract( k );
    vec2 oa = sin( vec2( 3.0, 7.0 ) * ia ), ob = sin( vec2( 3.0, 7.0 ) * ( ia + 1.0 ) ), dx = dFdx( vMapUv ), dy = dFdy( vMapUv );
    vec4 a = textureGrad( map, vMapUv + oa, dx, dy ), b = textureGrad( map, vMapUv + ob, dx, dy );
    diffuseColor *= mix( a, b, smoothstep( 0.35, 0.65, f - 0.25 * dot( a.rgb - b.rgb, vec3( 1.0 ) ) ) );
  }
  #endif`;
function patch(m, mode) {
  const was = patched.get(m);
  if (was?.[mode]) return was[mode];
  const c = was ? m.clone() : m;
  const inner = was ? was.inner : m.onBeforeCompile, innerKey = was ? was.innerKey : m.customProgramCacheKey.call(m);
  patched.set(m, { ...(was ?? {}), inner, innerKey, [mode]: c });
  c.customProgramCacheKey = () => innerKey + '|bake-' + mode + (m.userData.vary ? 'v' : '');
  c.onBeforeCompile = function (sh, r) {
    inner?.call(this, sh, r);
    Object.assign(sh.uniforms, U);
    if (mode === 'lm') {
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 aLM; centroid varying vec2 vLM;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvLM = aLM;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\ncentroid varying vec2 vLM; uniform sampler2D tLM; uniform float uLM, uLMGain;');
    } else {
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 aL; varying vec3 vL;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvL = aL;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vL; uniform float uLM, uLMGain;');
    }
    if (m.userData.vary) sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', VARY);
    sh.fragmentShader = sh.fragmentShader.replace('#include <lights_fragment_maps>', CHUNK.replace('BAKE_LIGHT', mode === 'lm' ? 'texture2D( tLM, vLM ).rgb' : 'vL'));
  };
  c.needsUpdate = true;
  return c;
}

// ścianki leżące w jednej płaszczyźnie rozsunięte o setne milimetra, dokładnie tak jak przy liczeniu światła
function shift(g, d) {
  const p = g.attributes.position.array, a = new Float32Array(p);
  for (let t = 0; t < d.length; t++) {
    if (!d[t] || d[t] === 255) continue;
    const i = t * 9, ux = p[i + 3] - p[i], uy = p[i + 4] - p[i + 1], uz = p[i + 5] - p[i + 2], vx = p[i + 6] - p[i], vy = p[i + 7] - p[i + 1], vz = p[i + 8] - p[i + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, k = d[t] * 1e-5 / (Math.hypot(nx, ny, nz) || 1);
    for (let c = 0; c < 9; c += 3) { a[i + c] += nx * k; a[i + c + 1] += ny * k; a[i + c + 2] += nz * k; }
  }
  g.setAttribute('position', new THREE.BufferAttribute(a, 3));
}

// duże ścianki rosną o 0,2 mm z każdej strony i zachodzą na siebie: przez styk dwóch bloków nie prześwituje jasny pokój obok
// (znacznik 255 = bok stale zasłonięty: cofa się o 1,5 mm, żeby jego krawędź nie wystawała)
function grow(g, d) {
  const p = g.attributes.position.array, V = [0, 0, 0, 0, 0, 0, 0, 0, 0];
  for (let i = 0; i < p.length; i += 9) {
    const L = [], back = d[i / 9] === 255, e = back ? -1.5e-3 : 2e-4;
    for (let c = 0; c < 3; c++) {                                   // kierunki trzech boków
      const a = i + c * 3, b = i + ((c + 1) % 3) * 3, x = p[b] - p[a], y = p[b + 1] - p[a + 1], z = p[b + 2] - p[a + 2], l = Math.hypot(x, y, z) || 1;
      L.push(x / l, y / l, z / l, l);
    }
    const s = 0.5 * L[3] * L[7] * Math.hypot(L[1] * L[6] - L[2] * L[5], L[2] * L[4] - L[0] * L[6], L[0] * L[5] - L[1] * L[4]);
    if (!back && (s < 0.02 || Math.min(L[3], L[7], L[11]) < 0.3)) continue;         // wąskie boki zostają schowane
    for (let c = 0; c < 3; c++) {
      const n = c * 4, q = ((c + 2) % 3) * 4, d = L[n] * L[q] + L[n + 1] * L[q + 1] + L[n + 2] * L[q + 2], k = e * Math.min(8, 1 / Math.sqrt(Math.max(1e-6, 1 - d * d)));
      for (let h = 0; h < 3; h++) V[c * 3 + h] = (L[q + h] - L[n + h]) * k;
    }
    for (let h = 0; h < 9; h++) p[i + h] += V[h];
  }
}

// podpina światło do wszystkich siatek, które je mają; wołane ponownie, gdy doczytają się modele
export function applyBake(root) {
  if (!info) return 0;
  root.updateMatrixWorld(true);
  let n = 0;
  const list = [];
  root.traverse((o) => { if (o.isMesh && !done.has(o)) list.push(o); });
  for (const o of list) {
    const e = info.get(keyOf(o));
    if (!e || Array.isArray(o.material)) continue;
    done.add(o); n++;
    if (e.m === 'lm') {
      const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry;
      g.setAttribute('aLM', new THREE.BufferAttribute(uv.subarray(e.o, e.o + e.n * 2), 2, true));
      shift(g, off.subarray(e.o / 6, e.o / 6 + e.n / 3));
      if (!o.material.transparent) grow(g, off.subarray(e.o / 6, e.o / 6 + e.n / 3));
      o.geometry = g;
    } else {
      const g = new THREE.BufferGeometry();
      for (const [k, a] of Object.entries(o.geometry.attributes)) g.setAttribute(k, a);
      g.setIndex(o.geometry.index); g.boundingSphere = o.geometry.boundingSphere;
      g.setAttribute('aL', new THREE.BufferAttribute(sets[state].subarray(e.o, e.o + e.n * 3), 3, true));
      o.geometry = g;
      vlMeshes.push([o, e]);
    }
    o.material = patch(o.material, e.m);
    out.add(o.material);
  }
  return n;
}
export const bakedMaterials = () => [...out];
export function bakeState(furnished) {
  state = furnished ? 'F' : 'B';
  if (maps[state]) U.tLM.value = maps[state];
  for (const [o, e] of vlMeshes) o.geometry.setAttribute('aL', new THREE.BufferAttribute(sets[state].subarray(e.o, e.o + e.n * 3), 3, true));
}
export const bakeGain = U.uLMGain;
