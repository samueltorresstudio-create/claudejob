// 80 · El cañón curvo — el vídeo con la voz del usuario (voice80.js, 34 planos cortados en sus pausas).
// Cada plano parte del boceto aprobado (bocetos80.js) y le añade movimiento: cámara que nunca se para (CAMX),
// vida (parpadeo, mirada, respiración), labios cuando hablan y la acción de la frase en ese momento.
window.CFG = { capY: 1365, capSize: 92, transDefault: 'cut', flash: false, blurChars: false };
// diálogos (segundos absolutos de la voz): el sargento grita en p04–p05; el soldado contesta en p08 y p11
const TALK_SAR = [[6.88, 8.85], [9.16, 11.62]], TALK_SOL1 = [[17.74, 18.95]], TALK_SOL2 = [[27.44, 28.72]];
const SOLR = { L: { d: [120, 330], out: 'down', front: 1 }, R: { d: [-60, 360], out: 'down', front: 1 } };
const GRAB = { L: { d: [620, -150], hand: 'open', out: 'up', front: 1 }, R: { d: [300, -260], hand: 'fist', out: 'up' } };
// ---------- cámara en movimiento: sobre el encuadre del boceto (que queda en la mitad del plano) se acerca, gira, sube y se desplaza ----------
{ const _s = W2.setCam.bind(W2); W2.setCam = (p, l, f, fo, ap) => { const C = window.CAMX;
  if (C) { const u = C.k - .5, d = p.clone().sub(l), a = (C.orbit || 0) * u, c = Math.cos(a), s = Math.sin(a);
    d.set(d.x * c - d.z * s, d.y, d.x * s + d.z * c).multiplyScalar(1 - (C.dolly || 0) * u);
    const side = V3(-d.z, 0, d.x).normalize().multiplyScalar((C.pan || 0) * u + (C.off || 0)), up = (C.rise || 0) * u;
    l = l.clone().add(side); l.y += up * .3; p = l.clone().add(d); p.y += up * .7;
    if (C.shake) { const T = window.__T || 0; p.x += Math.sin(T * 91) * C.shake; p.y += Math.cos(T * 77) * C.shake; l.x += Math.sin(T * 83) * C.shake * .6; }
    f = f * (1 - (C.zoom || 0) * u); }
  return _s(p, l, f, fo, ap); }; }
const RESET80 = () => { if (window.CHR3) { CHR3.visible = true; CHR3.scale.setScalar(1.3); CHR3.rotation.set(0, 0, 0); CHR3.position.copy(CHR3.userData.p0); }
  if (window.MG3 && MG3.userData.q0) MG3.quaternion.copy(MG3.userData.q0); const g2 = document.getElementById('gl2'); if (g2) g2.style.clipPath = '';
  const fl = ''; ['gl', 'gl2', 'fx'].forEach(id => { const e = document.getElementById(id); if (e) e.style.transform = fl; }); window.MIRRORED = 0; };
const SCN80 = (name, cx, fn) => { S[name] = (t, D, B) => { RESET80(); CUR = name; PJN = 0; window.__PJ2 = []; P3D.clearFront(); clearScene(); window.LIFEX = {};
  const k = clamp(t / D); window.CAMX = cx ? Object.assign({ k: k * .75 + ss(k) * .25 }, typeof cx === 'function' ? cx(t, D) : cx) : null;
  let svg = ''; try { svg = fn(t, D, B) || ''; } finally { window.CAMX = null; } if (window.MIRRORED) ['gl', 'gl2', 'fx'].forEach(id => { const e = document.getElementById(id); if (e) e.style.transform = 'scaleX(-1)'; }); W.render(); P3D.renderFront(); return svg; }; };
const shk = (t, H, a = .03) => H.reduce((m, h) => { const k = t - h[0]; return k > 0 && k < .3 ? Math.max(m, (1 - k / .3) * a) : m; }, 0);
// ladrillos que saltan de un impacto, con gravedad (se quedan en el suelo)
const burst = (x, y, z, k, seed, side, n = 10) => { if (k <= 0) return; const q = Math.min(k, 1.4);
  for (let i = 0; i < n; i++) { const b = P3D.mesh(new THREE.BoxGeometry(.2, .065, .1), BRK), a = hs(i, seed) * 6.28, sp = .8 + hs(i, seed + 1) * 1.8, vz = side * (.5 + hs(i, seed + 2) * 1.5);
    const yy = y + Math.sin(a) * sp * q * .6 + 1.6 * q - 4.9 * q * q, land = yy < .035; b.position.set(x + Math.cos(a) * sp * q * .8, Math.max(.035, yy), z + vz * q);
    b.rotation.set(hs(i, seed + 3) * 6 + (land ? 0 : q * 9), hs(i, seed + 4) * 6 + q * 4, land ? 0 : hs(i, seed + 5) * 6 + q * 6); inScene(b); } };
const hits = (H, t, z, side, seedB) => { let fx = ''; H.forEach(([th, x, y, r], i) => { const k = t - th; if (k < 0) return; const C = P3b(x, y, z); burst(x, y, z, k, seedB + i * 7, side, 9);
  fx += hole(C, C.s, r || 22) + spark2d(C, k / .28, C.s * 4, 12, i + seedB) + dustB(C.x, C.y, 130 * C.s * 4, k / 1.1, i + seedB); }); return fx; };
// personaje girado alrededor de los pies (caído o arrastrándose); lift sube el cuerpo para que no se meta en el suelo
const rotPj = (r, F, ang, lift = 0) => { const P = W.proj(F); return [r[0], `<g transform="translate(0,${(-lift).toFixed(1)}) rotate(${ang.toFixed(1)},${P.x.toFixed(0)},${P.y.toFixed(0)})">${r[1]}</g>`]; };
const T_ = () => window.__T || 0;
// caída sobre el suelo de verdad (04-12, «los militares están fatal»): el cuerpo gira desde de pie hasta quedar tendido en el plano del suelo,
// con la dirección proyectada por la cámara (dx, dz en el mundo) y el escorzo del suelo; k 0..1
const layPj = (r, F, k, dx = 0, dz = 1) => { const n = Math.hypot(dx, dz) || 1, P = W.proj(F), U = W.proj(V3(F.x, 1.7, F.z)), G = W.proj(V3(F.x + dx / n * 1.7, .1, F.z + dz / n * 1.7));
  const a0 = Math.atan2(U.y - P.y, U.x - P.x), a1 = Math.atan2(G.y - P.y, G.x - P.x), L0 = Math.hypot(U.x - P.x, U.y - P.y) || 1, L1 = Math.hypot(G.x - P.x, G.y - P.y);
  let da = a1 - a0; while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
  const kk = clamp(k), deg = da * kk * 180 / Math.PI, base = (a0 * 180 / Math.PI + 90), sy = 1 + (Math.max(.3, L1 / L0) - 1) * kk, sx = 1 - .12 * kk;
  return [r[0], `<g transform="translate(${P.x.toFixed(1)},${P.y.toFixed(1)}) rotate(${(deg + base).toFixed(2)}) scale(${sx.toFixed(3)},${sy.toFixed(3)}) rotate(${(-base).toFixed(2)}) translate(${(-P.x).toFixed(1)},${(-P.y).toFixed(1)})">${r[1]}</g>`]; };
