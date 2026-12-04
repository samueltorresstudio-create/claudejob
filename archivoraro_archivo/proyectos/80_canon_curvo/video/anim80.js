// Animaciones de prueba del 80 (ANALISIS_REF §3 y §5): el casco del palo agujereado, el disparo desde la esquina y el impacto en el nido.
// window.ANIM[nombre](t) dibuja el fotograma del segundo t. Duraciones en ANIM_D.
const EO = k => 1 - Math.pow(1 - clamp(k), 3), EI = k => Math.pow(clamp(k), 2);
const starTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); const gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  gr.addColorStop(0, 'rgba(255,255,240,1)'); gr.addColorStop(.18, 'rgba(255,230,120,1)'); gr.addColorStop(.45, 'rgba(255,170,40,.6)'); gr.addColorStop(1, 'rgba(255,140,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
  g.fillStyle = 'rgba(255,250,210,1)'; for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283, r = i % 2 ? 70 : 125; g.beginPath(); g.moveTo(128, 128); g.lineTo(128 + Math.cos(a - .12) * 30, 128 + Math.sin(a - .12) * 30); g.lineTo(128 + Math.cos(a) * r, 128 + Math.sin(a) * r); g.lineTo(128 + Math.cos(a + .12) * 30, 128 + Math.sin(a + .12) * 30); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const flash3 = (p, k, size = .35) => { if (k <= 0 || k >= 1) return; const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: starTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 1 - k }));
  sp.position.copy(p); sp.scale.setScalar(size * (.6 + EO(k) * .8)); sp.material.rotation = k * 1.5; inScene(sp); };
// humo de pólvora: bolas que crecen, suben y se desvanecen (blanco grisáceo, con contorno suave como en la referencia)
const SMK = new THREE.MeshStandardMaterial({ color: '#eeeae4', roughness: 1, transparent: true });
function smoke3(p, dir, k, n = 7, seed = 1, size = .12) { if (k <= 0 || k >= 1.6) return; for (let i = 0; i < n; i++) { const d = clamp(k * 1.3 - i * .06); if (d <= 0) continue;
  const m = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), SMK.clone()); m.material.opacity = Math.max(0, .9 * (1 - d / 1.25));
  m.position.copy(p).addScaledVector(dir, .05 + EO(d) * (.18 + hs(i, seed) * .25)).add(V3((hs(i, seed + 1) - .5) * .12 * d, EO(d) * (.05 + hs(i, seed + 2) * .25), (hs(i, seed + 3) - .5) * .12 * d));
  m.scale.setScalar(size * (.4 + EO(d) * (1 + hs(i, seed + 4)))); inScene(m); } }
// humo dibujado que sale del agujero del casco (espirales grises, como en la referencia)
const wisp = (P, s, t, n = 2) => [...Array(n)].map((_, i) => { const ph = (t * .9 + i * .45) % 1, x = P.x + Math.sin(ph * 9 + i) * 14 * s, y = P.y - ph * 240 * s, a = Math.sin(ph * Math.PI) * .85;
  return `<path d="M${x.toFixed(0)},${y.toFixed(0)} c${(-26 * s).toFixed(0)},${(-30 * s).toFixed(0)} ${(26 * s).toFixed(0)},${(-56 * s).toFixed(0)} 0,${(-90 * s).toFixed(0)} c${(-22 * s).toFixed(0)},${(-24 * s).toFixed(0)} ${(18 * s).toFixed(0)},${(-46 * s).toFixed(0)} 0,${(-70 * s).toFixed(0)}" stroke="#d8d8d8" stroke-width="${(9 * s).toFixed(1)}" fill="none" stroke-linecap="round" opacity="${a.toFixed(2)}"/>`; }).join('');
const spark2d = (P, k, s, n = 12, seed = 3) => { if (k <= 0 || k >= 1) return ''; return [...Array(n)].map((_, i) => { const a = hs(i, seed) * 6.283, r0 = 20 * s + EO(k) * (60 + hs(i, seed + 1) * 160) * s, r1 = r0 + (40 + hs(i, seed + 2) * 50) * s * (1 - k);
  return `<path d="M${(P.x + Math.cos(a) * r0).toFixed(0)},${(P.y + Math.sin(a) * r0).toFixed(0)} L${(P.x + Math.cos(a) * r1).toFixed(0)},${(P.y + Math.sin(a) * r1).toFixed(0)}" stroke="${i % 3 ? '#ffe27a' : '#ffffff'}" stroke-width="${(7 * s).toFixed(1)}" stroke-linecap="round" opacity="${(1 - k).toFixed(2)}"/>`; }).join(''); };
