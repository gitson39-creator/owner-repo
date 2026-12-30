// The penthouse as listed: the 191.20 m² plan read off the agency's 1:200 drawing, in the shell state
// the photos show (cement screed, white plaster, light oak window frames, floor convectors), the loggias
// with their dark tiles and speckled walls, the yellow spiral stair, and the roof as the listing's renders show it.
// Metres. x runs along the long north façade (west → east), z runs north → south, y is up, the flat's floor is y = 0.
import * as THREE from 'three';
import { mergeGeometries, mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { GROUND } from './realtex.js';
import { buildInterior } from './interior.js';
import { buildRoofPlus } from './roofplus.js';
import { buildCityTrees } from './citytrees.js';
import { makePlants } from './plants.js';
import { pbrMaterial } from './pbr.js';

export const WT = 2.9;          // ceiling
export const RF = 3.2;          // roof terrace floor
export const STREET = -25.6;    // eight storeys of 3.2 m below
const DECK = RF + 0.02;
export const SPIRAL = { x: 21.8, z: 6.1, r: 0.85, steps: 15, rise: 0.2 };

let seed = 7;
// ?debug keeps every piece's bounds before baking, for the clash check (window.__pieces)
const PIECES = typeof location !== 'undefined' && new URLSearchParams(location.search).has('debug') ? (window.__pieces = Object.assign([], { tag: 'base' })) : null;
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

export function buildFlat(T) {
  const root = new THREE.Group(), soft = [];
  const colliders = [];
  const windows = [];           // openings that let daylight in: { x, y, z, w, h, nx, nz }

  // ───────── materials ─────────
  const inner = 0.14;           // interiors take less of the sky, the window lights do the rest
  const S = (p, env = 1) => new THREE.MeshStandardMaterial({ roughness: 0.85, envMapIntensity: env, ...p });
  const M = {
    screed: S({ ...T.screed, normalScale: new THREE.Vector2(0.35, 0.35) }, inner),
    plaster: S({ ...T.plaster, normalScale: new THREE.Vector2(0.15, 0.15) }, inner),
    speckle: S({ ...T.speckle, normalScale: new THREE.Vector2(0.4, 0.4), roughness: 0.8 }, 0.8),
    concrete: S({ color: '#b9b5ad', roughness: 0.9 }),
    tilesDark: S({ ...T.tilesDark, normalScale: new THREE.Vector2(0.4, 0.4) }, 0.45),
    tilesLight: S({ ...T.tilesLight, normalScale: new THREE.Vector2(0.4, 0.4) }, 0.9),
    gravel: S({ ...T.gravel, normalScale: new THREE.Vector2(0.8, 0.8) }),
    oak: S({ ...T.oak, normalScale: new THREE.Vector2(0.3, 0.3), roughness: 0.6 }, 0.6),
    sill: S({ color: '#f4f3ef', roughness: 0.5 }, 0.5),
    glass: new THREE.MeshPhysicalMaterial({ color: '#dfe9ec', roughness: 0.02, metalness: 0, transparent: true, opacity: 0.1, envMapIntensity: 0.7, depthWrite: false }),
    grille: S({ color: '#2f3031', roughness: 0.7, metalness: 0.2 }, 0.3),
    steel: S({ color: '#2a2b2c', roughness: 0.45, metalness: 0.7 }),
    alu: S({ color: '#ecebe7', roughness: 0.35, metalness: 0.4 }),
    yellow: S({ color: '#d99d12', roughness: 0.4, metalness: 0.2 }),
    door: S({ color: '#4a423b', roughness: 0.5 }, 0.5),
    duct: S({ color: '#1f2021', roughness: 0.6, metalness: 0.3 }, 0.5),
    acUnit: S({ color: '#e9e8e4', roughness: 0.5 }, 0.5),
    socket: S({ color: '#f7f7f5', roughness: 0.4 }, 0.5),
    teak: S({ ...T.teak, roughness: 0.6 }),
    teakDark: S({ ...T.teak, color: '#7a6a5c', roughness: 0.6 }),
    // photo materials (js/pbr.js), shared look with the staging inside: bouclé and linen in the pavilion and at the windows
    boucle: pbrMaterial('boucle', { size: 0.45, tint: '#E3DACB', roughness: 0.95, normalScale: 0.8, env: 1 }),
    linen: pbrMaterial('linen', { size: 0.35, tint: '#EFE9DE', roughness: 0.9, env: 1 }, { side: THREE.DoubleSide, transparent: true, opacity: 0.93 }),
    wicker: S({ ...T.wicker, normalScale: new THREE.Vector2(1.6, 1.6) }),
    jute: S({ ...T.jute }),
    planter: S({ color: '#8f8a82', roughness: 0.9 }),
    stonePot: S({ color: '#cfc8bb', roughness: 0.85 }),
    hedge: S({ ...T.foliage, color: '#3f5a2c', roughness: 0.9, normalScale: new THREE.Vector2(1.5, 1.5) }),
    olive: S({ ...T.foliage, color: '#66724a', roughness: 0.9, normalScale: new THREE.Vector2(1.5, 1.5) }),
    pine: S({ ...T.foliage, color: '#3a5130', roughness: 0.9, normalScale: new THREE.Vector2(1.5, 1.5) }),
    bark: S({ ...T.bark }),
    soil: S({ color: '#4a3b2e', roughness: 1 }),
    ourFacade: S({ map: T.ourFacade, roughness: 0.7, metalness: 0.05 }),
    frame: S({ color: '#34363a', roughness: 0.5, metalness: 0.5 }),
    soffit: S({ color: '#f2f0eb', roughness: 0.9 }, 0.5),
    blade: S({ color: '#f3f2ee', roughness: 0.4, metalness: 0.2 }),
    teakGrey: S({ ...T.teakWeathered, roughness: 0.8 }),
    walnut: pbrMaterial('walnut', { size: 1.0, tint: '#5A4032', roughness: 0.55, normalScale: 0.5, env: 1 }),
    planterBlack: S({ color: '#262626', roughness: 0.75 }),
    darkSlat: S({ ...T.teak, color: '#4a3f38', roughness: 0.7 }),
    wickerLight: S({ ...T.jute, color: '#e2ddd4', roughness: 0.95 }),
    rugGrey: S({ ...T.jute, color: '#9b9893', roughness: 1 }),
    stoneTop: pbrMaterial('travertine', { size: 1.6, tint: '#ECE9E3', roughness: 0.35, normalScale: 0.2, env: 1 }),     // pale quartzite
    bronze: S({ color: '#5b5249', roughness: 0.4, metalness: 0.7 }),
    grassBlades: S({ color: '#b7a77a', roughness: 0.9, side: THREE.DoubleSide }),
  };

  // ───────── helpers ─────────
  function worldUV(g) {
    const p = g.attributes.position, n = g.attributes.normal;
    const uv = new Float32Array(p.count * 2);
    for (let i = 0; i < p.count; i++) {
      const ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i)), az = Math.abs(n.getZ(i));
      let u, v;
      if (ax >= ay && ax >= az) { u = p.getZ(i); v = p.getY(i); }
      else if (ay >= az) { u = p.getX(i); v = -p.getZ(i); }
      else { u = p.getX(i); v = p.getY(i); }
      uv[i * 2] = u; uv[i * 2 + 1] = v;
    }
    g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  }
  function matName(mat) { return Array.isArray(mat) ? 'multi:' + (Object.keys(M).find((k) => M[k] === mat[0]) ?? '?') : Object.keys(M).find((k) => M[k] === mat) ?? (mat.name || mat.uuid.slice(0, 6)); }
  function add(g, mat, o = {}) {
    const { collide = true, shadow = true, uv = true } = o;
    if (uv) worldUV(g);
    const m = new THREE.Mesh(g, mat);
    if (PIECES) { g.computeBoundingBox(); PIECES.push({ box: g.boundingBox.clone(), mat: matName(mat), tag: PIECES.tag, geo: g }); }
    m.castShadow = shadow && mat !== M.glass;
    m.receiveShadow = true;
    root.add(m);
    if (collide) {
      g.computeBoundingBox();
      colliders.push({ min: g.boundingBox.min.clone(), max: g.boundingBox.max.clone(), glass: mat === M.glass });
    }
    return m;
  }
  const B = (x0, x1, y0, y1, z0, z1, mat, o) => {
    const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0);
    g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    return add(g, mat, o);
  };
  const R = (x0, x1, y0, y1, z0, z1, r, mat, o) => {
    const g = new RoundedBoxGeometry(x1 - x0, y1 - y0, z1 - z0, 3, r);
    g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    return add(g, mat, o);
  };
  const cyl = (x, z, y0, y1, r0, r1, mat, o = {}) => {
    const g = new THREE.CylinderGeometry(r1 ?? r0, r0, y1 - y0, o.seg ?? 24, 1, o.open ?? false);
    g.translate(x, (y0 + y1) / 2, z);
    return add(g, mat, o);
  };
  // plants: leaf-card trees, shrubs and hedges (js/plants.js); `later` collects work that finishes after
  // buildFlat returns (the scanned pot plants), run against the staged group once it exists
  const P = makePlants({ add, M });
  const later = [];
  // box faces: +x, -x, +y, -y, +z, -z — `out` puts the speckled façade on the outside face
  const FACE = { '+x': 0, '-x': 1, '+z': 4, '-z': 5 };
  const faces = (mat, out) => {
    const f = [mat, mat, mat, mat, mat, mat];
    if (out) for (const o of [].concat(out)) f[FACE[o]] = M.speckle;
    return f;
  };

  // A wall from a to b along `axis` ('x' or 'z'), c0..c1 thick, with openings {a, b, sill, head, kind}.
  // kind: win (oak frame + glass + convector), gdoor (glazed door), open (a hole), door (closed leaf)
  function wall(axis, a, b, c0, c1, ops = [], out = null, inSign = 1) {
    const box = (p0, p1, y0, y1) => axis === 'x'
      ? B(p0, p1, y0, y1, c0, c1, faces(M.plaster, out))
      : B(c0, c1, y0, y1, p0, p1, faces(M.plaster, out));
    let at = a;
    for (const o of [...ops].sort((p, q) => p.a - q.a)) {
      if (o.a > at) box(at, o.a, 0, WT);
      if (o.sill > 0) box(o.a, o.b, 0, o.sill);
      if (o.head < WT) box(o.a, o.b, o.head, WT);
      fill(axis, o, c0, c1, inSign);
      at = o.b;
    }
    if (at < b) box(at, b, 0, WT);
  }

  // what goes in an opening
  function fill(axis, o, c0, c1, inSign) {
    const cm = (c0 + c1) / 2, w = o.b - o.a, h = o.head - o.sill;
    const P = (p0, p1, y0, y1, d0, d1, mat, opt) => (axis === 'x' ? B(p0, p1, y0, y1, d0, d1, mat, opt) : B(d0, d1, y0, y1, p0, p1, mat, opt));
    if (o.kind === 'open') return;
    if (o.kind === 'door') { P(o.a, o.b, 0, o.head, cm - 0.03, cm + 0.03, M.door); return; }
    const f = 0.075, d0 = cm - 0.045, d1 = cm + 0.045;
    P(o.a, o.b, o.head - f, o.head, d0, d1, M.oak, { collide: false });
    if (o.kind !== 'gdoor') P(o.a, o.b, o.sill, o.sill + f, d0, d1, M.oak, { collide: false });
    else P(o.a, o.b, 0, 0.02, d0, d1, M.oak, { collide: false });              // a flush threshold
    P(o.a, o.a + f, o.sill, o.head, d0, d1, M.oak, { collide: false });
    P(o.b - f, o.b, o.sill, o.head, d0, d1, M.oak, { collide: false });
    const inC = inSign > 0 ? c1 : c0;
    if (o.kind === 'gdoor') {
      // balcony door standing open: one leaf (two on wide doors) swung in against the reveal, the way clear
      const leaves = w > 1.4 ? [[o.a, 1], [o.b, -1]] : [[o.a, 1]];
      const lw = w / leaves.length - 0.04;
      for (const [hinge, dir] of leaves) {
        const p0 = dir > 0 ? hinge + f : hinge - f - 0.05, p1 = p0 + 0.05;
        const e0 = inC + inSign * 0.02, e1 = inC + inSign * (0.02 + lw);
        const [z0, z1] = [Math.min(e0, e1), Math.max(e0, e1)];
        const k = 0.06;
        P(p0, p1, 0.02, o.head - f, z0, z1, M.glass);
        P(p0 - 0.005, p1 + 0.005, 0.02, 0.02 + k, z0, z1, M.oak, { collide: false });
        P(p0 - 0.005, p1 + 0.005, o.head - f - k, o.head - f, z0, z1, M.oak, { collide: false });
        P(p0 - 0.005, p1 + 0.005, 0.02, o.head - f, inSign > 0 ? z1 - k : z0, inSign > 0 ? z1 : z0 + k, M.oak, { collide: false });
      }
    } else {
      const panes = Math.max(1, Math.round(w / 1.35));
      for (let i = 1; i < panes; i++) { const p = o.a + (w * i) / panes; P(p - f / 2, p + f / 2, o.sill, o.head, d0, d1, M.oak, { collide: false }); }
      P(o.a, o.b, o.sill, o.head, cm - 0.008, cm + 0.008, M.glass);
    }
    if (o.sill > 0.05) P(o.a - 0.02, o.b + 0.02, o.sill - 0.025, o.sill, Math.min(inC, inC + inSign * 0.06), Math.max(inC, inC + inSign * 0.06), M.sill, { collide: false });
    if (o.kind === 'win' && o.sill < 0.5) {
      // the floor convector in front of the glass: a dark grille flush with the screed
      const g0 = inC + inSign * 0.08, g1 = inC + inSign * 0.34;
      P(o.a + 0.05, o.b - 0.05, 0.0, 0.004, Math.min(g0, g1), Math.max(g0, g1), M.grille, { collide: false, shadow: false });
    }
    const cx = axis === 'x' ? (o.a + o.b) / 2 : cm, cz = axis === 'x' ? cm : (o.a + o.b) / 2;
    windows.push({ x: cx, z: cz, y: (o.sill + o.head) / 2, w, h, nx: axis === 'z' ? inSign : 0, nz: axis === 'x' ? inSign : 0 });
  }

  const glassRail = (x0, x1, z0, z1, y = 0) => {
    B(x0, x1, y, y + 1.08, z0, z1, M.glass);
    const cap = 0.025;
    B(x0 - (x1 - x0 < 0.1 ? cap : 0), x1 + (x1 - x0 < 0.1 ? cap : 0), y + 1.08, y + 1.12, z0 - (z1 - z0 < 0.1 ? cap : 0), z1 + (z1 - z0 < 0.1 ? cap : 0), M.steel, { collide: false });
  };

  // ───────── floor, ceiling, building ─────────
  const slab = (x0, x1, y0, y1, z0, z1, top, bottom) => B(x0, x1, y0, y1, z0, z1, [M.speckle, M.speckle, top, bottom, M.speckle, M.speckle]);
  slab(-0.2, 22.9, -0.3, 0, -0.15, 9.3, M.screed, M.speckle);
  slab(-0.2, 8.9, -0.3, 0, 9.3, 16.65, M.screed, M.speckle);
  // roof slab, with the hole the spiral stair comes up through
  slab(-0.2, 20.9, WT, RF, -0.15, 9.3, M.concrete, M.plaster);
  slab(20.9, 22.9, WT, RF, -0.15, 5.2, M.concrete, M.plaster);
  slab(20.9, 22.9, WT, RF, 7.0, 9.3, M.concrete, M.plaster);
  slab(22.75, 22.9, WT, RF, 5.2, 7.0, M.concrete, M.plaster);
  slab(-0.2, 8.9, WT, RF, 9.3, 16.65, M.concrete, M.plaster);
  // the building below and the neighbour's penthouse on the south-east
  const below = [M.ourFacade, M.ourFacade, M.gravel, M.gravel, M.ourFacade, M.ourFacade];
  B(-0.2, 22.9, STREET, -0.3, -0.15, 9.3, below, { collide: false });
  B(-0.2, 26, STREET, -0.3, 9.3, 18, below, { collide: false });
  B(8.9, 26, -0.3, RF + 0.2, 9.3, 18, M.ourFacade);
  B(8.9, 26, RF + 0.2, RF + 0.3, 9.3, 18, M.gravel, { collide: false });

  // loggia floors
  B(-0.2, 3.8, 0, 0.015, -0.15, 2.55, M.tilesDark, { collide: false });
  B(8.6, 12.45, 0, 0.015, -0.15, 2.15, M.tilesDark, { collide: false });
  B(20.85, 22.9, 0, 0.015, -0.15, 9.0, M.tilesDark, { collide: false });
  B(-0.2, 8.6, 0, 0.015, 15.2, 16.65, M.tilesDark, { collide: false });
  glassRail(-0.2, 3.8, -0.14, -0.12);
  glassRail(-0.19, -0.17, -0.15, 2.55);
  glassRail(8.6, 12.45, -0.14, -0.12);
  glassRail(22.86, 22.88, -0.15, 9.0);
  glassRail(20.85, 22.9, -0.14, -0.12);
  glassRail(-0.2, 8.6, 16.62, 16.64);
  glassRail(-0.19, -0.17, 15.2, 16.65);

  // ───────── walls, per the plan ─────────
  const W = (ax, a, b, c0, c1, ops, out, inSign) => wall(ax, a, b, c0, c1, ops, out, inSign);
  const win = (a, b, sill = 0.3, head = 2.6) => ({ a, b, sill, head, kind: 'win' });
  const gdoor = (a, b) => ({ a, b, sill: 0, head: 2.6, kind: 'gdoor' });
  const open = (a, b, head = 2.1) => ({ a, b, sill: 0, head, kind: 'open' });

  W('x', 3.8, 8.6, -0.15, 0.2, [win(4.5, 7.9)], '-z', 1);                          // kitchen, north
  W('z', -0.15, 2.35, 8.2, 8.6, [], '+x');                                          // loggia 13, west side
  W('z', 2.35, 6.35, 8.2, 8.6, []);                                                 // kitchen | salon
  W('z', -0.15, 2.35, 12.45, 12.65, [], '-x');                                      // loggia 13, east side
  W('x', 8.6, 12.45, 2.15, 2.35, [gdoor(9.4, 11.6)], '-z', 1);                      // salon → loggia 13
  W('x', 12.45, 20.85, -0.15, 0.2, [win(12.95, 16.35), win(16.75, 20.5)], '-z', 1); // salon, north, to the corner
  W('z', 0.2, 9.3, 20.5, 20.85, [win(0.2, 2.95), gdoor(3.3, 4.3), win(4.55, 5.25), win(7.9, 8.6, 1.5, 2.3)], '+x', -1);
  W('x', 20.85, 22.9, 9.0, 9.3, [], ['-z', '+z']);                                 // loggia 12, south end
  W('x', 13.25, 20.85, 9.0, 9.3, [{ a: 13.7, b: 14.7, sill: 0, head: 2.1, kind: 'door' }]); // entrance
  W('x', 8.6, 13.45, 8.1, 8.5, []);                                                 // salon, south
  W('z', 8.5, 9.3, 13.25, 13.45, []);
  B(17.0, 17.6, 0, WT, 7.35, 9.0, M.plaster);                                       // shaft
  W('x', 17.5, 20.5, 5.4, 5.5, []);                                                 // wardrobe 10
  W('z', 5.5, 7.35, 17.5, 17.6, [open(6.35, 7.2)]);
  W('x', 17.6, 20.5, 7.35, 7.45, [open(19.3, 20.1)]);                               // bathroom 11
  W('z', 7.45, 9.0, 18.25, 18.35, []);
  W('z', 2.55, 15.2, -0.2, 0.15, [win(3.4, 6.1), win(10.2, 14.85)], '-x', 1);      // west façade
  W('x', -0.2, 3.8, 2.55, 2.85, [gdoor(0.6, 1.6), win(1.8, 3.4)], '-z', 1);         // bedroom 4 → loggia 14
  W('z', -0.15, 2.55, 3.8, 4.07, [gdoor(0.5, 1.4)], '-x', 1);                       // kitchen → loggia 14
  W('z', 2.55, 6.9, 3.8, 4.07, []);
  W('x', 0.15, 3.8, 6.75, 6.9, [open(2.7, 3.5)]);                                   // bedroom 4 door
  B(6.5, 8.2, 0, WT, 6.35, 6.95, M.plaster);                                        // shaft between kitchen and corridor
  W('z', 6.9, 8.95, 2.25, 2.35, [open(7.5, 8.3)]);                                  // laundry
  W('x', 0.15, 8.6, 8.95, 9.1, [open(2.55, 3.45), open(4.3, 5.2)]);                 // corridor, south
  B(8.2, 8.6, 0, WT, 8.1, 8.95, M.plaster);
  W('z', 9.1, 14.85, 3.65, 3.75, [open(12.7, 13.6)]);                               // bedroom 5 | bath, wardrobe
  W('x', 3.75, 8.35, 11.95, 12.1, []);
  W('z', 8.95, 15.2, 8.35, 8.6, []);
  W('x', -0.2, 8.6, 14.85, 15.2, [gdoor(0.55, 1.5), win(1.65, 3.45), gdoor(4.1, 5.0), win(6.2, 7.7)], '+z', -1);
  W('z', 15.2, 16.65, 8.6, 8.9, [], ['-x', '+x']);
  // the inner wall faces of the façade at the corners, outside the glass, are speckled too
  B(20.85, 22.9, WT - 0.25, WT, 8.85, 9.0, M.speckle, { collide: false });

  // services the photos show: a wall panel, sockets (the AC cassette and ducts go with the empty view, below)
  B(16.985, 17.0, 1.35, 1.55, 7.6, 7.74, M.socket, { collide: false });          // intercom panel on the shaft by the door
  for (const [x, z, nx] of [[0.151, 4.0, 1], [8.199, 4.0, -1], [13.0, 8.099, 0], [20.499, 6.8, -1], [3.649, 11.2, -1]]) {
    if (nx) B(x, x + 0.012 * nx, 0.28, 0.36, z - 0.04, z + 0.04, M.socket, { collide: false });
    else B(x - 0.04, x + 0.04, 0.28, 0.36, z, z + 0.012, M.socket, { collide: false });
  }

  // a yellow slatted screen at the open corner of loggia 12, as in the photo
  slats(22.55, 22.85, 0.0, WT, -0.12, 0.6, 'z', 0.06, 0.04, M.yellow);

  // ───────── the spiral stair to the roof ─────────
  {
    const { x: cx, z: cz, r, steps, rise } = SPIRAL;
    const ang = (k) => (-90 + k * 22.5) * (Math.PI / 180);
    const treads = [];
    for (let k = 0; k < steps; k++) {
      const a0 = ang(k) - 0.21, a1 = ang(k) + 0.21, top = (k + 1) * rise;
      const pts = [];
      for (let i = 0; i <= 8; i++) { const a = a0 + ((a1 - a0) * i) / 8; pts.push(new THREE.Vector2(0.08 * Math.cos(a), -0.08 * Math.sin(a))); }
      for (let i = 8; i >= 0; i--) { const a = a0 + ((a1 - a0) * i) / 8; pts.push(new THREE.Vector2(r * Math.cos(a), -r * Math.sin(a))); }
      if (THREE.ShapeUtils.isClockWise(pts)) pts.reverse();
      const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts), { depth: 0.04, bevelEnabled: false });
      g.rotateX(-Math.PI / 2);
      g.translate(cx, top - 0.04, cz);
      treads.push(g);
      // collision: three small boxes along the tread's centre line
      for (const rr of [0.28, 0.52, 0.76]) {
        const px = cx + rr * Math.cos(ang(k)), pz = cz + rr * Math.sin(ang(k)), s = 0.14;
        colliders.push({ min: new THREE.Vector3(px - s, top - 0.04, pz - s), max: new THREE.Vector3(px + s, top, pz + s), glass: false, stair: true });
      }
      if (k >= 2 && k <= 12) {
        const px = cx + 0.93 * Math.cos(ang(k)), pz = cz + 0.93 * Math.sin(ang(k));
        colliders.push({ min: new THREE.Vector3(px - 0.08, top + 0.05, pz - 0.08), max: new THREE.Vector3(px + 0.08, top + 1.0, pz + 0.08), glass: false });
      }
      const bx = cx + (r - 0.03) * Math.cos(ang(k) + 0.15), bz = cz + (r - 0.03) * Math.sin(ang(k) + 0.15);
      if (k >= 1) { const bg = new THREE.CylinderGeometry(0.012, 0.012, 0.95, 6); bg.translate(bx, top + 0.475, bz); treads.push(bg); }
    }
    add(mergeGeometries(treads.map((g) => g.toNonIndexed())), M.yellow, { collide: false, uv: false });
    cyl(cx, cz, 0, RF + 1.0, 0.065, 0.065, M.yellow, { collide: true });
    const helix = [];
    for (let i = 0; i <= 60; i++) {
      const k = 1 + (i / 60) * (steps - 1), a = ang(k) + 0.15;
      helix.push(new THREE.Vector3(cx + (r - 0.03) * Math.cos(a), (k + 1) * rise + 0.95, cz + (r - 0.03) * Math.sin(a)));
    }
    add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(helix), 120, 0.024, 8), M.yellow, { collide: false, uv: false });
    // glass round the hole on the roof, open to the north where you step off
    glassRail(20.9, 20.92, 5.2, 7.0, DECK);
    glassRail(20.9, 22.75, 6.98, 7.0, DECK);
    glassRail(21.6, 22.75, 5.2, 5.22, DECK);                             // the east half of the north side: only the top of the stair is open
    // an unseen divider where the last step meets the first, so nobody walks off the top landing onto the bottom treads
    colliders.push({ min: new THREE.Vector3(21.58, 1.8, 5.15), max: new THREE.Vector3(21.62, RF + 1.2, 6.04), glass: false });
  }

  // ───────── the roof, as in the listing's renders ─────────
  // pale stone deck on the accessible part, gravel on the rest
  B(4.8, 20.9, RF, DECK, -0.15, 9.0, M.tilesLight, { collide: false });
  B(20.9, 22.9, RF, DECK, -0.15, 5.2, M.tilesLight, { collide: false });
  B(20.9, 22.9, RF, DECK, 7.0, 9.0, M.tilesLight, { collide: false });
  B(-0.2, 4.8, RF, RF + 0.01, -0.15, 9.3, M.gravel, { collide: false });
  B(-0.2, 8.9, RF, RF + 0.01, 9.3, 16.65, M.gravel, { collide: false });
  // edges: a low speckled upstand with glass on top toward the view, hedges toward the rest of the roof
  B(4.8, 22.9, RF, RF + 0.2, -0.3, -0.15, M.speckle);
  glassRail(4.8, 22.9, -0.24, -0.22, RF + 0.2);
  B(22.9, 23.05, RF, RF + 0.2, -0.3, 9.3, M.speckle);
  glassRail(22.96, 22.98, -0.3, 9.3, RF + 0.2);
  B(-0.35, -0.2, RF, RF + 0.45, -0.3, 16.8, M.speckle);
  B(-0.35, 8.9, RF, RF + 0.45, 16.65, 16.8, M.speckle);
  const hedge = (x0, x1, z0, z1) => {
    B(x0, x1, RF, RF + 0.55, z0, z1, M.planter);
    R(x0 + 0.03, x1 - 0.03, RF + 0.5, RF + 1.35, z0 + 0.03, z1 - 0.03, 0.12, M.hedge, { collide: false });
    P.hedge(x0 + 0.03, x1 - 0.03, RF + 0.58, RF + 1.35, z0 + 0.03, z1 - 0.03);      // a leafy shell over the box
  };
  hedge(4.8, 5.55, -0.1, 5.3);                                          // a gap at z 5.3–6.5: the way to the spa, fire and loungers
  hedge(4.8, 5.55, 6.5, 9.0);
  hedge(5.3, 22.9, 9.0, 9.3);

  // ───────── the roof, piece by piece from the listing's renders ─────────
  // a glass pavilion (the winter garden) on the west, the white louvred pergola with the dining table
  // against its east side, and the lounge with umbrella pines, wicker and a dark slatted wall to the south.
  const PX0 = 5.6, PX1 = 12.8, PZ0 = 0.8, PZ1 = 5.2;                    // pavilion
  const GX1 = 18.6;                                                       // pergola runs PX1 → GX1 over the same depth

  // hedges in black planters behind the glass edges, as in both renders
  const planterHedge = (x0, x1, z0, z1, h = 1.25) => {
    B(x0, x1, RF, DECK + 0.5, z0, z1, M.planterBlack);
    R(x0 + 0.04, x1 - 0.04, DECK + 0.45, DECK + h, z0 + 0.04, z1 - 0.04, 0.14, M.hedge, { collide: false });
    P.hedge(x0 + 0.04, x1 - 0.04, DECK + 0.53, DECK + h, z0 + 0.04, z1 - 0.04);
  };
  planterHedge(PX1, 20.7, -0.12, 0.42);
  planterHedge(5.55, PX1, -0.12, 0.68);
  planterHedge(22.3, 22.85, 0.4, 4.9);

  // the pavilion
  {
    const top = DECK + 2.9;
    B(PX0 - 0.12, PX1 + 0.05, top, top + 0.24, PZ0 - 0.12, PZ1 + 0.12, [M.frame, M.frame, M.gravel, M.soffit, M.frame, M.frame]);
    for (const [x, z] of [[PX0, PZ0], [PX0, PZ1], [PX1, PZ0], [PX1, PZ1], [(PX0 + PX1) / 2, PZ0], [(PX0 + PX1) / 2, PZ1], [PX0, (PZ0 + PZ1) / 2]])
      B(x - 0.06, x + 0.06, DECK, top, z - 0.06, z + 0.06, M.frame);
    B(PX0, PX1, DECK, top, PZ0 - 0.01, PZ0 + 0.01, M.glass);
    B(PX0, PX1, DECK, top, PZ1 - 0.01, PZ1 + 0.01, M.glass);
    B(PX0 - 0.01, PX0 + 0.01, DECK, top, PZ0, PZ1, M.glass);
    // east side: the opening to the pergola, a timber louvre screen either side in a dark frame
    for (const [z0, z1] of [[PZ0 + 0.06, 2.0], [3.95, PZ1 - 0.06]]) louvreScreen(PX1 - 0.06, PX1 + 0.06, DECK, top, z0, z1);
    B(PX1 - 0.07, PX1 + 0.07, top - 0.22, top, 2.0, 3.95, M.frame, { collide: false });
    // inside: louvres on the west glass, linen at the corners, two low bouclé sofas, olive trees, rattan lamps
    louvreScreen(PX0 + 0.08, PX0 + 0.16, DECK, top - 0.02, PZ0 + 0.2, 3.0);
    curtain(PX0 + 0.25, PX0 + 1.8, DECK + 0.02, top - 0.04, PZ1 - 0.16, 'x');
    curtain(PX1 - 2.2, PX1 - 0.35, DECK + 0.02, top - 0.04, PZ0 + 0.16, 'x');
    B(6.7, 10.9, DECK, DECK + 0.012, 1.75, 4.4, M.jute, { collide: false });
    sofaL(6.5, 1.36, 3.6, 1.9);                                           // L along the north glass, return on the west
    sofaStraight(7.3, 4.6, 3.2, 1);                                       // back to the south glass, facing north
    B(8.2, 9.5, DECK, DECK + 0.3, 2.65, 3.45, M.walnut);
    B(8.15, 9.55, DECK + 0.3, DECK + 0.34, 2.6, 3.5, M.walnut, { collide: false });
    cyl(10.15, 3.05, DECK, DECK + 0.42, 0.28, 0.28, M.walnut);
    olive(11.6, 1.95, 0.95);                                             // crowns kept inside the glass and under the roof
    olive(11.7, 4.15, 0.85);
    floorLamp(6.15, 4.65, 1.05); floorLamp(10.9, 1.25, 0.95);
  }

  // the pergola: dark frame, white aluminium blades running the length of the table
  {
    const h = DECK + 2.75;
    for (const x of [(PX1 + GX1) / 2, GX1]) for (const z of [PZ0, PZ1]) B(x - 0.07, x + 0.07, DECK, h, z - 0.07, z + 0.07, M.frame);
    for (const z of [PZ0, PZ1]) B(PX1, GX1 + 0.07, h - 0.24, h, z - 0.07, z + 0.07, M.frame, { collide: false });
    B(GX1 - 0.07, GX1 + 0.07, h - 0.24, h, PZ0, PZ1, M.frame, { collide: false });
    const blades = [];
    for (let z = PZ0 + 0.16; z < PZ1 - 0.08; z += 0.27) {
      const g = new THREE.BoxGeometry(GX1 - PX1 - 0.1, 0.022, 0.12);
      g.rotateX(0.35);
      g.translate((PX1 + GX1) / 2, h - 0.12, z);
      blades.push(g);
    }
    add(mergeGeometries(blades), M.blade, { collide: false });
    // the long weathered teak table, eight chairs with white cushions
    const t0 = 13.9, t1 = 17.2, tz = 3.0;
    B(t0, t1, DECK + 0.7, DECK + 0.78, tz - 0.55, tz + 0.55, M.teakGrey, { collide: false });
    for (const x of [t0 + 0.12, t1 - 0.22]) B(x, x + 0.1, DECK, DECK + 0.7, tz - 0.45, tz + 0.45, M.teakGrey, { collide: false });
    B(t0 + 0.2, t1 - 0.2, DECK + 0.2, DECK + 0.26, tz - 0.05, tz + 0.05, M.teakGrey, { collide: false });
    colliders.push({ min: new THREE.Vector3(t0, DECK, tz - 0.55), max: new THREE.Vector3(t1, DECK + 0.78, tz + 0.55), glass: false });
    for (const x of [14.45, 15.55, 16.65]) { chair(x, tz - 0.95, 0, 1); chair(x, tz + 0.95, 0, -1); }
    chair(t1 + 0.6, tz, -1, 0); chair(t0 - 0.6, tz, 1, 0);
    // left of the table (south): a glass console with a woven lamp; right (north): linen and a tall woven vase
    sideboard(14.0, 15.6, PZ1 - 0.36, PZ1 - 0.1);
    tableLamp(15.2, PZ1 - 0.23, DECK + 0.92);
    curtain(14.6, 16.2, DECK + 0.02, h - 0.25, PZ0 + 0.12, 'x');
    vase(18.2, PZ0 + 0.5, 0.4, 1.35);
  }

  // the lounge: a dark slatted wall on the west, umbrella pines and grasses in black planters,
  // a grey woven rug, a high-backed wicker sofa, two wicker cocoon chairs, woven drum tables, lanterns
  {
    louvreScreen(12.78, 12.98, DECK, DECK + 2.0, 6.0, 8.65, M.darkSlat, 0.06, 0.035);   // low enough to pass under the pine   // stops short of the pavilion: the path west
    B(14.4, 19.2, DECK, DECK + 0.012, 5.6, 8.2, M.rugGrey, { collide: false });
    pine(13.75, 7.3, 0.95);                                               // crown clear of the pavilion glass and the pergola beam
    pine(20.3, 5.95, 0.7);                                                // clear of the pergola post
    B(13.05, 14.0, RF, DECK + 0.55, 8.0, 8.9, M.planterBlack);
    grasses(13.52, 8.45, 0.45, 0.7, 12);
    wickerSofa(14.85, 5.95, 7.55);
    cocoon(18.35, 6.05, -1);
    cocoon(18.45, 7.45, -1);
    drum(16.4, 6.85, 0.5, 0.42);
    drum(17.25, 5.95, 0.36, 0.4);
    drum(17.35, 7.55, 0.34, 0.42);
    vase(14.35, 8.55, 0.3, 1.0);
    vase(14.85, 8.75, 0.24, 0.7);
  }

  // the green strip west of the lounge
  for (const [x, z, s] of [[7.6, 6.7, 0.8], [10.9, 6.9, 0.7]]) olive(x, z, s);
  B(5.5, 12.6, RF, DECK + 0.5, 8.4, 8.95, M.planterBlack);
  for (let x = 5.9; x < 12.4; x += 0.9) grasses(x, 8.67, 0.32, 0.65, 10);

  // ───────── roof furniture pieces ─────────
  // vertical slats side by side (the yellow screen on the loggia)
  function slats(x0, x1, y0, y1, z0, z1, along, w, gap, mat) {
    const parts = [];
    const len = along === 'z' ? z1 - z0 : x1 - x0;
    for (let p = 0; p < len - w * 0.5; p += w + gap) {
      const g = along === 'z' ? new THREE.BoxGeometry(x1 - x0, y1 - y0, w) : new THREE.BoxGeometry(w, y1 - y0, z1 - z0);
      if (along === 'z') g.translate((x0 + x1) / 2, (y0 + y1) / 2, z0 + p + w / 2);
      else g.translate(x0 + p + w / 2, (y0 + y1) / 2, (z0 + z1) / 2);
      parts.push(g);
    }
    add(mergeGeometries(parts), mat, { collide: false });
    colliders.push({ min: new THREE.Vector3(x0, y0, z0), max: new THREE.Vector3(x1, y1, z1), glass: false });
  }
  // a screen of horizontal slats between two dark posts (the timber louvres beside the pavilion opening)
  function louvreScreen(x0, x1, y0, y1, z0, z1, mat = M.teak, slat = 0.085, gap = 0.05) {
    const parts = [];
    const fr = 0.05;
    for (let y = y0 + 0.12; y < y1 - 0.12; y += slat + gap) {
      const g = new THREE.BoxGeometry(x1 - x0 - 0.02, slat, z1 - z0 - fr * 2);
      g.translate((x0 + x1) / 2, y + slat / 2, (z0 + z1) / 2);
      parts.push(g);
    }
    add(mergeGeometries(parts), mat, { collide: false });
    for (const z of [z0, z1 - fr]) B(x0, x1, y0, y1, z, z + fr, M.frame, { collide: false });
    colliders.push({ min: new THREE.Vector3(x0, y0, z0), max: new THREE.Vector3(x1, y1, z1), glass: false });
  }
  function curtain(x0, x1, y0, y1, z, along, z1 = null) {
    const width = along === 'x' ? x1 - x0 : z1 - z;
    const g = new THREE.PlaneGeometry(width, y1 - y0, Math.ceil(width * 30), 1);
    const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin(p.getX(i) * 16) * 0.05);
    g.computeVertexNormals();
    const m = new THREE.Mesh(g, M.linen);
    if (along === 'x') m.position.set((x0 + x1) / 2, (y0 + y1) / 2, z);
    else { m.rotation.y = Math.PI / 2; m.position.set(x0, (y0 + y1) / 2, (z + z1) / 2); }
    m.castShadow = true; m.receiveShadow = true;
    root.add(m);
  }
  // low modular bouclé sofas: deep seat, soft back on the `back` side (-1 north, +1 south)
  function sofaStraight(x, z, len, back) {
    const zb = z + back * 0.32;
    R(x, x + len, DECK, DECK + 0.32, z - 0.48, z + 0.48, 0.07, M.boucle);
    R(x, x + len, DECK + 0.28, DECK + 0.72, zb - 0.16, zb + 0.16, 0.12, M.boucle, { collide: false });
    const c0 = Math.min(z - back * 0.45, zb - back * 0.16), c1 = Math.max(z - back * 0.45, zb - back * 0.16);
    for (let i = 0; i < 3; i++) R(x + 0.03 + (i * len) / 3, x - 0.03 + ((i + 1) * len) / 3, DECK + 0.3, DECK + 0.46, c0, c1, 0.08, M.boucle, { collide: false });
  }
  function sofaL(x, z, len, ret) {
    sofaStraight(x, z, len, -1);
    R(x - 0.05, x + 0.9, DECK, DECK + 0.32, z + 0.48, z + 0.48 + ret - 0.9, 0.07, M.boucle);
    R(x - 0.05, x + 0.27, DECK + 0.28, DECK + 0.72, z + 0.48, z + 0.48 + ret - 0.9, 0.12, M.boucle, { collide: false });
    R(x + 0.25, x + 0.87, DECK + 0.3, DECK + 0.46, z + 0.5, z + 0.46 + ret - 0.9, 0.08, M.boucle, { collide: false });
  }
  // a teak dining chair with arms and white seat and back cushions; (fx, fz) is the way it faces
  function chair(x, z, fx, fz) {
    const w = 0.28;
    for (const [dx, dz] of [[-w, -w], [w, -w], [-w, w], [w, w]]) B(x + dx - 0.025, x + dx + 0.025, DECK, DECK + 0.42, z + dz - 0.025, z + dz + 0.025, M.teakGrey, { collide: false });
    B(x - w, x + w, DECK + 0.36, DECK + 0.41, z - w, z + w, M.teakGrey, { collide: false });
    R(x - w + 0.03, x + w - 0.03, DECK + 0.41, DECK + 0.52, z - w + 0.03, z + w - 0.03, 0.04, M.boucle);
    if (fx) {
      const bx = x - fx * (w - 0.02);
      for (const dz of [-w, w]) B(bx - 0.025, bx + 0.025, DECK + 0.4, DECK + 0.95, z + dz - 0.025, z + dz + 0.025, M.teakGrey, { collide: false });
      R(bx - 0.06 + fx * 0.04, bx + 0.06 + fx * 0.04, DECK + 0.5, DECK + 0.92, z - w + 0.04, z + w - 0.04, 0.04, M.boucle, { collide: false });
      for (const dz of [-w, w]) B(x - w, x + w, DECK + 0.62, DECK + 0.66, z + dz - 0.03, z + dz + 0.03, M.teakGrey, { collide: false });
    } else {
      const bz = z - fz * (w - 0.02);
      for (const dx of [-w, w]) B(x + dx - 0.025, x + dx + 0.025, DECK + 0.4, DECK + 0.95, bz - 0.025, bz + 0.025, M.teakGrey, { collide: false });
      R(x - w + 0.04, x + w - 0.04, DECK + 0.5, DECK + 0.92, bz - 0.06 + fz * 0.04, bz + 0.06 + fz * 0.04, 0.04, M.boucle, { collide: false });
      for (const dx of [-w, w]) B(x + dx - 0.03, x + dx + 0.03, DECK + 0.62, DECK + 0.66, z - w, z + w, M.teakGrey, { collide: false });
    }
  }
  function sideboard(x0, x1, z0, z1) {
    for (const [x, z] of [[x0, z0], [x1, z0], [x0, z1], [x1, z1]]) B(x - 0.015, x + 0.015, DECK, DECK + 0.9, z - 0.015, z + 0.015, M.bronze, { collide: false });
    B(x0, x1, DECK + 0.88, DECK + 0.9, z0, z1, M.bronze, { collide: false });
    B(x0, x1, DECK + 0.3, DECK + 0.32, z0, z1, M.glass, { collide: false });
    colliders.push({ min: new THREE.Vector3(x0, DECK, z0), max: new THREE.Vector3(x1, DECK + 0.9, z1), glass: false });
  }
  // woven pieces: lathe-turned shapes
  function lathe(x, y, z, profile, mat, collide = true) {
    const g = new THREE.LatheGeometry(profile.map(([a, b]) => new THREE.Vector2(a, b)), 32);
    g.translate(x, y, z);
    return add(g, mat, { collide });
  }
  // na dachu te same bryły jeszcze raz, z gładkim profilem (walk.js podmienia je po podpięciu światła)
  function softLathe(x, y, z, pr) {
    const c = new THREE.SplineCurve(pr.slice(1, -1).map(([a, b]) => new THREE.Vector2(a, b))).getPoints(36);
    const g = new THREE.LatheGeometry([new THREE.Vector2(0, pr[0][1]), ...c, new THREE.Vector2(0, pr[pr.length - 1][1])], 72).toNonIndexed();
    g.translate(x, y, z); worldUV(g); soft.push(g);
  }
  function vase(x, z, r, h, mat = M.wickerLight) {
    softLathe(x, DECK, z, [[0, 0], [r * 0.55, 0], [r * 0.9, h * 0.18], [r, h * 0.45], [r * 0.85, h * 0.78], [r * 0.5, h * 0.97], [r * 0.45, h], [0, h]]);
    lathe(x, DECK, z, [[0, 0], [r * 0.55, 0], [r * 0.9, h * 0.18], [r, h * 0.45], [r * 0.85, h * 0.78], [r * 0.5, h * 0.97], [r * 0.45, h], [0, h]], mat);
  }
  function tableLamp(x, z, y) {
    softLathe(x, y, z, [[0, 0], [0.09, 0], [0.13, 0.12], [0.14, 0.26], [0.1, 0.4], [0.05, 0.44], [0, 0.44]]);
    lathe(x, y, z, [[0, 0], [0.09, 0], [0.13, 0.12], [0.14, 0.26], [0.1, 0.4], [0.05, 0.44], [0, 0.44]], M.wickerLight, false);
  }
  function floorLamp(x, z, h) {
    softLathe(x, DECK, z, [[0, 0], [0.16, 0], [0.22, h * 0.25], [0.23, h * 0.55], [0.17, h * 0.85], [0.08, h], [0, h]]);
    lathe(x, DECK, z, [[0, 0], [0.16, 0], [0.22, h * 0.25], [0.23, h * 0.55], [0.17, h * 0.85], [0.08, h], [0, h]], M.wickerLight);
  }
  function drum(x, z, r, h) {
    lathe(x, DECK, z, [[0, 0], [r * 0.82, 0], [r * 0.98, h * 0.3], [r, h * 0.62], [r * 0.95, h - 0.03], [0, h - 0.03]], M.wicker);
    cyl(x, z, DECK + h - 0.04, DECK + h, r * 0.95, r * 0.95, M.stoneTop, { collide: false, seg: 32 });
  }
  // high, square-backed wicker armchair facing along x (dir) with white cushions
  function cocoon(x, z, dir) {
    const d = 0.42;
    R(x - d, x + d, DECK, DECK + 0.38, z - d, z + d, 0.08, M.wicker);
    const bx = x - dir * (d - 0.09);
    R(bx - 0.1, bx + 0.1, DECK + 0.2, DECK + 1.45, z - d - 0.02, z + d + 0.02, 0.09, M.wicker, { collide: false });
    for (const s of [-1, 1]) R(x - d, x + d, DECK + 0.2, DECK + 1.15, z + s * d - 0.09, z + s * d + 0.09, 0.08, M.wicker, { collide: false });
    R(x - d + 0.05, x + d - 0.05, DECK + 0.37, DECK + 0.5, z - d + 0.1, z + d - 0.1, 0.05, M.boucle, { collide: false });
    const px = bx + dir * 0.2;
    for (const s of [-0.18, 0.18]) R(px - 0.08, px + 0.08, DECK + 0.5, DECK + 0.88, z + s - 0.17, z + s + 0.17, 0.07, M.boucle, { collide: false });
  }
  // a two-seat wicker sofa with a high back on the west side, facing east
  function wickerSofa(x, z0, z1) {
    const d = 0.85;
    R(x, x + d, DECK, DECK + 0.36, z0, z1, 0.08, M.wicker);
    R(x, x + 0.2, DECK + 0.2, DECK + 1.2, z0, z1, 0.09, M.wicker, { collide: false });
    for (const z of [z0, z1 - 0.18]) R(x, x + d, DECK + 0.2, DECK + 0.95, z, z + 0.18, 0.08, M.wicker, { collide: false });
    R(x + 0.18, x + d - 0.03, DECK + 0.35, DECK + 0.5, z0 + 0.2, z1 - 0.2, 0.05, M.boucle, { collide: false });
    for (const zc of [z0 + 0.5, (z0 + z1) / 2, z1 - 0.5]) R(x + 0.18, x + 0.36, DECK + 0.5, DECK + 0.92, zc - 0.22, zc + 0.22, 0.08, M.boucle, { collide: false });
  }
  // olive in a stone pot: tapering stems, limbs and twigs, a crown of silvery leaf sprigs (js/plants.js)
  function olive(x, z, s) {
    cyl(x, z, DECK, DECK + 0.62 * s, 0.5 * s, 0.56 * s, M.stonePot, { seg: 32 });
    cyl(x, z, DECK + 0.58 * s, DECK + 0.6 * s, 0.47 * s, 0.47 * s, M.soil, { collide: false });
    P.olive(x, DECK, z, s);
  }
  // umbrella pine: slender trunks splaying out of a black planter, a broad flat canopy of needle tufts
  function pine(x, z, s) {
    const p = 0.6 * s;
    B(x - p, x + p, RF, DECK + 0.7, z - p, z + p, M.planterBlack);
    P.pine(x, DECK, z, s);
  }
  // ornamental grass: a tuft of thin, leaning blades
  function grasses(x, z, r, h, n) {
    const parts = [];
    for (let i = 0; i < n * 6; i++) {
      const g = new THREE.ConeGeometry(0.012, h * (0.6 + rnd() * 0.5), 3);
      g.translate(0, h * 0.3, 0);
      g.rotateZ((rnd() - 0.5) * 0.7); g.rotateX((rnd() - 0.5) * 0.7);
      g.translate(x + (rnd() - 0.5) * r, DECK + 0.5, z + (rnd() - 0.5) * r * 0.6);
      parts.push(g.toNonIndexed());
    }
    add(mergeGeometries(parts), M.grassBlades, { collide: false, shadow: false });
  }

  // the staging: furniture and finishes inside, and the extras on the roof, each in its own module
  if (PIECES) PIECES.tag = 'interior';
  const kit = { THREE, root, colliders, M, T, B, R, cyl, add, lathe, rnd, lumpy, mergeGeometries, WT, RF, DECK, SPIRAL, P, later: (fn) => later.push(fn) };
  // everything they add goes in its own group, so the walk can show the flat furnished or as it is sold
  P.phase = 'staged';
  const n0 = root.children.length, c0 = colliders.length;
  buildInterior(kit);
  if (PIECES) PIECES.tag = 'roof';
  buildRoofPlus(kit);
  if (PIECES) PIECES.tag = 'base';
  const staged = new THREE.Group();
  for (const m of root.children.slice(n0)) staged.add(m);
  for (const c of colliders.slice(c0)) c.staged = true;
  // shown empty, the roof is as it is today: the hedge closes the gap to the gravel again
  P.phase = 'bare';
  const n1 = root.children.length, c1 = colliders.length;
  hedge(4.8, 5.55, 5.3, 6.5);
  // and the AC cassette and ducts in the hall ceiling, which a finished flat would hide
  B(14.8, 15.6, WT - 0.28, WT - 0.02, 6.6, 7.6, M.acUnit);
  for (const [x0, z0, x1, z1] of [[15.6, 7.04, 17.0, 7.14], [14.0, 7.0, 14.8, 7.1]]) B(Math.min(x0, x1), Math.max(x0, x1), WT - 0.2, WT - 0.08, Math.min(z0, z1), Math.max(z0, z1), M.duct, { collide: false });
  const bare = new THREE.Group();
  for (const m of root.children.slice(n1)) bare.add(m);
  for (const c of colliders.slice(c1)) c.bare = true;
  bare.visible = false;

  bake(root, [M.glass]);
  bake(staged, [M.glass]);
  bake(bare, [M.glass]);
  root.add(staged, bare);
  // work queued with kit.later (the scanned pot plants) lands in `staged` when it is ready, so the
  // furnished / empty toggle (staged.visible) covers it too; nothing waits for it
  const stagedReady = Promise.allSettled(later.map((fn) => fn(staged))).then((r) => {
    for (const x of r) if (x.status === 'rejected') console.warn('staged extra failed', x.reason);
    if (PIECES) console.info('plants', P.stats);
    return staged;
  });
  return { root, staged, bare, colliders, windows, materials: M, stagedReady, plants: P.stats, outdoor: P.outdoor, soft };
}

