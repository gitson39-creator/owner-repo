// Gdy kamera stoi, kolejne klatki przesunięte o ułamek piksela są uśredniane: krawędzie, liście i cienie robią się gładkie jak na zdjęciu.
import * as THREE from 'three';
import { Pass, FullScreenQuad } from 'three/addons/postprocessing/Pass.js';

const MAX = 32;
const halton = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };

export class Steady extends Pass {
  constructor(w, h) {
    super();
    this.n = 0;                                                    // ile klatek jest już w średniej
    this.hist = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false });
    this.mat = new THREE.ShaderMaterial({
      uniforms: { t: { value: null }, a: { value: 1 } }, transparent: true, depthTest: false, depthWrite: false,
      vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
      fragmentShader: 'uniform sampler2D t; uniform float a; varying vec2 vUv; void main() { gl_FragColor = vec4(texture2D(t, vUv).rgb, a); }',
    });
    this.quad = new FullScreenQuad(this.mat);
  }
  setSize(w, h) { this.hist.setSize(w, h); this.n = 0; }
  reset() { this.n = 0; }
  render(renderer, writeBuffer, readBuffer) {
    const auto = renderer.autoClear; renderer.autoClear = false;
    this.mat.uniforms.t.value = readBuffer.texture; this.mat.uniforms.a.value = 1 / (Math.min(this.n, MAX) + 1);
    renderer.setRenderTarget(this.hist); this.quad.render(renderer);
    this.mat.uniforms.t.value = this.hist.texture; this.mat.uniforms.a.value = 1;
    renderer.setRenderTarget(this.renderToScreen ? null : writeBuffer); this.quad.render(renderer);
    renderer.autoClear = auto; this.n++;
  }
  dispose() { this.hist.dispose(); this.mat.dispose(); this.quad.dispose(); }
}

// czy kamera (i jasność) stoi; zwraca przesunięcie klatki w pikselach obrazu
const lm = new THREE.Matrix4(), lp = new THREE.Matrix4(); let le = 0, still = 0;
export function steadyFrame(camera, renderer, pass, w, h, dt) {
  camera.updateMatrixWorld();
  let d = 0; const a = camera.matrixWorld.elements, b = lm.elements, c = camera.projectionMatrix.elements, e = lp.elements;
  for (let i = 0; i < 16; i++) d = Math.max(d, Math.abs(a[i] - b[i]), Math.abs(c[i] - e[i]));
  const ex = Math.abs(renderer.toneMappingExposure / (le || 1) - 1);
  lm.copy(camera.matrixWorld); lp.copy(camera.projectionMatrix); le = renderer.toneMappingExposure;
  if (d > 2e-5 || ex > 0.002) { still = 0; pass?.reset(); return 0; }
  still += dt;
  if (pass && pass.n > 0) {
    const i = (pass.n % MAX) + 1, k = 1 / renderer.getPixelRatio();
    camera.setViewOffset(w, h, (halton(i, 2) - 0.5) * k, (halton(i, 3) - 0.5) * k, w, h);
  }
  return still;
}