// soldado abatido tendido en los adoquines, ojos en X, sin casco (el casco va al lado)
const muerto = (fn, x, z, dx, dz, hx, hz) => { const r = Pj(fn, x, z, 'ko', { L: { d: [-230, -300], hand: 'open' }, R: { d: [230, -330], hand: 'open' } }, { hat: null }, { life: false, parcial: true });
  if (hx !== undefined) groundHelmet(hx, hz, 1, hz * 3); return layPj(r, V3(x, 0, z), 1, dx, dz); };
// polvo del ladrillo (no círculos con borde): manchas blandas que se abren y suben
const dustB = (x, y, r, k, seed = 1, col = '216,196,168') => { if (k <= 0 || k >= 1) return ''; let o = ''; for (let i = 0; i < 7; i++) { const a = hs(i, seed) * 6.28, d = r * (.2 + .8 * EO(k)) * (.4 + hs(i, seed + 1) * .6), rr = r * (.35 + .3 * hs(i, seed + 2)) * (.6 + .8 * EO(k));
  o += `<circle filter="url(#dsb)" cx="${(x + Math.cos(a) * d).toFixed(0)}" cy="${(y + Math.sin(a) * d * .6 - r * .5 * k).toFixed(0)}" r="${rr.toFixed(0)}" fill="rgb(${col})" opacity="${(.6 * (1 - k) * (1 - k)).toFixed(2)}"/>`; } return `<defs><filter id="dsb" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter></defs>` + o; };
// fusil con el cañón doblado HACIA ABAJO (p01–p06, «hasta que apuntó al suelo»): como el primer plano del espejo (boceto 5), en la mano del soldado
const heldDown = (bend, o = {}) => { const e = lastPJ(), hL = e.hands[0], hR = e.hands[1] || e.hands[0], A = P3D.atScreen(hL[0], hL[1], e.d - .1), Bp = P3D.atScreen(hR[0], hR[1], e.d - .1);
  A.z += o.dz ?? .22; const dir = A.clone().sub(Bp), len = dir.length(); dir.normalize(); const xa = o.xa ?? .38, xb = o.xb ?? -.04, K = clamp(len / (xa - xb), .5, 1.0);
  const r = P3D.rifle({ bend, fat: 1.7, mirror: o.mirror }); r.quaternion.setFromUnitVectors(V3(1, 0, 0), dir); r.scale.set(K, K * 1.3, K * 1.45); r.position.copy(Bp).addScaledVector(dir, -xb * K); if (o.drop) { r.position.y += o.drop; r.rotateZ(o.spin || 0); } P3D.front(r); return r; };

// 1 · «Dobló el cañón de un fusil nuevecito,» — como la ref. (28,1–28,9): el fusil nuevo le cae en las manos y lo dobla sobre la rodilla, apretando los dientes
SCN80('p01', { dolly: .25, orbit: .12 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-3.95, 1.25, 5.7), V3(-4.95, 1.05, 1.4), 36);
  const fall = clamp(1 - t / .5), catchK = t > .5 && t < .75 ? Math.sin((t - .5) / .25 * Math.PI) : 0, b = .02 + .98 * EIO((t - .85) / 1.6), str = t > .8 && t < 2.5, sh = str ? Math.sin(t * 38) * 8 : 0, knee = EO((t - .7) / .25);
  const kx = 712 + 150 * knee, ky = 1880 + 60 * knee;
  const L = [Pj('soldado2d', -4.85, 1.5, t < .8 ? 'feliz' : str ? 'dientes' : 'confiado', { L: { d: [120 + sh, 330 - sh + catchK * 40], out: 'down', front: 1 }, R: { d: [-60 - sh, 360 + sh + catchK * 40], out: 'down', front: 1 } }, { legs: `M478,1880 L470,2100 M712,1880 L${kx},${ky} L${(712 + 60 * knee).toFixed(0)},${(2100 - 110 * knee).toFixed(0)}` }, { life: { seed: 1, look: t < .6 ? [0, -.7] : [-.3, .55] } })];
  heldDown(b, { drop: fall * fall * 2.2, spin: fall * 5 }); return out(L); });
// 2 · «hasta que apuntó al suelo.» — como la ref. (0,0–0,7): de pie junto al archivador, tan tranquilo, con el cañón doblado mirando al suelo
SCN80('p02', { dolly: .22, orbit: -.1 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-4.1, 1.2, 5.6), V3(-4.9, 1.0, 1.4), 36);
  const L = [Pj('soldado2d', -4.85, 1.5, 'confiado', SOLR, {}, { life: { seed: 1, look: [.35, -.1] } })]; heldDown(1); return out(L); });
// 3 · «Su sargento lo agarra del cuello y le suelta:» — el sargento entra y le agarra; el soldado da un respingo
SCN80('p03', { dolly: .16, orbit: .1 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-4.6, 1.25, 6.6), V3(-4.95, 1.1, 1.3), 36);
  const tg = .72, sx = -3.75 + (-4.55 + 3.55) * EO(t / .6), jolt = t > tg ? Math.max(0, Math.exp(-(t - tg) * 6) * Math.sin((t - tg) * 22) * 26) : 0;
  const L = [Pj('soldado2d', -5.4, 1.45, t < tg ? 'concentrado' : 'sudor', SOLR, { jump: jolt }, { life: { seed: 1, look: t < tg ? [-.3, .5] : [.6, -.15] } })]; heldDown(1, window.HD || {});
  L.push(Pj('sargento2d', sx, 1.6, 'enfadado', null, { rage: 1 }, { act: [[0, 'reposo'], [tg - .25, GRAB, { dur: .25 }]], at: t, life: { seed: 2, look: [-.7, 0] }, parcial: t < .35, walk: t < .6 ? { ph: t * 11, amp: .7 * (1 - t / .6) } : null }));
  return out(L); });
