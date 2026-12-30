// cuerpo_v1.js (25-12-2026) · «Haz animaciones realistas y no tan robóticas» (el usuario). El CUERPO ENTERO trabaja: antes solo se movían cabeza y manos (tronco quieto el 70-95 % del tiempo, piernas rectas).
// const { cuerpo } = require('./cuerpo_v1.js');   Orden: miradas → vivir → golpes → (contacto de manos) → cuerpo(F, 30) → codos.   Con cortes: llamar por tramos.
//  1 peso: la cadera pasa de una pierna a otra (a destiempo en cada uno) y las rodillas ceden, con los pies clavados · 2 impulso: el tronco se agacha y se adelanta ANTES de que la mano salga, y se estira al llegar
//  3 arrastre: la cabeza llega después que el tronco · 4 brazo suelto = péndulo; la mano libre va en curva · 5 al hablar acompaña con el tronco · 6 al andar la cadera va sobre el pie que apoya
// Las manos que sujetan algo NO se mueven de su sitio en el mundo (se compensa cadera y tronco). Son «sujetas»: c.fijo, c.sujeta = {L:1,R:1} o llevar algo (oL / oR).
// COPIA DEL 98, dos cosas más: c.cad = [dx, dy] = golpe de cadera que pide la escena (unidades del dibujo; dy > 0 = se agacha) sin apagar el peso · pose.X.m = 1: esa mano se puso en un sitio del mundo (la cadera no la arrastra); pose.X.s = 0..1: sujeta
// Por personaje: c.peso = 0..1 (0 = sentado, tumbado, medio metido en algo: solo tronco y cabeza) · c.cuerpo = 0..1.6 (fuerza de todo; 0 = no tocar)
const PI = Math.PI, S = Math.sin, lim = (a, b, x) => Math.max(0, Math.min(1, (x - a) / (b - a))), ss = (a, b, x) => { const t = lim(a, b, x); return t * t * (3 - 2 * t); }, r = (x, n = 2) => +x.toFixed(n), tope = (x, m) => m * Math.tanh(x / m);
const gauss = (A, s) => { const R = Math.ceil(s * 2.6), K = []; let z = 0; for (let j = -R; j <= R; j++) { const k = Math.exp(-j * j / (2 * s * s)); K.push(k); z += k; } return A.map((_, i) => { let v = 0; for (let j = -R; j <= R; j++) v += K[j + R] * A[Math.max(0, Math.min(A.length - 1, i + j))]; return v / z; }); };
const deriv = (A, fps) => A.map((_, i) => (A[Math.min(A.length - 1, i + 1)] - A[Math.max(0, i - 1)]) * fps / (Math.min(A.length - 1, i + 1) - Math.max(0, i - 1) || 1));
const azar = s => { let x = 7; for (const q of s) x = (x * 31 + q.charCodeAt(0)) % 99991; return () => (x = (x * 16807 + 11) % 2147483647) / 2147483647; };
const CX = 595, CY = 2000, HOM = { L: [305, 1260, -1], R: [888, 1270, 1] };
const gira = (x, y, a) => { const c = Math.cos(a * PI / 180), s = S(a * PI / 180); return [x * c - y * s, x * s + y * c]; };
const TG = a => Math.tan(a * PI / 180);
const mundo = (k, d, le, h, cb = 0) => { const [sx, sy, g] = HOM[k], y = sy + d[1] - CY, q = gira(sx + g * d[0] - CX - TG(cb) * y, y, le); return [q[0] + h[0], q[1] + h[1]]; };
const mano = (k, m, le, h, cb = 0) => { const [sx, sy, g] = HOM[k], q = gira(m[0] - h[0], m[1] - h[1], -le); return [(q[0] + TG(cb) * q[1] + CX - sx) * g, q[1] + CY - sy]; };
function cuerpo(F, fps = 30) { const T = {}, dt = 1 / fps;
  F.forEach((f, n) => { for (const c of f.chars || []) { if (!c.pose || c.svgx || c.quieto || c.cuerpo === 0) continue; const id = c.id || c.who, z = T[id] = T[id] || [], u = z[z.length - 1]; if (u && n - u.b === 1) { u.b = n; u.c.push(c); } else z.push({ a: n, b: n, c: [c] }); } });
  for (const [id, Z] of Object.entries(T)) for (const { a: n0, c: C } of Z) { const N = C.length; if (N < 6) continue; const rnd = azar(id), cad = [0, 1].map(j => gauss(C.map(c => c.cad ? c.cad[j] : 0), 1.1)), hipM = C.map(c => (c.legIK && c.legIK.hip) || [0, 0]), hip0 = hipM.map((h, i) => [h[0] + cad[0][i], h[1] + cad[1][i]]), le0 = C.map(c => c.lean || 0);
    const W = {}; for (const k of ['L', 'R']) W[k] = C.map((c, i) => { const m = c.pose[k].m || 0; return mundo(k, c.pose[k].d, le0[i], [hipM[i][0] + cad[0][i] * (1 - m), hipM[i][1] + cad[1][i] * (1 - m)]); });
    const V = {}; for (const k of ['L', 'R']) V[k] = [0, 1].map(j => deriv(gauss(W[k].map(p => p[j]), 1.6), fps));
    const vx = gauss(C.map((_, i) => V.L[0][i] + V.R[0][i]), 2.2), vy = gauss(C.map((_, i) => Math.min(V.L[1][i], V.R[1][i], 0)), 2), en = (A, i) => A[Math.max(0, Math.min(N - 1, i))];
    // 1 · peso: apoyos alternos, irregulares
    const w = []; { let lado = rnd() < .5 ? -1 : 1, fin = 0; for (let i = 0; i < N; i++) { if (i >= fin) { lado = -lado * (.65 + .35 * rnd()) / Math.abs(lado); fin = i + fps * (1.3 + 1.7 * rnd()); } w.push(lado); } }
    const pes = gauss(w, 6.5), vp = deriv(pes, fps), fx = gauss(deriv(C.map(c => c.foot[0]), fps), 2.5), tk = gauss(C.map(c => c.talk || 0), 2.2), activo = gauss(C.map(c => (c.rot || (c.air || 0) > .02) ? 0 : 1), 1.6);
    // cuánto puede mover las piernas: nada si ya las mueve la escena (andar, saltar, sentarse)
    const libre = gauss(C.map(c => c.legIK ? 0 : 1), 2.4), fase = rnd() * 6.28, hx = [], hy = [], le = [], he = [];
    for (let i = 0; i < N; i++) { const c = C[i], g = (c.cuerpo ?? 1) * activo[i] * (c.cad ? .4 : 1), p = c.peso ?? 1, t = (n0 + i) * dt, res = S(t * 1.95 + fase), I = c.legIK, an = I && I.L && I.R ? tope((I.L[1] - I.R[1]) / 90, 1) * (1 - libre[i]) : 0;
      const sale = en(vx, i + 4), sube = -en(vy, i + 5), llega = -en(vy, i - 1);
      hx.push(g * p * (libre[i] * (50 * pes[i] + tope(sale * .012, 26)) + 20 * an));
      hy.push(g * p * libre[i] * (4 + 9 * Math.min(1.6, Math.abs(vp[i])) + 4 * res + tope(sube * .022, 34) - tope(llega * .012, 14) + 7 * tk[i]));
      le.push(g * (-2.6 * pes[i] * p + tope(sale * .0021, 4.2) + tope(fx[i] * 1.6, 4) + 1.5 * tk[i] * S(t * 5.3 + fase) + .7 * res - 1.4 * an)); }
    const HX = gauss(hx, 1.5), HY = gauss(hy, 1.5), LE = gauss(le, 1.5), vl = deriv(LE.map((x, i) => x + le0[i]), fps), vh = deriv(HX, fps);
    // 7 · el tronco se curva: parte de la inclinación no gira la base; los hombros llegan un poco después que la cadera
    const tot = LE.map((x, i) => x + le0[i]), CO = gauss(tot.map((_, i) => activo[i] * (C[i].cuerpo === undefined ? 1 : Math.min(1, C[i].cuerpo)) * tope(.62 * tot[Math.max(0, i - 2)] , 13)), 1.2);
    // 4 · péndulo de los brazos sueltos
    let q = 0, vq = 0; const pen = []; for (let i = 0; i < N; i++) { const A = -(vh[i] * 1.5 + vl[i] * 11 + fx[i] * 90); for (let j = 0; j < 4; j++) { const h = dt / 4, o = 2 * PI * 1.15; vq += (A * 2.2 - o * o * q - 2 * .3 * o * vq) * h * 1; q += vq * h; } pen.push(tope(q * 6, 70)); }
    let sal = null, desde = null, u0 = -99, habia = !!C[0].legIK;
    for (let i = 0; i < N; i++) { const c = C[i], g = (c.cuerpo ?? 1) * activo[i], cb = CO[i], l1 = le0[i] + LE[i] - cb, h1 = [hip0[i][0] + HX[i], hip0[i][1] + HY[i]];
      for (const k of ['L', 'R']) { const suj = c.fijo || (c.sujeta && c.sujeta[k]) || c['o' + k], sj = suj ? 1 : c.pose[k].s || 0, d0 = c.pose[k].d, d1 = mano(k, W[k][i], l1, h1, cb); let d = d1;
        if (sj < 1 && !c.arma) { const cuelga = ss(230, 380, d0[1]) * (1 - ss(120, 220, Math.abs(d0[0]))), sp = Math.hypot(V[k][0][i], V[k][1][i]), arco = tope(sp * .016, 34) * (1 - cuelga); d = [d1[0] + (d0[0] - d1[0]) * .7 * cuelga + arco * g + HOM[k][2] * pen[i] * cuelga * g, d1[1] + (d0[1] - d1[1]) * .7 * cuelga - Math.abs(pen[i]) * .12 * cuelga]; d = d.map((x, j) => x + (d1[j] - x) * sj); }
        c.pose[k] = { ...c.pose[k], d: d.map(x => r(x, 1)) }; delete c.pose[k].m; delete c.pose[k].s;
        const o = c['o' + k]; if (o && o.r !== undefined) { const A = (o.r + le0[i]) * PI / 180, q = gira(S(A), -Math.cos(A), -l1); c['o' + k] = { ...o, r: r(Math.atan2(q[0] + TG(cb) * q[1], -q[1]) * 180 / PI) }; } }   // lo que lleva en la mano no gira porque se curve el tronco
      c.lean = r(l1); const hd = c.head || [0, 0, 0]; c.head = [r(hd[0] - tope(vl[i] * .55, 22) * g), r(hd[1] + (9 * tk[i] * Math.abs(S((n0 + i) * dt * 8.5 + fase)) + .10 * HY[i]) * g), r(hd[2] + (cb * .62 - LE[i] * .55 - tope(vl[i] * .10, 5) + 1.4 * pes[i]) * g)];
      // piernas: siempre articuladas, sin salto al entrar o salir de un paso
      const I = c.legIK, k = LE[i], des = pes[i] * libre[i] * g * (c.peso ?? 1), B = { hip: h1, L: (I && I.L) || [0, 0], R: (I && I.R) || [0, 0], rotL: (I && I.rotL) || 0, rotR: (I && I.rotR) || 0, kneeL: I ? I.kneeL ?? I.kneeOut ?? 1 : .10 + .5 * Math.max(0, des), kneeR: I ? I.kneeR ?? I.kneeOut ?? 1 : .10 + .5 * Math.max(0, -des) };
      if (!I) { const sz = Math.max(0, Math.abs(des) - .3); if (des > 0) { B.L = [-26 * sz, -20 * sz]; B.rotL = -9 * sz; } else { B.R = [26 * sz, -20 * sz]; B.rotR = 9 * sz; } }   // el pie sin peso levanta un poco el talón
      if (!!I !== habia) { desde = sal; u0 = i; habia = !!I; } const u = (i - u0 + 1) / 6; if (desde && u < 1) { const e = ss(0, 1, u), m = (a, b) => a + (b - a) * e; for (const j of ['L', 'R']) B[j] = B[j].map((x, y) => m(desde[j][y], x)); for (const j of ['rotL', 'rotR', 'kneeL', 'kneeR']) B[j] = m(desde[j], B[j]); }
      sal = B; if (c.legs !== null) c.legIK = { ...(I || {}), hip: B.hip.map(x => r(x, 1)), L: B.L.map(x => r(x, 1)), R: B.R.map(x => r(x, 1)), rotL: r(B.rotL), rotR: r(B.rotR), kneeL: r(B.kneeL, 3), kneeR: r(B.kneeR, 3), comba: r(cb) }; delete c.sujeta; delete c.peso; delete c.cuerpo; delete c.cad; } }
  return F; }
module.exports = { cuerpo, mundo };
