// mejoras90.js (25-12-2026, «aplícalo a todo») · quién mira a quién, caras nuevas, golpes y suciedad del 90. Lo usa personajes_v2/aplicar.js (después de resolver90.js). T = tiempos de «video90.py tiempos»: con la voz se recoloca solo.
// El pintor «ni se gira»: mira lo que pinta (video90.py con PERSONAJES=1). Al vecino solo lo mira en «¡Escóndelo!», en la cocina y al darle el bote.
module.exports = T => { const Z9 = 999, { A, Z, P } = T, arriba = { dir: [0, -1] }; return {
  cortes: [...T.SW, T.CUT1, T.CUT2, T.TV1, T.TW + .1, T.TV2 + .23, T.TX],
  caras: [ // [quién, desde, hasta, cara de antes, cara nueva]
    ['vb', 0, A.e6 - .95, 'k_contento', 'k_carcajada'], ['me', 0, A.e3 + .3, 'k_contento', 'k_carcajada'], ['vb', A.e6 - .9, A.f1 + .2, '*', 'k_orgullo'],
    ['hz', T.SW[0], T.TT - .3, 'k_chulo', 'k_malvado'], ['hz', T.TI + .2, A.b3 - .1, 'k_contento', 'k_carcajada'], ['hz', A.b3 - .1, T.SW[1], 'k_chulo', 'k_orgullo'], ['ay', T.TT + .8, T.SW[1], 'k_contento', 'k_carcajada'],
    ['vb', T.TG + 1.0, T.CUT1, 'k_sorpresa', 'k_miedo'], ['me', T.TG + 1.0, T.CUT1, 'k_sorpresa', 'k_miedo'], ['pi', P.g3[4], T.CUT1, 'k_contento', 'k_orgullo'],
    ['vb', A.h3 - .4, P.h3[2] + .15, 'k_sorpresa', 'k_preocupado'],
    ['vb', T.CUT2, A.k1 + .3, 'k_sorpresa', 'k_miedo'], ['me', T.CUT2, T.TB, 'k_sorpresa', 'k_miedo'], ['vb', A.k1 + .3, T.TB + .1, 'k_sorpresa', 'k_miedo'], ['pi', P.i2[0], P.i3[0], 'k_contento', 'k_malvado'],
    ['hz', T.TW, A.j2 + .05, 'k_contento', 'k_carcajada'], ['hz', A.j2, Z.j2, 'k_chulo', 'k_malvado'], ['hz', Z.j2 - .4, A.j3, 'k_contento', 'k_carcajada'], ['hz', A.j3, T.TB, 'k_rabia', 'k_malvado'], ['ay', T.TW, A.j3, 'k_contento', 'k_carcajada'],
    ['pi', T.TB + .15, T.TX, 'k_contento', 'k_carcajada'], ['hz', T.TJ + .75, Z.l2, 'k_sorpresa', 'k_miedo'], ['ay', T.TJ + .4, Z.l2, 'k_sorpresa', 'k_miedo'],
    ['vb', P.m2[1], Z.m2 + .1, 'k_chulo', 'k_preocupado'], ['me', Z.m2, Z9, 'k_contento', 'k_carcajada']],
  miradas: [
    { quien: 'vb', t: 0, a: 'pi' }, { quien: 'me', t: 0, a: 'vb' }, { quien: 'vb', t: 2.2, a: 'me' }, { quien: 'vb', t: 3.6, a: 'pi' }, { quien: 'me', t: 3.8, a: 'pi' },
    { quien: 'ay', t: T.TI + .3, a: 'hz' },
    { quien: 'vb', t: T.SW[1], a: 'pi' }, { quien: 'me', t: T.SW[1], a: 'vb' }, { quien: 'vb', t: Z.c2 + .25, a: 'me' }, { quien: 'me', t: Z.c2 + .5, a: 'pi' }, { quien: 'vb', t: A.e2 - .1, a: 'pi' },
    { quien: 'vb', t: A.f1 + .4, a: { dir: [.3, -.8] } }, { quien: 'ay', t: A.f2 + 1.2, a: 'hz' },
    { quien: 'pi', t: A.g2 + .08, a: 'vb' }, { quien: 'pi', t: A.g3 + .3, a: arriba }, { quien: 'me', t: T.TG + .8, a: 'vb' }, { quien: 'vb', t: T.TSU + .5, a: 'pi' },
    { quien: 'pi', t: A.h3 - .1, a: 'vb' }, { quien: 'vb', t: P.h3[2] + .15, a: 'pi' },
    { quien: 'ay', t: T.TW + .3, a: 'hz' }, { quien: 'hz', t: A.j2 + .9, a: 'ay' }, { quien: 'hz', t: A.j3 - .05, a: { dir: [.9, .1] } }, { quien: 'ay', t: A.j3 + .15, a: { dir: [.7, .1] } },
    { quien: 'vb', t: A.k1 + .5, a: 'pi' }, { quien: 'me', t: A.k1 + .6, a: 'pi' }, { quien: 'pi', t: T.TB + .75, a: 'vb' }, { quien: 'ay', t: T.TJ + .8, a: 'hz' },
    { quien: 'vb', t: Z.m1 + .1, a: 'pi' }, { quien: 'me', t: T.SW[2], a: 'vb' }, { quien: 'me', t: Z.m2 + .1, a: 'pi' }, { quien: 'pi', t: Z.m2 - .35, a: 'vb' }, { quien: 'vb', t: Z.m2 + .85, a: 'me' }],
  golpes: [
    { quien: 'hz', t: T.TT + .03, tipo: 'casco', fuerza: .4 }, { quien: 'ay', t: T.TI + .05, tipo: 'casco', fuerza: .6 }, { quien: 'vb', t: T.TL + .05, tipo: 'casco', fuerza: .5 }, { quien: 'me', t: T.TL + .05, tipo: 'casco', fuerza: .5 },
    { quien: ['vb', 'me'], t: T.TB + .05, tipo: 'temblor', fuerza: .8 }, { quien: 'pi', t: T.TB + .03, tipo: 'casco', fuerza: .7 }],
  sucio: [{ quien: 'pi', t: T.TB + .05, a: .24, en: .4 }, { quien: 'vb', t: T.TB + .1, a: .42, en: .4 }, { quien: 'me', t: T.TB + .1, a: .3, en: .4 }, { quien: ['hz'][0], t: T.TX, a: .85 }, { quien: 'ay', t: T.TX, a: .85 }],
  sinMirar: [], fijo: () => false }; };
