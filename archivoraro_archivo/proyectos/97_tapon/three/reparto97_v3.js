// reparto97_v3.js — golpes del casco y un rasgo propio de cada uno (va después de pj_v3.js; lo pone poner.py)
mas3('po', () => aranazo3([[770, 330, 54, -24], [380, 300, 40, 30]]), ['tizne']);
mas3('sg', null, []);
mas3('f1', null, ['barbaDias']);
mas3('f2', null, []);
mas3('ca', null, []);
mas3('m1', () => abolla3([[810, 330, 1, 30]]) + aranazo3([[400, 360, 52, -30]]), []);
mas3('m2', () => abolla3([[380, 340, 1, -30]]) + aranazo3([[790, 370, 44, 30]]), ['barbaDias']);
mas3('m3', () => aranazo3([[800, 350, 50, -28], [770, 380, 36, -20]]), ['tizne']);
mas3('fr', null, []);

// 25-12-2026 · cara de contento centrada: venía corrida a la derecha y con las cejas torcidas. Ojos v5 y boca al centro; cejas de k_orgullo (rectas y en espejo).
(() => { const C = CARAS_CALCO, tr = q => q.split(/(?=M)/).filter(s => s.trim()), pt = s => { const n = s.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; }, m = P => [0, 1].map(i => (Math.min(...P.map(p => p[i])) + Math.max(...P.map(p => p[i]))) / 2);
  if (!C.k_contento || !C.k_orgullo) return; const T = tr(C.k_contento).map(pt).sort((a, b) => m(a)[1] - m(b)[1]), O = tr(C.k_orgullo).map(pt).sort((a, b) => m(a)[1] - m(b)[1]), oj = m(T.slice(2, 4).flat()), oo = m(O.slice(2, 4).flat()), dx = oo[0] - oj[0];
  const mv = (P, x, y) => 'M' + P.map(p => (p[0] + x).toFixed(1) + ',' + (p[1] + y).toFixed(1)).join('L') + 'Z'; C.k_contento = [...O.slice(0, 2).map(P => mv(P, 0, oj[1] - oo[1] - 6)), ...T.slice(2).map(P => mv(P, dx, 0))].join(''); })();
