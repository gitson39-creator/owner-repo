// Prawdziwe lustra: scena rysowana drugi raz z odbitej kamery, tylko dla najbliższego lustra, które widać w kadrze od frontu.
import * as THREE from 'three';
import { Reflector } from 'three/addons/objects/Reflector.js';

const SHADER = {
  name: 'Lustro',
  uniforms: { color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null } },
  vertexShader: 'uniform mat4 textureMatrix; varying vec4 vUv; void main() { vUv = textureMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse; varying vec4 vUv;
    void main() {
      gl_FragColor = vec4(texture2DProj(tDiffuse, vUv).rgb * vec3(0.90, 0.92, 0.91), 1.0);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
};
export function buildMirrors() {
  const root = new THREE.Group(), list = [];
  const add = (g, x, y, z, ry, w, h) => {
    const s = 1100 / Math.max(w, h), m = new Reflector(g, { shader: SHADER, textureWidth: Math.round(w * s), textureHeight: Math.round(h * s), clipBias: 0.002, multisample: 4 });
    m.position.set(x, y, z); m.rotation.y = ry; m.visible = false; root.add(m);
    list.push({ m, n: new THREE.Vector3(Math.sin(ry), 0, Math.cos(ry)) });
  };
  add(new THREE.PlaneGeometry(1.48, 0.78), 6.5, 1.5, 11.888, Math.PI, 1.5, 0.8);        // łazienka
  add(new THREE.PlaneGeometry(0.54, 1.74), 3.8175, 0.9, 14.25, Math.PI / 2, 0.8, 1.74);  // garderoba
  add(new THREE.CircleGeometry(0.45, 48), 15.95, 1.62, 8.98, Math.PI, 0.9, 0.9);         // hol
  const v = new THREE.Vector3(), fr = new THREE.Frustum(), pm = new THREE.Matrix4(), ball = new THREE.Sphere();
  return { root, tick(camera, on) {
    let best = null, bd = 14;
    fr.setFromProjectionMatrix(pm.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse));
    for (const e of list) { e.m.visible = false; if (!on) continue; v.subVectors(camera.position, e.m.position); const d = v.length(); if (v.dot(e.n) > 0.02 && d < bd && fr.intersectsSphere(ball.set(e.m.position, 0.9))) { bd = d; best = e; } }
    if (best) best.m.visible = true;
  } };
}
