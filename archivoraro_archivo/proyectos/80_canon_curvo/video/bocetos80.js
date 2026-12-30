// NO_RIM: la referencia no tiene luz de borde en los personajes (el usuario: «parecen bugs»)
// Bocetos v2 del 80: COPIA plano a plano de la referencia (mismo encuadre, ángulo y puesta en escena) con nuestros personajes.
// window.REF_T = segundos de la grabación de la referencia (a 2×) con los que se compara cada boceto.
Object.assign(TINT, { calle: '1.0 0 0 0 .0  0 .92 0 0 0  0 0 .8 0 0  0 0 0 1 0', calleTensa: '.98 0 0 0 0  0 .9 0 0 0  0 0 .78 0 0  0 0 0 1 0', jardin: TINT.prado });
Object.assign(RIM, { calle: ['#fff0d0', 1, .7, '#a8c0ff', .3], calleTensa: ['#ffe8c8', 1, .6, '#a8c0ff', .3], jardin: RIM.prado });
window.D10 = window.D10 || {}; window.D18 = window.D18 || {}; window.RREST = window.RREST || { side: -1, world: 1, yaw: 35 };   // 04-12: el fusil en reposo nunca apunta al suelo: codo en horizontal
window.WOBBLE = 4; window.FACE_V = window.FACE_V || "A2"; Object.values(RIM).forEach(r => { r[2] = 0; r[4] = 0; }); Object.keys(TINT).forEach(k => { TINT[k] = '1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 1 0'; });
const SXY = { civil2d: [.95, 1], soldado2d: [.82, 1.04], sargento2d: [1.16, 1], soldadoB2d: [.9, .9], soldadoC2d: [1, 1], ametrallador2d: [1.7, 1.0] };
for (const [fn, [sx, sy]] of Object.entries(SXY)) { if (fn === 'ametrallador2d') { SHO[fn] = { armL: 'M150,1330', armR: 'M1040,1330' }; continue; } const f = (x, y) => `M${(595 + (x - 595) * sx).toFixed(1)},${(1066 + (y - 1066) * sy).toFixed(1)}`; SHO[fn] = { armL: f(305, 1250), armR: f(885, 1250) }; }
// plano del espejo: 1) render desde el espejo hacia el nido (con el ametrallador) → imagen; 2) vista del soldado mirando el espejo;
// el reflejo se recorta con la silueta proyectada del cristal y se da la vuelta (es un espejo); el aro de cromo va en la capa delantera.
function mirrorShot(o) {
  const Pm = V3(...(o.pm || [.2, 1.24, -.46])), Cm = V3(...(o.cm || [.07, 1.46, .02])), Nest = V3(5.9, 1.5, -36.2);
  const n = Cm.clone().sub(Pm).normalize().add(Nest.clone().sub(Pm).normalize().multiplyScalar(.6)).normalize();
  cam(Pm, Nest, o.rf || 22); const gg = Pj('ametrallador2d', 6.0, -36.25, o.gface || 'confiado', 'reposo', { legs: null }, {}, .17), gcy = P3b(6.0, 1.15, -35.25).y; gg[1] = `<defs><clipPath id="gc${CUR}"><rect width="1080" height="${gcy.toFixed(0)}"/></clipPath></defs><g clip-path="url(#gc${CUR})">${gg[1]}</g>`; const refl = out([gg]);
  W.render(); const url = document.getElementById('gl').toDataURL('image/jpeg', .92);
  cam(Cm, o.look ? V3(...o.look) : Pm.clone().add(V3(0, -.03, 0)), o.fov || 40);
  const G = new THREE.Group(); G.position.copy(Pm); G.lookAt(Pm.clone().add(n)); const C = P3D.TOON, R = .07;
  const ring = P3D.inkMesh(new THREE.TorusGeometry(R, .011, 18, 64), C.chrome); G.add(ring);
  const lip = P3D.inkMesh(new THREE.TorusGeometry(R - .009, .004, 10, 64), C.steel, false); lip.position.z = .004; G.add(lip);
  const cup = P3D.inkMesh(new THREE.SphereGeometry(R + .006, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2), C.steelD); cup.rotation.x = -Math.PI / 2; cup.scale.z = .35; cup.position.z = -.006;
  const st = P3D.inkMesh(new THREE.CylinderGeometry(.007, .007, .09, 10), C.steel); st.position.set(0, -R - .045, -.01); G.add(st);
  const bl = P3D.inkMesh(new THREE.SphereGeometry(.014, 14, 10), C.chrome); bl.position.set(0, -R - .012, -.01); G.add(bl);
  P3D.front(G); G.updateMatrixWorld(true);
  const tipW = G.localToWorld(V3(0, -R - .09, -.01)), bc = new THREE.CatmullRomCurve3([V3(-.3, tipW.y - .05, -.05), V3(-.02, tipW.y - .04, -.2), V3(tipW.x - .06, tipW.y - .02, tipW.z + .08), V3(tipW.x, tipW.y, tipW.z)]);
  P3D.front(P3D.inkMesh(new THREE.TubeGeometry(bc, 60, .0135, 14, false), C.blued));
  const pts = [...Array(64)].map((_, k) => { const a = k / 64 * Math.PI * 2, q = G.localToWorld(V3(Math.cos(a) * (R - .006), Math.sin(a) * (R - .006), .002)), s = P3b(q.x, q.y, q.z); return [s.x, s.y]; });
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = (Math.min(...ys) + Math.max(...ys)) / 2, k = (Math.max(...xs) - Math.min(...xs)) / (o.zoom || 760);
  const id = 'mr' + CUR;
  return `<defs><clipPath id="${id}"><polygon points="${pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}"/></clipPath></defs><g clip-path="url(#${id})">
    <g transform="translate(${cx.toFixed(1)},${cy.toFixed(1)}) scale(${(-k).toFixed(4)},${k.toFixed(4)}) translate(-540,-960)"><image href="${url}" x="0" y="0" width="1080" height="1920"/>${refl}</g>
    <path d="M${(cx - 300 * k).toFixed(0)},${(cy + 500 * k).toFixed(0)} L${(cx + 120 * k).toFixed(0)},${(cy - 560 * k).toFixed(0)} L${(cx + 260 * k).toFixed(0)},${(cy - 560 * k).toFixed(0)} L${(cx - 160 * k).toFixed(0)},${(cy + 500 * k).toFixed(0)}Z" fill="#ffffff" opacity=".13"/></g>`;
}
const P3b = (x, y, z) => { const a = W.proj(V3(x, y, z)); return { x: a.x, y: a.y, s: a.ppm / 900, ok: a.ok }; };
const Pj = (fn, x, z, face, act, o = {}, op = {}, y = 0) => pj(fn, V3(x, y, z), face, fn === 'ametrallador2d' ? 1.7 : 1.75, Object.assign({ act: act ? [[0, act]] : null, at: 1, o, life: Object.assign({ seed: x * 7 + z }, (window.LIFEX || {})[fn]) }, op));
// personaje tumbado en el suelo (abatido, como en la referencia): se gira el dibujo alrededor de los pies
const tumbado = (fn, x, z, ang = -82, o = {}) => { const r = pj(fn, V3(x, 0, z), 'platos', 1.75, { o: Object.assign({ hat: null }, o), life: false, at: 1 }); const F = W.proj(V3(x, 0, z)); return [r[0], `<g transform="rotate(${ang},${F.x.toFixed(0)},${F.y.toFixed(0)})">${r[1]}</g>`]; };
const cascoSuelo = (x, z, hole, rot = 0) => { const P = P3b(x, .12, z); return `<g transform="translate(${P.x.toFixed(0)},${P.y.toFixed(0)}) rotate(${rot}) scale(${(P.s * .95).toFixed(3)}) translate(0,560)">${cascoPalo(hole).replace(/<path d="M0,0 L0,-520"[^>]*\/>/g, '')}</g>`; };
const bricks = (P, n, s, seed) => { let o = ''; for (let i = 0; i < n; i++) { const a = -2.4 + hs(i, seed) * 1.6, r = (60 + hs(i, seed + 1) * 260) * s * 4, x = P.x + Math.cos(a) * r, y = P.y + Math.sin(a) * r * .8;
  o += `<rect x="${(x - 22 * s * 4).toFixed(0)}" y="${(y - 11 * s * 4).toFixed(0)}" width="${(44 * s * 4).toFixed(0)}" height="${(22 * s * 4).toFixed(0)}" rx="${(4 * s * 4).toFixed(0)}" fill="${['#b4472e', '#c45636', '#9a3a26'][i % 3]}" stroke="#0e0c10" stroke-width="${(5 * s * 4).toFixed(1)}" transform="rotate(${(hs(i, seed + 2) * 180).toFixed(0)},${x.toFixed(0)},${y.toFixed(0)})"/>`; }
  for (let i = 0; i < 14; i++) { const a = hs(i, seed + 5) * 6.3, r = (20 + hs(i, seed + 6) * 120) * s * 4; o += `<circle cx="${(P.x + Math.cos(a) * r).toFixed(0)}" cy="${(P.y + Math.sin(a) * r).toFixed(0)}" r="${((10 + hs(i, seed + 7) * 26) * s * 4).toFixed(0)}" fill="#d8c0a0" opacity=".55"/>`; } return o; };