// 4 · «¡Hay una ametralladora a la vuelta de esa esquina,» — inserto: las ráfagas revientan el muro junto a la esquina
const H04 = [[.12, -.9, 2.1, 24], [.55, -1.45, 1.75, 20], [.98, -.55, 1.55, 22], [1.42, -1.85, 2.35, 18], [1.85, -1.15, 2.62, 20]];
SCN80('p04', t => ({ dolly: .16, orbit: .1, shake: shk(t, H04) }), (t) => { setup(T_(), 'street', 'calle'); cam(V3(1.1, 1.8, -3.4), V3(-1.3, 1.95, -.1), 34); return hits(H04, t, -.32, -1, 11); });
// 5 · «y tú te estás cargando el único fusil que nos queda!» — como la ref. (2,5–3,5): la escuadra junto a las cajas; el sargento le grita y él se ríe
SCN80('p05', { dolly: .14, orbit: .1 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-3.9, 1.4, 8.8), V3(-4.6, 1.3, .6), 38);
  window.LIFEX = { sargento2d: { seed: 2, talk: TALK_SAR, look: [-.7, .1] }, soldado2d: { seed: 1, look: [.5, -.2] } };
  const L = [Pj('soldado2d', -5.45, 1.35, 'feliz', SOLR)]; heldDown(1);
  L.push(Pj('soldadoC2d', -3.55, .95, 'preocupado', 'cruzado'), Pj('sargento2d', -4.45, 1.65, 'enfadado', { R: { d: [500, -560], hand: 'point', front: 1, out: 'down' }, L: { d: [120, -380], hand: 'open', out: 'out' } }, { rage: 1 }, { body: { lean: 5 } })); return out(L); });
// 6 · «Pero él ni levanta la vista.» — como la ref. (3,7–4,0): los dos de cerca; el sargento le grita a un palmo y él, tranquilo, mirando el fusil
SCN80('p06', { dolly: .12, orbit: .08 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-4.9, 1.5, 6.6), V3(-4.9, 1.3, 1.5), 38);
  window.LIFEX = { sargento2d: { seed: 2, talk: [[12.0, 14.3]], look: [-.8, .2] }, soldado2d: { seed: 1, look: [-.3, .6] } };
  const L = [Pj('soldado2d', -5.4, 1.45, 'concentrado', SOLR)]; heldDown(1); L.push(Pj('sargento2d', -4.55, 1.6, 'enfadado', GRAB, { rage: 1 })); return out(L); });
// 7 · «Solo le engancha un espejito al cañón y dice,» — el espejo gira y encaja con un clic; al «dice» levanta la vista y sonríe
SCN80('p07', { dolly: .2, orbit: -.2 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-4.6, 1.5, 3.45), V3(-4.68, 1.22, 1.4), 34);
  const tc = .7, k = EO((t - .2) / .5), sn = t > tc ? Math.exp(-(t - tc) * 9) * Math.sin((t - tc) * 40) * .1 : 0, say = t > 2.4;
  const L = [Pj('soldado2d', -4.6, 1.45, say ? 'sonrisa' : 'concentrado', { L: { d: [-150 + (1 - k) * 70, 160 - (1 - k) * 50], out: 'down', front: 1 }, R: { d: [-40, 210], out: 'down', front: 1 } }, { look: say ? [-22, -16] : [-24, 26] }, { life: { seed: 1 } })];
  const r = P3D.rifle({ bend: 1, mirror: 1 }); r.position.set(-4.48, 1.1, 1.8); r.rotation.y = Math.PI - .5; r.rotation.z = .04; const mi = r.getObjectByName('mirror'); mi.rotation.x = -.9 - (1 - k) * 2.0 + sn; P3D.front(r); r.updateMatrixWorld(true);
  mi.userData.head.lookAt(W.camera.position.clone().add(V3(.25, .1, 0))); mi.updateMatrixWorld(true); const mp = mi.userData.head.getWorldPosition(V3(0, 0, 0)), M = P3b(mp.x, mp.y, mp.z);
  return out(L, spark2d(M, (t - tc) / .3, M.s * 2.5, 10, 4)); });
// 8 · «Llévame a esa esquina.» — como la ref. (5,2–5,7): los dos; él se lo dice muy tranquilo y al sargento se le quedan los ojos como platos
SCN80('p08', { dolly: .16, orbit: -.12 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-4.9, 1.3, 6.5), V3(-4.98, 1.15, 1.4), 36);
  window.LIFEX = { soldado2d: { seed: 1, talk: TALK_SOL1, look: [.6, -.1] }, sargento2d: { seed: 2, look: [-.7, 0] } };
  const L = [Pj('soldado2d', -5.4, 1.45, 'confiado', SOLR)]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  L.push(Pj('sargento2d', -4.55, 1.6, t < .5 ? 'enfadado' : 'platos', 'reposo', { rage: t < .5 ? 1 : 0 })); return out(L); });
// 9 · «El sargento le cuenta que todos los que se asomaron por esa esquina» — como la ref. (5,9–7,1): plano alto de la esquina; uno sale, le dan,
// pierde el casco y cae de espaldas en los adoquines; luego sale otro y le pasa lo mismo
const leaner = (t, th, x0, x1, z, seed, fn, dx = -.5, dz = 1) => { const hit = t > th, k = clamp((t - th) / .45), x = x0 + (x1 - x0) * EO(clamp(t / (th - .05))), F = V3(x, 0, z);
  const g = Pj(fn, x, z, hit ? (k < .5 ? 'platos' : 'ko') : 'concentrado', hit ? { L: { d: [-230, -330], hand: 'open' }, R: { d: [230, -360], hand: 'open' } } : 'reposo', hit ? { hat: null } : {}, { life: { seed, look: [.7, 0] }, parcial: hit, walk: !hit ? { ph: t * 10, amp: .5 } : null });
  const H = P3b(x, 1.62, z); let fx = '';
  if (hit) { const w = t - th, hf = P3D.helmet(P3D.MAT.olive, 1), hy = 1.75 + 2.2 * w - 9 * w * w; hf.position.set(x + .5 * Math.min(w, .5), Math.max(.07, hy), z + .9 * Math.min(w, .5)); hf.rotation.set(hy > .07 ? w * 9 : 1.4, w * 4, hy > .07 ? w * 7 : 0); inScene(hf);
    fx = spark2d(H, w / .3, H.s * 4, 14, seed) + streak(H, w / .2, H.s * 3) + dustB(H.x, H.y, 90 * H.s * 4, w / .9, seed, '235,230,220'); }
  return [hit ? layPj(g, F, EIO(k) * 1.0, dx, dz) : g, fx]; };
