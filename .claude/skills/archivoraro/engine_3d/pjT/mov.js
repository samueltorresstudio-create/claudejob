// mov.js — movimiento FLUIDO para los personajes pjT y la cámara (06-12-2026, tras la escena del queso «rígida y robótica»).
// Reglas: cada fotograma cambia; arcos, anticipación, follow-through y amortiguación; nada de sumar senos y ya.
(function (G) {
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t;
  const E = {
    lin: t => t, inOut: t => t * t * (3 - 2 * t), in: t => t * t * t, out: t => 1 - Math.pow(1 - t, 3),
    back: t => { const s = 1.9; t -= 1; return 1 + t * t * ((s + 1) * t + s); },           // se pasa y vuelve (overshoot)
    elastic: t => t <= 0 ? 0 : t >= 1 ? 1 : 1 - Math.exp(-6 * t) * Math.cos(t * 13),          // llega con rebote
  };
  const mix = (a, b, t) => Array.isArray(a) ? a.map((v, i) => mix(v, b[i], t)) : (a && typeof a === 'object') ? Object.fromEntries(Object.keys(a).map(k => [k, mix(a[k], b[k] ?? a[k], t)])) : lerp(a, b, t);
  // keys([[t, valor, 'ease'], ...], t): valores (número, array u objeto) entre claves con su curva. La curva de cada clave es la de LLEGADA a ella.
  function keys(K, t) { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (t <= K[i][0]) { const [t0, a] = K[i - 1], [t1, b, e] = K[i]; return mix(a, b, (E[e || 'inOut'])(cl((t - t0) / (t1 - t0)))); } return K[K.length - 1][1]; }
  // muelle amortiguado tras un golpe en t0: para cabezas, brazos y ropa que llegan TARDE (follow-through)
  const spring = (t, t0, amp, f = 2.2, damp = 5) => t < t0 ? 0 : amp * Math.exp(-(t - t0) * damp) * Math.sin((t - t0) * f * 2 * Math.PI);
  // ruido suave (no periódico): balanceo vivo sin que se note el ciclo
  const noise = (t, seed = 0) => { let s = 0, a = 1, f = 1; for (let i = 0; i < 3; i++) { s += a * Math.sin(t * f * 1.7 + seed * 12.9898 + i * 4.1) * Math.cos(t * f * .63 + seed * 7.3 + i); a *= .5; f *= 2.1; } return s / 1.75; };
  // Catmull-Rom centrípeta sobre puntos 3D (cámara sin tirones). u en [0,1] a lo largo de todo el camino.
  function cr(P, u) { const n = P.length - 1, x = cl(u) * n, i = Math.min(n - 1, Math.floor(x)), t = x - i, p0 = P[Math.max(0, i - 1)], p1 = P[i], p2 = P[i + 1], p3 = P[Math.min(n, i + 2)];
    return p1.map((_, k) => .5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t * t * t)); }
  // camPath({t0,t1, pos:[[x,y,z],...], look:[[x,y,z],...], fov:[a,b], ease:'inOut'}, t) → {p, l, fov}. Un plano = un camino suave; cortes entre planos, NUNCA saltos dentro.
  function camPath(C, t) { const u = (E[C.ease || 'inOut'])(cl((t - C.t0) / (C.t1 - C.t0))); return { p: cr(C.pos, u), l: cr(C.look || [C.pos[0]], u), fov: C.fov ? lerp(C.fov[0], C.fov[1], u) : 40 }; }
  // seguir a un objetivo con retraso (cámara que «persigue»): llamar cada fotograma con el estado anterior
  const follow = (prev, target, k = .12) => prev ? prev.map((v, i) => v + (target[i] - v) * k) : target.slice();

  // ===== RECETAS de cuerpo para pjT (devuelven {legIK, squash, lean, head, pose, jump}) =====
  const arms = (L, R, hand = 'open') => ({ L: { d: L, hand }, R: { d: R || L, hand } });
  // SALTO / MORTAL con todas las fases. T = {t0 (empieza a agacharse), tj (despega), tl (aterriza)}. Devuelve también u (fase en el aire) para la trayectoria.
  function jump(t, T, o = {}) {
    const { t0, tj, tl } = T, flip = o.flip || 0;
    if (t < t0) return null;
    if (t < tj) { // ANTICIPACIÓN: baja la cadera (rodillas fuera), brazos atrás y abajo, cabeza baja
      const a = E.inOut(cl((t - t0) / (tj - t0 - .06))), push = cl((t - (tj - .06)) / .06);
      return { phase: 'anticip', legIK: { hip: [0, lerp(170 * a, -60, push)], L: [-70 * a, 0], R: [70 * a, 0], kneeOut: .55, rotL: -10 * a, rotR: 10 * a }, squash: .12 * a * (1 - push) - .05 * push, head: [0, 30 * a, -6 * a], pose: arms([lerp(-10, 260, a), lerp(470, 200 * (1 - push) - 420 * push, a)]) }; }
    if (t < tl) { // EN EL AIRE: se estira al despegar, recoge (bolita) en el pico, se vuelve a estirar para caer
      const u = (t - tj) / (tl - tj), tuck = Math.sin(cl((u - .05) / .85) * Math.PI) ** .8, legs = lerp(0, 1, tuck);
      return { phase: 'air', u, shadow: false, noShadow: true, spin: flip * E.inOut(cl((u - .06) / .86)), legIK: { hip: [0, -40 * (1 - tuck)], L: [55 * legs, -480 * legs], R: [-55 * legs, -480 * legs], rotL: -35 * legs, rotR: 35 * legs },
        squash: -.08 * (1 - tuck) * (u < .25 ? 1 : 0), head: [0, 30 * tuck, -10 * tuck], pose: arms([lerp(240, 130, tuck), lerp(-430, 230, tuck)]) }; }
    const u = t - tl; // ATERRIZAJE: amortigua con las rodillas, rebota un poco y se recupera (con algo de exceso)
    const sink = u < .08 ? u / .08 : Math.exp(-(u - .08) * 5.5) * Math.cos((u - .08) * 11), rec = E.out(cl((u - .1) / .35));
    return { phase: 'land', legIK: { hip: [0, 170 * sink], L: [-70 * (1 - rec * .6), 0], R: [70 * (1 - rec * .6), 0], kneeOut: .55, rotL: -10 * (1 - rec), rotR: 10 * (1 - rec) }, squash: .14 * Math.max(0, sink), head: [0, 25 * sink + spring(t, tl + .05, -14, 1.6, 4), 0],
      pose: arms([lerp(330, 260, rec), lerp(-60, -420, rec)]) };
  }
  // EQUILIBRIO sobre algo que rueda o se mueve: cadera que se desplaza, pies que corrigen (uno se levanta), brazos que compensan, cabeza a la contra con retraso.
  function balance(t, o = {}) { const amp = o.amp ?? 1, w = (noise(t * 1.1, o.seed || 1) + (o.extra || 0)) * amp, wl = noise((t - .12) * 1.1, o.seed || 1) * amp; // wl = lo mismo con retraso (follow-through)
    const step = Math.max(0, Math.sin(t * (o.step ?? 7))) * (Math.abs(w) > .35 ? 1 : .35);   // pasitos de corrección más grandes cuando se va
    return { lean: 14 * w, legIK: { hip: [70 * w, 90 + 40 * Math.abs(w)], L: [-25 * w, w > 0 ? -70 * step : 0], R: [-25 * w, w < 0 ? -70 * step : 0], rotL: w > 0 ? -12 * step : 0, rotR: w < 0 ? 12 * step : 0 },
      head: [10 * wl, 0, -12 * wl], pose: { L: { d: [330, -40 - 240 * wl], hand: 'open' }, R: { d: [330, -40 + 240 * wl], hand: 'open' } } }; }
  // ANDAR con rodillas (sustituye al walk rígido): ph = fase en radianes, avanza ~ 2π por cada 2 pasos
  function walk(ph, amp = 1) { const s = Math.sin(ph), c = Math.cos(ph);
    return { legIK: { hip: [0, 18 * amp * Math.abs(c) - 10], L: [60 * amp * s, -70 * amp * Math.max(0, c)], R: [-60 * amp * s, -70 * amp * Math.max(0, -c)] }, lean: 2 * s * amp, head: [0, 6 * Math.abs(c), 2 * s],
      pose: { L: { d: [20, 470 - 0], hand: 'fist' }, R: { d: [20, 470], hand: 'fist' } }, armSwing: s }; }
  G.MOV = { E, keys, spring, noise, cr, camPath, follow, jump, balance, walk, mix, lerp, cl };
})(typeof window !== 'undefined' ? window : globalThis);
if (typeof module !== 'undefined') module.exports = globalThis.MOV;
