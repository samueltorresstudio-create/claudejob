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
  const fl = ''; { const f2 = document.getElementById('fx2'); if (f2) f2.innerHTML = ''; } ['gl', 'gl2', 'fx', 'fx2'].forEach(id => { const e = document.getElementById(id); if (e) e.style.transform = fl; }); window.MIRRORED = 0; };
// v3 (05-12, «dura 1:24, quiero 60–70 s» y «la cámara se mueve demasiado lenta»): la voz va acortada (acortar80.py) y cada plano
// recibe su tiempo «largo» por la tabla TMAP (así cada acción sigue cayendo en su palabra, solo que más deprisa); los movimientos de cámara, ×1,5.
const CAMK = 1.5, CAMS = ['dolly', 'orbit', 'pan', 'rise', 'zoom'];
const tOld = (name, t) => { const M = (window.TMAP || {})[name]; if (!M) return null; const f = t / M.dt, i = Math.max(0, Math.min(M.v.length - 2, Math.floor(f))), q = Math.min(1, Math.max(0, f - i));
  return { t: M.v[i] + (M.v[i + 1] - M.v[i]) * q, D: M.Do, T: M.o0 }; };
const SCN80 = (name, cx, fn) => { S[name] = (t, D, B) => { const TN = window.__T, O = tOld(name, t); if (O) { t = O.t; D = O.D; window.__T = O.T + O.t; }
  RESET80(); CUR = name; PJN = 0; window.__PJ2 = []; P3D.clearFront(); clearScene(); window.LIFEX = {};
  const k = clamp(t / D); window.CAMX = cx ? Object.assign({ k: k * .75 + ss(k) * .25 }, typeof cx === 'function' ? cx(t, D) : cx) : null;
  if (window.CAMX) CAMS.forEach(n => { if (window.CAMX[n]) window.CAMX[n] *= (window.CAMX.camk ?? CAMK); });
  let svg = ''; try { svg = fn(t, D, B) || ''; } finally { window.CAMX = null; window.__T = TN; } if (window.MIRRORED) ['gl', 'gl2', 'fx', 'fx2'].forEach(id => { const e = document.getElementById(id); if (e) e.style.transform = 'scaleX(-1)'; }); W.render(); P3D.renderFront(); return svg; }; };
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
const muerto = (fn, x, z, dx, dz, hx, hz) => { { const a = W.proj(V3(x, 0, z)), b = W.proj(V3(x + dx * 1.7, 0, z + dz * 1.7)), off = p => !p.ok || p.x < -500 || p.x > 1580 || p.y < -400 || p.y > 2400;
    if (off(a) && off(b)) { if (hx !== undefined) groundHelmet(hx, hz, 1, hz * 3); return [V3(x, 0, z), '']; } }   /* fuera de cuadro o detrás de la cámara: no se dibuja (sus filtros gigantes tumbaban Chromium) */
  const r = Pj(fn, x, z, 'ko', { L: { d: [-230, -300], hand: 'open' }, R: { d: [230, -330], hand: 'open' } }, { hat: null }, { life: false, parcial: true });
  if (hx !== undefined) groundHelmet(hx, hz, 1, hz * 3); return layPj(r, V3(x, 0, z), 1, dx, dz); };
// polvo del ladrillo (no círculos con borde): manchas blandas que se abren y suben
const dustB = (x, y, r, k, seed = 1, col = '216,196,168') => { if (k <= 0 || k >= 1) return ''; r = Math.min(r, 420); const gid = 'dsg' + col.replace(/,/g, '_'); let o = `<defs><radialGradient id="${gid}"><stop offset="0" stop-color="rgb(${col})" stop-opacity="1"/><stop offset=".55" stop-color="rgb(${col})" stop-opacity=".7"/><stop offset="1" stop-color="rgb(${col})" stop-opacity="0"/></radialGradient></defs>`;   /* 05-12: degradado en vez de feGaussianBlur (el desenfoque de muchas nubes tumbaba Chromium: «Target crashed») */
  for (let i = 0; i < 7; i++) { const a = hs(i, seed) * 6.28, d = r * (.2 + .8 * EO(k)) * (.4 + hs(i, seed + 1) * .6), rr = r * (.35 + .3 * hs(i, seed + 2)) * (.6 + .8 * EO(k)) * 1.35;
  o += `<circle cx="${(x + Math.cos(a) * d).toFixed(0)}" cy="${(y + Math.sin(a) * d * .6 - r * .5 * k).toFixed(0)}" r="${rr.toFixed(0)}" fill="url(#${gid})" opacity="${(.6 * (1 - k) * (1 - k)).toFixed(2)}"/>`; } return o; };
// fusil con el cañón doblado HACIA ABAJO (p01–p06, «hasta que apuntó al suelo»): como el primer plano del espejo (boceto 5), en la mano del soldado
const heldDown = (bend, o = {}) => { const e = lastPJ(), hL = e.hands[0], hR = e.hands[1] || e.hands[0], A = P3D.atScreen(hL[0], hL[1], e.d - .1), Bp = P3D.atScreen(hR[0], hR[1], e.d - .1);
  A.z += o.dz ?? .22; const dir = A.clone().sub(Bp), len = dir.length(); dir.normalize(); const xa = o.xa ?? .38, xb = o.xb ?? -.04, K = clamp(len / (xa - xb), .5, 1.0);
  const r = P3D.rifle({ bend, fat: 1.7, mirror: o.mirror }); r.quaternion.setFromUnitVectors(V3(1, 0, 0), dir); r.scale.set(K, K * 1.3, K * 1.45); r.position.copy(Bp).addScaledVector(dir, -xb * K); if (o.drop) { r.position.y += o.drop; r.rotateZ(o.spin || 0); } P3D.front(r); return r; };

