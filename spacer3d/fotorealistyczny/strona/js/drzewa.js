// Drzewa jako prawdziwa geometria: gałęzie z rur, gałązki z kart z liśćmi ze skanów. Światło (niebo i słońce przebijające
// przez koronę) policzone z gęstości liści i zapisane w wierzchołkach; każdy liść jest osobno w słońcu albo w cieniu.
import * as THREE from 'three';

const DIR = 'assets/city/';
export const SUNL = [2.865, 2.407, 1.834], SKYL = [0.578, 0.679, 1.0];   // luminancja białej powierzchni: słońce i niebo (jak w Blenderze)

export async function loadTreeData(aniso = 4) {
  const tex = (f, wrap) => new Promise((ok, no) => new THREE.TextureLoader().load(DIR + f, (t) => {
    t.colorSpace = THREE.NoColorSpace; t.anisotropy = aniso; if (wrap) t.wrapS = t.wrapT = THREE.RepeatWrapping; ok(t);
  }, undefined, () => no(new Error(f))));
  const [head, buf, lis, nor, kora] = await Promise.all([
    fetch(DIR + 'drzewa.json').then((r) => r.json()), fetch(DIR + 'drzewa.bin').then((r) => r.arrayBuffer()), tex('lisc.webp'), tex('lisn.webp'), tex('kora.webp', true)]);
  const SP = ['lipa', 'klon', 'dab', 'brzoza'];
  return {
    tex: { lis, nor, kora },
    shapes: head.map((e) => ({ r: e.r, sp: SP.indexOf(e.gat), lod: e.lod.map((l) => {
      const at = (T, o, k) => new T(buf, o, k);
      return { n: l.n, tri: l.i / 3, pos: at(Int16Array, l.pos, l.n * 4), nrm: at(Int8Array, l.nrm, l.n * 4), kor: at(Int8Array, l.kor, l.n * 4), uv: at(Float32Array, l.uv, l.n * 2), li: at(Uint8Array, l.li, l.n * 4), idx: at(l.big ? Uint32Array : Uint16Array, l.idx, l.i) };
    }) })),
  };
}

export function treeGeometry(l, cap) {
  const g = new THREE.InstancedBufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(l.pos, 4, true));
  g.setAttribute('aN', new THREE.BufferAttribute(l.nrm, 4, true));
  g.setAttribute('aK', new THREE.BufferAttribute(l.kor, 4, true));
  g.setAttribute('aU', new THREE.BufferAttribute(l.uv, 2));
  g.setAttribute('aL', new THREE.BufferAttribute(l.li, 4, true));
  g.setIndex(new THREE.BufferAttribute(l.idx, 1));
  const p = new THREE.InstancedBufferAttribute(new Float32Array(cap * 4), 4), c = new THREE.InstancedBufferAttribute(new Float32Array(cap * 4), 4);
  p.setUsage(THREE.DynamicDrawUsage); c.setUsage(THREE.DynamicDrawUsage);
  g.setAttribute('iP', p); g.setAttribute('iC', c); g.instanceCount = 0;
  return g;
}

