// char83.js — PERSONAJES 3D NUEVOS del 83 (estilo de la referencia: cabeza grande redonda, cuerpo de alubia, contorno negro,
// pero DENTRO del mundo realista: les da el sol, hacen sombra y se mueven con articulaciones).
// makeChar(spec) → {root, J (articulaciones), setFace(expr, look, mouth, blink), pose(nombre, t, opt)}
// El personaje mira a +z en su espacio local. Medidas en metros (altura total ≈ 1,55 m con casco).
import * as THREE from 'three';
const ink = new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { k: { value: .0032 }, col: { value: new THREE.Color('#14100c') } },
  vertexShader: 'uniform float k;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);mv.xyz+=n*min(-mv.z,30.)*k;gl_Position=projectionMatrix*mv;}',
  fragmentShader: 'uniform vec3 col;void main(){gl_FragColor=vec4(col,1.);}' });
export const INK = ink;
const STD = o => new THREE.MeshStandardMaterial(Object.assign({ roughness: .85, metalness: 0 }, o));
function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return { t, c, g }; }
let sd = 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
function addInk(m, k = 1) { const g = m.geometry; const h = new THREE.Mesh(g, ink); h.scale.setScalar(1); h.castShadow = false; h.receiveShadow = false; h.userData.ink = true; m.add(h); return m; }
function mesh(geo, mat, inkIt = true) { const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; if (inkIt) addInk(m); return m; }
const limb = (r, len) => { const g = new THREE.CapsuleGeometry(r, len, 6, 14); g.translate(0, -len / 2, 0); return g; };
// ---------------- telas ----------------
function fabric(base, draw) { return canvasTex(512, 512, (g, w, h) => { g.fillStyle = base; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 1500; i++) { g.fillStyle = rnd() < .5 ? 'rgba(0,0,0,.05)' : 'rgba(255,255,255,.04)'; g.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 3, 2 + rnd() * 3); }
  if (draw) draw(g, w, h); }).t; }
