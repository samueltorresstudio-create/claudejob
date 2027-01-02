// extra111_b.js — LO QUE FALTABA PARA LA 2.ª TANDA DEL 111: interior del búnker, carro de faroles, palmeras sueltas en el claro, ojeras y farol con resplandor.
// Es un script normal (no módulo): scene lo carga con «import './extra111_b.js'» y comp111.html con <script src> al final. Lo monta three/r_b.sh en el taller.
//   estado.bunker = 1 (sala en el origen; poner selva 0 y base 0) · estado.carro = {p,ry} · estado.palB = [[x,z,forma 0-2,ry,escala,inclina]…] · estado.cocos = [[x,y,z]…]
//   2D: oL/oR {k:'farolL111'} = farol encendido con halo · todos los soldados con ojeras si window.OJERAS111 !== 0
(() => {
window.EXTRA111B = { tres({ E, Y, U, std, txt }) {
  const { THREE: T3, scene, MAT, tex } = E, { V, G, PI, OBJ } = Y, { ph } = U; const rz = (() => { let s = 6007; return () => (s = (s * 16807) % 2147483647) / 2147483647; })(), ra = (a, b) => a + (b - a) * rz();
  const malla = (g, m, n, par, sh = 1) => { const q = new T3.Mesh(g, m); q.castShadow = !!sh; q.receiveShadow = true; q.name = n; par.add(q); return q; };
  // ================= DENTRO DEL BÚNKER =================  x ±2,7 · puerta en z −3, en lo alto de tres escalones (y 1,2) · techo 4,7 · abierto por delante (la cámara está en z ≈ 3)
  const B = new T3.Group(); B.name = 'bunker'; scene.add(B); G.bunker = B; const SI = 1.2, AL = 2.6;
  {
    // paredes pintadas a dos colores, con desconchones y el encofrado debajo
    const pared = tex(2048, 1024, (g, w, h) => { g.fillStyle = '#d9c48e'; g.fillRect(0, 0, w, h); g.fillStyle = '#2f8a78'; g.fillRect(0, h * .42, w, h * .58); g.fillStyle = '#c8412f'; g.fillRect(0, h * .405, w, h * .028);
      for (let y = 0; y < h; y += 128) { g.fillStyle = `rgba(20,24,40,${.03 + .07 * rz()})`; g.fillRect(0, y, w, 128); g.strokeStyle = 'rgba(30,30,44,.42)'; g.lineWidth = 5; g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= w; x += 64) g.lineTo(x, y + ra(-3, 3)); g.stroke(); g.strokeStyle = 'rgba(255,250,220,.22)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, y + 6); g.lineTo(w, y + 6); g.stroke(); }
      for (let i = 0; i < 20; i++) { const x = rz() * w, y = rz() * h, r = 16 + rz() * 46; g.fillStyle = '#a9a596'; g.beginPath(); for (let k = 0; k < 11; k++) { const a = k / 11 * 6.283, q = r * (.6 + .6 * rz()); g[k ? 'lineTo' : 'moveTo'](x + Math.cos(a) * q * 1.5, y + Math.sin(a) * q); } g.fill(); g.strokeStyle = 'rgba(255,250,225,.5)'; g.lineWidth = 4; g.stroke(); }
      for (let i = 0; i < 16; i++) { const x = rz() * w, l = 200 + rz() * 600, q = g.createLinearGradient(0, 0, 0, l); q.addColorStop(0, 'rgba(60,44,40,.45)'); q.addColorStop(1, 'rgba(60,44,40,0)'); g.fillStyle = q; g.fillRect(x, 0, 14 + rz() * 40, l); } }, 1);
    const MP = std({ map: pared, roughness: .62, bumpMap: pared, bumpScale: 1.4, side: T3.DoubleSide });
    const plano = (w, h, f) => { const g = new T3.PlaneGeometry(w, h, 2, 2), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setX(i, u.getX(i) * w / 4.2); f(g); malla(g, MP, 'bunker', B); };
    plano(6.6, AL, g => { g.rotateY(PI / 2); g.translate(-2.7, AL / 2, 0); }); plano(6.6, AL, g => { g.rotateY(-PI / 2); g.translate(2.7, AL / 2, 0); });
    // pared del fondo con el hueco de la puerta
    { const s = new T3.Shape(); s.moveTo(-2.8, -.1); s.lineTo(2.8, -.1); s.lineTo(2.8, 5.0); s.lineTo(-2.8, 5.0); s.closePath(); const h = new T3.Path(); h.moveTo(-1.38, SI - .05); h.lineTo(1.38, SI - .05); h.lineTo(1.38, SI + 2.8); h.lineTo(-1.38, SI + 2.8); h.closePath(); s.holes.push(h); const g = new T3.ExtrudeGeometry(s, { depth: .5, bevelEnabled: false }), p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / 4.2, p.getY(i) / AL * .999); g.translate(0, 0, -3.5); const m = MP.clone(); m.map = pared.clone(); m.map.wrapT = T3.ClampToEdgeWrapping; m.map.needsUpdate = true; m.bumpMap = null; malla(g, m, 'bunker', B); }
    // techo de chapa ondulada, en arco, con brillo
    { const R = 2.7, nz = 300, na = 30, P = [], I = [], UVs = []; for (let i = 0; i <= nz; i++) { const z = -3.3 + 6.6 * i / nz, o = .034 * Math.cos(z * 2 * PI / .17); for (let j = 0; j <= na; j++) { const a = PI * j / na; P.push((R + o) * Math.cos(a), AL + (R * .78 + o) * Math.sin(a), z); UVs.push(z * .5, j / na * 3); } } for (let i = 0; i < nz; i++) for (let j = 0; j < na; j++) { const a = i * (na + 1) + j, b = a + 1, c = a + na + 1, d = c + 1; I.push(a, c, b, b, c, d); } const g = new T3.BufferGeometry(); g.setAttribute('position', new T3.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new T3.Float32BufferAttribute(UVs, 2)); g.setIndex(I); g.computeVertexNormals();
      const ch = tex(1024, 1024, (g, w, h) => { g.fillStyle = '#aebcc4'; g.fillRect(0, 0, w, h); for (let i = 0; i < 40; i++) { const x = rz() * w, y = rz() * h, r = 40 + rz() * 150, q = g.createRadialGradient(x, y, 0, x, y, r), c = rz() < .45 ? '190,96,44' : '96,120,136'; q.addColorStop(0, `rgba(${c},.5)`); q.addColorStop(1, `rgba(${c},0)`); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); } }, 1); malla(g, ph({ map: ch, metalness: .55, roughness: .34, envMapIntensity: 1.2, side: T3.DoubleSide }), 'bunker', B); }
    Object.assign(MAT, { bkV: { color: '#c8412f' }, bkN: { color: '#22202c' }, bkA: { color: '#ffc21f' }, bkM: { map: Y.tabla6('#b98346', '#70461e', '#d6a566', 5, false, 1.4, { cortes: 0, v: 7 }) }, bkC: { color: '#c67c34' }, bkS: { color: '#cdb27c' }, bkT: { color: '#b9a079' }, bkF: { color: '#8a5c38' }, bkG: { color: '#a87448' } });
    const o = OBJ('bunker', 0);
    // arcos de madera que aguantan el techo y puntales
    for (const z of [-2.55, -.75, 1.0]) { const n = 11; for (let i = 0; i < n; i++) { const a = PI * i / n, b = PI * (i + 1) / n, p = [2.60 * Math.cos(a), AL + 2.0 * Math.sin(a), z], q = [2.60 * Math.cos(b), AL + 2.0 * Math.sin(b), z]; o.cyl(p, q, .065, 'bkM', .065, 8); } for (const s of [-1, 1]) o.box([s * 2.58, AL / 2, z], [.16, AL, .18], 'bkM', undefined, .02); }
    // tubo de cobre con su llave roja
    o.cyl([-2.35, 3.05, -3], [-2.35, 3.05, 3], .085, 'bkC', .085, 20); for (const z of [-2.2, -.2, 1.5]) o.cyl([-2.35, 3.05, z - .06], [-2.35, 3.05, z + .06], .125, 'bkC', .125, 20); o.cyl([-2.35, 3.05, -1.6], [-2.12, 2.85, -1.6], .035, 'bkC'); o.tor([-2.08, 2.81, -1.6], .15, .024, 'bkV', [0, PI / 2, .7]);
    // marco de la puerta, a rayas
    for (const s of [-1, 1]) { o.box([s * 1.42, SI + 1.40, -2.98], [.20, 2.84, .16], 'bkN', undefined, .02); for (let y = .14; y < 2.75; y += .44) o.box([s * 1.42, SI + y + .1, -2.975], [.208, .20, .168], 'bkA', undefined, .02); } o.box([0, SI + 2.86, -2.98], [3.02, .18, .16], 'bkN', undefined, .02); for (let x = -1.2; x < 1.3; x += .44) o.box([x, SI + 2.86, -2.975], [.20, .188, .168], 'bkA', undefined, .02);
    // rellano y escalones
    MAT.bkE = { color: '#8f8a7c' }; for (let i = 0; i < 3; i++) o.box([0, (SI - i * .4) / 2, -2.62 + i * .34], [3.3, SI - i * .4, .76 - i * .02], 'bkE', undefined, .03);
    o.fin(null, B);
    // las dos hojas, empujadas hacia dentro por la tierra
    G.hoja.forEach((h, i) => { const s = i ? 1 : -1, q = h.clone(); q.name = 'bunker'; q.traverse(x => { x.name = 'bunker'; }); q.position.set(s * 1.33, SI + .02, -3.06); q.rotation.set(s * -.01, s * -.17, s * .035); B.add(q); });
    // la tierra que entra: por debajo, por la rendija del medio y por arriba
    const ruido = (x, z) => .5 + .22 * Math.sin(x * 2.7 + z * 1.9) + .16 * Math.sin(x * 6.1 - z * 4.3 + 1) + .10 * Math.sin(x * 12.3 + z * 9.1), TI = std({ map: txt('tierra', 1), normalMap: txt('tierra_n', 1), color: '#d09a6c', roughness: .95 });
    const monte = (cx, cz, rx, rz_, h, f = () => 1) => { const nx = 50, nz = 26, P = [], UVs = [], I = []; for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) { const u = i / nx * 2 - 1, v = j / nz * 2 - 1, k = Math.pow(Math.max(0, 1 - u * u - v * v), .75), x = cx + u * rx, z = cz + v * rz_; P.push(x, SI + h * k * (.65 + .7 * ruido(x, z)) * f(x) - .02, z); UVs.push(x * .6, z * .6); } for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i; I.push(a, a + nx + 1, a + 1, a + 1, a + nx + 1, a + nx + 2); } const g = new T3.BufferGeometry(); g.setAttribute('position', new T3.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new T3.Float32BufferAttribute(UVs, 2)); g.setIndex(I); g.computeVertexNormals(); malla(g, TI, 'bunker', B); };
    monte(0, -3.05, 2.1, 1.25, 1.15, x => 1 + .7 * Math.exp(-(((x - .05) / .28) ** 2))); { const g = new T3.PlaneGeometry(2.8, 2.9, 1, 1); g.translate(0, SI + 1.4, -3.3); malla(g, TI, 'bunker', B, 0); }
    { const q = OBJ('bunker', 0); for (let i = 0; i < 70; i++) { const x = ra(-1.9, 1.9), z = ra(-2.7, -1.5), a = Math.max(0, 1 - (x / 2.1) ** 2 - ((z + 3.05) / 1.25) ** 2), r = ra(.03, .12); if (a <= 0) continue; q.rock([x, SI + 1.15 * Math.pow(a, .75) * (.65 + .7 * ruido(x, z)) * (1 + .7 * Math.exp(-(((x - .05) / .28) ** 2))) + r * .3, z], [r, r * .8, r], i % 2 ? 'bkF' : 'bkG', [rz(), rz() * 3, 0]); } for (let i = 0; i < 26; i++) { const r = ra(.03, .09); q.rock([ra(-1.0, 1.0), SI + ra(2.62, 2.74), -2.95], [r, r * .8, r], i % 2 ? 'bkF' : 'bkG', [rz(), rz() * 3, 0]); }
      // sacos a los lados: los de atrás se suben encima
      for (const s of [-1, 1]) for (let f = 0; f < 3; f++) for (let i = 0; i < 4; i++) q.ell([s * (2.35 - .05 * f), .12 + f * .225, -2.3 + i * .62 + (f % 2) * .28], [.20, .135, .34], (i + f) % 2 ? 'bkS' : 'bkT', [0, ra(-.1, .1), 0]); q.fin(null, B); }
    // suelo de tablas
    { const t = Y.tabla6('#a9743c', '#5f3a1a', '#c9945a', 7, true, 1, { v: 8 }); const g = new T3.PlaneGeometry(5.6, 6.6); g.rotateX(-PI / 2); malla(g, std({ map: t, roughness: .6 }), 'bunker', B, 0); }
    // dos faroles colgados del arco
    G.colgB = [[-1.5, 2.95, -.75], [1.62, 2.85, -.75]]; for (const [x, y, z] of G.colgB) { const f = G.farol(); f.position.set(x, y, z); f.scale.setScalar(1.15); B.add(f); malla(new T3.CylinderGeometry(.008, .008, 1.1, 6).translate(x, y + 1.05, z), ph({ color: '#22202c' }), 'bunker', B, 0); }
  }
  // ================= CARRO DE LOS FAROLES =================  centro en el suelo, 1,7 m de ancho (x), ruedas de radios, varas hacia +x; barra de arriba con faroles colgados
  const C = new T3.Group(); C.name = 'carro'; scene.add(C); G.carro = C;
  {
    Object.assign(MAT, { caT: { color: '#1f9aa0' }, caY: { color: '#ffc233' }, caR: { color: '#d83a2a' }, caH: { color: '#2c2a38' }, caM: { map: Y.tabla6('#c98f4c', '#7a4c20', '#e6b377', 4, false, 1.6, { cortes: 0, v: 7 }) } });
    const o = OBJ('carro', 0); o.box([0, .74, 0], [1.70, .07, .86], 'caM', undefined, .015);
    for (const s of [-1, 1]) { for (let i = 0; i < 2; i++) { o.box([0, .84 + i * .15, s * .43], [1.72, .135, .035], 'caT', undefined, .012); o.box([s * .85, .84 + i * .15, 0], [.035, .135, .84], 'caT', undefined, .012); } o.box([0, 1.015, s * .43], [1.78, .035, .06], 'caY', undefined, .012); o.box([s * .87, 1.015, 0], [.06, .035, .90], 'caY', undefined, .012); for (const x of [-.84, 0, .84]) o.box([x, .88, s * .455], [.06, .32, .03], 'caM', undefined, .01);
      // ruedas
      const x = -.12, z = s * .56, R = .50; o.tor([x, R, z], R - .03, .034, 'caH', [0, 0, 0]); o.tor([x, R, z], R - .085, .034, 'caY', [0, 0, 0]); for (let i = 0; i < 10; i++) { const a = i * PI / 5; o.cyl([x, R, z], [x + Math.cos(a) * (R - .08), R + Math.sin(a) * (R - .08), z], .020, 'caR', .016, 8); } o.cyl([x, R, z - .07], [x, R, z + .07], .085, 'caY', .085, 20); o.cyl([x, R, z + s * .07], [x, R, z + s * .10], .045, 'caH', .03, 16);
      // varas y postes
      o.cyl([.75, .72, s * .30], [1.75, .86, s * .30], .030, 'caM', .026, 10); o.cyl([1.55, .83, s * .30], [1.80, .868, s * .30], .038, 'caR', .038, 12); o.cyl([s * .80, .75, 0], [s * .80, 2.12, 0], .032, 'caM', .028, 10); }
    o.cyl([-.12, .50, -.56], [-.12, .50, .56], .035, 'caH'); o.cyl([-.98, 2.12, 0], [.98, 2.12, 0], .034, 'caM', .034, 10); for (const s of [-1, 1]) o.ell([s * .99, 2.12, 0], [.055, .055, .055], 'caR'); o.cyl([.75, 0, .2], [.72, .72, .2], .03, 'caM'); o.fin(null, C);
    const pon = (x, y, z, s, r = 0, e = 0) => { const f = G.farol(); f.position.set(x, y, z); f.rotation.set(0, r, e); f.scale.setScalar(s); C.add(f); f.traverse(q => { if (q.isSprite) q.material.opacity = .42; }); };
    for (let i = 0; i < 6; i++) for (let j = 0; j < 3; j++) pon(-.68 + i * .272 + .03 * (j % 2), .78 + .03 * ((i * 2 + j) % 3), -.26 + j * .26, .95, i + j, .05 * ((i + j) % 3 - 1)); for (let i = 0; i < 4; i++) pon(-.62 + i * .41, 1.62, 0, 1.0, i, 0);
  }
  // ================= PALMERAS SUELTAS Y COCOS =================
  const PB = [], CO = []; const coco = (() => { const g = new T3.SphereGeometry(.15, 20, 16); g.scale(1, 1.15, 1); return g; })();
  const palB = L => { PB.forEach(q => q.visible = false); (L || []).forEach(([x, z, f, ry = 0, s = 1, inc = 0], i) => { const k = i + '_' + f; let q = PB.find(a => a.userData.k === k); if (!q) { q = new T3.Group(); q.userData.k = k; q.name = 'palB'; const F = G.FOR[f]; for (const [g, m] of [[F.t, G.MH.MT], [F.ce, G.MH.ML], [F.coc, G.MH.MC]]) { const w = new T3.InstancedMesh(g, m, 1); w.setMatrixAt(0, new T3.Matrix4()); w.setColorAt(0, new T3.Color(1, 1, 1)); w.castShadow = w.receiveShadow = true; w.frustumCulled = false; w.name = 'palB'; q.add(w); } scene.add(q); PB.push(q); } q.visible = true; q.position.set(x, 0, z); q.rotation.set(0, ry, inc); q.scale.setScalar(s); }); };
  const cocos = L => { CO.forEach(q => q.visible = false); (L || []).forEach(([x, y, z, s = 1], i) => { if (!CO[i]) { CO[i] = malla(coco, G.MH.MC, 'cocoB', scene); } CO[i].visible = true; CO[i].position.set(x, y, z); CO[i].scale.setScalar(s); CO[i].rotation.set(i, i * 2, 0); }); };
  const est = G.estado, lu = G.luces; G.estado = (s, x) => { est(s, x); B.visible = !!s.bunker; C.visible = !!s.carro; if (s.carro) { C.position.set(...s.carro.p); C.rotation.y = s.carro.ry || 0; C.updateMatrixWorld(true); } palB(s.palB); cocos(s.cocos); };
  G.luces = s => { const L = lu(s); if (s.carro) for (const [q, i] of [[[-.4, 1.35, .15], 14], [[.5, 1.35, .15], 12]]) L.push({ p: V(...q).applyMatrix4(C.matrixWorld).toArray(), c: '#ffb04e', i: i * (s.carro.luz ?? 1), d: 9 }); if (s.bunker) for (const [x, y, z] of G.colgB) L.push({ p: [x, y + .1, z + .2], c: '#ffb04e', i: 9 * (s.lampB ?? 1), d: 8 }); return L; };
} };
// ================= 2D =================
if (window.PJNEXT && window.OBJ92 && window.HINCHAS110) {
  // ojeras: dos medias lunas moradas debajo de cada ojo (no duermen)
  for (const w of window.HINCHAS110) { const a = window.PJNEXT[w]; window.PJNEXT[w] = x => (a ? a(x) : '') + (window.OJERAS111 === 0 ? '' : [-1, 1].map(s => { const c = x.sp(s * 100), y = x.oy + 92; return `<path d="M${c - 66},${y - 4} Q${c},${y + 46} ${c + 66},${y - 4} Q${c},${y + 20} ${c - 66},${y - 4}Z" fill="#b6a5d6" stroke="#8a76b4" stroke-width="9" stroke-linejoin="round"/>`; }).join('')); }
  const f0 = window.OBJ92.farol111; window.OBJ92.farolL111 = (o = {}) => `<defs><radialGradient id="hlB"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".62"/><stop offset=".35" stop-color="#ffb640" stop-opacity=".30"/><stop offset="1" stop-color="#ff8a10" stop-opacity="0"/></radialGradient></defs><circle cx="0" cy="226" r="${o.hal ?? 330}" fill="url(#hlB)"/>` + f0(o); window.MANGO110.farolL111 = 90;
}
})();
