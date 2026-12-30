// A walk through the listed penthouse for anyone: arrows or W A S D to walk, drag the mouse to look around,
// a menu of places, a plan you can click. No jumping, no running, no crosshair.
// Rendering aims at the listing photos: sky and sun, soft shadows, ambient occlusion, a photographic finish.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { FXAAShader } from 'three/addons/shaders/FXAAShader.js';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { pbrStart, pbrWait, pbrSetLevel, pbrMemoryMB } from './pbr.js';
import { makeRealTextures } from './realtex.js';
import { buildSunbeams } from './sunbeams.js';
import { loadBake, applyBake, bakedMaterials, bakeState } from './bake.js';
import { buildMirrors } from './mirrors.js';
import { loadCity } from './city2.js';
import { buildTerrace, dropRoof } from './taras.js';
import { createView } from './widok.js';
import { Steady, steadyFrame } from './ostrosc.js';
import { buildFlat, buildCity, roomAt, showBareRooms, ROOMS, STOPS, RF, SPIRAL } from './flat.js';

const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const $ = (id) => document.getElementById(id);
const frame = () => new Promise((r) => requestAnimationFrame(() => r()));

// ───────── renderer, scene, camera ─────────
const canvas = $('gl');
// no 3D at all (the browser blocks WebGL after a lost context, or the graphics card refuses): say what to do
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' }); }
catch (err) {
  document.getElementById('load-label').textContent = 'Przeglądarka wyłączyła grafikę 3D dla tej strony. Zamknij wszystkie okna przeglądarki, otwórz ją ponownie i wejdź jeszcze raz.';
  throw err;
}
renderer.shadowMap.enabled = true;
renderer.shadowMap.autoUpdate = false;                          // the sun stands still: shadows are drawn once, and again only when the scene changes
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
// AgX keeps bright windows and the sky from clipping to flat white and holds the hue of warm wood and stone;
// it reads flatter than ACES, so exposure goes up and the grade pass below gives back contrast and colour.
// ?tm=aces&exp=0.92 brings back the old look for comparison; ?exp=… alone tunes the AgX exposure.
const QS = new URLSearchParams(location.search);
const USE_ACES = QS.get('tm') === 'aces';
renderer.toneMapping = USE_ACES ? THREE.ACESFilmicToneMapping : THREE.AgXToneMapping;
renderer.toneMappingExposure = +(QS.get('exp') ?? (USE_ACES ? 0.92 : 1.9));
// phones and small touch screens start with the photo materials at 512 px
const FILM = QS.has('film');                                     // recording: full resolution and full photo maps on any screen
const PHONE = !FILM && matchMedia('(pointer: coarse)').matches && Math.min(screen.width, screen.height) < 900;
// Integrated and mobile graphics share little memory: the top tier (2K maps, 8192 shadows, 8x MSAA, ~0.8 GB) can make
// them drop the WebGL context and leave a white page. They start one tier lower; after a lost context the page
// reloads itself on the lowest tier (?q=0) instead of staying white.
const GPU = (() => { try { const gl = document.createElement('canvas').getContext('webgl'); const e = gl.getExtension('WEBGL_debug_renderer_info'); return e ? gl.getParameter(e.UNMASKED_RENDERER_WEBGL) : ''; } catch { return ''; } })();
const WEAK_GPU = /Intel|HD Graphics|UHD|Iris|Mali|Adreno|PowerVR|SwiftShader|llvmpipe|Basic Render/i.test(GPU);
// Safari pokazuje każdą kartę Apple jako „Apple GPU”: start na średnim poziomie, ale z pełną gęstością ekranu i prawem wejścia wyżej
const APPLE = /Apple GPU/i.test(GPU);
const kept = (() => { try { return sessionStorage.getItem('spacer-q'); } catch { return null; } })();   // po utracie grafiki strona wraca na najlżejszym poziomie
const START_Q = QS.has('q') ? +QS.get('q') : kept !== null ? +kept : null;
canvas.addEventListener('webglcontextlost', (e) => {
  e.preventDefault();
  if (START_Q === 0) return;                                      // already on the lowest tier: nothing lighter to try
  try { sessionStorage.setItem('spacer-q', '0'); } catch { const u = new URL(location.href); u.searchParams.set('q', '0'); location.replace(u.href); return; }
  location.reload();
});
// top tier knobs, for comparing on a strong machine: ?ss=1.5 render scale, ?shadow=4096 sun map, ?soft=0.75 sun
// radius in degrees (penumbra width), ?ssr=0 turns the floor reflections off, ?ssr=0.8 makes them stronger
const SS = +(QS.get('ss') ?? 0);
const SUN_SOFT = +(QS.get('soft') ?? 0.75);
const SSR_STRENGTH = +(QS.get('ssr') ?? 0.6);

// Soft sun shadows with contact hardening (PCSS) for the top tier. Three's plain PCF branch is replaced; the
// middle and lowest tiers use PCFSoftShadowMap and never reach it. shadow.radius carries the penumbra scale
// (texels of blur per unit of shadow depth between blocker and receiver), set in shadowsFor(). A receiver-plane
// depth bias, from the screen-space slope of the shadow coordinate, keeps the wide kernel from shadowing the
// surface itself on the floor, which the low sun hits at a grazing angle.
const PCSS = `
	#define PCSS_BLOCKER 32
	#define PCSS_FILTER 64
	vec2 pcssTap( int i, float n, float rot ) {
		float r = sqrt( ( float( i ) + 0.5 ) / n );
		float a = float( i ) * 2.39996323 + rot;
		return vec2( cos( a ), sin( a ) ) * r;
	}
	float pcssShadow( sampler2D map, vec2 size, float k, vec3 c ) {
		vec2 texel = vec2( 1.0 ) / size;
		vec3 cx = dFdx( c ), cy = dFdy( c );
		float det = cx.x * cy.y - cx.y * cy.x;
		vec2 slope = abs( det ) > 1e-14 ? vec2( cy.y * cx.z - cx.y * cy.z, cx.x * cy.z - cy.x * cx.z ) / det : vec2( 0.0 );
		slope = clamp( slope * texel, vec2( -6e-4 ), vec2( 6e-4 ) );     // depth change per texel along the surface
		float rot = 6.2831853 * fract( 52.9829189 * fract( dot( gl_FragCoord.xy, vec2( 0.06711056, 0.00583715 ) ) ) );
		float searchR = clamp( k * 0.04, 3.0, 48.0 );
		float zb = 0.0, nb = 0.0;
		for ( int i = 0; i < PCSS_BLOCKER; i ++ ) {
			vec2 o = pcssTap( i, float( PCSS_BLOCKER ), rot ) * searchR;
			float d = unpackRGBAToDepth( texture2D( map, c.xy + o * texel ) );
			if ( d < c.z + dot( o, slope ) - 2e-5 ) { zb += d; nb += 1.0; }
		}
		if ( nb < 0.5 ) return 1.0;
		zb /= nb;
		float pen = clamp( ( c.z - zb ) * k, 0.75, 48.0 );
		float s = 0.0;
		for ( int i = 0; i < PCSS_FILTER; i ++ ) {
			vec2 o = pcssTap( i, float( PCSS_FILTER ), rot + 1.3 ) * pen;
			s += texture2DCompare( map, c.xy + o * texel, c.z + dot( o, slope ) - 2e-5 );
		}
		return s / float( PCSS_FILTER );
	}
`;
{
  const src = THREE.ShaderChunk.shadowmap_pars_fragment;
  const out = src
    .replace('float getShadow( sampler2D shadowMap', PCSS + '\tfloat getShadow( sampler2D shadowMap')
    .replace(/#if defined\( SHADOWMAP_TYPE_PCF \)(\s*)vec2 texelSize/, '#if defined( SHADOWMAP_TYPE_PCF )$1shadow = pcssShadow( shadowMap, shadowMapSize, shadowRadius, shadowCoord.xyz );\n\t\t#elif 0$1vec2 texelSize');
  if (out.includes('pcssShadow( shadowMap')) THREE.ShaderChunk.shadowmap_pars_fragment = out;
  else console.warn('PCSS patch did not apply; plain PCF shadows');
}

const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2('#c4c3bb', 0.00048);           // warm late-day haze: the city softens with distance, as it does in photos
const camera = new THREE.PerspectiveCamera(68, 1, 0.08, 6000);

// The sun disc, drawn over the finished picture so the tone mapping cannot bleach it: a yellow-orange disc with an
// orange glow, hidden when a wall, a ceiling or the roof stands between the eye and the sun (window glass does not).
const sunScene = new THREE.Scene();
const sunSprite = (() => {
  const N = 256, cv = document.createElement('canvas');
  cv.width = cv.height = N;
  const g = cv.getContext('2d'), m = N / 2;
  const glow = g.createRadialGradient(m, m, 0, m, m, m);
  glow.addColorStop(0, 'rgba(255,225,170,.5)'); glow.addColorStop(0.25, 'rgba(255,215,150,.16)'); glow.addColorStop(1, 'rgba(255,210,150,0)');
  g.fillStyle = glow; g.fillRect(0, 0, N, N);
  const disc = g.createRadialGradient(m, m, 0, m, m, N * 0.075);
  disc.addColorStop(0, 'rgb(255,255,250)'); disc.addColorStop(0.55, 'rgb(255,252,235)'); disc.addColorStop(0.9, 'rgb(255,244,210)'); disc.addColorStop(1, 'rgba(255,235,190,0)');
  g.fillStyle = disc; g.beginPath(); g.arc(m, m, N * 0.075, 0, Math.PI * 2); g.fill();
  const t = new THREE.CanvasTexture(cv);
  t.colorSpace = THREE.SRGBColorSpace;
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, depthTest: false, depthWrite: false, transparent: true, toneMapped: false, fog: false }));
  sunScene.add(sp);
  return sp;
})();
const sunBlocked = (o, d) => {
  for (const b of C) {
    if (b.glass) continue;
    let t0 = 0, t1 = 400, hit = true;
    for (const a of ['x', 'y', 'z']) {
      if (Math.abs(d[a]) < 1e-6) { if (o[a] < b.min[a] || o[a] > b.max[a]) { hit = false; break; } continue; }
      const p = (b.min[a] - o[a]) / d[a], q = (b.max[a] - o[a]) / d[a];
      t0 = Math.max(t0, Math.min(p, q)); t1 = Math.min(t1, Math.max(p, q));
      if (t0 > t1) { hit = false; break; }
    }
    if (hit) return true;
  }
  return false;
};
function drawSun() {
  if (overview) return;
  const d = SUN.clone().normalize();
  if (sunBlocked(camera.position, d)) return;
  sunSprite.position.copy(camera.position).addScaledVector(d, 1000);
  sunSprite.scale.setScalar(1000 * Math.tan(THREE.MathUtils.degToRad(7)) * 2);
  const auto = renderer.autoClear;
  renderer.autoClear = false;
  renderer.render(sunScene, camera);
  renderer.autoClear = auto;
}
camera.rotation.order = 'YXZ';

