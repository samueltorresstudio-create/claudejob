// clip84d_def.js v2 (11-12) — COMPARACIÓN DE LA CHIMENEA. El usuario (v1): «muy parado, aburrido y robótico; mejora casa, árboles…».
// v2: cámara en CURVA CONTINUA (Catmull-Rom, sin frenar en cada punto) + cámara al hombro; el cazador ACTÚA (olfatea, gira la cabeza
// de golpe, sorpresa, sonrisa, se agacha y apunta). Un solo plano: 0–1,6 el cazador agachado junto a la roca; 1,6–2,3 latigazo de
// cámara hacia el humo; 2,3–3,9 vuelo rápido entre los abetos por el pasillo; 3,9–4,8 sale al claro y rodea la cabaña (ventanas y farol
// encendidos); 4,8–6,3 sube junto a la chimenea; 6,3–7 se mete en el humo NEGRO (transición a la granja).
// Voz: «Y desde lejos, igual que sabes qué casa tiene gente por el humo del tejado… se sabe dónde hay alguien respirando.»
(function (G) {
  const cl = x => Math.max(0, Math.min(1, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); }, u = (t, a, b) => sm((t - a) / (b - a));
  function K(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) { const [t1, v1] = keys[i], [t0, v0] = keys[i - 1];
      if (t <= t1) { const k = sm((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((a, j) => a + (v1[j] - a) * k) : v0 + (v1 - v0) * k; } } return keys[keys.length - 1][1]; }
  // Catmull-Rom (velocidad continua: la cámara no se para en cada punto)
  function CR(t, keys) { const n = keys.length; if (t <= keys[0][0]) return keys[0][1]; if (t >= keys[n - 1][0]) return keys[n - 1][1];
    let i = 0; while (keys[i + 1][0] < t) i++; const P = j => keys[Math.max(0, Math.min(n - 1, j))][1], s = (t - keys[i][0]) / (keys[i + 1][0] - keys[i][0]);
    const p0 = P(i - 1), p1 = P(i), p2 = P(i + 1), p3 = P(i + 2), f = (a, b, c, d) => .5 * (2 * b + (-a + c) * s + (2 * a - 5 * b + 4 * c - d) * s * s + (-a + 3 * b - 3 * c + d) * s * s * s);
    return Array.isArray(p1) ? p1.map((_, j) => f(p0[j], p1[j], p2[j], p3[j])) : f(p0, p1, p2, p3); }
  const N = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.1) * .4;
  const T = 7;
  // v5 (11-12, el usuario: «no me gusta cuando baja al suelo enfrente de la casa; la cámara parece que va a parones»):
  // la cámara ya NO baja al suelo: grúa desde el cazador, vuelo por encima de las copas, vista AÉREA 3/4 de la cabaña en su claro,
  // giro alrededor hasta la chimenea y se mete en el humo. SIN PARONES: una sola curva (Catmull-Rom) recorrida por LONGITUD DE ARCO
  // con un perfil de velocidad suave (arranca, corre sobre los árboles, más pausada en la cabaña); el zoom va en la misma curva.
  const PRE = [[0, { p: [-56.5, 2.85, -13.4], l: [-59.3, 3.0, -18.4], f: 38 }], [1.45, { p: [-56.95, 2.9, -14.3], l: [-59.7, 3.15, -18.2], f: 35 }]];
  const KS = [PRE[1][1],
    { p: [-57.1, 9.5, -14.8], l: [-60.5, 8.6, -21.5], f: 44 }, { p: [-58.8, 13.1, -20.3], l: [-63.4, 9.5, -33.0], f: 54 },
    { p: [-60.6, 13.4, -25.6], l: [-65.2, 6.5, -35.5], f: 56 }, { p: [-59.6, 8.4, -29.4], l: [-65.8, 4.3, -35.8], f: 54 },
    { p: [-59.9, 9.6, -31.0], l: [-65.6, 5.0, -35.8], f: 56 }, { p: [-61.3, 10.6, -32.9], l: [-64.9, 7.4, -35.5], f: 54 },
    { p: [-63.4, 10.9, -34.6], l: [-64.3, 14.0, -35.3], f: 58 }, { p: [-64.2, 11.6, -35.1], l: [-63.8, 15.5, -35.1], f: 64 }];
  const KV = KS.map(o => [...o.p, ...o.l, o.f]);
  function spl(s) { const n = KV.length, i = Math.min(n - 2, Math.floor(s)), q = s - i, P = j => KV[Math.max(0, Math.min(n - 1, j))];
    const a = P(i - 1), b = P(i), c = P(i + 1), d = P(i + 2);
    return b.map((_, j) => .5 * (2 * b[j] + (-a[j] + c[j]) * q + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * q * q + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * q * q * q)); }
  const NS = 2000, SS = [0], ARC = [0]; { let prev = spl(0); for (let k = 1; k <= NS; k++) { const s = k / NS * (KV.length - 1), v = spl(s);
      const dp = Math.hypot(v[0] - prev[0], v[1] - prev[1], v[2] - prev[2]), dl = Math.hypot(v[3] - prev[3], v[4] - prev[4], v[5] - prev[5]);
      SS.push(s); ARC.push(ARC[k - 1] + dp + .35 * dl); prev = v; } }
  const T0 = 1.45, vel = t => (.18 + .82 * sm((t - T0) / .8)) * (1 + .5 * Math.exp(-Math.pow((t - 3.2) / .9, 2))) * (1 - .5 * sm((t - 4.2) / .9) + .9 * sm((t - 6.1) / .6)) + .0001;
  const DT = [0]; for (let k = 1; k <= 1000; k++) { const t = T0 + (T - T0) * k / 1000; DT.push(DT[k - 1] + vel(t)); }
  function sAt(t) { const k = (t - T0) / (T - T0) * 1000, i = Math.min(999, Math.floor(k)), d = (DT[i] + (DT[i + 1] - DT[i]) * (k - i)) / DT[1000] * ARC[NS];
    let lo = 0, hi = NS; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (ARC[m] < d) lo = m; else hi = m; }
    const r = (d - ARC[lo]) / Math.max(1e-9, ARC[hi] - ARC[lo]); return SS[lo] + (SS[hi] - SS[lo]) * r; }
  function cam(t) { let p, l, fov;
    if (t <= T0) { const x = t / T0, k = .5 * x + .5 * x * x, A = PRE[0][1], B = PRE[1][1]; p = A.p.map((v, i) => v + (B.p[i] - v) * k); l = A.l.map((v, i) => v + (B.l[i] - v) * k); fov = A.f + (B.f - A.f) * k; }
    else { const v = spl(sAt(Math.min(t, T))); p = v.slice(0, 3); l = v.slice(3, 6); fov = v[6]; }
    const sh = .025 + .02 * u(t, 2.2, 2.8) * (1 - u(t, 4.4, 5.0));          // temblor suave de cámara al hombro (lento, sin tirones)
    const j = [N(t * 1.3, 1) * sh, N(t * 1.1, 4) * sh * .8, N(t * 1.2, 7) * sh];
    return { p: p.map((v, i) => v + j[i]), l: l.map((v, i) => v + j[i] * 1.4), fov, noFire: true }; }
  const WORDS = [[0, 'Y DESDE'], [.4, 'LEJOS'], [.9, 'IGUAL QUE'], [1.4, 'SABES'], [1.8, 'QUÉ CASA'], [2.3, 'TIENE GENTE'], [2.9, 'POR EL HUMO'], [3.5, 'DEL TEJADO'], [4.6, 'SE SABE'], [5.1, 'DÓNDE HAY'], [5.6, 'ALGUIEN'], [6.0, 'RESPIRANDO']];
  const word = t => { let w = ''; for (const [a, s] of WORDS) if (t >= a) w = s; return w; };
  const CROUCH = { hip: [0, 170], L: [-70, 0], R: [70, 0], kneeOut: .55, rotL: -10, rotR: 10 };
  function scene(t) {
    const sniff = t < .55 ? Math.max(0, Math.sin(t * 22)) * (1 - u(t, .4, .55)) : 0;     // olfatea (dos tirones de cabeza hacia arriba)
    const snap = u(t, .55, .68), aim = u(t, .95, 1.35), crouch = K(t, [[0, 150], [.55, 150], [.7, 110], [1.0, 175], [1.3, 200]]);
    const face = t < .55 ? 'k_chulo' : t < .92 ? 'k_sorpresa' : 'k_chulo';
    const caz = { who: 'ene', id: 'z', foot: [-59.5, 2.162, -18.2], flip: true, face,
      look: [K(t, [[0, 6], [.55, 6], [.68, -18]]), K(t, [[0, 4], [.55, 4], [.68, -12], [1.2, -8]])],
      lean: N(t, 2) * 1.5 - 6 * aim + 4 * snap * (1 - aim), legIK: Object.assign({}, CROUCH, { hip: [0, crouch] }),
      head: [N(t, 1) * 1.5 - 8 * snap, -26 * sniff + 6 * u(t, .55, .62) * (1 - u(t, .62, .75)), -5 * snap],
      pose: { L: { d: K(t, [[0, [-60, 250]], [.95, [-60, 250]], [1.35, [-330, -80]]]) }, R: { d: K(t, [[0, [80, 260]], [.95, [80, 260]], [1.35, [-120, -60]]]) } },
      gun: { ang: K(t, [[0, -100], [.95, -100], [1.35, 16]]), ps: 1.25, hand: 'L' } };
    const fx = [{ k: t > .95 ? 'alientoG' : 'aliento', id: 'z', a: 1 }];
    return { chars: () => (t < 2.6 ? [caz] : []).map(c => JSON.parse(JSON.stringify(c))), fx: t < 2.6 ? fx : [], word: word(t), k: (t * .45) % 1 };
  }
  G.CLIP84 = { T, FPS: 30, cam, scene };
})(window);