// agujero de bala que atraviesa el muro: luz del otro lado y bordes rotos
// marca de bala como la referencia (04-12, «la tuya es muy rara»): halo de hollín y polvo gris, desconchón irregular color ladrillo claro,
// cráter más oscuro, agujero negro pequeño y grietas finas. Sin contorno grueso ni «cielo» dentro.
const hole = (P, s, r = 40) => { const R = r * s * 4, sd = Math.abs(P.x * 7 + P.y * 3) % 97, jag = (k, a0, a1, n = 14) => { let d = ''; for (let j = 0; j < n; j++) { const a = j / n * 6.283, rr = R * (a0 + hs(j, sd + k) * a1); d += (j ? 'L' : 'M') + (P.x + Math.cos(a) * rr).toFixed(1) + ',' + (P.y + Math.sin(a) * rr * .9).toFixed(1); } return d + 'Z'; };
  const id = 'bh' + Math.round(sd * 10) + Math.round(P.x); let cr = ''; for (let j = 0; j < 4; j++) { const a = hs(j, sd + 9) * 6.283, l = R * (1.6 + hs(j, sd + 10) * 1.4), mx = P.x + Math.cos(a + .3) * l * .5, my = P.y + Math.sin(a + .3) * l * .5;
    cr += `<path d="M${(P.x + Math.cos(a) * R * .9).toFixed(1)},${(P.y + Math.sin(a) * R * .9).toFixed(1)} Q${mx.toFixed(1)},${my.toFixed(1)} ${(P.x + Math.cos(a) * l).toFixed(1)},${(P.y + Math.sin(a) * l).toFixed(1)}" stroke="#2a1810" stroke-width="${(1.6 * s * 4).toFixed(1)}" fill="none" opacity=".7" stroke-linecap="round"/>`; }
  return `<defs><radialGradient id="${id}"><stop offset="0" stop-color="#3a3430" stop-opacity=".55"/><stop offset=".55" stop-color="#5a5048" stop-opacity=".25"/><stop offset="1" stop-color="#6a6058" stop-opacity="0"/></radialGradient></defs>`
    + `<ellipse cx="${P.x.toFixed(0)}" cy="${(P.y + R * .3).toFixed(0)}" rx="${(R * 3.2).toFixed(0)}" ry="${(R * 2.6).toFixed(0)}" fill="url(#${id})"/>`
    + `<path d="${jag(1, 1.25, .55)}" fill="#d9ae86"/><path d="${jag(1, 1.25, .55)}" fill="none" stroke="#5a3422" stroke-width="${(1.5 * s * 4).toFixed(1)}" opacity=".6"/>`
    + `<path d="${jag(2, .7, .3, 11)}" fill="#9a5a3a"/><path d="${jag(3, .38, .18, 9)}" fill="#1a1210"/>` + cr
    + `<path d="${jag(4, .95, .2, 10)}" fill="none" stroke="#f0d2b0" stroke-width="${(1.4 * s * 4).toFixed(1)}" opacity=".55" stroke-dasharray="${(R * .5).toFixed(1)} ${(R * .4).toFixed(1)}"/>`; };
