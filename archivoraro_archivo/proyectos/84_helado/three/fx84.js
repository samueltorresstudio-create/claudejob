// fx84.js — monta un boceto del 84: fondo + personajes (DRAW) + efectos + palabra de subtítulo
window.FX84 = (() => {
  const wordSVG = w => !w ? '' : `<g font-family="Inter" font-weight="900" font-size="112" text-anchor="middle">
    <text x="540" y="1460" fill="#1a1210" stroke="#1a1210" stroke-width="26" stroke-linejoin="round" paint-order="stroke">${w}</text>
    <text x="540" y="1460" fill="#ffd23a">${w}</text></g>`;
  function pt(cam, ch, x, y) { const f = proj(cam, ch.foot), u = proj(cam, [ch.foot[0], ch.foot[1] + 1, ch.foot[2]]); const S = Math.hypot(u[0] - f[0], u[1] - f[1]) * (ch.H || 1.6) / 1700; const pv = ch.pivot || [595, 2100];
    const a = (ch.rot || 0) * Math.PI / 180, dx = ((ch.flip ? -1 : 1) * (x - pv[0])) * S, dy = (y - pv[1]) * S; return [f[0] + dx * Math.cos(a) - dy * Math.sin(a), f[1] + dx * Math.sin(a) + dy * Math.cos(a), S]; }
  function burst(x, y, r, col = '#fff3b0') { let p = ''; for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283, rr = i % 2 ? r * .45 : r; p += (i ? 'L' : 'M') + (x + Math.cos(a) * rr).toFixed(1) + ',' + (y + Math.sin(a) * rr).toFixed(1); }
    return `<path d="${p}Z" fill="${col}" stroke="#1a1210" stroke-width="8" stroke-linejoin="round"/><circle cx="${x}" cy="${y}" r="${r * .3}" fill="#ffffff"/>`; }
  const cloud = (x, y, r, op = .95) => `<g opacity="${op}"><path d="M${x - r},${y} a${r * .55},${r * .55} 0 0 1 ${r * .5},${-r * .55} a${r * .6},${r * .6} 0 0 1 ${r},${-r * .2} a${r * .5},${r * .5} 0 0 1 ${r * .6},${r * .6} a${r * .4},${r * .4} 0 0 1 ${-r * .2},${r * .55} L${x - r * .8},${y + r * .4} a${r * .35},${r * .35} 0 0 1 ${-r * .2},${-r * .4}Z" fill="#ffffff" stroke="#3a4a5a" stroke-width="${Math.max(3, r * .08)}" stroke-linejoin="round"/></g>`;
  function shot(k, meta, ground) {
    const B = BOC[k], cam = meta[k]; document.getElementById('bg').src = 'boc84/bg_' + k + '.jpg';
    const chars = B.chars().map(c => { if (c.foot[1] === 'SUELO') c.foot = [c.foot[0], ground, c.foot[2]]; if (c.foot[1] === 'SUELO-') { c.foot = [c.foot[0], ground - 1.0, c.foot[2]]; c.buried = ground; } return c; }); let ex = '', pre = '';
    const by = id => chars.find(c => c.id === id);
    if (!window.__RIF) { const t = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); t.innerHTML = '<g>' + ACT.PROP.rifle(1) + '</g>'; document.body.appendChild(t); const bb = t.firstChild.getBBox(); window.__RIF = [bb.x + bb.width - 150, bb.y + bb.height * .3]; t.remove(); }
    // fusil SIEMPRE en una mano: se dibuja el personaje solo, se busca su mano (data-hand) y el fusil se coloca ahí; la mano se repite encima
    chars.filter(c => c.gun).forEach(c => { DRAW(cam, [c], ''); const H = [...document.querySelectorAll('#L [data-hand]')].map(e => { const r = e.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2, html: e.outerHTML, e }; }).sort((p, q) => p.x - q.x);
      const side = c.gun.hand || 'R', h = H[(side === 'R') !== !!c.flip ? H.length - 1 : 0]; const [, , S] = pt(cam, c, 595, 1000); const a = c.gun.ang, fl = Math.abs(a) > 90, k = S * c.gun.ps;
      const ar = a * Math.PI / 180, L = window.__RIF[0] * k; c.muzzle = [h.x + Math.cos(ar) * L, h.y + Math.sin(ar) * L];
      const m = h.e.parentNode.getCTM(), handSvg = `<g transform="matrix(${m.a},${m.b},${m.c},${m.d},${m.e},${m.f})">${h.html}</g>`;
      ex += `<g transform="translate(${h.x},${h.y}) rotate(${fl ? a - 180 : a}) scale(${(fl ? -1 : 1) * k},${k}) translate(-150,0)">${ACT.PROP.rifle(1)}</g>` + handSvg; });
    for (const f of B.fx || []) { const [kind, id] = f.split(':'), c = by(id);
      if (kind === 'bocaNieve') { const [x, y, S] = pt(cam, c, 600, 680); ex += `<g transform="translate(${x},${y}) scale(${S * .8})">${ACT.PROP.nieve(1)}</g>`; }
      if (kind === 'colleja') { const [x, y, S] = pt(cam, c, 720, 240); ex += burst(x, y, 150 * S / .5 * .35) + [0, 1, 2].map(i => `<circle cx="${x - 80 + i * 70}" cy="${y + 60 + i * 30}" r="${14 - i * 3}" fill="#fff" stroke="#1a1210" stroke-width="5"/>`).join(''); }
      if (kind === 'alientoG') { const [x, y, S] = pt(cam, c, 540, 680), s = 1.5; ex += cloud(x - 70 * s, y - 70 * s, 40 * s) + cloud(x - 95 * s, y - 120 * s, 34 * s, .85) + cloud(x - 120 * s, y - 200 * s, 24 * s, .65); }
      if (kind === 'aliento') { const [x, y, S] = pt(cam, c, c.flip ? 540 : 650, 680), s = Math.max(.35, S * 2.2); const sg = c.flip ? -1 : 1; ex += cloud(x + sg * 45 * s, y - 25 * s, 34 * s) + cloud(x + sg * 85 * s, y - 95 * s, 26 * s, .8) + cloud(x + sg * 110 * s, y - 160 * s, 18 * s, .6); }
      if (kind === 'enterrado') { const gy = c.buried ?? c.foot[1] + .55, g = proj(cam, [c.foot[0], gy + .05, c.foot[2]]), g2 = proj(cam, [c.foot[0] + .6, gy, c.foot[2]]), w = Math.abs(g2[0] - g[0]);
        c.clipY = g[1]; let d = `M${g[0] - w * 1.6},${g[1] + w * .35}`; for (let i = 0; i < 5; i++) { const x0 = g[0] - w * 1.6 + i * w * .64; d += ` Q${x0 + w * .32},${g[1] - w * (.28 + .1 * (i % 2))} ${x0 + w * .64},${g[1] + (i === 4 ? w * .35 : -w * .05)}`; } ex = `<path d="${d}Z" fill="#f6f9fc" stroke="#5a6a7c" stroke-width="${Math.max(3, w * .03)}" stroke-linejoin="round"/>` + ex; }
      if (kind === 'flecha') { const [x, y, S] = pt(cam, c, 595, 700), tip = [x - 60 * S * 3, y - 520 * S * 3 * .55];
        const tx = Math.min(980, Math.max(120, x - 40)), ty = y - 330 * S * 2.2, A = [tx - 330, 120], C = [tx - 380, ty - 260], Bp = [tx, ty];
        const ang = Math.atan2(Bp[1] - C[1], Bp[0] - C[0]), hx = Bp[0] - Math.cos(ang) * 130, hy = Bp[1] - Math.sin(ang) * 130;
        const d = `M${A[0]},${A[1]} Q${C[0]},${C[1]} ${hx},${hy}`, n = [Math.cos(ang + Math.PI / 2), Math.sin(ang + Math.PI / 2)];
        const head = `M${Bp[0]},${Bp[1]} L${hx + n[0] * 125 - Math.cos(ang) * 30},${hy + n[1] * 125 - Math.sin(ang) * 30} L${hx - n[0] * 125 - Math.cos(ang) * 30},${hy - n[1] * 125 - Math.sin(ang) * 30}Z`;
        ex += `<path d="${d}" stroke="#1a1210" stroke-width="128" fill="none" stroke-linecap="round"/><path d="${d}" stroke="#e8282a" stroke-width="92" fill="none" stroke-linecap="round"/><path d="${d}" stroke="#ff8a7a" stroke-width="14" fill="none" stroke-linecap="round" transform="translate(-10,-10)" opacity=".7"/>
          <path d="${head}" fill="#e8282a" stroke="#1a1210" stroke-width="16" stroke-linejoin="round"/>
          ${[0, 1, 2].map(i => `<path d="M${Bp[0] + 40 + i * 30},${Bp[1] - 70 + i * 50} l${50 + i * 10},${-20 + i * 20}" stroke="#1a1210" stroke-width="10" stroke-linecap="round"/>`).join('')}`; }
      if (kind === 'disparo') { const [x, y] = c.muzzle; ex += burst(x, y, 110); }
    }
    DRAW(cam, chars, ex + wordSVG(B.word));
  }
  return { shot };
})();