// One mesh per material: hundreds of boxes become a few dozen draw calls. Collisions are kept separately,
// so this only changes how the flat is drawn. Meshes with their own transform (curtains) stay as they are.
function bake(root, noShadow) {
  const byMat = new Map();
  const push = (mat, g) => { if (!byMat.has(mat)) byMat.set(mat, []); byMat.get(mat).push(g); };
  const clean = (g, start = 0, count = g.attributes.position.count) => {
    const out = new THREE.BufferGeometry();
    for (const k of ['position', 'normal', 'uv']) {
      const a = g.attributes[k];
      const arr = a ? a.array.slice(start * a.itemSize, (start + count) * a.itemSize) : new Float32Array(count * 2);
      out.setAttribute(k, new THREE.BufferAttribute(arr, a ? a.itemSize : 2));
    }
    return out;
  };
  for (const m of [...root.children]) {
    if (!m.isMesh || !m.matrix.equals(new THREE.Matrix4()) || m.position.lengthSq() > 0 || m.rotation.y !== 0) continue;
    root.remove(m);
    if (!m.visible) continue;
    const g = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry;
    if (Array.isArray(m.material)) for (const grp of g.groups) push(m.material[grp.materialIndex], clean(g, grp.start, grp.count));
    else push(m.material, clean(g));
  }
  for (const [mat, list] of byMat) {
    const mesh = new THREE.Mesh(mergeGeometries(list), mat);
    mesh.castShadow = !noShadow.includes(mat);
    mesh.receiveShadow = true;
    root.add(mesh);
  }
}