// sun: low and golden, so it reaches deep into the rooms; light does more for the picture here than any model
const SUN_ELEVATION = +(QS.get('sun') ?? 28);
const SUN = new THREE.Vector3().setFromSphericalCoords(1, THREE.MathUtils.degToRad(90 - SUN_ELEVATION), THREE.MathUtils.degToRad(145));

// a clear autumn sky as in the photos: deep blue overhead, pale at the horizon, a warm glow round the sun
let mirrors = null, skyDome = null, newDome = null;
function sky() {
  const make = () => new THREE.Mesh(new THREE.SphereGeometry(4000, 48, 24), new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { uSun: { value: SUN.clone().normalize() } },
    vertexShader: 'varying vec3 vDir; void main() { vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform vec3 uSun; varying vec3 vDir;
      void main() {
        vec3 d = normalize(vDir);
        float h = d.y;
        vec3 zenith = vec3(0.10, 0.27, 0.66) * 1.45, horizon = vec3(0.86, 0.82, 0.76) * 1.25, ground = vec3(0.42, 0.44, 0.42);
        vec3 c = mix(horizon, zenith, pow(clamp(h, 0.0, 1.0), 0.45));
        c = mix(c, ground, smoothstep(0.0, -0.08, h));
        float s = max(dot(d, uSun), 0.0);
        // the sun disc kept dim enough that the tone mapping leaves it orange-yellow, with a warm halo round it
        c += vec3(1.0, 0.52, 0.12) * (pow(s, 40.0) * 0.3 + pow(s, 8.0) * 0.22);
        gl_FragColor = vec4(c, 1.0);
      }`,
  }));
  skyDome = make();
  scene.add(skyDome);
  const envScene = new THREE.Scene();
  envScene.add(make());
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(envScene, 0, 0.1, 5000).texture;
  envReady = hdrEnvironment(pmrem);

  // the soft daylight bouncing round white rooms: a sky-and-floor fill under the image-based light
  // the ground colour stands in for sunlight bounced warm off the oak floor
  hemi = new THREE.HemisphereLight('#fff1e2', '#f0d8bf', +(QS.get('hemi') ?? (USE_ACES ? 1.05 : 1.05)));
  hemiBase = hemi.intensity;
  scene.add(hemi);
  if (quality === 0) hemi.intensity = hemiBase * 0.86;
  const sun = new THREE.DirectionalLight('#ffffff', +(QS.get('sunI') ?? 9)); sun.color.setRGB(1, 0.84, 0.64, THREE.LinearSRGBColorSpace);   // golden-orange and not so strong that the tone mapping bleaches it white
  sun.position.copy(SUN).multiplyScalar(80).add(new THREE.Vector3(11, 0, 8));
  sun.target.position.set(11, 0, 8);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -24, right: 24, top: 24, bottom: -24, near: 20, far: 160 });
  sun.shadow.bias = -0.00025;
  sun.shadow.normalBias = 0.025;
  sun.shadow.radius = 3;
  scene.add(sun, sun.target);
  return sun;
}

// Image-based light from a real sky (Poly Haven kloofendal_48d_partly_cloudy_puresky): clouds and a true sky
// gradient in the reflections and the bounce. The visible sky stays the dome above (the view of Powiśle).
// The HDRI is turned so its bright side sits where our sun is, its sun disc is clipped (the directional light
// already is the sun; left in, it would light the rooms from everywhere), and it is scaled to the old dome's
// brightness so the envMapIntensity values of the materials keep their meaning. Below the horizon: city ground.
let envReady = Promise.resolve();
const HDR = { url: 'assets/hdri/sky_1k.hdr', rot: 1.557, clip: 5, scale: 1.5 };
function hdrEnvironment(pmrem) {
  return new Promise((resolve) => {
    new RGBELoader().load(HDR.url, (hdr) => {
      hdr.wrapS = THREE.RepeatWrapping;
      const geo = new THREE.SphereGeometry(100, 64, 32);
      const mat = new THREE.ShaderMaterial({
        side: THREE.BackSide, depthWrite: false,
        uniforms: { tSky: { value: hdr }, uRot: { value: HDR.rot }, uClip: { value: HDR.clip }, uScale: { value: HDR.scale } },
        vertexShader: 'varying vec3 vDir; void main() { vDir = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
        fragmentShader: `uniform sampler2D tSky; uniform float uRot, uClip, uScale; varying vec3 vDir;
          void main() {
            vec3 d = normalize(vDir);
            float u = fract((atan(d.z, d.x) + uRot) * 0.15915494 + 0.5);
            float v = asin(clamp(d.y, -1.0, 1.0)) * 0.31830989 + 0.5;
            vec3 c = min(texture2D(tSky, vec2(u, v)).rgb, vec3(uClip)) * uScale;
            c = mix(c, vec3(0.40, 0.38, 0.35), smoothstep(0.0, -0.12, d.y));
            gl_FragColor = vec4(c, 1.0);
          }`,
      });
      const envScene = new THREE.Scene();
      envScene.add(new THREE.Mesh(geo, mat));
      const old = scene.environment;
      scene.environment = pmrem.fromScene(envScene, 0, 0.1, 500).texture;
      old?.dispose();
      hdr.dispose(); geo.dispose(); mat.dispose();
      resolve();
    }, undefined, (e) => { console.warn('HDRI not loaded, keeping the dome light', e); resolve(); });
  });
}

// ───────── post: AO, bloom, a photographic finish ─────────
let composer = null, aoPass = null;
const grade = new ShaderPass({
  // AgX gives a softer, paler image than ACES: a little more S-curve and saturation brings it to the photos
  uniforms: { tDiffuse: { value: null }, uTime: { value: 0 }, uContrast: { value: USE_ACES ? 0.2 : 0.34 }, uSat: { value: +(QS.get('sat') ?? (USE_ACES ? 1.08 : 1.04)) },
    uBlack: { value: +(QS.get('black') ?? 0.018) }, uWarm: { value: new THREE.Vector3(+(QS.get('wr') ?? 0.985), 1.0, +(QS.get('wb') ?? 1.04)) } },
  vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float uTime, uContrast, uSat, uBlack; uniform vec3 uWarm; varying vec2 vUv;
    void main() {
      vec4 c = texture2D(tDiffuse, vUv);
      c.rgb = max(c.rgb - uBlack, 0.0) / (1.0 - uBlack);                  // a real black point: AgX lifts the shadows grey
      c.rgb = mix(c.rgb, smoothstep(0.0, 1.0, c.rgb), uContrast);        // photographic S-curve
      float l = dot(c.rgb, vec3(0.2126, 0.7152, 0.0722));
      c.rgb = mix(vec3(l), c.rgb, uSat);                                 // rich colour, the sunlit patches keep their orange
      vec2 d = vUv - 0.5;
      c.rgb *= uWarm;                                                     // warm, but white walls stay white-ish (sun and bounce are warm already)
      c.rgb *= 1.0 - dot(d, d) * 0.55;
      float n = fract(sin(dot(vUv * vec2(1123.0, 733.0) + uTime, vec2(12.9898, 78.233))) * 43758.5453);
      c.rgb += (n - 0.5) * 0.003 * (c.r + c.g + c.b);
      gl_FragColor = c;
    }`,
});
// Screen-space reflections, top tier only: the oiled oak floor and the polished stone mirror the windows, the
// furniture standing on them and the sunlit walls, softly. Which pixels reflect, and how much, comes from the
// alpha of N8AO's beauty buffer (pbr.js writes 1 + strength there for those materials); depth from its depth
// texture. Normals come from the depth itself (the floor and worktops are flat), the ray is marched in view space
// with growing steps, refined by bisection, and faded at the screen edges and with distance.
const ssrPass = new ShaderPass({
  uniforms: {
    tDiffuse: { value: null }, tBeauty: { value: null }, tDepth: { value: null },
    uProj: { value: camera.projectionMatrix }, uProjInv: { value: camera.projectionMatrixInverse },
    uRes: { value: new THREE.Vector2(1, 1) }, uStrength: { value: SSR_STRENGTH },
  },
  vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse, tBeauty, tDepth; uniform mat4 uProj, uProjInv; uniform vec2 uRes; uniform float uStrength;
    varying vec2 vUv;
    float viewZ(vec2 uv) {
      float n = texture2D(tDepth, uv).x * 2.0 - 1.0;
      return -uProj[3][2] / (n + uProj[2][2]);
    }
    vec3 viewPos(vec2 uv) {
      vec4 p = uProjInv * vec4(vec3(uv, texture2D(tDepth, uv).x) * 2.0 - 1.0, 1.0);
      return p.xyz / p.w;
    }
    vec2 toUv(vec3 q) { vec4 c = uProj * vec4(q, 1.0); return c.xy / c.w * 0.5 + 0.5; }
    void main() {
      vec4 c = texture2D(tDiffuse, vUv);
      float m = clamp(texture2D(tBeauty, vUv).a - 1.0, 0.0, 1.0);
      if (m < 0.01 || uStrength <= 0.0) { gl_FragColor = c; return; }
      vec2 px = 1.0 / uRes;
      vec3 P = viewPos(vUv);
      vec3 Pr = viewPos(vUv + vec2(px.x, 0.0)), Pl = viewPos(vUv - vec2(px.x, 0.0));
      vec3 Pu = viewPos(vUv + vec2(0.0, px.y)), Pd = viewPos(vUv - vec2(0.0, px.y));
      vec3 dx = abs(Pr.z - P.z) < abs(P.z - Pl.z) ? Pr - P : P - Pl;
      vec3 dy = abs(Pu.z - P.z) < abs(P.z - Pd.z) ? Pu - P : P - Pd;
      vec3 N = normalize(cross(dx, dy));
      vec3 V = normalize(P);
      if (dot(N, V) > 0.0) N = -N;
      vec3 R = reflect(V, N);
      float ndv = clamp(dot(N, -V), 0.0, 1.0);
      float F = 0.04 + 0.96 * pow(1.0 - ndv, 5.0);
      float noise = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
      vec3 o = P + N * (0.004 + 0.002 * -P.z);
      float t = 0.04 * (0.6 + 0.8 * noise), prevT = 0.0, hitT = -1.0;
      for (int i = 0; i < 56; i++) {
        vec3 q = o + R * t;
        if (q.z > -0.1) break;
        vec2 uv = toUv(q);
        if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) break;
        float dz = viewZ(uv) - q.z;
        if (dz > 0.0 && dz < 0.12 + t * 0.06) {
          float a = prevT, b = t;
          for (int j = 0; j < 7; j++) {
            float mid = 0.5 * (a + b);
            vec3 qm = o + R * mid;
            if (viewZ(toUv(qm)) - qm.z > 0.0) b = mid; else a = mid;
          }
          hitT = b; break;
        }
        prevT = t; t = t * 1.1 + 0.02;
      }
      if (hitT < 0.0) { gl_FragColor = c; return; }
      vec2 huv = toUv(o + R * hitT);
      vec2 e = smoothstep(0.0, 0.08, huv) * (1.0 - smoothstep(0.92, 1.0, huv));
      float fade = e.x * e.y * (1.0 - smoothstep(3.0, 9.0, hitT));
      vec3 qh = o + R * hitT;                                  // trafienie w pustkę za krawędzią mebla = brak odbicia
      fade *= 1.0 - smoothstep(0.02, 0.07, abs(viewZ(huv) - qh.z) - 0.01 * hitT);
      // the less glossy the surface, the wider the reflection is smeared
      float blur = (1.0 - m) * min(hitT, 4.0) * 0.012 / max(-P.z, 0.5);
      vec3 refl = texture2D(tDiffuse, huv).rgb * 0.4;
      refl += texture2D(tDiffuse, huv + vec2(blur, 0.0)).rgb * 0.15 + texture2D(tDiffuse, huv - vec2(blur, 0.0)).rgb * 0.15;
      refl += texture2D(tDiffuse, huv + vec2(0.0, blur)).rgb * 0.15 + texture2D(tDiffuse, huv - vec2(0.0, blur)).rgb * 0.15;
      float w = clamp(uStrength * m * (0.12 + F) * fade, 0.0, 0.85);
      gl_FragColor = vec4(c.rgb + w * (refl - c.rgb * 0.3), c.a);
    }`,
});
// ShaderPass clones its uniforms: point these back at the live camera matrices (fov changes on resize)
ssrPass.uniforms.uProj.value = camera.projectionMatrix;
ssrPass.uniforms.uProjInv.value = camera.projectionMatrixInverse;

// Quality follows the measured frame rate on its own. Top (desktops start here) = full-resolution Ultra AO,
// 8x MSAA, render scale up to the screen's pixel ratio, 2K photo maps, 8192 soft (PCSS) sun shadows and floor
// reflections; middle = half-res AO, FXAA, 1K maps, 4096 shadows; low = no AO, 512 maps, 2048 shadows.
let N8AOPass = null, sunLight = null;
let quality = START_Q ?? (PHONE || ((WEAK_GPU || APPLE) && !FILM) ? 1 : 2), ceiling = START_Q ?? (WEAK_GPU && !FILM ? 1 : 2), hemi = null, hemiBase = 1, beams = null;
const maxSamples = () => Math.min(renderer.getPixelRatio() > 1.4 ? 4 : 8, renderer.capabilities.maxSamples || 0);
async function post() {
  try { ({ N8AOPass } = await import('n8ao')); } catch (e) { console.warn('N8AO not available', e); }
  applyQuality(quality);
}
// Gęstość obrazu: ostro od pierwszej klatki (do 2 pikseli na punkt ekranu). Słaby sprzęt najpierw dostaje trochę
// mniejszą gęstość w ruchu (resScale), a gdy kamera stanie, wraca pełna.
let ringKey = 0, resScale = 1, fullRes = false, steady = null, fxaaPass = null;
function pixelRatioFor(q) {
  if (q === 2 && FILM) return ((SS || 1.5) * 1920) / innerWidth;
  if (q === 2 && SS) return SS;
  const top = q === 0 ? Math.min(devicePixelRatio, 1.5) : Math.min(devicePixelRatio, 2);
  return fullRes ? top : Math.max(top * resScale, Math.min(devicePixelRatio, 0.75));
}
function setDensity() {
  const r = pixelRatioFor(quality);
  if (!composer || Math.abs(r - renderer.getPixelRatio()) < 0.01) return;
  renderer.setPixelRatio(r); composer.setPixelRatio(r); resize(); beams?.setQuality(quality, r); steady?.reset();
}
// the sun's shadow: drawn once, so its size costs memory, not frames
function shadowsFor(q) {
  renderer.shadowMap.type = q === 2 ? THREE.PCFShadowMap : THREE.PCFSoftShadowMap;   // PCF is the PCSS branch (see the patch at the top)
  renderer.shadowMap.needsUpdate = true;
  if (!sunLight) return;
  const s = sunLight.shadow, cam = s.camera;
  const big = +(QS.get('shadow') ?? (renderer.capabilities.maxTextureSize >= 16384 ? 8192 : 4096));
  const size = Math.min(q === 2 ? big : q === 1 ? 4096 : 2048, renderer.capabilities.maxTextureSize);
  if (s.mapSize.x !== size || !s.map) { s.mapSize.setScalar(size); s.map?.dispose(); s.map = null; }
  if (q === 2) {
    // penumbra: blocker-to-receiver distance x the tangent of the sun's apparent radius, in shadow-map texels
    const texel = (cam.right - cam.left) / size;
    s.radius = ((cam.far - cam.near) * Math.tan(THREE.MathUtils.degToRad(SUN_SOFT))) / texel;
    s.bias = -0.00004;                       // the slope bias in the shader does the rest: no acne, no light leaking under walls
    s.normalBias = 0.012;
  } else {
    s.radius = 3; s.bias = -0.00025; s.normalBias = 0.025;
  }
}
function applyQuality(q) {
  quality = q;
  pbrSetLevel(PHONE ? Math.min(q, 1) : q);                                     // photo maps: 2K / 1K / 512 px
  renderer.setPixelRatio(pixelRatioFor(q));
  renderer.setSize(innerWidth, innerHeight, false);
  const w = innerWidth, h = innerHeight;
  for (const p of composer?.passes ?? []) if (p !== grade && p !== ssrPass && p !== steady) p.dispose?.();
  composer?.dispose?.();
  const useAO = !!N8AOPass && q > 0;
  composer = new EffectComposer(renderer, new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: q === 2 && !useAO ? maxSamples() : 0 }));
  composer.setPixelRatio(renderer.getPixelRatio());
  aoPass = null;
  if (useAO) {
    aoPass = new N8AOPass(scene, camera, w, h);
    aoPass.setQualityMode(q === 2 ? 'Ultra' : 'Performance');
    // no transparency pass: it would read the sunbeams as a mask and switch the shading off behind them
    Object.assign(aoPass.configuration, {
      aoRadius: baked ? 0.5 : q === 2 ? 1.2 : 1.1, distanceFalloff: q === 2 ? 1.0 : 0.8, intensity: baked ? 1.3 : q === 2 ? 3.0 : 2.8,
      gammaCorrection: false, halfRes: q < 2, autoDetectTransparency: false, transparencyAware: false,
    });
    // the scene is drawn into N8AO's own buffer: that is where the top tier's multisampling has to be
    if (q === 2) aoPass.beautyRenderTarget.samples = maxSamples();
    composer.addPass(aoPass);
  } else composer.addPass(new RenderPass(scene, camera));
  composer.setSize(w, h);
  if (q === 2 && aoPass && SSR_STRENGTH > 0) {
    ssrPass.uniforms.tBeauty.value = aoPass.beautyRenderTarget.texture;
    ssrPass.uniforms.tDepth.value = aoPass.beautyRenderTarget.depthTexture;
    ssrPass.uniforms.uRes.value.set(w * renderer.getPixelRatio(), h * renderer.getPixelRatio());
    composer.addPass(ssrPass);
  }
  // bloom only on what is really bright (the sky in the windows, the sun on glass and white walls), and small
  if (q > 0) composer.addPass(new UnrealBloomPass(new THREE.Vector2(w, h), q === 2 ? 0.14 : 0.12, 0.5, 1.25));
  composer.addPass(new OutputPass());
  if (q < 2) {                                                    // the top tier has real multisampling; here edges and thin cords are smoothed after the fact
    const fxaa = new ShaderPass(FXAAShader);
    fxaa.uniforms.resolution.value.set(1 / (w * renderer.getPixelRatio()), 1 / (h * renderer.getPixelRatio()));
    composer.addPass(fxaa); fxaaPass = fxaa;
  }
  steady?.dispose();
  steady = new Steady(w * renderer.getPixelRatio(), h * renderer.getPixelRatio());
  composer.addPass(steady);
  composer.addPass(grade);
  shadowsFor(q);
  beams?.setQuality(q, renderer.getPixelRatio());
  if (hemi) hemi.intensity = hemiBase * (q === 0 ? 0.86 : 1);     // without ambient occlusion the rooms read paler
}
// Płynność mierzona co około 2 s z typowej (środkowej) klatki, więc jedno przycięcie przy wczytywaniu niczego nie psuje.
// Pierwsze 3 s po wejściu i chwila po każdej zmianie się nie liczą. Najpierw maleje gęstość, dopiero potem poziom.
const dts = [];
let fixedQuality = false, warm = 3, good = 0;
function autoQuality(dt) {
  if (fixedQuality || !walking || document.hidden) return;
  if (warm > 0) { warm -= Math.min(dt, 0.1); dts.length = 0; return; }
  if (fullRes) return;                                              // stojący obraz w pełnej gęstości nie świadczy o płynności chodzenia
  dts.push(dt);
  if (dts.length < 100 && dts.reduce((a, b) => a + b, 0) < 2) return;
  const fps = 1 / dts.sort((a, b) => a - b)[dts.length >> 1];
  dts.length = 0;
  const change = (q) => { applyQuality(q); warm = 1.5; good = 0; };
  if (fps < 28) {
    if (resScale > 0.6 && !(quality === 2 && fps < 12)) { resScale = resScale > 0.85 ? 0.8 : 0.6; setDensity(); warm = 1; good = 0; }
    else if (quality > 0) { ceiling = quality - 1; resScale = 0.8; change(quality - 1); }
  } else if (fps > 52) {
    if (++good < 3) return;
    good = 0;
    if (resScale < 1) { resScale = resScale < 0.7 ? 0.8 : 1; setDensity(); warm = 1; }
    else if (quality < Math.min(ceiling, PHONE ? 1 : 2)) change(quality + 1);
  } else good = 0;
}

// ───────── the visitor ─────────
// walking pace, stairs climbed automatically, no jumping and no running
const R = 0.26, HGT = 1.75, EYE = 1.62, STEP = 0.25;
const WALK = 1.5, TURN = 1.7, G = 17;
const me = { x: 0, y: 0, z: 0, vx: 0, vz: 0, vy: 0, yaw: 0, pitch: -0.05, grounded: true, eye: 0, bob: 0 };
function place(s) { Object.assign(me, { x: s.x, y: s.y, z: s.z, yaw: s.yaw, pitch: -0.05, vx: 0, vz: 0, vy: 0, eye: s.y + EYE }); }

let C = [];
function pushOut(px, pz, feet, step) {
  for (let it = 0; it < 4; it++) {
    let moved = false;
    for (const c of C) {
      if (c.max.y <= feet + step || c.min.y >= feet + HGT || (c.stair && feet > 0.1)) continue;
      const cx = clamp(px, c.min.x, c.max.x), cz = clamp(pz, c.min.z, c.max.z);
      const dx = px - cx, dz = pz - cz, d2 = dx * dx + dz * dz;
      if (d2 >= R * R) continue;
      if (d2 > 1e-10) { const d = Math.sqrt(d2); px = cx + (dx / d) * R; pz = cz + (dz / d) * R; }
      else {
        const l = px - c.min.x, rr = c.max.x - px, b = pz - c.min.z, f = c.max.z - pz, m = Math.min(l, rr, b, f);
        if (m === l) px = c.min.x - R; else if (m === rr) px = c.max.x + R; else if (m === b) pz = c.min.z - R; else pz = c.max.z + R;
      }
      moved = true;
    }
    if (!moved) break;
  }
  return [px, pz];
}
// the spiral stair walks as one continuous ramp, read from the angle round its column: no gaps between the treads
// near the column to fall through, no stumbling down a step at the outer edge. It starts just west of north.
function stairAt(px, pz) {
  const dx = px - SPIRAL.x, dz = pz - SPIRAL.z;
  if (Math.hypot(dx, dz) > SPIRAL.r + 0.1) return -Infinity;
  const deg = (Math.atan2(dz, dx) * 180 / Math.PI + 103 + 720) % 360 - 13;
  return Math.min(RF, Math.max(0, (deg / 22.5 + 1) * SPIRAL.rise));
}
function groundAt(px, pz, limit, r = R * 0.6) {
  const s = stairAt(px, pz);
  let g = s <= limit ? s : -Infinity;
  for (const c of C) {
    if (c.stair || c.max.y > limit) continue;          // the treads only stop you walking in under the stair
    if (px + r < c.min.x || px - r > c.max.x || pz + r < c.min.z || pz - r > c.max.z) continue;
    if (c.max.y > g) g = c.max.y;
  }
  return g;
}

const keys = new Set();
const touch = { mx: 0, mz: 0 };
function step(dt) {
  let f = 0, s = 0, turn = 0;
  if (keys.has('KeyW') || keys.has('ArrowUp')) f += 1;
  if (keys.has('KeyS') || keys.has('ArrowDown')) f -= 1;
  if (keys.has('KeyD')) s += 1;
  if (keys.has('KeyA')) s -= 1;
  if (keys.has('ArrowLeft')) turn += 1;
  if (keys.has('ArrowRight')) turn -= 1;
  me.yaw += turn * TURN * dt;
  f += touch.mz; s += touch.mx;
  const auto = steer();
  const len = Math.hypot(f, s);
  if (len > 1) { f /= len; s /= len; }
  const sin = Math.sin(me.yaw), cos = Math.cos(me.yaw);
  let wx = (-sin * f + cos * s) * WALK, wz = (-cos * f - sin * s) * WALK;
  if (auto && !f && !s) { wx = auto.x * WALK * 1.3; wz = auto.z * WALK * 1.3; }
  const k = 1 - Math.exp(-10 * dt);
  me.vx += (wx - me.vx) * k;
  me.vz += (wz - me.vz) * k;

  const n = Math.max(1, Math.ceil((Math.hypot(me.vx, me.vz) * dt) / 0.06));
  for (let i = 0; i < n; i++) {
    [me.x, me.z] = pushOut(me.x + (me.vx * dt) / n, me.z + (me.vz * dt) / n, me.y, me.grounded ? STEP : 0.05);
    if (me.grounded) { const g = groundAt(me.x, me.z, me.y + STEP); if (g > me.y) me.y = g; }
  }
  me.vy -= G * dt;
  const before = me.y;
  me.y += me.vy * dt;
  const g = groundAt(me.x, me.z, Math.max(before, me.y) + (me.grounded ? STEP : 0.02));
  if (me.y <= g + 0.001 || (me.grounded && me.y - g < STEP && me.vy <= 0)) { me.y = g; me.vy = 0; me.grounded = true; }
  else me.grounded = false;
  if (me.y < -4) place(STOPS[0]);

  const moving = Math.hypot(me.vx, me.vz);
  if (me.grounded && moving > 0.3) me.bob += dt * moving * 3.0;
  const target = me.y + EYE + (me.grounded ? Math.sin(me.bob) * 0.012 * Math.min(1, moving / WALK) : 0);
  me.eye = me.eye < target ? me.eye + (target - me.eye) * (1 - Math.exp(-12 * dt)) : target;
  camera.position.set(me.x, me.eye, me.z);
  camera.rotation.set(me.pitch, me.yaw, 0);
}

// ───────── the plan, bottom right: where you are, and click to go there ─────────
const planEl = $('plan'), pctx = planEl.getContext('2d');
const PW = 240, PH = 200, PS = 9, pdpr = Math.min(devicePixelRatio, 2);
planEl.width = PW * pdpr; planEl.height = PH * pdpr;
const toPlan = (x, z) => [PW / 2 + (x - 11.4) * PS, PH / 2 + (z - 8.2) * PS];
const fromPlan = (px, pz) => [(px - PW / 2) / PS + 11.4, (pz - PH / 2) / PS + 8.2];
const planCache = new Map();
const floorOf = () => (me.y > RF - 0.4 ? RF + 0.02 : 0);
function planFor(floor) {
  if (planCache.has(floor)) return planCache.get(floor);
  const c = document.createElement('canvas');
  c.width = PW * pdpr; c.height = PH * pdpr;
  const g = c.getContext('2d');
  g.scale(pdpr, pdpr);
  const cutY = floor + 1.1;
  const near = (b) => (b.max.x - b.min.x) * (b.max.z - b.min.z) < 60;
  // a blueprint: navy sheet with a fine grid, the floor a shade lighter, then the walls cut at hand height in white
  g.fillStyle = '#163463'; g.fillRect(0, 0, PW, PH);
  g.strokeStyle = 'rgba(255,255,255,.07)'; g.lineWidth = 0.5;
  for (let x = 0; x <= PW; x += PS) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, PH); g.stroke(); }
  for (let y = 0; y <= PH; y += PS) { g.beginPath(); g.moveTo(0, y); g.lineTo(PW, y); g.stroke(); }
  g.fillStyle = 'rgba(255,255,255,.06)';
  for (const b of C.filter((b) => Math.abs(b.max.y - floor) < 0.06 && (b.max.x - b.min.x) * (b.max.z - b.min.z) > 1)) {
    const [x0, z0] = toPlan(b.min.x, b.min.z), [x1, z1] = toPlan(b.max.x, b.max.z);
    g.fillRect(x0, z0, x1 - x0, z1 - z0);
  }
  g.strokeStyle = 'rgba(214,230,255,.45)'; g.lineWidth = 0.6;
  for (const b of C.filter((b) => near(b) && b.max.y > floor + 0.05 && b.max.y < cutY && b.min.y >= floor - 0.05)) {
    const [x0, z0] = toPlan(b.min.x, b.min.z), [x1, z1] = toPlan(b.max.x, b.max.z);
    g.strokeRect(x0, z0, x1 - x0, z1 - z0);
  }
  for (const b of C.filter((b) => near(b) && b.min.y <= cutY && b.max.y >= cutY)) {
    const [x0, z0] = toPlan(b.min.x, b.min.z), [x1, z1] = toPlan(b.max.x, b.max.z);
    g.fillStyle = b.glass ? '#7fc8ff' : '#f4f8ff';
    g.fillRect(x0, z0, Math.max(1, x1 - x0), Math.max(1, z1 - z0));
  }
  planCache.set(floor, c);
  return c;
}
function drawPlan() {
  const floor = floorOf();
  pctx.setTransform(1, 0, 0, 1, 0, 0);
  pctx.clearRect(0, 0, planEl.width, planEl.height);
  pctx.drawImage(planFor(floor), 0, 0);
  pctx.setTransform(pdpr, 0, 0, pdpr, 0, 0);
  const [px, pz] = toPlan(me.x, me.z), a = -me.yaw - Math.PI / 2;
  const grad = pctx.createRadialGradient(px, pz, 2, px, pz, 42);
  grad.addColorStop(0, 'rgba(255,170,60,.6)'); grad.addColorStop(1, 'rgba(255,170,60,0)');
  pctx.fillStyle = grad;
  pctx.beginPath(); pctx.moveTo(px, pz); pctx.arc(px, pz, 42, a - 0.55, a + 0.55); pctx.closePath(); pctx.fill();
  pctx.fillStyle = '#fff'; pctx.beginPath(); pctx.arc(px, pz, 6, 0, 7); pctx.fill();
  pctx.fillStyle = '#ff9a2e'; pctx.beginPath(); pctx.arc(px, pz, 4, 0, 7); pctx.fill();
  setText($('plan-floor'), floor > 1 ? 'Taras na dachu' : 'Mieszkanie');
}
planEl.addEventListener('click', (e) => {
  const r = planEl.getBoundingClientRect();
  const [x, z] = fromPlan(((e.clientX - r.left) / r.width) * PW, ((e.clientY - r.top) / r.height) * PH);
  const floor = floorOf();
  const g = groundAt(x, z, floor + 0.1, 0.05);
  if (Math.abs(g - floor) > 0.1) return;                                // outside the flat or the terrace
  const [px, pz] = pushOut(x, z, floor, STEP);
  travel({ x: px, y: floor, z: pz, yaw: me.yaw });
});

// ───────── the place you are in, top centre ─────────
const setText = (el, v) => { if (el && el.textContent !== v) el.textContent = v; };
let lastRoom = null;
function hud() {
  const room = roomAt(me.x, me.y, me.z);
  const key = room.name + room.sub;
  if (key !== lastRoom) {
    lastRoom = key;
    setText($('where-name'), room.name);
    setText($('where-sub'), room.sub);
    setText($('where-lvl'), room.lvl);
    const el = $('where');
    el.classList.remove('pop'); void el.offsetWidth; el.classList.add('pop');
    for (const b of document.querySelectorAll('#places button')) b.classList.toggle('here', b.dataset.room === room.name);
  }
  drawPlan();
}

// ───────── going somewhere from the menu: a short fade, then you are there ─────────
const fade = $('fade');
let travelling = false;
async function travel(s) {
  if (travelling) return;
  travelling = true;
  fade.classList.add('on');
  await new Promise((r) => setTimeout(r, 260));
  place(s);
  autoWalk = null;
  step(0);
  await frame();
  fade.classList.remove('on');
  travelling = false;
}
// menu buttons light up when you stand in the room they lead to
const ROOM_OF = { 'Wejście': 'Hol', 'Jadalnia na dachu': 'Jadalnia pod pergolą', 'Taras': 'Taras na dachu' };
const places = $('places');
places.insertAdjacentHTML('beforeend', '<p class="group">W mieszkaniu</p>');
for (const s of STOPS) {
  const b = document.createElement('button');
  b.type = 'button';
  b.textContent = s.name;
  b.dataset.room = ROOM_OF[s.name] ?? s.name;
  if (s.staged) b.dataset.staged = '';
  b.addEventListener('click', () => { stopTour(); autoWalk = null; travel(s); closeMenuOnPhone(); });
  places.append(b);
  if (s.name === 'Loggia ze schodami') places.insertAdjacentHTML('beforeend', '<p class="group">Na dachu</p>');
}
const menu = $('menu');
$('menu-toggle').addEventListener('click', () => menu.classList.toggle('open'));
function closeMenuOnPhone() { menu.classList.remove('open'); }

// ───────── input ─────────
// Walk with W A S D or the arrows. While walking, moving the mouse turns the view (no click needed, like a game);
// near the screen edge it keeps turning. Not walking, the cursor is free: drag to look, click the floor to go there.
const start = $('start');
let walking = false, ready = false;
function begin() {
  if (!ready) return;
  walking = true;
  start.classList.add('off');
  setTimeout(() => start.classList.add('gone'), 700);            // out of the way of clicks for good
  document.body.classList.add('walking');
  showHint();
}
$('go').addEventListener('click', begin);
const MOVE_KEYS = ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'];
const walkingKeys = () => MOVE_KEYS.some((k) => keys.has(k));
addEventListener('keydown', (e) => {
  if (!walking) { if (ready && (e.code === 'Enter' || e.code === 'Space')) begin(); return; }
  if (overview) return;
  if (MOVE_KEYS.includes(e.code)) {
    keys.add(e.code);
    e.preventDefault();
    stopTour();
    autoWalk = null;
    hideHintSoon();
    ring.visible = false;
    holdLook();
  }
});
addEventListener('keyup', (e) => { keys.delete(e.code); if (!walkingKeys()) releaseLookSoon(); });
addEventListener('blur', () => keys.clear());

const LOOK = 0.0028;
const mouse = { x: innerWidth / 2, y: innerHeight / 2, over: false };
canvas.addEventListener('pointerenter', () => (mouse.over = true));
canvas.addEventListener('pointerleave', () => (mouse.over = false));
addEventListener('pointermove', (e) => {
  if (e.pointerType === 'touch' || !walking || overview) return;
  if (looking()) {                                                // cursor hidden: the mouse only turns the view
    if (Math.abs(e.movementX) < 300 && Math.abs(e.movementY) < 300) {
      me.yaw -= e.movementX * LOOK;
      me.pitch = clamp(me.pitch - e.movementY * LOOK, -1.2, 1.2);
    }
    if (!walkingKeys() && !drag) releaseLookSoon();
    return;
  }
  mouse.x = e.clientX; mouse.y = e.clientY;
  // walking with the keys: the mouse steers, no button needed
  if (walkingKeys() && !drag) {
    me.yaw -= e.movementX * LOOK;
    me.pitch = clamp(me.pitch - e.movementY * LOOK, -1.2, 1.2);
  }
});
// Looking around hides the cursor and frees the mouse from the screen edges: pointer lock while a key is held or
// during a drag, let go a moment after, so the cursor is back for the menu and for clicking the floor.
const looking = () => document.pointerLockElement === canvas;
let lookTimer = 0;
function holdLook() {
  clearTimeout(lookTimer);
  if (!looking()) canvas.requestPointerLock?.()?.catch?.(() => {});
}
function releaseLookSoon() {
  clearTimeout(lookTimer);
  lookTimer = setTimeout(() => { if (looking() && !walkingKeys() && !drag) document.exitPointerLock(); }, 900);
}
// the edge of the screen: keep turning that way while walking
function edgeTurn(dt) {
  if (!walkingKeys() || !mouse.over || drag || looking()) return;
  const edge = innerWidth * 0.07;
  if (mouse.x < edge) me.yaw += TURN * 0.8 * dt * (1 - mouse.x / edge);
  else if (mouse.x > innerWidth - edge) me.yaw -= TURN * 0.8 * dt * (1 - (innerWidth - mouse.x) / edge);
}

// mouse without keys: drag to look, a click on the floor walks you there
let drag = null, press = null;
canvas.addEventListener('pointerdown', (e) => {
  if (!walking || overview || e.pointerType === 'touch') return;
  press = { x: e.clientX, y: e.clientY, t: performance.now() };
  canvas.setPointerCapture(e.pointerId);
});
canvas.addEventListener('pointermove', (e) => {
  if (!press || e.pointerType === 'touch') return;
  if (!drag && Math.hypot(e.clientX - press.x, e.clientY - press.y) > 6) {
    drag = { x: e.clientX, y: e.clientY };
    document.body.classList.add('dragging');
    ring.visible = false;
    stopTour();
    holdLook();
  }
  if (!drag || looking()) return;
  me.yaw -= (e.clientX - drag.x) * 0.0035;
  me.pitch = clamp(me.pitch - (e.clientY - drag.y) * 0.0035, -1.2, 1.2);
  drag = { x: e.clientX, y: e.clientY };
  hideHintSoon();
});
canvas.addEventListener('pointerup', (e) => {
  if (e.pointerType === 'touch') return;
  const wasDrag = !!drag;
  drag = null; press = null;
  document.body.classList.remove('dragging');
  if (wasDrag) { clearTimeout(lookTimer); if (looking() && !walkingKeys()) document.exitPointerLock(); }
  if (!wasDrag && !looking() && walking && !overview) {
    const target = floorPointAt(e.clientX, e.clientY);
    if (target) { stopTour(); autoWalk = { x: target.x, z: target.z, stuck: 0, last: Infinity }; hideHintSoon(); }
  }
});
canvas.addEventListener('pointercancel', () => { drag = null; press = null; document.body.classList.remove('dragging'); });

// the floor under the cursor: a ray to the floor you stand on, clear of walls and furniture on the way
const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), hitPoint = new THREE.Vector3();
const floorPlane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0);
function floorPointAt(cx, cy) {
  ndc.set((cx / innerWidth) * 2 - 1, -(cy / innerHeight) * 2 + 1);
  ray.setFromCamera(ndc, camera);
  const floor = floorOf();
  floorPlane.constant = -floor;
  if (!ray.ray.intersectPlane(floorPlane, hitPoint)) return null;
  const dist = hitPoint.distanceTo(ray.ray.origin);
  if (dist > 16) return null;
  // anything standing between the eye and that spot hides it
  const box = new THREE.Box3(), p = new THREE.Vector3();
  for (const c of C) {
    if (c.max.y <= floor + 0.03) continue;
    box.min.copy(c.min); box.max.copy(c.max);
    if (ray.ray.intersectBox(box, p) && p.distanceTo(ray.ray.origin) < dist - 0.05) return null;
  }
  const g = groundAt(hitPoint.x, hitPoint.z, floor + 0.1, 0.05);
  if (Math.abs(g - floor) > 0.1) return null;
  const [px, pz] = pushOut(hitPoint.x, hitPoint.z, floor, STEP);
  return { x: px, z: pz, y: floor };
}
// a soft ring on the floor where a click would take you
const ring = new THREE.Mesh(new THREE.RingGeometry(0.2, 0.28, 48), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.85, depthWrite: false, toneMapped: false }));
ring.rotation.x = -Math.PI / 2;
ring.renderOrder = 10;
ring.visible = false;
scene.add(ring);
function updateRing() {
  if (!walking || overview || drag || walkingKeys() || !mouse.over || tour || looking()) { ring.visible = false; return; }
  const t = floorPointAt(mouse.x, mouse.y);
  ring.visible = !!t;
  if (t) ring.position.set(t.x, t.y + 0.015, t.z);
  canvas.style.cursor = t ? 'pointer' : '';
}
// walking to a clicked spot: the same body and collisions as with the keys, it just steers itself
let autoWalk = null;
function steer() {
  if (!autoWalk) return null;
  const dx = autoWalk.x - me.x, dz = autoWalk.z - me.z, d = Math.hypot(dx, dz);
  if (d < 0.12) { autoWalk = null; return null; }
  if (d > autoWalk.last - 0.002) { if (++autoWalk.stuck > 30) { autoWalk = null; return null; } } else autoWalk.stuck = 0;
  autoWalk.last = d;
  const speed = Math.min(1, d / 0.6);
  return { x: (dx / d) * speed, z: (dz / d) * speed };
}

// phone: left thumb walks (a joystick), right thumb looks around, a tap on the floor walks there
const fingers = new Map();
canvas.addEventListener('pointerdown', (e) => {
  if (e.pointerType !== 'touch' || !walking || overview) return;
  fingers.set(e.pointerId, { x: e.clientX, y: e.clientY, ox: e.clientX, oy: e.clientY, t: performance.now(), move: e.clientX < innerWidth / 2 });
  stopTour();
});
canvas.addEventListener('pointermove', (e) => {
  const t = fingers.get(e.pointerId);
  if (!t) return;
  if (t.move) { touch.mx = clamp((e.clientX - t.ox) / 60, -1, 1); touch.mz = clamp(-(e.clientY - t.oy) / 60, -1, 1); }
  else { me.yaw -= (e.clientX - t.x) * 0.005; me.pitch = clamp(me.pitch - (e.clientY - t.y) * 0.005, -1.2, 1.2); }
  t.x = e.clientX; t.y = e.clientY;
  hideHintSoon();
});
const lift = (e) => {
  const t = fingers.get(e.pointerId);
  if (!t) return;
  if (t.move) { touch.mx = 0; touch.mz = 0; }
  if (Math.hypot(e.clientX - t.ox, e.clientY - t.oy) < 8 && performance.now() - t.t < 300) {
    const target = floorPointAt(e.clientX, e.clientY);
    if (target) autoWalk = { x: target.x, z: target.z, stuck: 0, last: Infinity };
  }
  fingers.delete(e.pointerId);
};
canvas.addEventListener('pointerup', lift);
canvas.addEventListener('pointercancel', lift);

// ───────── "Oprowadź mnie": a guided tour through the best places, with a line about each ─────────
// (captions name only the rooms and their areas: the flat is sold as a shell, the furniture is just an example)
const TOUR = [
  ['Wejście', 'Hol wejściowy, 5,41 m².'],
  ['Salon', 'Salon, 73,51 m², z narożnymi oknami.'],
  ['Kuchnia', 'Kuchnia, 25,81 m², z wyjściem na loggię.'],
  ['Sypialnia', 'Sypialnia, 20,99 m², z wyjściem na loggię.'],
  ['Łazienka', 'Łazienka, 13,40 m².'],
  ['Garderoba', 'Garderoba, 13,44 m².'],
  ['Gabinet', 'Pokój, 14,60 m²: gabinet albo druga sypialnia.'],
  ['Loggia ze schodami', 'Loggia, 17,31 m², ze schodami na prywatny dach.'],
  ['Taras', 'Taras na dachu, 34,63 m², i zieleń, 63,06 m².'],
  ['Jadalnia na dachu', 'Część tarasu pod pergolą.'],
  ['Ogród zimowy', 'Ogród zimowy: szklany pawilon na dachu.'],
  ['Strefa wypoczynku', 'Druga część tarasu.'],
];
let tour = null;
const caption = $('caption'), tourBtn = $('tour');
async function startTour() {
  if (tour) { stopTour(); return; }
  tour = { i: 0, token: Symbol('tour') };
  tourBtn.classList.add('on');
  tourBtn.querySelector('span').textContent = 'Zatrzymaj';
  const token = tour.token;
  const list = TOUR;
  for (let i = 0; i < list.length; i++) {
    if (!tour || tour.token !== token) return;
    const [name, line] = list[i];
    const s = STOPS.find((p) => p.name === name);
    await travel(s);
    if (!tour || tour.token !== token) return;
    tour.i = i;
    tour.spin = { from: s.yaw - 0.35, to: s.yaw + 0.35, t: 0 };
    me.yaw = tour.spin.from;
    $('caption-text').textContent = line;
    $('caption-step').textContent = `${i + 1} / ${list.length}`;
    caption.classList.add('on');
    await new Promise((r) => setTimeout(r, 5200));
  }
  stopTour();
}
function stopTour() {
  if (!tour) return;
  tour = null;
  caption.classList.remove('on');
  tourBtn.classList.remove('on');
  tourBtn.querySelector('span').textContent = 'Oprowadź';
}
function tourTick(dt) {
  if (!tour?.spin) return;
  const sp = tour.spin;
  sp.t = Math.min(1, sp.t + dt / 5.2);
  const k = sp.t * sp.t * (3 - 2 * sp.t);
  me.yaw = sp.from + (sp.to - sp.from) * k;
}
tourBtn.addEventListener('click', () => { closeMenuOnPhone(); startTour(); });

// ───────── "Widok 3D": the flat as a model seen from above, roof cut away, rooms named ─────────
let overview = false, flatMats = [], ovFloor = 'flat';
function overviewLabels() {
  labels.innerHTML = '';
  const roof = ovFloor === 'roof';
  const big = (r) => (r.x && r.z ? (r.x[1] - r.x[0]) * (r.z[1] - r.z[0]) : 0);
  for (const r of [...ROOMS].sort((a, b) => big(b) - big(a))) {
    if (r.spiral || !!r.roof !== roof || r.name === 'Taras na dachu') continue;
    const b = document.createElement('button');
    b.type = 'button';
    b.innerHTML = `<b>${r.name}</b>`;
    b.title = r.sub;
    b._pos = new THREE.Vector3((r.x[0] + r.x[1]) / 2, roof ? RF + 0.1 : 0.1, (r.z[0] + r.z[1]) / 2);
    b.addEventListener('click', () => leaveOverview({ x: b._pos.x, y: roof ? RF + 0.02 : 0, z: b._pos.z, yaw: me.yaw }));
    labels.append(b);
  }
}
// gotowe kadry zamiast liczenia na żywo: wejście w widok nie obciąża karty graficznej, a scena spaceru w tym czasie stoi
const view = createView({ phone: PHONE, onMove: placeLabels });
const viewSet = () => ovFloor + (bare.visible ? '_b' : '');
let ovBusy = false;
async function enterOverview() {
  if (overview || ovBusy) return;
  ovBusy = true;
  stopTour();
  autoWalk = null; keys.clear();
  fade.classList.add('on');
  await new Promise((r) => setTimeout(r, 260));
  ovFloor = me.y > RF - 0.4 ? 'roof' : 'flat';
  try {
    await view.enter(viewSet());
    overview = true;
    document.body.classList.add('overview');
    overviewLabels();
    for (const b of document.querySelectorAll('#ov-floor button')) b.classList.toggle('on', b.dataset.f === ovFloor);
  } catch (e) { console.warn('widok 3D się nie wczytał:', e.message); view.leave(); overview = false; document.body.classList.remove('overview'); labels.innerHTML = ''; }
  fade.classList.remove('on');
  ovBusy = false;
}
async function leaveOverview(spot) {
  if (!overview || ovBusy) return;
  ovBusy = true;
  fade.classList.add('on');
  await new Promise((r) => setTimeout(r, 260));
  overview = false;
  view.leave();
  document.body.classList.remove('overview');
  labels.innerHTML = '';
  if (spot) { const [x, z] = pushOut(spot.x, spot.z, spot.y, STEP); place({ ...spot, x, z }); }
  camera.rotation.order = 'YXZ';
  step(0);
  await frame();
  fade.classList.remove('on');
  ovBusy = false;
}
addEventListener('keydown', (e) => { if (overview && e.key === 'Escape') leaveOverview(null); });
$('ov-open').addEventListener('click', () => { closeMenuOnPhone(); enterOverview(); });

// furnished (a sample staging) or empty (the shell the flat is sold in): the furniture and its colliders go together
let staged = null, bare = null, allColliders = [];
function setFurnished(on) {
  if (!staged) return;
  staged.visible = on; steady?.reset();
  bakeState(on);
  renderer.shadowMap.needsUpdate = true;
  bare.visible = !on;
  C = allColliders.filter((c) => (on ? !c.bare : !c.staged));
  showBareRooms(!on);
  for (const b of document.querySelectorAll('#places [data-staged]')) b.hidden = !on;
  if (!on && me.y > RF - 0.4 && (me.x < 5.6 || me.z > 9.2)) place(STOPS.find((s) => s.name === 'Taras'));   // off the decks that only the staging adds
  planCache.clear();
  step(0);
  for (const b of document.querySelectorAll('#furn button')) b.classList.toggle('on', (b.dataset.f === 'on') === on);
}
for (const b of document.querySelectorAll('#furn button')) b.addEventListener('click', () => setFurnished(b.dataset.f === 'on'));
$('ov-close').addEventListener('click', () => leaveOverview(null));
for (const b of document.querySelectorAll('#ov-floor button')) b.addEventListener('click', () => {
  if (ovFloor === b.dataset.f) return;
  const was = ovFloor; ovFloor = b.dataset.f;
  const mark = () => { for (const o of document.querySelectorAll('#ov-floor button')) o.classList.toggle('on', o.dataset.f === ovFloor); };
  mark(); labels.innerHTML = '';
  view.show(viewSet()).catch(() => { ovFloor = was; mark(); }).then(() => { if (overview) overviewLabels(); });
});
const lp = new THREE.Vector3();
function placeLabels(at) {
  const taken = [];                                              // podpisy, które by na siebie zachodziły, czekają na przybliżenie
  for (const b of labels.children) {
    const [x, y] = at(lp.copy(b._pos));
    if (!b._w) { b.style.display = ''; b._w = b.offsetWidth; b._h = b.offsetHeight; }
    const hw = b._w / 2 + 4, hh = b._h / 2 + 2, sx = Math.max(hw, Math.min(innerWidth - hw, x));   // never cut by the edge
    const vis = x > -20 && y > 0 && x < innerWidth + 20 && y < innerHeight - 60 && !taken.some((q) => Math.abs(q[0] - sx) < q[2] + hw && Math.abs(q[1] - y) < q[3] + hh);
    b.style.display = vis ? '' : 'none';
    if (vis) { taken.push([sx, y, hw, hh]); b.style.transform = `translate(${sx}px, ${y}px) translate(-50%, -50%)`; }
  }
}

// the controls hint fades once the visitor has moved; the ? button brings it back
const hint = $('hint');
let hintTimer = 0;
function showHint() { hint.classList.add('on'); clearTimeout(hintTimer); hintTimer = setTimeout(() => hint.classList.remove('on'), 12000); }
function hideHintSoon() { if (!hint.classList.contains('on')) return; clearTimeout(hintTimer); hintTimer = setTimeout(() => hint.classList.remove('on'), 2500); }
$('help').addEventListener('click', showHint);
$('full').addEventListener('click', () => (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen().catch(() => {})));

function resize() {
  renderer.setSize(innerWidth, innerHeight, false);
  camera.aspect = innerWidth / innerHeight;
  camera.fov = innerWidth < innerHeight ? 80 : 68;
  camera.updateProjectionMatrix();
  composer?.setSize(innerWidth, innerHeight);
  aoPass?.setSize?.(innerWidth * renderer.getPixelRatio(), innerHeight * renderer.getPixelRatio());
  ssrPass.uniforms.uRes.value.set(innerWidth * renderer.getPixelRatio(), innerHeight * renderer.getPixelRatio());
  fxaaPass?.uniforms.resolution.value.set(1 / (innerWidth * renderer.getPixelRatio()), 1 / (innerHeight * renderer.getPixelRatio()));
}
addEventListener('resize', resize);

// ───────── światło z Blendera ─────────
const BAKE = QS.get('bake') !== '0';
let baked = false;
function hookBake(root) {
  const n = applyBake(root);
  if (!n) return;
  baked = true;
  // światła punktowe są już w mapie
  root.traverse((o) => { if (o.isPointLight) o.visible = false; });
  for (const m of bakedMaterials()) if (!flatMats.includes(m)) flatMats.push(m);
  renderer.shadowMap.needsUpdate = true;
  window.__baked = (window.__baked ?? 0) + n;
}

// oko przyzwyczaja się do światła: w pokojach jaśniej, na loggii i dachu ciemniej
const EXPO = +(QS.get('exp') ?? 1.9);
function exposure(dt) {
  if (USE_ACES || !baked) return;
  const p = camera.position, n = roomAt(p.x, p.y - EYE, p.z).name;
  const k = p.y > RF + 0.5 ? 0.58 : n.startsWith('Loggia') ? 0.72 : 1;
  const e = renderer.toneMappingExposure;
  renderer.toneMappingExposure = e + (EXPO * k - e) * Math.min(1, dt * 1.8);
}

// ───────── boot ─────────
async function boot() {
  const bar = $('load-bar'), label = $('load-label');
  const progress = (p, text) => { bar.style.width = `${Math.round(p * 100)}%`; if (text) label.textContent = text; };
  progress(0.02, 'Przygotowuję materiały…'); await frame();
  pbrStart(renderer, { low: PHONE, level: PHONE ? Math.min(quality, 1) : quality });           // the photo textures download meanwhile (2K on the top tier)
  const T = await makeRealTextures(renderer, (p) => progress(p * 0.6));
  progress(0.65, 'Buduję mieszkanie…'); await frame();
  const flat = buildFlat(T);
  scene.add(flat.root);
  allColliders = flat.colliders;
  staged = flat.staged;
  bare = flat.bare;
  setFurnished(true);
  flat.stagedReady?.then(() => { renderer.shadowMap.needsUpdate = true; });
  const mats = new Set();
  flat.root.traverse((o) => { if (o.material) [].concat(o.material).forEach((m) => mats.add(m)); });
  flatMats = [...mats];
  progress(0.72, 'Dodaję okolicę…'); await frame();
  try {
    const city = await loadCity(renderer, SUN, { small: PHONE || quality === 0 });
    scene.add(city.root);
    window.__city = city;
    // elewacja naszego budynku pochodzi teraz z tych samych renderów co sąsiednie domy
    flat.root.traverse((o) => { if (o.isMesh && o.material === flat.materials.ourFacade) o.visible = false; });
    newDome = city.dome;
    // ściany sąsiada tuż przy naszych loggiach: gładki tynk z bliska zamiast zdjęcia elewacji
    const tynk = flat.materials.speckle.clone(); tynk.envMapIntensity = 0.35;
    tynk.onBeforeCompile = (sh) => {      // płyty ze szczelinami, zacieki spod obróbki dachu i nierówny odcień, jak na prawdziwej ścianie
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vSw;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvSw = (modelMatrix * vec4(position, 1.0)).xyz;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
        varying vec3 vSw; float sH(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
        float sN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(sH(i), sH(i + vec2(1.0, 0.0)), f.x), mix(sH(i + vec2(0.0, 1.0)), sH(i + 1.0), f.x), f.y); }`)
        .replace('#include <map_fragment>', `#include <map_fragment>
        { float a = vSw.x + vSw.z, y = 3.42 - vSw.y;
          float st = sN(vec2(a * 6.0, y * 0.35)) * 0.6 + sN(vec2(a * 17.0, y * 0.8)) * 0.4;
          float cl = sN(vec2(a * 0.7, y * 0.5)) * 0.6 + sN(vec2(a * 2.3, y * 1.9)) * 0.4;
          diffuseColor.rgb *= (0.80 + 0.12 * cl) * mix(1.0, 0.72 + 0.36 * st, exp(-y * 0.55) * 0.9 + 0.12) * vec3(1.0, 0.985, 0.955);
          float jy = abs(mod(y + 0.35, 3.2) - 1.6), jx = abs(mod(a - 0.05, 1.55) - 0.775), w = fwidth(y) + fwidth(a);
          float j = max(1.0 - smoothstep(0.008, 0.012 + w, 1.6 - jy), 1.0 - smoothstep(0.006, 0.010 + w, 0.775 - jx));
          diffuseColor.rgb *= 1.0 - 0.62 * j * clamp(0.02 / max(w, 1e-4), 0.25, 1.0); }`);
    };
    for (const [x0, x1, y0, y1, z0, z1] of [[22.88, 26.02, -25.6, 3.42, 9.27, 9.31], [8.87, 8.91, -25.6, 3.42, 16.6, 18.02]]) {
      const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), q = g.attributes.uv, w = Math.max(x1 - x0, z1 - z0);
      for (let i = 0; i < q.count; i++) q.setXY(i, q.getX(i) * w, q.getY(i) * (y1 - y0));
      const m = new THREE.Mesh(g, tynk); m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); m.castShadow = m.receiveShadow = true; scene.add(m);
    }
  } catch (e) { console.warn('nowa okolica się nie wczytała, zostaje prosta', e); scene.add(buildCity(T)); }
  mirrors = buildMirrors(); flat.staged.add(mirrors.root);
  sunLight = sky();
  if (newDome) { scene.remove(skyDome); skyDome = newDome; scene.add(skyDome); scene.fog = null; }
  beams = buildSunbeams(flat.windows, flat.colliders, SUN);
  scene.add(beams.group);
  progress(0.75, 'Wczytuję materiały…');
  // a stalled download never keeps the visitor out: after 30 s the walk starts and late pictures fill in
  await Promise.race([Promise.all([pbrWait((p) => progress(0.75 + p * 0.17)), envReady]), new Promise((r) => setTimeout(r, 30000))]);
  window.__texMB = pbrMemoryMB();
  progress(0.92, 'Ustawiam światło…'); await frame();
  if (BAKE) {
    progress(0.94, 'Wczytuję światło…'); await frame();
    try {
      await loadBake(PHONE || quality === 0);
      await Promise.race([flat.stagedReady ?? 0, new Promise((r) => setTimeout(r, 20000))]);
      hookBake(flat.root);
      flat.stagedReady?.then(() => hookBake(flat.root));
    } catch (e) { console.warn('bez mapy światła', e); }
  }
  try {                                                              // taras: nowe rośliny i gładkie lampy zamiast kanciastych
    const M = flat.materials, old = new Set([M.hedge, M.bark, M.wickerLight]);
    dropRoof(flat.root, (m) => old.has(m) || /^(leaf-(olive|pine|maple|box)|taras-stare)$/.test(m.name));
    flat.root.traverse((o) => { if (o.isMesh && /^leaf-olive$/.test(o.material.name) && !o.material.userData.jasniej) { o.material.userData.jasniej = 1; o.material.color.multiplyScalar(1.3); } });   // oliwki w pokojach: liście przepuszczają światło
    const T = buildTerrace(flat.outdoor, M, flat.soft, PHONE || quality === 0);
    for (const [k, g] of Object.entries(T)) {
      (k === 'root' ? flat.root : flat[k]).add(g);
      g.traverse((o) => { if (o.isMesh && !flatMats.includes(o.material)) flatMats.push(o.material); });
    }
    renderer.shadowMap.needsUpdate = true;
  } catch (e) { console.warn('taras zostaje w starej wersji', e); }
  await post();
  resize();
  place(STOPS[0]);
  step(0);
  renderer.compile(scene, camera);
  progress(1);
  ready = true;
  start.classList.add('ready');
  window.__ready = true;
  setTimeout(() => view.preload(), 6000);
}

