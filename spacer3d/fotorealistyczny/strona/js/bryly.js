// Elementy domów w 3D: balkony, gzymsy, lukarny, kominy, maszynownie, anteny. Każdy to prostopadłościan z listy
// domy.bin (przygotowanej razem z układem i mapą dachów), wszystkie rysowane jednym poleceniem.
import * as THREE from 'three';

const PAL = [[.68, .66, .61], [.50, .47, .42], [.74, .72, .67], [.82, .82, .80], [.05, .05, .055], [.35, .36, .37], [.35, .17, .11], [.62, .44, .24], [.40, .41, .42], [.10, .13, .15], [.30, .13, .09], [.19, .20, .21], [.80, .88, .88], [.42, .20, .12]];

export async function buildDetails(url, { mat, out, Y0, tint, sky, small }) {
  const buf = await fetch(url).then((r) => { if (!r.ok) throw new Error(url); return r.arrayBuffer(); });
  const n = Math.min(buf.byteLength / 16, small ? 6000 : 1e9), I = new Int16Array(buf), U = new Uint8Array(buf);
  const root = new THREE.Group(), list = [[], []];
  for (let i = 0; i < n; i++) list[U[i * 16 + 13] ? 1 : 0].push(i);               // posortowane od najbliższych
  list.forEach((L, glass) => {
    const a = new Float32Array(L.length * 3), b = new Float32Array(L.length * 3), c = new Float32Array(L.length * 3), k = new Float32Array(L.length * 2);
    L.forEach((i, j) => {
      const q = i * 8, v = (m) => I[q + m] * 0.02, col = PAL[U[i * 16 + 12]], t = U[i * 16 + 15], T = t ? tint(Math.floor((t - 1) / 6), (t - 1) % 6) : [1, 1, 1];
      a.set([v(0), v(4) + Y0, v(2)], j * 3); b.set([v(1), v(5) + Y0, v(3)], j * 3); c.set(col.map((x, m) => x * T[m] * T[m]), j * 3);
      k.set([U[i * 16 + 14] * 0.2 + Y0, U[i * 16 + 13] || (U[i * 16 + 12] === 8 || U[i * 16 + 12] === 5 ? 9 : 0)], j * 2);
    });
    const g = new THREE.InstancedBufferGeometry().copy(new THREE.BoxGeometry(1, 1, 1).translate(0.5, 0.5, 0.5));
    for (const [nm, arr, s] of [['iA', a, 3], ['iB', b, 3], ['iC', c, 3], ['iK', k, 2]]) g.setAttribute(nm, new THREE.InstancedBufferAttribute(arr, s));
    g.instanceCount = L.length;
    const m = new THREE.Mesh(g, mat({
      transparent: !!glass, depthWrite: !glass, uniforms: { tSky: { value: sky } },
      vertexShader: `attribute vec3 iA, iB, iC; attribute vec2 iK; varying vec3 vW, vC; flat varying vec3 vN, vD; varying vec3 vL; flat varying vec2 vK;
        void main() { vD = iB - iA; vL = position * vD; vW = iA + vL; vN = normal; vC = iC; vK = iK; gl_Position = projectionMatrix * viewMatrix * vec4(vW, 1.0); }`,
      fragmentShader: `uniform sampler2D tSky; varying vec3 vW, vC; flat varying vec3 vN, vD; varying vec3 vL; flat varying vec2 vK;
        void main() {
          vec3 N = vN, S = normalize(uSunDir), V = normalize(cameraPosition - vW); float sun = max(dot(N, S), 0.0) * smoothstep(-0.35, 0.35, vW.y - vK.x);
          vec3 amb = N.y > 0.5 ? vec3(0.52, 0.60, 0.74) : N.y < -0.5 ? vec3(0.26, 0.25, 0.24) : vec3(0.31, 0.33, 0.37);
          float low = mix(0.62, 1.0, smoothstep(0.0, 11.0, vW.y - (${Y0.toFixed(1)})));
          vec3 c = vC * 0.80 * (vec3(3.1, 2.7, 2.1) * sun + amb) * low; float al = 1.0;
          if (vK.y > 8.0 && abs(N.y) < 0.5 && vD.y > 0.6) { float w = fwidth(vL.y) + 1e-4; c *= mix(0.55 + 0.45 * smoothstep(0.02, 0.02 + w, abs(fract(vL.y / 0.12) - 0.5) * 0.12), 0.85, smoothstep(0.03, 0.08, w)); }   // żaluzje urządzeń na dachu
          ${glass ? `
          vec3 R = reflect(-V, N); float el = degrees(asin(clamp(R.y, 0.0, 1.0))); vec3 s = textureLod(tSky, vec2(atan(R.z, R.x) / 6.2831853 + 0.5, (el + 10.0) / 100.0), 3.0).rgb; s = min(s * s * 10.0, vec3(2.0));
          float F = 0.05 + 0.95 * pow(1.0 - abs(dot(N, V)), 5.0);
          if (vK.y < 1.5) { al = 0.24 + 0.6 * F; c = mix(c * 0.55, s, clamp(F / al + 0.15, 0.0, 1.0)); }
          else {                                                        // pionowe pręty; z daleka zlewają się w półprzezroczystą powierzchnię
            float u = vD.x > vD.z ? vL.x : vL.z, w = fwidth(u) + 1e-4, p = abs(fract(u / 0.115) - 0.5) * 0.115;
            al = mix(1.0 - smoothstep(0.011 - w * 0.5, 0.011 + w * 0.5, p), 0.24, smoothstep(0.02, 0.06, w));
          }` : ''}
          c = haze(c, vW);
          gl_FragColor = vec4(c, al);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
        }`,
    }));
    m.frustumCulled = false; if (glass) m.renderOrder = -5; root.add(m);
  });
  return root;
}
