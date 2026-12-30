// pj_v2.js · PROPUESTA de mejora de los personajes (24-12-2026). Se carga la ÚLTIMA, después de chars*_2d.js y fx*.js.
// Mismo dibujo, caras y proporciones; solo cambia: luz azul de la barbilla más floja, sombra de la cabeza en la ropa, rasgos en tinta oscura
// BRAZOS Y PIERNAS: los de siempre (el usuario, 24-12-2026: «los quiero mantener así»). Mangas y pantalón solo con window.PJV2_ROPA = true.
// y fuera la raya negra que cruzaba la ropa abajo a la derecha. window.PJV2 = false lo apaga.
window.PJV2 = window.PJV2 ?? true;
window.PJV2_ROPA = window.PJV2_ROPA ?? false;
(() => {
  const INK = '#0e0c10';
  // un tubo de tela a lo largo de d: tinta, color, brillo y remate (puño o dobladillo). a, b = tramo en % del recorrido
  const tubo = (d, col, w, a, b, puno) => {
    const st = (c, sw, x, y, ex = '') => `<path d="${d}" pathLength="100" stroke="${c}" stroke-width="${sw}" fill="none" stroke-dasharray="0 ${x} ${y - x} 300" ${ex}/>`;
    return st(INK, w + 18, a, b) + st(col, w, a, b - 2) + st('#fff', w * .2, a, b - 9, `opacity=".16" transform="translate(${-w * .22},${-w * .1})"`)
      + (puno ? st(INK, w + 26, b - puno - 2, b) + st(col, w + 10, b - puno, b - 2) + st('#fff', w + 10, b - puno, b - 2, 'opacity=".2"') : ''); };
  const _arm = ACT.drawArm;
  ACT.drawArm = (sh, A, o) => { const s = _arm(sh, A, o), V = window.__PJV2; if (!V || !window.PJV2_ROPA) return s;
    const m = s.match(/^<path d="([^"]+)"[^>]*\/>/); if (!m) return s;
    const hombro = `<circle cx="${sh[0]}" cy="${sh[1]}" r="33" fill="${INK}"/><circle cx="${sh[0]}" cy="${sh[1]}" r="24" fill="${V.manga}"/>`;
    return m[0] + (A.front ? hombro : '') + tubo(m[1], V.manga, 48, 0, 89, 9) + s.slice(m[0].length); };
  const _pj = PJ82;
  PJ82 = function (ch) {
    const K = window.PJV2 && !ch.svgx && CAST82[ch.who]; if (!K) return _pj(ch);
    const pal = PAL82[K.pal]; window.__PJV2 = { manga: K.sleeve || pal[1] };
    const br = K.brow; let s; K.brow = '#241814';   // rasgos siempre en tinta oscura (queja del 92)
    try { s = _pj(ch); } finally { window.__PJV2 = null; K.brow = br; }
    // 1 · luz de cielo en la barbilla: tercio de abajo y floja
    s = s.replace(/<stop offset="\.56" stop-color="#bfe6f6" stop-opacity="0"\/><stop offset="\.8" stop-color="#b4e0f4" stop-opacity="\.6"\/><stop offset="1" stop-color="#9fd4ee" stop-opacity="\.8"\/>/,
      '<stop offset=".66" stop-color="#d6d9d2" stop-opacity="0"/><stop offset=".86" stop-color="#c9d2d2" stop-opacity=".34"/><stop offset="1" stop-color="#b3c3cb" stop-opacity=".6"/>');
    // 2 · pantalón: cada pierna, desde la cadera hasta meterse en la bota
    if (window.PJV2_ROPA) s = s.replace(/<path d="([^"]+)" fill="none" stroke="#261717" stroke-width="30" stroke-linecap="round"\/>/, (m, d) =>
      m + d.split(/(?=M)/).filter(q => q.trim()).map(q => tubo(q.trim(), K.pantalon || pal[2], 52, 0, 72, 0)).join(''));
    // 3 · fuera la raya que cruza la ropa
    s = s.replace(/<path d="[^"]+" stroke="#0e0c10" stroke-width="16" fill="none" stroke-linecap="round"\/>/, '');
    // 4 · la cabeza da sombra en la ropa (recortada al cuerpo)
    const id = ch.id || ch.who, i = s.indexOf(`<circle cx="590" cy="775" r="375" fill="url(#${id}H)"/>`);
    if (i > 0) { const g = s.lastIndexOf('<g transform', i), en = g > 0 && i - g < 120 ? g : i;
      s = s.slice(0, en) + `<g clip-path="url(#${id}Bc)"><ellipse cx="610" cy="1090" rx="330" ry="120" fill="#1c1010" opacity=".42" filter="url(#${id}So)"/></g>` + s.slice(en); }
    return s; };
})();
