// barbudo97.js — el minero de barba (m1): en TODAS sus caras, hueco limpio entre los ojos y la barba/boca, quieto, al parpadear y al cambiar de cara. Va el ÚLTIMO en comp97.html (después de pj_v5.js).
// Hace una copia de cada cara con «~m1» en el nombre (la triste, «k_tristeb»: sin lágrima, que la barba la cortaba): cejas bajo el casco, ojos pegados a las cejas, y la boca más abajo, dentro de la barba. El bigote empieza siempre por debajo de los ojos.
(() => {
  const pares = q => { const n = q.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; };
  const lim = L => { const p = L.flat(), x = p.map(a => a[0]), y = p.map(a => a[1]); return { x0: Math.min(...x), x1: Math.max(...x), y0: Math.min(...y), y1: Math.max(...y), x: (Math.min(...x) + Math.max(...x)) / 2, y: (Math.min(...y) + Math.max(...y)) / 2 }; };
  const TOPE = 667, HUECO = 8, SUBE = 28, G = {};      // piel que se ve entre el ojo y el borde de la barba = HUECO + SUBE (la cara se pinta SUBE más arriba que lo que va encima)
  function cara(f) { if (!f || !/^k_/.test(f) || f.includes('~') || !CARAS_CALCO[f]) return f; const k = (f === 'k_triste' ? 'k_tristeb' : f) + '~m1'; if (CARAS_CALCO[k]) return k;
    const S = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares), y = P => lim([P]).y, boca = S.filter(P => y(P) > 888), r = S.filter(P => y(P) <= 888).sort((a, b) => y(a) - y(b)), cej = r.slice(0, 2), ojos = r.slice(2);
    const c = lim(cej), o = lim(ojos), b = lim(boca), dc = TOPE - c.y0, sep = Math.min(o.y0 - c.y1, 10), dO = c.y1 + dc + sep - o.y0, eb = o.y1 + dO;
    const yb = Math.max(eb + HUECO, 900), h = b.y1 - b.y0, e = Math.min(1, 104 / h, 200 / (b.x1 - b.x0)), my = Math.max(yb + SUBE + 44 + h * e / 2, 1000);      // yb: borde de la barba bajo los ojos · my: centro de la boca
    G[k] = { x: 596, y: my - SUBE, yb, w: (b.x1 - b.x0) * e / 2, h: h * e / 2 };
    const mv = (P, dx, dy) => 'M' + P.map(p => (p[0] + dx).toFixed(1) + ',' + (p[1] + dy).toFixed(1)).join('L') + 'Z', cx = o.x;
    CARAS_CALCO[k] = cej.map(P => mv(P, 0, dc)).join('') + ojos.map(P => mv(P, 0, dO)).join('') + boca.map(P => mv(P.map(p => [(p[0] - b.x) * e, (p[1] - b.y) * e]), 596, my)).join(''); if (typeof CARAS_OK83 !== 'undefined') CARAS_OK83.push(k); return k; }
  // LA BARBA (rehecha el 26-12-2026: la anterior era una pieza lisa con un agujero, parecía un pañuelo, y le asomaban dos picos por los lados).
  // Va DEBAJO de los trazos de la cara: nace en las patillas, bajo el casco, sigue la mandíbula y acaba en mechones. La boca se dibuja encima, sobre el pelo. El bigote va aparte, encima.
  const PELO = '#c4622e', OSC = '#8a3e18', CLA = '#e08c50';
  const geo = f => { let g = G[f] || G[cara('k_malvado')]; const T = window.__CARA; if (T && !T.solo && T.u < 1 && G[T.de]) { const a = G[T.de], e = T.u * T.u * (3 - 2 * T.u), z = {}; for (const q in g) z[q] = a[q] + (g[q] - a[q]) * e; g = z; } return g; };
  const CX = 590, CY = 790, RX = 338, RY = 376, en = (a, k) => [CX + Math.cos(a) * RX * k, CY + Math.sin(a) * RY * k], n1 = v => v.toFixed(1), pt = q => n1(q[0]) + ',' + n1(q[1]);
  const borde = (() => { const A = [176, 158, 139, 119, 101].map(v => v * Math.PI / 180), izq = []; let d = '';      // mechones: de la patilla izquierda a la barbilla; la derecha es el espejo
    for (let i = 0; i < A.length - 1; i++) { const a = A[i], b = A[i + 1], m = (a + b) / 2, g = i / 3; izq.push([en(a, 1.0), en(a - (a - b) * .25, 1.07 + .05 * g), en(b + (a - b) * .30, 1.10 + .07 * g), en(b + (a - b) * .04, 1.06 + .08 * g), en(b + (a - b) * .02, 1.03 + .03 * g), en(b, 1.0 + .02 * g)]); }
    const es = q => [2 * CX - q[0], q[1]], L = izq[0][0]; d = 'L' + pt(L); let ult = L;
    for (const q of izq) { d += `C${pt(q[1])} ${pt(q[2])} ${pt(q[3])} L${pt(q[5])}`; ult = q[5]; }
    d += `C${pt([CX - 40, 1236])} ${pt([CX - 14, 1262])} ${pt([CX + 4, 1290])} C${pt([CX + 22, 1262])} ${pt([CX + 48, 1236])} ${pt(es(ult))}`;
    for (const q of izq.slice().reverse()) d += `L${pt(es(q[3]))}C${pt(es(q[2]))} ${pt(es(q[1]))} ${pt(es(q[0]))}`;
    return d; })();
  const debajo = f => { const g = geo(f), yb = g.yb, D = window.__MIRAD || [0, 0], dx = D[0] * .4, w = 208;
    const den = `L866,690 C862,770 850,${n1(yb - 40)} ${n1(804 + dx)},${n1(yb + 22)} C${n1(770 + dx)},${n1(yb + 62)} ${n1(700 + dx)},${n1(yb + 34)} ${n1(CX + dx)},${n1(yb + 30)} C${n1(480 + dx)},${n1(yb + 34)} ${n1(410 + dx)},${n1(yb + 62)} ${n1(376 + dx)},${n1(yb + 22)} C330,${n1(yb - 40)} 318,770 314,690Z`;
    const hebra = (x, y, a, b, c) => [-1, 1].map(s => `<path d="M${n1(CX + s * x)},${y} q${n1(s * a)},${b} ${n1(s * a * .4)},${c}" fill="none" stroke-linecap="round"/>`).join('');
    return `<path d="M266,690 ${borde} L914,690 ${den}" fill="${PELO}" ${st97(15)} stroke-linejoin="round"/><g stroke="${OSC}" stroke-width="10">${hebra(284, 900, -2, 40, 74)}${hebra(232, 1006, -10, 34, 62)}${hebra(150, 1086, -14, 26, 52)}${hebra(58, 1136, -10, 22, 46)}</g><g stroke="${CLA}" stroke-width="11">${hebra(298, 790, 1, 40, 72)}${hebra(254, 936, -6, 34, 58)}${hebra(192, 1038, -12, 28, 50)}${hebra(104, 1112, -10, 22, 44)}</g>`; };
  // relleno claro detrás de la boca (solo se ve por los huecos de los dientes): se saca del propio trazo ya dibujado, así vale también al hablar y al cambiar de cara
  const dientes = s => s.replace(/<g clip-path="url\(#\w+Hc\)"><rect[^>]*\/><\/g>/g, '').replace(/<path\b[^>]*\bd="([^"]+)"[^>]*>/g, (t, d) => { const S = d.split(/(?=M)/).filter(q => q.trim()), b = S.filter(q => { const P = pares(q); return P.length > 3 && lim([P]).y > 888; }); return b.length && S.length > 1 ? `<path d="${b.join('')}" fill="#fff6e2"/>` + t : t; });
  const _ft = faceT; faceT = (f, o, id) => window.__BARB ? debajo(String(f)) + dientes(_ft(f, o, id)) : _ft(f, o, id);
  // bigote: dos mechones que caen a los lados de la boca, siempre por debajo de los ojos y por encima del labio
  const barba = f => { if (window.__NUCA) return ''; const g = geo(f), x = g.x, y0 = g.yb + 6, L = Math.max(y0 + 30, Math.min(y0 + 62, g.y - g.h - 6)), W = Math.max(150, g.w + 84);
    return [-1, 1].map(s => `<path d="M${n1(x)},${n1(y0 + 6)} C${n1(x + s * W * .3)},${n1(y0 - 16)} ${n1(x + s * W * .82)},${n1(y0)} ${n1(x + s * W * 1.08)},${n1(L + 50)} C${n1(x + s * W * .86)},${n1(L + 34)} ${n1(x + s * W * .8)},${n1(L + 44)} ${n1(x + s * W * .72)},${n1(L + 52)} C${n1(x + s * W * .62)},${n1(L + 10)} ${n1(x + s * W * .3)},${n1(L)} ${n1(x)},${n1(L - 2)}Z" fill="#d47238" ${st97(12)} stroke-linejoin="round"/><path d="M${n1(x + s * W * .24)},${n1(y0 + 14)} C${n1(x + s * W * .5)},${n1(y0 + 10)} ${n1(x + s * W * .74)},${n1(y0 + 24)} ${n1(x + s * W * .88)},${n1(y0 + 52)}" stroke="#f0a468" stroke-width="9" fill="none" stroke-linecap="round"/>`).join(''); };
  // los otros dos mineros: en la sorpresa, la boca un poco más abajo para que no roce los ojos
  function sorp(f) { if (f !== 'k_sorpresa') return f; const k = 'k_sorpresa~mm'; if (!CARAS_CALCO[k]) { CARAS_CALCO[k] = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares).map(P => { const d = lim([P]).y > 888 ? 26 : 0; return 'M' + P.map(p => p[0].toFixed(1) + ',' + (p[1] + d).toFixed(1)).join('L') + 'Z'; }).join(''); if (typeof CARAS_OK83 !== 'undefined') CARAS_OK83.push(k); } return k; }
  // el pocero, mientras muerde el palo: en la sorpresa, ojos un poco más arriba y la boca (dientes y palo van con ella) bien por debajo, para que no se monte en los ojos
  function muerdeS(f) { if (f !== 'k_sorpresa') return f; const k = 'k_sorpresa~po'; if (!CARAS_CALCO[k]) { const S = CARAS_CALCO[f].split(/(?=M)/).filter(s => s.trim()).map(pares), B = lim(S.filter(P => lim([P]).y > 888)); CARAS_CALCO[k] = S.map(P => { const m = lim([P]).y > 888; return 'M' + P.map(p => (m ? [B.x + (p[0] - B.x) * .5, 1008 + (p[1] - B.y) * .5] : [p[0], p[1] - 22]).map(v => v.toFixed(1)).join(',')).join('L') + 'Z'; }).join(''); if (typeof CARAS_OK83 !== 'undefined') CARAS_OK83.push(k); } return k; }
  window.barbaMin97b = barba;
  const _p = PJ82; PJ82 = ch => { const h = { m1: cara, m2: sorp, m3: sorp, po: ch.muerde ? muerdeS : null }[ch.who]; if (!h || ch.svgx || ch.nuca) return _p(ch); const q = Object.assign({}, ch, { face: h(ch.face) }); if (ch.cara) q.cara = Object.assign({}, ch.cara, { de: h(ch.cara.de) }); window.__BARB = ch.who === 'm1'; try { return _p(q); } finally { window.__BARB = false; } };
})();