const clock = new THREE.Clock();
renderer.setAnimationLoop(() => {
  if (!ready) return;
  if (overview) { clock.getDelta(); return; }                     // nad sceną leżą gotowe kadry
  const raw = clock.getDelta(), dt = Math.min(raw, 0.05);
  if (camera.view?.enabled) camera.clearViewOffset();
  if (walking && !travelling) { edgeTurn(dt); tourTick(dt); step(dt); updateRing(); }
  autoQuality(Math.min(raw, 0.5));                              // the real frame time: dt is capped and would never show < 20 fps
  hud();
  grade.uniforms.uTime.value = (grade.uniforms.uTime.value + 0.37) % 100;
  skyDome.position.copy(camera.position);
  mirrors?.tick(camera, quality > 0);
  exposure(dt);
  beams.group.visible = true;
  beams.tick(window.__filmTime ?? clock.elapsedTime);
  if (window.__city?.updateTrees(camera.position, quality)) steady?.reset();
  // znacznik na podłodze się rusza: krótsza średnia, żeby nie ciągnął smugi
  const rk = ring.visible ? ring.position.x * 7 + ring.position.z : 0;
  if (rk !== ringKey) { ringKey = rk; if (steady) steady.n = Math.min(steady.n, 2); }
  const idle = steadyFrame(camera, renderer, steady, innerWidth, innerHeight, raw);
  if (resScale < 1 && !fixedQuality) {                            // słabszy sprzęt: po chwili bezruchu pełna gęstość, w ruchu znów lżej
    const want = idle > 0.35;
    if (want !== fullRes) { fullRes = want; setDensity(); }
  } else fullRes = false;
  if (window.__city) window.__city.haze.uFr.value = idle > 0 && steady ? (steady.n % 32) * 5.588 : 0;   // wzór przejścia drzew zmienia się co klatkę, więc w średniej znika
  composer.render(dt);
  drawSun();
});

