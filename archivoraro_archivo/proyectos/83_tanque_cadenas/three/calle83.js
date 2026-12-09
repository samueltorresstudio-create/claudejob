// calle83.js — CALLE de pueblo (años 40) para el plano del ciego (P16). Solo se ve con s.calle=1.
// El usuario (09-12-2026): «tiene que ser como un ciudadano en la calle normal, no un militar».
import * as THREE from 'three';
export const TH = -1.259;
export function buildCalle(scene, { tex, STD, hgt, X0 = -70, Z0 = -70 }) {
  const G = new THREE.Group(); G.visible = false; scene.add(G);
  let Y0 = -1e9; for (let x = -30; x <= 30; x += 3) for (let z = -14; z <= 14; z += 3) Y0 = Math.max(Y0, hgt(X0 + x * Math.cos(TH) + z * Math.sin(TH), Z0 - x * Math.sin(TH) + z * Math.cos(TH))); Y0 += .06;
  G.position.set(X0, Y0, Z0); G.rotation.y = TH;   // la calle va hacia el sol: luz de tarde a lo largo de la calle
  let sd = 7; const rr = () => { sd = (sd * 16807) % 2147483647; return (sd - 1) / 2147483646; }; const R = (a, b) => a + rr() * (b - a);
  // adoquines
  const cob = tex(512, 512, (g, w, h) => { g.fillStyle = '#5c5048'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 32) for (let x = (y / 32 % 2) * 20; x < w; x += 40) { const l = R(.75, 1.1); g.fillStyle = `rgb(${132 * l | 0},${120 * l | 0},${108 * l | 0})`;
      g.beginPath(); g.roundRect(x + 2, y + 2, 36, 28, 9); g.fill(); g.fillStyle = 'rgba(255,255,255,.08)'; g.beginPath(); g.roundRect(x + 6, y + 5, 22, 8, 4); g.fill(); } }, [28, 2.4]);
  const acera = tex(256, 256, (g, w, h) => { g.fillStyle = '#9c968a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#6e685e'; g.lineWidth = 3;
    for (let y = 0; y <= h; y += 64) for (let x = 0; x <= w; x += 64) { g.fillStyle = `rgba(${R(150, 190) | 0},${R(145, 180) | 0},${R(130, 165) | 0},.5)`; g.fillRect(x + 2, y + 2, 60, 60); g.strokeRect(x, y, 64, 64); } }, [27, 1]);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(70, 6).rotateX(-Math.PI / 2), STD({ map: cob, roughness: .95 })); road.receiveShadow = true; G.add(road);
  for (const s of [-1, 1]) { const a = new THREE.Mesh(new THREE.BoxGeometry(70, .16, 2.6), STD({ map: acera, roughness: .9 })); a.position.set(0, .08, s * 4.3); a.receiveShadow = a.castShadow = true; G.add(a);
    const k = new THREE.Mesh(new THREE.BoxGeometry(70, .18, .22), STD({ color: 0x8a8478 })); k.position.set(0, .09, s * 3.05); k.receiveShadow = true; G.add(k); }
  // fachadas
  const COLS = ['#d8c49a', '#c9a58a', '#e0d6bc', '#b8b29a', '#d4b48c', '#c8ccc0', '#dcc4a8'], SIGN = ['PANADERÍA', 'CAFÉ', 'ULTRAMARINOS', 'BARBERÍA', 'ZAPATERÍA', '', ''];
  const fach = (col, sign, pisos) => tex(512, 256 * pisos, (g, w, h) => { g.fillStyle = col; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(0,0,0,${R(0, .05)})`; g.fillRect(R(0, w), R(0, h), R(2, 9), R(2, 9)); }
    const gr = g.createLinearGradient(0, h - 60, 0, h); gr.addColorStop(0, 'rgba(60,45,30,0)'); gr.addColorStop(1, 'rgba(60,45,30,.45)'); g.fillStyle = gr; g.fillRect(0, h - 60, w, 60);
    for (let p = 0; p < pisos; p++) { const y = p * 256; const bajo = p === pisos - 1;
      if (bajo) { g.fillStyle = '#3a2a1e'; g.fillRect(40, y + 70, 110, 186); g.fillStyle = '#2a3238'; g.fillRect(200, y + 80, 260, 120); g.strokeStyle = '#4a3020'; g.lineWidth = 10; g.strokeRect(200, y + 80, 260, 120);
        g.fillStyle = 'rgba(255,240,200,.25)'; g.fillRect(212, y + 92, 90, 50); if (sign) { g.fillStyle = '#2a2018'; g.fillRect(190, y + 22, 290, 44); g.fillStyle = '#e8d8a8'; g.font = 'bold 30px serif'; g.textAlign = 'center'; g.fillText(sign, 335, y + 55); }
        g.fillStyle = '#c8a060'; g.beginPath(); g.arc(135, y + 165, 6, 0, 7); g.fill(); }
      else for (const x of [70, 300]) { g.fillStyle = '#4a3a2c'; g.fillRect(x - 8, y + 60, 156, 150); g.fillStyle = '#26303a'; g.fillRect(x, y + 68, 140, 134); g.fillStyle = 'rgba(200,220,240,.22)'; g.fillRect(x + 8, y + 74, 50, 60);
        g.strokeStyle = '#4a3a2c'; g.lineWidth = 8; g.beginPath(); g.moveTo(x + 70, y + 68); g.lineTo(x + 70, y + 202); g.moveTo(x, y + 135); g.lineTo(x + 140, y + 135); g.stroke();
        g.fillStyle = col === '#c8ccc0' ? '#3c5a3a' : '#5a3a2a'; g.fillRect(x - 40, y + 60, 30, 150); g.fillRect(x + 150, y + 60, 30, 150); g.fillStyle = '#8a8070'; g.fillRect(x - 14, y + 208, 168, 14); } } });
  let x = -34;
  for (const s of [-1, 1]) { x = -34 + (s > 0 ? 3 : 0); let k = s > 0 ? 3 : 0;
    while (x < 34) { const wd = R(5, 8), pisos = R(0, 1) < .5 ? 2 : 3, hh = pisos * 3.1; const col = COLS[k % COLS.length], sign = SIGN[(k * 3 + (s > 0 ? 1 : 0)) % SIGN.length];
      const t = fach(col, sign, pisos); t.repeat.set(Math.max(1, Math.round(wd / 4.5)), 1);
      const m = new THREE.Mesh(new THREE.BoxGeometry(wd, hh, 6), [STD({ color: col }), STD({ color: col }), STD({ color: 0x6a4a3a }), STD({ color: col }), s < 0 ? STD({ map: t }) : STD({ color: col }), s > 0 ? STD({ map: t }) : STD({ color: col })]);
      m.position.set(x + wd / 2, hh / 2, s * (5.6 + 3)); m.castShadow = m.receiveShadow = true; G.add(m);
      const roof = new THREE.Mesh(new THREE.BoxGeometry(wd + .1, .35, 6.6), STD({ color: 0x8a4a34, roughness: .9 })); roof.position.set(x + wd / 2, hh + .17, s * 8.6); roof.castShadow = true; G.add(roof);
      const cor = new THREE.Mesh(new THREE.BoxGeometry(wd, .18, .3), STD({ color: 0xbab2a0 })); cor.position.set(x + wd / 2, hh - .3, s * 5.6 - s * .1); G.add(cor);
      x += wd + .02; k++; } }
  // cierre del fondo (iglesia) y farolas, banco, macetas y una caja en la acera (lo que encuentra el bastón)
  const end = new THREE.Mesh(new THREE.BoxGeometry(2, 11, 18), STD({ color: 0xd8ccb0 })); end.position.set(-36, 5.5, 0); end.castShadow = true; G.add(end);
  const tor = new THREE.Mesh(new THREE.ConeGeometry(2.2, 4, 4).rotateY(Math.PI / 4), STD({ color: 0x9a4a30 })); tor.position.set(-36, 13, 0); G.add(tor);
  const hierro = STD({ color: 0x22262a, roughness: .5, metalness: .6 });
  for (const fx of [-24, -10, 6, 20]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.06, .09, 3.6, 8), hierro); p.position.set(fx, 1.8, 3.4); p.castShadow = true; G.add(p);
    const l = new THREE.Mesh(new THREE.CylinderGeometry(.22, .12, .45, 6), STD({ color: 0xfff0c8, emissive: 0x332a10 })); l.position.set(fx, 3.75, 3.4); G.add(l);
    const c = new THREE.Mesh(new THREE.ConeGeometry(.3, .25, 6), hierro); c.position.set(fx, 4.08, 3.4); G.add(c); }
  const madera = STD({ color: 0x7a5434, roughness: .9 });
  const tabla = tex(128, 128, (g, w, h) => { g.fillStyle = '#9a7048'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 32) { g.fillStyle = `rgba(${R(90, 140) | 0},${R(60, 95) | 0},${R(30, 55) | 0},.6)`; g.fillRect(0, y + 2, w, 28); g.fillStyle = '#3a2614'; g.fillRect(0, y, w, 3); }
    g.strokeStyle = '#3a2614'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6); g.fillStyle = '#2a2a2a'; for (const [a, b] of [[10, 10], [118, 10], [10, 118], [118, 118]]) { g.beginPath(); g.arc(a, b, 4, 0, 7); g.fill(); } });
  const caja = new THREE.Mesh(new THREE.BoxGeometry(.55, .45, .45), STD({ map: tabla, roughness: .9 })); caja.position.set(-2.2, .16 + .225, 4.2); caja.castShadow = true; G.add(caja);
  for (const [bx, bz] of [[-9, 5.2], [6, 5.2], [16, -5.2]]) { const m = new THREE.Mesh(new THREE.CylinderGeometry(.28, .2, .5, 10), STD({ color: 0x9a5a3a })); m.position.set(bx, .41, bz); m.castShadow = true; G.add(m);
    const pl = new THREE.Mesh(new THREE.IcosahedronGeometry(.42, 1), STD({ color: 0x4e6a34 })); pl.position.set(bx, .9, bz); pl.castShadow = true; G.add(pl); }
  const banco = new THREE.Group(); const b1 = new THREE.Mesh(new THREE.BoxGeometry(1.6, .06, .45), madera); b1.position.set(0, .48, 0); const b2 = new THREE.Mesh(new THREE.BoxGeometry(1.6, .4, .05), madera); b2.position.set(0, .75, -.2); banco.add(b1, b2);
  banco.position.set(-13, .16, -4.6); banco.rotation.y = Math.PI; banco.traverse(o => o.castShadow = true); G.add(banco);
  const loc = (x, z) => { const dx = x - X0, dz = z - Z0; return [dx * Math.cos(TH) - dz * Math.sin(TH), dx * Math.sin(TH) + dz * Math.cos(TH)]; };
  return { G, Y0, X0, Z0, loc };
}
