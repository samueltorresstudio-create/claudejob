// pj_v3.js · SEGUNDA tanda de ideas para los personajes (24-12-2026). Va DESPUÉS de pj_v2.js. PROPUESTA: no usar sin el «sí» del usuario.
// window.PJV3 = { luz, uso, rasgos }: cada mejora se enciende por separado. Brazos, piernas, manos, botas y caras no se tocan.
window.PJV3 = window.PJV3 ?? { luz: 1, uso: 1, rasgos: 1 };
(() => {
  const INK = '#0e0c10', CX = 595;
  // rasgos propios: caen dentro de la cabeza (recortados) y debajo de ojos, boca y bigote
  const RAS = {
    cicatriz: `<path d="M760,742 C812,806 822,868 800,930" stroke="#b5705a" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M768,752 C814,810 824,866 804,920" stroke="#f3cdb4" stroke-width="6" fill="none" stroke-linecap="round"/>`,
    barbaDias: id => `<ellipse cx="590" cy="1085" rx="290" ry="150" fill="#6b5a50" opacity=".26" filter="url(#${id}So)"/>` + [...Array(70)].map((_, i) => { const a = (i * 137.5) * Math.PI / 180, r = Math.sqrt((i + .5) / 70); return `<circle cx="${(590 + Math.cos(a) * r * 250).toFixed(0)}" cy="${(1075 + Math.sin(a) * r * 80).toFixed(0)}" r="4.5" fill="#3a2a22" opacity=".45"/>`; }).join(''),
    tizne: id => `<g filter="url(#${id}S1)" fill="#4a3c34" opacity=".36"><path d="M350,900 C390,876 440,884 462,906 C440,930 380,940 344,926Z"/><path d="M364,950 C396,938 424,944 436,956 C416,970 384,972 364,962Z"/></g>` };
  const _pj = PJ82;
  PJ82 = function (ch) {
    const K = window.PJV2 && window.PJV3 && !ch.svgx && CAST82[ch.who], O = window.PJV3; let s = _pj(ch); if (!K) return s;
    const id = ch.id || ch.who, M = K.medidas || {}, w = M.wm || 220, wb = M.wb || w, cp = (s.match(new RegExp('<clipPath id="' + id + 'Bc"[^>]*>\\s*<path d="([^"]+)"')) || [])[1], nums = cp ? cp.match(/-?\d+(?:\.\d+)?/g).map(Number) : [], ys = nums.filter((_, i) => i % 2), yb = ys.length ? Math.max(...ys) : 1950;
    let cu = '', ca = '';
    if (O.luz) {   // sol arriba a la izquierda: costado derecho en sombra y filo de luz en el izquierdo
      cu += `<defs><linearGradient id="${id}V3b" gradientUnits="userSpaceOnUse" x1="${CX - w}" y1="0" x2="${CX + w}" y2="0"><stop offset="0" stop-color="#fff3d0" stop-opacity=".34"/><stop offset=".2" stop-color="#fff3d0" stop-opacity="0"/><stop offset=".6" stop-color="#1c1428" stop-opacity="0"/><stop offset="1" stop-color="#1c1428" stop-opacity=".46"/></linearGradient><radialGradient id="${id}V3h" gradientUnits="userSpaceOnUse" cx="490" cy="690" r="500"><stop offset=".56" stop-color="#a8643c" stop-opacity="0"/><stop offset=".82" stop-color="#a8643c" stop-opacity=".30"/><stop offset="1" stop-color="#7a4430" stop-opacity=".56"/></radialGradient></defs><rect x="0" y="1000" width="1200" height="1000" fill="url(#${id}V3b)"/>`;
      ca += `<circle cx="590" cy="775" r="375" fill="url(#${id}V3h)"/>`;
    }
    if (O.uso && !(window.__SUC < .06)) {   // bajo manchado de barro, con salpicaduras (con ch.suciedad, limpio al empezar y sube con ella)
      const al = 120 + 130 * Math.max(0, (window.__SUC || 0) - .1);
      cu += `<defs><linearGradient id="${id}V3m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a4028" stop-opacity="0"/><stop offset="1" stop-color="#4a3420" stop-opacity=".62"/></linearGradient></defs><rect x="0" y="${(yb - al).toFixed(0)}" width="1200" height="${(al + 50).toFixed(0)}" fill="url(#${id}V3m)"/>`
        + [[-.8, 96, 11], [-.62, 58, 16], [-.4, 104, 8], [-.18, 52, 12], [.1, 84, 9], [.34, 46, 15], [.56, 98, 10], [.78, 62, 13]].map(([a, y, r]) => `<ellipse cx="${(CX + a * wb).toFixed(0)}" cy="${yb - y}" rx="${r}" ry="${r * .8}" fill="#4a3420" opacity=".7"/>`).join('');
    }
    if (O.rasgos) for (const r of K.rasgos || []) { let q = typeof RAS[r] === 'function' ? RAS[r](id) : RAS[r]; const D = window.__MIRAD;
      if (r === 'cicatriz') { const gr = f => /^k_(sorpresa|miedo|contento)/.test(f || '') ? 1 : 0, T = ch.cara && !ch.cara.solo ? ch.cara : null, u = T ? T.u * T.u * (3 - 2 * T.u) : 1, w = T ? gr(T.de) + (gr(ch.face) - gr(T.de)) * u : gr(ch.face); if (w > 0) { const G = [[800, 690, 848, 738, 858, 800, 836, 866], [807, 701, 850, 744, 859, 800, 840, 856]]; let i = 0; q = q.replace(/d="([^"]+)"/g, (_, d) => { const a = d.match(/-?[\d.]+/g).map(Number), g = G[i++], z = a.map((v, j) => (v + (g[j] - v) * w).toFixed(1)); return `d="M${z[0]},${z[1]} C${z[2]},${z[3]} ${z[4]},${z[5]} ${z[6]},${z[7]}"`; }); } }   // con los ojos muy abiertos, al lado del ojo: nunca se ve a través
      ca += D && /cicatriz|pecas|lunar/.test(r) ? `<g transform="translate(${D[0].toFixed(1)},${D[1].toFixed(1)})">${q}</g>` : q; }
    const h = `<circle cx="590" cy="775" r="375" fill="url(#${id}H)"/>`, i = s.indexOf(h); if (i < 0) return s;
    const fin = `</g><circle cx="590" cy="775" r="375" fill="none" stroke="${INK}" stroke-width="20"/>`, f = s.indexOf(fin, i);
    if (f > 0) s = s.slice(0, f) + ca + s.slice(f);
    const mk = `<g clip-path="url(#${id}Bc)"><ellipse cx="610" cy="1090"`, j = s.indexOf(mk);
    return j > 0 ? s.slice(0, j) + `<g clip-path="url(#${id}Bc)">${cu}</g>` + s.slice(j) : s; };
  // golpes y arañazos del metal: se añaden al gorro de cada uno, dentro de su silueta
  window.abolla3 = L => window.PJV3 && window.PJV3.uso && !window.__NUCA ? L.map(([x, y, k, r]) => `<g transform="translate(${x},${y}) rotate(${r}) scale(${k})"><path d="M-46,0 C-28,-26 28,-26 46,0 C24,22 -24,22 -46,0Z" fill="#20222a" opacity=".34"/><path d="M-42,8 C-20,28 22,28 44,6" stroke="#fff" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/></g>`).join('') : '';
  window.aranazo3 = L => window.PJV3 && window.PJV3.uso && !window.__NUCA ? L.map(([x, y, a, b]) => `<path d="M${x},${y} l${a},${b}" stroke="#2a2c34" stroke-width="7" stroke-linecap="round" opacity=".6"/><path d="M${x + 6},${y + 6} l${a},${b}" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".5"/>`).join('') : '';
  window.mas3 = (k, fn, ras) => { const C = CAST82[k], h = C.hat; if (fn) C.hat = id => h(id) + fn(); C.rasgos = ras; };
})();
