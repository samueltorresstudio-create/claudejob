// reparto89_v3.js · golpes de los cascos y un rasgo propio por personaje (va después de pj_v3.js)
for (const w of ['pt', 'pj']) mas3(w, null, []);          // ya lleva su tirita
mas3('sg', null, ['cicatriz']);
mas3('tp', () => abolla3([[430, 360, .8, -22]]), ['tizne']);
mas3('lg', null, ['barbaDias']);
for (const p of ['v', 'b']) { mas3(p + 1, null, []); mas3(p + 2, null, ['barbaDias']); mas3(p + 3, () => abolla3([[770, 330, .9, 26]]) + aranazo3([[430, 380, 54, -24]]), []); mas3(p + 4, null, []); mas3(p + 5, null, []); }
// el parche va en su ojo de verdad (lo coloca pj_v4), con la goma por detrás de las cejas
for (const w of ['v4', 'b4']) { CAST82[w].faceTop = (id, f) => pintura89(f, '#6b5637'); CAST82[w].sobreOjos = ([x, y]) => TINTA(`M${x - 250},${y - 104} L${x + 430},${y - 60}`, 15) + FORMA(`M${x - 82},${y - 74} h160 q10,120 -80,134 q-90,-14 -80,-134Z`, '#26221f', 9) + `<path d="M${x - 44},${y - 42} q40,-16 70,-4" stroke="#6a625a" stroke-width="10" fill="none" stroke-linecap="round"/>`; }
// hasta dónde bajan casco, sombrero o pelo (medir_tope.js): las cejas no se quedan escondidas
for (const [w, t] of Object.entries({ pt: 596, pj: 596, sg: 488, tp: 592, lg: 608, v1: 666, v2: 625, v3: 665, v4: 570, v5: 636, b1: 666, b2: 625, b3: 665, b4: 570, b5: 636 })) if (CAST82[w]) CAST82[w].tope = t;