// chispas cortas y finas + nube de polvo del impacto
const sparks = (P, s, n = 14, seed = 1) => [...Array(n)].map((_, i) => { const a = hs(i, seed) * 6.3, r0 = (20 + hs(i, seed + 2) * 30) * s * 4, r = r0 + (40 + hs(i, seed + 1) * 90) * s * 4; return `<path d="M${(P.x + Math.cos(a) * r0).toFixed(0)},${(P.y + Math.sin(a) * r0).toFixed(0)} L${(P.x + Math.cos(a) * r).toFixed(0)},${(P.y + Math.sin(a) * r).toFixed(0)}" stroke="${i % 3 ? '#ffe07a' : '#fff8d8'}" stroke-width="${((2 + hs(i, seed + 3) * 2.5) * s * 4).toFixed(1)}" stroke-linecap="round"/>`; }).join('')
  + [0, 1, 2, 3, 4, 5].map(i => { const a = hs(i, seed + 7) * 6.3, d = (30 + hs(i, seed + 8) * 50) * s * 4, rr = (26 + hs(i, seed + 9) * 22) * s * 4; return `<circle cx="${(P.x + Math.cos(a) * d).toFixed(0)}" cy="${(P.y + Math.sin(a) * d * .7 - 10 * s * 4).toFixed(0)}" r="${rr.toFixed(0)}" fill="#c8b8a4" opacity=".5"/>`; }).join('');
const RIFLE = (k, R = {}, mirror = 0) => ({ R: Object.assign({ d: [330, 140], prop: (mirror ? 'rifleE' : 'rifle') + k, ps: .95, out: 'down', front: 1 }, R), L: { d: [190, 170], out: 'down', front: 1 } });
const paper = (inner) => `<rect width="1080" height="1920" fill="#f2ecdc"/>${[...Array(20)].map((_, i) => `<path d="M${i * 60},0 L${i * 60},1920" stroke="#d8d0bc" stroke-width="2"/>`).join('')}${[...Array(34)].map((_, i) => `<path d="M0,${i * 60} L1080,${i * 60}" stroke="#d8d0bc" stroke-width="2"/>`).join('')}${inner}`;
window.REF_T = [0.0, 1.3, 2.0, 3.0, 4.7, 6.3, 7.3, 9.7, 13.3, 14.0, 14.7, 16.0, 17.7, 19.3, 20.7, 21.0, 22.7, 24.0, 25.7, 27.0, 28.3];
const PAPER = P3D.paperSet(); PAPER.position.set(2000, 0, 0); W.scene.add(PAPER);
window.propTest = (v = 0) => { CUR = 'pt'; P3D.clearFront(); clearScene(); setup(1, 'garden', 'papel'); W.site('none');
  if (v >= 3) { const r = P3D.rifle({ bend: v === 3 ? 0 : 1, mirror: v !== 3 }); r.position.set(2000, .6, 0); inScene(r);
    if (v === 3) { const r2 = P3D.rifle({ bend: 1, mirror: 1 }); r2.position.set(2000, .25, 0); inScene(r2); cam(V3(1999.88, .45, 2.75), V3(1999.88, .42, 0), 40); }
    if (v === 4) cam(V3(2000.62, .95, .42), V3(2000.38, .5, 0), 40);            // como rifle_zoom 1: desde arriba y detrás, espejo cerca
    if (v === 5) { r.rotation.x = -Math.PI / 2; r.getObjectByName('mirror').rotation.x = Math.PI / 2; cam(V3(2000.38, .5, 1.0), V3(2000.45, .63, .22), 40); }   // como 24.4: boca hacia cámara, espejo al lado
    if (v === 6) cam(V3(2000.2, .63, .5), V3(2000.0, .62, 0), 40);              // detalle del cajón y la correa
    document.getElementById('fx').innerHTML = ''; W.render(); P3D.renderFront(); return; }
  if (v === 0) { cam(V3(2000.15, .62, 3.3), V3(2000.15, .6, 0), 40);
    const r0 = P3D.rifle({ bend: 0 }); r0.position.set(2000.05, 1.0, 0); inScene(r0);
    const r2 = P3D.rifle({ bend: 1, mirror: 1 }); r2.position.set(2000.05, .45, 0); r2.rotation.y = -.3; inScene(r2); }
  else { cam(V3(2000.0, .62, 1.35), V3(2000.0, .5, 0), 40);
    const h = P3D.helmet(P3D.MAT.olive, 2); h.position.set(1999.82, .62, 0); h.rotation.set(.2, .5, 0); inScene(h); const h2 = P3D.helmet(P3D.MAT.olive, 1); h2.position.set(2000.18, .62, 0); h2.rotation.set(.5, -.4, .1); inScene(h2);
    const he = P3D.helmet(P3D.MAT.grey, 0, true); he.position.set(2000.0, .3, 0); he.rotation.x = .2; inScene(he); }
  document.getElementById('fx').innerHTML = ''; W.render(); P3D.renderFront(); };
