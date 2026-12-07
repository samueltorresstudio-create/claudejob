// caras82.js (07-12-2026, vídeo 82): variantes de SORPRESA hechas a partir del trazo aprobado k_sorpresa (mismo pincel a mano).
// El círculo «emoji» limpio NO gustó al usuario: las variantes deforman el calco aprobado, no se dibujan de cero.
(function () {
  const S = CARAS_CALCO.k_sorpresa.split(/(?=M)/), info = S.map(q => { const n = q.match(/-?[\d.]+/g).map(Number), xs = n.filter((_, i) => i % 2 == 0), ys = n.filter((_, i) => i % 2);
    return { x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys) }; });
  const cy = info.map(o => (o.y0 + o.y1) / 2), up = info.map((o, i) => i).filter(i => info[i].y0 < 880).sort((a, b) => cy[a] - cy[b]).slice(0, 2), kind = info.map((o, i) => o.y0 > 880 ? 'm' : up.includes(i) ? 'b' : 'e');
  const map = (q, fn) => q.replace(/(-?[\d.]+),(-?[\d.]+)/g, (m, x, y) => { const r = fn(+x, +y); return r[0].toFixed(1) + ',' + r[1].toFixed(1); });
  function mk(o) { return S.map((q, i) => { const b = info[i], cx = (b.x0 + b.x1) / 2, cy = (b.y0 + b.y1) / 2, k = kind[i], w = (b.x1 - b.x0) / 2;
    if (k === 'b') return map(q, (x, y) => { const u = (x - cx) / w; return [cx + (x - cx) * o.bw, y - o.up - o.arch * (1 - u * u) + o.tilt * (cx < 640 ? u : -u)]; });
    if (k === 'e') return map(q, (x, y) => [cx + (x - cx) * o.ex, cy + (y - cy) * o.ey - o.eUp]);
    // boca (y su brillo): escala alrededor del centro de la boca
    const m = info[0], mx = (m.x0 + m.x1) / 2, my = (m.y0 + m.y1) / 2; return map(q, (x, y) => [mx + (x - mx) * o.mx + o.mdx, my + (y - my) * o.my]); }).join(''); }
  CARAS_CALCO.k_sorA = mk({ up: 40, arch: 22, tilt: 0, bw: 1, ex: .9, ey: 1.7, eUp: 4, mx: 1.05, my: 1.25, mdx: -10 });
  CARAS_CALCO.k_sorB = mk({ up: 60, arch: 34, tilt: -6, bw: 1.05, ex: .85, ey: 2.1, eUp: 8, mx: 1.1, my: 1.5, mdx: -20 });
  CARAS_CALCO.k_sorC = mk({ up: 30, arch: 14, tilt: 0, bw: 1, ex: 1, ey: 1.35, eUp: 0, mx: 1.25, my: 1.4, mdx: -15 });
})();