// 1 · «Dobló el cañón de un fusil nuevecito,» — v3 (05-12, el usuario: «que lo doble él solo, no que se doble mágicamente, y que ponga
// cara de hacer fuerza»): fusil recto a la cadera (mismo sitio que en p02); la mano izquierda agarra la punta del cañón y la empuja hacia
// abajo en tres empujones: tiembla, se pone rojo, dientes apretados, ojos «> <», vena y gotas de sudor. El cañón se dobla SIGUIENDO
// la mano (la mano se coloca en la punta en cada fotograma). Al acabar suelta, resopla y pone la cara chula de la referencia.
const fist2d = (x, y, s, ang = 0) => `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${ang.toFixed(1)}) scale(${s.toFixed(3)})"><path d="M-30,-22 C-30,-40 30,-40 32,-20 L34,16 C34,34 -28,36 -30,18Z" fill="#fbfaf6" stroke="#1c1c34" stroke-width="9" stroke-linejoin="round"/><path d="M-14,-30 L-14,-8 M2,-31 L2,-8 M18,-29 L18,-8" stroke="#1c1c34" stroke-width="6" stroke-linecap="round"/></g>`;
SCN80('p01', { dolly: .12 }, (t, D) => { setup(T_(), 'street', 'calle'); const Q = window.D01 || {};
  // COPIA de la ref. (grabación 27,9–29,1 s + 0,0 s): contrapicado contra el cielo, lanza el fusil, gira en el aire y lo coge;
  // lo sujeta por las dos puntas a la altura del pecho, levanta la rodilla, lo apoya encima y se echa hacia delante empujando
  // las dos puntas hacia abajo: el cañón se dobla por la rodilla. Cara de la ref.: ojos de punto y dientes apretados en un cuadrado.
  const c1 = EIO((t - .72) / .45), F = V3(-4.85, 0, 1.5);
  cam(V3(-3.95 - .05 * c1, (Q.y0 ?? .32) + ((Q.y1 ?? .75) - (Q.y0 ?? .32)) * c1, (Q.z0 ?? 5.0) - ((Q.z0 ?? 5.0) - (Q.z1 ?? 5.6)) * c1), V3(-4.9, (Q.ty0 ?? 2.05) + ((Q.ty1 ?? .78) - (Q.ty0 ?? 2.05)) * c1, 1.4), (Q.f0 ?? 44) - ((Q.f0 ?? 44) - (Q.f1 ?? 40)) * c1);
  const tk = clamp((t - .2) / .56), toss = t > .2 && t < .76, up = clamp((t - .14) / .1) * (1 - clamp((t - .66) / .1));
  const knee = EIO((t - .9) / .28) * (1 - EIO((t - 2.42) / .25)), PU = [[1.22, 1.56], [1.68, 1.98], [2.06, 2.34]];
  const b = PU.reduce((a, [p, q]) => a + EIO((t - p) / (q - p)) / 3, 0), push = PU.some(([p, q]) => t > p - .06 && t < q), str = t > 1.1 && t < 2.42;
  const sh = str ? Math.sin(t * 47) * (push ? 8 : 3) : 0, face = t < 1.06 ? 'feliz' : str ? 'esfuerzo' : 'confiado', lean = (Q.lean ?? -16) * knee + (push ? -3 : 0);
  // la pierna delantera se dibuja aparte (coordenadas ya «subidas»: cadera 478,1500; suelo 2100) y va DELANTE del cuerpo, como en la ref.
  const kx = 474 - (Q.kx ?? 250) * knee, ky = 1800 - (Q.ky ?? 470) * knee, fxx = 470 - (Q.fx ?? 190) * knee, fyy = 2100 - (Q.fy ?? 430) * knee;
  const mods = { legs: knee > .01 ? 'M712,1880 L722,2100 M712,1880 L722,2100' : undefined }, lifeO = { seed: 1, look: t < .8 ? [0, -.9] : str ? [-.2, .3] : [.35, -.1] };
  // dónde va el fusil: dirección como en p02; el punto de doblado va del pecho (sujeto con las dos manos) a la rodilla
  PJN = 0; window.__PJ2 = []; Pj('soldado2d', F.x, F.z, 'serio', SOLR, mods, { life: false }); const e0 = lastPJ(), h0L = e0.hands[0], h0R = e0.hands[1];
  const A = P3D.atScreen(h0L[0], h0L[1], e0.d - .1), Bq = P3D.atScreen(h0R[0], h0R[1], e0.d - .1); A.z += .22; const dir = A.clone().sub(Bq), len = dir.length(); dir.normalize(); const K = clamp(len / .42, .5, 1);
  const ch = scr(F, 1.75, 600, Q.chy ?? 1430, false), kn = scr(F, 1.75, kx + 40, ky - 46, false), Pc = P3D.atScreen(ch.x, ch.y, e0.d - .1), Pk = P3D.atScreen(kn.x, kn.y, e0.d - .1);
  Pc.z += .1; Pk.z += .1; const Pb = Pc.clone().lerp(Pk, knee);
  const r = P3D.rifle({ bend: .02 + .98 * b, fat: 1.7 }), AT = r.userData.at || .52; r.quaternion.setFromUnitVectors(V3(1, 0, 0), dir); r.scale.set(K, K * 1.3, K * 1.45);
  r.position.copy(Pb).addScaledVector(dir, -AT * K); r.position.y += sh * .0008 + (push ? -.01 : 0);
  if (toss) { const hgt = 1.3 * Math.sin(Math.PI * tk); r.position.y += hgt; r.rotateZ(-Math.PI * 2 * EIO(tk)); r.position.addScaledVector(dir, .25 * Math.sin(Math.PI * tk)); }
  r.updateMatrixWorld(true);
  // manos: izquierda en el cañón cerca de la punta (empuja hacia abajo con él), derecha en la culata; se resuelven en pantalla en cada fotograma
  const pt = v => { const w = r.localToWorld(v); return P3b(w.x, w.y, w.z); }, TL = pt(r.userData.tip.clone().multiplyScalar(.92).add(V3(-.04, 0, 0))), TR = pt(V3(-.5, 0, 0));
  const arms = (aL, aR) => { const u = up, L0 = [120 + aL[0], 330 + aL[1]], R0 = [-60 + aR[0], 360 + aR[1]];
    return { L: { d: [L0[0] * (1 - u) + 40 * u, L0[1] * (1 - u) - 430 * u], hand: u > .5 ? 'open' : 'fist', out: 'down', front: 1 }, R: { d: [R0[0] * (1 - u) - 120 * u, R0[1] * (1 - u) - 430 * u], hand: u > .5 ? 'open' : 'fist', out: 'down', front: 1 }, body: { lean, sq: push ? .03 : 0, head: [sh * .4, push ? 8 : 0, 0] } }; };
  const pass = (aL, aR) => { PJN = 0; window.__PJ2 = []; const LL = [Pj('soldado2d', F.x, F.z, face, arms(aL, aR), mods, { life: lifeO })]; return [LL, lastPJ()]; };
  const H0 = pass([0, 0], [0, 0])[1].handsX, H1 = pass([100, 100], [100, 100])[1].handsX, J = i => [(H1[i][0] - H0[i][0]) / 100 || 1, (H1[i][1] - H0[i][1]) / 100 || 1];
  const jL = J(0), jR = J(1), aL = [(TL.x - H0[0][0]) / jL[0], (TL.y - H0[0][1]) / jL[1]], aR = [(TR.x - H0[1][0]) / jR[0], (TR.y - H0[1][1]) / jR[1]];
  const [L, e] = pass(aL, aR); P3D.front(r);
  const f2 = document.getElementById('fx2'), fs = e.head[2] / 375 * 1.7; if (f2 && up < .4 && !toss) f2.innerHTML = fist2d(e.handsX[0][0], e.handsX[0][1], fs, -20 - 60 * b) + fist2d(e.handsX[1][0], e.handsX[1][1], fs, 10);
  let fx = ''; if (knee > .01) { const P = (x, y) => scr(F, 1.75, x, y, false), h = P(478, 1500), k2 = P(kx, ky), f = P(fxx, fyy), w = 30 * h.s;
    fx += `<path d="M${h.x.toFixed(1)},${h.y.toFixed(1)} L${k2.x.toFixed(1)},${k2.y.toFixed(1)} L${f.x.toFixed(1)},${f.y.toFixed(1)}" stroke="#1c1c34" stroke-width="${(w + 12 * h.s).toFixed(1)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M${h.x.toFixed(1)},${h.y.toFixed(1)} L${k2.x.toFixed(1)},${k2.y.toFixed(1)} L${f.x.toFixed(1)},${f.y.toFixed(1)}" stroke="#261717" stroke-width="${w.toFixed(1)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`
      + `<ellipse cx="${(f.x - 22 * h.s).toFixed(1)}" cy="${(f.y + 6 * h.s).toFixed(1)}" rx="${(46 * h.s).toFixed(1)}" ry="${(22 * h.s).toFixed(1)}" fill="#1a1414"/>`; }
  if (str) { const H = e.head; fx += [0, 1, 2].map(i => { const a = -2.3 + i * .45, r0 = H[2] * 1.15, r1 = r0 + 40 + 14 * Math.sin(t * 40 + i); return `<path d="M${(H[0] + Math.cos(a) * r0).toFixed(0)},${(H[1] + Math.sin(a) * r0).toFixed(0)} L${(H[0] + Math.cos(a) * r1).toFixed(0)},${(H[1] + Math.sin(a) * r1).toFixed(0)}" stroke="#1c1c34" stroke-width="10" stroke-linecap="round"/>`; }).join(''); }
  if (Q.dbg) fx += `<circle cx="${kn.x}" cy="${kn.y}" r="14" fill="#0f0"/><circle cx="${ch.x}" cy="${ch.y}" r="14" fill="#f0f"/>`;
  return out(L, fx); });
