// The park and street trees round the building, seen from the 8th floor: each tree is three crossed upright cards
// with a painted crown (branches, leaf clusters, gaps of sky) and one flat card of the crown seen from above.
// Instanced and alpha-tested: a few hundred thousand pixels of leaves for the price of 1700 cheap boxes.
import * as THREE from 'three';

let seed = 11;
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// a 1024² atlas: left half a tree from the side (trunk, branches, crown), right half the crown from above
function paintAtlas() {
  const N = 1024, H = N / 2;
  const cv = document.createElement('canvas');
  cv.width = cv.height = N;
  const g = cv.getContext('2d');
  const leafBlob = (x, y, r, light) => {
    const k = Math.max(0, Math.min(1, light + (rnd() - 0.5) * 0.35));
    const c = [58 + k * 105, 88 + k * 115, 40 + k * 62].map((v) => v | 0);
    g.fillStyle = `rgb(${c[0]},${c[1]},${c[2]})`;
    g.beginPath();
    g.ellipse(x, y, r * (0.7 + rnd() * 0.6), r * (0.5 + rnd() * 0.5), rnd() * Math.PI, 0, Math.PI * 2);
    g.fill();
  };
  // side view: trunk and branches, then the crown as lumps of leaves lit from the upper left, with holes
  for (const [cx, w] of [[H * 0.5, H * 0.07]]) {
    g.fillStyle = '#4a3c31';
    g.beginPath();
    g.moveTo(cx - w, N); g.lineTo(cx - w * 0.5, N * 0.45); g.lineTo(cx + w * 0.5, N * 0.45); g.lineTo(cx + w, N);
    g.fill();
    g.strokeStyle = '#4a3c31';
    for (let i = 0; i < 9; i++) {
      const y0 = N * (0.5 + rnd() * 0.25), a = (rnd() - 0.5) * 2.2;
      g.lineWidth = 3 + rnd() * 6;
      g.beginPath(); g.moveTo(cx, y0); g.lineTo(cx + Math.sin(a) * H * 0.35, y0 - Math.cos(a) * H * 0.5); g.stroke();
    }
  }
  const lobes = Array.from({ length: 8 }, () => [H * (0.22 + rnd() * 0.56), N * (0.12 + rnd() * 0.42), H * (0.16 + rnd() * 0.14)]);
  const inCrown = (x, y) => lobes.some(([lx, ly, lr]) => (x - lx) ** 2 + (y - ly) ** 2 < lr * lr);
  for (let i = 0; i < 9000; i++) {
    const x = rnd() * H, y = rnd() * N * 0.72;
    if (!inCrown(x, y)) continue;
    const light = 0.85 - (y / (N * 0.72)) * 0.55 - (x / H) * 0.25;
    leafBlob(x, y, 5 + rnd() * 9, light);
  }
  // gaps: punch small holes so the sky and the branches show through
  g.globalCompositeOperation = 'destination-out';
  for (let i = 0; i < 260; i++) {
    const x = rnd() * H, y = rnd() * N * 0.7;
    g.beginPath(); g.arc(x, y, 3 + rnd() * 9, 0, Math.PI * 2); g.fill();
  }
  g.globalCompositeOperation = 'source-over';
  // top view: a round leafy crown, brighter towards the sun
  const ox = H, oy = 0, R = H * 0.46;
  for (let i = 0; i < 9000; i++) {
    const a = rnd() * Math.PI * 2, d = Math.sqrt(rnd()) * R * (0.85 + 0.15 * Math.sin(a * 5 + 1));
    const x = ox + H / 2 + Math.cos(a) * d, y = oy + H / 2 + Math.sin(a) * d;
    const light = 0.7 - (Math.cos(a) * d) / R * 0.25 + (Math.sin(a) * d) / R * 0.2 - (d / R) * 0.15;
    leafBlob(x, y, 6 + rnd() * 10, light);
  }
  const t = new THREE.CanvasTexture(cv);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

// one tree, 1 m tall and 0.8 m wide, standing on the origin
function treeGeometry() {
  const pos = [], uv = [], nrm = [], card = [];
  // card = the card's own facing (zero for the flat crown layers): seen edge-on, a card fades out instead of showing a blade
  const quad = (pts, uvs, facing = [0, 0, 0]) => {
    for (const k of [0, 1, 2, 0, 2, 3]) { pos.push(...pts[k]); uv.push(...uvs[k]); nrm.push(0, 1, 0); card.push(...facing); }   // lit from above whichever way it turns
  };
  const w = 0.42, side = [[0, 0], [0.5, 0], [0.5, 1], [0, 1]];
  for (let i = 0; i < 3; i++) {
    const a = (i * Math.PI) / 3, cx = Math.cos(a) * w, cz = Math.sin(a) * w;
    const P = [[-cx, 0, -cz], [cx, 0, cz], [cx, 1, cz], [-cx, 1, -cz]];
    const f = [-Math.sin(a), 0, Math.cos(a)];
    quad(P, side, f);
    quad([P[1], P[0], P[3], P[2]], [side[1], side[0], side[3], side[2]], f);   // the back face too, without flipping the light
  }
  // the crown from above in three layers, each turned a little, so it has depth when you look down on it
  const top = [[0.5, 0.5], [1, 0.5], [1, 1], [0.5, 1]];
  for (const [y, r, a] of [[0.5, 0.36, 0.4], [0.68, 0.42, 1.3], [0.84, 0.3, 2.2]]) {
    const c = Math.cos(a) * r, s = Math.sin(a) * r;
    quad([[-c - s, y, -s + c], [c - s, y, s + c], [c + s, y, s - c], [-c + s, y, -s - c]], top);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(nrm, 3));
  g.setAttribute('aCard', new THREE.Float32BufferAttribute(card, 3));
  return g;
}

export function buildCityTrees(spots, ground) {
  const mat = new THREE.MeshStandardMaterial({ map: paintAtlas(), alphaTest: 0.42, roughness: 0.92, envMapIntensity: 0.6 });
  mat.onBeforeCompile = (sh) => {
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nattribute vec3 aCard; varying float vSide;')
      .replace('#include <project_vertex>', `#include <project_vertex>
        vec3 cardW = normalize(mat3(modelMatrix) * mat3(instanceMatrix) * (aCard + vec3(0.0, 1e-4, 0.0)));
        vec3 toEye = normalize(cameraPosition - (modelMatrix * instanceMatrix * vec4(position, 1.0)).xyz);
        vSide = length(aCard) < 0.5 ? 1.0 : smoothstep(0.12, 0.42, abs(dot(cardW, toEye)));`);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying float vSide;')
      .replace('#include <alphatest_fragment>', 'diffuseColor.a *= vSide;\n#include <alphatest_fragment>');
  };
  const trees = new THREE.InstancedMesh(treeGeometry(), mat, spots.length);
  const palette = ['#7f9c68', '#8aa266', '#96a865', '#a8a160', '#b8955a', '#7d9a6a', '#93ab72', '#748f60'].map((c) => new THREE.Color(c));
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
  spots.forEach(([x, z, h], i) => {
    const wide = h * (0.95 + rnd() * 0.35);
    m4.compose(v.set(x, ground, z), q.setFromAxisAngle(up, rnd() * Math.PI * 2), s.set(wide, h, wide));
    trees.setMatrixAt(i, m4);
    trees.setColorAt(i, palette[(rnd() * palette.length) | 0].clone().multiplyScalar(0.85 + rnd() * 0.25));
  });
  trees.receiveShadow = true;
  return trees;
}