const SHOTS = [
  // 1 · 0.0 · cuerpo entero: el cañón ya doblado apuntando al suelo; archivador y cajas a la izquierda, muro detrás
  () => { setup(1, 'street', 'calle'); cam(V3(-3.7, 1.2, 6.4), V3(-4.95, 1.0, 1.4), 36);
    const L = [Pj('soldado2d', -4.85, 1.5, 'concentrado', { L: { d: [120, 330], out: 'down', front: 1 }, R: { d: [-60, 360], out: 'down', front: 1 } })]; holdRifle({ bend: 1, flip: true, sc: .74, ang: 4 }); return out(L); },
  // 2 · 1.3 · el sargento le agarra del cuello: los dos de cuerpo casi entero
  () => { setup(1, 'street', 'calle'); cam(V3(-4.45, 1.25, 6.2), V3(-4.95, 1.1, 1.3), 36);
    const L = [Pj('soldado2d', -5.4, 1.45, 'sudor', { L: { d: [120, 330], out: 'down', front: 1 }, R: { d: [-60, 360], out: 'down', front: 1 } })]; holdRifle({ bend: 1, flip: true, sc: .74, ang: 4 }); L.push(Pj('sargento2d', -4.55, 1.6, 'enfadado', { L: { d: [-430, -160], hand: 'open', out: 'up', front: 1 }, R: { d: [300, -260], hand: 'fist', out: 'up' } }, { rage: 1, talk: .9 })); return out(L); },
  // 3 · 2.0 · inserto: la ametralladora revienta el muro junto a la esquina; la plaza a la derecha
  () => { setup(2, 'street', 'calle'); cam(V3(1.1, 1.8, -3.4), V3(-1.3, 1.95, -.1), 34); brickBurst(-.9, 2.1, -.32, 16, 11, -1); const C = P3b(-.9, 2.1, -.32);
    return out([], sparks(C, C.s, 12, 4) + hole(C, C.s, 22)); },
  // 4 · 3.0 · más abierto: la escuadra pegada al muro, cajas «FUSILES», la sartén y la pala colgadas
  () => { setup(3, 'street', 'calle'); cam(V3(-3.6, 1.4, 8.0), V3(-4.85, 1.3, .6), 38);
    const L = [Pj('soldado2d', -5.7, 1.35, 'dientes', { L: { d: [120, 330], out: 'down', front: 1 }, R: { d: [-60, 360], out: 'down', front: 1 } })]; holdRifle({ bend: 1, flip: true, sc: .74, ang: 4 });
    L.push(Pj('soldadoB2d', -6.35, 1.0, 'sorpresa', 'reposo'), Pj('soldadoC2d', -3.4, .95, 'preocupado', 'cruzado'), Pj('soldadoB2d', -2.85, .8, 'sudor', 'reposo'), Pj('sargento2d', -4.45, 1.65, 'enfadado', { R: { d: [500, -560], hand: 'point', front: 1, out: 'down' }, L: { d: [120, -380], hand: 'open', out: 'out' } }, { rage: 1, talk: 1 }, { body: { lean: 5 } })); return out(L); },
  // 5 · 4.7 · primer plano: le engancha el espejito al cañón (la cabeza arriba a la derecha, el espejo abajo a la izquierda)
  () => { setup(4, 'street', 'calle'); cam(V3(-4.6, 1.5, 3.45), V3(-4.68, 1.22, 1.4), 34);
    const L = [Pj('soldado2d', -4.6, 1.45, 'sonrisa', { L: { d: [-150, 160], out: 'down', front: 1 }, R: { d: [-40, 210], out: 'down', front: 1 } }, { look: [-24, 26] })]; (() => { const r = P3D.rifle({ bend: 1, mirror: 1 }); r.position.set(-4.48, 1.1, 1.8); r.rotation.y = Math.PI - .5; r.rotation.z = .04; const mi = r.getObjectByName('mirror'); mi.rotation.x = -.9; P3D.front(r); r.updateMatrixWorld(true); const hd = mi.userData.head; hd.lookAt(W.camera.position.clone().add(V3(.25, .1, 0))); })(); return out(L); },
  // 6 · 6.3 · plano alto: los que asomaron por la esquina caen en la plaza; cascos por el suelo
  () => { setup(5, 'street', 'calleTensa'); cam(V3(1.25, 4.2, 3.4), V3(.3, 0, -3.2), 44);
    groundHelmet(1.4, -.5, 1, .4); groundHelmet(2.6, -3.4, 2, 1.2); groundHelmet(1.1, -4.6, 0, 2.2, -.4);
    return out([Pj('soldadoC2d', .8, -.7, 'platos', { L: { d: [-200, -380], hand: 'open' }, R: { d: [200, -380], hand: 'open' } }), tumbado('soldadoB2d', 2.0, -2.2, -80), tumbado('soldado2d', .6, -3.4, 85)], sparks(P3b(.9, 1.6, -.6), .45, 10, 7)); },
  // 7 · 7.3 · la cara del muro que da a la plaza: rayas de la cuenta y monigote; cascos agujereados en los adoquines
  () => { setup(5, 'street', 'calleTensa'); cam(V3(1.7, 1.75, -3.5), V3(-1.0, 1.0, -.5), 40); const T0 = P3b(-1.9, 2.35, -.33), s = T0.s;
    const marks = [...Array(9)].map((_, i) => `<path d="M${(T0.x - i * 24 * s * 4 - (i === 4 ? 0 : 0)).toFixed(0)},${T0.y.toFixed(0)} l${(i === 4 ? -140 * s * 4 : 0).toFixed(0)},${(100 * s * 4).toFixed(0)}" stroke="#f4ecd8" stroke-width="${(8 * s * 4).toFixed(1)}" stroke-linecap="round"/>`).join('');
    const stick = P3b(-3.1, 2.45, -.33); const ss = stick.s * 4;
    const fig = `<g stroke="#f4ecd8" stroke-width="${(7 * ss).toFixed(1)}" fill="none" stroke-linecap="round"><circle cx="${stick.x.toFixed(0)}" cy="${stick.y.toFixed(0)}" r="${(14 * ss).toFixed(0)}"/><path d="M${stick.x.toFixed(0)},${(stick.y + 14 * ss).toFixed(0)} l0,${(50 * ss).toFixed(0)} m-${(24 * ss).toFixed(0)},-${(30 * ss).toFixed(0)} l${(48 * ss).toFixed(0)},0 m-${(24 * ss).toFixed(0)},${(30 * ss).toFixed(0)} l-${(20 * ss).toFixed(0)},${(40 * ss).toFixed(0)} m${(20 * ss).toFixed(0)},-${(40 * ss).toFixed(0)} l${(20 * ss).toFixed(0)},${(40 * ss).toFixed(0)}"/></g>`;
    [[-.6, -1.0, .3], [.2, -1.4, 1.5], [-1.2, -1.6, 2.6], [.6, -.8, 4], [-.3, -2.0, 5], [.9, -1.9, 3.3]].forEach(([x, z, r], i) => groundHelmet(x, z, 1 + i % 2, r));
    return out([tumbado('soldadoC2d', -.2, -2.6, 80)], marks + fig); },
  // 8 · 9.7 · la ametralladora se come el muro: agujeros con luz, ladrillos volando, la escuadra a lo largo del muro
  () => { setup(6, 'street', 'calleTensa'); cam(V3(.6, 1.7, 6.8), V3(-4.4, 1.5, .2), 40); const s = P3b(-3, 1, .4).s; brickBurst(-2.2, 2.5, .32, 12, 21, 1); brickBurst(-3.9, 2.9, .32, 8, 23, 1);
    const L = [Pj('soldadoB2d', -2.2, .75, 'platos', { L: { d: [150, -380], hand: 'open' }, R: { d: [150, -380], hand: 'open' } }), Pj('sargento2d', -3.3, .8, 'sudor', 'cruzado'), Pj('soldado2d', -4.5, .75, 'concentrado', { L: { d: [120, 330], out: 'down', front: 1 }, R: { d: [-60, 360], out: 'down', front: 1 } })]; holdRifle({ bend: 1, flip: true, sc: .74, ang: 4 });
    L.push(Pj('soldadoC2d', -5.6, .8, 'preocupado', 'tapaBoca'), tumbado('soldadoB2d', -1.2, 2.0, -84));
    return out(L, [[-1.8, 2.6], [-2.7, 2.2], [-3.9, 2.9], [-2.4, 3.3]].map(([x, y], i) => hole(P3b(x, y, .32), s, 26 - i * 3)).join('')); },
  // 9 · 13.3 · el ametrallador sentado en su sillón tras los sacos, con su café; la ametralladora humeando a un lado
  () => { setup(7, 'street', 'nido'); cam(V3(5.75, 2.6, -32.0), V3(5.55, 1.15, -36.4), 42);
    const am = new THREE.Group(), bx = P3D.mesh(new THREE.BoxGeometry(.24, .2, .15), P3D.MAT.olive); am.add(bx); const lid = P3D.mesh(new THREE.BoxGeometry(.25, .03, .16), P3D.MAT.oliveD); lid.position.y = .11; am.add(lid); am.position.set(5.55, 1.27, -35.05); inScene(am);
    const MGp = window.MG3; MGp.updateMatrixWorld(true); const muz = MGp.localToWorld(V3(.72, .055, 0)), side = MGp.localToWorld(V3(.1, -.18, -.18));
    const belt = new THREE.CatmullRomCurve3([side, V3((side.x + 5.5) / 2, side.y - .1, (side.z - 35.05) / 2), V3(5.5, 1.42, -35.05)]); for (let i = 0; i <= 16; i++) { const c = P3D.mesh(new THREE.CylinderGeometry(.012, .012, .06, 8), P3D.MAT.brass, false); c.position.copy(belt.getPoint(i / 16)); c.rotation.set(Math.PI / 2, 0, i * .2); inScene(c); }
    for (let i = 0; i < 4; i++) { const c = P3D.mesh(new THREE.CylinderGeometry(.01, .01, .045, 8), P3D.MAT.brass, false); c.position.set(5.3 + i * .4, .03, -34.2 + (i % 2) * .5); c.rotation.set(Math.PI / 2, i, 0); inScene(c); }
    const g = Pj('ametrallador2d', 6.0, -36.25, 'confiado', { L: { d: [-120, -300], prop: 'mug', ps: 1.0, front: 1, out: 'out' }, R: { d: [380, -40], hand: 'fist', prop: 'baton', ps: 1.6, front: 1 } }, { legs: null }, {}, .17);
    const cy = P3b(6.0, 1.15, -35.25).y; g[1] = `<defs><clipPath id="cb9b"><rect width="1080" height="${cy.toFixed(0)}"/></clipPath></defs><g clip-path="url(#cb9b)">${g[1]}</g>`;
    const M0 = P3b(muz.x, muz.y, muz.z), S0 = P3b(6.0, 1.16, -35.9), mugP = window.__PJ2[window.__PJ2.length - 1].hands[0] || [430, 900];
    const wisps = [0, 1, 2].map(i => `<path d="M${(M0.x + i * 10).toFixed(0)},${(M0.y - 10).toFixed(0)} c-40,-50 40,-90 0,-150 c-34,-40 30,-80 4,-130" stroke="#f0eee8" stroke-width="${16 - i * 4}" fill="none" stroke-linecap="round" opacity="${.85 - i * .2}"/>`).join('');
    const steam = [0, 1].map(i => `<path d="M${(mugP[0] - 10 + i * 18).toFixed(0)},${(mugP[1] - 70).toFixed(0)} c-18,-26 18,-46 0,-80" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>`).join('');
    return `<ellipse cx="${S0.x.toFixed(0)}" cy="${(S0.y + 20).toFixed(0)}" rx="${(260 * S0.s * 4).toFixed(0)}" ry="${(40 * S0.s * 4).toFixed(0)}" fill="#2a1a10" opacity=".28"/>` + out([g], wisps + steam); },
  // 10 · 14.0 · por encima del hombro del ametrallador: la ametralladora apunta a la esquina del muro, al fondo
  // v2 (04-12, «el gordo de la izquierda está superpuesto»): copia de la ref. m_14.2 — cámara DETRÁS del sillón, el ametrallador
  // es una silueta en sombra en el borde izquierdo y el respaldo del sillón (3D) le tapa el cuerpo; la ametralladora en medio, el muro al fondo.
  () => { setup(7, 'street', 'nido'); window.CHR3.visible = false; cam(V3(D10.cx ?? 6.6, D10.cy ?? 2.2, D10.cz ?? -41), V3(D10.tx ?? 4.5, 1.0, -30), 40);
    // primer término (ref. m_14.2): casco y hombro grandes y en sombra, cortados por la izquierda; el RESPALDO del sillón (2D, granate oscuro,
    // con capitoné) le tapa el cuerpo. La ametralladora queda libre en medio y el muro al fondo.
    const x = D10.x ?? 0, y = D10.y ?? 620, k = D10.k ?? .62, bx = D10.bx ?? -60, by = D10.by ?? 800, bw = D10.bw ?? 390;
    const gm = `<g style="filter:brightness(.62) saturate(.85)"><g transform="translate(${x},${y}) scale(${k}) translate(-595,-775)">${ametralladorBack2d({ id: 'amb10' }).replace(/<path d="M430,1010[^>]*>/, '')}</g></g>`;
    const tufts = [0, 1, 2].flatMap(r => [0, 1, 2].map(c => `<circle cx="${bx + 80 + c * (bw - 140) / 2 + (r % 2) * 30}" cy="${by + 150 + r * 190}" r="9" fill="#3a1410"/>`)).join('');
    const chair = `<defs><linearGradient id="ch10" x1="0" x2="1"><stop offset="0" stop-color="#4a1a14"/><stop offset=".7" stop-color="#6e2620"/><stop offset="1" stop-color="#5a1e18"/></linearGradient></defs>`
      + `<path d="M${bx},${by + 60} Q${bx},${by} ${bx + 60},${by} L${bx + bw - 60},${by} Q${bx + bw},${by} ${bx + bw},${by + 60} L${bx + bw + 10},2000 L${bx - 10},2000 Z" fill="url(#ch10)" stroke="#1a1012" stroke-width="14" stroke-linejoin="round"/>`
      + `<path d="M${bx + 30},${by + 26} L${bx + bw - 40},${by + 26}" stroke="#a04a3a" stroke-width="8" stroke-linecap="round" opacity=".6"/>` + tufts;
    return gm + chair; },
  // 11 · 14.7 · punto de vista del ametrallador: la ametralladora en primer plano apuntando al borde del muro
  () => { setup(7, 'street', 'nido'); { const M3 = window.MG3; M3.updateMatrixWorld(true); cam(M3.localToWorld(V3(-.86, .3, .07)), M3.localToWorld(V3(5, -.62, .05)), 36); }
    return ''; },
  // 12 · 16.0 · el sargento (sin casco) asoma su casco en un palo por la esquina; la plaza a la derecha
  () => { setup(8, 'street', 'calleTensa'); cam(V3(2.3, 1.5, 6.8), V3(-.5, 1.6, -1.5), 36);
    const L = [Pj('sargento2d', -.55, .9, 'sudor', { R: { d: [260, -300], hand: 'fist', out: 'down', front: 1 }, L: { d: [180, -200], hand: 'fist', out: 'down', front: 1 } }, { hat: null })], e = lastPJ(), A = e.hands[1] || e.hands[0];
    const P = P3D.atScreen(A[0], A[1], e.d - .08), Q = V3(.95, 2.6, .02), st = P3D.stick(P.distanceTo(Q)); st.position.copy(P).add(Q).multiplyScalar(.5); st.quaternion.setFromUnitVectors(V3(0, 1, 0), Q.clone().sub(P).normalize()); P3D.front(st);
    const h = P3D.helmet(P3D.MAT.olive, 0); h.position.copy(Q).add(V3(0, .05, 0)); h.rotation.z = -.3; P3D.front(h); return out(L); },
  // 13 · 17.7 · el casco vuelve con un agujero que lo atraviesa (puesto, humeando)
  () => { setup(8, 'street', 'calleTensa'); cam(V3(-1.6, 1.7, 3.0), V3(-1.3, 1.6, .6), 32);
    return out([Pj('sargento2d', -1.3, .9, 'platos', 'reposo', { hat: cascoAgujero })]); },
  // 14 · 19.3 · el del fusil doblado se pega al borde del muro; la plaza asoma a la derecha
  () => { setup(9, 'street', 'calle'); cam(V3(1.6, 1.3, 5.2), V3(-.6, 1.2, .0), 36);
    const L = [Pj('soldado2d', -.5, .75, 'confiado', { L: { d: [120, 330], out: 'down', front: 1 }, R: { d: [-60, 360], out: 'down', front: 1 } })]; holdRifle({ bend: 1, flip: true, sc: .74, ang: 4 }); L.push(Pj('soldadoB2d', -1.5, 1.1, 'sorpresa', 'reposo'), Pj('sargento2d', -2.4, 1.0, 'sudor', 'cruzado')); return out(L); },
  // 15 · 20.7 · papel: la boca del cañón vista de frente, grande y con volumen («es solo un tubo»)
  () => { setup(9, 'garden', 'papel'); W.site('none'); const K = 3, ax = .62;
    const r = P3D.rifle({ bend: 0, dark: 1, sling: false }); r.scale.setScalar(K); r.position.set(2000.0, ax - .03 * K, 2.4 - .935 * K); r.rotation.y = -Math.PI / 2; r.userData.lug.visible = false; inScene(r);
    cam(V3(2000.08, ax + .025, 2.82), V3(2000.0, ax - .035, 2.4), 40); const pp = W2.scene.getObjectByName('paper'); if (pp) pp.children[2].visible = false; return ''; },
  // 16 · 21.0 · el jardín: el vecino del sombrero de paja dobla la manguera y el agua sale hacia donde apunta
  () => { setup(10, 'garden', 'jardin'); cam(V3(999.9, 1.3, 3.0), V3(999.6, 1.1, -2.2), 36);
    const L = [Pj('civil2d', 999.4, -1.4, 'picaro', { L: { d: [-120, 80], hand: 'fist', out: 'down', front: 1 }, R: { d: [260, 200], hand: 'fist', out: 'down', front: 1 } })], e = lastPJ(), [A, B] = e.hands;
    const a = P3D.atScreen(A[0], A[1], e.d - .1), b = P3D.atScreen(B[0], B[1], e.d - .1);
    const pts = [[998.5, .03, -.2], [998.8, .05, -.6], [a.x - .1, a.y - .3, a.z + .05], [a.x, a.y, a.z], [(a.x + b.x) / 2, Math.min(a.y, b.y) - .12, (a.z + b.z) / 2 + .14], [b.x, b.y, b.z], [b.x + .1, b.y + .01, b.z + .03]];
    { const HC = new THREE.CatmullRomCurve3(pts.map(p => V3(...p)), false, 'centripetal'); window.HOSEM = window.HOSEM || P3D.toon('#46b04e', { mid: '#2e8a3a', dark: '#175a26', sP: 60, sT: .5 }); P3D.front(P3D.inkMesh(new THREE.TubeGeometry(HC, 140, .026, 14, false), HOSEM)); } P3D.front(P3D.water([b.x + .12, b.y + .01, b.z + .03], [.9, .25, .35], 46, 2.6, 4)); return out(L); },
  // 17 · 22.7 · papel: corte del cañón doblado; la bala sigue la curva y sale hacia donde apunta la punta
  () => { setup(10, 'garden', 'papel'); W.site('none'); cam(V3(2000.02, .58, 1.85), V3(2000.02, .53, 0), 36);
    const r = P3D.rifle({ bend: 1, mirror: 1, up: 1, cut: 1, dark: 1, sling: false, at: .44, len: .62, cutR: 2.6 }); r.position.set(1999.8, .57, 0); const mi = r.getObjectByName('mirror'); mi.scale.setScalar(.5); mi.position.set(.44 - .1 - .235, .03 + .032, 0); mi.userData.head.rotation.y = 0; inScene(r); const pp = W2.scene.getObjectByName('paper'); if (pp) pp.children[2].visible = false;
    // bala de latón dentro del corte, con su estela amarilla
    const bl = new THREE.Group(); const bm = new THREE.MeshBasicMaterial({ color: '#d9a43a' }); const body = new THREE.Mesh(new THREE.CylinderGeometry(.0085, .0085, .02, 20), bm); body.rotation.z = Math.PI / 2; bl.add(body);
    const nose = new THREE.Mesh(new THREE.SphereGeometry(.0085, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#f0c860' })); nose.rotation.z = -Math.PI / 2; nose.position.x = .01; nose.scale.y = 1.8; bl.add(nose);
    const tc = document.createElement('canvas'); tc.width = 256; tc.height = 32; const tg = tc.getContext('2d'), gr = tg.createLinearGradient(0, 0, 256, 0); gr.addColorStop(0, 'rgba(255,220,80,0)'); gr.addColorStop(1, 'rgba(255,240,140,1)'); tg.fillStyle = gr; tg.beginPath(); tg.ellipse(128, 16, 128, 9, 0, 0, 7); tg.fill();
    const tr = new THREE.Mesh(new THREE.PlaneGeometry(.12, .014), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(tc), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); tr.position.x = -.07; bl.add(tr);
    bl.position.set(1999.8 + .2, .57 + .03 + .0173, .001); bl.scale.setScalar(1.25); inScene(bl); return ''; },
  // 18 · 24.0 · desde la plaza, bajo: por la esquina solo asoma la punta curva con el espejito
  // v2 (04-12): copia de la ref. h_24.4 — cámara baja en los adoquines de la plaza, la esquina de ladrillo a la derecha; por ella asoma
  // el cañón doblado en horizontal con el espejito, hacia la plaza. Nada de cañón en el cielo.
  () => { setup(11, 'street', 'calleTensa'); cam(V3(D18.cx ?? 1.7, D18.cy ?? .6, D18.cz ?? -1.7), V3(D18.tx ?? 0, D18.ty ?? 1.25, D18.tz ?? .25), 40);
    const r = P3D.rifle({ bend: 1, mirror: 1, side: 1, fat: 1.7 }); r.position.set(D18.rx ?? -.3, D18.ry ?? 1.3, D18.rz ?? .4); r.scale.setScalar(.9); inScene(r); return ''; },
  // 19 · 25.7 · el espejito (copia de la ref. 76–77): aro de cromo en 3D junto a la esquina; dentro, el reflejo REAL de la plaza con el ametrallador esperando
  () => { setup(11, 'street', 'calle'); return mirrorShot({}); },
  // 20 · 27.0 · plano general del nido: la bala da en el casco del ametrallador, que salta
  () => { setup(12, 'street', 'calle'); cam(V3(5.6, 1.6, -25.5), V3(6.0, 3.0, -40.0), 40); const H = P3b(6.0, 1.75, -36.2);
    const hf = P3D.helmet(P3D.MAT.grey, 1, true); hf.position.set(6.25, 2.45, -36.0); hf.rotation.set(.6, .4, .9); inScene(hf);
    const g = Pj('ametrallador2d', 6.0, -36.3, 'platos', { L: { d: [-200, -380], hand: 'open' }, R: { d: [200, -380], hand: 'open' } }, { hat: null, legs: null }, {}, .3);
    const cy = P3b(6.0, 1.15, -35.25).y; g[1] = `<defs><clipPath id="cb20"><rect width="1080" height="${cy.toFixed(0)}"/></clipPath></defs><g clip-path="url(#cb20)">${g[1]}</g>`;
    return out([g], sparks(H, H.s * .6, 14, 9) + `<circle cx="${H.x.toFixed(0)}" cy="${H.y.toFixed(0)}" r="${(260 * H.s).toFixed(0)}" fill="none" stroke="#ffffff" stroke-width="6"/>`); },
  // 21 · 28.3 · el soldado, de rodillas para arriba, sonriendo con su fusil doblado
  () => { setup(13, 'street', 'calle'); cam(V3(-4.35, 1.3, 5.6), V3(-4.95, 1.15, 1.4), 34);
    const L = [Pj('soldado2d', -4.95, 1.45, 'risa', { L: { d: [120, 330], out: 'down', front: 1 }, R: { d: [-60, 360], out: 'down', front: 1 } })]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 }); return out(L); },
];