// u=.5 es el frente del cuerpo; y=0 arriba (hombros), y=h abajo (cadera)
const TOP = { // dibujos de uniforme por tipo
  mono: (c) => (g, w, h) => { // mono de tanquista (dungarees), cremallera, bolsillos, manchas de grasa
    g.strokeStyle = 'rgba(0,0,0,.45)'; g.lineWidth = 5; g.beginPath(); g.moveTo(w * .5, h * .12); g.lineTo(w * .5, h * .78); g.stroke();
    for (const x of [.38, .62]) { g.fillStyle = c.dark; g.fillRect(w * x - 34, h * .3, 68, 60); g.strokeStyle = 'rgba(0,0,0,.5)'; g.lineWidth = 4; g.strokeRect(w * x - 34, h * .3, 68, 60); }
    g.fillStyle = '#2a2018'; g.fillRect(0, h * .66, w, 26); g.fillStyle = '#b08a3a'; g.fillRect(w * .5 - 18, h * .655, 36, 30);
    for (let i = 0; i < 7; i++) { g.fillStyle = 'rgba(20,16,10,.35)'; g.beginPath(); g.ellipse(w * (.3 + rnd() * .4), h * (.4 + rnd() * .5), 8 + rnd() * 22, 6 + rnd() * 14, rnd() * 3, 0, 7); g.fill(); } },
  bd: (c) => (g, w, h) => { // battledress británico: bolsillos de pecho, cinturón de lona, cartucheras, correas en Y
    for (const x of [.38, .62]) { g.fillStyle = c.dark; g.fillRect(w * x - 36, h * .26, 72, 58); g.fillStyle = c.base; g.fillRect(w * x - 38, h * .24, 76, 18); g.strokeStyle = 'rgba(0,0,0,.45)'; g.lineWidth = 4; g.strokeRect(w * x - 36, h * .24, 72, 60); g.fillStyle = '#1a1612'; g.beginPath(); g.arc(w * x, h * .27, 5, 0, 7); g.fill(); }
    g.fillStyle = '#c2ae7e'; g.fillRect(0, h * .64, w, 32); for (const x of [.36, .64]) { g.fillStyle = '#b6a272'; g.fillRect(w * x - 30, h * .56, 60, 52); g.strokeStyle = 'rgba(0,0,0,.4)'; g.strokeRect(w * x - 30, h * .56, 60, 52); }
    g.strokeStyle = '#c2ae7e'; g.lineWidth = 16; g.beginPath(); g.moveTo(w * .34, 0); g.lineTo(w * .45, h * .64); g.moveTo(w * .66, 0); g.lineTo(w * .55, h * .64); g.stroke();
    for (let i = 0; i < 4; i++) { g.fillStyle = '#1a1612'; g.beginPath(); g.arc(w * .5, h * (.18 + i * .12), 6, 0, 7); g.fill(); } },
  feld: (c) => (g, w, h) => { // guerrera alemana gris campo: cuello oscuro, 4 bolsillos, cinturón negro con hebilla
    g.fillStyle = '#2e3a2a'; g.fillRect(w * .4, 0, w * .2, 26);
    for (const [x, y] of [[.38, .24], [.62, .24], [.37, .5], [.63, .5]]) { g.fillStyle = c.dark; g.fillRect(w * x - 34, h * y, 68, 64); g.strokeStyle = 'rgba(0,0,0,.45)'; g.lineWidth = 4; g.strokeRect(w * x - 34, h * y, 68, 64); }
    g.fillStyle = '#16140f'; g.fillRect(0, h * .66, w, 26); g.fillStyle = '#9a9a8a'; g.fillRect(w * .5 - 20, h * .655, 40, 30);
    for (let i = 0; i < 5; i++) { g.fillStyle = '#c8c8bc'; g.beginPath(); g.arc(w * .5, h * (.12 + i * .11), 6, 0, 7); g.fill(); }
    g.fillStyle = '#c8c8bc'; g.fillRect(w * .58, h * .12, 34, 10); },
};
// ---------------- caras (pintadas en la esfera de la cabeza; frente en u=.25) ----------------
function drawFace(g, W, H, F, e) { // F rasgos fijos, e {expr, look:[x,y], mouth 0..1, blink 0..1}
  g.fillStyle = F.skin; g.fillRect(0, 0, W, H); const cx = W * .25, cy = H * .52, S = W / 1024 * 1.55;
  // sombra suave del cuello y rubor
  if (F.blush) { g.fillStyle = 'rgba(230,120,110,.25)'; for (const s of [-1, 1]) { g.beginPath(); g.ellipse(cx + s * 70 * S, cy + 22 * S, 26 * S, 14 * S, 0, 0, 7); g.fill(); } }
  if (F.freckles) { g.fillStyle = 'rgba(150,90,50,.6)'; for (let i = 0; i < 16; i++) { const s = i % 2 ? 1 : -1; g.beginPath(); g.arc(cx + s * (40 + (i * 7) % 40) * S, cy + (6 + (i * 5) % 18) * S, 2.6 * S, 0, 7); g.fill(); } }
  if (F.stubble) { g.fillStyle = 'rgba(60,50,45,.22)'; g.beginPath(); g.ellipse(cx, cy + 70 * S, 90 * S, 46 * S, 0, 0, Math.PI); g.fill(); for (let i = 0; i < 240; i++) { g.fillStyle = 'rgba(40,30,28,.35)'; g.fillRect(cx + (rnd() - .5) * 170 * S, cy + (40 + rnd() * 60) * S, 2 * S, 2 * S); } }
  const ex = e.expr || 'neutral', lx = (e.look || [0, 0])[0] * S, ly = (e.look || [0, 0])[1] * S, bl = e.blink || 0;
  const eyeY = cy - 20 * S, eyeDX = F.eyeGap * S;
  const EH = { neutral: 30, angry: 18, shout: 24, scared: 40, smug: 16, surprised: 44, happy: 22, effort: 10, tired: 16 }[ex] * S * (1 - bl);
  for (const s of [-1, 1]) {
    const x = cx + s * eyeDX;
    if (EH > 2) { g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(x, eyeY, 22 * S, EH, 0, 0, 7); g.fill(); g.strokeStyle = '#14100c'; g.lineWidth = 6 * S; g.stroke();
      g.save(); g.beginPath(); g.ellipse(x, eyeY, 22 * S, EH, 0, 0, 7); g.clip(); g.fillStyle = '#14100c'; g.beginPath(); g.arc(x + lx, eyeY + ly + 2 * S, (ex === 'scared' || ex === 'surprised' ? 8 : 12) * S, 0, 7); g.fill(); g.restore();
      if (ex === 'smug' || ex === 'tired') { g.fillStyle = F.skin; g.fillRect(x - 26 * S, eyeY - EH - 4 * S, 52 * S, EH * .9); g.strokeStyle = '#14100c'; g.lineWidth = 6 * S; g.beginPath(); g.moveTo(x - 24 * S, eyeY - EH * .1); g.lineTo(x + 24 * S, eyeY - EH * .1); g.stroke(); }
    } else { g.strokeStyle = '#14100c'; g.lineWidth = 7 * S; g.beginPath(); g.moveTo(x - 20 * S, eyeY); g.quadraticCurveTo(x, eyeY + (ex === 'happy' ? -12 : 6) * S, x + 20 * S, eyeY); g.stroke(); }
    // cejas
    const bA = { neutral: 0, angry: .45, shout: .5, scared: -.35, smug: .12, surprised: -.25, happy: -.1, effort: .35, tired: -.15 }[ex];
    const by = eyeY - (ex === 'surprised' || ex === 'scared' ? 62 : 46) * S;
    g.strokeStyle = F.brow; g.lineWidth = F.browW * S; g.lineCap = 'round'; g.beginPath(); g.moveTo(x - s * 26 * S, by - bA * 18 * S * -1 + 0); g.lineTo(x + s * 26 * S, by + bA * 18 * S); g.stroke();
  }
  if (F.glasses) { g.strokeStyle = '#2a2018'; g.lineWidth = 7 * S; for (const s of [-1, 1]) { g.beginPath(); g.arc(cx + s * eyeDX, eyeY, 40 * S, 0, 7); g.stroke(); } g.beginPath(); g.moveTo(cx - eyeDX + 40 * S, eyeY); g.lineTo(cx + eyeDX - 40 * S, eyeY); g.stroke(); }
  // nariz
  g.strokeStyle = 'rgba(120,80,60,.55)'; g.lineWidth = 5 * S; g.beginPath(); g.moveTo(cx - 4 * S, cy + 4 * S); g.quadraticCurveTo(cx + 10 * S, cy + 18 * S, cx - 6 * S, cy + 22 * S); g.stroke();
  // bigote
  if (F.mustache) { g.fillStyle = F.brow; g.beginPath(); g.ellipse(cx - 24 * S, cy + 36 * S, 30 * S, 11 * S, .15, 0, 7); g.ellipse(cx + 24 * S, cy + 36 * S, 30 * S, 11 * S, -.15, 0, 7); g.fill(); }
  // boca
  const my = cy + 58 * S, mo = e.mouth || 0; g.strokeStyle = '#14100c'; g.lineWidth = 6 * S; g.lineCap = 'round';
  if (ex === 'shout' || mo > .15) { const hh = (ex === 'shout' ? 40 : 10 + 26 * mo) * S, ww = (ex === 'shout' ? 46 : 26) * S; g.fillStyle = '#3a1410'; g.beginPath(); g.ellipse(cx, my + 6 * S, ww, hh, 0, 0, 7); g.fill(); g.stroke();
    if (ex === 'shout') { g.fillStyle = '#ffffff'; g.fillRect(cx - ww * .8, my + 6 * S - hh * .85, ww * 1.6, hh * .4); g.strokeStyle = '#14100c'; g.lineWidth = 3 * S; for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(cx + i * ww * .3, my + 6 * S - hh * .85); g.lineTo(cx + i * ww * .3, my + 6 * S - hh * .45); g.stroke(); } } }
  else if (ex === 'happy' || ex === 'smug') { g.beginPath(); g.moveTo(cx - 30 * S, my); g.quadraticCurveTo(cx + (ex === 'smug' ? 10 : 0) * S, my + 24 * S, cx + 30 * S, my - (ex === 'smug' ? 10 : 0) * S); g.stroke(); }
  else if (ex === 'angry' || ex === 'scared' || ex === 'tired') { g.beginPath(); g.moveTo(cx - 26 * S, my + 8 * S); g.quadraticCurveTo(cx, my - 10 * S, cx + 26 * S, my + 8 * S); g.stroke(); }
  else if (ex === 'effort') { g.fillStyle = '#ffffff'; g.fillRect(cx - 30 * S, my - 6 * S, 60 * S, 16 * S); g.strokeRect(cx - 30 * S, my - 6 * S, 60 * S, 16 * S); }
  else { g.beginPath(); g.moveTo(cx - 22 * S, my); g.lineTo(cx + 22 * S, my); g.stroke(); }
  if (ex === 'scared' || ex === 'effort') { g.fillStyle = 'rgba(150,200,255,.85)'; g.beginPath(); g.ellipse(cx + 96 * S, eyeY - 30 * S, 9 * S, 15 * S, 0, 0, 7); g.fill(); }
  // orejas (pintadas en los lados)
  g.fillStyle = F.skin2; for (const s of [-1, 1]) { g.beginPath(); g.ellipse(W * .25 + s * W * .25, cy, (F.ears || 1) * 16 * S, 26 * S, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(20,16,12,.5)'; g.lineWidth = 4 * S; g.stroke(); }
}
// ---------------- sombreros ----------------
function hat(kind, col) {
  const G = new THREE.Group(); const M = STD({ color: col, roughness: .8 });
  if (kind === 'boina') { const b = mesh(new THREE.SphereGeometry(.27, 32, 16), STD({ color: '#1b1b1e', roughness: .95 })); b.scale.set(1.08, .34, 1.08); b.position.set(-.05, .2, -.02); b.rotation.z = .3; G.add(b);
    const badge = mesh(new THREE.CylinderGeometry(.035, .035, .012, 16), STD({ color: '#c8a848', metalness: .8, roughness: .35 }), false); badge.rotation.x = Math.PI / 2; badge.position.set(.12, .2, .24); G.add(badge);
    const gog = new THREE.Group(); for (const s of [-1, 1]) { const l = mesh(new THREE.CylinderGeometry(.045, .045, .04, 16), STD({ color: '#3a3020' })); l.rotation.x = Math.PI / 2 - .4; l.position.set(s * .06, .27, .2); gog.add(l);
      const gl = mesh(new THREE.CylinderGeometry(.036, .036, .045, 16), STD({ color: '#88a0a8', metalness: .5, roughness: .1 }), false); gl.rotation.x = Math.PI / 2 - .4; gl.position.set(s * .06, .275, .205); gog.add(gl); } G.add(gog); }
  if (kind === 'brodie' || kind === 'brodie_red') { const d = mesh(new THREE.SphereGeometry(.25, 32, 14, 0, Math.PI * 2, 0, Math.PI / 2), M); d.scale.set(1, .62, 1.06); d.position.y = .12; G.add(d);
    const br = mesh(new THREE.CylinderGeometry(.38, .39, .022, 44), M); br.position.y = .12; G.add(br);
    const net = canvasTex(256, 256, (g, w, h) => { g.strokeStyle = 'rgba(30,26,18,.7)'; g.lineWidth = 2; for (let i = 0; i < w; i += 16) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 40, h); g.moveTo(i, h); g.lineTo(i + 40, 0); g.stroke(); } for (let i = 0; i < 30; i++) { g.fillStyle = rnd() < .5 ? '#5a6a2a' : '#7a6a3a'; g.fillRect(rnd() * w, rnd() * h, 12, 6); } }).t;
    const n = new THREE.Mesh(new THREE.SphereGeometry(.255, 32, 14, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ map: net, transparent: true, roughness: 1 })); n.scale.set(1, .64, 1.08); n.position.y = .12; G.add(n);
    const st = mesh(new THREE.TorusGeometry(.245, .008, 6, 30, Math.PI), STD({ color: '#3a2e1e' }), false); st.rotation.set(0, Math.PI / 2, Math.PI); st.position.y = .1; G.add(st); }
  if (kind === 'stahl') { const pts = [[0, .27], [.12, .26], [.2, .22], [.25, .14], [.265, .05], [.27, -.02], [.3, -.08], [.31, -.1], [.0, -.1]].map(([x, y]) => new THREE.Vector2(x, y));
    const h = mesh(new THREE.LatheGeometry(pts, 40), STD({ color: '#4a4e46', roughness: .7, metalness: .2 })); h.position.y = .17; h.scale.set(1.05, .95, 1.08); G.add(h); }
  if (kind === 'gorra') { const c = mesh(new THREE.CylinderGeometry(.26, .25, .1, 32), M); c.position.y = .2; c.scale.set(1, 1, 1.05); G.add(c);
    const v = mesh(new THREE.CylinderGeometry(.18, .18, .015, 24, 1, false, -Math.PI / 2, Math.PI), STD({ color: '#1a1612' })); v.position.set(0, .16, .2); G.add(v); }
  return G;
}
// ---------------- personaje ----------------
export function makeChar(sp) {
  sd = sp.seed || 7;
  const C = { base: sp.top, dark: sp.topDark || sp.top }; const H = sp.h || 1; const bw = sp.bw || 1;
  const root = new THREE.Group(); const J = {};
  const legL = .44 * (sp.leg || 1);
  J.hips = new THREE.Group(); J.hips.position.y = legL + .06; root.add(J.hips);
  J.body = new THREE.Group(); J.hips.add(J.body);
  const prof = [[.0, 0], [.17, .0], [.215, .06], [.235, .2], [.232, .38], [.215, .52], [.18, .6], [.11, .66], [.0, .68]].map(([r, y]) => new THREE.Vector2(r, y * H));
  const topT = fabric(C.base, TOP[sp.uni](C)); topT.wrapS = THREE.RepeatWrapping; topT.offset.x = 0; topT.repeat.set(1, 1);
  topT.flipY = true; const bodyGeo = new THREE.LatheGeometry(prof, 40, Math.PI); bodyGeo.scale(bw, 1, bw * .86);
  const uvB = bodyGeo.attributes.uv; for (let i = 0; i < uvB.count; i++) uvB.setY(i, 1 - (1 - uvB.getY(i)) * 1.0);
  const body = mesh(bodyGeo, STD({ map: topT, roughness: .9 })); J.body.add(body);
  // cuello y cabeza
  J.head = new THREE.Group(); J.head.position.y = .66 * H + .17; J.body.add(J.head);
  const fc = canvasTex(1024, 512, () => {}); const F = Object.assign({ skin: '#f6ead6', skin2: '#ead8bc', brow: '#2a1c14', browW: 12, eyeGap: 52 }, sp.face);
  const faceDraw = (e) => { sd = sp.seed || 7; drawFace(fc.g, 1024, 512, F, e); fc.t.needsUpdate = true; };
  faceDraw({ expr: 'neutral' });
  const head = mesh(new THREE.SphereGeometry(.25, 48, 32), STD({ map: fc.t, roughness: .7 })); head.scale.set(1, .96 * (sp.headY || 1), .98); J.head.add(head);
  if (sp.hair) { const hr = mesh(new THREE.SphereGeometry(.255, 32, 16, 0, Math.PI * 2, 0, Math.PI * .42), STD({ color: sp.hair, roughness: .9 })); hr.rotation.x = -.25; J.head.add(hr); }
  const ht = hat(sp.hat, sp.hatCol || '#5a5a36'); J.head.add(ht);
  if (sp.collarRank) { const s = mesh(new THREE.BoxGeometry(.1, .03, .01), STD({ color: '#e8e0c8' }), false); }
  // brazos
  const sleeve = STD({ color: C.base, roughness: .9 }); const skin = STD({ color: F.skin, roughness: .7 });
  for (const s of [-1, 1]) { const S = s > 0 ? 'L' : 'R';
    const sh = new THREE.Group(); sh.position.set(s * .22 * bw, .54 * H, 0); J.body.add(sh); J['arm' + S] = sh;
    sh.add(mesh(limb(.058, .22), sleeve));
    const el = new THREE.Group(); el.position.y = -.27; sh.add(el); J['fore' + S] = el; el.add(mesh(limb(.052, .2), sleeve));
    const hd = new THREE.Group(); hd.position.y = -.27; el.add(hd); J['hand' + S] = hd; const hm = mesh(new THREE.SphereGeometry(.068, 18, 12), sp.gloves ? STD({ color: sp.gloves }) : skin); hm.scale.set(1, 1.1, .9); hd.add(hm);
    if (sp.stripes && s < 0) for (let i = 0; i < 3; i++) { const v = mesh(new THREE.TorusGeometry(.05, .009, 4, 16, Math.PI * .7), STD({ color: '#f0e6c8' }), false); v.rotation.set(0, Math.PI / 2, -Math.PI / 2 - Math.PI * .35); v.position.set(s * .045, -.08 - i * .03, 0); sh.add(v); }
  }
  // piernas
  const pants = STD({ color: sp.pants || C.dark, roughness: .9 }); const bootM = STD({ color: sp.boots || '#2a2018', roughness: .6 });
  for (const s of [-1, 1]) { const S = s > 0 ? 'L' : 'R';
    const hp = new THREE.Group(); hp.position.set(s * .1 * bw, .02, 0); J.hips.add(hp); J['leg' + S] = hp; hp.add(mesh(limb(.072, legL * .42), pants));
    const kn = new THREE.Group(); kn.position.y = -legL * .5; hp.add(kn); J['shin' + S] = kn; kn.add(mesh(limb(.064, legL * .36), sp.gaiters ? STD({ color: sp.gaiters }) : pants));
    const ft = new THREE.Group(); ft.position.y = -legL * .48; kn.add(ft); J['foot' + S] = ft; const b = mesh(new THREE.SphereGeometry(.085, 16, 10), bootM); b.scale.set(1, .62, 1.55); b.position.set(0, -.02, .05); ft.add(b);
  }
  // accesorios en la mano derecha / espalda
  const prop = {};
  if (sp.prop === 'llave') { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(.03, .32, .018), STD({ color: '#8a8a86', metalness: .8, roughness: .35 }))); const jaw = mesh(new THREE.TorusGeometry(.04, .014, 8, 16, Math.PI * 1.4), STD({ color: '#8a8a86', metalness: .8, roughness: .35 })); jaw.position.y = .17; g.add(jaw); g.position.set(0, -.06, .05); g.rotation.x = 1.3; J.handR.add(g); prop.llave = g; }
  if (sp.prop === 'fusil' || sp.prop === 'bayoneta') { const g = new THREE.Group(); const wood = STD({ color: '#6a4a2c', roughness: .7 }), steel = STD({ color: '#3a3a38', metalness: .7, roughness: .4 });
    g.add(mesh(new THREE.BoxGeometry(.05, .07, .78), wood)); const br = mesh(new THREE.CylinderGeometry(.012, .012, .5, 8), steel); br.rotation.x = Math.PI / 2; br.position.set(0, .03, .55); g.add(br);
    const st = mesh(new THREE.BoxGeometry(.045, .12, .26), wood); st.position.set(0, -.04, -.45); g.add(st);
    if (sp.prop === 'bayoneta') { const bn = mesh(new THREE.BoxGeometry(.008, .024, .3), STD({ color: '#c8ccd0', metalness: .9, roughness: .2 })); bn.position.set(0, .03, .93); g.add(bn); }
    g.position.set(0, -.02, .1); J.handR.add(g); prop.fusil = g; }
  if (sp.prop === 'prismaticos') { const g = new THREE.Group(); for (const s of [-1, 1]) { const c = mesh(new THREE.CylinderGeometry(.03, .035, .14, 12), STD({ color: '#1e1e1c' })); c.rotation.x = Math.PI / 2; c.position.x = s * .04; g.add(c); } g.position.set(.06, 0, .08); J.handR.add(g); prop.prism = g; }
  if (sp.prop === 'taza') { const g = mesh(new THREE.CylinderGeometry(.045, .04, .09, 16), STD({ color: '#d8d0c0', roughness: .4 })); g.position.set(0, .02, .07); J.handR.add(g); prop.taza = g; }
  if (sp.pack) { const p = mesh(new THREE.BoxGeometry(.3 * bw, .3, .14), STD({ color: '#8a7a52' })); p.position.set(0, .4 * H, -.22 * bw); J.body.add(p); }
  const ch = { root, J, sp, prop, setFace: faceDraw, face: '' };
  ch.pose = (name, t, o = {}) => POSE(ch, name, t, o);
  return ch;
}
// ---------------- poses / animaciones (todas en función de t) ----------------
const R0 = j => { j.rotation.set(0, 0, 0); };
export function POSE(ch, name, t, o) {
  const J = ch.J; ['body', 'head', 'armL', 'armR', 'foreL', 'foreR', 'legL', 'legR', 'shinL', 'shinR', 'footL', 'footR', 'handL', 'handR'].forEach(k => R0(J[k]));
  const legL = .44 * (ch.sp.leg || 1); J.hips.position.set(0, legL + .06, 0); J.hips.rotation.set(0, 0, 0);
  const br = Math.sin(t * 2.1 + (ch.sp.seed || 0)) * .012; // respiración
  J.body.scale.set(1, 1 + br, 1); J.armL.rotation.z = .12 + br; J.armR.rotation.z = -.12 - br; J.foreL.rotation.x = -.15; J.foreR.rotation.x = -.15;
  J.head.rotation.set((o.nod || 0) + Math.sin(t * 1.3) * .02, (o.yaw || 0) + Math.sin(t * .7 + 1) * .04, o.tilt || 0);
  const walk = (sp, amp = 1) => { const ph = t * sp * 2 * Math.PI; const s = Math.sin(ph), c = Math.cos(ph);
    J.legL.rotation.x = -s * .55 * amp; J.legR.rotation.x = s * .55 * amp; J.shinL.rotation.x = Math.max(0, c) * .8 * amp; J.shinR.rotation.x = Math.max(0, -c) * .8 * amp;
    J.footL.rotation.x = -s * .2; J.footR.rotation.x = s * .2; J.hips.position.y += Math.abs(Math.cos(ph)) * .035 * amp; J.body.rotation.x = .06 * amp; J.body.rotation.y = s * .06 * amp;
    J.armL.rotation.x = s * .45 * amp; J.armR.rotation.x = -s * .45 * amp; J.foreL.rotation.x = -.3; J.foreR.rotation.x = -.3; };
  switch (name) {
    case 'idle': J.body.rotation.z = Math.sin(t * .8) * .015; break;
    case 'walk': walk(o.rate || 1.6, o.amp || 1); break;
    case 'march': walk(o.rate || 1.7, 1); J.armR.rotation.x = -.15; J.foreR.rotation.x = -1.1; J.armR.rotation.z = -.25; break; // fusil al hombro
    case 'grab': { // agarra del cuello con la derecha y le zarandea; la izquierda en puño, con rabia
      const sh = Math.sin(t * 16) * .06; J.body.rotation.x = .18; J.armR.rotation.set(-1.45 + sh, 0, -.15); J.foreR.rotation.x = -.35; J.armL.rotation.set(-.6, 0, .45); J.foreL.rotation.x = -1.6 + sh; J.head.rotation.x += .1; break; }
    case 'grabbed': { const sh = Math.sin(t * 16 + 1) * .05; J.body.rotation.x = -.12 + sh; J.body.rotation.z = sh; J.hips.position.y += .02; break; }
    case 'wrench': { const c = Math.sin(t * 5); J.body.rotation.x = .25; J.armR.rotation.set(-1.25, 0, -.1); J.foreR.rotation.set(-.5, 0, c * .5); J.handR.rotation.z = c * .6; J.armL.rotation.set(-1.1, 0, .3); J.foreL.rotation.x = -.6; J.head.rotation.x += .2; break; }
    case 'poke': { // agachado pinchando el suelo con la bayoneta
      const c = Math.max(0, Math.sin(t * 3.2)); J.hips.position.y -= .14; J.legL.rotation.x = -.9; J.shinL.rotation.x = 1.5; J.legR.rotation.x = .2; J.shinR.rotation.x = 1.2; J.body.rotation.x = .55;
      J.armR.rotation.set(-.6 - c * .35, 0, -.05); J.foreR.rotation.x = -.6; J.armL.rotation.set(-.9 - c * .3, 0, .2); J.foreL.rotation.x = -.5; if (ch.prop.fusil) ch.prop.fusil.rotation.x = .9 + c * .1; J.head.rotation.x += .35; break; }
    case 'tremble': { const sh = Math.sin(t * 38) * .05; J.body.rotation.z = sh; J.armL.rotation.set(-.5, 0, .3 + sh); J.armR.rotation.set(-.5, 0, -.3 - sh); J.foreL.rotation.x = -1.1; J.foreR.rotation.x = -1.1; J.hips.position.y -= .03; break; }
    case 'handsUp': { const sh = Math.sin(t * 9) * .05; J.armL.rotation.set(0, 0, 2.75 + sh); J.armR.rotation.set(0, 0, -2.75 - sh); J.foreL.rotation.x = -.25; J.foreR.rotation.x = -.25; J.body.rotation.x = -.06; break; }
    case 'point': J.armR.rotation.set(-1.5, 0, -.05); J.foreR.rotation.x = -.05; J.body.rotation.y = -.15; break;
    case 'binoc': J.armR.rotation.set(-1.9, 0, .35); J.foreR.rotation.x = -1.6; J.armL.rotation.set(-1.9, 0, -.35); J.foreL.rotation.x = -1.6; J.head.rotation.x = -.05; break;
    case 'sitCoffee': { J.hips.position.y = .38; J.legL.rotation.x = -1.45; J.legR.rotation.x = -1.35; J.shinL.rotation.x = 1.4; J.shinR.rotation.x = 1.3; J.body.rotation.x = -.12;
      const sip = Math.max(0, Math.sin(t * .9)) ; J.armR.rotation.set(-.9 - sip * .6, 0, -.2); J.foreR.rotation.x = -1.3 - sip * .3; J.armL.rotation.set(-.2, 0, .5); J.foreL.rotation.x = -.9; J.head.rotation.x -= sip * .15; break; }
    case 'laugh': { const k = Math.abs(Math.sin(t * 11)); J.body.rotation.x = -.15 - k * .06; J.armL.rotation.set(-.3, 0, .5); J.foreL.rotation.x = -1.7; J.armR.rotation.set(-.6, 0, -.6); J.foreR.rotation.x = -1.5; J.hips.position.y += k * .015; break; }
    case 'crouch': J.hips.position.y -= .2; J.legL.rotation.x = -1.2; J.shinL.rotation.x = 1.9; J.legR.rotation.x = -.5; J.shinR.rotation.x = 1.9; J.body.rotation.x = .3; break;
  }
}
// ---------------- REPARTO del 83 (nuevo: nada del 82) ----------------
export const CAST83 = {
  // el protagonista: mecánico tanquista joven (boina negra del Real Cuerpo de Tanques con gafas, mono manchado de grasa, pecas, llave inglesa)
  tanquista: { seed: 11, uni: 'mono', top: '#6f6a52', topDark: '#5a5640', pants: '#5a5640', hat: 'boina', face: { freckles: true, blush: true, brow: '#7a3a1c', browW: 10, eyeGap: 50 }, prop: 'llave', boots: '#2a1e16' },
  // el sargento: grande y ancho, barba de tres días, cejas muy gruesas, casco con red, galones
  sargento: { seed: 23, uni: 'bd', top: '#7a6a44', topDark: '#5e5234', hat: 'brodie', hatCol: '#5a5634', bw: 1.25, h: 1.05, face: { stubble: true, brow: '#1a1210', browW: 18, eyeGap: 56, skin: '#f2dcc0', skin2: '#e4c8a6' }, stripes: true, gaiters: '#a89a70', pack: false },
  // el de la bayoneta: flaco y nervioso, casco que le queda grande, orejas de soplillo
  bayoneta: { seed: 31, uni: 'bd', top: '#7e6e48', topDark: '#62563a', hat: 'brodie', hatCol: '#56523a', bw: .82, h: 1.06, leg: 1.12, headY: 1.04, face: { ears: 1.6, brow: '#4a3020', browW: 9, eyeGap: 48 }, prop: 'bayoneta', gaiters: '#a89a70' },
  // soldados del pelotón (con gafas / con mochila)
  soldado1: { seed: 41, uni: 'bd', top: '#7a6a46', topDark: '#5e5236', hat: 'brodie', hatCol: '#585436', face: { glasses: true, brow: '#3a2a1c', browW: 10 }, prop: 'fusil', pack: true, gaiters: '#a89a70' },
  soldado2: { seed: 53, uni: 'bd', top: '#766844', topDark: '#5a4e32', hat: 'brodie', hatCol: '#5c5838', bw: 1.1, face: { mustache: true, brow: '#5a3a22', browW: 12, skin: '#e8c8a0', skin2: '#d8b48a' }, prop: 'fusil', pack: true, gaiters: '#a89a70' },
  // el enemigo: ametrallador alemán tranquilo con su café (el «día más fácil de su guerra») y el oficial con prismáticos
  aleman: { seed: 61, uni: 'feld', top: '#6a6e5e', topDark: '#55594a', pants: '#55594a', hat: 'stahl', face: { brow: '#c8a868', browW: 9, eyeGap: 50 }, prop: 'taza', boots: '#16120e' },
  oficial: { seed: 71, uni: 'feld', top: '#6e7262', topDark: '#585c4c', pants: '#3e3e36', hat: 'gorra', hatCol: '#5e6252', face: { brow: '#3a2a1a', browW: 11, eyeGap: 50, glasses: false }, prop: 'prismaticos', boots: '#16120e' },
};