// a sphere with soft, deterministic lumps: foliage that stays closed
function lumpy(detail, phase) {
  const ico = new THREE.IcosahedronGeometry(1, detail);
  ico.deleteAttribute('uv');
  ico.deleteAttribute('normal');
  const g = mergeVertices(ico);
  const p = g.attributes.position;
  for (let j = 0; j < p.count; j++) {
    const x = p.getX(j), y = p.getY(j), z = p.getZ(j);
    const k = 1 + 0.16 * Math.sin(x * 4.1 + phase) * Math.sin(y * 3.7 + phase * 1.3) * Math.sin(z * 4.3 + 2) + 0.07 * Math.sin(x * 11 + z * 9 + phase);
    p.setXYZ(j, x * k, y * k, z * k);
  }
  g.computeVertexNormals();
  return g;
}

// ───────── Powiśle around it ─────────
// park with a pond to the east (the loggia photos), slab blocks to the north, pre-war houses with red roofs
// to the west, and the city-centre skyline with the Palace of Culture far to the west.
export function buildCity(T) {
  const root = new THREE.Group();
  const S = (p) => new THREE.MeshStandardMaterial({ roughness: 0.9, ...p });
  const facadeBox = (x0, x1, y0, y1, z0, z1, map, extra = {}) => {
    const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0);
    g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    const p = g.attributes.position, n = g.attributes.normal, uv = g.attributes.uv;
    for (let i = 0; i < p.count; i++) {
      const ax = Math.abs(n.getX(i)), az = Math.abs(n.getZ(i));
      uv.setXY(i, ax > 0.5 ? p.getZ(i) : az > 0.5 ? p.getX(i) : p.getX(i), Math.abs(n.getY(i)) > 0.5 ? p.getZ(i) : p.getY(i) - y0);
    }
    return g;
  };
  const groups = new Map();
  const put = (mat, g) => { if (!groups.has(mat)) groups.set(mat, []); groups.get(mat).push(g); };

  const ground = new THREE.Mesh(new THREE.PlaneGeometry(GROUND.size, GROUND.size), S({ map: T.ground, roughness: 0.95 }));
  ground.rotation.x = -Math.PI / 2;
  ground.position.set(GROUND.x0 + GROUND.size / 2, STREET, GROUND.z0 + GROUND.size / 2);
  ground.receiveShadow = true;
  root.add(ground);
  const far = new THREE.Mesh(new THREE.PlaneGeometry(14000, 14000), S({ color: '#7d806f' }));
  far.rotation.x = -Math.PI / 2;
  far.position.y = STREET - 0.3;
  root.add(far);
  const water = S({ color: '#33443f', roughness: 0.06, metalness: 0.0, envMapIntensity: 1.2 });
  const pond = new THREE.Mesh(new THREE.CircleGeometry(1, 64), water);
  pond.rotation.x = -Math.PI / 2;
  pond.scale.set(48, 24, 1);
  pond.position.set(150, STREET + 0.05, -40);
  root.add(pond);
  const river = new THREE.Mesh(new THREE.PlaneGeometry(380, 9000), water);
  river.rotation.x = -Math.PI / 2;
  river.position.set(980, STREET + 0.02, 0);
  root.add(river);

  const mats = {
    blocks: S({ map: T.blocks }), prewar: S({ map: T.prewar }), prewar2: S({ map: T.prewar2 }),
    tower: S({ map: T.tower, roughness: 0.18, metalness: 0.6, envMapIntensity: 1.3 }), pkin: S({ map: T.pkin }),
    roofRed: S({ color: '#9b4a32', roughness: 0.8 }), roofFlat: S({ color: '#8a8780' }),
    ours: S({ map: T.ourFacade, roughness: 0.7 }),
  };
  const block = (x0, x1, z0, z1, h, mat) => {
    put(mat, facadeBox(x0, x1, STREET, STREET + h, z0, z1));
    if (mat === mats.prewar || mat === mats.prewar2) {
      const r = new THREE.ConeGeometry(Math.SQRT1_2, 1, 4, 1);
      r.rotateY(Math.PI / 4);
      r.scale(x1 - x0 + 1, 5, z1 - z0 + 1);
      r.translate((x0 + x1) / 2, STREET + h + 2.5, (z0 + z1) / 2);
      put(mats.roofRed, r);
    }
  };
  // slab blocks to the north
  for (const [x0, x1, z0, z1, h] of [[-90, 30, -170, -158, 33], [-10, 130, -250, -238, 36], [-220, -110, -200, -188, 30], [60, 150, -190, -178, 27],
    [-160, -60, -300, -288, 33], [40, 190, -330, -318, 39], [-280, -170, -120, -108, 30], [150, 210, -280, -220, 24]]) block(x0, x1, z0, z1, h, mats.blocks);
  // pre-war houses to the west and south
  for (let i = 0; i < 26; i++) {
    const x = -95 - (i % 6) * 34 - rnd() * 8, z = -40 + Math.floor(i / 6) * 42 + rnd() * 6;
    block(x - 14 - rnd() * 6, x, z, z + 14 + rnd() * 8, 17 + rnd() * 6, rnd() < 0.5 ? mats.prewar : mats.prewar2);
  }
  for (const [x0, x1, z0, z1, h] of [[-15, 26, 26, 48, 15], [30, 44, 80, 120, 19], [-20, 10, 70, 110, 23], [50, 90, 210, 240, 20]]) block(x0, x1, z0, z1, h, mats.prewar2);
  // the rest of our building's block, south of the flat
  put(mats.ours, facadeBox(8.9, 26, STREET, RF, 18, 22));
  // a ring of city out to the horizon
  for (let i = 0; i < 220; i++) {
    const a = rnd() * Math.PI * 2, d = 320 + rnd() * 2600;
    const x = Math.cos(a) * d, z = Math.sin(a) * d;
    if (x > 700 && x < 1300) continue;                                  // the river
    const w = 20 + rnd() * 40, dd = 15 + rnd() * 30, h = 14 + rnd() * 26;
    block(x, x + w, z, z + dd, h, [mats.blocks, mats.prewar, mats.prewar2][i % 3]);
  }
  // the skyline: towers and the Palace of Culture
  const pkx = -1750, pkz = -650;
  for (const [w, h0, h1] of [[110, 0, 30], [70, 30, 90], [48, 90, 150], [36, 150, 175], [27, 175, 196], [18, 196, 205]]) put(mats.pkin, facadeBox(pkx - w / 2, pkx + w / 2, STREET + h0, STREET + h1, pkz - w / 2, pkz + w / 2));
  const spire = new THREE.CylinderGeometry(0.5, 2.5, 32, 8);
  spire.translate(pkx, STREET + 221, pkz);
  put(mats.pkin, spire);
  for (const [x, z, w, h] of [[-1600, -880, 30, 310], [-1880, -500, 26, 192], [-2050, -1100, 34, 220], [-1500, -1000, 28, 160], [-1950, -800, 24, 170], [-1420, -560, 30, 130], [-2200, -650, 28, 150]]) {
    put(mats.tower, facadeBox(x - w / 2, x + w / 2, STREET, STREET + h, z - w / 2, z + w / 2));
    if (h > 300) { const s = new THREE.CylinderGeometry(0.4, 1.2, 40, 6); s.translate(x, STREET + h + 20, z); put(mats.tower, s); }
  }
  for (const [mat, list] of groups) {
    const m = new THREE.Mesh(mergeGeometries(list.map((g) => (g.index ? g.toNonIndexed() : g))), mat);
    m.castShadow = false; m.receiveShadow = true;
    root.add(m);
  }

  // trees: painted leaf cards, see citytrees.js
  const spots = [];
  for (let i = 0; i < 520; i++) {
    const x = 50 + rnd() * 285, z = -215 + rnd() * 410;
    if (((x - 150) / 54) ** 2 + ((z + 40) / 30) ** 2 < 1) continue;
    spots.push([x, z, 11 + rnd() * 12]);
  }
  for (let z = -480; z < 480; z += 9) { spots.push([25 + rnd(), z, 12 + rnd() * 6]); spots.push([47 + rnd(), z + 4, 12 + rnd() * 6]); }
  for (let x = -480; x < 480; x += 10) { if (x > 20 && x < 50) continue; spots.push([x, -22 + rnd(), 11 + rnd() * 5]); spots.push([x + 5, -44 - rnd(), 11 + rnd() * 5]); }
  for (let i = 0; i < 160; i++) spots.push([-300 + rnd() * 280, -320 + rnd() * 260, 9 + rnd() * 10]);
  for (let i = 0; i < 260; i++) spots.push([-120 + rnd() * 290, -150 + rnd() * 100, 10 + rnd() * 10]);
  for (let i = 0; i < 200; i++) spots.push([-90 + rnd() * 80, -60 + rnd() * 200, 11 + rnd() * 9]);   // the street trees west of the building   // the green between the street and the blocks
  root.add(buildCityTrees(spots, STREET));
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), sc = new THREE.Vector3();

  // parked cars along the street by the park
  const cars = new THREE.InstancedMesh(new RoundedBoxGeometry(1.8, 1.45, 4.4, 2, 0.35), S({ roughness: 0.3, metalness: 0.5 }), 90);
  const carCols = ['#d9d9d6', '#2b2d30', '#7d8287', '#1d2b45', '#8a1f1f', '#e4e1d8', '#4a4e50'].map((c) => new THREE.Color(c));
  for (let i = 0; i < 90; i++) {
    const side = i % 2, z = -460 + (i >> 1) * 21 + rnd() * 6;
    if (Math.abs(z + 33) < 10) { cars.setMatrixAt(i, m4.makeScale(0, 0, 0)); continue; }   // left out, or it would stand at the origin: on the loggia
    m4.compose(v.set(side ? 42.2 : 29.8, STREET + 0.75, z), q.identity(), sc.set(1, 1, 1));
    cars.setMatrixAt(i, m4);
    cars.setColorAt(i, carCols[(rnd() * carCols.length) | 0]);
  }
  root.add(cars);

  // cumulus on a dome
  const dome = new THREE.Mesh(new THREE.SphereGeometry(5200, 64, 16, 0, Math.PI * 2, 0, Math.PI * 0.45),
    new THREE.MeshBasicMaterial({ map: T.clouds, transparent: true, depthWrite: false, side: THREE.BackSide, fog: false }));
  dome.position.y = STREET - 400;
  root.add(dome);
  return root;
}