// objetos 3D del decorado puestos por cada plano (se quitan al cambiar de plano)
const SCN = []; const inScene = o => { o.userData.prop = 1; W.scene.add(o); SCN.push(o); return o; };
// 05-12: además de quitar, LIBERA las geometrías (si no, la memoria gráfica crece en cada fotograma y Chromium se cae: «Target crashed»)
const disposeObj = o => o.traverse(c => { if (c.geometry) c.geometry.dispose(); });
const clearScene = () => { while (SCN.length) { const o = SCN.pop(); W.scene.remove(o); disposeObj(o); } };

// ---------- ayudas 3D ----------
const lastPJ = () => window.__PJ2[window.__PJ2.length - 1];
// fusil 3D en la mano (capa delantera): ang = giro en el plano de la pantalla (grados), yaw = giro hacia/desde cámara
function holdRifle(o = {}) { const e = lastPJ(), hd = e.hands[o.hand === 'L' ? 0 : 1] || e.hands[0]; const P = P3D.atScreen(hd[0], hd[1], e.d - .08);
  if (window.RREST && o.bend && o.side === undefined && o.flip) Object.assign(o, window.RREST);
  if (o.fat === undefined) { o.fat = 1.7; o.thick = o.thick || [1.3, 1.45]; }   // fusil gordo de dibujo en todos los planos (04-12)
  const r = P3D.rifle({ bend: o.bend ?? 0, mirror: o.mirror, side: o.side, fat: o.fat }); r.position.copy(P); if (o.world) r.quaternion.set(0, 0, 0, 1); else r.quaternion.copy(W.camera.quaternion); if (o.flip) r.rotateY(Math.PI); r.rotateZ((o.ang || 0) * Math.PI / 180); r.rotateY((o.yaw || 0) * Math.PI / 180); r.rotateX((o.roll || 0) * Math.PI / 180);
  r.translateX(.12); r.scale.setScalar(o.sc || 1);
  // thick = [ky, kz]: fusil «de dibujo» más gordo (el usuario: «parece de juguete, muy fino»); el espejo se compensa para seguir redondo
  if (o.thick) { r.scale.set(o.sc || 1, (o.sc || 1) * o.thick[0], (o.sc || 1) * o.thick[1]); const mi = r.getObjectByName('mirror'); if (mi) mi.scale.set(1, 1 / o.thick[0], 1 / o.thick[1]); }
  return P3D.front(r); }
