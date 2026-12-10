// veg83.js — ESCENARIO v2 del 83 «realista pero animado» como la referencia (@segmentzero):
// árboles de verdad hechos con tarjetas de hojas (cipreses, olivos, robles), setos, viñedo, montaña azul con bruma,
// campos en mosaico, camino de tierra, piedras y matas secas. Todo se mueve con el viento (uniform uTime).
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
let sd = 4242; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
const R = (a, b) => a + (b - a) * rnd();
export const WIND = { value: 0 };
function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
// racimo de hojas (alfa): muchas hojas pequeñas con tonos; sirve para todos los árboles (el color lo da el vértice)
function leafTex(kind) { return canvasTex(256, 256, (g, w, h) => { g.clearRect(0, 0, w, h);
  const n = kind === 'olivo' ? 260 : kind === 'cipres' ? 340 : 200;
  for (let i = 0; i < n; i++) { const a = rnd() * 6.283, rr = Math.sqrt(rnd()) * 112, x = 128 + Math.cos(a) * rr, y = 128 + Math.sin(a) * rr * (kind === 'cipres' ? .8 : 1);
    const L = kind === 'olivo' ? R(8, 15) : kind === 'cipres' ? R(5, 9) : R(9, 16), W = kind === 'olivo' ? L * .32 : L * .55, sh = R(.55, 1);
    g.fillStyle = `rgb(${(255 * sh) | 0},${(255 * sh) | 0},${(255 * sh) | 0})`; g.save(); g.translate(x, y); g.rotate(rnd() * 6.283); g.beginPath(); g.ellipse(0, 0, L, W, 0, 0, 7); g.fill(); g.restore(); } }); }
