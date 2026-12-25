// mejoras89.js (25-12-2026, «aplícalo a todo») · quién mira a quién, caras nuevas, golpes y suciedad del 89. Lo usa personajes_v2/aplicar.js (después de resolver89.js). T = tiempos de «video89.py tiempos».
// El herrero no levanta la vista de su escopeta: sus miradas son las que ya tenía, salvo al final, con el sargento.
module.exports = T => { const Z9 = 999, { CUT1, CUT2, B0, BUM, DOM, H6, H7, IR } = T, CINCO = ['v1', 'v2', 'v3', 'v4', 'v5'], BAN = ['b1', 'b2', 'b3', 'b4', 'b5'], ab = T.ABAN; return {
  cortes: [CUT1, CUT2],
  caras: [ // [quién, desde, hasta, cara de antes, cara nueva]
    ['tp', T.TIRO + .5, 9.2, 'k_sorpresa', 'k_miedo'], ['lg', 9, 11, 'k_sorpresa', 'k_miedo'],
    ['tp', 18.5, 20.45, 'k_contento', 'k_carcajada'], ['lg', 18.5, 20.5, 'k_contento', 'k_carcajada'],
    [ 'sg', 13.3, H6, 'k_esfuerzo', 'k_preocupado'], ['sg', 23.4, 26.8, 'k_sorpresa', 'k_miedo'], ['tp', 23.4, 26.8, 'k_sorpresa', 'k_miedo'], ['lg', 23.4, 26.8, 'k_sorpresa', 'k_miedo'],
    ['v1', 28.5, 29.8, 'k_contento', 'k_carcajada'], ['v2', 27.3, 29.8, 'k_contento', 'k_carcajada'], ['v4', 26, 27.6, 'k_chulo', 'k_malvado'], ['v4', 28.4, 29.8, 'k_chulo', 'k_malvado'], ['v2', 29.75, 30.8, 'k_chulo', 'k_malvado'],
    ['tp', 32.7, 34.7, 'k_sorpresa', 'k_miedo'], ['lg', 32.7, 34.7, 'k_sorpresa', 'k_miedo'], ['v1', 36.2, CUT1, 'k_chulo', 'k_malvado'], ['v4', 34.6, 36.0, 'k_chulo', 'k_malvado'],
    ['b1', 40.35, ab + .25, 'k_contento', 'k_carcajada'], ['b2', 40.35, ab + .25, 'k_contento', 'k_carcajada'], ['b4', 40.35, ab + .25, 'k_contento', 'k_carcajada'], ['b5', 40.35, ab + .25, 'k_contento', 'k_carcajada'],
    ['pj', T.DEDO + .7, ab + .8, 'k_chulo', 'k_malvado'], ['pj', ab + .7, CUT2, 'k_contento', 'k_carcajada'], ...BAN.map(b => [b, ab + .75, CUT2, 'k_sorpresa', 'k_miedo']),
    ['sg', CUT2, 46.65, 'k_sorpresa', 'k_preocupado'], ['tp', 49.7, BUM - .05, 'k_sorpresa', 'k_miedo'],
    ...CINCO.map((v, i) => [v, DOM + i * .13 + .46, Z9, 'k_sorpresa', 'k_dolor']),
    ['tp', 62.65, 64.0, 'k_contento', 'k_carcajada'], ['sg', 62.15, 64.0, 'k_chulo', 'k_orgullo'], ['lg', 66.3, H7, 'k_contento', 'k_carcajada']],
  miradas: [
    { quien: 'tp', t: .1, a: 'pt' }, { quien: 'tp', t: T.TIRO - .02, a: 'libre' }, { quien: 'sg', t: T.CAE + .1, a: 'pt' }, { quien: 'sg', t: 7.9, a: 'libre' }, { quien: 'sg', t: 11.0, a: 'pt' }, { quien: 'sg', t: 13.0, a: 'libre' }, { quien: 'sg', t: 17.65, a: 'pt' },
    { quien: 'tp', t: 17.7, a: 'sg' }, { quien: 'lg', t: 18.0, a: 'sg' }, { quien: 'tp', t: 19.45, a: 'lg' }, { quien: 'lg', t: 19.62, a: 'tp' }, { quien: 'sg', t: 19.9, a: 'tp' },
    { quien: ['tp', 'lg', 'sg'], t: IR + .1, a: 'pt' }, { quien: ['tp', 'lg', 'sg'], t: 23.1, a: 'libre' },
    { quien: 'v1', t: 27.1, a: 'v2' }, { quien: 'v2', t: 27.55, a: 'v1' }, { quien: 'v4', t: 27.6, a: 'v5' }, { quien: 'v5', t: 27.75, a: 'v4' }, { quien: ['v1', 'v2', 'v4', 'v5'], t: 28.45, a: 'libre' },
    { quien: 'lg', t: 32.35, a: 'tp' }, { quien: 'tp', t: 32.45, a: 'lg' }, { quien: ['lg', 'tp'], t: 32.85, a: 'libre' },
    { quien: 'v1', t: 35.5, a: 'v2' }, { quien: 'v5', t: 35.55, a: 'v4' }, { quien: 'v2', t: 35.65, a: 'v3' }, { quien: 'v4', t: 35.7, a: 'v3' }, { quien: CINCO, t: 36.4, a: 'libre' },
    { quien: BAN, t: CUT1, a: 'pj' }, { quien: ['b1', 'b2', 'b4', 'b5'], t: T.UNO + .4, a: 'b3' }, { quien: 'pj', t: T.UNO + .35, a: 'b3' }, { quien: 'pj', t: 41.45, a: 'libre' }, { quien: ['b1', 'b2', 'b4', 'b5'], t: T.DEDO + .55, a: 'pj' }, { quien: 'b2', t: ab + 1.0, a: 'b3' }, { quien: 'b4', t: ab + 1.05, a: 'b5' }, { quien: 'pj', t: ab, a: 'b3' },
    { quien: ['sg', 'tp'], t: CUT2, a: 'pt' }, { quien: ['sg', 'tp'], t: 46.75, a: 'libre' }, { quien: 'tp', t: 50.3, a: 'sg' }, { quien: ['sg', 'tp'], t: 51.95, a: 'pt' }, { quien: ['sg', 'tp'], t: BUM, a: 'libre' },
    { quien: ['sg', 'tp'], t: 61.0, a: 'libre' }, { quien: 'tp', t: 64.75, a: 'sg' }, { quien: 'lg', t: 65.3, a: 'tp' }, { quien: 'tp', t: 65.5, a: 'lg' }, { quien: 'lg', t: 66.2, a: 'sg' }, { quien: 'tp', t: 66.3, a: 'sg' }, { quien: 'sg', t: 66.1, a: 'pt' }, { quien: 'pt', t: 65.85, a: 'sg' }, { quien: 'pt', t: 66.42, a: 'libre' }],
  golpes: [
    { quien: ['sg', 'tp'], t: BUM + .05, tipo: 'temblor', fuerza: .7 }, { quien: 'lg', t: H7 + .04, tipo: 'casco', fuerza: .4 }],
  sucio: [{ quien: 'pt', t: BUM + .05, a: .32, en: .4 }, { quien: ['sg'][0], t: BUM + .1, a: .3, en: .4 }, { quien: 'tp', t: BUM + .1, a: .34, en: .4 }, ...CINCO.map((v, i) => ({ quien: v, t: DOM + i * .13 + .4, a: .55, en: .3 }))],
  frenteOriginal: 1, sinMirar: [], fijo: () => false }; };
