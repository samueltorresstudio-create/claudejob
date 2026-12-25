// pj_v5.js (24-12-2026) · casco que salta y suciedad que crece. Va DESPUÉS de pj_v4.js. Los datos los calcula actuar_v5.js.
// ch.casco = [dx, dy, giro] mueve el casco sobre la cabeza (dy < 0 = sube) · ch.suciedad = 0..1 (0 limpio, 1 hecho un desastre).
// En el reparto (charsNN_2d.js): casco: 0 si no se le puede quitar (capuchas y pelo se detectan solos) · cascoDesde: 'texto' = el casco empieza en ese trozo del dibujo (lo de antes, cofia o pelo, se queda en la cabeza).
(() => {
  if (CAST82.lv && /casquete92/.test(String(CAST82.lv.hat)) || (CAST82.lv && CAST82.lv.pal === 'SALVIA')) CAST82.lv.cascoDesde = CAST82.lv.cascoDesde || '<path d="M222,590';
  for (const K of Object.values(CAST82)) if (K.casco === undefined && K.hat && /capuch|pelo\d|cabello|venda|barb/i.test(K.hatFn || K.hat.toString())) K.casco = 0;
  // pelo aplastado: lo que se ve debajo cuando el casco se levanta
  const pelo = c => `<path d="M236,640 C222,470 360,402 590,400 C820,402 958,470 944,640 C914,590 880,566 846,556 C826,590 790,600 764,566 C736,604 690,606 662,566 C632,604 586,606 560,566 C530,604 486,604 458,566 C430,600 392,594 366,558 C316,566 268,590 236,640Z" fill="${c}" stroke="#0e0c10" stroke-width="13" stroke-linejoin="round"/>`;
  const tapa = c => (-26 * Math.max(0, 1 + c[1] / 26)).toFixed(1);   // el pelo asoma poco a poco según sube el casco (antes aparecía de golpe)
  for (const K of Object.values(CAST82)) { if (!K.hat) continue; const h = K.hat;
    K.hat = id => { const s = h(id), c = window.__CASCO; if (!c || window.__NUCA || K.casco === 0 || (Math.abs(c[0]) + Math.abs(c[1]) + Math.abs(c[2]) < .4) || /fill-rule="evenodd"/.test(s)) return s;   // una capucha con hueco para la cara no salta
      const i = K.cascoDesde ? s.indexOf(K.cascoDesde) : 0, a = i > 0 ? s.slice(0, i) : '', b = i > 0 ? s.slice(i) : s;
      return (i > 0 && c[1] < -1 ? `<path transform="translate(0,${tapa(c)})" d="M262,560 C262,352 420,376 590,374 C760,376 918,352 918,560Z" fill="#fbf7ec" stroke="#0e0c10" stroke-width="15"/>` : '') + a + (i > 0 || c[1] > -1 ? '' : `<g transform="translate(0,${tapa(c)})">${pelo(K.brow || '#3a2a20')}</g>`) + `<g transform="translate(${c[0].toFixed(1)},${c[1].toFixed(1)}) rotate(${c[2].toFixed(2)},590,430)">${b}</g>`; }; }
  // manchas: aparecen una a una según sube la suciedad; nunca encima de ojos ni boca
  const az = k => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  // barro: un pegote redondo hecho de bolas, con gotas sueltas y a veces un chorretón
  const mancha = (x, y, r, k, col, op) => { let d = `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(r * .72).toFixed(1)}"/>`; const c = (X, Y, R) => { d += `<circle cx="${X.toFixed(1)}" cy="${Y.toFixed(1)}" r="${R.toFixed(1)}"/>`; };
    for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28 + az(k * 13 + i), q = r * (.5 + .28 * az(k * 7 + i)); c(x + Math.cos(a) * q * 1.15, y + Math.sin(a) * q * .85, r * (.24 + .26 * az(k * 5 + i))); }
    for (let i = 0; i < 4; i++) { const a = az(k * 17 + i) * 6.28, q = r * (1.3 + .7 * az(k * 19 + i)); c(x + Math.cos(a) * q, y + Math.sin(a) * q, r * (.07 + .11 * az(k * 23 + i))); }
    if (az(k * 11) > .6) { const X = x + r * (az(k * 29) - .5) * .8, L = r * (1.1 + .6 * az(k * 31)); d += `<path d="M${X.toFixed(1)},${y.toFixed(1)} v${L.toFixed(1)}" stroke="${col}" stroke-width="${(r * .26).toFixed(1)}" stroke-linecap="round"/>`; }
    return `<g fill="${col}" opacity="${(+op).toFixed(2)}">${d}</g>`; };
  // tizne de la cara: el mismo restregón difuminado que ya se aprobó, en varios sitios y giros
  const tizne = (x, y, k, g, op, id) => `<g transform="translate(${x},${y}) rotate(${g}) scale(${k.toFixed(2)}) translate(-405,-912)" filter="url(#${id}S1)" fill="#4a3a30" opacity="${op.toFixed(2)}"><path d="M350,900 C390,876 440,884 462,906 C440,930 380,940 344,926Z"/><path d="M364,950 C396,938 424,944 436,956 C416,970 384,972 364,962Z"/></g>`;
  const CARA = [[838, 912, 1.05, -14], [342, 872, 1.0, 12], [470, 1066, .95, 20], [872, 742, .8, -40], [742, 1062, 1.0, -22], [306, 716, .75, 34]];
  const _pj = PJ82;
  PJ82 = function (ch) { const q = ch.suciedad, K = !ch.svgx && CAST82[ch.who], t = q > .55 ? (q - .55) * 9 : 0, c = ch.casco || [0, 0, 0]; window.__CASCO = ch.casco || t ? [c[0], c[1], c[2] + t] : null; window.__SUC = q; let s; try { s = _pj(ch); } finally { window.__CASCO = null; window.__SUC = undefined; }
    if (!K || !(q > 0)) return s; const id = ch.id || ch.who, sd = [...id].reduce((a, l) => a + l.charCodeAt(0), 0), M = K.medidas || {}, w = M.wb || M.wm || 220;
    const sale = (i, n) => Math.max(0, Math.min(1, (q * (n + 1) - i) * 1.2));   // la mancha i crece cuando le toca
    let ca = `<g clip-path="url(#${id}Hc)">`; CARA.forEach(([x, y, e, g], i) => { const k = sale(i, CARA.length); if (k > 0) ca += tizne(x, y, e * (.7 + .5 * k), g, .54 * k, id); }); ca += '</g>';
    const cp = (s.match(new RegExp('<clipPath id="' + id + 'Bc"[^>]*>\\s*<path d="([^"]+)"')) || [])[1], ys = cp ? cp.match(/-?\d+(?:\.\d+)?/g).map(Number).filter((_, i) => i % 2) : [1950], yb = Math.max(...ys), N = 11; let cu = `<g clip-path="url(#${id}Bc)">`;
    for (let i = 0; i < N; i++) { const k = sale(i, N); if (k <= 0) continue; const h = i / N, x = 595 + (az(sd + i * 3) * 2 - 1) * w * .86, y = yb - 60 - h * (yb - 1240) - az(sd + i * 7) * 70, r = 34 + 40 * az(sd + i * 5) * (1 - h * .4); cu += mancha(x, y, r * (.4 + .6 * k), sd + i + 90, i % 3 ? '#4e3722' : '#5f452b', .86 * k); } cu += '</g>';
    const fin = '</g><circle cx="590" cy="775" r="375" fill="none" stroke="#0e0c10" stroke-width="20"/>', f = s.indexOf(fin); if (f > 0) s = s.slice(0, f) + ca + s.slice(f);
    const mk = `<g clip-path="url(#${id}Bc)"><ellipse cx="610" cy="1090"`, j = s.indexOf(mk); return j > 0 ? s.slice(0, j) + cu + s.slice(j) : s; };
})();
