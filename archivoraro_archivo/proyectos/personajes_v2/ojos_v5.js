// ojos_v5.js (25-12-2026) · «Los ojos siguen mal, raros, mal dibujados, inclinados». Va JUSTO DESPUÉS de caras82.js (lo mete poner.py).
// Redibuja los ojos de las caras base: los dos IGUALES, a la misma altura, en espejo, párpado recto y pupila centrada. No toca bocas ni la posición de las cejas (solo les alisa el borde).
// window.OJOS5 = false antes de cargarlo lo apaga.
(() => { if (window.OJOS5 === false) return;
  const pares = q => { const n = q.match(/-?[\d.]+/g).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); return P; };
  const lim = P => { const x = P.map(p => p[0]), y = P.map(p => p[1]); return { x0: Math.min(...x), x1: Math.max(...x), y0: Math.min(...y), y1: Math.max(...y), x: (Math.min(...x) + Math.max(...x)) / 2, y: (Math.min(...y) + Math.max(...y)) / 2 }; };
  const svg = L => L.map(P => 'M' + P.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join('L') + 'Z').join('');
  const liso = (P, n = 2) => { for (; n--;) P = P.flatMap((a, i) => { const b = P[(i + 1) % P.length]; return [[a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25], [a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75]]; }); return P; };
  const elipse = (rx, ry, n = 64) => [...Array(n)].map((_, i) => [rx * Math.cos(2 * Math.PI * i / n), ry * Math.sin(2 * Math.PI * i / n)]);
  // párpado (barra de puntas redondas) con media pupila centrada debajo. Origen: centro del párpado
  const W = 66, G = 11, PX = 34, PY = 56;
  const parpado = (() => { const A = [], arco = (cx, a, b) => { for (let i = 0; i <= 10; i++) { const t = a + (b - a) * i / 10; A.push([cx + G * Math.cos(t), G * Math.sin(t)]); } }; arco(-W + G, Math.PI / 2, Math.PI * 1.5); arco(W - G, -Math.PI / 2, Math.PI / 2); for (let i = 0; i <= 28; i++) { const t = Math.PI * i / 28; A.push([PX * Math.cos(t), G + PY * Math.pow(Math.sin(t), .8)]); } return A; })();
  const trazo = (c, g) => { const A = [], B = [], n = c.length; c.forEach((p, i) => { const a = c[Math.max(0, i - 1)], b = c[Math.min(n - 1, i + 1)], d = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = -(b[1] - a[1]) / d * g, ny = (b[0] - a[0]) / d * g; A.push([p[0] - nx, p[1] - ny]); B.push([p[0] + nx, p[1] + ny]); }); const tapa = (p, q, m) => { const t = Math.atan2(p[1] - m[1], p[0] - m[0]); return [...Array(7)].map((_, i) => { const a = t + Math.PI * (i + 1) / 8; return [m[0] + g * Math.cos(a), m[1] + g * Math.sin(a)]; }); }; return [...A, ...tapa(A[n - 1], B[n - 1], c[n - 1]), ...B.reverse(), ...tapa(B[n - 1], A[0], c[0])]; };
  const arco = trazo([...Array(25)].map((_, i) => { const q = i / 12 - 1; return [q * 58, 44 * q * q - 22]; }), 12), raya = trazo([...Array(9)].map((_, i) => [(i / 4 - 1) * 58, 0]), 11);
  const gira = (P, g) => { const c = Math.cos(g * Math.PI / 180), s = Math.sin(g * Math.PI / 180); return P.map(([x, y]) => [x * c - y * s, x * s + y * c]); };
  // cara: [forma, inclinación hacia dentro en grados (solo enfado), ¿solo el ojo derecho?]
  const T = { k_chulo: ['p', 0], k_dudoso: ['p', 0], k_malvado: ['p', 0], k_preocupado: ['p', 0], k_guino: ['p', 0, 1], k_rabia: ['p', 11], k_rabia2: ['p', 11], k_silbar: ['p', 11], k_contento: ['a', 0], k_esfuerzo: ['r', 0], k_esfuerzo2: ['r', 0], k_sorpresa: ['o', 0] };
  for (const [k, [forma, incl, solo]] of Object.entries(T)) { if (!CARAS_CALCO[k]) continue; const CB = k === 'k_silbar' ? 840 : 888;
    const S = CARAS_CALCO[k].split(/(?=M)/).filter(s => s.trim()).map(pares), boca = S.filter(P => lim(P).y > CB), r = S.filter(P => lim(P).y <= CB).sort((a, b) => lim(a).y - lim(b).y), cej = r.slice(0, 2), ojos = r.slice(2), mx = lim(ojos.flat()).x, lado = [ojos.filter(P => lim(P).x < mx), ojos.filter(P => lim(P).x >= mx)], c = lado.map(L => lim(L.flat())), cx = (c[0].x + c[1].x) / 2, sep = (c[1].x - c[0].x) / 2;
    // altura común: el borde de arriba medio de los dos (en los redondos y cerrados, el centro medio)
    const yb = forma === 'p' ? (solo ? c[1].y0 : (c[0].y0 + c[1].y0) / 2) + G + (incl ? 16 : 0) : (c[0].y + c[1].y) / 2, N = [];
    for (const l of [0, 1]) { if (solo && !l) { N.push(...lado[0]); continue; } const s = l ? 1 : -1, X = solo ? c[1].x : cx + s * Math.max(sep, forma === 'o' ? 0 : 78), pon = P => P.map(([x, y]) => [X + x, yb + y]);
      if (forma === 'o') { const R = (c[0].x1 - c[0].x0 + c[1].x1 - c[1].x0) / 4; N.push(pon(elipse(R, R)), pon(elipse(R - 21, R - 21).reverse()), pon(elipse(17, 17).reverse())); }
      else if (forma === 'p') N.push(pon(incl ? gira(parpado, -s * incl) : parpado)); else N.push(pon(forma === 'a' ? arco : raya)); }
    CARAS_CALCO[k] = svg([...cej.map(P => liso(P)), ...N, ...boca]); }
})();