// ladrillos 3D que saltan de un impacto
const BRK = new THREE.MeshStandardMaterial({ color: '#c06a40', roughness: .8 });
function brickBurst(x, y, z, n = 10, seed = 1, side = 1) { for (let i = 0; i < n; i++) { const b = P3D.mesh(new THREE.BoxGeometry(.2, .065, .1), BRK); const a = hs(i, seed) * 6.28, r = .15 + hs(i, seed + 1) * .7;
  b.position.set(x + Math.cos(a) * r * .8, y + Math.sin(a) * r * .7, z + side * (.1 + hs(i, seed + 2) * .5)); b.rotation.set(hs(i, seed + 3) * 6, hs(i, seed + 4) * 6, hs(i, seed + 5) * 6); inScene(b); } }
function groundHelmet(x, z, holes = 1, ry = 0, tilt = .3) { const h = P3D.helmet(P3D.MAT.olive, holes); h.position.set(x, .06, z); h.rotation.set(tilt, ry, tilt * .5); return inScene(h); }
// nido permanente: sacos mullidos 3D y ametralladora 3D (sustituyen a los de Blender)
const BAGM = new THREE.MeshStandardMaterial({ color: '#c8b080', roughness: .9 });
if (W.G.street_nest) W.G.street_nest.visible = false; if (W.G.street_chair) W.G.street_chair.visible = false; if (W.G.street_mg) W.G.street_mg.visible = false;
{ const B = new THREE.Group(); B.add(P3D.bagWall(4.5, 7.6, -35.3, 5, 0, BAGM, .72)); const BL = P3D.bagWall(0, 1.9, 0, 4, 0, BAGM, .72); BL.position.set(4.4, 0, -35.5); BL.rotation.y = -1.2; B.add(BL); const BR2 = P3D.bagWall(0, 1.9, 0, 4, 0, BAGM, .72); BR2.position.set(7.7, 0, -35.4); BR2.rotation.y = -1.95; B.add(BR2); W.SITES.street.add(B); const MG = P3D.mg(); MG.scale.setScalar(1.05); MG.position.set(5.2, 1.66, -35.7); MG.lookAt(-.7, 1.66, -.3); MG.rotateY(-Math.PI / 2); W.SITES.street.add(MG); window.MG3 = MG; const CHR = P3D.armchair(); CHR.scale.setScalar(1.3); CHR.position.set(6.0, 0, -36.45); W.SITES.street.add(CHR); window.CHR3 = CHR; CHR.userData.p0 = CHR.position.clone(); }

window.boceto = i => { if (window.CHR3) { CHR3.visible = true; CHR3.scale.setScalar(1.3); CHR3.rotation.set(0, 0, 0); CHR3.position.copy(CHR3.userData.p0); } if (window.MG3 && MG3.userData.q0) MG3.quaternion.copy(MG3.userData.q0); CUR = 'b' + i; window.__T = 1; PJN = 0; window.__PJ2 = []; P3D.clearFront(); clearScene(); const svg = SHOTS[i](); document.getElementById('fx').innerHTML = svg; W.render(); P3D.renderFront(); };
window.NB = SHOTS.length;
