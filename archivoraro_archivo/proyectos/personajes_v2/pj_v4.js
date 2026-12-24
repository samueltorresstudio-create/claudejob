// pj_v4.js (24-12-2026) · APROBADO: cambio de cara con parpadeo y pluma/bigote que se mueven con retraso. Va DESPUÉS de pj_v3.js.
// En el reparto de cada vídeo (charsNN_2d.js): bigote: 1 si lleva un bigote grande en faceTop (si la función se llama «bigote…» se detecta solo) · pluma: [n, x, y] = la pluma son los n primeros trazos del gorro y gira sobre x,y.
// Lee de cada personaje: ch.cara = { de, u } (u 0..1, cara anterior → ch.face) y ch.vida = { pluma, bigote } en grados. Los calcula mov_v2.js.
(() => {
  const pares = q => { const n = q.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; };
  const C = {}, caja = L => { const p = L.flat(), x = p.map(a => a[0]), y = p.map(a => a[1]); return { x: (Math.min(...x) + Math.max(...x)) / 2, y: (Math.min(...y) + Math.max(...y)) / 2 }; };
  // reparte las piezas de una cara: boca (con dientes), cejas (izq, der) y ojos (izq, der)
  function piezas(f) { if (C[f]) return C[f]; const S = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares), y = P => caja([P]).y, x = P => caja([P]).x;
    const boca = S.filter(P => y(P) > 888), r = S.filter(P => y(P) <= 888).sort((a, b) => y(a) - y(b)), cej = r.slice(0, 2).sort((a, b) => x(a) - x(b)), ojos = r.slice(2), m = ojos.length ? caja(ojos).x : 620;
    return C[f] = { boca, cejI: [cej[0]], cejD: [cej[1]], ojoI: ojos.filter(P => x(P) < m), ojoD: ojos.filter(P => x(P) >= m) }; }
  const pinta = (L, c, d, sx, sy) => L.map(P => 'M' + P.map(([x, y]) => (d.x + (x - c.x) * sx).toFixed(1) + ',' + (d.y + (y - c.y) * sy).toFixed(1)).join('L') + 'Z').join('');
  // ojo cerrado de parpadeo: trazo con el grosor de siempre (aplastar el ojo dejaba un hilo finísimo)
  const cerrado = (x, y, w = 122, g = 11) => { const A = [], B = [], n = 16; for (let i = 0; i <= n; i++) { const q = i / n * 2 - 1, h = 12 * (1 - q * q) - 5, r = g * (1 - .28 * q * q); A.push([x + q * w / 2, y + h - r]); B.push([x + q * w / 2, y + h + r]); }
    const pu = s => [...Array(7)].map((_, i) => { const t = -Math.PI / 2 + Math.PI * (i + 1) / 8, r = g * .72; return [x + s * (w / 2 + r * Math.cos(t)), y - 5 + s * r * Math.sin(t)]; }); return 'M' + [...A, ...pu(1), ...B.reverse(), ...pu(-1)].map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join('L') + 'Z'; };
  function mezcla(a, b, u, solo) { const A = piezas(a), B = piezas(b), e = u * u * (3 - 2 * u), sale = u < .5, N = sale ? A : B, k = Math.abs(2 * u - 1); let s = '';
    for (const r of ['cejI', 'cejD', 'ojoI', 'ojoD', 'boca']) { if (!N[r].length || !N[r][0]) continue; const c = caja(N[r]), ca = A[r][0] ? caja(A[r]) : c, cb = B[r][0] ? caja(B[r]) : c, d = { x: ca.x + (cb.x - ca.x) * e, y: ca.y + (cb.y - ca.y) * e };
      if (r[0] === 'o' && k < .5) { s += cerrado(d.x, d.y + 6); continue; }
      const kb = solo ? 1 : k, sy = r[0] === 'c' ? 1 : r === 'boca' ? .55 + .45 * kb : .35 + .65 * k; s += pinta(N[r], c, d, r === 'boca' ? .85 + .15 * kb : 1, sy); }
    return s; }
  // con bigote grande: en las caras nuevas suben ojos y cejas y bajan bigote y boca, para que el bigote no tape los ojos
  const BAJA = { k_carcajada: 18, k_dolor: 28, k_malvado: 32, k_triste: 12, k_preocupado: 14, k_miedo: 26, k_guino: 20, k_orgullo: 14 }, SUBE = 34;
  const conBigote = f => { if (!window.__BIG || !BAJA[f] || !CARAS_CALCO[f]) return f; const k = f + '#b'; if (!CARAS_CALCO[k]) CARAS_CALCO[k] = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares).map(P => { const d = caja([P]).y > 888 ? BAJA[f] : -SUBE; return 'M' + P.map(([x, y]) => x.toFixed(1) + ',' + (y + d).toFixed(1)).join('L') + 'Z'; }).join(''); return k; };
  const _f = faceT; faceT = function (f, o, id) { f = conBigote(f); let T = window.__CARA; if (T) T = { de: conBigote(T.de), u: T.u, solo: T.solo }; if (!T || !CARAS_CALCO[f] || !CARAS_CALCO[T.de] || (T.de === f && !T.solo) || T.u >= 1) return _f(f, o, id);
    CARAS_CALCO.__t = mezcla(T.de, f, T.u, T.solo); return _f('__t', Object.assign({}, o, { talk: 0, blink: 0, faceFrom: null }), id); };
  // la pluma es lo primero que dibuja cada gorro (n trazos) y gira sobre su base
  if (typeof PAL82 !== 'undefined' && PAL82.AZUL92) for (const [k, p] of Object.entries({ cp: [2, 610, 200], cpB: [2, 610, 200], gn: [2, 630, 215], b2: [1, 770, 380] })) { const K = CAST82[k]; if (K && /92$|CAMISON/.test(K.pal)) { K.pluma = K.pluma || p; if (k !== 'b2') K.bigote = 1; } }   // el reparto del 92 no lo lleva escrito
  for (const K of Object.values(CAST82)) { if (!K.pluma || !K.hat) continue; const [n, x, y] = K.pluma, h = K.hat;
    K.hat = id => { const s = h(id), g = (window.__VIDA || {}).pluma; if (!g) return s; let i = 0; for (let j = 0; j < n; j++) i = s.indexOf('/>', i) + 2; return `<g transform="rotate(${g.toFixed(2)},${x},${y})">${s.slice(0, i)}</g>${s.slice(i)}`; }; }
  for (const K of Object.values(CAST82)) if (K.bigote === undefined && K.faceTop && /bigot|mostach|patillas|cejijunto/i.test(K.faceTop.toString())) K.bigote = 1;   // se detecta solo; bigote: 0 en el reparto lo apaga
  for (const K of Object.values(CAST82)) { if (!K.bigote || !K.faceTop) continue; const t = K.faceTop;
    K.faceTop = (id, f) => { const s = t(id, f), g = (window.__VIDA || {}).bigote || 0, T = window.__CARA, m = calcoGeom(f); let dx = 0, dy = BAJA[f] || 0;
      if (T && T.u < 1 && CARAS_CALCO[T.de] && m) { const a = calcoGeom(T.de).m, e = T.u * T.u * (3 - 2 * T.u); dx = (a[0] - m.m[0]) * (1 - e); dy += (Math.min(a[1], 1010) + (BAJA[T.de] || 0) - Math.min(m.m[1], 1010) - dy) * (1 - e); }
      return `<g transform="translate(${dx.toFixed(1)},${dy.toFixed(1)}) rotate(${g.toFixed(2)},${m ? m.m[0] : 600},${m ? m.m[1] : 960})">${s}</g>`; }; }
  const _pj = PJ82; PJ82 = function (ch) { window.__CARA = ch.cara || null; window.__VIDA = ch.vida || null; window.__BIG = !!(CAST82[ch.who] || {}).bigote; window.__LAG = ch.lagrima; try { return _pj(ch); } finally { window.__CARA = window.__VIDA = window.__LAG = null; window.__BIG = false; } };
})();