SCN80('p09', { dolly: .12, orbit: .1 }, (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(-2.3, 3.9, 6.0), V3(1.3, .3, -.9), 48);
  groundHelmet(2.2, -1.6, 2, 1.2); groundHelmet(.9, -1.9, 1, 2.2, -.4); const C1 = muerto('soldadoD2d', 1.2, 1.2, -.6, 1, 1.9, 1.3), C2 = muerto('soldadoE2d', 2.4, -.8, -.4, 1, 3.0, -.5);
  const A = leaner(t, .85, -.55, .55, .75, 5, 'soldadoD2d'), Bq = t > 1.3 ? leaner(t - 1.3, .85, -.9, .45, 1.25, 6, 'soldadoE2d') : [Pj('soldadoE2d', -.9, 1.25, 'sudor', 'reposo', {}, { life: { seed: 6, look: [.7, 0] } }), ''];
  const L = [A[0], Bq[0], Pj('sargento2d', -.75, .3, 'sudor', 'cruzado', {}, { life: { seed: 2, look: [.7, -.1] } }), C1, C2]; return out(L, A[1] + Bq[1]); });
// 10 · «se llevaron un tiro antes de poder ni apuntar.» — como la ref. (7,2–7,9): a ras de los adoquines, la cuenta en tiza y el monigote en el muro,
// cascos agujereados por todo el suelo y las ráfagas que siguen mordiendo el borde de arriba
const H10 = [[.25, -1.1, 2.55, 18], [.75, -.35, 2.45, 16], [1.3, -1.8, 2.7, 18], [1.85, -.8, 2.8, 16], [2.4, -.25, 2.35, 18]];
SCN80('p10', t => ({ dolly: .2, orbit: .1, shake: shk(t, H10, .015) }), (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(.6, .42, -3.9), V3(-1.7, 1.55, -.4), 50); const T0 = P3b(-1.9, 2.2, -.33), s = T0.s;
  const marks = [...Array(9)].map((_, i) => `<path d="M${(T0.x - i * 24 * s * 4).toFixed(0)},${T0.y.toFixed(0)} l${(i === 4 ? -140 * s * 4 : 0).toFixed(0)},${(100 * s * 4).toFixed(0)}" stroke="#f4ecd8" stroke-width="${(8 * s * 4).toFixed(1)}" stroke-linecap="round"/>`).join('');
  const st = P3b(-2.45, 2.25, -.33), q = st.s * 4;
  const fig = `<g stroke="#f4ecd8" stroke-width="${(7 * q).toFixed(1)}" fill="none" stroke-linecap="round"><circle cx="${st.x.toFixed(0)}" cy="${st.y.toFixed(0)}" r="${(14 * q).toFixed(0)}"/><path d="M${st.x.toFixed(0)},${(st.y + 14 * q).toFixed(0)} l0,${(50 * q).toFixed(0)} m-${(24 * q).toFixed(0)},-${(30 * q).toFixed(0)} l${(48 * q).toFixed(0)},0 m-${(24 * q).toFixed(0)},${(30 * q).toFixed(0)} l-${(20 * q).toFixed(0)},${(40 * q).toFixed(0)} m${(20 * q).toFixed(0)},-${(40 * q).toFixed(0)} l${(20 * q).toFixed(0)},${(40 * q).toFixed(0)}"/></g>`;
  [[-1.2, -1.0, .3], [-.6, -1.5, 1.5], [-1.6, -1.9, 2.6], [-.2, -1.1, 4], [-1.0, -2.3, 5], [-.1, -2.0, 3.3], [-.5, -2.7, .9], [-.05, -3.05, 2.0], [-.75, -3.2, 4.4], [-1.3, -2.8, 5.5]].forEach(([x, z, r], i) => groundHelmet(x, z, 1 + i % 2, r));
  const L = [muerto('soldadoE2d', .55, -1.3, .9, -.2), muerto('soldadoD2d', .75, -2.4, .9, .3)];
  return out(L, marks + fig + hits(H10, t, -.33, -1, 61)); });
// 11 · «Y lo único que le contesta es: yo no voy a asomarme.» — como la ref. (8,1–8,8): los dos; él lo dice tan tranquilo y el sargento se queda de piedra
SCN80('p11', { dolly: .15, orbit: .12 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-5.2, 1.35, 6.4), V3(-4.98, 1.2, 1.4), 35);
  window.LIFEX = { soldado2d: { seed: 1, talk: TALK_SOL2, look: [.6, -.1] }, sargento2d: { seed: 2, look: [-.7, 0] } };
  const L = [Pj('soldado2d', -5.4, 1.45, 'confiado', SOLR)]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  L.push(Pj('sargento2d', -4.55, 1.6, t < 2.1 ? 'enfadado' : 'platos', 'reposo', { rage: t < 2.1 ? 1 : 0 })); return out(L); });
// 12 · «Pero entonces la ametralladora empieza a comerse la pared» — las ráfagas abren agujeros encima de la escuadra
const H12 = [[1.0, -2.2, 2.5, 26], [1.45, -3.9, 2.9, 23], [1.85, -1.8, 2.6, 22], [2.2, -2.7, 2.2, 24], [2.55, -2.4, 3.3, 20], [2.85, -3.3, 2.65, 22], [3.15, -4.4, 2.4, 20]];
SCN80('p12', t => ({ dolly: .08, orbit: .06, shake: shk(t, H12, .025) }), (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(-.6, 1.7, 7.8), V3(-3.95, 1.5, .2), 40); const a = t > 1.0;
  const L = [Pj('soldadoB2d', -2.6, .75, a ? 'platos' : 'serio', a ? { L: { d: [150, -380], hand: 'open' }, R: { d: [150, -380], hand: 'open' } } : 'reposo'), Pj('sargento2d', -3.4, .8, a ? 'sudor' : 'serio', 'cruzado'),
    Pj('soldado2d', -4.3, .75, 'concentrado', SOLR)]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  L.push(Pj('soldadoC2d', -5.15, .8, a ? 'preocupado' : 'serio', a ? 'tapaBoca' : 'reposo')); return out(L, hits(H12, t, .32, 1, 21)); });
