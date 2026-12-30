// Sunbeams and the dust in them. A beam is a few crossed additive sheets from a window along the sun's direction:
// a handful of triangles and one draw call, and the depth buffer cuts them off at furniture. Where the sun really
// gets in is worked out once from the walls: each window is sampled toward the sun, and each sheet stops at the
// first wall or the floor, so no light appears through a slab or in the next room.
import * as THREE from 'three';

const MAX_LEN = 13;
// additive light that leaves the alpha channel alone: alpha above 1 marks glossy floors for the reflection pass
const ADD = {
  blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor,
  blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
};

// the nearest hit of a ray on the given boxes, slab method
function firstHit(o, d, boxes, maxT) {
  let best = maxT;
  for (const b of boxes) {
    let t0 = 1e-3, t1 = best, miss = false;
    for (const a of ['x', 'y', 'z']) {
      if (Math.abs(d[a]) < 1e-6) { if (o[a] < b.min[a] || o[a] > b.max[a]) { miss = true; break; } continue; }
      const p = (b.min[a] - o[a]) / d[a], q = (b.max[a] - o[a]) / d[a];
      t0 = Math.max(t0, Math.min(p, q)); t1 = Math.min(t1, Math.max(p, q));
      if (t0 > t1) { miss = true; break; }
    }
    if (!miss) best = t0;
  }
  return best;
}