// 2 · «hasta que apuntó al suelo.» — como la ref. (0,0–0,7): de pie junto al archivador, tan tranquilo, con el cañón doblado mirando al suelo
SCN80('p02', { dolly: .22, orbit: -.1 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-4.1, 1.2, 5.6), V3(-4.9, 1.0, 1.4), 36);
  const L = [Pj('soldado2d', -4.85, 1.5, 'confiado', SOLR, {}, { life: { seed: 1, look: [.35, -.1] } })]; heldDown(1); return out(L); });
// 3 · «Su sargento lo agarra del cuello y le suelta:» — el sargento entra y le agarra; el soldado da un respingo
SCN80('p03', { dolly: .16, orbit: .1 }, (t) => { setup(T_(), 'street', 'calle'); cam(V3(-4.6, 1.25, 6.6), V3(-4.95, 1.1, 1.3), 36);
  const tg = .72, sx = -3.75 + (-4.55 + 3.55) * EO(t / .6), jolt = t > tg ? Math.max(0, Math.exp(-(t - tg) * 6) * Math.sin((t - tg) * 22) * 26) : 0;
  const L = [Pj('soldado2d', -5.4, 1.45, t < tg ? 'concentrado' : 'dientes', SOLR, { jump: jolt }, { life: { seed: 1, look: t < tg ? [-.3, .5] : [.6, -.15] } })]; heldDown(1, window.HD || {});
  L.push(Pj('sargento2d', sx, 1.6, 'enfadado', null, { rage: 1 }, { act: [[0, 'reposo'], [tg - .25, GRAB, { dur: .25 }]], at: t, life: { seed: 2, look: [-.7, 0] }, parcial: t < .35, walk: t < .6 ? { ph: t * 11, amp: .7 * (1 - t / .6) } : null }));
  return out(L); });
