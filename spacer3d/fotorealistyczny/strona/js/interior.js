// Home staging inside the flat: finishes and furniture, room by room.
// Warm minimalism: oiled oak herringbone, travertine and quartzite, walnut, sand and ecru upholstery,
// one or two olive and terracotta accents per room, warm hidden light. Metres, same axes as flat.js.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { pbrMaterial, jointMask } from './pbr.js';
import { placeModel } from './plants.js';

export function buildInterior(kit) {
  const { root, colliders, M, T, B, cyl, add, lumpy, mergeGeometries, WT } = kit;
  const first = colliders.length;
  let seed = 31;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const V2 = (a) => new THREE.Vector2(a, a);
  const S = (p, env = 0.3) => new THREE.MeshStandardMaterial({ roughness: 0.8, envMapIntensity: env, ...p });
  const tx = makeTextures();

  // ───────── materials (one draw call each) ─────────
  const K = {
    // photo materials (js/pbr.js): `tint` is the average colour each surface lands on, `size` metres per tile.
    // Herringbone parquet: one 1K tile ≈ 5 m, boards about 0.43 m long. The floor's roughness map averages
    // ~0.1, so roughness 5.5 scales it to an oiled-oak ~0.55 with the board-to-board sheen variation kept.
    oakFloor: pbrMaterial('floor_oak', { size: 5, tint: '#B8946A', roughness: 5.5, roughFallback: 0.55, normalScale: 0.6, env: 0.45 }),
    // wet-room floors: honed stone tiles with real joints (marble_01), darker and warmer than the walls
    stoneFloor: pbrMaterial('quartzite', { size: 2.4, tint: '#BDA689', roughness: 0.55, normalScale: 0.8, env: 0.3 }),
    // vein-cut travertine: tables, lamp feet, consoles; the bath walls add the 1.2 × 2.4 m slab joints as an AO mask
    travertine: pbrMaterial('travertine', { size: 1.2, tint: '#D9CBB3', roughness: 0.5, normalScale: 0.5, env: 0.3 }),
    travWall: pbrMaterial('travertine', { size: 2.4, tint: '#D6C7AE', roughness: 0.55, normalScale: 0.4, env: 0.25, ao: jointMask(1.2, 2.4) }),
    accent: pbrMaterial('travertine', { size: 1.2, tint: '#A99079', roughness: 0.55, normalScale: 0.5, env: 0.25 }),
    // light quartzite worktops: the same travertine, greyed, paler and polished, its bands read as soft veins
    quartzite: pbrMaterial('travertine', { size: 2.0, tint: '#E9E4DA', roughness: 0.24, normalScale: 0.15, env: 0.6 }),
    walnut: pbrMaterial('walnut', { size: 1.4, tint: '#5A4032', roughness: 0.5, normalScale: 0.5, env: 0.35 }),
    oakLight: pbrMaterial('oak', { size: 1.5, tint: '#C9AE8A', roughness: 0.6, normalScale: 0.4, env: 0.3 }),
    sand: pbrMaterial('boucle', { size: 0.45, tint: '#E6DCCB', roughness: 0.95, normalScale: 0.8, env: 0.25 }),
    olive: pbrMaterial('boucle', { size: 0.45, tint: '#8E9070', roughness: 0.95, normalScale: 0.8, env: 0.25 }),
    terracotta: pbrMaterial('linen', { size: 0.35, tint: '#A96146', roughness: 0.92, env: 0.15 }),
    ecru: pbrMaterial('boucle', { size: 0.45, tint: '#E3DACB', roughness: 0.95, normalScale: 0.9, env: 0.15 }),
    bedding: pbrMaterial('linen', { size: 0.35, tint: '#F7F1E6', roughness: 0.95, env: 0.12 }),
    grille: S({ color: '#4a4a48', roughness: 0.5, metalness: 0.35 }, 0.3),
    graphite: S({ color: '#3a3735', roughness: 0.55 }, 0.3),
    bronze: S({ color: '#8c6a45', roughness: 0.35, metalness: 0.85 }, 0.8),
    black: S({ color: '#1e1e1e', roughness: 0.45, metalness: 0.3 }, 0.3),
    screen: S({ color: '#0c0d0e', roughness: 0.12, metalness: 0.3 }, 0.9),
    ceramic: S({ color: '#f2eee8', roughness: 0.28 }, 0.5),
    glaze: S({ color: '#b8a184', roughness: 0.4 }, 0.45),
    shade: S({ color: '#f6ead9', emissive: '#ffd6a0', emissiveIntensity: 0.6, roughness: 0.9 }, 0.2),
    glow: new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(2.2, 1.65, 1.05) }),
    rug: S({ map: tx.rug, color: '#d6cbba', roughness: 1 }, 0.15),
    rugDark: S({ map: tx.rug, color: '#9d9283', roughness: 1 }, 0.15),
    art: S({ map: tx.art, roughness: 0.85 }, 0.15),
    books: S({ map: tx.books, roughness: 0.8 }, 0.2),
    clothes: S({ map: tx.clothes, roughness: 0.95 }, 0.15),
    mirror: S({ color: '#e1e4e3', roughness: 0.03, metalness: 1 }, 1),
    leaf: S({ color: '#47603a', roughness: 0.65, side: THREE.DoubleSide }, 0.3),
    sage: S({ color: '#93a28f', roughness: 0.8, side: THREE.DoubleSide }, 0.3),
    amber: new THREE.MeshStandardMaterial({ color: '#8a4d1c', roughness: 0.1, transparent: true, opacity: 0.8, envMapIntensity: 0.6 }),
  };

  // ───────── helpers ─────────
  const NO = { collide: false };
  const FLAT = { collide: false, shadow: false };
  const geoBox = (x0, x1, y0, y1, z0, z1) => {
    const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0);
    g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    return g;
  };
  const geoRound = (x0, x1, y0, y1, z0, z1, r) => {
    const w = x1 - x0, h = y1 - y0, d = z1 - z0;
    const g = new RoundedBoxGeometry(w, h, d, 2, Math.max(0.002, Math.min(r, Math.min(w, h, d) / 2 - 0.002)));
    g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    return g;
  };
  const D = (x0, x1, y0, y1, z0, z1, mat, o = NO) => B(x0, x1, y0, y1, z0, z1, mat, o);          // decor box
  const RD = (x0, x1, y0, y1, z0, z1, r, mat, o = NO) => add(geoRound(x0, x1, y0, y1, z0, z1, r), mat, o);
  const block = (x0, x1, z0, z1, y1 = 1, y0 = 0) => colliders.push({ min: new THREE.Vector3(x0, y0, z0), max: new THREE.Vector3(x1, y1, z1), glass: false });
  const lathe = (x, y, z, prof, mat, seg = 28, o = NO) => {
    const g = new THREE.LatheGeometry(prof.map(([a, b]) => new THREE.Vector2(a, b)), seg);
    g.translate(x, y, z);
    return add(g, mat, o);
  };
  const rod = (x, z, y0, y1, r, mat, seg = 8) => cyl(x, z, y0, y1, r, r, mat, { collide: false, seg });
  const ball = (x, y, z, r, mat, seg = 16) => { const g = new THREE.SphereGeometry(r, seg, Math.ceil(seg * 0.6)); g.translate(x, y, z); return add(g, mat, NO); };
  const tube = (pts, r, mat, seg = 24, radial = 6) => add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([a, b, c]) => new THREE.Vector3(a, b, c))), seg, r, radial), mat, { collide: false, uv: false });
  const rug = (x0, x1, z0, z1, mat = K.rug) => D(x0, x1, 0.006, 0.016, z0, z1, mat, FLAT);

  // a piece of furniture built in its own frame (front toward local +z) and turned by yaw about (px, pz)
  function piece(px, pz, yaw = 0, py = 0) {
    const c = Math.cos(yaw), s = Math.sin(yaw);
    const place = (g) => { g.rotateY(yaw); g.translate(px, py, pz); return g; };
    return {
      box: (x0, x1, y0, y1, z0, z1, mat) => add(place(geoBox(x0, x1, y0, y1, z0, z1)), mat, NO),
      round: (x0, x1, y0, y1, z0, z1, r, mat) => add(place(geoRound(x0, x1, y0, y1, z0, z1, r)), mat, NO),
      cyl: (x, z, y0, y1, r0, r1, mat, seg = 12) => { const g = new THREE.CylinderGeometry(r1, r0, y1 - y0, seg); g.translate(x, (y0 + y1) / 2, z); return add(place(g), mat, NO); },
      lathe: (x, y, z, prof, mat, seg = 28) => { const g = new THREE.LatheGeometry(prof.map(([a, b]) => new THREE.Vector2(a, b)), seg); g.translate(x, y, z); return add(place(g), mat, NO); },
      geo: (g, mat, o = NO) => add(place(g), mat, o),
      block: (x0, x1, z0, z1, y1 = 1) => {
        const xs = [], zs = [];
        for (const [x, z] of [[x0, z0], [x1, z0], [x0, z1], [x1, z1]]) { xs.push(px + c * x + s * z); zs.push(pz - s * x + c * z); }
        block(Math.min(...xs), Math.max(...xs), Math.min(...zs), Math.max(...zs), y1 + py, py);
      },
    };
  }

  // ───────── reusable pieces ─────────
  // a cushion leaning back: w wide, h tall, its face toward yaw
  function cushion(x, y, z, w, h, mat, yaw, tilt = 0.25) {
    const g = geoRound(-w / 2, w / 2, 0, h, -0.07, 0.07, 0.06);
    g.rotateX(-tilt); g.rotateY(yaw); g.translate(x, y, z);
    add(g, mat, NO);
  }
  // deep modular sofa facing north, back on the south side (zb), seat 0.42
  function sofa(x0, x1, zf, zb, mat, { arms = [true, true], h = 0.72 } = {}) {
    D(x0 + 0.06, x1 - 0.06, 0, 0.08, zf + 0.06, zb - 0.04, K.black);
    RD(x0, x1, 0.08, 0.3, zf, zb, 0.05, mat);
    const a0 = arms[0] ? x0 + 0.2 : x0, a1 = arms[1] ? x1 - 0.2 : x1;
    const n = Math.max(1, Math.round((a1 - a0) / 0.95));
    for (let i = 0; i < n; i++) {
      const a = a0 + ((a1 - a0) * i) / n, b = a0 + ((a1 - a0) * (i + 1)) / n;
      RD(a + 0.01, b - 0.01, 0.28, 0.44, zf + 0.01, zb - 0.2, 0.07, mat);           // seat cushion
      RD(a + 0.02, b - 0.02, 0.4, h - 0.02, zb - 0.42, zb - 0.18, 0.1, mat);         // back cushion
    }
    RD(x0, x1, 0.28, h - 0.1, zb - 0.2, zb, 0.08, mat);                              // back frame
    if (arms[0]) RD(x0, x0 + 0.2, 0.28, 0.6, zf, zb, 0.07, mat);
    if (arms[1]) RD(x1 - 0.2, x1, 0.28, 0.6, zf, zb, 0.07, mat);
    block(x0, x1, zf, zb, h);
  }
  // ceramic table lamp: turned base and a glowing drum shade
  function tableLamp(x, y, z, s = 1) {
    lathe(x, y, z, [[0, 0], [0.07 * s, 0], [0.11 * s, 0.06 * s], [0.12 * s, 0.16 * s], [0.08 * s, 0.27 * s], [0.025 * s, 0.31 * s], [0.02 * s, 0.33 * s], [0, 0.33 * s]], K.glaze);
    lathe(x, y + 0.31 * s, z, [[0, 0], [0.17 * s, 0], [0.13 * s, 0.21 * s], [0, 0.21 * s]], K.shade, 24);
  }
  // bronze arc floor lamp: marble foot at (x0, z0), dome shade over (x1, z1)
  function arcLamp(x0, z0, x1, z1, top) {
    lathe(x0, 0, z0, [[0, 0.006], [0.17, 0.006], [0.18, 0.02], [0.17, 0.05], [0, 0.05]], K.travertine, 32);
    const L = (k) => [x0 + (x1 - x0) * k, z0 + (z1 - z0) * k];
    tube([[x0, 0.05, z0], [x0, 1.3, z0], [L(0.18)[0], top - 0.05, L(0.18)[1]], [L(0.6)[0], top + 0.18, L(0.6)[1]], [x1, top + 0.02, z1]], 0.012, K.bronze, 48);
    lathe(x1, top - 0.2, z1, [[0, 0], [0.21, 0], [0.19, 0.08], [0.12, 0.17], [0.04, 0.21], [0, 0.21]], K.bronze, 32);
    rod(x1, z1, top - 0.205, top - 0.2, 0.185, K.glow, 32);
  }
  // framed art on a wall: face is the way it looks ('+x', '-x', '+z', '-z'); `at` is the wall plane
  const ART = { painting: [0, 0, 320, 256], dip1: [320, 0, 96, 128], dip2: [416, 0, 96, 128], p1: [0, 256, 120, 160], p2: [128, 256, 120, 160], p3: [256, 256, 120, 160], p4: [384, 256, 120, 160] };
  function art(face, at, a, y, w, h, region, frame = K.black, depth = 0.03, b = 0.018) {
    const sg = face[0] === '-' ? -1 : 1, ax = face[1];
    const f0 = Math.min(at, at + sg * depth), f1 = Math.max(at, at + sg * depth);
    if (ax === 'x') D(f0, f1, y - h / 2 - b, y + h / 2 + b, a - w / 2 - b, a + w / 2 + b, frame);
    else D(a - w / 2 - b, a + w / 2 + b, y - h / 2 - b, y + h / 2 + b, f0, f1, frame);
    const g = new THREE.PlaneGeometry(w, h);
    const [px, py, pw, ph] = ART[region], uv = g.attributes.uv;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (px + uv.getX(i) * pw) / 512, 1 - (py + (1 - uv.getY(i)) * ph) / 512);
    g.rotateY({ '+z': 0, '-z': Math.PI, '+x': Math.PI / 2, '-x': -Math.PI / 2 }[face]);
    const off = at + sg * (depth + 0.002);
    if (ax === 'x') g.translate(off, y, a); else g.translate(a, y, off);
    add(g, K.art, { collide: false, uv: false, shadow: false });
  }
  // round mirror with a thin bronze ring, hung on a wall facing `face`
  function roundMirror(face, at, a, y, r) {
    const sg = face[0] === '-' ? -1 : 1, ax = face[1];
    const disc = new THREE.CylinderGeometry(r, r, 0.012, 48), ring = new THREE.TorusGeometry(r + 0.006, 0.012, 8, 64);
    if (ax === 'z') disc.rotateX(Math.PI / 2); else { disc.rotateZ(Math.PI / 2); ring.rotateY(Math.PI / 2); }
    const o = at + sg * 0.012;
    if (ax === 'z') { disc.translate(a, y, o); ring.translate(a, y, o); } else { disc.translate(o, y, a); ring.translate(o, y, a); }
    add(disc, K.mirror, NO); add(ring, K.bronze, NO);
  }
  // floor-length linen panel, gently waved: spans a0..a1 along `along` at c on the other axis
  function curtain(a0, a1, c, along) {
    const w = a1 - a0, h = WT - 0.05;
    const g = new THREE.PlaneGeometry(w, h, Math.ceil(w * 30), 1);
    const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin((p.getX(i) + a0) * 16) * 0.045);
    g.computeVertexNormals();
    if (along === 'x') g.translate((a0 + a1) / 2, 0.02 + h / 2, c);
    else { g.rotateY(-Math.PI / 2); g.translate(c, 0.02 + h / 2, (a0 + a1) / 2); }
    add(g, M.linen, NO);
  }
  // a row of books as one box: the spine texture does the colours
  const books = (x0, x1, y, h, z0, z1) => D(x0, x1, y, y + h, z0, z1, K.books);
  // leafy shrub in an ellipsoid (radii are hard limits): boxwood or olive leaf cards (js/plants.js)
  const shrub = (cx, cy, cz, rx, ry, rz, kind) => kit.P.shrub(cx, cy, cz, rx, ry, rz, kind);
  // olive tree in a turned pot (travertine indoors, stone on the loggias): tapering limbs, a crown of leaf sprigs
  function oliveTree(x, z, s, py, pot) {
    lathe(x, py, z, [[0, 0], [0.4 * s, 0], [0.49 * s, 0.08 * s], [0.52 * s, 0.6 * s], [0.5 * s, 0.63 * s], [0, 0.63 * s]], pot, 36, { collide: true });
    rod(x, z, py + 0.6 * s, py + 0.635 * s, 0.47 * s, M.soil, 24);
    kit.P.olive(x, py, z, s);
  }
  // scanned pot plants (Poly Haven, CC0), loaded after the build and dropped into the staged group
  // a tall arrowhead plant (syngonium) in its pot; the scan's 54k-triangle dirt is swapped for a soil disc
  const tallPlant = (x, z, yaw, scale, footprint) => placeModel(kit, 'potted_plant_02', {
    x, z, yaw, scale, footprint, drop: ['potted_plant_02_dirt'], soil: { r: 0.22, y: 0.315 }, collider: { r: 0.24, h: 0.34 }, cast: true,
  });
  // scanned furniture and decor (Poly Haven, CC0): centred on (x, z) at floor / surface height y, front toward
  // local +z turned by yaw like piece(); scale brings the scan to the real size of the piece it stands for.
  // Colliders stay explicit boxes (block / piece().block) so walking is right before the files arrive.
  const scan = (name, x, y, z, yaw, scale, extra = {}) => placeModel(kit, name, { x, y, z, yaw, scale, center: true, cast: true, label: 'furniture', ...extra });
  const woodBowl = (x, y, z, s = 1) => scan('wooden_bowl_01', x, y, z, (x * 7.3 + z * 3.1) % 6.28, s);   // turned wooden bowl, 0.31 m at s = 1
  // eucalyptus stems with small round sage leaves, for a vase whose mouth is at (x, y, z); awayX ±1 keeps them off a wall
  function eucalyptus(x, y, z, awayX = 0) {
    const disc = new THREE.CircleGeometry(0.026, 8);
    for (let k = 0; k < 6; k++) {
      const az = k * 1.05 + rnd() * 0.5, lean = 0.15 + rnd() * 0.3, L = 0.45 + rnd() * 0.25;
      const sx = awayX ? awayX * Math.abs(Math.sin(az)) : Math.sin(az);
      const tip = [x + sx * L * lean * 1.6, y + L, z + Math.cos(az) * L * lean * 1.6];
      const mid = [x + sx * L * lean * 0.5, y + L * 0.55, z + Math.cos(az) * L * lean * 0.5];
      tube([[x, y - 0.1, z], mid, tip], 0.0035, K.sage, 12, 4);
      for (let i = 0; i < 9; i++) {
        const t = 0.35 + (i / 9) * 0.65, q = t < 0.55 ? t / 0.55 : (t - 0.55) / 0.45;
        const p0 = t < 0.55 ? [x, y, z] : mid, p1 = t < 0.55 ? mid : tip;
        const g = disc.clone();
        g.rotateY(rnd() * 6.28); g.rotateX((rnd() - 0.5) * 1.6);
        g.translate(p0[0] + (p1[0] - p0[0]) * q + (rnd() - 0.5) * 0.03, p0[1] + (p1[1] - p0[1]) * q, p0[2] + (p1[2] - p0[2]) * q + (rnd() - 0.5) * 0.03);
        add(g, K.sage, { collide: false, uv: false, shadow: false });
      }
    }
  }
  // turned vessels
  const vase = (x, y, z, r, h, mat = K.glaze) => lathe(x, y, z, [[0, 0], [r * 0.6, 0], [r * 0.95, h * 0.2], [r, h * 0.5], [r * 0.7, h * 0.85], [r * 0.45, h * 0.95], [r * 0.5, h], [0, h]], mat);
  const bowl = (x, y, z, r, h, mat = K.glaze) => lathe(x, y, z, [[0, 0], [r * 0.5, 0], [r * 0.85, h * 0.4], [r, h], [r * 0.94, h], [r * 0.78, h * 0.45], [0, h * 0.25]], mat);
  const candle = (x, y, z) => { rod(x, z, y, y + 0.09, 0.035, K.ceramic, 16); ball(x, y + 0.105, z, 0.008, K.glow, 6); };
  // stack of a few books lying flat
  function bookStack(x, y, z, n = 3, along = 'x') {
    let h = y;
    for (let i = 0; i < n; i++) {
      const l = 0.26 - i * 0.03, w = 0.19 - i * 0.015, t = 0.03 + rnd() * 0.015;
      if (along === 'x') books(x - l / 2, x + l / 2, h, t, z - w / 2, z + w / 2); else books(x - w / 2, x + w / 2, h, t, z - l / 2, z + l / 2);
      h += t;
    }
    return h;
  }
  // built-in cupboard run: `map(a0, a1, d0, d1)` → [x0, x1, z0, z1] turns along-run/depth into the room;
  // bays: [width, 'hang' | 'shelf' | 'door']
  function closet(map, a0, bays, H = 2.6, depth = 0.6) {
    const P = (p0, p1, y0, y1, d0, d1, mat) => { const [x0, x1, z0, z1] = map(p0, p1, d0, d1); return D(x0, x1, y0, y1, z0, z1, mat); };
    const a1 = bays.reduce((s, [w]) => s + w, a0);
    P(a0, a1, 0, 0.08, 0, depth - 0.05, K.black);
    P(a0, a1, 0.08, 0.1, 0, depth, K.oakLight);
    P(a0, a1, H - 0.03, H, 0, depth, K.oakLight);
    P(a0, a1, 0.1, H - 0.03, 0, 0.02, K.oakLight);
    P(a0, a1, H, WT, 0, depth, M.plaster);                                         // bulkhead to the ceiling
    let a = a0;
    for (const [w, kind] of bays) {
      P(a, a + 0.02, 0.08, H, 0, depth, K.oakLight);
      const i0 = a + 0.02, i1 = a + w;
      if (kind === 'door') {
        for (const [q0, q1] of [[i0, (i0 + i1) / 2], [(i0 + i1) / 2, i1]]) P(q0 + 0.002, q1 - 0.002, 0.1, H - 0.03, depth - 0.02, depth, K.oakLight);
        P(i0, i1, 0.1, H - 0.03, depth - 0.022, depth - 0.02, K.black);
      } else {
        P(i0 + 0.02, i1 - 0.02, H - 0.06, H - 0.045, depth - 0.07, depth - 0.05, K.glow);   // LED line under the top
        if (kind === 'hang') {
          P(i0, i1, 2.2, 2.215, depth / 2 - 0.008, depth / 2 + 0.008, K.bronze);
          P(i0, i1, 2.24, 2.265, 0.02, depth, K.oakLight);
          for (let g = i0 + 0.05; g < i1 - 0.05; g += 0.055 + rnd() * 0.02) P(g, g + 0.026, 1.0 + rnd() * 0.3, 2.17, 0.08, depth - 0.06, K.clothes);
          P(i0 + 0.01, i1 - 0.01, 0.12, H - 0.04, depth - 0.012, depth - 0.006, M.glass);
          for (const q of [i0, i1 - 0.035]) P(q, q + 0.035, 0.1, H - 0.03, depth - 0.02, depth, K.oakLight);
          P(i0, i1, 0.1, 0.14, depth - 0.02, depth, K.oakLight);
          P(i0, i1, H - 0.07, H - 0.03, depth - 0.02, depth, K.oakLight);
        } else {
          const ys = [0.42, 0.8, 1.18, 1.56, 1.94, 2.3];
          for (const y of ys) P(i0, i1, y, y + 0.025, 0.02, depth - 0.03, K.oakLight);
          const fab = [K.sand, K.ecru, K.olive, K.sand, K.rugDark];
          ys.slice(0, 5).forEach((y, j) => {
            if (j === 0) { for (let s = i0 + 0.06; s < i1 - 0.2; s += 0.24) P(s, s + 0.16, y + 0.025, y + 0.12, 0.12, 0.42, j % 2 ? K.black : K.glaze); return; }
            let s = i0 + 0.05;
            while (s < i1 - 0.3) { const sw = 0.28 + rnd() * 0.05, mat = fab[(j + Math.floor(s * 7)) % fab.length]; P(s, s + sw, y + 0.025, y + 0.11 + rnd() * 0.07, 0.1, depth - 0.1, mat); s += sw + 0.06; }
          });
        }
      }
      a += w;
    }
    P(a1 - 0.02, a1, 0.08, H, 0, depth, K.oakLight);
    const [x0, x1, z0, z1] = map(a0, a1, 0, depth);
    block(x0, x1, z0, z1, H);
  }

  // ───────── floors: oak herringbone through the flat, warm stone in the wet rooms ─────────
  {
    const floor = (x0, x1, z0, z1, mat) => B(x0, x1, 0, 0.006, z0, z1, mat, FLAT);
    for (const r of [
      [8.6, 17.5, 2.35, 8.1], [17.5, 20.5, 2.35, 5.5], [12.65, 20.5, 0.2, 2.35],     // salon
      [13.45, 17.0, 8.1, 9.0],                                                       // hall
      [4.07, 8.2, 0.2, 6.35], [2.25, 8.6, 6.35, 8.95],                               // kitchen, corridor
      [0.15, 3.8, 2.85, 6.9], [0.15, 3.75, 8.95, 14.85], [3.75, 8.35, 12.1, 14.85], // study, bedroom, wardrobe
      [17.5, 20.5, 5.5, 7.35],                                                       // wardrobe by the salon
      [9.4, 11.6, 2.25, 2.35], [20.5, 20.675, 3.3, 4.3], [3.935, 4.07, 0.5, 1.4],    // balcony door reveals
      [0.6, 1.6, 2.7, 2.85], [0.55, 1.5, 14.85, 15.025], [4.1, 5.0, 14.85, 15.025],
    ]) floor(...r, K.oakFloor);
    for (const r of [[0.15, 2.25, 6.9, 8.95], [3.75, 8.35, 8.95, 11.95], [18.35, 20.5, 7.35, 9.0]]) floor(...r, K.stoneFloor);
    // the convector grilles, back on top of the new floor
    for (const [x0, x1, z0, z1] of [[4.55, 7.85, 0.28, 0.54], [13.0, 16.3, 0.28, 0.54], [16.8, 20.45, 0.28, 0.54], [20.16, 20.42, 0.25, 2.9], [20.16, 20.42, 4.6, 5.2],
      [0.23, 0.49, 3.45, 6.05], [0.23, 0.49, 10.25, 14.8], [1.85, 3.35, 2.93, 3.19], [1.7, 3.4, 14.51, 14.77], [6.25, 7.65, 14.51, 14.77]]) D(x0, x1, 0.006, 0.0075, z0, z1, K.grille, FLAT);
  }

  // ───────── salon: lounge in the glazed corner, dining by the kitchen wall, a reading corner ─────────
  {
    // lounge: sand modular L facing the corner view, two bouclé barrel chairs, travertine tables, wool rug
    rug(15.6, 19.1, 1.1, 3.7);
    sofa(15.4, 18.8, 3.2, 4.2, K.sand, { arms: [false, true] });
    D(15.46, 16.34, 0, 0.08, 1.86, 3.2, K.black);                                   // chaise, open end to the north
    RD(15.4, 16.4, 0.08, 0.3, 1.8, 3.25, 0.05, K.sand);
    RD(15.41, 16.39, 0.28, 0.44, 1.81, 3.22, 0.07, K.sand);
    block(15.4, 16.4, 1.8, 3.2, 0.5);
    RD(15.43, 16.37, 0.44, 0.47, 2.2, 2.7, 0.015, K.ecru);                       // ecru throw over the chaise
    RD(15.38, 15.42, 0.18, 0.47, 2.2, 2.7, 0.01, K.ecru);
    cushion(15.85, 0.44, 3.72, 0.46, 0.46, K.olive, Math.PI);
    cushion(16.35, 0.44, 3.74, 0.42, 0.42, K.ecru, Math.PI, 0.3);
    cushion(17.95, 0.44, 3.72, 0.48, 0.46, K.terracotta, Math.PI);
    cushion(18.36, 0.44, 3.74, 0.42, 0.42, K.sand, Math.PI, 0.3);
    // round marble coffee table on a black steel base, 1.1 m across, top at 0.415
    scan('coffee_table_round_01', 17.6, 0, 2.3, 0.3, 0.846, { look: { '*': { color: '#f6efe4' } } });
    block(17.05, 18.15, 1.75, 2.85, 0.415);
    lathe(18.35, 0, 1.4, [[0, 0.006], [0.27, 0.006], [0.29, 0.03], [0.3, 0.42], [0, 0.42]], K.walnut, 32, { collide: true });
    woodBowl(17.35, 0.415, 2.15);
    bookStack(17.85, 0.415, 2.45, 2);
    candle(18.3, 0.42, 1.35);
    // two cognac leather mid-century lounge chairs (scan scaled to 0.86 × 1.01 m, 0.99 m tall) facing the sofa
    for (const [x, z, yaw] of [[17.6, 1.0, 0], [19.2, 2.05, -1.42]]) {
      scan('mid_century_lounge_chair', x, 0, z, yaw, 0.85);
      piece(x, z, yaw).block(-0.43, 0.43, -0.5, 0.5, 0.9);
    }
    arcLamp(15.0, 4.0, 16.95, 2.55, 2.05);
    oliveTree(16.55, 1.05, 0.7, 0, K.travertine);                                   // olive by the mullion between the windows

    // reading corner: walnut display shelf on the loggia wall, olive armchair and footstool, a fig
    {
      const x0 = 12.65, x1 = 13.02, z0 = 0.45, z1 = 2.25;
      D(x0, x1, 0, 0.08, z0 + 0.02, z1 - 0.02, K.black);
      D(x0, x0 + 0.02, 0.08, 2.4, z0, z1, K.walnut);
      for (const z of [z0, z1 - 0.03]) D(x0, x1, 0, 2.4, z, z + 0.03, K.walnut);
      for (const y of [0.08, 0.47, 0.86, 1.25, 1.64, 2.03, 2.37]) {
        D(x0, x1, y, y + 0.03, z0, z1, K.walnut);
        if (y > 0.1 && y < 2.3) D(x1 - 0.04, x1 - 0.025, y - 0.006, y, z0 + 0.04, z1 - 0.04, K.glow);   // LED under each shelf
      }
      block(x0, x1, z0, z1, 2.4);
      books(x0 + 0.06, x1 - 0.06, 0.5, 0.27, 0.55, 1.05);
      woodBowl(12.84, 0.5, 1.75, 0.8);
      const decanter = (z, h) => {
        lathe(12.84, 0.89, z, [[0, 0], [0.06, 0], [0.07, 0.02], [0.07, h * 0.6], [0.04, h * 0.75], [0.018, h * 0.85], [0.018, h], [0, h]], M.glass);
        lathe(12.84, 0.895, z, [[0, 0], [0.062, 0], [0.062, h * 0.35], [0, h * 0.35]], K.amber, 20);
      };
      decanter(0.75, 0.3); decanter(0.98, 0.25);
      for (const z of [1.25, 1.38]) rod(12.84, z, 0.89, 0.98, 0.035, M.glass, 16);
      books(x0 + 0.08, x1 - 0.05, 1.28, 0.24, 1.35, 2.05);
      scan('ceramic_vase_03', 12.84, 1.28, 0.75, 0.3, 0.72);              // tall square white vase, 0.30 m
      scan('ceramic_vase_04', 12.84, 1.67, 1.6, 2.2, 1.0);               // white jug vase, 0.34 m
      bookStack(12.84, 1.67, 0.85, 3, 'z');
      books(x0 + 0.06, x1 - 0.06, 2.06, 0.26, 0.6, 1.3);
      // leather and oak lounge armchair (0.82 × 0.99 m), set 7 cm further back than the old one: the scan is deeper
      scan('modern_arm_chair_01', 13.7, 0, 1.35, (3 * Math.PI) / 4, 1.0);
      piece(13.7, 1.35, (3 * Math.PI) / 4).block(-0.41, 0.41, -0.5, 0.5, 0.9);
      lathe(14.25, 0, 0.8, [[0, 0.006], [0.2, 0.006], [0.24, 0.05], [0.25, 0.34], [0.22, 0.4], [0, 0.41]], K.olive, 32);
      tallPlant(13.0, 2.8, Math.PI, 1.3, { x0: 12.6, x1: 13.6, z0: 2.4, z1: 3.4 });   // clear of the loggia wall end and the shelf
    }

    // dining for eight: walnut table along the kitchen wall axis, ecru chairs, linear pendant, sideboard
    {
      const tx0 = 10.4, tx1 = 11.5, tz0 = 4.15, tz1 = 6.75, tc = (tz0 + tz1) / 2;
      RD(tx0, tx1, 0.715, 0.755, tz0, tz1, 0.012, K.walnut);
      for (const z of [4.6, 6.2]) D(10.62, 11.28, 0, 0.715, z, z + 0.1, K.walnut);
      D(10.92, 10.98, 0.12, 0.2, 4.7, 6.2, K.walnut);
      for (let i = 0; i < 4; i++) {
        const z = tz0 + 0.37 + i * 0.62;
        scan('dining_chair_02', tx0 - 0.3, 0, z, Math.PI / 2, 0.95);        // tufted leather chair, 0.41 × 0.55 m, 0.93 m tall
        scan('dining_chair_02', tx1 + 0.3, 0, z, -Math.PI / 2, 0.95);
      }
      block(tx0 - 0.56, tx1 + 0.56, tz0, tz1, 0.9);
      woodBowl(10.95, 0.755, tc, 1.25);
      for (const z of [tc - 0.4, tc + 0.4]) { rod(10.95, z, 0.755, 0.83, 0.025, K.bronze, 12); candle(10.95, 0.83, z); }
      // linear pendant 0.75 m over the top
      D(10.93, 10.97, 1.5, 1.545, tc - 0.9, tc + 0.9, K.bronze);
      D(10.935, 10.965, 1.497, 1.5, tc - 0.88, tc + 0.88, K.glow);
      for (const z of [tc - 0.7, tc + 0.7]) { rod(10.95, z, 1.545, WT, 0.007, K.black, 6); D(10.92, 10.98, WT - 0.015, WT, z - 0.05, z + 0.05, K.bronze); }
      const lamp = new THREE.PointLight('#ffcf98', 0.8, 4, 2);
      lamp.position.set(10.95, 1.35, tc);
      root.add(lamp);
      // walnut sideboard on the kitchen wall with a travertine top, the painting above
      D(8.6, 9.04, 0, 0.1, 4.4, 6.5, K.black);
      D(8.6, 9.1, 0.1, 0.8, 4.35, 6.55, K.walnut);
      for (const z of [4.9, 5.45, 6.0]) D(9.1, 9.104, 0.13, 0.77, z - 0.002, z + 0.002, K.black);
      D(8.6, 9.12, 0.8, 0.83, 4.33, 6.57, K.travertine);
      block(8.6, 9.12, 4.33, 6.57, 0.83);
      scan('ceramic_vase_01', 8.86, 0.83, 4.85, 0.5, 0.8);               // white bottle vase, mouth at 1.15
      eucalyptus(8.86, 1.14, 4.85, 1);
      bookStack(8.86, 0.83, 6.0, 2, 'z');
      bowl(8.86, 0.89, 6.0, 0.12, 0.07);
      art('+x', 8.6, 5.45, 1.92, 1.5, 1.2, 'painting', K.walnut, 0.04, 0.02);
    }

    // media wall on the solid south wall: floating walnut console with a fluted front, slim TV
    {
      // fluted walnut media cabinet (scan, 2.44 × 0.52 m, 0.68 m tall) against the wall, centred under the TV
      scan('modern_wooden_cabinet', 10.95, 0, 7.83, Math.PI, 1.0);
      block(9.73, 12.17, 7.57, 8.1, 0.68);
      D(10.225, 11.675, 1.0, 1.83, 8.07, 8.1, K.black);
      D(10.235, 11.665, 1.01, 1.82, 8.066, 8.07, K.screen);
      scan('ceramic_vase_02', 9.95, 0.68, 7.85, 0.8, 0.85);               // white jar, 0.26 m
      bookStack(11.95, 0.68, 7.85, 3);
    }

    // linen at the sides of the big windows, clear of the corner
    curtain(13.08, 13.6, 0.34, 'x');
    curtain(16.05, 17.05, 0.34, 'x');
    curtain(2.55, 3.24, 20.4, 'z');
  }

  // ───────── kitchen: quartzite island, wall of light-oak columns, graphite run under a floating shelf ─────────
  {
    // graphite base run on the west wall, quartzite top and splashback, handleless
    const x0 = 4.07, x1 = 4.69, z0 = 3.15, z1 = 6.3;
    D(x0, x1 - 0.06, 0, 0.1, z0, z1, K.black);
    D(x0, x1, 0.1, 0.86, z0, z1, K.graphite);
    D(x1, x1 + 0.003, 0.76, 0.8, z0, z1, K.black);                                   // grip channel
    for (let z = z0 + 0.6; z < z1 - 0.1; z += 0.6) D(x1, x1 + 0.003, 0.1, 0.76, z - 0.002, z + 0.002, K.black);
    D(x1, x1 + 0.003, 0.43, 0.434, z0, z1, K.black);
    D(x0, x1 + 0.02, 0.86, 0.9, z0, z1, K.quartzite);
    D(x0, x0 + 0.02, 0.9, 1.5, z0, z1, K.quartzite);
    D(4.18, 4.6, 0.9, 0.905, 4.25, 4.95, K.screen);                                  // induction hob
    D(x0, x0 + 0.26, 1.5, 1.54, 3.3, 5.3, K.oakLight);                               // floating shelf
    D(x0 + 0.2, x0 + 0.23, 1.494, 1.5, 3.35, 5.25, K.glow);                          // light under it
    block(x0, x1 + 0.02, z0, z1, 0.9);
    D(4.09, 4.12, 0.9, 1.28, 3.45, 3.8, K.oakLight);                                 // a board against the splashback
    vase(4.36, 0.9, 5.75, 0.07, 0.17, K.ceramic);
    for (const [dx, dz] of [[0, 0], [0.02, 0.015], [-0.015, 0.02]]) rod(4.36 + dx, 5.75 + dz, 1.0, 1.32, 0.005, K.walnut, 5);
    scan('ceramic_vase_03', 4.2, 1.54, 3.6, 0.2, 0.53); bowl(4.22, 1.54, 4.9, 0.1, 0.06, K.ceramic);

    // tall light-oak columns on the east wall: fridge, ovens, pantry, glass-door wine fridge
    const c0 = 7.6, c1 = 8.2, cz0 = 3.5, cz1 = 6.3;
    D(c0 + 0.05, c1, 0, 0.1, cz0, cz1, K.black);
    D(c0, c1, 0.1, 2.7, cz0, 5.7, K.oakLight);
    D(c0, c1, 0.1, 0.12, 5.7, cz1, K.oakLight); D(c0, c1, 1.88, 2.7, 5.7, cz1, K.oakLight);
    D(c0, c1, 0.12, 1.88, 5.7, 5.72, K.oakLight); D(c0, c1, 0.12, 1.88, 6.28, cz1, K.oakLight);
    D(c0, c1, 2.7, WT, cz0, cz1, M.plaster);
    for (const z of [4.1, 4.7, 5.3, 5.7]) D(c0 - 0.003, c0, 0.1, 2.7, z - 0.002, z + 0.002, K.black);
    D(c0 - 0.003, c0, 2.0, 2.004, cz0, cz1, K.black);
    D(c0 - 0.004, c0, 0.95, 1.55, 4.76, 5.24, K.screen); D(c0 - 0.004, c0, 1.6, 1.95, 4.76, 5.24, K.screen);
    D(c0 - 0.012, c0 - 0.004, 1.5, 1.515, 4.8, 5.2, K.bronze);
    D(7.88, c1, 0.12, 1.88, 5.72, 6.28, K.black);                                     // wine fridge: dark inside, lit, bottles
    for (let y = 0.3; y < 1.8; y += 0.26) {
      D(7.62, 7.88, y - 0.01, y, 5.72, 6.28, K.oakLight);
      for (const z of [5.79, 5.93, 6.07, 6.21]) {
        const g = new THREE.CylinderGeometry(0.035, 0.035, 0.24, 10);
        g.rotateZ(Math.PI / 2); g.translate(7.76, y + 0.036, z);
        add(g, K.black, NO);
      }
    }
    D(7.62, 7.64, 1.855, 1.87, 5.73, 6.27, K.glow);
    D(c0 - 0.008, c0 + 0.002, 0.12, 1.88, 5.72, 6.28, M.glass, NO);
    block(c0, c1, cz0, cz1, 2.7);

    // quartzite island with waterfall ends, sink and bronze tap, 0.3 m overhang for three stools
    const i0 = 5.0, i1 = 7.8, iz0 = 1.45, iz1 = 2.55;
    D(i0, i1, 0.86, 0.92, iz0, iz1, K.quartzite);
    D(i0, i0 + 0.05, 0, 0.86, iz0, iz1, K.quartzite); D(i1 - 0.05, i1, 0, 0.86, iz0, iz1, K.quartzite);
    D(i0 + 0.05, i1 - 0.05, 0.1, 0.86, iz0, iz1 - 0.32, K.graphite);
    D(i0 + 0.05, i1 - 0.05, 0, 0.1, iz0 + 0.05, iz1 - 0.37, K.black);
    for (let x = i0 + 0.65; x < i1 - 0.2; x += 0.6) D(x - 0.002, x + 0.002, 0.1, 0.84, iz0 - 0.003, iz0, K.black);
    D(5.95, 6.65, 0.92, 0.922, 1.58, 2.0, K.screen);
    rod(6.3, 1.54, 0.92, 1.22, 0.014, K.bronze, 12);
    D(6.287, 6.313, 1.19, 1.215, 1.54, 1.76, K.bronze);
    block(i0, i1, iz0, iz1, 0.92);
    for (const x of [5.65, 6.4, 7.15]) scan('bar_chair_round_01', x, 0, 2.9, Math.PI, 0.9);   // round wooden counter stools, seat 0.68
    woodBowl(5.45, 0.92, 1.95, 1.05);
    for (const [dx, dz] of [[0, 0], [0.07, 0.04], [-0.05, 0.06], [0.02, -0.07]]) ball(5.45 + dx, 0.99, 1.95 + dz, 0.04, M.yellow, 12);
    D(6.85, 7.3, 0.92, 0.94, 2.1, 2.35, K.oakLight);
    lathe(7.45, 0.92, 1.85, [[0, 0], [0.06, 0], [0.065, 0.12], [0.03, 0.2], [0.025, 0.26], [0, 0.26]], M.glass, 20);
    // two opal-glass globe pendants (scan, 0.43 m globe, 0.95 m drop from the ceiling), glass lit warm
    for (const x of [5.95, 6.85]) scan('modern_ceiling_lamp_01', x, WT - 0.952, 2.0, 0, 1.0, {
      look: { modern_ceiling_lamp_01_glass: { emissive: '#ffd6a0', emissiveIntensity: 0.55, glowMap: true } } });
  }

  // ───────── study / guest room ─────────
  {
    // walnut desk facing the west window, sand chair, bronze desk lamp
    D(0.6, 1.25, 0.72, 0.75, 4.05, 5.45, K.walnut);
    for (const z of [4.07, 5.39]) D(0.62, 1.23, 0, 0.72, z, z + 0.04, K.walnut);
    D(0.64, 1.22, 0.6, 0.72, 4.11, 4.6, K.walnut);
    block(0.6, 1.25, 4.05, 5.45, 0.75);
    scan('dining_chair_02', 1.62, 0, 4.75, -Math.PI / 2, 0.95);
    // architect's arm lamp (scan at 0.8: 0.64 m tall), its orange enamel muted toward terracotta
    scan('desk_lamp_arm_01', 0.85, 0.75, 4.38, 0, 0.8, { look: { desk_lamp_arm_01: { color: '#c2a690' } } });
    bookStack(0.85, 0.75, 5.15, 2, 'z');
    lathe(0.9, 0.75, 4.75, [[0, 0], [0.06, 0], [0.07, 0.1], [0, 0.1]], K.ceramic, 20);
    placeModel(kit, 'calathea_orbifolia_01', { x: 0.9, y: 0.84, z: 4.75, yaw: 0.6, scale: 0.85, keep: ['calathea_orbifolia_01_d'], center: true,
      footprint: { x0: 0.62, x1: 1.23, z0: 4.5, z1: 5.0 } });   // a small calathea in the desk pot
    // floor-to-ceiling walnut shelving with books on the east wall
    {
      const x0 = 3.42, x1 = 3.8, z0 = 3.05, z1 = 5.75;
      for (const z of [z0, 3.95, 4.85, z1 - 0.025]) D(x0, x1, 0, WT, z, z + 0.025, K.walnut);
      const ys = [0.06, 0.42, 0.8, 1.18, 1.56, 1.94, 2.32, 2.7];
      for (const y of ys) D(x0, x1, y - 0.06 * (y === 0.06), y + 0.025, z0, z1, K.walnut);
      for (const [b0, b1] of [[z0 + 0.025, 3.95], [3.975, 4.85], [4.875, z1 - 0.025]]) {
        ys.slice(0, -1).forEach((y, j) => {
          const r = rnd();
          if (r < 0.62) { const l = 0.35 + rnd() * 0.45, s = b0 + 0.02 + rnd() * (b1 - b0 - l - 0.04); books(x0 + 0.08, x1 - 0.02, y + 0.025, 0.2 + rnd() * 0.1, s, s + Math.min(l, b1 - b0 - 0.04)); }
          else if (r < 0.78) bookStack(3.62, y + 0.025, (b0 + b1) / 2 + 0.15, 3, 'z');
          else if (j > 0 && r < 0.9) vase(3.62, y + 0.025, (b0 + b1) / 2, 0.07, 0.2 + rnd() * 0.1, rnd() < 0.5 ? K.glaze : K.ceramic);
        });
      }
      block(x0, x1, z0, z1, WT);
    }
    // olive sofa bed against the south wall, throw and cushions
    sofa(0.55, 2.45, 5.88, 6.73, K.olive);
    RD(2.27, 2.47, 0.6, 0.64, 5.95, 6.6, 0.015, K.ecru);
    RD(2.43, 2.47, 0.3, 0.62, 5.95, 6.6, 0.01, K.ecru);
    cushion(1.0, 0.44, 6.25, 0.42, 0.42, K.terracotta, Math.PI);
    cushion(1.48, 0.44, 6.27, 0.4, 0.4, K.sand, Math.PI, 0.3);
    rug(1.0, 3.2, 3.8, 5.6, K.rugDark);
    curtain(3.45, 3.95, 0.3, 'z');
    curtain(5.55, 6.05, 0.3, 'z');
    curtain(2.95, 3.5, 2.95, 'x');
  }

  // ───────── laundry: washer and dryer stacked in a tall unit, a worktop ─────────
  {
    D(0.15, 0.8, 0, 0.1, 6.95, 7.65, K.black);
    for (const [y0, y1] of [[0.1, 0.93], [0.95, 1.78]]) {
      RD(0.17, 0.78, y0, y1, 6.98, 7.62, 0.03, K.ceramic);
      const door = new THREE.CylinderGeometry(0.19, 0.19, 0.03, 32); door.rotateZ(Math.PI / 2); door.translate(0.79, (y0 + y1) / 2 - 0.04, 7.3);
      add(door, K.screen, NO);
      const ring = new THREE.TorusGeometry(0.2, 0.018, 8, 40); ring.rotateY(Math.PI / 2); ring.translate(0.8, (y0 + y1) / 2 - 0.04, 7.3);
      add(ring, K.ceramic, NO);
    }
    D(0.15, 0.8, 1.8, 2.6, 6.95, 7.65, K.oakLight);
    D(0.15, 0.8, 0, 2.6, 7.65, 8.33, K.oakLight);
    D(0.8, 0.803, 0.1, 2.6, 7.99, 7.994, K.black);
    D(0.15, 0.8, 2.6, WT, 6.95, 8.33, M.plaster);
    block(0.15, 0.8, 6.95, 8.33, 2.6);
    D(0.8, 2.22, 0, 0.1, 8.38, 8.95, K.black);
    D(0.8, 2.22, 0.1, 0.86, 8.35, 8.95, K.graphite);
    D(0.8, 2.22, 0.86, 0.9, 8.33, 8.95, K.quartzite);
    block(0.8, 2.22, 8.33, 8.95, 0.9);
    lathe(1.25, 0.9, 8.66, [[0, 0], [0.15, 0], [0.18, 0.22], [0, 0.22]], M.wicker, 24);
    RD(1.65, 2.0, 0.9, 0.97, 8.5, 8.85, 0.02, K.ecru); RD(1.67, 1.98, 0.97, 1.03, 8.52, 8.83, 0.02, K.sand);
  }

  // ───────── corridor as a gallery: framed prints washed with light, a runner ─────────
  {
    rug(4.9, 7.9, 7.55, 8.35, K.rugDark);
    art('-z', 8.95, 3.875, 1.55, 0.5, 0.67, 'p1');
    art('-z', 8.95, 5.9, 1.55, 0.6, 0.8, 'p2');
    art('-z', 8.95, 6.8, 1.55, 0.6, 0.8, 'p3');
    art('-z', 8.95, 7.7, 1.55, 0.6, 0.8, 'p4');
    D(3.5, 8.15, WT - 0.015, WT, 8.86, 8.885, K.glow, FLAT);
  }

  // ───────── hall: stone console, round mirror, lamp ─────────
  {
    D(15.25, 15.3, 0, 0.8, 8.65, 8.99, K.travertine); D(16.6, 16.65, 0, 0.8, 8.65, 8.99, K.travertine);
    D(15.25, 16.65, 0.8, 0.85, 8.64, 9.0, K.travertine);
    block(15.25, 16.65, 8.64, 9.0, 0.85);
    roundMirror('-z', 9.0, 15.95, 1.62, 0.45);
    tableLamp(16.35, 0.85, 8.82, 0.9);
    woodBowl(15.6, 0.85, 8.82, 0.8);
  }

  // ───────── master bedroom: bed facing the west window against a full-wall upholstered headboard ─────────
  {
    for (let i = 0; i < 6; i++) { const z0 = 9.12 + i * 0.593; RD(3.53, 3.65, 0, 1.2, z0 + 0.004, z0 + 0.589, 0.035, K.sand); }
    D(1.5, 3.4, 0, 0.1, 10.85, 12.55, K.black);
    RD(1.33, 3.53, 0.1, 0.4, 10.7, 12.7, 0.06, K.sand);
    RD(1.43, 3.5, 0.36, 0.56, 10.78, 12.62, 0.06, K.bedding);                        // mattress
    RD(1.4, 3.05, 0.52, 0.63, 10.75, 12.65, 0.07, K.bedding);                        // duvet
    RD(2.85, 3.18, 0.58, 0.67, 10.77, 12.63, 0.05, K.bedding);                       // its folded top
    for (const z of [11.2, 12.2]) { cushion(3.33, 0.56, z, 0.62, 0.52, K.sand, -Math.PI / 2, 0.3); cushion(3.12, 0.6, z + (z < 12 ? 0.1 : -0.1), 0.5, 0.36, K.bedding, -Math.PI / 2, 0.22); }
    RD(1.42, 2.0, 0.63, 0.66, 10.72, 12.68, 0.015, K.terracotta);                   // terracotta throw at the foot
    for (const z of [10.68, 12.68]) RD(1.42, 2.0, 0.3, 0.65, z, z + 0.04, 0.01, K.terracotta);
    block(1.33, 3.53, 10.7, 12.7, 0.67);
    RD(3.21, 3.53, 0.3, 0.55, 10.2, 10.64, 0.015, K.walnut, { collide: true });     // floating nightstand
    D(3.208, 3.21, 0.42, 0.424, 10.22, 10.62, K.black);
    tableLamp(3.37, 0.55, 10.42, 0.85);
    D(3.62, 3.65, 1.38, 1.52, 12.5, 12.56, K.bronze);                               // reading sconce on the other side
    D(3.46, 3.62, 1.47, 1.49, 12.52, 12.54, K.bronze);
    lathe(3.45, 1.32, 12.53, [[0, 0], [0.06, 0], [0.035, 0.14], [0, 0.14]], K.bronze, 16);
    rod(3.45, 12.53, 1.318, 1.32, 0.055, K.glow, 16);
    const bedLight = new THREE.PointLight('#ffc98f', 0.35, 3, 2);
    bedLight.position.set(3.3, 0.95, 10.42);
    root.add(bedLight);
    // bouclé bench at the foot, rug, diptych over the bed, strelitzia in the corner
    for (const [x, z] of [[0.9, 11.05], [1.2, 11.05], [0.9, 12.35], [1.2, 12.35]]) rod(x, z, 0, 0.14, 0.016, K.walnut, 8);
    RD(0.85, 1.25, 0.14, 0.45, 11.0, 12.4, 0.05, K.ecru);
    rug(0.85, 3.25, 10.2, 13.2);
    art('-x', 3.65, 11.32, 1.85, 0.55, 0.65, 'dip1', K.oakLight);
    art('-x', 3.65, 12.08, 1.85, 0.55, 0.65, 'dip2', K.oakLight);
    tallPlant(0.75, 9.68, Math.PI / 2, 1.15, { x0: 0.2, x1: 1.45, z0: 9.15, z1: 10.2 }); // off the west wall, short of the window
    curtain(10.25, 10.85, 0.3, 'z');
    curtain(14.2, 14.8, 0.3, 'z');
    curtain(3.0, 3.6, 14.74, 'x');
  }

  // ───────── master bath: travertine walls, freestanding tub, walk-in shower, double floating vanity ─────────
  {
    D(3.75, 3.77, 0, 2.4, 9.1, 11.95, K.travWall); D(8.33, 8.35, 0, 2.4, 9.1, 11.95, K.travWall);
    D(3.75, 8.35, 0, 2.4, 11.93, 11.95, K.travWall);
    D(3.75, 4.3, 0, 2.4, 9.1, 9.12, K.travWall); D(5.2, 8.35, 0, 2.4, 9.1, 9.12, K.travWall);
    // oval freestanding tub, a floor-standing bronze filler
    {
      const g = new THREE.LatheGeometry([[0, 0], [0.3, 0], [0.36, 0.04], [0.395, 0.25], [0.41, 0.6], [0.38, 0.6], [0.36, 0.3], [0.3, 0.1], [0, 0.1]].map(([a, b]) => new THREE.Vector2(a, b)), 48);
      g.scale(1, 1, 2.125); g.translate(4.35, 0.006, 10.85);
      add(g, K.ceramic, { collide: false, uv: false });
      block(3.95, 4.75, 10.0, 11.7, 0.6);
      rod(4.98, 10.45, 0, 0.95, 0.018, K.bronze, 12);
      D(4.7, 4.98, 0.92, 0.945, 10.44, 10.46, K.bronze);
    }
    // walnut stool with rolled towels and a candle by the tub
    lathe(4.05, 0, 9.5, [[0, 0.006], [0.15, 0.006], [0.12, 0.2], [0.15, 0.42], [0, 0.42]], K.walnut, 24);
    for (const [y, z] of [[0.47, 9.45], [0.47, 9.56], [0.555, 9.505]]) { const g = new THREE.CylinderGeometry(0.05, 0.05, 0.26, 16); g.rotateZ(Math.PI / 2); g.translate(4.03, y, z); add(g, K.ecru, NO); }
    candle(4.15, 0.6, 9.62);
    // walk-in shower in the north-east corner: one pane in a black profile, rain head, linear drain
    D(7.15, 8.33, 0.01, 2.1, 10.1, 10.11, M.glass, { collide: true });
    D(7.13, 8.33, 0.006, 0.02, 10.09, 10.12, K.black);
    D(8.3, 8.33, 0, 2.12, 10.08, 10.13, K.black);
    D(7.13, 7.15, 0.006, 2.12, 10.095, 10.115, K.black);
    D(7.13, 8.33, 2.1, 2.12, 10.095, 10.115, K.black);
    D(6.85, 8.25, 0.006, 0.009, 9.22, 9.28, K.black);
    D(7.4, 7.75, 2.36, 2.38, 9.4, 9.75, K.black);
    D(7.56, 7.59, 2.38, 2.41, 9.12, 9.6, K.black);
    D(7.5, 7.65, 1.0, 1.15, 9.12, 9.13, K.black);
    // wall-hung WC with a bronze flush plate
    RD(5.67, 6.03, 0.24, 0.42, 9.12, 9.68, 0.09, K.ceramic, { collide: true });
    RD(5.675, 6.025, 0.42, 0.44, 9.14, 9.67, 0.05, K.ceramic);
    D(5.76, 5.94, 1.0, 1.14, 9.12, 9.125, K.bronze);
    // floating walnut vanity, quartzite top, two vessel basins, backlit mirror
    RD(5.6, 7.4, 0.48, 0.76, 11.43, 11.93, 0.01, K.walnut);
    D(6.498, 6.502, 0.5, 0.74, 11.428, 11.43, K.black);
    D(5.58, 7.42, 0.76, 0.79, 11.41, 11.93, K.quartzite);
    block(5.58, 7.42, 11.41, 11.93, 0.95, 0.4);
    for (const x of [6.07, 6.93]) {
      lathe(x, 0.79, 11.66, [[0, 0], [0.1, 0], [0.17, 0.04], [0.2, 0.13], [0.19, 0.135], [0.16, 0.05], [0.09, 0.025], [0, 0.025]], K.ceramic, 32);
      D(x - 0.01, x + 0.01, 0.99, 1.01, 11.72, 11.93, K.bronze);
    }
    D(5.72, 7.28, 1.08, 1.92, 11.915, 11.925, K.glow);
    RD(5.75, 7.25, 1.1, 1.9, 11.89, 11.915, 0.04, K.mirror);
    lathe(5.75, 0.79, 11.6, [[0, 0], [0.035, 0], [0.04, 0.12], [0.012, 0.15], [0, 0.16]], K.glaze, 16);
    placeModel(kit, 'potted_plant_04', { x: 7.25, y: 0.79, z: 11.62, yaw: 0.4, footprint: { x0: 7.05, x1: 7.45, z0: 11.4, z1: 11.86 } });   // a haworthia in its pot
    // bronze towel ladder against the east wall
    for (const z of [11.25, 11.68]) D(8.25, 8.27, 0, 1.75, z, z + 0.02, K.bronze);
    for (const y of [0.5, 0.9, 1.3, 1.7]) D(8.25, 8.27, y, y + 0.02, 11.27, 11.68, K.bronze);
    RD(8.22, 8.3, 0.55, 0.93, 11.3, 11.65, 0.02, K.ecru);
  }

  // ───────── master wardrobe: L of oak and glass with lit bronze rails, a drawer island ─────────
  {
    closet((a0, a1, d0, d1) => [a0, a1, 12.1 + d0, 12.1 + d1], 3.75, [[0.95, 'shelf'], [1.05, 'hang'], [1.05, 'hang'], [0.95, 'shelf'], [0.6, 'door']]);
    closet((a0, a1, d0, d1) => [8.35 - d1, 8.35 - d0, a0, a1], 12.7, [[1.1, 'hang'], [1.05, 'shelf']]);
    D(5.34, 6.66, 0, 0.08, 13.69, 14.21, K.black);
    D(5.3, 6.7, 0.08, 0.87, 13.65, 14.25, K.walnut);
    for (const y of [0.34, 0.6]) for (const z of [13.648, 14.25]) D(5.32, 6.68, y, y + 0.004, z, z + 0.002, K.black);
    D(5.28, 6.72, 0.87, 0.9, 13.63, 14.27, K.quartzite);
    block(5.28, 6.72, 13.63, 14.27, 0.9);
    D(5.6, 5.95, 0.9, 0.915, 13.85, 14.05, K.black);
    scan('ceramic_vase_01', 6.35, 0.9, 13.95, 1.1, 0.6);
    lathe(7.25, 0, 13.7, [[0, 0.006], [0.18, 0.006], [0.22, 0.06], [0.22, 0.34], [0.18, 0.41], [0, 0.42]], K.ecru, 32);
    // a tall standing mirror leaning on the wall by the balcony door
    D(3.77, 3.81, 0.0, 1.8, 13.95, 14.55, K.black);
    D(3.81, 3.815, 0.03, 1.77, 13.98, 14.52, K.mirror);
  }

  // ───────── small bath: powder room in a darker stone ─────────
  {
    D(18.35, 20.5, 0, WT, 8.98, 9.0, K.accent);
    D(18.35, 18.37, 0, 2.4, 7.45, 8.98, K.accent);
    RD(18.37, 18.92, 0.24, 0.42, 8.17, 8.53, 0.09, K.ceramic, { collide: true });
    RD(18.39, 18.91, 0.42, 0.44, 8.175, 8.525, 0.05, K.ceramic);
    D(18.37, 18.375, 1.0, 1.14, 8.28, 8.42, K.bronze);
    D(19.45, 20.25, 0.74, 0.79, 8.55, 8.98, K.walnut);
    lathe(19.85, 0.79, 8.76, [[0, 0], [0.08, 0], [0.15, 0.03], [0.17, 0.12], [0.16, 0.125], [0.13, 0.04], [0.07, 0.02], [0, 0.02]], K.travertine, 32);
    D(19.84, 19.86, 0.98, 1.0, 8.83, 8.98, K.bronze);
    roundMirror('-z', 8.98, 19.85, 1.45, 0.25);
    D(19.4, 19.46, 1.48, 1.64, 8.96, 8.98, K.bronze);
    lathe(19.43, 1.5, 8.92, [[0, 0], [0.04, 0], [0.04, 0.12], [0, 0.12]], K.shade, 16);
    D(18.6, 18.66, 1.2, 1.24, 8.95, 8.98, K.bronze);
    RD(18.57, 18.69, 0.8, 1.22, 8.88, 8.95, 0.02, K.ecru);
  }

  // ───────── wardrobe by the salon: a run of handleless oak with a light line ─────────
  closet((a0, a1, d0, d1) => [a0, a1, 5.5 + d0, 5.5 + d1], 17.6, [[0.97, 'door'], [0.97, 'door'], [0.96, 'door']]);
  D(17.62, 20.48, 0.06, 0.075, 6.06, 6.08, K.glow, FLAT);

  // ───────── loggias: one quiet function each ─────────
  {
    // by the kitchen and the study: bistro table for two
    const y = 0.015;
    // a folding teak bistro set (scan: table and two chairs, 1.83 m end to end), turned to run along x
    scan('outdoor_table_chair_set_01', 2.0, y, 1.15, Math.PI / 2, 1.0);
    block(1.08, 2.92, 0.7, 1.6, 0.86);
    // off the salon: a low teak lounge chair, side drum and an olive tree
    {
      const p = piece(9.45, 0.85, Math.PI - 0.35, y);
      for (const sx of [-1, 1]) p.round(sx * 0.38 - 0.025, sx * 0.38 + 0.025, 0, 0.55, -0.45, 0.42, 0.02, M.teakGrey);
      p.box(-0.36, 0.36, 0.16, 0.2, -0.42, 0.42, M.teakGrey);
      p.round(-0.34, 0.34, 0.2, 0.34, -0.38, 0.42, 0.05, K.ecru);
      const back = geoRound(-0.34, 0.34, 0, 0.55, -0.07, 0.07, 0.05);
      back.rotateX(-0.35); back.translate(0, 0.3, -0.36);
      p.geo(back, K.ecru);
      p.block(-0.42, 0.42, -0.5, 0.45, 0.8);
      lathe(10.15, y, 0.55, [[0, 0], [0.18, 0], [0.2, 0.04], [0.2, 0.42], [0, 0.42]], M.teakGrey, 24);
    }
    oliveTree(11.55, 0.9, 0.7, y, M.stonePot);
    // south loggia: sun lounger and planters
    {
      const p = piece(6.8, 15.9, Math.PI / 2, y);
      for (const [lx, lz] of [[-0.3, -0.85], [0.3, -0.85], [-0.3, 0.85], [0.3, 0.85]]) p.box(lx - 0.025, lx + 0.025, 0, 0.18, lz - 0.025, lz + 0.025, M.teakGrey);
      p.round(-0.34, 0.34, 0.16, 0.28, -0.95, 0.95, 0.02, M.teakGrey);
      p.round(-0.31, 0.31, 0.28, 0.36, -0.35, 0.92, 0.04, K.ecru);
      const back = geoRound(-0.31, 0.31, 0, 0.62, -0.04, 0.04, 0.035);
      back.rotateX(-0.75); back.translate(0, 0.3, -0.42);
      p.geo(back, K.ecru);
      p.block(-0.35, 0.35, -0.95, 0.95, 0.6);
      B(2.0, 3.7, y, 0.45, 16.12, 16.55, M.planterBlack);
      shrub(2.85, 0.66, 16.335, 0.84, 0.28, 0.21, 'box');
      B(7.85, 8.45, y, 0.6, 15.35, 15.95, M.planterBlack);
      shrub(8.15, 1.0, 15.65, 0.32, 0.42, 0.32, 'olive');
      lathe(5.55, y, 16.3, [[0, 0], [0.16, 0], [0.18, 0.04], [0.18, 0.4], [0, 0.4]], M.teakGrey, 24);
    }
    // stair loggia: two olives in stone pots and a lantern, the stair left clear
    oliveTree(21.95, 2.0, 0.6, y, M.stonePot);
    oliveTree(21.95, 8.15, 0.55, y, M.stonePot);
    {
      const lx = 21.2, lz = 8.6, s = 0.13;
      D(lx - s, lx + s, y, y + 0.03, lz - s, lz + s, K.black);
      D(lx - s, lx + s, y + 0.52, y + 0.56, lz - s, lz + s, K.black);
      for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) D(lx + dx * s - 0.012 * (dx > 0), lx + dx * s + 0.012 * (dx < 0), y, y + 0.56, lz + dz * s - 0.012 * (dz > 0), lz + dz * s + 0.012 * (dz < 0), K.black);
      D(lx - s + 0.01, lx + s - 0.01, y + 0.03, y + 0.52, lz - s + 0.01, lz + s - 0.01, M.glass, NO);
      rod(lx, lz, y + 0.03, y + 0.2, 0.05, K.ceramic, 16);
      ball(lx, y + 0.22, lz, 0.012, K.glow, 6);
      block(lx - s, lx + s, lz - s, lz + s, 0.56);
    }
  }

  // ───────── self-check: nothing solid on the walk-to points ─────────
  for (const [px, pz] of [[14.2, 8.55], [14.6, 6.9], [6.1, 5.8], [2.7, 10.2], [21.6, 1.0]]) {
    for (let i = first; i < colliders.length; i++) {
      const { min, max } = colliders[i];
      if (min.y > 1.6) continue;
      const dx = Math.max(min.x - px, 0, px - max.x), dz = Math.max(min.z - pz, 0, pz - max.z);
      if (Math.hypot(dx, dz) < 0.49) console.warn('interior: collider near walk point', px, pz, min, max);
    }
  }
}

