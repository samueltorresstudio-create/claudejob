// mejoras92.js (25-12-2026, «aplícalo a todo») · quién mira a quién, caras nuevas, golpes y suciedad del 92. Lo usa personajes_v2/aplicar.js. T = tiempos de «video92.py tiempos»: con la voz se recoloca solo.
module.exports = T => { const Z = 999, arriba = { dir: [0, -1] }; return {
  cortes: T.CORTES,
  caras: [ // [quién, desde, hasta, cara de antes, cara nueva]
    ['b1', T.T_BU, T.T_OYE - .1, 'k_contento', 'k_carcajada'], ['b2', T.T_BU, T.T_SALE + .5, 'k_contento', 'k_carcajada'], ['lv', T.T_PLOF, T.T_SALE + .5, '*', 'k_malvado'],
    ['gn', T.T_GIRA, T.T0[8] - .2, 'k_contento', 'k_carcajada'], ['gn', T.T_VAC + .7, T.T_REC + .4, 'k_sorpresa', 'k_miedo'], ['gn', T.T_DEV, Z, '*', 'k_miedo'],
    ['ni', T.T_CAB - .07, T.T_CAB + .45, '*', 'k_dolor'],
    ['cp', T.T_IMP, T.T_FI + 1, '*', 'k_miedo'], ['b1', T.T_IMP, T.T_FIN_F - .3, '*', 'k_miedo'], ['b2', T.T_IMP, T.T_FIN_F - .3, '*', 'k_miedo'], ['b1', T.T_FIN_F - .3, T.T_REC + .1, '*', 'k_contento'],
    ['b1', T.T_VU, Z, 'k_contento', 'k_carcajada'], ['b2', T.T_VU, Z, 'k_contento', 'k_carcajada']],
  miradas: [
    { quien: 'cp', t: T.T_CP, a: 'lv' }, { quien: 'cp', t: T.T_F2 + .05, a: [1.22, 1.96, -.7] }, { quien: 'cp', t: T.T_PIDE - .2, a: 'lv' },
    { quien: 'cp', t: T.T_CALZ - .1, a: [4.02, 2.0, -.6] }, { quien: 'cp', t: T.T_BU + .7, a: 'b1' }, { quien: 'cp', t: T.T_OYE + .8, a: 'lv' }, { quien: 'cp', t: T.T_PLOF + .1, a: 'b1' },
    { quien: 'b1', t: T.T_BU, a: 'lv' }, { quien: 'b2', t: T.T_BU, a: 'lv' }, { quien: 'b2', t: T.T_BU + 1.3, a: 'b1', cab: .6 }, { quien: 'b2', t: T.T_OYE + .2, a: 'lv' }, { quien: 'b2', t: T.T_PLOF + .05, a: 'b1' }, { quien: 'lv', t: T.T_OYE + .1, a: 'b1' },
    { quien: ['cp', 'b1', 'b2'], t: T.C2, a: arriba }, { quien: 'cp', t: T.T_IMP + .2, a: [0, 1.4, -.7] }, { quien: 'b1', t: T.T_IMP + .3, a: [1.3, 1.5, -.7] }, { quien: 'b2', t: T.T_IMP + .25, a: [-.6, 1.5, -.7] }, { quien: 'cp', t: T.T_FI + 1.35, a: 'lv' }, { quien: 'b2', t: T.T_FIN_F, a: 'lv' }, { quien: 'b1', t: T.T_FIN_F + .12, a: 'cp' },
    { quien: ['b1', 'b2'], t: T.T_REC, a: 'lv' }, { quien: 'cp', t: T.T_REC, a: 'lv' }, { quien: 'cp', t: T.T_TR3 - .45, a: { dir: [-.5, .7] } }, { quien: 'cp', t: T.T_MIL + .05, a: 'lv' },
    { quien: 'cp', t: T.T_VU, a: [-.16, 1.62, .3] }, { quien: 'b2', t: T.T_VU, a: 'cp' }, { quien: 'b1', t: T.T_VU, a: 'cp' }, { quien: 'lv', t: T.T_VU, a: 'cp' }, { quien: 'lv', t: T.T_LEV + .3, a: [-.16, 1.62, .3] }, { quien: 'cp', t: T.T_Y - .15, a: 'lv' }, { quien: 'b2', t: T.T_Y + .3, a: 'lv', cab: .7 }],
  golpes: [
    { quien: 'cp', t: T.T_FR, tipo: 'casco', fuerza: .35 }, { quien: 'cp', t: T.T_F2 + .04, tipo: 'casco', fuerza: .8 }, { quien: 'cp', t: T.T_NU + .12, tipo: 'casco', fuerza: .7 }, { quien: 'b1', t: T.T_PLOF + .02, tipo: 'casco', fuerza: .8 },
    { quien: ['cp', 'b1', 'b2'], t: T.T_IMP + .05, tipo: 'temblor', fuerza: .5 }, { quien: ['cp', 'b1', 'b2'], t: T.T_IMP + 1.4, tipo: 'temblor', fuerza: .35 }, { quien: ['cp', 'b1', 'b2', 'lv'], t: T.T_MIL + .03, tipo: 'temblor', fuerza: .8 }, { quien: 'gn', t: T.T_TODO + .1, tipo: 'casco', fuerza: .4 }],
  sucio: [ // el lavandero, siempre limpio: es la gracia
    { quien: 'cp', t: T.T_NU, a: .30 }, { quien: 'ni', t: T.T_CAB, a: .22 }, { quien: 'cp', t: T.T_IMP + 1.4, a: .42, en: .5 }, { quien: 'b1', t: T.T_IMP + .4, a: .28, en: .4 }, { quien: 'b2', t: T.T_IMP + .6, a: .28, en: .4 }, { quien: 'gn', t: T.T_LLEGA, a: .5, en: .4 }],
  fijo: (c, t, s) => (t > T.T_DEV - .05 && t < T.T_VU) || ((c._id || c.who) === 'lv' && ((t > T.T_TIR - .3 && t < T.T_NU) || (t > T.T_PLOF - .16 && t < T.T_PLOF + .1))) }; };
