// fx84.js — monta un boceto del 84: fondo + personajes (DRAW) + efectos + palabra de subtítulo
window.FX84 = (() => {
  const wordSVG = w => !w ? '' : `<g font-family="Inter" font-weight="900" font-size="${Math.min(112, Math.floor(960 / (w.length * .68)))}" text-anchor="middle">
    <text x="540" y="1460" fill="#1a1210" stroke="#1a1210" stroke-width="26" stroke-linejoin="round" paint-order="stroke">${w}</text>
    <text x="540" y="1460" fill="#ffffff">${w}</text></g>`;
  function pt(cam, ch, x, y) { const f = proj(cam, ch.foot), u = proj(cam, [ch.foot[0], ch.foot[1] + 1, ch.foot[2]]); const S = Math.hypot(u[0] - f[0], u[1] - f[1]) * (ch.H || 1.6) / 1700; const pv = ch.pivot || [595, 2100];
    const a = (ch.rot || 0) * Math.PI / 180, dx = ((ch.flip ? -1 : 1) * (x - pv[0])) * S, dy = (y - pv[1]) * S; return [f[0] + dx * Math.cos(a) - dy * Math.sin(a), f[1] + dx * Math.sin(a) + dy * Math.cos(a), S]; }
  function burst(x, y, r, col = '#fff3b0') { let p = ''; for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283, rr = i % 2 ? r * .45 : r; p += (i ? 'L' : 'M') + (x + Math.cos(a) * rr).toFixed(1) + ',' + (y + Math.sin(a) * rr).toFixed(1); }
    return `<path d="${p}Z" fill="${col}" stroke="#1a1210" stroke-width="8" stroke-linejoin="round"/><circle cx="${x}" cy="${y}" r="${r * .3}" fill="#ffffff"/>`; }
  // HUMO REALISTA (v2): muchas bocanadas translúcidas con degradado radial, deformadas por turbulencia y desenfocadas.
  // dir = [dx,dy] hacia donde sale; len = largo en px; r0 = grosor en la boca; k = fase (0..1) para animar.
  const FXDEFS = `<defs><filter id="humoF" x="-50%" y="-50%" width="200%" height="200%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="3" seed="4" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="60" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="5"/></filter>
    <filter id="blurF"><feGaussianBlur stdDeviation="3"/></filter>
    <radialGradient id="humoG"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".45" stop-color="#eef3f8" stop-opacity=".6"/><stop offset="1" stop-color="#dfe7ef" stop-opacity="0"/></radialGradient>
    <radialGradient id="humoS"><stop offset="0" stop-color="#8496aa" stop-opacity=".55"/><stop offset=".6" stop-color="#9aaabb" stop-opacity=".25"/><stop offset="1" stop-color="#9aaabb" stop-opacity="0"/></radialGradient>
    <radialGradient id="flashG"><stop offset="0" stop-color="#ffffff"/><stop offset=".25" stop-color="#fff6c0"/><stop offset=".55" stop-color="#ffb02a" stop-opacity=".9"/><stop offset="1" stop-color="#ff6a00" stop-opacity="0"/></radialGradient></defs>`;
  // VAHO / HUMO v4: chorro que sale estrecho y denso de la boca, se abre, se enrosca con el viento y se deshace.
  // Tres capas: sombra gris-azulada (da volumen sobre fondos claros), cuerpo blanco y núcleo brillante; turbulencia + desenfoque.
  function humo(x, y, dir, len, r0, k = .5, op = 1) { let sh = '', bo = '', co = ''; const n = 26, ang = Math.atan2(dir[1], dir[0]);
    for (let i = 0; i < n; i++) { const f = (i / n + k * .37) % 1, e = Math.pow(f, .8), d = e * len, r = r0 * (.55 + e * 3.1), sw = Math.sin(f * 9 + i * 1.7) * r * .55 * e;
      const px = x + Math.cos(ang) * d - Math.sin(ang) * sw, py = y + Math.sin(ang) * d + Math.cos(ang) * sw - e * e * len * .45, a = op * Math.pow(1 - f, 1.3) * (.6 + .4 * Math.sin(i * 2.3) ** 2);
      sh += `<circle cx="${(px + r * .18).toFixed(1)}" cy="${(py + r * .3).toFixed(1)}" r="${(r * .95).toFixed(1)}" fill="url(#humoS)" opacity="${(a * .9).toFixed(2)}"/>`;
      bo += `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="${r.toFixed(1)}" fill="url(#humoG)" opacity="${a.toFixed(2)}"/>`;
      if (f < .35) co += `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="${(r * .45).toFixed(1)}" fill="#ffffff" opacity="${(a * .8).toFixed(2)}"/>`; }
    const id = 'hF' + (humo.n = (humo.n || 0) + 1), sc = Math.max(6, r0 * 1.5), bl = Math.max(1.2, r0 * .16);
    return `<filter id="${id}" filterUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920"><feTurbulence type="fractalNoise" baseFrequency="${(.7 / r0).toFixed(4)}" numOctaves="3" seed="${humo.n}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="${sc.toFixed(1)}" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="${bl.toFixed(1)}"/></filter><g filter="url(#${id})">${sh}${bo}${co}</g>`; }
  // FOGONAZO: estrella de luz con degradado (no recortable de cómic) + cono de llama alargado en la dirección del cañón
  function fogonazo(x, y, ang, s) { const a = ang * 180 / Math.PI; return `<g transform="translate(${x},${y}) rotate(${a})"><circle r="${150 * s}" fill="url(#flashG)" opacity=".9"/>
    <path d="M0,0 L${260 * s},${-34 * s} L${200 * s},0 L${260 * s},${34 * s}Z" fill="#fff3b0"/><path d="M0,0 L${150 * s},${-70 * s} L${110 * s},0 L${150 * s},${70 * s}Z" fill="#ffd060" opacity=".9"/>
    <circle r="${45 * s}" fill="#ffffff"/></g>`; }
  function shot(k, meta, ground) { document.getElementById('bg').src = 'boc84/bg_' + k + '.jpg'; draw(BOC[k], meta[k], ground); }
  // draw(B, cam, ground): B = { chars: () => [...], fx: ['tipo:id' | {k, id, a}], word, k } — lo usan las fotos y el clip (clip84.js)
  function draw(B, cam, ground) {
    const chars = B.chars().map(c => { if (c.wall) { const w = proj(cam, [c.foot[0], c.wall + .06, -17.3]); c.clipY = w[1]; }   // escondido detrás del muro: se corta en el borde de arriba del muro
      if (c.foot[1] === 'SUELO') c.foot = [c.foot[0], ground, c.foot[2]]; if (c.foot[1] === 'SUELO-') { c.foot = [c.foot[0], ground - 1.0, c.foot[2]]; c.buried = ground; } return c; }); let ex = '', pre = '';
    const by = id => chars.find(c => c.id === id);
    // mano que va a un punto de OTRO personaje (p. ej. la colleja: la mano del sargento sobre el casco del helado): pose.R.to = [id, x, y]
    chars.forEach(c => ['L', 'R'].forEach(sd => { const a = c.pose && c.pose[sd]; if (!a || !a.to) return; const [tid, tx, ty] = a.to, T = pt(cam, by(tid), tx, ty);
      const f = proj(cam, c.foot), [, , S] = pt(cam, c, 595, 1000), pv = c.pivot || [595, 2100], xd = pv[0] + (T[0] - f[0]) / S * (c.flip ? -1 : 1), yd = pv[1] + (T[1] - f[1]) / S;
      const sh = (sd === 'R') ? [888, 1270] : [305, 1260], m = a.toMix ?? 1, d0 = a.d || [xd - sh[0], yd - sh[1]]; a.d = [d0[0] + (xd - sh[0] - d0[0]) * m, d0[1] + (yd - sh[1] - d0[1]) * m]; }));
    if (!window.__RIF) { const t = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); t.innerHTML = '<g>' + ACT.PROP.rifle(1) + '</g>'; document.body.appendChild(t); const bb = t.firstChild.getBBox(); window.__RIF = [bb.x + bb.width - 150, bb.y + bb.height * .3]; t.remove(); }
    // (11-12) si el personaje está fuera de cuadro y no hay mano visible, no se dibuja el fusil (if (!h) return)
    // fusil SIEMPRE en una mano: se dibuja el personaje solo, se busca su mano (data-hand) y el fusil se coloca ahí; la mano se repite encima
    chars.filter(c => c.gun).forEach(c => { DRAW(cam, [c], ''); const H = [...document.querySelectorAll('#L [data-hand]')].map(e => { const r = e.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2, html: e.outerHTML, e }; }).sort((p, q) => p.x - q.x);
      const side = c.gun.hand || 'R', h = H[(side === 'R') !== !!c.flip ? H.length - 1 : 0]; if (!h) return; const [, , S] = pt(cam, c, 595, 1000); const a = c.gun.ang, fl = Math.abs(a) > 90, k = S * c.gun.ps;
      const ar = a * Math.PI / 180, L = window.__RIF[0] * k; c.handXY = [h.x, h.y]; c.muzzle = [h.x + Math.cos(ar) * L, h.y + Math.sin(ar) * L];
      const m = h.e.parentNode.getCTM(), handSvg = `<g transform="matrix(${m.a},${m.b},${m.c},${m.d},${m.e},${m.f})">${h.html}</g>`;
      ex += `<g transform="translate(${h.x},${h.y}) rotate(${fl ? a - 180 : a}) scale(${(fl ? -1 : 1) * k},${k}) translate(-150,0)">${ACT.PROP.rifle(1)}</g>` + handSvg; });
    for (const f of B.fx || []) { const [kind, id, amt] = typeof f === 'string' ? [...f.split(':'), 1] : [f.k, f.id, f.a ?? 1], c = by(id); if (!c || amt <= 0) continue;
      if (window.FXX && FXX[kind]) { ex += FXX[kind](cam, c, f, amt, pt); continue; }   // efectos nuevos del 84 v2 (chars84.js)
      if (kind === 'bocaNieve' && amt < .6) { }   // (v12) el usuario: «se queda una marca de nieve en la boca, quítalas» → solo el instante del mordisco
      else if (kind === 'bocaNieve') { const [x, y, S] = pt(cam, c, f.x ?? 600, f.y ?? 680); ex += `<g transform="translate(${x},${y}) scale(${S * .8 * amt * (f.s || 1)})">${ACT.PROP.nieve(1)}</g>`; }
      if (kind === 'manoNieve') { DRAW(cam, [c], ''); const H = [...document.querySelectorAll('#L [data-hand]')].map(e => { const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }).sort((p, q) => p[0] - q[0]);
        const [x, y] = H[c.flip ? 0 : H.length - 1], [, , S] = pt(cam, c, 595, 1000); ex += `<g transform="translate(${x},${y - 10 * S}) scale(${S * .75 * amt * (f.s || 1)})">${ACT.PROP.nieve(1)}</g>`; }   // puñado de nieve en la mano derecha
      // ---- comer nieve v2 (11-12, el usuario: «mejora muchísimo la animación de comer nieve») ----
      if (kind === 'migas') { const [x, y, S] = pt(cam, c, 605, 690), g = S * 3.8, ph = amt; // migas que saltan de la boca al morder y caen con gravedad
        for (let i = 0; i < 22; i++) { const a = -Math.PI / 2 + (i / 21 - .5) * 2.6 + Math.sin(i * 3.1) * .2, v = (120 + (i * 53 % 110)) * g, tt = ph * (.8 + (i % 5) * .08);
          const px = x + Math.cos(a) * v * tt, py = y + Math.sin(a) * v * tt + 520 * g * tt * tt, r = (5 + (i * 7 % 6)) * g * (1 - ph * .5), o = Math.max(0, 1 - ph * 1.1);
          ex += `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="${r.toFixed(1)}" fill="#ffffff" stroke="#8a9aac" stroke-width="${(1.5 * g).toFixed(1)}" opacity="${o.toFixed(2)}"/>`; } }
      if (kind === 'puff') { const H = (DRAW(cam, [c], ''), [...document.querySelectorAll('#L [data-hand]')].map(e => { const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }).sort((p, q) => p[0] - q[0]));
        const [hx] = H[c.flip ? 0 : H.length - 1], y = c.clipY ?? pt(cam, c, 595, 1300)[1], [, , S] = pt(cam, c, 595, 1000), g = S * 2.4, ph = amt;   // polvo de nieve al coger el puñado del borde del muro
        for (let i = 0; i < 16; i++) { const a = -Math.PI / 2 + (i / 15 - .5) * 2.4, v = (60 + (i * 41 % 80)) * g, px = hx + Math.cos(a) * v * ph, py = y - 10 * g + Math.sin(a) * v * ph + 300 * g * ph * ph, o = Math.max(0, 1 - ph);
          ex += `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="${((6 + i % 4 * 4) * g).toFixed(1)}" fill="#ffffff" opacity="${(o * .95).toFixed(2)}"/>`; } }
      if (kind === 'mejillas') { const [, , S] = pt(cam, c, 595, 1000); // carrillos hinchados con la nieve dentro (bultos del color de la piel con brillo y contorno)
        for (const sd of [-1, 1]) { const [x, y] = pt(cam, c, 595 + sd * 225, 640), rx = 105 * S * amt, ry = 95 * S * amt;
          ex += `<ellipse cx="${x}" cy="${y}" rx="${rx.toFixed(1)}" ry="${ry.toFixed(1)}" fill="#f8e6c4" stroke="#1a1210" stroke-width="${(9 * S).toFixed(1)}"/><ellipse cx="${x - sd * rx * .2}" cy="${y - ry * .35}" rx="${(rx * .35).toFixed(1)}" ry="${(ry * .22).toFixed(1)}" fill="#ffffff" opacity=".7"/><ellipse cx="${x}" cy="${y + ry * .15}" rx="${(rx * .55).toFixed(1)}" ry="${(ry * .35).toFixed(1)}" fill="#ff9a88" opacity=".35"/>`; } }
      if (kind === 'escalofrio') { const [x, y, S] = pt(cam, c, 595, c.who === 'ene' && c.front ? 1680 : 470); // rayitas de frío alrededor de la cabeza (cerebro congelado)
        ex += [0, 1, 2, 3, 4, 5].map(i => { const a = -Math.PI + i * Math.PI / 5, r0 = 340 * S, r1 = 420 * S + 20 * S * Math.sin(i + amt * 30); return `<path d="M${x + Math.cos(a) * r0},${y + Math.sin(a) * r0 * .9} L${x + Math.cos(a) * r1},${y + Math.sin(a) * r1 * .9}" stroke="#4aa8e8" stroke-width="${12 * S}" stroke-linecap="round" opacity="${Math.min(1, amt).toFixed(2)}"/>`; }).join(''); }
      if (kind === 'colleja') { const [x, y, S] = pt(cam, c, 330, 470); // nieve del casco que salta con el golpe + marquitas de impacto
        const sp = .4 + 1.2 * (1 - amt), opc = Math.min(1, amt * 1.5); ex += `<g opacity="${opc.toFixed(2)}">`;
        for (let i = 0; i < 18; i++) { const a = -2.6 + i * .17, d = (60 + (i * 37 % 90)) * S * 2.4 * sp; ex += `<circle cx="${(x + Math.cos(a) * d).toFixed(0)}" cy="${(y + Math.sin(a) * d).toFixed(0)}" r="${(6 + i % 4 * 4) * S * 2.4}" fill="#ffffff" stroke="#8a9aac" stroke-width="2"/>`; }
        ex += [0, 1, 2].map(i => { const a = -1.9 + i * .5; return `<path d="M${x + Math.cos(a) * 90 * S * 2.4},${y + Math.sin(a) * 90 * S * 2.4} l${Math.cos(a) * 60 * S * 2.4},${Math.sin(a) * 60 * S * 2.4}" stroke="#1a1210" stroke-width="${10 * S * 2.4}" stroke-linecap="round"/>`; }).join('') + '</g>'; }
      if (kind === 'aliento' || kind === 'alientoG') { const fr = c.who === 'ene' && c.front, sg = (c.flip ? -1 : 1) * (c.breathDir || 1), [x, y, S] = pt(cam, c, fr ? 595 + sg * 30 : 600 + sg * 60, c.mouthY ?? 305), g = kind === 'alientoG' ? 1.6 : 1, r0 = Math.max(10, 80 * S * g);
        if (!isFinite(x) || !isFinite(y) || !isFinite(S) || x < 40 || x > 1040 || y < 40 || y > 1880) { window.__ALX = [x, y, S]; continue; }   // (v13e) boca fuera de pantalla: sin vaho (salía un cuadrado negro en la esquina)
        // (v10) el tumbado DE FRENTE: el vaho sale de la BOCA (antes salía del borde de la capucha, «por sitios donde no debería»)
        ex += fr ? humo(x + sg * r0 * .35, y, [sg * .8, -.6], Math.max(110, 1100 * S * g), r0 * .8, B.k ?? .5, amt * .75) : humo(x + sg * r0 * 1.2, y + r0 * .3, [sg, -.45], Math.max(110, 1300 * S * g), r0, B.k ?? .5, amt * .75); }   // sale de la boca hacia un lado (sin tapar la cara)
      if (kind === 'conoMano') { DRAW(cam, [c], ''); const H = [...document.querySelectorAll('#L [data-hand]')].map(e => { const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }).sort((p, q) => p[0] - q[0]);   // (v12) cucurucho COGIDO con la mano y con bola de nieve
        const [x, y] = H[c.flip ? 0 : H.length - 1], [, , S] = pt(cam, c, 595, 1000), s = S * 1.5 * (f.s || 1);
        ex += `<g transform="translate(${x},${y}) scale(${s}) rotate(${f.r || 0}) translate(0,-95)"><path d="M-55,-10 L55,-10 L0,160 Z" fill="#d8a052" stroke="#1a1210" stroke-width="9" stroke-linejoin="round"/><path d="M-40,15 L25,100 M-15,-10 L42,60 M40,15 L-22,100" stroke="#a8702a" stroke-width="6"/>${f.vacio ? '<ellipse cx="0" cy="-10" rx="55" ry="14" fill="#8a5a22" stroke="#1a1210" stroke-width="7"/>' : '<circle cx="0" cy="-52" r="64" fill="#ffffff" stroke="#5a7a98" stroke-width="9"/><circle cx="-22" cy="-74" r="14" fill="#e8f4ff"/><circle cx="18" cy="-30" r="8" fill="#d8e8f8"/>'}</g>`; }
      if (kind === 'recorte') { c.clipY = proj(cam, f.p)[1]; }   // (v12) recorta al personaje por debajo de un punto del mundo (se hunde detrás de la nieve)
      if (kind === 'enterrado') { const gy = c.buried ?? c.foot[1] + .55, g = proj(cam, [c.foot[0], gy + .05, c.foot[2]]), g2 = proj(cam, [c.foot[0] + .6, gy, c.foot[2]]), w = Math.abs(g2[0] - g[0]);
        c.clipY = g[1]; let d = `M${g[0] - w * 1.6},${g[1] + w * .35}`; for (let i = 0; i < 5; i++) { const x0 = g[0] - w * 1.6 + i * w * .64; d += ` Q${x0 + w * .32},${g[1] - w * (.28 + .1 * (i % 2))} ${x0 + w * .64},${g[1] + (i === 4 ? w * .35 : -w * .05)}`; } ex = `<path d="${d}Z" fill="#f6f9fc" stroke="#5a6a7c" stroke-width="${Math.max(3, w * .03)}" stroke-linejoin="round"/>` + ex; }
      if (kind === 'disparo' && c.muzzle) { const [x, y] = c.muzzle, a = c.gun.ang * Math.PI / 180, s = c.gun.ps * .9; // fogonazo + humo del cañón + casquillo + nieve que salta del parapeto
        ex += humo(x + Math.cos(a) * 40, y + Math.sin(a) * 40, [Math.cos(a), Math.sin(a) - .4], 320, 26, .3, .8) + fogonazo(x, y, a, s);
        const [hx, hy] = c.handXY || [x - 300, y]; ex += `<g transform="translate(${hx + 60},${hy - 120}) rotate(35)"><rect x="-9" y="-22" width="18" height="44" rx="5" fill="#d8a640" stroke="#1a1210" stroke-width="5"/><rect x="-9" y="-22" width="18" height="10" fill="#b07a20"/></g>`;
        for (let i = 0; i < 14; i++) { const px = x + 40 + i * 22, py = y + 140 + Math.sin(i * 1.7) * 40 - (i % 3) * 30; ex += `<circle cx="${px}" cy="${py}" r="${8 + i % 3 * 5}" fill="#ffffff" opacity=".9" stroke="#9aa8b8" stroke-width="2"/>`; } }
    }
    for (const o of B.over || []) if (window.FXX && FXX[o.k]) ex += FXX[o.k](cam, null, Object.assign({}, o, o.onId ? { on: by(o.onId) } : {}, o.fromId ? { from: by(o.fromId) } : {}), o.a ?? 1, pt);   // efectos sin personaje (mira, sello, conejo, cartel, reloj)
    let lip = '';                                                          // labio de nieve encima del corte del muro (tapa la raya recta)
    chars.filter(c => c.wall).forEach(c => { const a = pt(cam, c, 60, 0)[0], b = pt(cam, c, 1130, 0)[0], [, , S] = pt(cam, c, 595, 1000), y = c.clipY, r = Math.max(8, 80 * S), n = Math.max(4, Math.round((b - a) / (r * 1.6)));
      let d = `M${a},${y + r * .5}`; for (let i = 0; i < n; i++) { const x0 = a + (b - a) * i / n, x1 = a + (b - a) * (i + 1) / n; d += ` Q${(x0 + x1) / 2},${y - r * (.55 + .35 * ((i * 7 + c.id.length) % 3) / 2)} ${x1},${y + r * .05}`; }
      lip += `<path d="${d} L${b},${y + r * 1.1} L${a},${y + r * 1.1}Z" fill="#f4f8fc"/><path d="${d}" fill="none" stroke="#2a1a14" stroke-width="${Math.max(2, r * .1)}" stroke-linejoin="round" stroke-linecap="round"/>`; });
    DRAW(cam, chars, FXDEFS + ex + lip + (B.top || []).map(o => window.FXX && FXX[o.k] ? FXX[o.k](cam, null, o, o.a ?? 1, pt) : '').join('') + (B.fade > 0 ? `<rect x="-50" y="-50" width="1200" height="2050" fill="#141418" opacity="${Math.min(1, B.fade).toFixed(3)}"/>` : '') + wordSVG(B.word));   // B.fade: fundido a negro (transición por el humo)
  }
  return { shot, draw, wordSVG };
})();
