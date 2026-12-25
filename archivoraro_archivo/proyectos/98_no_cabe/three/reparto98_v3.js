// golpes del metal y un rasgo propio por personaje (va después de pj_v3.js)
mas3('al',()=>abolla3([[770,330,.9,28]])+aranazo3([[380,560,50,-24]]),['barbaDias']);
mas3('sg',null,[]);mas3('bu',null,['tizne']);mas3('bv',null,[]);mas3('cn',null,['tizne']);mas3('nc',null,[]);mas3('nd',null,[]);
// hasta dónde baja el gorro (medir_tope.js): las cejas no se quedan escondidas debajo
for (const [w, t] of Object.entries({ al: 624, sg: 626, bu: 620, bv: 470, cn: 590, nc: 620, nd: 620 })) CAST82[w].tope = t;

// 25-12-2026 · cara de contento centrada: venía corrida a la derecha y con las cejas torcidas. Ojos v5 y boca al centro; cejas de k_orgullo (rectas y en espejo).
(() => { const C = CARAS_CALCO, tr = q => q.split(/(?=M)/).filter(s => s.trim()), pt = s => { const n = s.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; }, m = P => [0, 1].map(i => (Math.min(...P.map(p => p[i])) + Math.max(...P.map(p => p[i]))) / 2);
  if (!C.k_contento || !C.k_orgullo) return; const T = tr(C.k_contento).map(pt).sort((a, b) => m(a)[1] - m(b)[1]), O = tr(C.k_orgullo).map(pt).sort((a, b) => m(a)[1] - m(b)[1]), oj = m(T.slice(2, 4).flat()), oo = m(O.slice(2, 4).flat()), dx = oo[0] - oj[0];
  const mv = (P, x, y) => 'M' + P.map(p => (p[0] + x).toFixed(1) + ',' + (p[1] + y).toFixed(1)).join('L') + 'Z'; C.k_contento = [...O.slice(0, 2).map(P => mv(P, 0, oj[1] - oo[1] - 6)), ...T.slice(2).map(P => mv(P, dx, 0))].join(''); })();
