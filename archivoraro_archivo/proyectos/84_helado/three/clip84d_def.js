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
  // v3 (11-12, el usuario: «que la cámara suba por encima de los árboles; se corta el francotirador»): grúa hacia arriba desde el
  // cazador (sale por ABAJO del plano, nunca cortado de lado), vuelo rasante por encima de las copas hacia el humo y picado al claro.
  // v4 (11-12, el usuario: «algo no me gusta cuando se acerca a la casa»): antes bajaba pegada al tejado, se metía en la esquina
  // y volvía a subir (sube-baja). Ahora: bajada limpia a una vista 3/4 DE FRENTE a la altura de una persona (puerta, porche, farol,
  // ventanas encendidas, humo detrás), empuje lento y la cámara sube siguiendo el humo hasta meterse en él. Pantalla gris solo al final.
  const P = [[0, [-56.5, 2.85, -13.4]], [1.45, [-56.95, 2.9, -14.3]], [2.15, [-57.1, 9.5, -14.8]], [2.85, [-58.8, 13.1, -20.3]], [3.7, [-61.3, 13.0, -27.0]],
    [4.4, [-60.0, 7.5, -29.0]], [5.0, [-60.2, 3.4, -30.2]], [5.6, [-60.5, 3.4, -30.5]], [6.2, [-61.6, 4.6, -31.6]], [6.7, [-63.2, 7.4, -32.8]], [T, [-63.9, 10.6, -35.0]]];
  const L = [[0, [-59.3, 3.0, -18.4]], [1.45, [-59.7, 3.15, -18.2]], [2.15, [-60.5, 8.6, -21.5]], [2.85, [-63.4, 9.5, -33.0]], [3.7, [-65.0, 7.5, -35.5]],
    [4.4, [-65.6, 4.2, -35.6]], [5.0, [-65.6, 3.6, -35.2]], [5.6, [-65.4, 4.0, -35.2]], [6.2, [-64.9, 8.5, -35.6]], [6.7, [-64.3, 11.5, -35.4]], [T, [-63.6, 14.5, -35.1]]];
  const F = [[0, 38], [1.45, 35], [2.15, 44], [2.85, 56], [3.7, 58], [4.4, 50], [5.0, 50], [5.6, 47], [6.2, 50], [6.7, 58], [T, 64]];
  function cam(t) { const p = CR(t, P), l = CR(t, L), fov = K(t, F);
    const sh = .03 + .05 * u(t, 2.2, 2.8) * (1 - u(t, 4.4, 5.0));   // al hombro; más temblor en el vuelo
    const j = [N(t * 3.1, 1) * sh, N(t * 2.7, 4) * sh * .8, N(t * 3.3, 7) * sh];
    return { p: p.map((v, i) => v + j[i]), l: l.map((v, i) => v + j[i] * 1.6), fov, noFire: true }; }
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