// destello del impacto como la referencia: estrella pequeña de 8 puntas + raya horizontal fina tipo reflejo de lente (no un círculo)
const streak = (P, k, s) => { if (k <= 0 || k >= 1) return ''; const R = 95 * s * (1 - k * .5), r = 16 * s, pts = [...Array(16)].map((_, i) => { const a = i / 16 * 6.283 + .2, rr = i % 2 ? r : R * (i % 4 ? .55 : 1); return (P.x + Math.cos(a) * rr).toFixed(0) + ',' + (P.y + Math.sin(a) * rr).toFixed(0); }).join(' ');
  return `<g opacity="${(1 - k * k).toFixed(2)}"><ellipse cx="${P.x.toFixed(0)}" cy="${P.y.toFixed(0)}" rx="${(380 * s * (1 - k * .4)).toFixed(0)}" ry="${(5 * s).toFixed(1)}" fill="#fff6c8"/><polygon points="${pts}" fill="#ffc83a"/><circle cx="${P.x.toFixed(0)}" cy="${P.y.toFixed(0)}" r="${(r * 1.1).toFixed(1)}" fill="#fffbe8"/></g>`; };
window.ANIM_D = { palo: 2.2, disparo: 2.8, impacto: 2.0 };
window.ANIM = {
  // el sargento asoma el casco en el palo; le dan: chispas, tirón y agujero humeante (ANALISIS_REF §3)
  palo: t => { CUR = 'ap'; PJN = 0; window.__PJ2 = []; P3D.clearFront(); clearScene(); window.__T = t; setup(t, 'street', 'calleTensa');
    const k = t / 2.2; cam(V3(1.7 - k * .15, 1.45, 4.9 - k * .5), V3(-.25, 1.85, -1.2), 38);
    const hit = 1.0, kick = t > hit ? Math.exp(-(t - hit) * 7) * Math.sin((t - hit) * 30) : 0, out_ = EO(t / .7);
    const L = [Pj('sargento2d', -.55, .9, t < hit ? 'sudor' : 'platos', { R: { d: [260, -300], hand: 'fist', out: 'down', front: 1 }, L: { d: [180, -200], hand: 'fist', out: 'down', front: 1 } }, { hat: null })], e = lastPJ(), A = e.hands[1] || e.hands[0];
    const P = P3D.atScreen(A[0], A[1], e.d - .08), Q = V3(-.2 + 1.15 * out_, 2.6 + kick * .08, .02), st = P3D.stick(P.distanceTo(Q)); st.position.copy(P).add(Q).multiplyScalar(.5); st.quaternion.setFromUnitVectors(V3(0, 1, 0), Q.clone().sub(P).normalize()); P3D.front(st);
    const h = P3D.helmet(P3D.MAT.olive, 1); h.position.copy(Q).add(V3(0, .05, 0)); h.rotation.set(0, -.6, -.3 + kick * .6); h.traverse(o => { if (o.material && o.material.map && o.geometry.type === 'PlaneGeometry') o.visible = t > hit; }); P3D.front(h);
    const HP = P3b(Q.x + .02, Q.y + .12, Q.z + .12), s = HP.s * 4;
    return out(L, spark2d(HP, (t - hit) / .35, s, 14, 5) + streak(HP, (t - hit) / .2, s * .6) + (t > hit + .1 ? wisp(HP, s * .45, t - hit) : '')); },
  // el disparo desde la esquina: fogonazo, humo y retroceso
  // el disparo (copia de la ref. 80–81): junto a la esquina, fusil a la cadera, el cañón doblado se mete por detrás del borde del muro;
  // aprieta el gatillo → retroceso, sacudida y humo gris rizado que sube por detrás de la esquina; él sonríe
  disparo: t => { CUR = 'ad'; PJN = 0; window.__PJ2 = []; P3D.clearFront(); clearScene(); window.__T = t; setup(t, 'street', 'calle');
    // v3 (04-12, «parece un PNG quieto»): actuación completa. Entra de lado andando, se asoma a la esquina, tiembla al apuntar,
    // el retroceso lo echa atrás (cabeza y casco con latigazo), se relaja y da un saltito contento.
    const DUR = ANIM_D.disparo, fire = 1.3, dt = t - fire, k = t / DUR, rec = dt > 0 ? Math.exp(-dt * 10) * Math.sin(Math.min(dt * 30, Math.PI)) * .05 : 0, shk = dt > 0 ? Math.exp(-dt * 12) * .015 : 0;
    
    const D = window.DV || {}; { const cp = D.cp || [.9, 3.3, 3.3], ct = D.ct || [-.35, .75, -.3]; cam(V3(cp[0] - k * .15 + Math.sin(t * 90) * shk, cp[1] - k * .15 + Math.cos(t * 77) * shk, cp[2] - k * .4), V3(...ct), D.fov ?? 42); }
    const wk = clamp(t / .62), xs = (D.x0 ?? -.7) + ((D.x1 ?? -.35) - (D.x0 ?? -.7)) * (1 - Math.pow(1 - wk, 2));
    let aR = [0, 0]; const gL = D.gL || [-110, 330], gR = D.gR || [300, 330], G = (dx = 0, dy = 0) => ({ L: { d: [gL[0] - dx, gL[1] + dy], out: 'down', front: 1 }, R: { d: [gR[0] + dx + aR[0], gR[1] + dy + aR[1]], out: 'down', front: 1 } });
    const P_ = (g, body) => Object.assign(g, { body });
    // cabeza casi quieta (el usuario: «cómo mueve la cabeza es raro»): solo el cuerpo se inclina; la cabeza acompaña unos pocos px
    const mkAct = () => [[0, P_(G(), { lean: -2, sq: 0, head: [0, 0, 0] })],
      [.62, P_(G(10, 0), { lean: 3, sq: .02, head: [4, 2, 1] }), { dur: .35 }],
      [1.0, P_(G(15, 0), { lean: 4, sq: .04, head: [6, 4, 1.5] }), { dur: .25, shake: .8 }],
      [fire, P_(G(-50, -10), { lean: -4, sq: -.05, head: [-3, -4, -1] }), { dur: .14 }],
      [fire + .35, P_(G(0, 0), { lean: 1, sq: .02, head: [0, 0, 0] }), { dur: .4 }],
      [fire + .85, P_(G(0, 0), { lean: -1, sq: 0, head: [0, -4, 0] }), { dur: .3, jump: 40, jumpT: .38 }]];
    const faces = [[0, 'confiado'], [.62, 'concentrado'], [fire, 'sorpresa'], [fire + .3, 'sonrisa'], [fire + .85, 'feliz']];
    const walk = t < .7 ? { ph: t * 10, amp: .55 * (1 - clamp((t - .45) / .25)) } : null;
    let L, r;
    // 3 pasadas: la mano delantera se recoloca hasta caer justo bajo el guardamanos del fusil (si no, flota encima o debajo)
    for (let it = 0; it < 3; it++) { P3D.clearFront(); PJN = 0; window.__PJ2 = [];
    L = [Pj('soldado2d', xs - rec * .5, .75, 'confiado', null, {}, { act: mkAct(), at: t, faces, walk, life: { seed: 4, look: t < .3 ? [6, 0] : [20, 3], lookAmp: .3 } })];
    r = holdRifle({ hand: D.hand ?? 'L', fat: D.fat ?? 1.7, thick: D.thick || [1.3, 1.45], side: D.side ?? 1, world: D.world ?? 1, bend: D.bend ?? 1, mirror: 1, flip: D.flip ?? false, sc: D.sc ?? .9, ang: D.ang ?? 0, yaw: D.yaw ?? 0, roll: D.roll ?? 0 }); r.translateX((D.tx ?? .24) - rec); r.updateMatrixWorld(true);
      const e = lastPJ(), sc = e.head[2] / 375, FE = r.localToWorld(V3(D.fe ?? .27, -.02, 0)), Fs = P3b(FE.x, FE.y, FE.z); aR = [aR[0] + (Fs.x - e.handsX[1][0]) / sc, aR[1] + (Fs.y - e.handsX[1][1]) / sc]; if (D.dbg) console.error(JSON.stringify([it, e.hands, [Fs.x, Fs.y], sc, aR])); }
    const mi = r.getObjectByName('mirror'); if (mi && D.mx != null) mi.rotation.x = D.mx;
    r.updateMatrixWorld(true); const elb = r.localToWorld(V3(r.userData.at, .03, 0)), EB = P3b(elb.x, elb.y, elb.z);
    // la esquina del muro (x = 0,01, cara en z = −0,3): todo lo que el fusil tenga más allá queda escondido detrás de ella
    const A = P3b(.01, 3.4, -.3), B = P3b(.01, -.3, -.3), xa = A.x + (B.x - A.x) * (0 - A.y) / (B.y - A.y), xb = A.x + (B.x - A.x) * (1920 - A.y) / (B.y - A.y);
    if (D.clip) document.getElementById('gl2').style.clipPath = `polygon(0px 0px, ${xa.toFixed(0)}px 0px, ${xb.toFixed(0)}px 1920px, 0px 1920px)`;
    const TP = r.localToWorld(r.userData.tip.clone()), TS = P3b(TP.x, TP.y, TP.z), S = { x: TS.x, y: TS.y, s: EB.s * 1.5 };
    if (dt > 0 && dt < .12) flash3(TP, dt / .12, .22);
    let fx = '';
    if (dt > 0) { for (let n = 0; n < 3; n++) { const q = clamp((dt - n * .08) / 1.0); if (q <= 0) continue; const s = S.s * (1 + q * 1.6), y0 = S.y - q * 260 * S.s, x0 = S.x + Math.sin(q * 5 + n) * 30 * S.s + n * 22 * S.s;
        fx += `<path d="M${x0.toFixed(0)},${y0.toFixed(0)} c${(-40 * s).toFixed(0)},${(-30 * s).toFixed(0)} ${(30 * s).toFixed(0)},${(-80 * s).toFixed(0)} ${(-6 * s).toFixed(0)},${(-120 * s).toFixed(0)} c${(-30 * s).toFixed(0)},${(-32 * s).toFixed(0)} ${(24 * s).toFixed(0)},${(-70 * s).toFixed(0)} ${(4 * s).toFixed(0)},${(-100 * s).toFixed(0)}" stroke="#d8d6d2" stroke-width="${(34 * s * (1 - q * .4)).toFixed(1)}" fill="none" stroke-linecap="round" opacity="${(.9 * (1 - q)).toFixed(2)}"/>`; }
      const pq = clamp(dt / .5); if (pq < 1) fx += [0, 1, 2, 3, 4].map(n => { const a = n * 1.3, rr = (40 + n * 9) * S.s * (.4 + EO(pq)); return `<circle cx="${(S.x + Math.cos(a) * rr * .8).toFixed(0)}" cy="${(S.y - EO(pq) * 60 * S.s + Math.sin(a) * rr * .5).toFixed(0)}" r="${(rr * .8).toFixed(0)}" fill="#f2f0ec" stroke="#1b1a33" stroke-width="${(6 * S.s).toFixed(1)}" opacity="${(1 - pq).toFixed(2)}"/>`; }).join(''); }
    // sombra del fusil en el suelo (deja claro que el cañón gira en horizontal, paralelo al suelo, rodeando la esquina)
    const sh = []; { const R0 = .102, a = Math.PI / 2 * (D.bend ?? 1), at = r.userData.at || .52, rest = .95 - (at + .02) - R0 * a, pts = [];
      for (let i = 0; i <= 8; i++) pts.push(V3(-.66 + (at + .66) * i / 8, 0, 0));
      for (let i = 1; i <= 10; i++) { const q = a * i / 10; pts.push(V3(at + R0 * Math.sin(q), 0, -R0 * (1 - Math.cos(q)))); }
      const e0 = pts[pts.length - 1]; for (let i = 1; i <= 6; i++) pts.push(V3(e0.x + Math.cos(a) * rest * i / 6, 0, e0.z - Math.sin(a) * rest * i / 6));
      pts.forEach(p => { const w = r.localToWorld(p); const q = P3b(w.x + .2, .005, w.z + .18); sh.push(`${q.x.toFixed(0)},${q.y.toFixed(0)}`); }); }
    const shadow = `<defs><filter id="rsh" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="${(3 * EB.s * 4).toFixed(1)}"/></filter></defs><polyline points="${sh.join(' ')}" fill="none" stroke="#2a1a14" stroke-width="${(22 * EB.s * 4).toFixed(1)}" stroke-linecap="round" stroke-linejoin="round" opacity=".55" filter="url(#rsh)"/>`;
    return out(L, fx, shadow); },
  // el impacto en el nido: destello en el casco, el casco sale volando, cae de espaldas por encima del sillón y la taza vuela (§5)
  impacto: t => { CUR = 'ai'; PJN = 0; window.__PJ2 = []; P3D.clearFront(); clearScene(); window.__T = t; setup(t, 'street', 'nido');
    const k = t / 2.0; cam(V3(5.75, 2.6 - k * .1, -31.6 - k * .4), V3(5.55, 1.3, -36.4), 44);
    const hit = .45, f = clamp((t - hit) / .5), H = P3b(6.0, 2.15, -36.25);
    const g = Pj('ametrallador2d', 6.0, -36.3, t < hit ? 'confiado' : 'platos', t < hit ? { L: { d: [-180, 160], out: 'down' }, R: { d: [-60, -40], prop: 'mug', ps: .8, front: 1 } } : { L: { d: [-200, -380], hand: 'open' }, R: { d: [200, -380], hand: 'open' } }, t < hit ? {} : { hat: null }, {}, .34);
    // v2 (04-12, ref. h_27.4): cae DE ESPALDAS por encima del respaldo: sube, gira ~100° (cabeza a la derecha, piernas arriba a la izquierda) y queda tumbado sobre el sillón
    if (f > 0) { const piv = P3b(6.0, 1.5, -36.45), px = piv.s * 4, ang = 100 * EO(f); g[1] = `<g transform="translate(${(-30 * px * EO(f)).toFixed(0)},${(-55 * px * EO(f) - 110 * px * Math.sin(f * Math.PI)).toFixed(0)}) rotate(${ang.toFixed(1)},${piv.x.toFixed(0)},${piv.y.toFixed(0)})">${g[1]}</g>`; }
    const cy = P3b(6.0, 1.15, -35.25).y; g[1] = `<defs><clipPath id="cbi"><rect width="1080" height="${cy.toFixed(0)}"/></clipPath></defs><g clip-path="url(#cbi)">${g[1]}</g>`;
    if (t > hit) { const u = t - hit, he = P3D.helmet(P3D.MAT.grey, 1, true); he.position.set(6.0 + u * .9, 2.2 + u * 3.2 - u * u * 4.2, -36.25 + u * .4); he.rotation.set(u * 9, u * 4, u * 7); inScene(he);
      const mg = new THREE.Group(), cup = P3D.mesh(new THREE.CylinderGeometry(.045, .04, .09, 16), new THREE.MeshStandardMaterial({ color: '#f4f2ea', roughness: .4 })); mg.add(cup); mg.position.set(5.75 - u * 1.1, 1.2 + u * 2.6 - u * u * 4.5, -36.0 + u * .3); mg.rotation.set(u * 6, 0, u * 8); inScene(mg); }
    for (let i = 0; i < 26; i++) { const c = P3D.mesh(new THREE.CylinderGeometry(.008, .008, .04, 8), P3D.MAT.brass, false); c.position.set(4.8 + hs(i, 41) * 2.6, .02, -34.6 + hs(i, 42) * 1.6); c.rotation.set(Math.PI / 2, hs(i, 43) * 6, 0); inScene(c); }
    return out([g], streak(H, (t - hit) / .25, H.s * 4) + spark2d(H, (t - hit) / .3, H.s * 4, 12, 9)); },
};
window.animFrame = (name, t) => { ANIM[name](t); };
window.animFrameRender = (name, t) => { document.getElementById('gl2').style.clipPath = ''; const svg = ANIM[name](t); document.getElementById('fx').innerHTML = svg; W.render(); P3D.renderFront(); };