// 13 · «detrás de la que se esconden, ladrillo a ladrillo.» — como la ref. (9,8–11,0): pegados al muro; los ladrillos revientan hacia ellos uno a uno
// y a uno le da: cae al suelo
const H13 = [[.3, -2.0, 2.45, 22], [1.0, -2.9, 2.2, 20], [1.82, -1.65, 2.05, 24], [2.32, -2.55, 2.7, 20], [2.8, -3.3, 2.4, 22]];
SCN80('p13', t => ({ dolly: .2, orbit: .1, shake: shk(t, H13, .02) }), (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(.6, 1.75, 5.8), V3(-2.6, 1.3, .4), 40);
  const th = 2.36, hit = t > th, k = clamp((t - th) / .45), F = V3(-2.4, 0, .75);
  const g = Pj('soldadoB2d', -2.4, .75, hit ? (k < .5 ? 'platos' : 'ko') : t > .3 ? 'sudor' : 'serio', hit ? { L: { d: [-230, -330], hand: 'open' }, R: { d: [230, -360], hand: 'open' } } : 'reposo', hit ? { hat: null } : {}, { life: { seed: 3, look: [0, -.6] }, parcial: hit });
  const L = [hit ? layPj(g, F, EIO(k), -1, .5) : g, Pj('soldadoC2d', -3.2, .75, t > .3 ? 'preocupado' : 'serio', 'tapaBoca', {}, { life: { seed: 4, look: [.3, -.5] } }), Pj('sargento2d', -1.65, .75, t > .3 ? 'sudor' : 'serio', 'cruzado', {}, { life: { seed: 2, look: [-.4, -.5] } })];
  return out(L, hits(H13, t, .32, 1, 41)); });
// 14 · «Así que el sargento lleva a toda la escuadra» — como la ref. (11,0–12,0): el sargento hace la seña y arrancan agachados, pegados al muro, hacia la esquina
const sidle = (fn, x, z, face, t, seed, pose = 'encorvado') => Pj(fn, x, z, face, pose, {}, { life: { seed, look: [.8, 0] }, walk: { ph: t * 9 + seed, amp: .6 } });
SCN80('p14', { dolly: .1, pan: .25 }, (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(.4, 1.7, 7.6), V3(-3.8, 1.0, .5), 42); const go = clamp((t - .5) / .4), v = .3 * Math.max(0, t - .5);
  const L = [Pj('sargento2d', -2.85 + v, .8, 'serio', t < .5 ? { L: { d: [-10, 470] }, R: { d: [320, -420], hand: 'open', out: 'down' } } : 'encorvado', {}, { life: { seed: 2, look: [.8, 0] }, walk: go > 0 ? { ph: t * 9, amp: .6 * go } : null }),
    sidle('soldado2d', -3.45 + v, .8, 'concentrado', t, 1, SOLR)]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  L.push(sidle('soldadoC2d', -5.35 + v, .85, 'preocupado', t, 4), muerto('soldadoB2d', -4.4, 3.2, 1, .3, -2.6, 3.3)); return out(L); });
// 15 · «arrastrándose hasta la esquina.» — siguen agachados a lo largo del muro hasta la esquina (la ref. no los tumba: van encogidos, pegados al muro)
SCN80('p15', { dolly: .1, pan: .2 }, (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(1.2, 1.8, 8.0), V3(-2.3, .95, .5), 42); const v = .3 * t;
  const L = [sidle('sargento2d', -1.7 + v, .8, 'serio', t, 2), sidle('soldado2d', -2.5 + v, .8, 'concentrado', t, 1, SOLR)]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  L.push(sidle('soldadoC2d', -3.85 + v, .85, 'preocupado', t, 4)); return out(L); });
// ametrallador en su sillón tras los sacos (como el boceto 9), con opciones de cara y de taza
const gunner = (face, o = {}) => { const g = Pj('ametrallador2d', 6.0, -36.25, face, { L: o.L || { d: [-120, -300], prop: 'mug', ps: 1.0, front: 1, out: 'out' }, R: o.R || { d: [300, -60], hand: 'fist', prop: 'baton', ps: 1.6, front: 1 } }, { legs: null }, { life: { seed: 6, look: o.look || [-.5, .2] } }, .17);
  const cy = P3b(6.0, 1.15, -35.25).y; g[1] = `<defs><clipPath id="cb${CUR}"><rect width="1080" height="${cy.toFixed(0)}"/></clipPath></defs><g clip-path="url(#cb${CUR})">${g[1]}</g>`; return g; };
const nestProps = () => { const am = new THREE.Group(), bx = P3D.mesh(new THREE.BoxGeometry(.24, .2, .15), P3D.MAT.olive); am.add(bx); const lid = P3D.mesh(new THREE.BoxGeometry(.25, .03, .16), P3D.MAT.oliveD); lid.position.y = .11; am.add(lid); am.position.set(5.55, 1.27, -35.05); inScene(am);
  const MGp = window.MG3; MGp.updateMatrixWorld(true); const side = MGp.localToWorld(V3(.1, -.18, -.18)); const belt = new THREE.CatmullRomCurve3([side, V3((side.x + 5.5) / 2, side.y - .1, (side.z - 35.05) / 2), V3(5.5, 1.42, -35.05)]);
  for (let i = 0; i <= 16; i++) { const c = P3D.mesh(new THREE.CylinderGeometry(.012, .012, .06, 8), P3D.MAT.brass, false); c.position.copy(belt.getPoint(i / 16)); c.rotation.set(Math.PI / 2, 0, i * .2); inScene(c); }
  for (let i = 0; i < 10; i++) { const c = P3D.mesh(new THREE.CylinderGeometry(.01, .01, .045, 8), P3D.MAT.brass, false); c.position.set(4.9 + hs(i, 3) * 2.4, .03, -34.9 + hs(i, 4) * 1.3); c.rotation.set(Math.PI / 2, i, 0); inScene(c); }
  return MGp.localToWorld(V3(.72, .055, 0)); };