// 4 · «¡Hay una ametralladora a la vuelta de esa esquina,» — inserto: las ráfagas revientan el muro junto a la esquina
// v3 (05-12) como la ref. (1,4–2,3): sigue el dos-planos (el sargento lo tiene agarrado y él sonríe con todos los dientes), luego el muro
// mordido por las balas y por último la esquina vista desde la calle: la ráfaga revienta el borde y salen ladrillos y trazadoras
const H04 = [[.86, -.9, 2.1, 24], [1.0, -1.45, 1.75, 20], [1.14, -.55, 1.55, 22], [1.3, -1.85, 2.35, 18]], B04 = [1.5, 1.72, 1.95];
SCN80('p04', t => t < .8 ? { dolly: .1, orbit: .06 } : t < 1.45 ? { dolly: .16, orbit: .1, shake: shk(t, H04) } : { dolly: .14, shake: shk(t, B04.map(b => [b]), .035) }, (t) => { setup(T_(), 'street', 'calle');
  if (t < .8) { cam(V3(-4.6, 1.25, 6.6), V3(-4.95, 1.1, 1.3), 36); window.LIFEX = { sargento2d: { seed: 2, talk: TALK_SAR, look: [-.7, 0] } };
    const L = [Pj('soldado2d', -5.4, 1.45, 'dientes', SOLR, {}, { life: { seed: 1, look: [.6, -.15] } })]; heldDown(1); L.push(Pj('sargento2d', -4.55, 1.6, 'enfadado', GRAB, { rage: 1 })); return out(L); }
  if (t < 1.45) { cam(V3(1.1, 1.8, -3.4), V3(-1.3, 1.95, -.1), 34); return hits(H04, t, -.32, -1, 11); }
  cam(V3(1.9, .85, -2.3), V3(-.1, 1.55, .1), 44); let fx = '';
  B04.forEach((b, i) => { const k = t - b; if (k < 0) return; const y = 1.3 + i * .35, C = P3b(-.02, y, -.05); burst(-.05, y, -.1, k, 90 + i * 9, -1, 12);
    fx += spark2d(C, k / .3, C.s * 5, 14, 90 + i) + dustB(C.x, C.y, 160 * C.s * 4, k / 1.0, 90 + i); });
  for (let i = 0; i < 5; i++) { const ph = (t * 3.2 + i * .21) % 1, A = P3b(3.5 - ph * 3.6, 1.2 + hs(i, 7) * .9, -2.4 + ph * 2.3), B = P3b(3.5 - ph * 3.6 + .5, 1.2 + hs(i, 7) * .9, -2.4 + ph * 2.3 - .3);
    fx += `<path d="M${A.x.toFixed(0)},${A.y.toFixed(0)} L${B.x.toFixed(0)},${B.y.toFixed(0)}" stroke="#ffe27a" stroke-width="7" stroke-linecap="round" opacity=".85"/>`; }
  return fx; });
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
// v3 (05-12) como la ref. (3,8–4,8): contrapicado a la altura de la cintura, el archivador de «RIFLES» detrás; él mira abajo y engancha el espejito
// con la mano (gira y encaja con un clic) y en el espejo aparece la cara morada del sargento; al «dice» levanta la vista y sonríe
SCN80('p07', { dolly: .12, orbit: -.12 }, (t) => { setup(T_(), 'street', 'calle'); const Q = window.D07 || {};
  cam(V3(Q.cx ?? -4.3, Q.cy ?? .8, Q.cz ?? 4.1), V3(Q.tx ?? -4.85, Q.ty ?? 1.3, Q.tz ?? 1.4), Q.f ?? 40);
  const tc = .7, k = EO((t - .2) / .5), sn = t > tc ? Math.exp(-(t - tc) * 9) * Math.sin((t - tc) * 40) * .1 : 0, say = t > 2.4;
  const L = [Pj('soldado2d', -4.6, 1.45, say ? 'sonrisa' : 'concentrado', { L: { d: [-150 + (1 - k) * 70, 160 - (1 - k) * 50], out: 'down', front: 1 }, R: { d: [-40, 210], out: 'down', front: 1 } }, { look: say ? [-22, -16] : [-24, 26] }, { life: { seed: 1 } })];
  const r = P3D.rifle({ bend: 1, mirror: 1 }); r.position.set(-4.48, 1.1, 1.8); r.rotation.y = Math.PI - .5; r.rotation.z = .04; const mi = r.getObjectByName('mirror'); mi.rotation.x = -.9 - (1 - k) * 2.0 + sn; P3D.front(r); r.updateMatrixWorld(true);
  mi.userData.head.lookAt(W.camera.position.clone().add(V3(.25, .1, 0))); mi.updateMatrixWorld(true); const mp = mi.userData.head.getWorldPosition(V3(0, 0, 0)), M = P3b(mp.x, mp.y, mp.z), R = .053 * M.s * 900;
  // la mano que lo engancha (va por encima del fusil) y se retira tras el clic
  const ho = EIO((t - tc - .15) / .35), f2 = document.getElementById('fx2'); if (f2 && ho < 1) f2.innerHTML += fist2d(M.x + 10 + 160 * ho, M.y + R * .9 + 60 * ho, R / 34 * 1.1, 15);
  // reflejo: el sargento morado, furioso, dentro del cristal
  const rf = EO((t - tc - .1) / .3); let refl = ''; if (rf > 0) { const fr = R * .78; refl = `<defs><clipPath id="mr07"><circle cx="${M.x.toFixed(1)}" cy="${M.y.toFixed(1)}" r="${(R * .92).toFixed(1)}"/></clipPath></defs><g clip-path="url(#mr07)" opacity="${rf.toFixed(2)}">`
    + `<circle cx="${M.x.toFixed(1)}" cy="${M.y.toFixed(1)}" r="${R.toFixed(1)}" fill="#c9b79a"/><g transform="translate(${M.x.toFixed(1)},${(M.y + fr * .15).toFixed(1)}) scale(${(fr / 100).toFixed(3)})">`
    + `<path d="M-95,-30 C-95,-110 95,-110 95,-30 L98,-20 L-98,-20Z" fill="#5f7034" stroke="#1c1c34" stroke-width="9"/><circle r="78" cy="20" fill="#9a58cc" stroke="#1c1c34" stroke-width="9"/>`
    + `<path d="M-50,-8 L-14,8 M50,-8 L14,8" stroke="#1c1c34" stroke-width="12" stroke-linecap="round"/><circle cx="-26" cy="18" r="7" fill="#1c1c34"/><circle cx="26" cy="18" r="7" fill="#1c1c34"/>`
    + `<path d="M-46,42 Q0,22 46,42 L40,54 Q0,40 -40,54Z" fill="#5a3a22"/><rect x="-26" y="56" width="52" height="20" rx="4" fill="#fff" stroke="#1c1c34" stroke-width="6"/></g></g>`; }
  if (f2 && refl) f2.innerHTML = refl + f2.innerHTML;   // por encima del fusil 3D (gl2): si no, el cristal lo tapa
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
// 12 · «Pero entonces la ametralladora empieza a comerse la pared» — v3 como la ref. (8,8–9,9): plano en diagonal a lo largo del muro, la escuadra
// en fila pegada a los ladrillos y las ráfagas reventando el muro por encima de sus cabezas
const H12 = [[1.0, -2.9, 2.55, 30], [1.45, -4.2, 2.85, 26], [1.85, -2.2, 2.4, 26], [2.2, -3.6, 2.2, 28], [2.55, -4.9, 2.6, 24], [2.85, -3.0, 2.9, 26], [3.15, -2.5, 2.1, 24]];
const wallCam = (t, Q, z0) => { const c = window.D12 || {}; cam(V3((c.cx ?? -7.6) + t * .12, c.cy ?? 1.9, (c.cz ?? 3.4) - t * .05 + z0), V3((c.tx ?? -2.6) + t * .12, c.ty ?? 1.45, c.tz ?? .4), c.f ?? 46); };
const LINE = { sargento2d: -2.2, soldado2d: -3.0, soldadoC2d: -3.7, soldadoB2d: -4.5 }, ZL = .62;
SCN80('p12', t => ({ dolly: .1, shake: shk(t, H12, .025) }), (t) => { setup(T_(), 'street', 'calleTensa'); wallCam(t, {}, 0); const a = t > 1.0;
  const L = [Pj('sargento2d', LINE.sargento2d, ZL, a ? 'sudor' : 'serio', 'cruzado', {}, { life: { seed: 2, look: [-.3, -.6] } }), Pj('soldado2d', LINE.soldado2d, ZL, 'concentrado', SOLR, {}, { life: { seed: 1, look: [.2, .2] } })];
  holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  L.push(Pj('soldadoC2d', LINE.soldadoC2d, ZL, a ? 'preocupado' : 'serio', a ? 'tapaBoca' : 'reposo', {}, { life: { seed: 4, look: [.3, -.5] } }),
    Pj('soldadoB2d', LINE.soldadoB2d, ZL, a ? 'platos' : 'serio', a ? { L: { d: [150, -380], hand: 'open' }, R: { d: [150, -380], hand: 'open' } } : 'reposo', {}, { life: { seed: 3, look: [.2, -.6] } }));
  return out(L, hits(H12, t, .32, 1, 21)); });
// 13 · «detrás de la que se esconden, ladrillo a ladrillo.» — como la ref. (9,8–11,0): mismo plano diagonal más cerca; los ladrillos revientan
// uno a uno y al último de la fila le da: cae de espaldas hacia nosotros
const H13 = [[.3, -2.6, 2.45, 28], [1.0, -3.5, 2.2, 26], [1.82, -2.1, 2.05, 28], [2.32, -4.45, 2.0, 26], [2.8, -3.2, 2.5, 26]];
SCN80('p13', t => ({ dolly: .18, shake: shk(t, H13, .02) }), (t) => { setup(T_(), 'street', 'calleTensa'); wallCam(t + 3.4, {}, 0);
  const th = 2.36, hit = t > th, k = clamp((t - th) / .45), F = V3(LINE.soldadoB2d, 0, ZL);
  const g = Pj('soldadoB2d', LINE.soldadoB2d, ZL, hit ? (k < .5 ? 'platos' : 'ko') : t > .3 ? 'sudor' : 'serio', hit ? { L: { d: [-230, -330], hand: 'open' }, R: { d: [230, -360], hand: 'open' } } : 'reposo', hit ? { hat: null } : {}, { life: { seed: 3, look: [0, -.6] }, parcial: hit });
  const L = [Pj('sargento2d', LINE.sargento2d, ZL, t > .3 ? 'sudor' : 'serio', 'cruzado', {}, { life: { seed: 2, look: [-.4, -.5] } }), Pj('soldado2d', LINE.soldado2d, ZL, 'concentrado', SOLR, {}, { life: { seed: 1, look: [.2, .2] } })];
  holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  L.push(Pj('soldadoC2d', LINE.soldadoC2d, ZL, t > .3 ? 'preocupado' : 'serio', 'tapaBoca', {}, { life: { seed: 4, look: [.3, -.5] } }), hit ? layPj(g, F, EIO(k), -1, .9) : g);
  if (hit) { const w = t - th, hf = P3D.helmet(P3D.MAT.olive, 1), hy = 1.75 + 2.2 * w - 9 * w * w; hf.position.set(F.x - .5 * Math.min(w, .5), Math.max(.07, hy), F.z + .9 * Math.min(w, .5)); hf.rotation.set(hy > .07 ? w * 9 : 1.4, w * 4, hy > .07 ? w * 7 : 0); inScene(hf); }
  return out(L, hits(H13, t, .32, 1, 41)); });
// v3 (05-12, «cópiala del vídeo»): como la ref. (11,0–11,8): cámara en DIAGONAL a lo largo del muro, desde atrás y algo alta; el caído en primer plano
// y la escuadra agachada, pegada a los ladrillos, avanzando hacia la esquina del fondo (p14 y p15 son el mismo plano que sigue)
const sidleShot = (t, sign) => { const Q = window.D14 || {}, o0 = (window.TMAP && TMAP.p14) ? TMAP.p14.o0 : 0, u = T_() - o0, go = clamp((u - (Q.g ?? .45)) / .4), v = (Q.v ?? .6) * Math.max(0, u - (Q.g ?? .45)) - .35 * go * 0;
  setup(T_(), 'street', 'calleTensa'); const cx = (Q.cx ?? -7.0) + u * (Q.cv ?? .18), tx = (Q.tx ?? -2.4) + u * (Q.cv ?? .18);
  cam(V3(cx, Q.cy ?? 3.7, Q.cz ?? 4.8), V3(tx, Q.ty ?? .5, Q.tz ?? .4), Q.f ?? 50);
  const z = Q.z ?? .62, wk = a => go > 0 ? { ph: u * 9 + a, amp: .6 * go } : null, lf = (s, lk) => ({ life: { seed: s, look: lk || [.8, .1] } });
  const L = [muerto('soldadoB2d', Q.mx ?? -4.5, Q.mz ?? .62, -1, .9, -5.0, 1.45),
    Pj('sargento2d', (Q.x0 ?? -2.2) + v, z, 'serio', sign && u < .45 ? { L: { d: [-10, 470] }, R: { d: [320, -420], hand: 'open', out: 'down' } } : 'encorvado', {}, { ...lf(2), walk: wk(0) }),
    Pj('soldado2d', (Q.x1 ?? -3.0) + v, z + .02, 'concentrado', SOLR, { lean: 9 }, { ...lf(1), walk: wk(1) })]; holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 });
  L.push(Pj('soldadoC2d', (Q.x2 ?? -3.7) + v, z + .04, 'preocupado', 'encorvado', {}, { ...lf(4), walk: wk(4) })); return out(L); };