export function buildSunbeams(windows, colliders, sun) {
  const toSun = sun.clone().normalize(), L = toSun.clone().negate();
  const walls = colliders.filter((c) => !c.glass && !c.staged && !c.bare);
  // every second sheet goes in the first half of the buffers: the lowest tier draws only that half, twice as bright
  const halves = [{ pos: [], along: [], across: [] }, { pos: [], along: [], across: [] }];
  const dust = [], dustSeed = [];

  for (const w of windows) {
    const n = new THREE.Vector3(w.nx, 0, w.nz);
    if (L.dot(n) < 0.08) continue;                                     // the sun is on the other side of this wall
    const side = new THREE.Vector3(w.nz ? 1 : 0, 0, w.nx ? 1 : 0);    // along the wall
    const at = (u, y) => new THREE.Vector3(w.x, y, w.z).addScaledVector(side, u).addScaledVector(n, 0.2);
    const y0 = w.y - w.h / 2, y1 = w.y + w.h / 2, hw = w.w / 2;
    // the part of the opening the sun reaches
    let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity, lit = 0;
    const NU = 12, NV = 10;
    for (let i = 0; i < NU; i++) for (let j = 0; j < NV; j++) {
      const u = -hw + (w.w * (i + 0.5)) / NU, y = y0 + (w.h * (j + 0.5)) / NV;
      const o = at(u, y).addScaledVector(n, -0.5);                     // from just outside the wall
      if (firstHit(o, toSun, walls, 60) < 60) continue;
      lit++; u0 = Math.min(u0, u); u1 = Math.max(u1, u); v0 = Math.min(v0, y); v1 = Math.max(v1, y);
    }
    if (lit < NU * NV * 0.12) continue;
    const reach = (p) => Math.min(MAX_LEN, p.y / -L.y, firstHit(p, L, walls, MAX_LEN));
    const sheet = (a, b, { pos, along, across }) => {
      const la = reach(a), lb = reach(b);
      const c = a.clone().addScaledVector(L, la), d = b.clone().addScaledVector(L, lb);
      for (const [p, t, v] of [[a, 0, 0], [b, 0, 1], [c, 1, 0], [b, 0, 1], [d, 1, 1], [c, 1, 0]]) {
        pos.push(p.x, p.y, p.z); along.push(t); across.push(v);
      }
    };
    const nu = Math.max(4, Math.round((u1 - u0) / 0.3));
    for (let i = 0; i <= nu; i++) { const u = u0 + ((u1 - u0) * i) / nu; sheet(at(u, v0), at(u, v1), halves[i % 2]); }
    // dust only where the light is
    const count = Math.round((u1 - u0) * (v1 - v0) * 46);
    for (let i = 0; i < count; i++) {
      const p = at(u0 + Math.random() * (u1 - u0), v0 + Math.random() * (v1 - v0));
      p.addScaledVector(L, Math.random() * reach(p) * 0.92);
      dust.push(p.x, p.y, p.z); dustSeed.push(Math.random());
    }
  }

  const time = { value: 0 };
  const g = new THREE.BufferGeometry();
  const [A, Z] = halves;
  g.setAttribute('position', new THREE.Float32BufferAttribute([...A.pos, ...Z.pos], 3));
  g.setAttribute('aAlong', new THREE.Float32BufferAttribute([...A.along, ...Z.along], 1));
  g.setAttribute('aAcross', new THREE.Float32BufferAttribute([...A.across, ...Z.across], 1));
  const beams = new THREE.Mesh(g, new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: THREE.DoubleSide, ...ADD, fog: false, toneMapped: false,
    uniforms: { uTime: time, uStrength: { value: 0.024 } },
    vertexShader: `attribute float aAlong, aAcross; varying float vT, vV, vNear; varying vec3 vP;
      void main() { vT = aAlong; vV = aAcross; vP = position; vNear = smoothstep(0.7, 4.0, -(modelViewMatrix * vec4(position, 1.0)).z); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform float uTime, uStrength; varying float vT, vV, vNear; varying vec3 vP;
      void main() {
        float ends = smoothstep(0.0, 0.08, vT) * (1.0 - smoothstep(0.55, 1.0, vT));
        float edge = smoothstep(0.0, 0.3, vV) * smoothstep(1.0, 0.7, vV);
        float slow = 0.75 + 0.25 * sin(vP.x * 1.7 + vP.z * 1.3 + vP.y * 2.1 + uTime * 0.23);
        gl_FragColor = vec4(vec3(1.0, 0.8, 0.55) * uStrength * 1.25 * ends * edge * slow * vNear, 1.0);
      }`,
  }));
  beams.frustumCulled = false;

  const dg = new THREE.BufferGeometry();
  dg.setAttribute('position', new THREE.Float32BufferAttribute(dust, 3));
  dg.setAttribute('aSeed', new THREE.Float32BufferAttribute(dustSeed, 1));
  const specks = new THREE.Points(dg, new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, ...ADD, fog: false, toneMapped: false,
    uniforms: { uTime: time, uScale: { value: 1 } },
    vertexShader: `attribute float aSeed; uniform float uTime, uScale; varying float vGlow;
      void main() {
        float s = aSeed * 6.283, t = uTime * (0.05 + aSeed * 0.07);
        vec3 p = position + vec3(sin(t + s) * 0.16, sin(t * 0.7 + s * 2.0) * 0.1, cos(t * 0.9 + s) * 0.16);
        vec4 mv = modelViewMatrix * vec4(p, 1.0);
        vGlow = 0.45 + 0.55 * sin(uTime * (0.4 + aSeed) + s * 3.0);
        gl_PointSize = clamp(uScale * (0.9 + aSeed * 1.4) * 6.0 / -mv.z, 1.0, 4.0);
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: `varying float vGlow;
      void main() {
        float d = length(gl_PointCoord - 0.5);
        gl_FragColor = vec4(vec3(1.0, 0.88, 0.7) * smoothstep(0.5, 0.05, d) * max(vGlow, 0.0) * 0.13, 1.0);
      }`,
  }));
  specks.frustumCulled = false;

  const group = new THREE.Group();
  group.add(beams, specks);
  return {
    group,
    tick(seconds) { time.value = seconds; },
    // fewer specks on the lowest tier, and their size follows the render resolution
    setQuality(q, pixelRatio) {
      dg.setDrawRange(0, q === 0 ? Math.floor(dustSeed.length * 0.5) : dustSeed.length);
      g.setDrawRange(0, q === 0 ? A.along.length : Infinity);
      beams.material.uniforms.uStrength.value = q === 0 ? 0.044 : 0.024;
      specks.material.uniforms.uScale.value = pixelRatio * 1.0;
    },
    stats: { sheets: (A.along.length + Z.along.length) / 6, dust: dustSeed.length },
  };
}
