// mejoras91.js (25-12-2026, «aplícalo a todo») · quién mira a quién, caras nuevas, golpes y suciedad del 91. Lo usa personajes_v2/aplicar.js. T = tiempos de «video91.py tiempos»: con la voz se recoloca solo.
// El barbero NO mira a nadie («Él ni se gira»): es la gracia. Miran los demás.
module.exports = T => { const Z = 999, c = x => T.C0 + T.V[x], molino = [0, 4.6, -43]; return {
  cortes: [T.T_CAN, T.T_CAN + .33, T.T_CAN2, T.T_HOMBRO, T.T_V4, T.T_GATI, T.T_VUELO, T.T_NUCA, T.T_COCHE, T.T_VUELTA, T.C0, c('T_SW'), c('T_OUT'), T.C0 + 4.62, c('T_GAT'), c('T_B'), c('T_GO'), c('T_RET')],
  caras: [ // [quién, desde, hasta, cara de antes, cara nueva]
    ['sj', 0, T.T_LANZA - .6, 'k_sorpresa', 'k_miedo'], ['sj', c('T_OUT'), c('T_B'), 'k_sorpresa', 'k_miedo'], ['sj', T.TP + .25, Z, 'k_rabia', 'k_orgullo'],
    ['bb', T.RAS[0] - .1, T.T_BU - .1, 'k_chulo', 'k_orgullo'],
    ['bu', T.T_BU - .2, T.T_OYE - .1, 'k_contento', 'k_carcajada'], ['bl', T.T_BU - .2, T.T_BORLA, 'k_contento', 'k_carcajada'], ['bl', T.T_BORLA + .7, T.T_VUELO, 'k_sorpresa', 'k_miedo'],
    ['fr', T.T_G[2], T.T_NUCA, 'k_chulo', 'k_malvado'], ['fr', T.C0, c('T_HIT'), 'k_chulo', 'k_malvado'], ['fr', c('T_HOOK'), c('T_RET'), 'k_sorpresa', 'k_miedo'],
    ['e2', T.TS, Z, 'k_contento', 'k_carcajada'], ['bu', T.TP, Z, 'k_contento', 'k_carcajada']],
  miradas: [
    { quien: 'sj', t: T.T0[1] - .3, a: 'bb' }, { quien: 'sj', t: T.T_CAZ, a: molino }, { quien: 'sj', t: T.T_TU - .05, a: 'bb' }, { quien: 'sj', t: T.T_DESV + .04, a: molino }, { quien: 'sj', t: T.T_DESV + .75, a: 'bb' },
    { quien: 'e2', t: T.T_CAE, a: 'bb' }, { quien: 'e2', t: T.T_CAE + 1.1, a: 'sj' }, { quien: 'e2', t: T.T_CAE + 1.9, a: 'bb', cab: .7 },
    { quien: ['bu', 'bl'], t: T.T_BU, a: 'bb' }, { quien: 'bl', t: T.T_BU + .8, a: 'bu' }, { quien: 'bu', t: T.T_BU + 1.0, a: 'bl' }, { quien: 'bl', t: T.T_BORLA + .06, a: { dir: [-.2, -1] } }, { quien: 'bu', t: T.T_BORLA + .12, a: 'bl' }, { quien: 'bu', t: T.T_OYE - .1, a: 'bb' }, { quien: 'bl', t: T.T_CORTA + .06, a: 'bu' }, { quien: 'bu', t: T.T_CORTA + .05, a: { dir: [0, -1] } },
    { quien: 'sj', t: T.TE - .5, a: 'bb' }, { quien: 'sj', t: T.TS + .1, a: { dir: [0, 0] } }, { quien: 'bb', t: T.TS + .35, a: 'sj' }, { quien: 'bu', t: T.TS + .2, a: 'sj' }, { quien: 'e2', t: T.TS + .3, a: 'sj' }, { quien: 'bu', t: T.TZ + .1, a: 'e2' }, { quien: 'e2', t: T.TZ + .2, a: 'bu' }],
  golpes: [
    { quien: 'sj', t: T.T_PLAF + .02, tipo: 'temblor', fuerza: .3 }, { quien: 'sj', t: T.T_CAZ, tipo: 'casco', fuerza: .7 }, { quien: 'sj', t: T.T_DESV + .02, tipo: 'casco', fuerza: .4 }, { quien: 'sj', t: T.T_CAE, tipo: 'casco', fuerza: .4 },
    { quien: 'sj', t: c('T_B') + .03, tipo: 'casco', fuerza: 1 }, { quien: 'sj', t: T.TS, tipo: 'casco', fuerza: .9 }, { quien: ['bu', 'e2'], t: T.TZ + .02, tipo: 'temblor', fuerza: .4 }],
  sucio: [ // el barbero, siempre impecable
    { quien: 'sj', t: c('T_B') + .05, a: .32, en: .3 }, { quien: 'bu', t: T.T_CORTA, a: .2 }],
  // manos que hacen algo exacto (brocha, navaja, toalla, cuerda, peine, fusil): tal cual estaban
  fijo: (k, t, s) => { const w = k._id || k.who, en = (a, b) => t >= a && t <= b;
    if (w === 'bb') return en(0, T.T_CAN2 + .05) || en(T.T_ESP0 - .1, T.T_PLAF) || en(T.T_DEDO - .1, T.T_DEDO + .8) || en(T.T_DESV - .16, T.T_DESV + .15) || en(T.T_NUDO2 - 1.7, T.T_BU - .15) || en(T.T_CORTA - .28, T.T_CORTA + .2) || en(T.C0, c('T_ASOMA') + .9) || en(c('T_ENR') - .1, c('T_B') + .3) || en(T.TZ - .22, T.TZ + .12);
    if (w === 'sj') return en(T.T_LANZA - .55, T.T_LANZA + .15); if (w === 'fr') return !!k.arma || en(c('T_HOOK'), c('T_RET')); if (w === 'bu') return en(T.T_OYE - .1, T.T_CORTA); return false; } }; };
