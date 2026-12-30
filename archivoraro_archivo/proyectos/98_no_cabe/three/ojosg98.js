// ojosg98.js — el sargento (sg): con los ojos muy abiertos (k_sorpresa) el bigote le tapaba el borde de abajo de los ojos. Va el ÚLTIMO en comp98.html (después de pj_v5.js).
// Copia de la cara solo para él: ojos y cejas algo más arriba y la boca más abajo; el bigote va con la boca, así que baja con ella (también al cambiar de cara).
(() => {
  const pares = q => { const n = q.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; };
  const lim = L => { const p = L.flat(), y = p.map(a => a[1]), x = p.map(a => a[0]); return { x: (Math.min(...x) + Math.max(...x)) / 2, y: (Math.min(...y) + Math.max(...y)) / 2, y0: Math.min(...y), y1: Math.max(...y) }; };
  const SUBE = 30, BOCA = 1048, E = .78, OJO = .86, K = 'k_sorpresa~sg';
  const cara = f => { if (f !== 'k_sorpresa') return f;
    if (!CARAS_CALCO[K]) { const S = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares), b = P => lim([P]).y > 888, B = lim(S.filter(b)), c = S.filter(P => !b(P)).sort((p, q) => lim([p]).y - lim([q]).y), cej = new Set(c.slice(0, 2)), O = lim(c.slice(2));
      CARAS_CALCO[K] = S.map(P => 'M' + P.map(p => (b(P) ? [B.x + (p[0] - B.x) * E, BOCA + (p[1] - B.y) * E] : cej.has(P) ? [p[0], p[1] - SUBE + 6] : [O.x + (p[0] - O.x) * OJO, O.y0 - SUBE + (p[1] - O.y0) * OJO]).map(v => v.toFixed(1)).join(',')).join('L') + 'Z').join(''); if (typeof CARAS_OK83 !== 'undefined') CARAS_OK83.push(K); }
    return K; };
  const _p = PJ82; PJ82 = ch => { if (ch.who !== 'sg' || ch.svgx || ch.nuca) return _p(ch); const q = Object.assign({}, ch, { face: cara(ch.face) }); if (ch.cara) q.cara = Object.assign({}, ch.cara, { de: cara(ch.cara.de) }); return _p(q); };
})();
