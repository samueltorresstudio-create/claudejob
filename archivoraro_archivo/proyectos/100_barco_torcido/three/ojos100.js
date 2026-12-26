// ojos100.js — con los ojos muy abiertos (k_sorpresa, k_miedo) el bigote del capitán y del vecino y el monóculo del enemigo se montaban en los ojos y la boca. Va el ÚLTIMO en comp100.html.
// Copia de esas dos caras solo para ellos: ojos del mismo tamaño y algo más arriba, boca más abajo.
(() => {
  const pares = q => { const n = q.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; };
  const lim = L => { const p = L.flat(), y = p.map(a => a[1]), x = p.map(a => a[0]); return { x: (Math.min(...x) + Math.max(...x)) / 2, y: (Math.min(...y) + Math.max(...y)) / 2, y0: Math.min(...y), y1: Math.max(...y) }; };
  const Q = { cq: 1, vz: 1, ee: 1 }, SUBE = 24, BOCA = 1062, E = 1;   // 26-12, el usuario: «son los ojos y la boca, que son como muy pequeños» → tamaño entero; solo el del monóculo algo menor
  const cara = (f, w) => { if (f !== 'k_sorpresa' && f !== 'k_miedo') return f; const OJO = w === 'ee' ? .88 : 1, K = f + (w === 'ee' ? '~e' : '') + '~g';
    if (!CARAS_CALCO[K]) { const S = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares), b = P => lim([P]).y > 888, B = lim(S.filter(b)), c = S.filter(P => !b(P)).sort((p, q) => lim([p]).y - lim([q]).y), cej = new Set(c.slice(0, 2)), O = lim(c.slice(2));
      CARAS_CALCO[K] = S.map(P => 'M' + P.map(p => (b(P) ? [B.x + (p[0] - B.x) * E, BOCA + (p[1] - B.y) * E] : cej.has(P) ? [p[0], p[1] - SUBE + 8] : [O.x + (p[0] - O.x) * OJO, O.y0 - SUBE + (p[1] - O.y0) * OJO]).map(v => v.toFixed(1)).join(',')).join('L') + 'Z').join(''); if (typeof CARAS_OK83 !== 'undefined') CARAS_OK83.push(K); }
    return K; };
  const _p = PJ82; PJ82 = ch => { if (!Q[ch.who] || ch.svgx || ch.nuca) return _p(ch); const q = Object.assign({}, ch, { face: cara(ch.face, ch.who) }); if (ch.cara) q.cara = Object.assign({}, ch.cara, { de: cara(ch.cara.de, ch.who) }); return _p(q); };
})();