// 14 · «Así que el sargento lleva a toda la escuadra» — el sargento hace la seña y arrancan
SCN80('p14', null, (t) => sidleShot(t, 1));
// 15 · «arrastrándose hasta la esquina.» — siguen agachados a lo largo del muro hasta la esquina
SCN80('p15', null, (t) => sidleShot(t, 0));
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
SCN80('p19', null, (t, D) => { setup(T_(), 'street', 'nido'); const M3 = window.MG3, Q19 = window.D19 || {};   // v3 (05-12, «está bugueado, la pantalla no para de moverse»): ametralladora QUIETA, sin bamboleo;
  // la cámara, por detrás y por encima de la ametralladora, se acerca de forma continua hacia el borde del muro (empuje claro, sin temblores)
  M3.updateMatrixWorld(true); const k = EIO(t / D), b0 = Q19.b0 ?? -1.9, b1 = Q19.b1 ?? -1.15, h = Q19.h ?? .62;
  cam(M3.localToWorld(V3(b0 + (b1 - b0) * k, h - .12 * k, Q19.z ?? .05)), M3.localToWorld(V3(Q19.tx ?? 8, Q19.ty ?? -.12, Q19.tz ?? 0)), (Q19.f0 ?? 34) - ((Q19.f0 ?? 34) - (Q19.f1 ?? 15)) * k);
  const pk = EO((t - (D - .75)) / .35); if (pk > 0) { const Q = V3(-.25 + .35 * pk, 2.35 + .15 * pk, .3), P0 = V3(-.6, 1.2, .5), st = P3D.stick(P0.distanceTo(Q)); st.position.copy(P0).add(Q).multiplyScalar(.5); st.quaternion.setFromUnitVectors(V3(0, 1, 0), Q.clone().sub(P0).normalize()); inScene(st);
    const hh = P3D.helmet(P3D.MAT.olive, 0); hh.position.copy(Q).add(V3(0, .05, 0)); hh.rotation.z = -.3; hh.scale.multiplyScalar(1.6); inScene(hh); } return ''; });