// ───────── procedural textures (deterministic, 1 UV unit = 1 m) ─────────
// (oak, stone, travertine, quartzite and light oak are photo materials now, see js/pbr.js)
function makeTextures() {
  let s = 4242;
  const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const noise = (n) => {
    const g = new Float32Array(n * n);
    for (let i = 0; i < g.length; i++) g[i] = rnd();
    return (u, v) => {
      const x = (u - Math.floor(u)) * n, y = (v - Math.floor(v)) * n, xi = Math.floor(x), yi = Math.floor(y);
      const xf = x - xi, yf = y - yi, sx = xf * xf * (3 - 2 * xf), sy = yf * yf * (3 - 2 * yf);
      const x0 = xi % n, y0 = yi % n, x1 = (x0 + 1) % n, y1 = (y0 + 1) % n;
      const a = g[y0 * n + x0], b = g[y0 * n + x1], c = g[y1 * n + x0], d = g[y1 * n + x1];
      return a + (b - a) * sx + (c - a) * sy + (a - b - c + d) * sx * sy;
    };
  };
  const canvas = (w, h = w) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  const fromRGB = (size, rgb) => {
    const c = canvas(size), g = c.getContext('2d'), img = g.createImageData(size, size);
    for (let i = 0; i < size * size; i++) { img.data[i * 4] = rgb[i * 3]; img.data[i * 4 + 1] = rgb[i * 3 + 1]; img.data[i * 4 + 2] = rgb[i * 3 + 2]; img.data[i * 4 + 3] = 255; }
    g.putImageData(img, 0, 0);
    return c;
  };
  const tex = (c, mx, my = mx, srgb = true) => {
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(1 / mx, 1 / my);
    t.anisotropy = 8;
    if (srgb) t.colorSpace = THREE.SRGBColorSpace;
    return t;
  };

  // wool rug: dense loops
  const rug = (() => {
    const S = 256, a = noise(64);
    const rgb = new Float32Array(S * S * 3);
    for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) {
      const f = 0.78 + 0.12 * a(i / S, j / S) + 0.08 * rnd() + (((i >> 1) + (j >> 1)) % 2) * 0.03;
      const o = (j * S + i) * 3;
      rgb[o] = 240 * f; rgb[o + 1] = 237 * f; rgb[o + 2] = 231 * f;
    }
    return tex(fromRGB(S, rgb), 0.5);
  })();

  // book spines (and, scaled up, clothes on a rail): vertical stripes in muted colours
  const books = (() => {
    const c = canvas(256, 8), g = c.getContext('2d');
    const pal = ['#e9e1d3', '#cdbfa8', '#a65a3a', '#7d7f5e', '#3a3735', '#b9a07e', '#8c6a45', '#d8cfc1', '#5a4032', '#efe9df', '#98a096', '#c7b299'];
    for (let x = 0; x < 256;) {
      const w = 9 + Math.floor(rnd() * 14);
      g.fillStyle = pal[Math.floor(rnd() * pal.length)]; g.fillRect(x, 0, w, 8);
      g.fillStyle = 'rgba(30,25,20,0.35)'; g.fillRect(x, 0, 1, 8);
      x += w;
    }
    return c;
  })();
  const booksTex = tex(books, 0.6, 1);
  const clothes = booksTex.clone();
  clothes.repeat.set(1 / 1.6, 1);
  clothes.needsUpdate = true;

  // the art: one canvas holds the salon painting, the bedroom diptych and the corridor prints
  const art = (() => {
    const c = canvas(512), g = c.getContext('2d');
    g.fillStyle = '#efe9df'; g.fillRect(0, 0, 512, 512);
    const blob = (x, y, rx, ry, col, al) => { g.globalAlpha = al; g.fillStyle = col; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); g.fill(); };
    const grain = (x0, y0, w, h, n) => { for (let i = 0; i < n; i++) { g.globalAlpha = 0.07; g.fillStyle = rnd() < 0.5 ? '#ffffff' : '#3a3020'; g.fillRect(x0 + rnd() * w, y0 + rnd() * h, 1.5, 1.5); } };
    const clip = (x, y, w, h, f) => { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); f(); g.restore(); g.globalAlpha = 1; };
    // painting: earth-tone abstract, terracotta arch, ochre sun, olive field, a charcoal gesture
    clip(0, 0, 320, 256, () => {
      g.fillStyle = '#d9cbb6'; g.fillRect(0, 0, 320, 256);
      blob(90, 170, 130, 95, '#c8b495', 0.8); blob(235, 85, 120, 80, '#ebe2d4', 0.75);
      g.globalAlpha = 0.92; g.fillStyle = '#a65a3a';
      g.beginPath(); g.moveTo(40, 256); g.lineTo(40, 150); g.arc(105, 150, 65, Math.PI, 0); g.lineTo(170, 256); g.fill();
      blob(228, 92, 42, 42, '#c39352', 0.9);
      g.globalAlpha = 0.85; g.fillStyle = '#7d7f5e'; g.fillRect(186, 172, 134, 84);
      g.globalAlpha = 0.6; g.fillStyle = '#5a4032'; g.fillRect(186, 168, 134, 5);
      g.globalAlpha = 0.9; g.strokeStyle = '#3a3735'; g.lineCap = 'round';
      g.lineWidth = 7; g.beginPath(); g.moveTo(20, 60); g.bezierCurveTo(90, 18, 150, 120, 300, 40); g.stroke();
      g.lineWidth = 2; g.beginPath(); g.moveTo(178, 236); g.bezierCurveTo(220, 150, 262, 212, 312, 138); g.stroke();
      grain(0, 0, 320, 256, 2600);
    });
    // diptych: an arch and a circle on raw linen
    clip(320, 0, 96, 128, () => {
      g.fillStyle = '#e6dccb'; g.fillRect(320, 0, 96, 128);
      g.globalAlpha = 0.9; g.fillStyle = '#c9a888'; g.beginPath(); g.moveTo(342, 112); g.lineTo(342, 62); g.arc(368, 62, 26, Math.PI, 0); g.lineTo(394, 112); g.fill();
      g.globalAlpha = 0.8; g.strokeStyle = '#5a4032'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(332, 30); g.bezierCurveTo(360, 12, 380, 44, 406, 24); g.stroke();
      grain(320, 0, 96, 128, 500);
    });
    clip(416, 0, 96, 128, () => {
      g.fillStyle = '#e6dccb'; g.fillRect(416, 0, 96, 128);
      blob(464, 56, 30, 30, '#7d7f5e', 0.85);
      g.globalAlpha = 0.85; g.fillStyle = '#a65a3a'; g.fillRect(436, 96, 56, 12);
      grain(416, 0, 96, 128, 500);
    });
    // four prints for the corridor
    const print = (x, f) => clip(x, 256, 120, 160, () => { g.fillStyle = '#f3eee6'; g.fillRect(x, 256, 120, 160); f(x, 256); grain(x, 256, 120, 160, 300); });
    print(0, (x, y) => { blob(x + 60, y + 70, 28, 28, '#c39352', 0.9); g.globalAlpha = 1; g.fillStyle = '#cdbfa8'; g.fillRect(x + 14, y + 100, 92, 46); g.fillStyle = '#a65a3a'; g.fillRect(x + 14, y + 128, 92, 18); });
    print(128, (x, y) => { blob(x + 60, y + 126, 34, 16, '#5a4032', 0.9); blob(x + 58, y + 96, 26, 13, '#b9a07e', 0.95); blob(x + 62, y + 72, 17, 10, '#7d7f5e', 0.95); });
    print(256, (x, y) => {
      g.globalAlpha = 0.9; g.strokeStyle = '#3a3735'; g.lineWidth = 1.5;
      g.beginPath(); g.moveTo(x + 60, y + 140); g.bezierCurveTo(x + 58, y + 100, x + 64, y + 60, x + 60, y + 24); g.stroke();
      for (let k = 0; k < 7; k++) { const yy = y + 40 + k * 14, sd = k % 2 ? 1 : -1; g.beginPath(); g.moveTo(x + 60, yy); g.quadraticCurveTo(x + 60 + sd * 30, yy - 14, x + 60 + sd * 36, yy - 2); g.quadraticCurveTo(x + 60 + sd * 18, yy + 4, x + 60, yy); g.stroke(); }
    });
    print(384, (x, y) => {
      const gr = g.createLinearGradient(0, y + 20, 0, y + 140);
      gr.addColorStop(0, '#e9dccb'); gr.addColorStop(0.55, '#d6b796'); gr.addColorStop(1, '#a8846a');
      g.globalAlpha = 1; g.fillStyle = gr; g.fillRect(x + 12, y + 16, 96, 128);
      g.globalAlpha = 0.6; g.fillStyle = '#8c6a45'; g.beginPath(); g.moveTo(x + 12, y + 110); g.quadraticCurveTo(x + 60, y + 88, x + 108, y + 104); g.lineTo(x + 108, y + 144); g.lineTo(x + 12, y + 144); g.fill();
    });
    const t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    return t;
  })();

  return { rug, art, books: booksTex, clothes };
}