// iP = x, z, wysokość, odcień; iC = część wysokości w cieniu domów, widoczność (0..1, ujemna = odwrotny wzór), ściśnięcie korony, -
export function treeMaterial({ tex, sp, common, uniforms, out, Y0, raw = false }) {
  return new THREE.ShaderMaterial({
    side: THREE.DoubleSide,
    uniforms: { ...uniforms, tL: { value: tex.lis }, tN: { value: tex.nor }, tB: { value: tex.kora }, uSp: { value: sp } },
    vertexShader: `attribute vec4 iP, iC, aN, aK, aL; attribute vec2 aU;
      varying vec3 vW, vN, vK; varying vec2 vU; varying vec4 vL; varying float vY; flat varying vec4 vI;
      void main() {
        vec3 p = position.xyz * 1.2 * iP.z; p.xz *= iC.z;
        vW = p + vec3(iP.x, ${Y0.toFixed(1)}, iP.y); vN = aN.xyz; vK = aK.xyz; vU = aU; vL = aL; vY = position.y * 1.2; vI = vec4(iC.xy, iP.w, 0.0);
        gl_Position = projectionMatrix * viewMatrix * vec4(vW, 1.0);
      }`,
    fragmentShader: `${common}
      uniform sampler2D tL, tN, tB; uniform int uSp;
      varying vec3 vW, vN, vK; varying vec2 vU; varying vec4 vL; varying float vY; flat varying vec4 vI;
      const vec3 SUNL = vec3(${SUNL.join(',')}), SKYL = vec3(${SKYL.map((v) => v.toFixed(3)).join(',')});
      void main() {
        if (abs(vI.y) < 0.999) {   // przejście między dokładnościami: rozproszony wzór zamiast skoku
          float d = fract(52.9829189 * fract(dot(gl_FragCoord.xy + uFr, vec2(0.06711056, 0.00583715))));
          if (vI.y >= 0.0 ? d > vI.y : d <= -vI.y) discard;
        }
        vec3 V = normalize(cameraPosition - vW), S = normalize(uSunDir), c;
        float shade = vI.x > 0.0 ? smoothstep(vI.x - 0.06, vI.x + 0.06, vY) : 1.0, sky = vL.x * mix(0.72, 1.0, clamp(vY * 1.6, 0.0, 1.0));
        if (vL.z > 0.9) {
          vec4 t = texture2D(tL, vU);
          vec2 q = vU * 2048.0; float lod = max(0.0, 0.5 * log2(max(dot(dFdx(q), dFdx(q)), dot(dFdy(q), dFdy(q)))));
          // z daleka liść jest mniejszy niż piksel: ziarno przyklejone do gałązki zamiast rozmytej plamy
          vec2 cell = floor(vU * 2048.0 / exp2(ceil(max(lod, 0.0)))); vec3 h3 = fract(sin(vec3(dot(cell, vec2(12.989, 78.233)), dot(cell, vec2(39.346, 11.135)), dot(cell, vec2(73.156, 52.235))) + vI.z * 40.0) * 43758.5453);
          float far = clamp(lod * 0.5 - 0.4, 0.0, 1.0);
          if (t.a * (1.0 + 0.25 * far) < mix(0.5, 0.08 + 0.84 * h3.x, far)) discard;
          vec3 fg = normalize(cross(dFdx(vW), dFdy(vW))); if (abs(dot(fg, V)) < 0.10 + 0.22 * h3.y) discard;   // gałązka widziana z kantu nie zostawia smugi
          vec3 alb = t.rgb * t.rgb * 0.35, m = texture2D(tN, vU).xyz;
          float k = vI.z;                                                  // odcień drzewa: od chłodnej zieleni do lekko żółtej
          alb *= mix(vec3(0.88, 1.00, 0.76), vec3(1.26, 1.14, 0.62), k) * (0.76 + 0.40 * fract(k * 7.31));
          vec3 g = normalize(vN), px = dFdx(vW), py = dFdy(vW); vec2 ux = dFdx(vU), uy = dFdy(vU);
          float dt = ux.x * uy.y - ux.y * uy.x; vec3 T = normalize((px * uy.y - py * ux.y) * sign(dt) + 1e-6), B = normalize((py * ux.x - px * uy.x) * sign(dt) + 1e-6);
          vec2 nt = (m.xy * 2.0 - 1.0) * exp(-lod * 0.12);
          vec3 N = normalize(normalize(g + T * nt.x + B * nt.y) + normalize(vK) * 0.35);
          if (dot(N, V) < 0.0) N = -N;
          float id = mix(m.z, h3.y, far), lit = smoothstep(id - 0.10, id + 0.10, vL.y * 1.04) * shade;
          alb *= 1.0 + (h3.z - 0.5) * 0.5 * far;
          float nl = dot(N, S);
          vec3 trn = alb * vec3(1.15, 1.45, 0.45);                          // światło przechodzące przez liść jest żółtozielone
          c = SUNL * lit * (alb * max(nl, 0.0) + trn * max(-nl, 0.0) * 0.9);
          c += SKYL * sky * (alb * (0.62 + 0.38 * N.y) + trn * 0.22 * (1.0 - 0.5 * N.y));
          c += SUNL * alb * vec3(0.16, 0.24, 0.07) * (0.25 + 0.75 * vL.y) * shade * (0.3 + 0.7 * sky);   // światło krążące w koronie
          c += alb * vec3(0.10, 0.12, 0.05) * max(-N.y, 0.0);
          vec3 H = normalize(S + V); float nh = max(dot(N, H), 0.0), F = 0.04 + 0.96 * pow(1.0 - max(dot(N, V), 0.0), 5.0);
          c += SUNL * lit * max(nl, 0.0) * pow(nh, 26.0) * 0.045;             // woskowy połysk
          c += SKYL * sky * min(F, 0.35) * 0.10 * smoothstep(-0.2, 0.7, reflect(-V, N).y);
        } else {
          vec3 N = normalize(vN); if (dot(N, V) < 0.0) N = -N;
          float l = texture2D(tB, vU).r; l *= l;
          vec3 alb = uSp == 3 ? vec3(0.62, 0.58, 0.52) : uSp == 0 ? vec3(0.20, 0.165, 0.13) : uSp == 1 ? vec3(0.23, 0.195, 0.155) : vec3(0.19, 0.16, 0.125);
          alb *= l * 1.9;
          if (uSp == 3) {
            float thin = 1.0 - smoothstep(0.03, 0.16, vL.z);
            float bz = smoothstep(0.62, 0.8, fract(sin(floor(vU.y * 9.0) * 12.99 + floor(vU.x * 3.0) * 4.1) * 437.5)) * step(0.35, fract(vU.y * 9.0)) * step(fract(vU.y * 9.0), 0.62);
            alb = mix(vec3(0.50, 0.47, 0.42) * (0.75 + 0.5 * l), vec3(0.035, 0.03, 0.027), max(bz, 1.0 - smoothstep(0.03, 0.12, vY)) * 0.9); alb = mix(alb, vec3(0.085, 0.06, 0.05), thin);
          }
          c = alb * (SUNL * max(dot(N, S), 0.0) * vL.y * shade + SKYL * sky * (0.6 + 0.4 * N.y) + vec3(0.10, 0.12, 0.05) * (0.5 - 0.5 * N.y));
        }
        ${raw ? 'gl_FragColor = vec4(c, 1.0);' : `c = haze(c, vW);${out}`}
      }`,
  });
}