// 20 · «Así que el sargento saca su casco por fuera de los ladrillos» — sin casco, lo sube en un palo y lo va sacando por la esquina
SCN80('p20', { dolly: .09, orbit: .12 }, (t, D) => { setup(T_(), 'street', 'calleTensa'); cam(V3(-1.9, 1.5, 6.6), V3(-.15, 2.0, -.4), 44);   // v3: más abierto, el casco no se sale por arriba
  const L = [Pj('sargento2d', -.55, .9, 'sudor', { R: { d: [260, -300], hand: 'fist', out: 'down', front: 1 }, L: { d: [180, -200], hand: 'fist', out: 'down', front: 1 } }, { hat: null }, { life: { seed: 2, look: [.7, -.4] } })], e = lastPJ(), A = e.hands[1] || e.hands[0];
  const o_ = EIO((t - .15) / (D - .3)), P = P3D.atScreen(A[0], A[1], e.d - .08), Q = V3(-.5 + 1.1 * o_, 2.05 + .55 * o_, .02 + .05 * Math.sin(t * 9) * (1 - o_)), st = P3D.stick(P.distanceTo(Q));
  st.position.copy(P).add(Q).multiplyScalar(.5); st.quaternion.setFromUnitVectors(V3(0, 1, 0), Q.clone().sub(P).normalize()); P3D.front(st);
  const h = P3D.helmet(P3D.MAT.olive, 0); h.position.copy(Q).add(V3(0, .05, 0)); h.rotation.z = -.3; P3D.front(h); return out(L); });
// 21 · «en un palo y vuelve con» — le dan al casco (animación del palo, el impacto cae en «palo»)
SCN80('p21', { dolly: .12 }, (t) => { window.PALOCAM = window.PC21 || { p: [1.0, 1.55, 6.4], l: [.0, 1.95, -.4], f: 52 }; let v; try { v = ANIM.palo(t + .24); } finally { window.PALOCAM = null; } (window.__PJ2 || []).forEach(q => q.parcial = true); return v; });   // v3 (05-12, «cuando el jefe asoma el casco la pantalla está cortada y no se ve»): plano abierto, casco e impacto dentro del cuadro
// 22 · «un agujero de lado a lado.» — el casco vuelve agujereado por los dos lados, humeando; el sargento con los ojos como platos
SCN80('p22', { dolly: .22, orbit: .08 }, (t) => { setup(T_(), 'street', 'calleTensa'); cam(V3(-1.6, 1.55, 3.1), V3(-1.3, 1.38, .6), 32);
  return out([Pj('sargento2d', -1.3, .9, 'platos', 'reposo', { hat: cascoAgujero }, { life: { seed: 2, look: [0, -.6] }, parcial: true })]); });