// hooks for the automated checks
window.__walk = {
  me, STOPS,
  goTo(s) { place(s); step(0); },
  run(codes, seconds) {
    codes.forEach((c) => keys.add(c));
    for (let t = 0; t < seconds; t += 1 / 60) step(1 / 60);
    codes.forEach((c) => keys.delete(c));
    return { x: +me.x.toFixed(2), y: +me.y.toFixed(2), z: +me.z.toFixed(2), room: roomAt(me.x, me.y, me.z).name };
  },
  look(yaw, pitch = -0.05) { me.yaw = yaw; me.pitch = pitch; step(0); },
  quality: (q) => { fixedQuality = true; applyQuality(q); },
  get beams() { return beams; },
  camera,
  view,
  scene, SUN,
  // recording: stop the loop and draw one frame on demand, exactly as the loop would
  pauseLoop() { renderer.setAnimationLoop(null); },
  renderNow(t) {
    hud();
    beams.group.visible = true;
    beams.tick(t);
    window.__filmTime = t;
    grade.uniforms.uTime.value = (t * 9.25) % 100;
    skyDome.position.copy(camera.position);
  mirrors?.tick(camera, quality > 0);
  exposure(9);
    if (camera.view?.enabled) camera.clearViewOffset();
    window.__city?.updateTrees(camera.position, quality);
    const N = window.__steady ?? 1; steady?.reset();
    for (let i = 0; i < N; i++) { steadyFrame(camera, renderer, steady, innerWidth, innerHeight, 0); if (window.__city) window.__city.haze.uFr.value = i * 5.588; composer.render(1 / 30); camera.clearViewOffset(); }
    drawSun();
  },
  setQ: (q) => applyQuality(q), composer: () => composer, mirrors: () => mirrors,
  get overview() { return overview; },
  begin, setFurnished, enterOverview, leaveOverview, startTour, floorPointAt,
  clickWalk(x, z) { autoWalk = { x, z, stuck: 0, last: Infinity }; },
  get autoWalk() { return autoWalk; },
  stan: () => ({ q: quality, gestosc: +renderer.getPixelRatio().toFixed(2), skala: resScale, pelna: fullRes, klatki: steady?.n, trojkaty: renderer.info.render.triangles }),
  debug: { colliders: () => C, pushOut, groundAt, STEP, R, HGT },
};

boot();
