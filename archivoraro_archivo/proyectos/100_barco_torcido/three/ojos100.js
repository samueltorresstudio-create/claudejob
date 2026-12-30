// ojos100.js — con los ojos muy abiertos (k_sorpresa, k_miedo) el bigote del capitán y del vecino y el monóculo del enemigo se montaban en los ojos y la boca. Va el ÚLTIMO en comp100.html.
// Copia de esas dos caras solo para ellos: ojos del mismo tamaño y algo más arriba, boca más abajo.
(() => {
  const pares = q => { const n = q.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; };
  const lim = L => { const p = L.flat(), y = p.map(a => a[1]), x = p.map(a => a[0]); return { x: (Math.min(...x) + Math.max(...x)) / 2, y: (Math.min(...y) + Math.max(...y)) / 2, y0: Math.min(...y), y1: Math.max(...y) }; };
  const Q = { cq: 1, vz: 1, ee: 1 }, SUBE = 24, BOCA = 1062, E = 1;   // 26-12, el usuario: «son los ojos y la boca, que son como muy pequeños» → tamaño entero; solo el del monóculo algo menor
  const ojo = (p, O, k) => { const c = O.x + Math.sign(p[0] - O.x) * (k < 1 ? 113 : 107); return [c + (p[0] - O.x - Math.sign(p[0] - O.x) * 107) * k, O.y - SUBE + (p[1] - O.y) * k]; };   // cada ojo se encoge sobre su propio centro
  const cara = (f, w) => { if (f !== 'k_sorpresa' && f !== 'k_miedo') { if (w !== 'ee' || !/^k_\w+$/.test(f || '') || !CARAS_CALCO[f]) return f; const E1 = f + '~e';   // el del monóculo: la boca algo más abajo, para que el aro no la pise
      if (!CARAS_CALCO[E1]) { CARAS_CALCO[E1] = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares).map(P => { const d = lim([P]).y > 888 ? 36 : 0; return 'M' + P.map(p => p[0].toFixed(1) + ',' + (p[1] + d).toFixed(1)).join('L') + 'Z'; }).join(''); if (typeof CARAS_OK83 !== 'undefined') CARAS_OK83.push(E1); } return E1; } const OJO = w === 'ee' ? .88 : 1, K = f + (w === 'ee' ? '~e' : '') + '~g';
    if (!CARAS_CALCO[K]) { const S = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares), b = P => lim([P]).y > 888, B = lim(S.filter(b)), c = S.filter(P => !b(P)).sort((p, q) => lim([p]).y - lim([q]).y), cej = new Set(c.slice(0, 2)), O = lim(c.slice(2));
      CARAS_CALCO[K] = S.map(P => 'M' + P.map(p => (b(P) ? [B.x + (p[0] - B.x) * E, (w === 'ee' ? 1022 : BOCA) + (p[1] - B.y) * E] : cej.has(P) ? [p[0], p[1] - SUBE + (w === 'ee' ? -8 : 8)] : ojo(p, O, OJO)).map(v => v.toFixed(1)).join(',')).join('L') + 'Z').join(''); if (typeof CARAS_OK83 !== 'undefined') CARAS_OK83.push(K); }
    return K; };
  const _p = PJ82; PJ82 = ch => { if (!Q[ch.who] || ch.svgx || ch.nuca) return _p(ch); const q = Object.assign({}, ch, { face: cara(ch.face, ch.who) }); if (ch.cara) q.cara = Object.assign({}, ch.cara, { de: cara(ch.cara.de, ch.who) }); return _p(q); };
})();