// 23 · «Entonces, el del fusil doblado se desliza» — v3 como la ref. (17,9–18,7): contrapicado con el cielo azul encima del muro; él, enorme y con cara de listo,
// avanza a zancadas de puntillas pegado a los ladrillos y deja atrás a la escuadra, que lo mira con los ojos como platos; cascos tirados por el suelo
const sneak = (x, t) => Pj('soldado2d', x, .62, 'confiado', SOLR, { lean: -4 }, { life: { seed: 1, look: [.7, .05] }, walk: { ph: t * 6.5, amp: 1.35 } });
const squad23 = (dx = 0) => { [[-2.1, 1.25, 0], [-3.0, 1.5, 1], [-1.3, 1.6, 2]].forEach(([x, z, i]) => groundHelmet(x + dx, z, 1 + i % 2, i * 1.7));
  return [Pj('sargento2d', -2.55, .62, 'platos', 'cruzado', {}, { life: { seed: 2, look: [.7, 0] } }), Pj('soldadoC2d', -3.35, .62, 'platos', 'reposo', {}, { life: { seed: 4, look: [.7, 0] } })]; };
SCN80('p23', null, (t, D) => { setup(T_(), 'street', 'calle'); const Q = window.D23 || {}, k = t / D, x = (Q.x0 ?? -2.3) + (Q.dx ?? 1.25) * k;
  const xc = -2.3 + (x + 2.3) * .55; cam(V3(xc + (Q.cx ?? 1.15), Q.cy ?? .15, Q.cz ?? 2.9), V3(xc + (Q.tx ?? -.35), Q.ty ?? 1.55, Q.tz ?? .2), Q.f ?? 60);
  const L = squad23(); L.push(sneak(x, t)); holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 }); return out(L); });
// 24 · «hasta el mismísimo borde de la pared.» — como la ref. (18,7–19,8): llega al borde y la cámara gira hacia la derecha: aparece la calle de la ametralladora
SCN80('p24', null, (t, D) => { setup(T_(), 'street', 'calle'); const Q = window.D24 || {}, w = EIO(t / (Q.wt ?? 1.1)), k = EIO((t - (Q.p0 ?? .5)) / (Q.pd ?? 1.6)), x = (Q.x0 ?? -1.05) + (Q.dx ?? .55) * w;
  const xc = -1.61 + (x + 1.05) * .55; cam(V3(xc + (Q.cx ?? 1.15) + (Q.pcx ?? .6) * k, Q.cy ?? .15, (Q.cz ?? 2.9) + (Q.pcz ?? .3) * k), V3(xc + (Q.tx ?? -.35) + (Q.ptx ?? 1.5) * k, (Q.ty ?? 1.55) - (Q.pty ?? .3) * k, (Q.tz ?? .2) - (Q.ptz ?? .8) * k), (Q.f ?? 60) - 2 * k);
  const L = squad23(); L.push(Pj('soldado2d', x, .62, 'confiado', SOLR, {}, { life: { seed: 1, look: [.75, 0] }, walk: w < .95 ? { ph: t * 6.5, amp: 1.35 * (1 - w) } : null })); holdRifle({ bend: 1, mirror: 1, flip: true, sc: .74, ang: 4 }); return out(L); });
// 25 · «Verás, el cañón de un fusil es solo un tubo,» — en el papel: la boca del cañón de frente, girando despacio
SCN80('p25', { dolly: .25 }, (t) => { setup(T_(), 'garden', 'papel'); W.site('none'); const K = 3, ax = .62;
  const r = P3D.rifle({ bend: 0, dark: 1, sling: false }); r.scale.setScalar(K); r.position.set(2000.0, ax - .03 * K, 2.4 - .935 * K); r.rotation.y = -Math.PI / 2 + 1.25 * (1 - EIO(t / 2.2)); r.rotateX(t * .2); r.userData.lug.visible = false; inScene(r);
  cam(V3(2000.08, ax + .025, 2.82), V3(2000.0, ax - .035, 2.4), 40); const pp = W2.scene.getObjectByName('paper'); if (pp) pp.children[2].visible = false; return ''; });
// manguera del jardín (boceto 16) con la punta que se mueve: el agua sale siempre hacia donde apunta
const hoseShot = (t, c, swing, aim) => { setup(T_(), 'garden', 'jardin'); cam(...c); const sw = aim ?? (swing ? Math.sin(t * 3.4) : 0);
  const L = [Pj('civil2d', 999.4, -1.4, 'picaro', { L: { d: [-120, 80], hand: 'fist', out: 'down', front: 1 }, R: { d: [260, 200 - 230 * sw], hand: 'fist', out: 'down', front: 1 } }, {}, { life: { seed: 7 } })], e = lastPJ(), [A, Bh] = e.hands;
  const a = P3D.atScreen(A[0], A[1], e.d - .1), b = P3D.atScreen(Bh[0], Bh[1], e.d - .1);
  const pts = [[998.5, .03, -.2], [998.8, .05, -.6], [a.x - .1, a.y - .3, a.z + .05], [a.x, a.y, a.z], [(a.x + b.x) / 2, Math.min(a.y, b.y) - .12, (a.z + b.z) / 2 + .14], [b.x, b.y, b.z], [b.x + .1, b.y + .01 + .08 * sw, b.z + .03]];
  { const HC = new THREE.CatmullRomCurve3(pts.map(p => V3(...p)), false, 'centripetal'); window.HOSEM = window.HOSEM || P3D.toon('#46b04e', { mid: '#2e8a3a', dark: '#175a26', sP: 60, sT: .5 }); P3D.front(P3D.inkMesh(new THREE.TubeGeometry(HC, 140, .026, 14, false), HOSEM)); }
  P3D.front(P3D.water([b.x + .12, b.y + .01 + .08 * sw, b.z + .03], [.9, .25 + .7 * sw, .35], 46, 2.6, 4)); if (window.HOSEX) L.push(...window.HOSEX()); return out(L); };
