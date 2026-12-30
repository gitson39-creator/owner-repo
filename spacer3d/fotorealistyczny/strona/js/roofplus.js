// Extras on the roof terrace that make it a place to live outdoors: a summer kitchen beside the dining pergola,
// a spa and a fire-pit lounge on a new deck over the west gravel, a sun deck with teak loungers on the south wing,
// festoon lights, LED glow in the pergola, uplights, herbs, grasses and two Japanese maples.
// Same idiom as flat.js: world coordinates, metres, one material per finish, bake() merges the rest.
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { pbrMaterial } from './pbr.js';

export function buildRoofPlus(kit) {
  const { THREE, root, colliders, M, T, B, R, cyl, add, lathe, rnd, lumpy, mergeGeometries, RF, DECK } = kit;
  const nc = { collide: false };

  // ───────── materials: the interior's palette taken outside ─────────
  const S = (p) => new THREE.MeshStandardMaterial({ roughness: 0.85, ...p });
  const N = {
    sinter: S({ color: '#3A3735', roughness: 0.42, metalness: 0.05 }),                 // sintered-stone fronts
    graphite: S({ color: '#3d3a38', roughness: 0.88 }),                                 // fibre-cement planters, bases
    // the staging's photo materials (js/pbr.js), same pictures, outdoor tints
    travertine: pbrMaterial('travertine', { size: 1.2, tint: '#CBB89D', roughness: 0.6, normalScale: 0.5, env: 1 }),
    ecru: pbrMaterial('boucle', { size: 0.45, tint: '#E8E1D5', roughness: 0.95, normalScale: 0.6, env: 1 }),
    canvas: pbrMaterial('linen', { size: 0.35, tint: '#F3EEE6', roughness: 0.9, env: 1 }, { side: THREE.DoubleSide }),
    bronze: S({ color: '#8C6A45', roughness: 0.32, metalness: 0.85 }),                  // brushed bronze
    inox: S({ color: '#c9c8c4', roughness: 0.28, metalness: 0.9 }),
    water: new THREE.MeshPhysicalMaterial({ color: '#5f9ea0', roughness: 0.05, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.03,
      emissive: '#3f8f8c', emissiveIntensity: 0.3, envMapIntensity: 1.1, transparent: true, opacity: 0.78, depthWrite: false }),
    fridgeIn: S({ color: '#eef1f2', emissive: '#dfe9f5', emissiveIntensity: 0.35, roughness: 0.4 }),
    bulb: S({ color: '#fff3dc', emissive: '#ffc77a', emissiveIntensity: 3.2, roughness: 0.3 }),
    led: S({ color: '#fff1da', emissive: '#ffcf94', emissiveIntensity: 2.2, roughness: 0.5 }),
    maple: S({ ...T.foliage, color: '#8a3a2c', roughness: 0.92, normalScale: new THREE.Vector2(1.5, 1.5) }),
    mapleWarm: S({ ...T.foliage, color: '#a5522f', roughness: 0.92, normalScale: new THREE.Vector2(1.5, 1.5) }),
    herb: S({ ...T.foliage, color: '#5f7a40', roughness: 0.9, normalScale: new THREE.Vector2(1.5, 1.5) }),
  };
  const flameMat = new THREE.MeshStandardMaterial({ color: '#2a1200', emissive: '#ff8a2a', emissiveIntensity: 3.4, roughness: 1,
    transparent: true, opacity: 0.88, depthWrite: false });

  // ───────── helpers ─────────
  const block = (x0, x1, y0, y1, z0, z1, glass = false) =>
    colliders.push({ min: new THREE.Vector3(x0, y0, z0), max: new THREE.Vector3(x1, y1, z1), glass });
  const glassRail = (x0, x1, z0, z1, y0, y1) => {
    B(x0, x1, y0, y1, z0, z1, M.glass);
    const c = 0.025, tx = x1 - x0 < 0.1 ? c : 0, tz = z1 - z0 < 0.1 ? c : 0;
    B(x0 - tx, x1 + tx, y1, y1 + 0.04, z0 - tz, z1 + tz, M.steel, nc);
  };
  const rbox = (w, h, d, r = 0) => (r > 0 ? new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2 - 1e-3, h / 2 - 1e-3, d / 2 - 1e-3)) : new THREE.BoxGeometry(w, h, d));
  // a piece of furniture has its own frame f = { x, z, yaw, y }: u across, w forward (the way it faces), y up from the deck
  const place = (f, g, mat) => { g.rotateY(f.yaw); g.translate(f.x, DECK + (f.y ?? 0), f.z); return add(g, mat, nc); };
  const part = (f, mat, u, y, w, sw, sh, sd, r = 0, tilt = 0) => {
    const g = rbox(sw, sh, sd, r);
    if (tilt) g.rotateX(tilt);
    g.translate(u, y, w);
    return place(f, g, mat);
  };
  // the world box a footprint in the furniture's frame covers, as a collider
  function footprint(f, u0, u1, w0, w1, h) {
    const c = Math.cos(f.yaw), s = Math.sin(f.yaw), xs = [], zs = [];
    for (const u of [u0, u1]) for (const w of [w0, w1]) { xs.push(f.x + u * c + w * s); zs.push(f.z - u * s + w * c); }
    const y = DECK + (f.y ?? 0);
    block(Math.min(...xs), Math.max(...xs), y, y + h, Math.min(...zs), Math.max(...zs));
  }
  const tube = (pts, r, mat, seg = 24, radial = 8) =>
    add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p))), seg, r, radial), mat, nc);

  // ───────── 1. the new decks over the gravel, with the edges made safe ─────────
  B(-0.2, 4.8, RF + 0.01, DECK, -0.15, 9.3, M.tilesLight, nc);              // west: spa and fire lounge
  B(4.8, 5.3, RF + 0.01, DECK, 9.0, 9.3, M.tilesLight, nc);                 // the corner where the two hedges meet
  B(-0.2, 8.9, RF + 0.01, DECK, 9.3, 16.65, M.tilesLight, nc);              // south wing: sun deck
  // north edge: the speckled upstand and the glass carry on to the west corner
  B(-0.2, 4.8, RF, RF + 0.2, -0.3, -0.15, M.speckle);
  glassRail(-0.2, 4.8, -0.24, -0.22, RF + 0.2, RF + 1.28);
  // glass on top of the tall west and south upstands, and along the neighbour's roof to the east of the wing
  glassRail(-0.285, -0.265, -0.3, 16.8, RF + 0.45, RF + 1.28);
  glassRail(-0.35, 8.9, 16.715, 16.735, RF + 0.45, RF + 1.28);
  glassRail(8.84, 8.86, 9.3, 16.65, RF, RF + 1.28);

  // ───────── 2. spa: teak-clad hot tub looking north over the glass, steps, a slatted screen ─────────
  spa(0.9, 3.1, 0.55, 2.75);
  slatScreen(-0.12, 2.7, 3.3, 3.38, 2.0);
  towelStool(3.35, 0.4);

  // ───────── 3. evening lounge round a gas fire pit ─────────
  firePit(2.1, 6.3);
  const west = { x: 0.44, z: 6.45, yaw: Math.PI / 2 };                     // along the west upstand, facing east
  teakSofa(west, 3.1, true, false);
  const south = { x: 1.5, z: 8.46, yaw: Math.PI };                         // along the south, facing north
  teakSofa(south, 3.0, true, true);
  loungeChair({ x: 1.55, z: 4.45, yaw: 0 });
  loungeChair({ x: 2.7, z: 4.45, yaw: 0 });
  stoneTable(0.6, 4.4, 0.22, 0.42);
  stoneTable(3.3, 8.45, 0.22, 0.42);
  // four slim poles carry festoon lights over it, crossing above the fire
  const fp = [[-0.02, 3.6], [3.45, 3.6], [3.45, 9.15], [-0.02, 9.15]];
  for (const [x, z] of fp) pole(x, z, DECK, DECK + 2.6);

  // ───────── 4. sun deck: teak boards, three loungers, a cantilever parasol ─────────
  for (let z = 12.1; z < 16.2; z += 0.15) B(0.35, 6.2, DECK, DECK + 0.03, z + 0.003, z + 0.147, M.teak, nc);
  for (const x of [1.3, 2.55, 3.8]) lounger({ x, z: 13.9, yaw: 0, y: 0.03 });
  part({ x: 3.8, z: 13.9, yaw: 0, y: 0.03 }, N.canvas, 0, 0.405, 0.72, 0.5, 0.05, 0.34, 0.02);   // a folded towel at the feet
  stoneTable(1.925, 13.2, 0.21, 0.46, DECK + 0.03);
  stoneTable(3.175, 13.2, 0.21, 0.46, DECK + 0.03);
  parasol(5.0, 12.7, 3.3, 13.6, 1.5, DECK + 0.03);
  // a soft screen of grasses toward the neighbour, one more along the south glass, two maples framing the deck
  for (const [z0, z1] of [[9.6, 11.6], [12.0, 14.0], [14.4, 16.4]]) {
    planter(8.25, 8.75, z0, z1, 0.6);
    for (let z = z0 + 0.25; z < z1 - 0.1; z += 0.42) grasses(8.5, DECK + 0.58, z, 0.32, 0.4, 0.7, 10);
    uplight(8.1, (z0 + z1) / 2);
  }
  planter(5.6, 7.6, 16.05, 16.55, 0.6);
  for (let x = 5.85; x < 7.5; x += 0.42) grasses(x, DECK + 0.58, 16.3, 0.4, 0.3, 0.65, 10);
  maple(0.85, 11.0); uplight(0.85, 11.58);
  maple(6.6, 10.5); uplight(6.6, 11.08);

  // ───────── 5. summer kitchen north of the stair, by the dining pergola, herbs behind it ─────────
  kitchen(19.3, 22.3, 0.45);
  planter(20.75, 22.25, -0.1, 0.4, 0.6);
  for (let x = 20.95; x < 22.15; x += 0.3) herbs(x, DECK + 0.58, 0.15, 0.16, 0.3 + rnd() * 0.15);

  // ───────── 6. evening light ─────────
  // LED lines under the pergola beams and beneath every blade
  {
    const PX1 = 12.8, GX1 = 18.6, PZ0 = 0.8, PZ1 = 5.2, h = DECK + 2.75;
    for (const z of [PZ0, PZ1]) B(PX1 + 0.05, GX1 - 0.07, h - 0.243, h - 0.24, z - 0.02, z + 0.02, N.led, nc);
    B(GX1 - 0.02, GX1 + 0.02, h - 0.243, h - 0.24, PZ0 + 0.07, PZ1 - 0.07, N.led, nc);
    const strips = [];
    for (let z = PZ0 + 0.16; z < PZ1 - 0.08; z += 0.27) {
      const g = new THREE.BoxGeometry(GX1 - PX1 - 0.3, 0.004, 0.014);
      g.translate(0, -0.014, 0);
      g.rotateX(0.35);
      g.translate((PX1 + GX1) / 2, h - 0.12, z);
      strips.push(g);
    }
    add(mergeGeometries(strips), N.led, { collide: false, shadow: false });
  }
  // festoons: three along the dining table, two from the pergola to a pole in the south hedge, a cross over the fire
  const bulbs = [], wires = [];
  for (const z of [2.3, 3.0, 3.7]) {
    festoon([12.88, DECK + 2.5, z], [18.53, DECK + 2.5, z], 0.28);
    tube([[12.88, DECK + 2.68, z], [12.88, DECK + 2.5, z]], 0.008, M.frame, 1, 4);   // drop from the pavilion beam
  }
  pole(17.3, 9.15, RF + 0.55, DECK + 2.62, false);
  festoon([15.9, DECK + 2.5, 5.2], [17.3, DECK + 2.58, 9.15], 0.3);
  festoon([17.0, DECK + 2.5, 5.2], [17.3, DECK + 2.58, 9.15], 0.3);
  const top = (i) => [fp[i][0], DECK + 2.55, fp[i][1]];
  for (const [a, b, s] of [[0, 1, 0.3], [1, 2, 0.35], [2, 3, 0.3], [3, 0, 0.35], [0, 2, 0.4], [1, 3, 0.4]]) festoon(top(a), top(b), s);
  add(mergeGeometries(wires), M.frame, { collide: false, shadow: false });
  add(mergeGeometries(bulbs), N.bulb, { collide: false, shadow: false });
  // uplights at the olives and pines on the main deck
  for (const [x, z] of [[7.6, 6.12], [10.9, 6.43], [13.75, 6.05], [19.33, 5.85]]) uplight(x, z);

  // ───────── pieces ─────────
  // hot tub 2.2 × 2.2 × 0.9: teak boards over a graphite core, teak coping, pale shell, rippled water, two steps
  function spa(x0, x1, z0, z1) {
    const y = DECK, h = 0.9, t = 0.025;
    B(x0 + 0.02, x1 - 0.02, y, y + 0.5, z0 + 0.02, z1 - 0.02, N.sinter, nc);           // core under the shell
    for (const [a0, a1, b0, b1] of [[x0 + 0.02, x1 - 0.02, z0 + 0.02, z0 + 0.04], [x0 + 0.02, x1 - 0.02, z1 - 0.04, z1 - 0.02], [x0 + 0.02, x0 + 0.04, z0 + 0.04, z1 - 0.04], [x1 - 0.04, x1 - 0.02, z0 + 0.04, z1 - 0.04]])
      B(a0, a1, y + 0.5, y + h - 0.04, b0, b1, N.sinter, nc);                                // shows in the board joints
    block(x0, x1, y, y + h, z0, z1);
    const n = 6, bh = (h - 0.045) / n;
    for (let i = 0; i < n; i++) {
      const b0 = y + i * bh + 0.004, b1 = y + (i + 1) * bh - 0.004;
      B(x0, x1, b0, b1, z0, z0 + t, M.teak, nc);
      B(x0, x1, b0, b1, z1 - t, z1, M.teak, nc);
      B(x0, x0 + t, b0, b1, z0 + t, z1 - t, M.teak, nc);
      B(x1 - t, x1, b0, b1, z0 + t, z1 - t, M.teak, nc);
    }
    const c0 = y + h - 0.045, w = 0.15;
    R(x0 - 0.02, x1 + 0.02, c0, y + h, z0 - 0.02, z0 + w, 0.012, M.teak, nc);
    R(x0 - 0.02, x1 + 0.02, c0, y + h, z1 - w, z1 + 0.02, 0.012, M.teak, nc);
    R(x0 - 0.02, x0 + w, c0, y + h, z0 + w, z1 - w, 0.012, M.teak, nc);
    R(x1 - w, x1 + 0.02, c0, y + h, z0 + w, z1 - w, 0.012, M.teak, nc);
    // the shell walls between the coping and the water
    const i0 = x0 + w - 0.02, i1 = x1 - w + 0.02, k0 = z0 + w - 0.02, k1 = z1 - w + 0.02;
    B(i0, i1, y + 0.48, y + 0.5, k0, k1, M.stoneTop, nc);                                 // pale floor seen through the water
    B(i0, i1, y + 0.5, c0, k0, k0 + 0.02, M.stoneTop, nc);
    B(i0, i1, y + 0.5, c0, k1 - 0.02, k1, M.stoneTop, nc);
    B(i0, i0 + 0.02, y + 0.5, c0, k0, k1, M.stoneTop, nc);
    B(i1 - 0.02, i1, y + 0.5, c0, k0, k1, M.stoneTop, nc);
    const g = new THREE.PlaneGeometry(i1 - i0 - 0.04, k1 - k0 - 0.04, 28, 28);
    g.rotateX(-Math.PI / 2);
    const p = g.attributes.position;
    for (let j = 0; j < p.count; j++) p.setY(j, 0.005 * Math.sin(p.getX(j) * 9 + p.getZ(j) * 4) * Math.cos(p.getZ(j) * 7 - p.getX(j) * 2));
    g.computeVertexNormals();
    // its own mesh, kept out of bake by its offset, so the clear water casts no shadow on the shell floor
    const water = add(g, N.water, { collide: false, shadow: false });
    water.position.set((x0 + x1) / 2, y + h - 0.15, (z0 + z1) / 2);
    water.castShadow = false;
    water.renderOrder = 1;
    // headrests on the south rim, so you sit facing the view
    for (const x of [x0 + 0.55, x1 - 0.55]) R(x - 0.17, x + 0.17, y + h - 0.13, y + h + 0.05, z1 - w - 0.06, z1 - w + 0.06, 0.05, N.graphite, nc);
    // two teak steps on the east side and a bronze grab rail over the rim
    R(x1, x1 + 0.46, y, y + 0.22, 1.05, 2.25, 0.015, M.teak);
    R(x1, x1 + 0.23, y + 0.22, y + 0.45, 1.05, 2.25, 0.015, M.teak);
    tube([[x1 + 0.5, y, 2.35], [x1 + 0.5, y + 0.92, 2.35], [x1 + 0.3, y + 1.14, 2.35], [x1 + 0.06, y + 1.04, 2.35], [x1 - 0.06, y + h, 2.35]], 0.016, N.bronze, 32);
    cyl(x1 + 0.5, 2.35, y, y + 0.012, 0.04, 0.04, N.bronze, { collide: false, seg: 16 });
  }
  // a privacy screen of vertical teak slats in a graphite frame, running along x
  function slatScreen(x0, x1, z0, z1, h) {
    const parts = [];
    for (let x = x0 + 0.06; x < x1 - 0.08; x += 0.08) {
      const g = new THREE.BoxGeometry(0.05, h - 0.1, z1 - z0 - 0.02);
      g.translate(x + 0.025, DECK + 0.05 + (h - 0.1) / 2, (z0 + z1) / 2);
      parts.push(g);
    }
    add(mergeGeometries(parts), M.teak, nc);
    for (const x of [x0, x1 - 0.05]) B(x, x + 0.05, DECK, DECK + h, z0 - 0.01, z1 + 0.01, N.graphite, nc);
    B(x0, x1, DECK + h - 0.05, DECK + h, z0 - 0.01, z1 + 0.01, N.graphite, nc);
    B(x0, x1, DECK, DECK + 0.05, z0 - 0.01, z1 + 0.01, N.graphite, nc);
    block(x0, x1, DECK, DECK + h, z0 - 0.01, z1 + 0.01);
  }
  // a teak stool by the spa with two folded towels
  function towelStool(x, z) {
    const s = 0.19;
    for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) B(x + dx * (s - 0.03) - 0.02, x + dx * (s - 0.03) + 0.02, DECK, DECK + 0.42, z + dz * (s - 0.03) - 0.02, z + dz * (s - 0.03) + 0.02, M.teak, nc);
    for (let i = 0; i < 5; i++) B(x - s, x + s, DECK + 0.42, DECK + 0.45, z - s + i * 0.077 + 0.003, z - s + (i + 1) * 0.077 - 0.003, M.teak, nc);
    R(x - 0.15, x + 0.15, DECK + 0.45, DECK + 0.52, z - 0.13, z + 0.13, 0.025, N.canvas, nc);
    R(x - 0.14, x + 0.14, DECK + 0.52, DECK + 0.585, z - 0.12, z + 0.12, 0.025, N.ecru, nc);
    block(x - s, x + s, DECK, DECK + 0.45, z - s, z + s);
  }
  // round travertine fire pit Ø1.2 × 0.4: lava stones in the burner, a glass ring round the flame
  function firePit(x, z) {
    lathe(x, DECK, z, [[0, 0], [0.6, 0], [0.6, 0.36], [0.585, 0.392], [0.56, 0.4], [0.34, 0.4], [0.32, 0.385], [0.32, 0.33], [0, 0.33]], N.travertine);
    const stones = [];
    for (let i = 0; i < 46; i++) {
      const a = rnd() * Math.PI * 2, d = Math.sqrt(rnd()) * 0.29, s = 0.025 + rnd() * 0.022;
      const g = lumpy(1, rnd() * 10);
      g.scale(s * 1.2, s * 0.8, s);
      g.translate(x + Math.cos(a) * d, DECK + 0.34 + rnd() * 0.02, z + Math.sin(a) * d);
      stones.push(g);
    }
    add(mergeGeometries(stones), M.planterBlack, nc);
    const glass = new THREE.CylinderGeometry(0.3, 0.3, 0.2, 40, 1, true);
    glass.translate(x, DECK + 0.5, z);
    add(glass, M.glass, nc);
    const ring = new THREE.TorusGeometry(0.3, 0.006, 4, 48);
    ring.rotateX(Math.PI / 2);
    ring.translate(x, DECK + 0.6, z);
    add(ring, N.inox, nc);
    // the flame: a ring of tongues on its own mesh (kept out of bake by its offset), flickering cheaply
    const tongues = [];
    for (let i = 0; i < 11; i++) {
      const a = (i / 9) * Math.PI * 2 + rnd() * 0.4, d = i < 9 ? 0.15 + rnd() * 0.05 : 0.04, h = 0.14 + rnd() * 0.16, r = 0.045 + rnd() * 0.03;
      const g = new THREE.LatheGeometry([[0, 0], [r * 0.85, h * 0.12], [r, h * 0.32], [r * 0.62, h * 0.68], [r * 0.2, h * 0.92], [0, h]].map(([u, v]) => new THREE.Vector2(u, v)), 10);
      g.translate(Math.cos(a) * d, 0, Math.sin(a) * d);
      tongues.push(g.toNonIndexed());
    }
    const flame = new THREE.Mesh(mergeGeometries(tongues), flameMat);
    flame.position.set(x, DECK + 0.355, z);
    flame.renderOrder = 2;
    flame.onBeforeRender = () => {
      const t = performance.now() * 0.001;
      flameMat.emissiveIntensity = 3.4 + 0.8 * Math.sin(t * 11.3) * Math.sin(t * 4.7 + 1.3);
      flame.scale.y = 1 + 0.08 * Math.sin(t * 8.1 + 0.6) * Math.sin(t * 2.9);
    };
    root.add(flame);
  }
  // a low teak outdoor sofa along u, seat facing +w, ecru seat and back cushions, teak arms where asked
  function teakSofa(f, len, armPos, armNeg) {
    const d = 0.88, a = 0.08;
    for (const u of [-len / 2 + 0.05, len / 2 - 0.05]) for (const w of [-d / 2 + 0.05, d / 2 - 0.05]) part(f, M.teak, u, 0.04, w, 0.05, 0.08, 0.05);
    part(f, M.teak, 0, 0.17, 0, len, 0.18, d, 0.02);
    part(f, M.teak, 0, 0.42, -d / 2 + 0.04, len, 0.5, 0.08, 0.02);
    if (armPos) part(f, M.teak, len / 2 - a / 2, 0.4, 0.02, a, 0.46, d - 0.04, 0.02);
    if (armNeg) part(f, M.teak, -len / 2 + a / 2, 0.4, 0.02, a, 0.46, d - 0.04, 0.02);
    const u0 = -len / 2 + (armNeg ? a : 0), u1 = len / 2 - (armPos ? a : 0);
    const n = Math.max(1, Math.round((u1 - u0) / 0.78)), cw = (u1 - u0) / n;
    for (let i = 0; i < n; i++) {
      const uc = u0 + cw * (i + 0.5);
      part(f, N.ecru, uc, 0.335, 0.04, cw - 0.015, 0.15, d - 0.1, 0.05);
      part(f, N.ecru, uc, 0.62, -0.26, cw - 0.03, 0.42, 0.16, 0.07, -0.18);
    }
    part(f, N.canvas, u0 + 0.3, 0.6, -0.12, 0.42, 0.36, 0.12, 0.05, -0.3);    // a lighter scatter cushion
    footprint(f, -len / 2, len / 2, -d / 2, d / 2, 0.67);
  }
  // a low teak lounge armchair with deep ecru cushions, facing +w
  function loungeChair(f) {
    const hu = 0.375, hw = 0.4;
    for (const u of [-hu + 0.035, hu - 0.035]) {
      for (const w of [-hw + 0.04, hw - 0.04]) part(f, M.teak, u, 0.29, w, 0.045, 0.58, 0.045, 0.01);
      part(f, M.teak, u, 0.58, 0.0, 0.075, 0.035, 2 * hw, 0.012);                   // armrest
      part(f, M.teak, u, 0.2, 0.0, 0.04, 0.05, 2 * hw - 0.08);                      // side rail
    }
    part(f, M.teak, 0, 0.2, 0, 2 * hu - 0.08, 0.05, 2 * hw - 0.08, 0.01);
    part(f, M.teak, 0, 0.52, -hw + 0.07, 2 * hu - 0.08, 0.6, 0.04, 0.01, -0.2);
    part(f, N.ecru, 0, 0.32, 0.03, 2 * hu - 0.1, 0.16, 2 * hw - 0.12, 0.055);
    part(f, N.ecru, 0, 0.64, -hw + 0.17, 2 * hu - 0.12, 0.46, 0.15, 0.065, -0.24);
    footprint(f, -hu, hu, -hw, hw, 0.6);
  }
  // a sculpted travertine drum side table
  function stoneTable(x, z, r, h, y = DECK) {
    lathe(x, y, z, [[0, 0], [r * 0.62, 0], [r * 0.52, h * 0.45], [r * 0.6, h - 0.06], [r * 0.98, h - 0.035], [r, h], [0, h]], N.travertine);
  }
  // a slim graphite pole for the festoon lights; `collide` off where it stands in a hedge planter
  function pole(x, z, y0, y1, collide = true) {
    cyl(x, z, y0, y1, 0.028, 0.022, M.frame, { collide, seg: 12 });
    if (y0 <= DECK + 0.01) cyl(x, z, y0, y0 + 0.015, 0.11, 0.11, M.frame, { collide: false, seg: 20 });
    lathe(x, y1, z, [[0, 0], [0.03, 0], [0.03, 0.02], [0.012, 0.05], [0, 0.06]], N.bronze, false);
  }
  // string lights on a sagging wire: a bulb every half metre, all merged into the two lists above
  function festoon(a, b, sag) {
    const at = (t) => new THREE.Vector3(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - sag * 4 * t * (1 - t), a[2] + (b[2] - a[2]) * t);
    const pts = [];
    for (let i = 0; i <= 24; i++) pts.push(at(i / 24));
    wires.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 48, 0.008, 4).toNonIndexed());
    const len = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]), n = Math.max(2, Math.round(len / 0.5));
    for (let i = 1; i < n; i++) {
      const p = at(i / n);
      const s = new THREE.CylinderGeometry(0.011, 0.011, 0.035, 6);
      s.translate(p.x, p.y - 0.02, p.z);
      wires.push(s.toNonIndexed());
      const g = new THREE.SphereGeometry(0.03, 8, 6);
      g.scale(1, 1.15, 1);
      g.translate(p.x, p.y - 0.068, p.z);
      bulbs.push(g.toNonIndexed());
    }
  }
  // teak sun lounger 0.75 × 2.0, slatted, back propped at 40°, wheels at the head (which is at −w)
  function lounger(f) {
    const hu = 0.375, L = 1.0;
    for (const s of [-1, 1]) part(f, M.teak, s * (hu - 0.03), 0.25, 0, 0.05, 0.1, 2 * L, 0.012);
    for (const e of [-1, 1]) part(f, M.teak, 0, 0.25, e * (L - 0.03), 2 * hu - 0.1, 0.1, 0.05, 0.012);
    for (const s of [-1, 1]) {
      part(f, M.teak, s * (hu - 0.04), 0.1, L - 0.1, 0.05, 0.2, 0.05);
      part(f, M.teak, s * (hu - 0.04), 0.12, -L + 0.25, 0.05, 0.16, 0.05);
      const wh = new THREE.CylinderGeometry(0.07, 0.07, 0.035, 20);
      wh.rotateZ(Math.PI / 2);
      wh.translate(s * (hu + 0.005), 0.07, -L + 0.1);
      place(f, wh, M.frame);
    }
    for (let w = -0.33; w < L - 0.06; w += 0.075) part(f, M.teak, 0, 0.3, w, 2 * hu - 0.1, 0.018, 0.055);
    part(f, N.ecru, 0, 0.345, (-0.36 + L - 0.03) / 2, 2 * hu - 0.08, 0.075, L - 0.03 + 0.36, 0.035);
    const a = 0.7, bl = 0.62, hy = 0.31, h0 = -0.36;
    const cw = h0 - (bl / 2) * Math.cos(a), cy = hy + (bl / 2) * Math.sin(a);
    part(f, M.teak, 0, cy, cw, 2 * hu - 0.1, 0.025, bl, 0.01, a);
    part(f, M.teak, 0, 0.46, -0.75, 2 * hu - 0.14, 0.3, 0.03);                      // the prop under the back
    part(f, N.ecru, 0, cy + 0.05 * Math.cos(a), cw + 0.05 * Math.sin(a), 2 * hu - 0.08, 0.075, bl + 0.02, 0.035, a);
    const pw = h0 - bl * 0.86 * Math.cos(a), py = hy + bl * 0.86 * Math.sin(a);
    part(f, N.canvas, 0, py + 0.12 * Math.cos(a), pw + 0.12 * Math.sin(a), 0.46, 0.1, 0.2, 0.045, a);   // head pillow
    footprint(f, -hu, hu, -L, L, 0.42);
  }
  // cantilever parasol Ø3.0: square mast on a weighted base, an arm over to the hub, eight ribs, ecru canvas
  function parasol(mx, mz, cx, cz, r, y0) {
    R(mx - 0.45, mx + 0.45, y0, y0 + 0.1, mz - 0.45, mz + 0.45, 0.02, N.graphite, nc);
    B(mx - 0.04, mx + 0.04, y0 + 0.1, y0 + 2.72, mz - 0.04, mz + 0.04, N.graphite);
    const ey = y0 + 2.2, apex = ey + 0.34;
    tube([[mx, y0 + 2.66, mz], [(mx + cx) / 2, y0 + 2.86, (mz + cz) / 2], [cx, apex + 0.24, cz]], 0.022, N.graphite, 24);
    cyl(cx, cz, apex - 0.02, apex + 0.26, 0.018, 0.018, N.graphite, { collide: false, seg: 10 });
    lathe(cx, apex + 0.02, cz, [[0, 0], [0.05, 0], [0.05, 0.03], [0.02, 0.06], [0, 0.07]], N.graphite, false);
    const pr = (pts, seg) => new THREE.LatheGeometry(pts.map(([u, v]) => new THREE.Vector2(u, v)), seg);
    const canopy = pr([[r, 0], [r * 0.62, 0.19], [r * 0.25, 0.3], [0.04, 0.34], [0, 0.345]], 8);
    canopy.translate(cx, ey, cz);
    add(canopy, N.canvas, nc);
    const val = pr([[r, -0.1], [r, 0]], 8);
    val.translate(cx, ey, cz);
    add(val, N.canvas, nc);
    const ribs = [];
    for (let i = 0; i < 8; i++) {
      const phi = (i / 8) * Math.PI * 2, sx = Math.sin(phi), sz = Math.cos(phi);
      const line = new THREE.LineCurve3(new THREE.Vector3(cx + sx * 0.05, apex - 0.03, cz + sz * 0.05), new THREE.Vector3(cx + sx * r * 0.97, ey - 0.012, cz + sz * r * 0.97));
      ribs.push(new THREE.TubeGeometry(line, 1, 0.008, 4).toNonIndexed());
    }
    add(mergeGeometries(ribs), N.graphite, nc);
  }
  // a raised graphite planter with a soil top
  function planter(x0, x1, z0, z1, h) {
    B(x0, x1, RF, DECK + h, z0, z1, N.graphite);
    B(x0 + 0.04, x1 - 0.04, DECK + h - 0.04, DECK + h - 0.02, z0 + 0.04, z1 - 0.04, M.soil, nc);
  }
  // ornamental grass: a tuft of thin, leaning blades (as in flat.js, with its own base height)
  function grasses(x, y, z, rx, rz, h, n) {
    const parts = [];
    for (let i = 0; i < n * 6; i++) {
      const g = new THREE.ConeGeometry(0.012, h * (0.6 + rnd() * 0.5), 3);
      g.translate(0, h * 0.3, 0);
      g.rotateZ((rnd() - 0.5) * 0.7); g.rotateX((rnd() - 0.5) * 0.7);
      g.translate(x + (rnd() - 0.5) * rx, y, z + (rnd() - 0.5) * rz);
      parts.push(g.toNonIndexed());
    }
    add(mergeGeometries(parts), M.grassBlades, { collide: false, shadow: false });
  }
  // a low mound of herbs (rosemary, thyme, basil): leaf cards (js/plants.js), a few chive spears through it
  function herbs(x, y, z, r, h) {
    kit.P.shrub(x, y + h * 0.45, z, r * 0.95, h * 0.5, r * 0.95, 'herb');
    grasses(x, y, z, r, r, h * 1.3, 2);
  }
  // Japanese maple in a Ø0.9 graphite pot: five tapering stems, fine twigs, flat layered pads of red leaves
  function maple(x, z) {
    lathe(x, DECK, z, [[0, 0], [0.34, 0], [0.42, 0.06], [0.45, 0.2], [0.45, 0.53], [0.43, 0.56], [0.39, 0.56], [0.39, 0.5], [0, 0.5]], N.graphite);
    cyl(x, z, DECK + 0.48, DECK + 0.505, 0.385, 0.385, M.soil, { collide: false, seg: 32 });
    kit.P.maple(x, DECK, z);
  }
  // a small bronze uplight at the foot of a planter
  function uplight(x, z) {
    cyl(x, z, DECK, DECK + 0.07, 0.045, 0.038, N.bronze, { collide: false, seg: 14 });
    cyl(x, z, DECK + 0.07, DECK + 0.074, 0.03, 0.03, N.led, { collide: false, seg: 14 });
  }
  // outdoor kitchen 3.0 × 0.7 × 0.92, back to the hedge, facing south: wine fridge, sink, built-in grill
  function kitchen(x0, x1, zb) {
    const D = DECK, zf = zb + 0.65, top = D + 0.88;
    // carcass, opened up for the fridge and the sink
    B(x0, x0 + 0.06, D, top, zb, zf, N.sinter, nc);
    B(x0 + 0.06, x0 + 0.64, D, D + 0.12, zb, zf, N.sinter, nc);
    B(x0 + 0.06, x0 + 0.64, D + 0.84, top, zb, zf, N.sinter, nc);
    B(x0 + 0.06, x0 + 0.64, D + 0.12, D + 0.84, zb, zb + 0.27, N.fridgeIn, nc);
    B(x0 + 0.64, x0 + 0.9, D, top, zb, zf, N.sinter, nc);
    const s0 = x0 + 0.9, s1 = x0 + 1.5;                                          // sink cupboard
    B(s0, s1, D, D + 0.7, zb, zf, N.sinter, nc);
    B(s0, s1, D + 0.7, top, zf - 0.1, zf, N.sinter, nc);
    B(s0, s1, D + 0.7, top, zb, zb + 0.17, N.sinter, nc);
    B(s0, s0 + 0.05, D + 0.7, top, zb + 0.17, zf - 0.1, N.sinter, nc);
    B(s1 - 0.05, s1, D + 0.7, top, zb + 0.17, zf - 0.1, N.sinter, nc);
    B(s1, x1, D, top, zb, zf, N.sinter, nc);
    block(x0 - 0.06, x1, D, D + 0.92, zb - 0.02, zf + 0.05);
    // the wine fridge: pale lit inside, wire shelves, bottles, a glass door in a steel frame
    const f0 = x0 + 0.06, f1 = x0 + 0.64;
    B(f0, f0 + 0.02, D + 0.12, D + 0.84, zb + 0.27, zf - 0.02, N.fridgeIn, nc);
    B(f1 - 0.02, f1, D + 0.12, D + 0.84, zb + 0.27, zf - 0.02, N.fridgeIn, nc);
    B(f0, f1, D + 0.12, D + 0.14, zb + 0.27, zf - 0.02, N.fridgeIn, nc);
    B(f0, f1, D + 0.82, D + 0.84, zb + 0.27, zf - 0.02, N.fridgeIn, nc);
    B(f0 + 0.02, f1 - 0.02, D + 0.42, D + 0.428, zb + 0.28, zf - 0.04, N.inox, nc);
    for (const [y, n] of [[D + 0.14, 4], [D + 0.428, 4]]) for (let i = 0; i < n; i++)
      lathe(f0 + 0.1 + i * 0.125, y, zb + 0.42, [[0, 0], [0.036, 0], [0.037, 0.17], [0.03, 0.2], [0.013, 0.23], [0.013, 0.28], [0, 0.28]], M.steel, false);
    B(f0 + 0.01, f1 - 0.01, D + 0.13, D + 0.83, zf, zf + 0.012, M.glass, nc);
    for (const [a0, a1, b0, b1] of [[f0, f1, D + 0.11, D + 0.14], [f0, f1, D + 0.82, D + 0.85], [f0, f0 + 0.03, D + 0.11, D + 0.85], [f1 - 0.03, f1, D + 0.11, D + 0.85]])
      B(a0, a1, b0, b1, zf, zf + 0.02, N.inox, nc);
    B(f1 - 0.07, f1 - 0.055, D + 0.3, D + 0.7, zf + 0.02, zf + 0.045, N.inox, nc);
    // graphite fronts with fine reveals and brushed-bronze pulls
    const fronts = [[x0 + 0.64, x0 + 0.9, 0.12, 0.86], [s0, s1, 0.12, 0.86], [s1, s1 + 0.35, 0.12, 0.36], [s1, s1 + 0.35, 0.36, 0.61], [s1, s1 + 0.35, 0.61, 0.86],
      [s1 + 0.35, s1 + 0.8, 0.12, 0.7], [s1 + 0.8, s1 + 1.25, 0.12, 0.7], [s1 + 1.25, x1, 0.12, 0.86]];
    for (const [a, b, y0, y1] of fronts) {
      R(a + 0.003, b - 0.003, D + y0 + 0.003, D + y1 - 0.003, zf, zf + 0.02, 0.004, N.sinter, nc);
      const hw = Math.min(0.12, (b - a) * 0.32), c = (a + b) / 2;
      B(c - hw, c + hw, D + y1 - 0.065, D + y1 - 0.05, zf + 0.02, zf + 0.035, N.bronze, nc);
    }
    // teak: a plinth band along the front and a waterfall end panel on the west
    B(x0, x1, D, D + 0.12, zf, zf + 0.02, M.teak, nc);
    R(x0 - 0.06, x0, D, D + 0.92, zb - 0.02, zf + 0.05, 0.006, M.teak, nc);
    // travertine worktop round the sink, a steel basin under it
    const tz0 = zb - 0.02, tz1 = zf + 0.05, h0 = zb + 0.17, h1 = zf - 0.1;
    B(x0, s0 + 0.05, top, top + 0.04, tz0, tz1, N.travertine, nc);
    B(s1 - 0.05, x1, top, top + 0.04, tz0, tz1, N.travertine, nc);
    B(s0 + 0.05, s1 - 0.05, top, top + 0.04, tz0, h0, N.travertine, nc);
    B(s0 + 0.05, s1 - 0.05, top, top + 0.04, h1, tz1, N.travertine, nc);
    B(s0 + 0.05, s0 + 0.07, D + 0.7, top, h0, h1, N.inox, nc);
    B(s1 - 0.07, s1 - 0.05, D + 0.7, top, h0, h1, N.inox, nc);
    B(s0 + 0.07, s1 - 0.07, D + 0.7, top, h0, h0 + 0.02, N.inox, nc);
    B(s0 + 0.07, s1 - 0.07, D + 0.7, top, h1 - 0.02, h1, N.inox, nc);
    B(s0 + 0.07, s1 - 0.07, D + 0.7, D + 0.71, h0 + 0.02, h1 - 0.02, N.inox, nc);
    const sc = (s0 + s1) / 2;
    cyl(sc, (h0 + h1) / 2, D + 0.71, D + 0.715, 0.03, 0.03, N.inox, { collide: false, seg: 16 });
    // bronze gooseneck tap with a side lever
    const T0 = top + 0.04, tzp = zb + 0.08;
    cyl(sc, tzp, T0, T0 + 0.05, 0.026, 0.024, N.bronze, { collide: false, seg: 16 });
    tube([[sc, T0 + 0.04, tzp], [sc, T0 + 0.28, tzp], [sc, T0 + 0.38, tzp + 0.09], [sc, T0 + 0.31, tzp + 0.19], [sc, T0 + 0.2, tzp + 0.21]], 0.012, N.bronze, 32);
    B(sc + 0.024, sc + 0.09, T0 + 0.07, T0 + 0.085, tzp - 0.008, tzp + 0.008, N.bronze, nc);
    // LED under the worktop's front edge
    B(x0, x1, top - 0.004, top, zf + 0.025, zf + 0.04, N.led, nc);
    // built-in gas grill: steel firebox rim, a rounded hood with a bar handle, control panel and four knobs
    const g0 = s1 + 0.35, g1 = s1 + 1.25, gz0 = zb + 0.1, gz1 = zf - 0.05, gc = (g0 + g1) / 2, gzc = (gz0 + gz1) / 2;
    B(g0, g1, top + 0.04, top + 0.09, gz0, gz1, N.inox, nc);
    const hood = new THREE.CylinderGeometry(0.25, 0.25, g1 - g0 - 0.02, 28, 1, false, 0, Math.PI);
    hood.rotateZ(Math.PI / 2);
    hood.scale(1, 0.72, (gz1 - gz0) / 0.5);
    hood.translate(gc, top + 0.09, gzc);
    add(hood, N.inox, nc);
    const hz = gz1 + 0.06, hy = top + 0.19;
    const bar = new THREE.CylinderGeometry(0.012, 0.012, 0.62, 12);
    bar.rotateZ(Math.PI / 2);
    bar.translate(gc, hy, hz);
    add(bar, N.inox, nc);
    for (const x of [gc - 0.27, gc + 0.27]) B(x - 0.008, x + 0.008, hy - 0.01, hy + 0.01, hz - 0.075, hz, N.inox, nc);
    B(g0, g1, D + 0.72, D + 0.86, zf + 0.002, zf + 0.025, N.inox, nc);
    for (let i = 0; i < 4; i++) {
      const k = new THREE.CylinderGeometry(0.024, 0.026, 0.035, 18);
      k.rotateX(Math.PI / 2);
      k.translate(g0 + 0.15 + i * 0.2, D + 0.79, zf + 0.042);
      add(k, M.frame, nc);
    }
    // on the worktop: a teak board and three herb pots
    R(x0 + 0.15, x0 + 0.62, top + 0.04, top + 0.062, zb + 0.28, zb + 0.58, 0.008, M.teak, nc);
    for (let i = 0; i < 3; i++) {
      const px = x0 + 0.13 + i * 0.17, pz = zb + 0.1;
      lathe(px, top + 0.04, pz, [[0, 0], [0.045, 0], [0.06, 0.1], [0.062, 0.115], [0.054, 0.115], [0.054, 0.1], [0, 0.1]], N.travertine, false);
      herbs(px, top + 0.13, pz, 0.08, 0.14 + i * 0.03);
    }
  }
}