const steamFx = (P, T, n = 2, s = 1) => [...Array(n)].map((_, i) => { const ph = (T * .7 + i * .5) % 1; return `<path d="M${(P[0] - 10 + i * 18 + Math.sin(ph * 7) * 8).toFixed(0)},${(P[1] - 60 - ph * 50 * s).toFixed(0)} c-18,-26 18,-46 0,-80" stroke="#ffffff" stroke-width="${8 * s}" fill="none" stroke-linecap="round" opacity="${(.75 * Math.sin(ph * Math.PI)).toFixed(2)}"/>`; }).join('');
const mgWisp = (M0, T) => [0, 1, 2].map(i => { const ph = (T * .5 + i * .33) % 1; return `<path d="M${(M0.x + i * 10).toFixed(0)},${(M0.y - 10 - ph * 60).toFixed(0)} c-40,-50 40,-90 0,-150 c-34,-40 30,-80 4,-130" stroke="#f0eee8" stroke-width="${16 - i * 4}" fill="none" stroke-linecap="round" opacity="${((.85 - i * .2) * Math.sin(ph * Math.PI)).toFixed(2)}"/>`; }).join('');
// 16 · «Y al fondo de la calle,» — desde la esquina, la cámara vuela calle abajo hasta el nido
SCN80('p16', { dolly: .5 }, (t) => { setup(T_(), 'street', 'nido'); cam(V3(1.6, 1.9, -6.0), V3(6.0, 1.3, -36.3), 22); nestProps(); return out([gunner('confiado')]); });
// 17 · «el ametrallador está teniendo el día más fácil de su guerra.» — repantigado en su sillón, sorbo de café
SCN80('p17', { dolly: .16, orbit: .12 }, (t) => { setup(T_(), 'street', 'nido'); cam(V3(5.75, 2.6, -31.6), V3(5.55, 1.2, -36.4), 46); const M = nestProps();
  const sip = EIO((t - 1.0) / .4) * (1 - EIO((t - 2.3) / .4)), L = { d: [-120 - 60 * sip, -300 - 120 * sip], prop: 'mug', ps: 1.0, front: 1, out: 'out' }, fire = (t > .15 && t < .95) || (t > 2.6 && t < 3.3), fl = fire ? ((t * 11) % 1) : 1;
  const g = gunner(sip > .6 ? 'feliz' : 'confiado', { L }), mugP = lastPJ().hands[0] || [430, 900], M0 = P3b(M.x, M.y, M.z), S0 = P3b(6.0, 1.16, -35.9);
  return `<ellipse cx="${S0.x.toFixed(0)}" cy="${(S0.y + 20).toFixed(0)}" rx="${(260 * S0.s * 4).toFixed(0)}" ry="${(40 * S0.s * 4).toFixed(0)}" fill="#2a1a10" opacity=".28"/>` + out([g], mgWisp(M0, T_()) + (sip < .5 ? steamFx(mugP, T_()) : '') + (fire ? streak(M0, fl / .5, M0.s * .9) + spark2d(M0, fl / .6, M0.s * 1.6, 8, Math.floor(t * 11)) : '')); });   // como la ref. (12,8–13,8): dispara de vez en cuando sin soltar el café
// 18 · «Solo tiene que apuntar al borde de esa pared» — como la ref. (13,9–14,6): por encima de su hombro, apuntando a la esquina
SCN80('p18', { dolly: .14, pan: .3 }, (t) => { setup(T_(), 'street', 'nido'); window.CHR3.visible = false; cam(V3(D10.cx ?? 6.6, D10.cy ?? 2.2, D10.cz ?? -41), V3(D10.tx ?? 4.5, 1.0, -30), 40);
  const br = Math.sin(t * 1.8) * 8, x = D10.x ?? 0, y = (D10.y ?? 620) + br, k = D10.k ?? .62, bx = D10.bx ?? -60, by = D10.by ?? 800, bw = D10.bw ?? 390;
  const gm = `<g style="filter:brightness(.62) saturate(.85)"><g transform="translate(${x},${y}) scale(${k}) translate(-595,-775)">${ametralladorBack2d({ id: 'amb19' }).replace(/<path d="M430,1010[^>]*>/, '')}</g></g>`;
  const tufts = [0, 1, 2].flatMap(r => [0, 1, 2].map(c => `<circle cx="${bx + 80 + c * (bw - 140) / 2 + (r % 2) * 30}" cy="${by + 150 + r * 190}" r="9" fill="#3a1410"/>`)).join('');
  const chair = `<defs><linearGradient id="ch19" x1="0" x2="1"><stop offset="0" stop-color="#4a1a14"/><stop offset=".7" stop-color="#6e2620"/><stop offset="1" stop-color="#5a1e18"/></linearGradient></defs>`
    + `<path d="M${bx},${by + 60} Q${bx},${by} ${bx + 60},${by} L${bx + bw - 60},${by} Q${bx + bw},${by} ${bx + bw},${by + 60} L${bx + bw + 10},2000 L${bx - 10},2000 Z" fill="url(#ch19)" stroke="#1a1012" stroke-width="14" stroke-linejoin="round"/>`
    + `<path d="M${bx + 30},${by + 26} L${bx + bw - 40},${by + 26}" stroke="#a04a3a" stroke-width="8" stroke-linecap="round" opacity=".6"/>` + tufts;
  return gm + chair; });
// 19 · «y esperar a que salga una cabeza.» — como la ref. (14,8–15,4): su punto de vista, clavado en el borde del muro; al final asoma un casco en un palo
SCN80('p19', { dolly: .1, orbit: .06 }, (t, D) => { setup(T_(), 'street', 'nido'); const M3 = window.MG3, a = (1 - EO(t / 1.6)) * .09; M3.rotateY(a * Math.cos(t * 2.4)); M3.rotateZ(a * .4 * Math.sin(t * 2.4)); M3.updateMatrixWorld(true);
  const z = 1 - .1 * t / D; cam(M3.localToWorld(V3(-.86 * z, .3, .07)), M3.localToWorld(V3(5, -.62, .05)), 36 - 4 * t / D);
  const pk = EO((t - (D - .75)) / .35); if (pk > 0) { const Q = V3(-.25 + .35 * pk, 2.35 + .15 * pk, .3), P0 = V3(-.6, 1.2, .5), st = P3D.stick(P0.distanceTo(Q)); st.position.copy(P0).add(Q).multiplyScalar(.5); st.quaternion.setFromUnitVectors(V3(0, 1, 0), Q.clone().sub(P0).normalize()); inScene(st);
    const h = P3D.helmet(P3D.MAT.olive, 0); h.position.copy(Q).add(V3(0, .05, 0)); h.rotation.z = -.3; h.scale.multiplyScalar(1.6); inScene(h); } return ''; });