// 26 · «como una manguera.»
SCN80('p26', { dolly: .18, orbit: .1 }, (t) => hoseShot(t, [V3(999.9, 1.3, 3.0), V3(999.6, 1.1, -2.2), 36], false));
// 27 · «Así que puedes doblarlo como quieras» — v3 como la ref. (21,3–21,9): dobla la manguera arriba y abajo y luego la pasa por encima de la valla:
// la cámara gira a la derecha y el chorro cae encima del vecino del bigote, que tomaba el sol en su tumbona
const tumbona = (x, z) => { const A = P3b(x - .32, .05, z), B = P3b(x + .32, .05, z), C = P3b(x - .28, .62, z - .25), Dd = P3b(x + .28, .62, z - .25), E = P3b(x - .3, .34, z + .05), F = P3b(x + .3, .34, z + .05), w = 12 * A.s * 4;
  const st = [0, 1, 2, 3, 4, 5].map(i => { const q = i / 6, q2 = (i + 1) / 6, l = (P, Q, k) => [P.x + (Q.x - P.x) * k, P.y + (Q.y - P.y) * k];
    const [x0, y0] = l(C, Dd, q), [x1, y1] = l(C, Dd, q2), [x2, y2] = l(F, E, 1 - q2), [x3, y3] = l(F, E, 1 - q); return `<path d="M${x0},${y0} L${x1},${y1} L${x2},${y2} L${x3},${y3}Z" fill="${i % 2 ? '#f4f2ea' : '#2f5fb0'}"/>`; }).join('');
  return `<g stroke="#5a3a22" stroke-width="${w.toFixed(1)}" stroke-linecap="round"><path d="M${A.x},${A.y} L${Dd.x},${Dd.y} M${B.x},${B.y} L${C.x},${C.y}" opacity=".9"/></g>${st}<path d="M${C.x},${C.y} L${Dd.x},${Dd.y} M${E.x},${E.y} L${F.x},${F.y}" stroke="#5a3a22" stroke-width="${w.toFixed(1)}" stroke-linecap="round"/>`; };
SCN80('p27', null, (t, D) => { const Q = window.D27 || {}, k = EIO((t - D * (Q.k0 ?? .42)) / (D * .4)), nx = Q.nx ?? 1001.35, nz = Q.nz ?? -1.25;
  const c = [V3(1000.4 + (Q.cx ?? .9) * k, 1.25, 2.4 + (Q.cz ?? -.1) * k), V3(999.7 + (Q.tx ?? 1.35) * k, 1.1 - .15 * k, -1.6 + (Q.tz ?? .2) * k), 36];
  const wet = clamp((t - D * .62) / .2);
  window.HOSEX = () => { const g = Pj('civil2d', nx, nz, wet > 0 ? 'platos' : 'aburrido', { L: { d: [-60, 120], out: 'down' }, R: { d: [60, 120], out: 'down' } }, { legs: null, mustache: 1, hat: null, faceTop: id => mustache(id, MUST.fino, '#2a2420', '#5a4a40') }, { life: { seed: 9, look: wet > 0 ? [-.6, -.3] : [0, .2] } }, Q.ny ?? -.42);
    const T0 = P3b(nx, .05, nz), drops = wet > 0 ? [...Array(14)].map((_, i) => { const ph = (T_() * 2.2 + i * .13) % 1, H = P3b(nx - .3 + hs(i, 3) * .6, 1.3 - ph * 1.2, nz + .1); return `<ellipse cx="${H.x.toFixed(0)}" cy="${H.y.toFixed(0)}" rx="7" ry="13" fill="#bfe8ff" stroke="#6aa8d8" stroke-width="3" opacity="${(.9 * (1 - ph)).toFixed(2)}"/>`; }).join('') : '';
    return [[V3(nx, 0, nz - .4), tumbona(nx, nz)], g, [V3(nx, 0, nz + .6), drops]]; };
  try { return hoseShot(t, c, true, k > 0 ? Math.sin(t * 3.4) * (1 - k) + (Q.aim ?? .1) * k : undefined); } finally { window.HOSEX = null; } });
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
// v3 (05-12) como la ref. (23,3–24,2): grúa alta por detrás de la escuadra; baja hacia la esquina mientras él, agachado, saca el cañón doblado por el borde
SCN80('p29', null, (t, D) => { setup(T_(), 'street', 'calleTensa'); const Q = window.D29 || {}, k = EIO(t / D);
  const P0 = Q.p0 || [1.5, 4.3, 3.7], P1 = Q.p1 || [.95, 2.5, 2.7], L0 = Q.l0 || [-.7, .6, -.7], L1 = Q.l1 || [-.1, 1.0, .1], lp = (A, B) => V3(A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k, A[2] + (B[2] - A[2]) * k);
  cam(lp(P0, P1), lp(L0, L1), (Q.f0 ?? 46) - ((Q.f0 ?? 46) - (Q.f1 ?? 40)) * k);
  const L = [Pj('soldadoC2d', -1.75, .62, 'preocupado', 'encorvado', {}, { life: { seed: 4, look: [.7, .2] } }), Pj('sargento2d', -1.15, .62, 'sudor', 'encorvado', {}, { life: { seed: 2, look: [.8, .2] } }),
    Pj('soldado2d', Q.sx ?? -.62, .66, 'concentrado', SOLR, { lean: 8 }, { life: { seed: 1, look: [.8, .3] } })];
  const r = P3D.rifle({ bend: 1, mirror: 1, side: 1, fat: 1.7 }); r.position.set((Q.rx ?? -.44) - .55 * (1 - EO((t - .2) / 1.5)), Q.ry ?? 1.05, Q.rz ?? .55); r.scale.setScalar(.9); inScene(r); return out(L); });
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
