// fx82.js — monta un boceto del 82: fondo + personajes (DRAW) + efectos + palabra de subtítulo
window.FX82 = (() => {
  const wordSVG = w => `<g font-family="Inter" font-weight="900" font-size="112" text-anchor="middle">
    <text x="540" y="1390" fill="#1a1210" stroke="#1a1210" stroke-width="26" stroke-linejoin="round" paint-order="stroke">${w}</text>
    <text x="540" y="1390" fill="#ffd23a">${w}</text></g>`;
  // punto del dibujo (x,y en coords 1700) de un personaje → pantalla
  function pt(cam, ch, x, y) { const f = proj(cam, ch.foot), u = proj(cam, [ch.foot[0], ch.foot[1] + 1, ch.foot[2]]); const S = Math.hypot(u[0] - f[0], u[1] - f[1]) * (ch.H || 1.6) / 1700; const pv = ch.pivot || [595, 2100];
    const a = (ch.rot || 0) * Math.PI / 180, dx = (x - pv[0]) * S, dy = (y - pv[1]) * S; return [f[0] + dx * Math.cos(a) - dy * Math.sin(a), f[1] + dx * Math.sin(a) + dy * Math.cos(a), S]; }
  function burst(x, y, r) { let p = ''; for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283, rr = i % 2 ? r * .45 : r; p += (i ? 'L' : 'M') + (x + Math.cos(a) * rr).toFixed(1) + ',' + (y + Math.sin(a) * rr).toFixed(1); }
    return `<path d="${p}Z" fill="#fff3b0" stroke="#1a1210" stroke-width="8" stroke-linejoin="round"/><circle cx="${x}" cy="${y}" r="${r * .3}" fill="#ffffff"/>`; }
  function shot(k, meta) {
    const base = k.replace('_scope', ''), B = BOC[base], cam = meta[k];
    document.getElementById('bg').src = 'boc82/bg_' + k + '.jpg';
    if (k.endsWith('_scope')) {   // mira telescópica: círculo, retícula y borde de la trinchera
      const ex = `<defs><mask id="sm"><rect width="1080" height="1920" fill="white"/><circle cx="540" cy="900" r="470" fill="black"/></mask></defs>
       <rect width="1080" height="1920" fill="#0a0806" mask="url(#sm)"/><circle cx="540" cy="900" r="470" fill="none" stroke="#1a1210" stroke-width="30"/>
       <path d="M70,900 H460 M620,900 H1010 M540,430 V820 M540,980 V1370" stroke="#111" stroke-width="7"/><circle cx="540" cy="900" r="6" fill="#c0281c"/>` + wordSVG('ESPERAR');
      DRAW(cam, [], ex); return; }
    const chars = B.chars(); let ex = '';
    const hd = chars.find(c => c.id && c.id.startsWith('hh'));
    if (B.fx === 'blast' && hd) { const [x, y, S] = pt(cam, hd, 590, 775);
      ex += burst(x + 40, y - 60, 120) + [...Array(9)].map((_, i) => { const a = -2.4 + i * .35, d = 160 + i * 18; return `<rect x="${x + Math.cos(a) * d}" y="${y + Math.sin(a) * d}" width="34" height="18" rx="4" fill="#e0c89c" stroke="#1a1210" stroke-width="5" transform="rotate(${i * 37},${x + Math.cos(a) * d},${y + Math.sin(a) * d})"/>`; }).join('')
        + [...Array(5)].map((_, i) => `<path d="M${x - 60 - i * 30},${y - 200 + i * 60} l-140,${-40 + i * 10}" stroke="#1a1210" stroke-width="7" stroke-linecap="round"/>`).join(''); }
    if (B.fx === 'rod' && hd) { const [x, y, S] = pt(cam, hd, 520, 640), [x2, y2] = pt(cam, hd, 640, 860);
      const dx = x - x2, dy = y - y2, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
      ex += `<path d="M${x2 - ux * 260},${y2 - uy * 260} L${x + ux * 420},${y + uy * 420}" stroke="#1a1210" stroke-width="22" stroke-linecap="round"/><path d="M${x2 - ux * 260},${y2 - uy * 260} L${x + ux * 420},${y + uy * 420}" stroke="#b08048" stroke-width="10" stroke-linecap="round"/>
        <path d="M${x + ux * 440},${y + uy * 440} L${x + ux * 1400},${y + uy * 1400}" stroke="#fff3b0" stroke-width="8" stroke-dasharray="26 22" stroke-linecap="round" opacity=".95"/>`; }
    chars.filter(c => c.gun).forEach(c => { const at = c.gun.at || [888 + c.pose.R.d[0], 1270 + c.pose.R.d[1]]; const [hx, hy, S] = pt(cam, c, at[0], at[1]); const a = c.gun.ang, fl = Math.abs(a) > 90;
      c.svg2 = `<g transform="translate(${hx},${hy}) rotate(${fl ? a - 180 : a}) scale(${(fl ? -1 : 1) * S * c.gun.ps},${S * c.gun.ps}) translate(-150,0)">${ACT.PROP.rifle(1)}</g>`; ex = c.svg2 + ex; });
    if (B.fx === 'rifle') { const s = chars.find(c => c.who === 'sar'); const [x, y] = pt(cam, s, 640 + 1180, 760 - 30); ex += burst(x, y, 60); }
    DRAW(cam, chars, ex + wordSVG(B.word));
  }
  return { shot };
})();