// 20 · «Así que el sargento saca su casco por fuera de los ladrillos» — sin casco, lo sube en un palo y lo va sacando por la esquina
SCN80('p20', { dolly: .09, orbit: .12 }, (t, D) => { setup(T_(), 'street', 'calleTensa'); cam(V3(-2.3, 1.45, 6.3), V3(-.6, 1.8, -.4), 38);
  const L = [Pj('sargento2d', -.55, .9, 'sudor', { R: { d: [260, -300], hand: 'fist', out: 'down', front: 1 }, L: { d: [180, -200], hand: 'fist', out: 'down', front: 1 } }, { hat: null }, { life: { seed: 2, look: [.7, -.4] } })], e = lastPJ(), A = e.hands[1] || e.hands[0];
  const o_ = EIO((t - .15) / (D - .3)), P = P3D.atScreen(A[0], A[1], e.d - .08), Q = V3(-.5 + 1.1 * o_, 2.05 + .55 * o_, .02 + .05 * Math.sin(t * 9) * (1 - o_)), st = P3D.stick(P.distanceTo(Q));
  st.position.copy(P).add(Q).multiplyScalar(.5); st.quaternion.setFromUnitVectors(V3(0, 1, 0), Q.clone().sub(P).normalize()); P3D.front(st);
  const h = P3D.helmet(P3D.MAT.olive, 0); h.position.copy(Q).add(V3(0, .05, 0)); h.rotation.z = -.3; P3D.front(h); return out(L); });
// 21 · «en un palo y vuelve con» — le dan al casco (animación del palo, el impacto cae en «palo»)
SCN80('p21', { off: .55 }, (t) => { const v = ANIM.palo(t + .24); (window.__PJ2 || []).forEach(q => q.parcial = true); return v; });   // el palo sale del cuadro hacia la esquina a propósito
// 22 · «un agujero de lado a lado.» — el casco vuelve agujereado por los dos lados, humeando; el sargento con los ojos como platos
SCN80('p22', { dolly: .22, orbit: .08 }, (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(-1.6, 1.55, 3.1), V3(-1.3, 1.38, .6), 32);
  return out([Pj('sargento2d', -1.3, .9, 'platos', 'reposo', { hat: cascoAgujero }, { life: { seed: 2, look: [0, -.6] }, parcial: true })]); });
// 23 · «Entonces, el del fusil doblado se desliza» — de espaldas al muro, se desliza de lado hasta la esquina
SCN80('p23', { dolly: .08 }, (t, D) => { setup(T_(), 'street', 'calle'); const x = -1.9 + 1.4 * EIO(t / (D - .1)); cam(V3(-.3 + .25 * t / D, 1.3, 6.8), V3(-1.25 + .25 * t / D, 1.15, 0), 36);
  const L = [Pj('soldado2d', x, .75, 'concentrado', SOLR, {}, { life: { seed: 1, look: [.7, 0] }, walk: t < D - .2 ? { ph: t * 9, amp: .45 } : null })]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  return out(L); });
// 24 · «hasta el mismísimo borde de la pared.» — pegado al borde; la plaza asoma a la derecha
SCN80('p24', { dolly: .16, orbit: .2 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(.75, 1.4, 3.4), V3(-.45, 1.25, .5), 32);
  const L = [Pj('soldado2d', -.5, .75, 'confiado', SOLR, {}, { life: { seed: 1, look: [.75, 0] } })]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 }); return out(L); });
// 25 · «Verás, el cañón de un fusil es solo un tubo,» — en el papel: la boca del cañón de frente, girando despacio
SCN80('p25', { dolly: .25 }, (t) => { setup(T_(), 'garden', 'papel'); W.site('none'); const K = 3, ax = .62;
  const r = P3D.rifle({ bend: 0, dark: 1, sling: false }); r.scale.setScalar(K); r.position.set(2000.0, ax - .03 * K, 2.4 - .935 * K); r.rotation.y = -Math.PI / 2 + 1.25 * (1 - EIO(t / 2.2)); r.rotateX(t * .2); r.userData.lug.visible = false; inScene(r);
  cam(V3(2000.08, ax + .025, 2.82), V3(2000.0, ax - .035, 2.4), 40); const pp = W2.scene.getObjectByName('paper'); if (pp) pp.children[2].visible = false; return ''; });
// manguera del jardín (boceto 16) con la punta que se mueve: el agua sale siempre hacia donde apunta
const hoseShot = (t, c, swing) => { setup(T_(), 'garden', 'jardin'); cam(...c); const sw = swing ? Math.sin(t * 3.4) : 0;
  const L = [Pj('civil2d', 999.4, -1.4, 'picaro', { L: { d: [-120, 80], hand: 'fist', out: 'down', front: 1 }, R: { d: [260, 200 - 230 * sw], hand: 'fist', out: 'down', front: 1 } }, {}, { life: { seed: 7 } })], e = lastPJ(), [A, Bh] = e.hands;
  const a = P3D.atScreen(A[0], A[1], e.d - .1), b = P3D.atScreen(Bh[0], Bh[1], e.d - .1);
  const pts = [[998.5, .03, -.2], [998.8, .05, -.6], [a.x - .1, a.y - .3, a.z + .05], [a.x, a.y, a.z], [(a.x + b.x) / 2, Math.min(a.y, b.y) - .12, (a.z + b.z) / 2 + .14], [b.x, b.y, b.z], [b.x + .1, b.y + .01 + .08 * sw, b.z + .03]];
  { const HC = new THREE.CatmullRomCurve3(pts.map(p => V3(...p)), false, 'centripetal'); window.HOSEM = window.HOSEM || P3D.toon('#46b04e', { mid: '#2e8a3a', dark: '#175a26', sP: 60, sT: .5 }); P3D.front(P3D.inkMesh(new THREE.TubeGeometry(HC, 140, .026, 14, false), HOSEM)); }
  P3D.front(P3D.water([b.x + .12, b.y + .01 + .08 * sw, b.z + .03], [.9, .25 + .7 * sw, .35], 46, 2.6, 4)); return out(L); };