export function windify(mat, amp) { mat.onBeforeCompile = sh => { sh.uniforms.uTime = WIND;
  sh.vertexShader = 'uniform float uTime;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
   { vec4 wp = modelMatrix * vec4(transformed,1.); float k = max(0., transformed.y) * ${amp.toFixed(3)};
     transformed.x += k * (sin(uTime*1.7 + wp.x*.35 + wp.z*.2) + .5*sin(uTime*3.9 + wp.z*.9));
     transformed.z += k * .6 * cos(uTime*1.3 + wp.x*.25); }`); }; return mat; }
// --- un árbol = tarjetas cruzadas repartidas en el volumen de la copa; normales hacia fuera del centro (sombreado suave de volumen) ---
function canopy(out, cx, cy, cz, rx, ry, rz, n, size, cols) {
  for (let i = 0; i < n; i++) { let u, v, w; do { u = rnd() * 2 - 1; v = rnd() * 2 - 1; w = rnd() * 2 - 1; } while (u * u + v * v + w * w > 1);
    const sh = .75 + .25 * Math.sqrt(u * u + v * v + w * w);   // las del borde, más grandes
    const p = new THREE.Vector3(cx + u * rx * sh, cy + v * ry * sh, cz + w * rz * sh), s = size * R(.7, 1.25);
    const g = new THREE.PlaneGeometry(s, s); g.rotateZ(rnd() * 6.283); g.rotateY(rnd() * 6.283); g.rotateX(R(-.6, .6)); g.translate(p.x, p.y, p.z);
    const nn = g.attributes.normal, pp = g.attributes.position; const col = new THREE.Color(cols[(rnd() * cols.length) | 0]).multiplyScalar(R(.85, 1.1) * (.8 + .35 * (v + 1) / 2));
    const c = new Float32Array(pp.count * 3); for (let k = 0; k < pp.count; k++) { const d = new THREE.Vector3(pp.getX(k) - cx, (pp.getY(k) - cy) * .7 + ry * .35, pp.getZ(k) - cz).normalize(); nn.setXYZ(k, d.x, d.y, d.z); c[k * 3] = col.r; c[k * 3 + 1] = col.g; c[k * 3 + 2] = col.b; }
    g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.deleteAttribute('uv'); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array([0, 1, 1, 1, 0, 0, 1, 0]), 2));
    out.push(g); } }
function trunk(out, x0, y0, z0, x1, y1, z1, r0, r1) { const a = new THREE.Vector3(x0, y0, z0), b = new THREE.Vector3(x1, y1, z1), L = a.distanceTo(b);
  const g = new THREE.CylinderGeometry(r1, r0, L, 7, 3); const pp = g.attributes.position; for (let k = 0; k < pp.count; k++) { const y = pp.getY(k); pp.setX(k, pp.getX(k) + Math.sin(y * 3 + x0) * .04); }
  g.translate(0, L / 2, 0); const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); g.applyQuaternion(q); g.translate(x0, y0, z0); out.push(g); }
const COL = {
  roble: ['#5a7a2a', '#6c8a34', '#4a6a24', '#7a9040', '#88984a'],
  olivo: ['#8a9a6a', '#7a8c5c', '#9aa878', '#6e7e52', '#a8b088'],        // gris plata verdoso
  cipres: ['#2e4a22', '#3a5628', '#24401c', '#44602e'],
  seto: ['#5e7a2c', '#6a8634', '#7a9038', '#4e6a26', '#8a9a40'],
  vid: ['#7a9a34', '#8aa83c', '#6a8a2c', '#9aac48'],
  mata: ['#a89a52', '#b8a860', '#988a48', '#c4b46c'],
};
export function buildVeg(scene, hgt, MAT) {
  const leafM = {}; for (const k of ['roble', 'olivo', 'cipres']) leafM[k] = windify(new THREE.MeshStandardMaterial({ map: leafTex(k), alphaTest: .45, side: THREE.DoubleSide, vertexColors: true, roughness: .9 }), k === 'cipres' ? .012 : .02);
  const G = { roble: [], olivo: [], cipres: [], tr: [] };
  const tree = (kind, x, z, sc = 1) => { const y = hgt(x, z) - .05;
    if (kind === 'cipres') { const H = R(7, 10) * sc; trunk(G.tr, x, y, z, x, y + 1.2, z, .16, .12);
      canopy(G.cipres, x, y + H * .52, z, H * .11, H * .48, H * .11, 70, 1.0 * sc, COL.cipres); canopy(G.cipres, x, y + H * .9, z, H * .05, H * .12, H * .05, 12, .7 * sc, COL.cipres); return; }
    if (kind === 'olivo') { const H = R(3.2, 4.4) * sc; const lean = R(-.5, .5); trunk(G.tr, x, y, z, x + lean, y + H * .45, z + R(-.3, .3), .26, .16);
      for (let b = 0; b < 4; b++) { const a = b / 4 * 6.283 + R(-.4, .4), bx = x + lean + Math.cos(a) * R(.9, 1.5), bz = z + Math.sin(a) * R(.9, 1.5), by = y + H * R(.62, .8); trunk(G.tr, x + lean, y + H * .42, z, bx, by, bz, .12, .06);
        canopy(G.olivo, bx, by + .3, bz, R(.9, 1.3), R(.6, .85), R(.9, 1.3), 36, .9 * sc, COL.olivo); } return; }
    const H = R(6, 9) * sc; trunk(G.tr, x, y, z, x, y + H * .5, z, .34, .22);
    for (let b = 0; b < 6; b++) { const a = b / 6 * 6.283 + R(-.3, .3), bx = x + Math.cos(a) * R(1.2, 2.4), bz = z + Math.sin(a) * R(1.2, 2.4), by = y + H * R(.6, .85); trunk(G.tr, x, y + H * .42, z, bx, by, bz, .16, .07);
      canopy(G.roble, bx, by + .4, bz, R(1.3, 1.9), R(1.0, 1.4), R(1.3, 1.9), 44, 1.25 * sc, COL.roble); }
    canopy(G.roble, x, y + H * .9, z, 1.8, 1.3, 1.8, 50, 1.3 * sc, COL.roble); };
  // --- reparto (mismas zonas del campo v1, ahora con especies de la referencia) ---
  for (let k = 0; k < 24; k++) tree('roble', -30 + k * 4 + R(-1, 1), (k % 2 ? -1 : 1) * (31 + R(-1, 1.5)), R(.85, 1.15));   // árboles del seto
  for (let k = 0; k < 18; k++) tree('cipres', -62 + k * 7, -47 + R(-.3, .3));                                          // fila de cipreses junto al camino
  for (let k = 0; k < 8; k++) tree('cipres', 66 + k * 5, 34 + R(-.3, .3), 1.1);
  for (let i = 0; i < 6; i++) for (let j = 0; j < 7; j++) tree('olivo', 62 + i * 6 + R(-1, 1), -36 + j * 6 + R(-1, 1));   // olivar detrás de la línea enemiga
  for (let k = 0; k < 10; k++) tree('olivo', -48 + R(-6, 6), -20 + k * 4.5 + R(-1, 1), R(.9, 1.2));                     // olivos en nuestra colina
  for (let k = 0; k < 14; k++) tree('cipres', -14 + k * 4.6 + R(-1, 1), 56 + R(-2, 2), R(.9, 1.1));                     // casa de campo con cipreses
  const out = [];
  for (const k of ['roble', 'olivo', 'cipres']) { if (!G[k].length) continue; const m = new THREE.Mesh(mergeGeometries(G[k]), leafM[k]); m.castShadow = true; m.receiveShadow = true;
    m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: leafM[k].map, alphaTest: .45 }); scene.add(m); out.push(m); }
  const tm = new THREE.Mesh(mergeGeometries(G.tr), MAT.tronco); tm.castShadow = true; tm.receiveShadow = true; scene.add(tm);
  // --- setos (bocage) de hojas: un muro vivo irregular a z ±29 ---
  const SG = []; for (const s of [-1, 1]) for (let k = 0; k < 64; k++) { const x = -40 + k * 1.6, z = s * (29 + Math.sin(k * .5) * .8), y = hgt(x, z);
    canopy(SG, x, y + 1.0, z, R(1.0, 1.4), R(.9, 1.3), R(.9, 1.2), 22, .85, COL.seto); }
  const sm = new THREE.Mesh(mergeGeometries(SG), windify(new THREE.MeshStandardMaterial({ map: leafTex('roble'), alphaTest: .45, side: THREE.DoubleSide, vertexColors: true, roughness: .9 }), .012));
  sm.castShadow = true; sm.receiveShadow = true; sm.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: sm.material.map, alphaTest: .45 }); scene.add(sm);
  // --- viñedo en la ladera de atrás (filas) ---
  const VG = []; for (let row = 0; row < 16; row++) for (let k = 0; k < 40; k++) { const x = -40 + k * 1.3, z = 64 + row * 2.4, y = hgt(x, z);
    canopy(VG, x, y + .75, z, .7, .45, .35, 5, .7, COL.vid); }
  const vm = new THREE.Mesh(mergeGeometries(VG), windify(new THREE.MeshStandardMaterial({ map: leafTex('roble'), alphaTest: .45, side: THREE.DoubleSide, vertexColors: true, roughness: .9 }), .03)); vm.receiveShadow = true; vm.castShadow = true; scene.add(vm);
  // --- matas secas y piedras sueltas por el campo (detalle de suelo como en la referencia) ---
  const MG = []; for (let i = 0; i < 260; i++) { const x = R(-45, 70), z = R(-34, 34); if (Math.abs(z) < 3 && x > -12 && x < 48) continue; if (Math.abs(x + 26.4) < 2 || Math.abs(x - 49.5) < 2) continue;
    canopy(MG, x, hgt(x, z) + .22, z, R(.25, .5), R(.15, .3), R(.25, .5), 5, .45, COL.mata); }
  const mm = new THREE.Mesh(mergeGeometries(MG), windify(new THREE.MeshStandardMaterial({ map: leafTex('olivo'), alphaTest: .4, side: THREE.DoubleSide, vertexColors: true, roughness: 1 }), .06)); mm.castShadow = true; mm.receiveShadow = true; scene.add(mm);
  const ST = []; for (let i = 0; i < 380; i++) { const x = R(-45, 70), z = R(-34, 34); if (Math.abs(z) < 2.4 && x > -12 && x < 48) continue; const s = R(.05, .22);
    const g = new THREE.IcosahedronGeometry(s, 0); g.scale(1, R(.4, .7), R(.7, 1.2)); g.rotateY(rnd() * 6); g.translate(x, hgt(x, z) + s * .2, z); ST.push(g); }
  const stM = new THREE.Mesh(mergeGeometries(ST), new THREE.MeshStandardMaterial({ color: 0xb4a890, roughness: .95, flatShading: true })); stM.castShadow = true; stM.receiveShadow = true; scene.add(stM);
  // --- montaña azul lejana con bruma (como la de la referencia) y lomas intermedias ---
  // cordilleras alargadas con picos irregulares (no conos), color de lejanía azulado, sin niebla (ya llevan su bruma)
  const fbm = (x, sd) => Math.sin(x * .9 + sd) * .5 + Math.sin(x * 2.3 + sd * 3) * .25 + Math.sin(x * 5.1 + sd * 7) * .12 + Math.sin(x * 11 + sd) * .05;
  const ridge = (cx, cz, ry, w, h, d, col, sd) => { const g = new THREE.PlaneGeometry(w, d, 160, 24); g.rotateX(-Math.PI / 2); const p = g.attributes.position;
    for (let k = 0; k < p.count; k++) { const x = p.getX(k), z = p.getZ(k), u = x / w * 6.283;
      const top = h * (.55 + .45 * fbm(u, sd)) * (1 - Math.pow(Math.abs(x / (w / 2)), 4)); const prof = Math.exp(-Math.pow(z / (d * .28), 2)); p.setY(k, top * prof); }
    g.computeVertexNormals(); const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: col, roughness: 1, fog: false })); m.rotation.y = ry; m.position.set(cx, -4, cz); scene.add(m); return m; };
  ridge(640, -120, -1.2, 1100, 95, 260, 0x8496b0, 1.3); ridge(-80, 640, .1, 1300, 80, 240, 0x8ea0b6, 2.1); ridge(380, 520, -.7, 900, 60, 200, 0x98a8ba, .4);
  ridge(-560, -300, .9, 1000, 70, 220, 0x90a2b8, 3.3);
  // --- casas de campo de piedra con tejas (además de la granja del glb) ---
  const HG = [], RG = []; for (const [x, z, w, d, h, ry] of [[-26, 58, 8, 6, 5, .2], [10, 62, 6, 5, 4, -.1], [85, -48, 7, 6, 4.5, .4], [96, 26, 9, 6, 5.5, -.3], [140, 40, 10, 7, 6, .1]]) {
    const y = hgt(x, z); const b = new THREE.BoxGeometry(w, h, d); b.rotateY(ry); b.translate(x, y + h / 2 - .2, z); HG.push(b);
    const roof = new THREE.CylinderGeometry(.01, d * .72, 1.8, 4, 1); roof.rotateY(Math.PI / 4); roof.scale(w / d * 1.05, 1, 1); roof.rotateY(ry); roof.translate(x, y + h + .7, z); RG.push(roof); }
  const hm = new THREE.Mesh(mergeGeometries(HG), MAT.muro); hm.castShadow = hm.receiveShadow = true; scene.add(hm);
  const rm = new THREE.Mesh(mergeGeometries(RG), MAT.teja); rm.castShadow = rm.receiveShadow = true; scene.add(rm);
  return out;
}
// colores del suelo v2: tierra ocre seca + hierba agostada + campos en mosaico a lo lejos + camino de tierra
const C = h => new THREE.Color(h);
const SOIL = C('#b98a52'), DRY = C('#c4ab6a'), GREEN = C('#7f9c3e'), DARK = C('#8a6440');
const FIELDS = [C('#d2b46c'), C('#b89a58'), C('#8e9a4c'), C('#c49058'), C('#a8a05a'), C('#dcc07a')];
const hsh = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export function groundColor(x, z, nz, ss, col) {
  const n1 = nz(x * 2.1, z * 2.3), n2 = nz(x * 5.3 + 7, z * 4.9 - 3), n3 = nz(x * .6 + 3, z * .7);
  col.copy(DRY).lerp(SOIL, ss(-.4, 1.2, n2) * .65).lerp(GREEN, ss(-.1, 1.2, n1) * .62).lerp(DARK, ss(.9, 1.6, n3) * .3);
  if (Math.abs(z) < 22 && x > -10 && x < 41) col.lerp(SOIL, .25);
  const d = Math.hypot(x, z); if (d > 75) { const f = FIELDS[(hsh(Math.floor(x / 38) * 17 + Math.floor(z / 26) * 31) * FIELDS.length) | 0]; col.lerp(f, ss(75, 120, d) * .85); }
  const road = Math.abs(z + 42 + Math.sin(x * .03) * 3); if (road < 2.2) col.lerp(C('#d0b080'), (1 - ss(1.4, 2.2, road)) * .8);
  return col; }