// ───────── where things are, for the HUD ─────────
export const ROOMS = [
  { name: 'Schody na dach', sub: 'idź dalej w górę', lvl: 'LOGGIA', spiral: true },
  { name: 'Ogród zimowy', sub: 'szklany pawilon na dachu', lvl: 'DACH', roof: true, x: [5.6, 12.8], z: [0.8, 5.2] },
  { name: 'Jadalnia pod pergolą', sub: 'taras pod pergolą', lvl: 'DACH', roof: true, x: [12.8, 18.6], z: [0.8, 5.2] },
  { name: 'Strefa wypoczynku', sub: 'druga część tarasu', lvl: 'DACH', roof: true, x: [12.9, 20.9], z: [5.2, 9.0] },
  { name: 'Spa i ognisko', staged: true, sub: 'część dachu · przykładowa aranżacja', lvl: 'DACH', roof: true, x: [-0.2, 4.8], z: [-0.15, 9.3] },
  { name: 'Taras słoneczny', staged: true, sub: 'część dachu · przykładowa aranżacja', lvl: 'DACH', roof: true, x: [-0.2, 8.9], z: [9.3, 16.65] },
  { name: 'Kuchnia letnia', staged: true, sub: 'część tarasu · przykładowa aranżacja', lvl: 'DACH', roof: true, x: [19.2, 22.3], z: [-0.2, 1.6] },
  { name: 'Taras na dachu', sub: '34,63 m² + zieleń 63,06 m²', lvl: 'DACH', roof: true, x: [-1, 24], z: [-1, 17] },
  { name: 'Kuchnia', sub: '25,81 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [4.07, 8.2], z: [0.2, 6.35] },
  { name: 'Loggia', sub: '5,57 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [8.6, 12.45], z: [-0.2, 2.15] },
  { name: 'Hol', sub: '5,41 m² · wejście', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [13.45, 17.0], z: [8.1, 9.0] },
  { name: 'Korytarz', sub: '6,42 m² · z szafami, do łazienki', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [17.6, 20.5], z: [5.5, 7.35] },
  { name: 'Łazienka', sub: '2,45 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [18.35, 20.5], z: [7.45, 9.0] },
  { name: 'Salon', sub: '73,51 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [8.2, 20.5], z: [0.2, 8.1] },
  { name: 'Loggia ze schodami', sub: '17,31 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [20.85, 23], z: [-0.2, 9.0] },
  { name: 'Loggia', sub: '9,20 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [-0.3, 3.8], z: [-0.2, 2.55] },
  { name: 'Gabinet', sub: '14,60 m² · lub druga sypialnia', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [0.15, 3.8], z: [2.85, 6.75] },
  { name: 'Pralnia', sub: '3,05 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [0.15, 2.25], z: [6.9, 8.95] },
  { name: 'Korytarz', sub: '12,12 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [2.3, 8.6], z: [6.35, 8.95] },
  { name: 'Sypialnia', sub: '20,99 m² · z łazienką i garderobą', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [0.15, 3.65], z: [9.1, 14.85] },
  { name: 'Łazienka', sub: '13,40 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [3.75, 8.35], z: [9.1, 11.95] },
  { name: 'Garderoba', sub: '13,44 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [3.75, 8.35], z: [12.1, 14.85] },
  { name: 'Loggia', sub: '10,69 m²', lvl: 'MIESZKANIE · 8 PIĘTRO', x: [-0.3, 8.6], z: [14.85, 16.7] },
];
// with the flat shown empty, the places that only exist in the staging are not named
let bareRooms = false;
export const showBareRooms = (on) => { bareRooms = on; };
export function roomAt(x, y, z) {
  const onRoof = y > RF - 0.1;
  return ROOMS.find((r) => {
    if (bareRooms && r.staged) return false;
    if (r.spiral) return Math.hypot(x - SPIRAL.x, z - SPIRAL.z) < 1.0 && y > 0.1 && y < RF - 0.05;
    if (r.x[0] > x || x > r.x[1] || r.z[0] > z || z > r.z[1]) return false;
    return !!r.roof === onRoof;
  }) ?? { name: 'Mieszkanie', sub: '191,20 m²', lvl: 'MIESZKANIE · 8 PIĘTRO' };
}

// places the visitor can jump to from the menu; the roof ones stand where the listing's renders were taken
export const STOPS = [
  { name: 'Wejście', x: 14.2, y: 0, z: 8.55, yaw: -0.2 },
  { name: 'Salon', x: 14.6, y: 0, z: 6.9, yaw: -0.72 },
  { name: 'Kuchnia', x: 6.1, y: 0, z: 5.8, yaw: 0.05 },
  { name: 'Sypialnia', x: 2.7, y: 0, z: 10.2, yaw: 2.65 },
  { name: 'Łazienka', x: 4.5, y: 0, z: 11.2, yaw: -1.4 },
  { name: 'Garderoba', x: 4.4, y: 0, z: 13.0, yaw: -1.7 },
  { name: 'Gabinet', x: 3.2, y: 0, z: 6.3, yaw: 0.75 },
  { name: 'Loggia ze schodami', x: 21.6, y: 0, z: 1.0, yaw: Math.PI },
  { name: 'Taras', x: 21.2, y: DECK, z: 3.6, yaw: Math.PI / 2 + 0.35 },
  { name: 'Ogród zimowy', x: 12.2, y: DECK, z: 3.0, yaw: Math.PI / 2 },
  { name: 'Jadalnia na dachu', x: 18.35, y: DECK, z: 3.0, yaw: Math.PI / 2 },
  { name: 'Strefa wypoczynku', x: 16.6, y: DECK, z: 8.7, yaw: 0.0 },
  { name: 'Jacuzzi', staged: true, x: 4.2, y: DECK, z: 4.0, yaw: 0.75 },
  { name: 'Ognisko', staged: true, x: 4.2, y: DECK, z: 7.6, yaw: 1.0 },
  { name: 'Leżaki', staged: true, x: 5.6, y: DECK, z: 10.6, yaw: 2.39 },
];
export const SPAWN = { x: 14.2, y: 0, z: 8.55, yaw: -0.2 };