// 26 · «como una manguera.»
SCN80('p26', { dolly: .18, orbit: .1 }, (t) => hoseShot(t, [V3(999.9, 1.3, 3.0), V3(999.6, 1.1, -2.2), 36], false));
// 27 · «Así que puedes doblarlo como quieras» — dobla la manguera arriba y abajo y el chorro la sigue
SCN80('p27', { dolly: .12, orbit: -.16 }, (t) => hoseShot(t, [V3(1000.4, 1.25, 2.4), V3(999.7, 1.1, -1.6), 36], true));
// 28 · «y la bala sigue saliendo hacia donde apunte la punta.» — corte del cañón doblado: la bala recorre la curva y sale por la punta
SCN80('p28', { dolly: .3, orbit: .15 }, (t, D) => { setup(T_(), 'garden', 'papel'); W.site('none'); cam(V3(2000.02, .63, 1.95), V3(2000.02, .58, 0), 36);
  const r = P3D.rifle({ bend: 1, mirror: 1, up: 1, cut: 1, dark: 1, sling: false, at: .44, len: .62, cutR: 2.6 }); r.position.set(1999.8, .57, 0); const mi = r.getObjectByName('mirror'); mi.scale.setScalar(.5); mi.position.set(.44 - .1 - .235, .03 + .032, 0); mi.userData.head.rotation.y = 0; inScene(r);
  const pp = W2.scene.getObjectByName('paper'); if (pp) pp.children[2].visible = false; r.updateMatrixWorld(true);
  const bar = r.userData.barrel, path = bar.geometry.parameters.path; let u0 = 0, best = 9; for (let i = 0; i <= 100; i++) { const q = path.getPointAt(i / 100), dd = Math.abs(q.x - .2) + Math.abs(q.y - .03); if (dd < best) { best = dd; u0 = i / 100; } }
  const k = clamp((t - .35) / 1.9), u = u0 + (1 - u0) * EIO(k), pos = bar.localToWorld(path.getPointAt(u)), tan = path.getTangentAt(u).transformDirection(bar.matrixWorld);
  const ex = Math.max(0, t - 2.25); if (ex > 0) pos.addScaledVector(tan, ex * .55);
  const bl = new THREE.Group(), bm = new THREE.MeshBasicMaterial({ color: '#d9a43a' }), body = new THREE.Mesh(new THREE.CylinderGeometry(.0085, .0085, .02, 20), bm); body.rotation.z = Math.PI / 2; bl.add(body);
  const nose = new THREE.Mesh(new THREE.SphereGeometry(.0085, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#f0c860' })); nose.rotation.z = -Math.PI / 2; nose.position.x = .01; nose.scale.y = 1.8; bl.add(nose);
  const tc = document.createElement('canvas'); tc.width = 256; tc.height = 32; const tg = tc.getContext('2d'), gr = tg.createLinearGradient(0, 0, 256, 0); gr.addColorStop(0, 'rgba(255,220,80,0)'); gr.addColorStop(1, 'rgba(255,240,140,1)'); tg.fillStyle = gr; tg.beginPath(); tg.ellipse(128, 16, 128, 9, 0, 0, 7); tg.fill();
  const tr = new THREE.Mesh(new THREE.PlaneGeometry(.12, .014), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(tc), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); tr.position.x = -.07; tr.visible = k > 0; bl.add(tr);
  bl.position.copy(pos).add(V3(0, 0, .001)); bl.quaternion.setFromUnitVectors(V3(1, 0, 0), tan); bl.scale.setScalar(1.25); inScene(bl);
  let arr = ''; if (ex > 0) { const tip = bar.localToWorld(path.getPointAt(1)), A0 = P3b(tip.x, tip.y, tip.z), A1 = P3b(tip.x + tan.x * .22, tip.y + tan.y * .22, tip.z + tan.z * .22), k2 = EO(ex / .5), x2 = A0.x + (A1.x - A0.x) * k2, y2 = A0.y + (A1.y - A0.y) * k2, an = Math.atan2(y2 - A0.y, x2 - A0.x) * 180 / Math.PI;
    arr = `<path d="M${A0.x.toFixed(0)},${A0.y.toFixed(0)} L${x2.toFixed(0)},${y2.toFixed(0)}" stroke="#e0281e" stroke-width="12" stroke-dasharray="26 18" stroke-linecap="round"/><path d="M0,-26 L40,0 L0,26Z" fill="#e0281e" transform="translate(${x2.toFixed(0)},${y2.toFixed(0)}) rotate(${an.toFixed(0)})"/>`; }
  return arr; });   // flecha roja discontinua desde la punta, como la ref.
// 29 · «Así que lo único que asoma por fuera de los ladrillos» — desde la plaza, a ras de suelo: la punta va asomando por la esquina
SCN80('p29', { dolly: .1, orbit: .1 }, (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(D18.cx ?? 1.7, D18.cy ?? .6, D18.cz ?? -1.7), V3(D18.tx ?? 0, D18.ty ?? 1.25, D18.tz ?? .25), 40);
  const r = P3D.rifle({ bend: 1, mirror: 1, side: 1, fat: 1.7 }); r.position.set((D18.rx ?? -.44) - .55 * (1 - EO((t - .2) / 1.5)), D18.ry ?? 1.3, D18.rz ?? .4); r.scale.setScalar(.9); inScene(r); return ''; });
// 30 · «es la punta del cañón.» — más cerca: la punta y el espejito, nada más
SCN80('p30', { dolly: .2, orbit: -.12 }, (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(1.05, .95, -.95), V3(-.05, 1.3, .3), 36);
  const r = P3D.rifle({ bend: 1, mirror: 1, side: 1, fat: 1.7 }); r.position.set(D18.rx ?? -.5, D18.ry ?? 1.3, D18.rz ?? .4); r.scale.setScalar(.9); inScene(r); return ''; });
// 31 · «Y en el espejito se ve al ametrallador,» — el reflejo de verdad: el nido al fondo de la plaza
SCN80('p31', null, (t, D) => { setup(T_(), 'street', 'calle'); const k = t / D; return mirrorShot({ cm: [.07 + .05 * k, 1.46 + .02 * k, .02 + .1 * (1 - k)] }); });
// 32 · «todavía esperando una cabeza.» — como la ref. (25,9–26,3): dentro del espejo, el nido al fondo de la plaza y el ametrallador esperando (imagen girada, es un reflejo)
SCN80('p32', { dolly: .1, pan: .2 }, (t) => { setup(T_(), 'street', 'nido'); window.MIRRORED = 1; cam(V3(.35, 1.5, -1.2), V3(6.0, 1.35, -36.3), 11); nestProps();
  const g = gunner('aburrido', { look: [-.6, .15] }); return out([g], `<path d="M-60,-40 C200,600 210,1400 -60,1980" stroke="#e8ecf0" stroke-width="70" fill="none"/><path d="M-60,-40 C200,600 210,1400 -60,1980" stroke="#1a1a22" stroke-width="10" fill="none" transform="translate(38,0)"/>`); });
// 33 · «Así que aprieta el gatillo y» — el disparo desde la esquina (animación del disparo; el tiro cae en «gatillo»)
SCN80('p33', { dolly: .14 }, (t) => ANIM.disparo(t + .09));
// 34 · «la bala le da al enemigo justo en la cabeza.» — el impacto: el casco salta y el sillón vuelca con él dentro
SCN80('p34', { dolly: .22 }, (t) => { const s = ANIM.impacto(Math.max(0, (t - .3) * .8)); if (t > .75) (window.__PJ2 || []).forEach(q => q.parcial = true); return s; });   // al caer, el dibujo va girado con el sillón: la cabeza real no es la del dibujo sin girar
