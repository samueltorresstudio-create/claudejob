// sc82.js v2 (07-12-2026) — 82 «Las cabezas de cartón». UNA SOLA CÁMARA CONTINUA para todo el vídeo (el usuario no quiere cortes):
// la cámara vuela por encima del campo entre la trinchera y el árbol del francotirador, entra en la mira, sigue a la bala…
// Los personajes son de un mundo único: cada «momento» (SH) dice qué hace cada uno; el francotirador vive siempre en su árbol.
// Caras SOLO las aprobadas (boceto_5caras): k_chulo, k_contento, k_rabia, k_sorpresa, k_esfuerzo (esta solo haciendo fuerza, nunca hablando).
// Geografía: trinchera a lo largo de x (z −1 parapeto … +1 pared de atrás), suelo de fuera y≈2.2. Árbol del francotirador en (5,−46).
(function (G) {
  const M = G.MOV, E = M.E, N = M.noise, cl = M.cl, lerp = M.lerp;
  const FY = .13, HEADH = 1.2, STEP = [-0.6, .47, -0.78], HU = 1700 / HEADH;   // HU: unidades de dibujo de la cabeza por metro
  const CROUCH = { hip: [0, 170], L: [-70, 0], R: [70, 0], kneeOut: .55, rotL: -10, rotR: 10 };
  const arms = (L, R, h = 'open') => ({ L: { d: L, hand: h }, R: { d: R || L, hand: h } });
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-zñ]/g, '');
  const tw = (i, s, n = 0) => { const L = G.LINES[i]; let c = 0; for (const w of L.w) if (norm(w[2]).startsWith(norm(s)) && c++ === n) return w[0]; throw new Error('palabra ' + s + ' en ' + i); };
  const LT = i => G.LINES[i];
  const u01 = (t, a, b) => cl((t - a) / (b - a));
  const env = (t, a0, a1, b0, b1) => E.inOut(u01(t, a0, a1)) * (1 - E.inOut(u01(t, b0, b1)));
  // habla como en las referencias: en toda la frase la boca es un óvalo pequeño; dentro de cada palabra cambia de tamaño cada ~0,08 s (raya, óvalo, O, O grande)
  const VIS = [.32, .62, .9, .5, 1, .28, .75, .45];
  function talk(t, spans) { for (const [i, from] of spans) { const L = LT(i); let on = from == null, t0 = null, t1 = null;
      for (const w of L.w) { if (!on && norm(w[2]).startsWith(norm(from))) on = true; if (on) { if (t0 == null) t0 = w[0]; t1 = w[1]; } }
      if (t0 == null || t < t0 - .03 || t > t1 + .06) continue;
      for (const w of L.w) if (w[0] >= t0 && t >= w[0] && t <= w[1] + .02) { const k = Math.floor(t * 12.5), h = (k * 7 + Math.floor(w[0] * 31)) % VIS.length; return VIS[h]; }
      return .08; } return 0; }
  const blink = (t, seed) => { const p = 2.6 + (seed % 3) * .7, x = (t + seed * 1.37) % p; return x < .11 ? 1 : 0; };
  const life = (t, seed, a = 1) => ({ head: [N(t * .7, seed) * 5 * a, N(t * .5, seed + 2) * 3 * a, N(t * .6, seed + 4) * 5 * a], lean: N(t * .4, seed + 6) * 2.5 * a });
  function walkF(ph, amp = 1) { const s = Math.sin(ph), c = Math.cos(ph);
    return { legIK: { hip: [6 * s * amp, 14 * amp * (1 - Math.abs(c))], L: [0, -60 * amp * Math.max(0, s)], R: [0, -60 * amp * Math.max(0, -s)], kneeOut: .25 }, lean: 0, rot: 2.2 * s * amp, head: [0, 4 * Math.abs(s) * amp, -3 * s * amp] }; }
  const P = (o, ...a) => Object.assign({}, o, ...a);
  // cara por tramos: [[desde, cara], ...]
  const faceAt = (t, L) => { let f = L[0][1]; for (const [a, c] of L) if (t >= a) f = c; return f; };
  const head = (o, sx = 1) => { const s = cabezaCarton(o); return sx === 1 ? s : `<g transform="translate(590,775) scale(${sx.toFixed(3)},1) translate(-590,-775)">${s}</g>`; };
  const V = { sub: (a, b) => a.map((v, i) => v - b[i]), add: (a, b) => a.map((v, i) => v + b[i]), mul: (a, k) => a.map(v => v * k), len: a => Math.hypot(...a), lerp: (a, b, k) => a.map((v, i) => v + (b[i] - v) * k) };
  V.norm = a => V.mul(a, 1 / V.len(a));
  // ---------- proyección de personajes ----------
  function pt(cam, ch, x, y) { const f = proj(cam, ch.foot), u = proj(cam, [ch.foot[0], ch.foot[1] + 1, ch.foot[2]]); const S = Math.hypot(u[0] - f[0], u[1] - f[1]) * (ch.H || 1.6) / 1700; const pv = ch.pivot || [595, 2100];
    const a = (ch.rot || 0) * Math.PI / 180, dx = ((ch.flip ? -1 : 1) * (x - pv[0])) * S, dy = (y - pv[1]) * S; return [f[0] + dx * Math.cos(a) - dy * Math.sin(a), f[1] + dx * Math.sin(a) + dy * Math.cos(a), S]; }
  function ptInv(cam, ch, sx, sy) { const f = proj(cam, ch.foot), u = proj(cam, [ch.foot[0], ch.foot[1] + 1, ch.foot[2]]); const S = Math.hypot(u[0] - f[0], u[1] - f[1]) * (ch.H || 1.6) / 1700; const pv = ch.pivot || [595, 2100];
    const a = -(ch.rot || 0) * Math.PI / 180, X = sx - f[0], Y = sy - f[1], dx = X * Math.cos(a) - Y * Math.sin(a), dy = X * Math.sin(a) + Y * Math.cos(a); return [pv[0] + (ch.flip ? -1 : 1) * dx / S, pv[1] + dy / S]; }
  const HOFF = {};
  function probe(who, side) { const k = who + side; if (HOFF[k]) return HOFF[k]; if (!ACT.PROP.__probe) ACT.PROP.__probe = () => '<circle id="__pb" r="2" fill="red"/>';
    const d = [0, 0], pose = side === 'L' ? { L: { d, hand: 'fist', prop: '__probe', ps: 1, front: 1 }, R: { d: [-10, 470] } } : { R: { d, hand: 'fist', prop: '__probe', ps: 1, front: 1 }, L: { d: [-10, 470] } };
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); g.innerHTML = PJ82({ who, pose }); const sv = document.getElementById('L'); sv.appendChild(g);
    const c = g.querySelector('#__pb'), m = c.getCTM(), r = sv.getCTM().inverse().multiply(m); sv.removeChild(g); return HOFF[k] = [r.e, r.f]; }
  function reach(cam, ch, side, sx, sy) { const want = ptInv(cam, ch, sx, sy), pr = probe(ch.who, side), C0 = cuerpo(CAST82[ch.who].tipo, {}), k = Math.min(1, C0.sy * 1.15), dy = want[1] - pr[1];
    return [(side === 'L' ? -1 : 1) * (want[0] - pr[0]), dy > 0 ? dy / k : dy]; }
  // pone la mano «side» del personaje en el punto de pantalla (x,y), mezclando con la pose que ya tenía (w 0..1)
  function grab(cam, ch, side, x, y, w = 1, hand = 'fist') { if (w <= 0) return; const d = reach(cam, ch, side, x, y), r = (ch.pose[side] && ch.pose[side].d) || [-10, 470]; ch.pose[side] = { d: [lerp(r[0], d[0], w), lerp(r[1], d[1], w)], hand: w > .5 ? hand : (ch.pose[side].hand || 'open') }; }
  function hand(ch, side) { const d = (ch.pose && ch.pose[side] && ch.pose[side].d) || [-10, 470], C = cuerpo(CAST82[ch.who].tipo, {}), k = Math.min(1, C.sy * 1.15), o = probe(ch.who, side);
    return [o[0] + (side === 'L' ? -d[0] : d[0]), o[1] + (d[1] > 0 ? d[1] * k : d[1])]; }
  function held(cam, ch, side, svg, ax, ay, sc = HEADH / 1.6, rot = 0, off = [0, 0]) { const h = hand(ch, side), [x, y, S] = pt(cam, ch, h[0] + off[0], h[1] + off[1]);
    return `<g data-held="${ch.who}" transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${rot.toFixed(1)}) scale(${(S * sc * (ch.H || 1.6) / 1.6).toFixed(4)}) translate(${-ax},${-ay})">${svg}<circle data-anchor="1" cx="${ax}" cy="${ay}" r="0"/></g>`; }
  // objeto del mundo en pantalla: centro de la cabeza de cartón (centro + palo de longitud Ls por debajo)
  const headObj = (svg, c, Ls, o = {}) => P({ svg, id: o.id || 'hh', foot: [c[0], c[1] - (1130 + Ls - 775) / HU, c[2]], pivot: [590, 1130 + Ls], H: HEADH, center: c }, o);
  function burst(x, y, r, n = 14) { let p = ''; for (let i = 0; i < n; i++) { const a = i / n * 6.283, rr = i % 2 ? r * .45 : r; p += (i ? 'L' : 'M') + (x + Math.cos(a) * rr).toFixed(1) + ',' + (y + Math.sin(a) * rr).toFixed(1); }
    return `<path d="${p}Z" fill="#fff3b0" stroke="#1a1210" stroke-width="8" stroke-linejoin="round"/><circle cx="${x}" cy="${y}" r="${r * .3}" fill="#ffffff"/>`; }
  const glint = (x, y, r, a = 1) => `<g opacity="${cl(a).toFixed(2)}"><circle cx="${x}" cy="${y}" r="${r * .9}" fill="#fff6c8" opacity=".35"/><path d="M${x - r * 2.2},${y} L${x - r * .2},${y - r * .2} L${x},${y - r * 2.2} L${x + r * .2},${y - r * .2} L${x + r * 2.2},${y} L${x + r * .2},${y + r * .2} L${x},${y + r * 2.2} L${x - r * .2},${y + r * .2}Z" fill="#ffffff"/><circle cx="${x}" cy="${y}" r="${r * .35}" fill="#fffbe8"/></g>`;
  const flash = a => a > 0 ? `<rect width="1080" height="1920" fill="#fffbe8" opacity="${cl(a).toFixed(2)}"/>` : '';
  const black = a => a > 0 ? `<rect width="1080" height="1920" fill="#000" opacity="${cl(a).toFixed(2)}"/>` : '';
  // varilla METIDA de verdad (usuario: «está superpuesta»): se dibuja dentro del dibujo de la cabeza (así queda detrás del soldado que
  // está delante), entra por detrás de la cabeza (la parte de dentro no se ve) y sale por el agujero de la frente hacia el árbol.
  const HOLE_F = [600, 590], HOLE_B = [660, 590];
  function rodThrough(cam, hd, A, B, w, col = '#b9a07a') {
    const HO = /data-hole="nuca"/.test(hd.svg) ? HOLE_B : HOLE_F;   // vista desde detrás: la varilla entra por el agujero de la NUCA (antes iba al de la frente y parecía meterse por otro sitio)
    const f = proj(cam, hd.foot), u = proj(cam, V.add(hd.foot, [0, 1, 0])), S = Math.hypot(u[0] - f[0], u[1] - f[1]) * HEADH / 1700, pv = hd.pivot;
    const Lc = p => [pv[0] + (p[0] - f[0]) / S, pv[1] + (p[1] - f[1]) / S], Wc = q => [f[0] + (q[0] - pv[0]) * S, f[1] + (q[1] - pv[1]) * S];
    const cc = Lc(proj(cam, hd.center)), off = [HO[0] - cc[0], HO[1] - cc[1]], a = V2a(Lc(A), off), b = V2a(Lc(B), off);
    const len = Math.hypot(b[0] - a[0], b[1] - a[1]), d = [(b[0] - a[0]) / len, (b[1] - a[1]) / len], at = s => [a[0] + d[0] * s, a[1] + d[1] * s];
    const R = 392, ox = a[0] - 590, oy = a[1] - 775, pb = ox * d[0] + oy * d[1], disc = pb * pb - (ox * ox + oy * oy - R * R), s2 = disc > 0 ? -pb + Math.sqrt(disc) : 0;
    const sH = (HO[0] - a[0]) * d[0] + (HO[1] - a[1]) * d[1], lw = w / S, hr = lw * 1.05; let o = '';
    // agujero de la frente: boquete oscuro con bordes de cartón roto; la varilla entra por él (se estrecha al hundirse)
    const hx = HO[0], hy = HO[1], rag = [...Array(9)].map((_, i) => { const q = i / 9 * 6.283, r = hr * (1.25 + .35 * Math.sin(i * 2.7)); return `${(hx + r * Math.cos(q)).toFixed(1)},${(hy + r * Math.sin(q)).toFixed(1)}`; }).join(' ');
    o += `<circle cx="${hx}" cy="${hy}" r="${Math.max(hr, 30).toFixed(1)}" fill="#120c08"/>`;   // el agujero ya lo pinta la cabeza; aquí solo el fondo oscuro donde se hunde la varilla
    if (sH > 0) { const e = at(sH), m = at(Math.max(0, sH - 3 * lw));
      o += `<path d="M${a[0].toFixed(1)},${(a[1] + lw * .9).toFixed(1)} L${e[0].toFixed(1)},${(e[1] + lw * .35).toFixed(1)}" stroke="#000" stroke-width="${(lw * .8).toFixed(1)}" opacity=".18" stroke-linecap="round"/>`;   // sombra sobre la cara
      o += stickLine(a, m, lw, col) + `<path d="M${m[0].toFixed(1)},${m[1].toFixed(1)} L${e[0].toFixed(1)},${e[1].toFixed(1)}" stroke="${col}" stroke-width="${(lw * .8).toFixed(1)}" stroke-linecap="butt"/>`; }
    if (s2 < len) o += stickLine(at(Math.max(s2, 0)), b, lw, col);                       // reaparece por detrás de la nuca
    o += `<path data-rod="varilla" d="M${a[0].toFixed(1)},${a[1].toFixed(1)} L${b[0].toFixed(1)},${b[1].toFixed(1)}" stroke="none" fill="none"/>`;   // marca para el comprobador (no se ve)
    hd.svg = hd.svg + o; return { A: Wc(a), B: Wc(b) }; }
  // enfado: piel morada (mezcla) + venita en cruz que late + vapor por los lados de la cabeza
  const SK0 = ['#fdf4d8', '#f5e4bc', '#ecd0b0', '#d8b49c'], SK1 = ['#b884e6', '#a26cd6', '#8c54c2', '#6c3aa0'];
  const hx2 = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)], mixC = (a, b, k) => '#' + hx2(a).map((v, i) => Math.round(v + (hx2(b)[i] - v) * k).toString(16).padStart(2, '0')).join('');
  const rageSkin = k => k <= .01 ? undefined : SK0.map((c, i) => mixC(c, SK1[i], cl(k)));
  function rageFX(cam, ch, t, k) { if (k <= .02) return ''; const [cx, cy, S] = pt(cam, ch, 595, 560), R = 330 * S; let o = '';
    const vb = 1 + .18 * Math.abs(Math.sin(t * 9)), vx = cx + R * .62, vy = cy - R * .72, v = 70 * S * vb * k, sw = Math.max(3, 22 * S);
    for (const [a, b] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) o += `<path d="M${vx + a * v * .25},${vy + b * v} Q${vx + a * v * .25},${vy + b * v * .25} ${vx + a * v},${vy + b * v * .25}" stroke="#e0283c" stroke-width="${sw.toFixed(1)}" fill="none" stroke-linecap="round"/>`;
    // vapor realista: partículas que salen a presión por los lados (bajo el ala del casco), frenan, suben por calor y se abren; turbulencia + desenfoque
    const fid = 'stm' + Math.round(t * 30), bx0 = cx - R * 3.2, by0 = cy - R * 3.4; let ps = '';
    for (let side = 1; side <= 1; side += 2) for (let i = 0; i < 40; i++) {
      const life = 1.3, born = Math.floor(t / .033) * .033 - i * .033, age = t - born; if (age < 0 || age > life) continue; const u = age / life;
      const sd = Math.sin(i * 12.9898 + side * 78.233) * 43758.5453, rnd = sd - Math.floor(sd), puff = .55 + .45 * Math.abs(Math.sin(born * 7.3));
      const ang = (18 + 30 * rnd) * Math.PI / 180, v0 = R * (2.6 + 1.2 * rnd) * puff, dist = v0 * (1 - Math.exp(-age * 3.2)) / 3.2 * 3.2;
      const x = cx + side * (R * .98 + Math.cos(ang) * dist * .35 + 22 * S * Math.sin(age * 5 + i)), y = cy - R * .08 - Math.sin(ang) * dist * .55 - R * 1.3 * age * age;
      const r = (22 + 170 * Math.pow(u, .7)) * S * (.8 + .4 * rnd), op = k * .95 * Math.pow(1 - u, 1.2) * (u < .08 ? u / .08 : 1);
      ps += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="url(#${fid}g)" opacity="${op.toFixed(3)}"/>`; }
    o += `<defs><radialGradient id="${fid}g"><stop offset="0" stop-color="#ffffff" stop-opacity="1"/><stop offset=".6" stop-color="#f2f3f8" stop-opacity=".85"/><stop offset="1" stop-color="#dfe3ec" stop-opacity="0"/></radialGradient>
      <filter id="${fid}" filterUnits="userSpaceOnUse" x="${bx0.toFixed(0)}" y="${by0.toFixed(0)}" width="${(R * 6.4).toFixed(0)}" height="${(R * 4.2).toFixed(0)}"><feTurbulence type="fractalNoise" baseFrequency="${(.012 / Math.max(.4, S * 3)).toFixed(4)}" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="${(90 * S * 3).toFixed(0)}" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="${Math.max(1.5, 9 * S * 3).toFixed(1)}"/></filter></defs>
      <g filter="url(#${fid})">${ps}</g>`;
    return o; }
  // pincel pequeño en la mano: punta (x,y) en la cara, mango hasta un poco más allá de la mano
  const brushSVG = (x, y, hx, hy, S, op = 1) => { const dx = hx - x, dy = hy - y, ex = x + dx * 1.35, ey = y + dy * 1.35, bx = x + dx * .22, by = y + dy * .22, w = Math.max(3, 16 * S);
    return `<g stroke-linecap="round" opacity="${op.toFixed(2)}"><path d="M${bx},${by} L${ex},${ey}" stroke="#1a1210" stroke-width="${(w * 1.6 + 2).toFixed(1)}"/><path d="M${bx},${by} L${ex},${ey}" stroke="#c0402a" stroke-width="${w.toFixed(1)}"/><path d="M${x},${y} L${bx},${by}" stroke="#2a1c18" stroke-width="${(w * 2).toFixed(1)}"/><path d="M${bx},${by} L${x + dx * .3},${y + dy * .3}" stroke="#c8c8c0" stroke-width="${(w * 1.7).toFixed(1)}"/></g>`; };
  const V2a = (p, q) => [p[0] + q[0], p[1] + q[1]];
  const stickLine = (a, b, w, col = '#7a5030') => `<path d="M${a[0].toFixed(1)},${a[1].toFixed(1)} L${b[0].toFixed(1)},${b[1].toFixed(1)}" stroke="#1a1210" stroke-width="${(w * 1.45 + 3).toFixed(1)}" stroke-linecap="round"/><path d="M${a[0].toFixed(1)},${a[1].toFixed(1)} L${b[0].toFixed(1)},${b[1].toFixed(1)}" stroke="${col}" stroke-width="${w.toFixed(1)}" stroke-linecap="round"/>`;
  function gun(cam, c, at, ang, ps, kick = 0) { const [hx, hy, S] = pt(cam, c, at[0], at[1]), fl = Math.abs(ang) > 90;
    return `<g transform="translate(${hx},${hy}) rotate(${fl ? ang - 180 : ang}) scale(${(fl ? -1 : 1) * S * ps},${S * ps}) translate(${-150 - kick},0)">${ACT.PROP.rifle(1)}</g>`; }
  // fusil apoyado en el hombro: el ancla es la CULATA (x −420 del dibujo del fusil); gatillo en x 0, guardamanos x 260, boca x 620
  function gunB(cam, c, at, ang, ps, kick = 0) { const [hx, hy, S] = pt(cam, c, at[0], at[1]); return `<g transform="translate(${hx.toFixed(1)},${hy.toFixed(1)}) rotate(${ang.toFixed(1)}) scale(${(S * ps).toFixed(4)}) translate(${420 - kick},0)">${ACT.PROP.rifle(1)}</g>`; }
  function gunBPt(cam, c, at, ang, ps, gx, gy, kick = 0) { const [hx, hy, S] = pt(cam, c, at[0], at[1]), a = ang * Math.PI / 180, X = (gx + 420 - kick) * S * ps, Y = gy * S * ps; return [hx + X * Math.cos(a) - Y * Math.sin(a), hy + X * Math.sin(a) + Y * Math.cos(a)]; }
  // punto del fusil (coordenadas del propio fusil, origen en el ancla) → pantalla
  function gunPt(cam, c, at, ang, ps, gx, gy, kick = 0) { const [hx, hy, S] = pt(cam, c, at[0], at[1]), fl = Math.abs(ang) > 90, a = (fl ? ang - 180 : ang) * Math.PI / 180, sx = (fl ? -1 : 1) * S * ps, sy = S * ps, X = (gx - kick) * sx, Y = gy * sy;
    return [hx + X * Math.cos(a) - Y * Math.sin(a), hy + X * Math.sin(a) + Y * Math.cos(a)]; }
  // mira telescópica con iris (r 470 = mira; más grande = abriéndose). Centrada en el CENTRO de la pantalla, que es justo donde mira la cámara.
  const SCOPE = (r = 470) => r > 1500 ? '' : `<defs><mask id="sm"><rect width="1080" height="1920" fill="white"/><circle cx="540" cy="960" r="${r}" fill="black"/></mask></defs>
    <rect width="1080" height="1920" fill="#0a0806" mask="url(#sm)"/><circle cx="540" cy="960" r="${r}" fill="none" stroke="#1a1210" stroke-width="30"/>
    <circle cx="540" cy="960" r="${r - 30}" fill="none" stroke="#000" stroke-width="40" opacity=".35"/>
    <path d="M${540 - r * .9},960 H460 M620,960 H${540 + r * .9} M540,${960 - r * .9} V880 M540,1040 V${960 + r * .9}" stroke="#111" stroke-width="7"/><circle cx="540" cy="960" r="6" fill="#c0281c"/>`;
  // ---------- puntos fijos del mundo ----------
  const CRATE = [-1.6, .5, .3], TA = [-1.32, FY, -0.1], TREE_SCOPE = [6.3, 2.95, -46.0], SNIP = [6.55, 2.09, -46.0], SCOPEP = [6.45, 3.35, -45.7];
  const HC_CRATE = [CRATE[0], CRATE[1] + (1430 - 775) / HU, CRATE[2]];          // centro de la cabeza puesta en la caja (con su palito de 300)
  const HSPOT = [-0.65, 0, -0.85];                                              // sitio por donde asoma la cabeza por encima del parapeto
  const sniperBase = (t, o = {}) => P({ who: 'fra', id: 'fr', foot: SNIP, face: 'k_chulo', look: [-22, 4], head: [-6, 0, 4 + 3 * N(t, 9)], legIK: CROUCH, blink: blink(t, 5), pose: { L: { d: [-420, -180], hand: 'fist' }, R: { d: [-120, -150], hand: 'fist' } } }, o);
  // dos cajas apiladas que llegan EXACTAMENTE a la altura «top» (usuario: el soldado flotaba encima de una caja de 45 cm)
  const crateSVG = (x, y, w, h) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#8a6438" stroke="#1a1210" stroke-width="40"/><path d="M${x},${y + h / 3} H${x + w} M${x},${y + 2 * h / 3} H${x + w}" stroke="#5a3e20" stroke-width="30"/><path d="M${x + 60},${y + 60} L${x + w - 60},${y + h - 60} M${x + w - 60},${y + 60} L${x + 60},${y + h - 60}" stroke="#6a4a28" stroke-width="40"/>`;
  const stack = (id, foot, top) => { const hu = (top - foot[1]) / .45 * 1000, n = Math.max(1, Math.round(hu / 950)), h = hu / n; let g = '';
    for (let k = 0; k < n; k++) { const ins = k % 2 ? 0 : 50 * (n - 1 - k > 0 ? 1 : 0); g += crateSVG(ins + (k % 2) * 20, k * h, 1000 - 2 * ins, h); }
    return { id, foot, H: .45 * 1.7, pivot: [500, hu], svg: `<g>${g}</g>` }; };
  const box = (id, foot, w = 1) => ({ id, foot, H: .45 * 1.7, pivot: [500, 1000], svg: `<g><rect x="0" y="0" width="1000" height="1000" fill="#8a6438" stroke="#1a1210" stroke-width="40"/><path d="M0,330 H1000 M0,660 H1000" stroke="#5a3e20" stroke-width="30"/><path d="M60,60 L940,940 M940,60 L60,940" stroke="#6a4a28" stroke-width="40"/><text x="500" y="560" font-family="serif" font-size="150" text-anchor="middle" fill="#2a1a10" opacity=".6">.303</text></g>` });

  let T_ = {};   // tiempos clave (se calculan en build con las palabras)
  // cabeza que levanta despacito por el parapeto (11) y donde le da la bala (12)
  const liftR = t => E.inOut(u01(t, T_.tl - .1, T_.humo + .4));
  const headC = t => [HSPOT[0], 2.35 + .8 * liftR(t), HSPOT[2]];

  // ================= LA CÁMARA (continua, sin cortes) =================
  const CM = [];
  function mv(t1, pos, look, fov, ease = 'inOut') { const e = CM[CM.length - 1].end, m = { t0: CM[CM.length - 1].t1, t1, pos: [e.p, ...pos], look: [e.l, ...look], fov: [e.fov, ...fov], ease }; m.end = { p: pos[pos.length - 1], l: look[look.length - 1], fov: fov[fov.length - 1] }; CM.push(m); }
  function cu(t1, f) { const t0 = CM[CM.length - 1].t1, m = { t0, t1, f }; m.end = f(t1); CM.push(m); }
  // vuelo con giro solo en horizontal (guiñada): la cámara nunca acaba mirando al suelo en los regresos largos
  function fly(t1, pos, lookEnd, fov) { const e = CM[CM.length - 1].end, t0 = CM[CM.length - 1].t1, P = [e.p, ...pos], pe = pos[pos.length - 1], F = [e.fov, ...fov];
    const ang = (a, b) => { const d = V.sub(b, a), h = Math.hypot(d[0], d[2]); return [Math.atan2(d[0], d[2]), Math.atan2(d[1], h), V.len(d)]; };
    const [y0, q0, r0] = ang(e.p, e.l), [y1, q1, r1] = ang(pe, lookEnd); let dy = y1 - y0; while (dy > Math.PI) dy -= 2 * Math.PI; while (dy < -Math.PI) dy += 2 * Math.PI;
    cu(t1, t => { const u = E.inOut(u01(t, t0, t1)), p = M.cr(P, u), yaw = y0 + dy * E.inOut(u), pit = lerp(q0, q1, u) - .06 * Math.sin(u * Math.PI), r = lerp(Math.min(r0, 12), r1, u);
      return { p, l: V.add(p, [Math.sin(yaw) * Math.cos(pit) * r, Math.sin(pit) * r, Math.cos(yaw) * Math.cos(pit) * r]), fov: fovAt(F, u) }; }); }
  const fovAt = (F, u) => { const n = F.length - 1, x = cl(u) * n, i = Math.min(n - 1, Math.floor(x)); return lerp(F[i], F[i + 1], x - i); };
  // fov que mantiene el tamaño de la cabeza en pantalla a la distancia d (efecto vértigo): medio alto visible Hh metros
  const fovH = (Hh, d) => 2 * Math.atan(Hh / d) * 180 / Math.PI;
  function buildCam() { CM.length = 0;
    CM.push({ t0: -1, t1: 0, end: { p: [3.2, 1.3, .5], l: [-1.8, .95, .3], fov: 40 } });
    const L = T_;
    // 1 · pinta (plano abierto, cuerpo entero) → la cámara sube, sale de la trinchera y VUELA por encima del campo hasta el francotirador
    mv(2.75, [[2.9, 1.28, .5]], [[-1.82, .95, .3]], [39], 'lin');
    mv(4.75, [[2.75, 2.7, .3], [2.6, 5.0, -0.4], [3.4, 9.5, -12], [6.8, 6.0, -31], [8.7, 3.5, -39.0]], [[-1.2, 2.0, -2], [-0.6, 2.8, -6], [5.5, 2.5, -46], [5.6, 2.6, -46], [5.8, 3.0, -46]], [40, 42, 50, 44, 36]);
    mv(5.2, [[8.5, 3.45, -39.4]], [[5.8, 3.0, -46]], [35], 'lin');
    // … y vuelve volando a la trinchera justo cuando llega el sargento
    fly(6.75, [[8.0, 8.5, -26], [4.6, 6.8, -5], [3.6, 3.4, .35], [3.0, 1.45, .6]], [-1.9, 1.05, -0.15], [40, 48, 44, 42]);
    // 2 · bronca: entra al plano medio de los dos, se mete en la cara del sargento al gritar y rodea hacia el titiritero
    mv(7.5, [[1.5, 1.5, .55]], [[-2.1, 1.45, -0.3]], [42]);
    mv(9.2, [[0.9, 1.64, -0.4]], [[-2.0, 1.62, -0.62]], [38]);
    mv(10.75, [[-5.6, 1.55, 0.6], [-5.4, 1.5, 0.62]], [[-2.0, 1.4, -0.42], [-1.95, 1.4, -0.4]], [44, 43]);
    // 3 · «ni levanta la vista»: contrapicado bajo; «pues le vamos a dar una»: se acerca hasta su cara
    mv(12.4, [[-5.0, 1.0, 0.62]], [[-1.95, 1.5, -0.4]], [46]);
    mv(15.2, [[-4.2, 1.45, 0.75], [-3.9, 1.5, 0.75]], [[-1.45, 1.5, -0.3], [-1.45, 1.55, -0.3]], [45, 44]);
    mv(15.334, [[-3.85, 1.5, 0.75]], [[-1.45, 1.55, -0.3]], [44], 'lin');
    mv(15.335, [[1.3, 1.5, 0.6]], [[-1.55, 1.15, 0.1]], [44], 'lin');   // corte seco al plano de la caja (sin atravesar paredes)
    // 4 · la cabeza en la caja: plano medio, gorra desde arriba, ojeras de cerca, cigarro al otro lado
    mv(16.5, [[1.1, 1.55, 0.6]], [[-1.55, 1.3, 0.1]], [48]);
    mv(17.6, [[0.9, 1.55, 0.55]], [[-1.5, 1.35, 0.05]], [48]);
    mv(18.9, [[0.45, 1.5, 0.6]], [[-1.5, 1.4, 0.1]], [54]);
    mv(20.4, [[0.45, 1.5, 0.45], [0.6, 1.5, 0.3]], [[-1.5, 1.4, 0.1], [-1.5, 1.4, 0.0]], [54, 52]);
    // 5 · el palo: contrapicado que sube con la cabeza; la varilla: a su pecho y la cara
    mv(21.3, [[1.3, 0.9, 0.5]], [[-1.5, 1.35, 0.05]], [48]);
    mv(22.6, [[1.5, 1.0, 0.5]], [[-1.5, 1.85, 0.0]], [54]);
    mv(24.85, [[0.5, 1.5, 0.55], [0.8, 1.55, 0.6]], [[-2.0, 1.3, 0.0], [-1.9, 1.4, -0.05]], [48, 48]);
    // 6 · «Desde ese día»: grúa hacia el cielo (la noche pasa a día) y baja a la trinchera de día
    // (sin cielo vacío) la luz del amanecer les llega a ellos; destello y corte seco a la trinchera de día
    mv(25.69, [[1.05, 1.6, 0.62]], [[-1.9, 1.45, -0.05]], [47], 'lin');
    mv(25.695, [[6.4, 1.62, .45]], [[-0.4, 1.45, 0]], [44], 'lin');
    mv(26.7, [[5.8, 1.62, .45]], [[-0.4, 1.6, 0.25]], [47]);
    mv(28.2, [[5.0, 1.65, .6]], [[-0.45, 1.7, 0.2]], [49]);
    mv(30.3, [[5.7, 1.85, .4]], [[-0.6, 1.85, 0.0]], [50]);
    // 7 · «Mientras, al otro lado…»: sube y cruza volando todo el campo de batalla, baja hasta el francotirador
    mv(33.4, [[4.6, 4.4, 0.0], [3.4, 15, -11], [6.0, 9.5, -29], [9.4, 3.6, -38.8]], [[-0.5, 2.5, -6], [5.0, 1.0, -40], [5.8, 2.6, -46], [6.2, 3.0, -46]], [40, 55, 46, 40]);
    // le rodea por detrás del hombro… y se mete en la mira
    mv(34.749, [[9.4, 3.75, -43.4], [9.0, 3.65, -46.9]], [[6.5, 3.35, -46], [6.5, 3.35, -46]], [42, 40]);
    mv(34.75, [SCOPEP], [[.6, 2.9, -1.3]], [3.2], 'lin');   // corte seco a la mira
    // «mirar el borde de la trinchera»: barrido corto por la mira (1,4 s)
    mv(36.549, [SCOPEP], [[-1.0, 2.9, -1.2]], [3.2], 'inOut');
    // «…y esperar»: corte a su cara, aburrido, apoyado en el fusil
    mv(36.55, [[8.7, 3.6, -44.5]], [[6.5, 3.3, -46]], [40], 'lin');
    mv(37.9, [[8.6, 3.6, -44.6]], [[6.5, 3.4, -46]], [39]);
    mv(37.9005, [[4.0, 1.4, .5]], [[-0.45, 1.75, -0.4]], [44], 'lin');   // corte seco a la trinchera (sin vuelo vacío)
    // 8 · desde la mira, la cámara viaja por la línea de tiro hasta la trinchera (el titiritero enciende el cigarro)
    mv(38.95, [[3.6, 1.25, .45]], [[-0.45, 1.75, -0.4]], [44]);
    mv(40.95, [[3.3, 1.3, .45]], [[-0.4, 2.05, -0.3]], [46]);
    // 9 · la cámara se aleja hacia atrás por la misma línea SIN DEJAR DE MIRAR LA CABEZA (vértigo) y acaba en la mira: la cruz justo en la cabeza
    { const p0 = CM[CM.length - 1].end.p, H0 = 1.94, H1 = 45.4 * Math.tan(1.6 * Math.PI / 180), WP = [p0, [3.2, 2.3, .15], [3.2, 3.4, -0.4], [5.3, 3.6, -16], [6.2, 3.45, -36], SCOPEP];
      cu(42.3, t => { const u = E.inOut(u01(t, 40.95, 42.3)), p = M.cr(WP, u), c = headC(t), d = V.len(V.sub(c, p)); return { p, l: c, fov: fovH(lerp(H0, H1, Math.pow(u, .7)), d) }; }); }
    cu(L.hit, t => { const c = headC(t); if (t < L.pam + .06) return { p: SCOPEP, l: c, fov: fovH(1.268, V.len(V.sub(c, SCOPEP))) };
      // la BALA: la cámara la sigue desde la mira hasta la cabeza
      const u = E.in(u01(t, L.pam + .06, L.hit)), dir = V.norm(V.sub(c, SCOPEP)), end = V.sub(c, V.mul(dir, 1.3)), p = V.lerp(SCOPEP, end, u), d = V.len(V.sub(c, p));
      return { p, l: c, fov: fovH(lerp(1.268, .55, u), d) }; });
    // 10 · ¡le da! la cámara pasa por encima del parapeto y cae dentro de la trinchera: la cabeza sale volando, él grita
    mv(L.hit + .75, [[2.6, 3.4, -1.1], [3.8, 1.5, .4]], [[-0.7, 2.6, -0.4], [-0.7, 2.0, 0.2]], [44, 52], 'out');
    mv(46.05, [[3.4, 1.45, .4]], [[-0.6, 1.75, -0.05]], [46]);
    // 11 · vuela otra vez al francotirador: sonríe y recarga
    mv(47.25, [[3.3, 2.4, .2], [3.6, 4.0, -0.3], [6.2, 9.0, -18], [9.0, 4.8, -35], [8.4, 3.3, -40.6]], [[-0.6, 1.9, -1.5], [-0.4, 2.4, -5], [5.8, 2.4, -46], [6.2, 2.8, -46], [6.4, 3.15, -46]], [43, 43, 50, 40, 34]);
    mv(48.68, [[7.95, 3.22, -41.4]], [[6.4, 3.1, -46]], [31], 'lin');
    // 12 · vuelve a la trinchera: la cabeza en las manos, los dos agujeros
    mv(48.6805, [[3.15, 1.4, .55]], [[-0.9, 1.25, .1]], [41], 'lin');   // corte seco de vuelta a la trinchera (sin campo vacío)
    mv(49.3, [[3.0, 1.35, .55]], [[-0.9, 1.2, .1]], [40]);
    mv(52.55, [[2.6, 1.3, .5]], [[-0.9, 1.25, 0.1]], [38]);
    // 13 · «Verás»: grúa hasta una vista alta del campo: la línea recta de la bala
    // «una bala va recta, como un hilo tenso»: desde el parapeto, con teleobjetivo, la línea va del sitio de la cabeza al árbol
    mv(55.0, [[2.25, 1.32, .45]], [[-0.9, 1.3, 0.1]], [36]);
    mv(55.0005, [[3.7, 2.5, -0.15]], [[-0.75, 2.55, -0.35]], [46], 'lin');   // corte seco al plano de lado
    // 14 · baja otra vez a la trinchera: mete la varilla, pone el ojo detrás
    // de lado: ojo → cabeza → varilla (se ve la línea entera)
    mv(56.1, [[3.4, 2.55, -0.2]], [[-0.75, 2.6, -0.35]], [46]);
    mv(57.7, [[3.0, 2.7, -0.3]], [[-0.75, 2.75, -0.35]], [44]);
    // «pone el ojo detrás… y la varilla apunta»: por encima de su hombro, mirando por la varilla
    // corte a la vista por encima de la varilla: la cabeza abajo con la varilla saliendo, al fondo el árbol
    mv(58.14, [[2.9, 2.72, -0.3]], [[-0.75, 2.78, -0.35]], [44]);
    { const P1 = V.add(V.add(L.eye, V.mul(L.rodDir, -0.6)), [0, .38, 0]);
      mv(58.1405, [P1], [TREE_SCOPE], [40], 'lin'); mv(60.6, [V.add(P1, V.mul(L.rodDir, 0.25))], [TREE_SCOPE], [36]);
      mv(61.2, [V.add(P1, V.mul(L.rodDir, 0.4))], [TREE_SCOPE], [34]); }
    mv(63.75, [V.add(L.eye, V.add(V.mul(L.rodDir, 1.1), [0, .62, 0])), V.add(L.eye, V.add(V.mul(L.rodDir, 2.2), [0, .08, 0]))], [TREE_SCOPE, TREE_SCOPE], [3.6], 'inOut');
    mv(64.3, [V.add(L.eye, V.add(V.mul(L.rodDir, 2.2), [0, .08, 0]))], [TREE_SCOPE], [3.4], 'lin');
    // 16 · vuelve hacia atrás: el sargento pide el fusil, apunta y dispara
    // corte seco de vuelta al grupo (sin vuelo vacío): el sargento pide el fusil, se sube a la caja y apunta
    mv(64.7, [V.add(L.eye, V.add(V.mul(L.rodDir, 2.2), [0, .08, 0]))], [TREE_SCOPE], [3.4], 'lin');
    mv(64.7005, [[3.8, 2.15, .6]], [[-0.5, 2.2, -0.2]], [52], 'lin');
    mv(L.fire, [[3.5, 2.3, .7]], [[-0.1, 2.45, -0.3]], [50]);
    // 17 · la bala del sargento: la cámara la sigue por encima del campo hasta el árbol… y el francotirador cae
    cu(L.shit, t => { const u = E.inOut(u01(t, L.fire, L.shit)), A = [3.4, 2.3, .55], B = [7.5, 3.1, -42.6], p = M.cr([A, [2.6, 3.4, -0.1], [1.4, 3.7, -2.2], [4.0, 4.0, -22], B], u), l = V.lerp([-0.1, 2.45, -0.5], [6.5, 2.7, -46], E.inOut(u01(u, .0, .35)));
      return { p, l, fov: lerp(40, 44, Math.sin(u * Math.PI)) }; });
    mv(G.TOTAL, [[8.6, 3.2, -41.2]], [[6.4, 2.5, -46]], [42], 'out');
  }
  function camBase(t) { let m = CM[1]; for (const x of CM) if (x.t0 >= 0 && t >= x.t0) m = x; let c;
    if (m.f) c = m.f(Math.min(t, m.t1)); else { const u = (E[m.ease])(u01(t, m.t0, m.t1)); c = { p: M.cr(m.pos, u), l: M.cr(m.look, u), fov: fovAt(m.fov, u) }; }
    return c; }
  // suavizado temporal (±0,16 s): ningún giro brusco entre fotogramas que parezca un corte
  const CUTS = [15.345, 25.692, 34.7495, 36.5495, 37.9002, 48.6802, 55.0002, 58.1402, 64.7002];
  const SMW = [[-.16, 1], [-.08, 2], [0, 3], [.08, 2], [.16, 1]];
  function camSmooth(t) { const c0 = camBase(t), dist = V.len(V.sub(c0.l, c0.p)); let P0 = [0, 0, 0], D0 = [0, 0, 0], F = 0, W = 0;
    const bump = (c, w) => Math.max(0, 1 - Math.abs(t - c) / w), ks0 = 1 + 1.2 * bump(65.02, .45) + 1 * bump(41.58, .35), exact = (t > 40.9 && t < T_.hit + .2) || (t > T_.fire - .6 && t < T_.shit + .15), ks = exact ? 0 : ks0;
    const side = x => CUTS.some(c => (t < c) !== (x < c)) ? t : x;   // cortes secos: no se suaviza a través del corte
    for (const [o, w] of SMW) { const cp = camBase(Math.max(0, side(t + o * (exact ? 0 : 1)))), c = camBase(Math.max(0, side(t + o * ks))), d = V.sub(c.l, c.p), dl = V.len(d) || 1; P0 = V.add(P0, V.mul(cp.p, w)); D0 = V.add(D0, V.mul(d, w / dl)); F += cp.fov * w; W += w; }
    const p = V.mul(P0, 1 / W), dn = V.mul(D0, 1 / (V.len(D0) || 1)); return { p, l: V.add(p, V.mul(dn, dist)), fov: F / W }; }
  // corte seco 9,36→9,90 (escena): el recorrido es el mismo, pero se salta el tramo en que la cámara atravesaba al sargento y al titiritero
  const camT = t => t >= 9.36 && t < 10.75 ? 9.90 + (t - 9.36) * (10.75 - 9.90) / (10.75 - 9.36) : t;
  function camAt(t) { let c = camSmooth(camT(t));
    c = { p: c.p.slice(), l: c.l.slice(), fov: c.fov };
    // pulso de mano (no en la mira ni en la bala)
    if (c.fov > 8) { const d = V.len(V.sub(c.l, c.p)), a = .004 * d; c.l = [c.l[0] + N(t * .5, 11) * a, c.l[1] + N(t * .4, 12) * a, c.l[2] + N(t * .45, 13) * a]; }
    // sacudidas: disparo del francotirador (en la mira), impacto en la cabeza, disparo del sargento
    for (const [t0, a, d] of [[T_.pam, .5, 6], [T_.hit, .08, 4], [T_.fire, .06, 5]]) if (t >= t0 && t < t0 + 1.2) { const k = a * Math.exp(-(t - t0) * d) * (c.fov < 6 ? .04 : 1); c.l = [c.l[0] + k * Math.sin((t - t0) * 53), c.l[1] + k * Math.sin((t - t0) * 61) * .7, c.l[2] + k * Math.cos((t - t0) * 47)]; }
    // ambiente: noche → (grúa al cielo) → día → (vuelo) → atardecer
    const md = t < 25.15 ? 'noche' : t < 26.1 ? ['noche', 'dia', E.inOut(u01(t, 25.15, 26.1))] : t < 30.6 ? 'dia' : t < 32.6 ? ['dia', 'tarde', E.inOut(u01(t, 30.6, 32.6))] : 'tarde';
    c.mood = md; c.ink = .0024 * Math.max(.05, Math.min(1, c.fov / 40));
    if (c.fov < 14) c.hide = ['amapolas', 'tallos', 'matas', 'alambradas'];
    // por la línea de la varilla: fuera el parapeto que tapa
    
    return c; }
  // iris de la mira: 0 = no hay mira
  function scopeR(t) { const L = T_; if (t >= 34.75 && t < 36.55) { const a = E.out(u01(t, 34.75, 35.0)), b = E.inOut(u01(t, 36.3, 36.55)); return lerp(1000, 470, a) + (2000 - 470) * b; }
    if (t >= 41.95 && t < L.pam + .12) return lerp(1700, 470, E.out(u01(t, 41.95, 42.28))) + 1500 * u01(t, L.pam + .02, L.pam + .12); return 0; }

  // ================= EL FRANCOTIRADOR (vive siempre en su árbol) =================
  function SNIPER(t) { const L = T_, tr = tw(10, 'recarga'), dead = u01(t, L.shit, L.shit + .7);
    const face = dead > 0 ? 'k_sorpresa' : faceAt(t, [[0, 'k_chulo'], [tw(7, 'facil'), 'k_contento'], [35.3, 'k_chulo'], [36.5, 'k_deadpan'], [38.2, 'k_chulo'], [tw(10, 'sonrie') - .1, 'k_contento'], [tr - .1, 'k_chulo'], [62, 'k_chulo'], [L.fire - .4, 'k_miedo']]);
    const rl = t > tr && t < tr + .6 ? Math.sin(u01(t, tr, tr + .55) * Math.PI) : 0;
    const o = sniperBase(t, { face, pose: { L: { d: [-420, -180], hand: 'fist' }, R: { d: [-120 + 140 * rl, -150 + 40 * rl], hand: 'fist' } } });
    if (dead > 0) { const e = E.out(dead); Object.assign(o, { rot: 80 * e, foot: [SNIP[0] + .35 * e, SNIP[1], SNIP[2]], look: [0, -10], legIK: { hip: [0, 170 * (1 - e)], L: [-70, -40 * e], R: [70, -60 * e], kneeOut: .55 }, pose: { L: { d: [-300, -500 * e], hand: 'open' }, R: { d: [300, -500 * e], hand: 'open' } } }); }
    if (dead > .05) o.noHat = 1; o.rl = rl; return o; }
  function sniperFx(t, cam, c) { const L = T_, tr = tw(10, 'recarga'); if (!c) return ''; let o = '';
    if (t < L.shit) o += gun(cam, c, [540, 760], 180, 1.3, 40 * c.rl);
    else { const u = u01(t, L.shit, L.shit + 1.0), A = proj(cam, [SNIP[0] - .2, SNIP[1] + .9, SNIP[2] + .1]), B = proj(cam, [SNIP[0] - .9, SNIP[1] + .05, SNIP[2] + .5]), x = lerp(A[0], B[0], u), y = lerp(A[1], B[1], E.in(u)), sz = Math.hypot(...V.sub(proj(cam, SNIP), proj(cam, [SNIP[0], SNIP[1] + 1, SNIP[2]]))) / 1062;
      o += `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${(-20 + 200 * E.out(u)).toFixed(0)}) scale(${(sz * 1.3).toFixed(4)}) translate(-600,0)">${ACT.PROP.rifle(1)}</g>`;
      // el casco sale rodando
      const hu = u01(t, L.shit, L.shit + 1.2), H = proj(cam, [SNIP[0] + .2 - .9 * hu, SNIP[1] + 1.3 + .8 * Math.sin(hu * Math.PI) - 1.25 * hu * hu, SNIP[2] + .3 * hu]);
      if (hu < 1 || true) o += `<g transform="translate(${H[0].toFixed(1)},${H[1].toFixed(1)}) rotate(${(400 * hu).toFixed(0)}) scale(${(sz * .6).toFixed(4)}) translate(-595,-560)">${stahl('cz', PAL82.GRIS)}</g>`;
      const b = u01(t, L.shit, L.shit + .3); if (b < 1) { const Q = proj(cam, [SNIP[0], SNIP[1] + 1.35, SNIP[2] + .2]); o += burst(Q[0], Q[1], 320 * sz * (1 - .5 * b)); } }
    // la cabeza sin casco cuando ha caído
    if (t > tr + .12 && t < tr + .75) { const q = u01(t, tr + .12, tr + .75); if (q < 1) { const [x, y, S] = pt(cam, c, 600, 740), k = S * 4, cx = x + 260 * k * q, cy = y - 300 * k * q + 520 * k * q * q;
      o += `<g transform="translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(${(q * 720).toFixed(0)}) scale(${k.toFixed(3)})"><rect x="-22" y="-8" width="44" height="16" rx="4" fill="#e0b040" stroke="#1a1210" stroke-width="4"/><rect x="-22" y="-8" width="10" height="16" fill="#b08020"/></g>`; } }
    // brillo de la mira: de noche al principio y cuando la línea de la varilla llega al árbol
    const gl = t < 5.6 ? u01(t, 3.9, 4.3) : t > 63.4 && t < L.fire + .3 ? u01(t, 63.55, 63.85) : 0;
    if (gl > 0 && t < L.shit) { const q = pt(cam, c, 540 - 230, 715), d = V.len(V.sub(SNIP, camAt(t).p)); o += glint(q[0], q[1], Math.min(60, 10 + 800 / d) * (1 + .25 * Math.sin(t * 9)), gl * (.7 + .3 * Math.abs(Math.sin(t * 4)))); }
    return o; }
  // cabeza del sniper sin casco: el casco va dentro de stahl → al caer se dibuja con hat nulo (ver CAST82.fra en el render: usamos noHat)

  // ================= LOS MOMENTOS (qué hace cada uno) =================
  const SH = [
    // 0–5.8 · pinta la cara a la luz de la vela (cuerpo entero); luego coge la cabeza por el palito
    { n: 'pinta', at: () => 0,
      chars: (t, T) => { const r = E.inOut(u01(t, .25, 3.0)), st = Math.sin(t * 6.5);
        return [P({ who: 'tit', id: 't', foot: TA, face: faceAt(t, [[0, 'k_chulo'], [1.5, 'k_contento']]), lean: -4, head: [-4 + st * 1.5, 8, -8], look: [-18, 10], blink: blink(t, 1),
          pose: { L: { d: [260, -120], hand: 'fist', front: 1 }, R: { d: [-60, 300], hand: 'open' } } }),
          { svg: head({ id: 'h', face: 'k_chulo', stick: 300, cap: 0, bags: 0, reveal: r }), id: 'hh', foot: CRATE, pivot: [590, 1430], H: HEADH, rv: r }]; },
      fx: (t, T, cam, C) => { const ti = C[0], h = C[1], tp = paintFace('k_chulo', h.rv, 'x').tip, [x, y, S] = pt(cam, h, tp[0], tp[1] + 10);
        const Lb = 190 * S, ang = (25 + 14 * Math.sin(t * 7)) * Math.PI / 180, hx = x + Lb * Math.cos(ang), hy = y + Lb * Math.sin(ang);
        grab(cam, ti, 'L', hx, hy, 1); return brushSVG(x, y, hx, hy, S); } },
    // 5.84 · el sargento llega andando y le ARRANCA la cabeza de las manos; grita
    { n: 'sargento', at: () => LT(1).t0,
      chars: (t, T) => { const ta = tw(1, 'arranca'), w = u01(t, T.t0, ta - .1), x = lerp(-4.6, -2.3, E.out(w)), wk = w < 1 ? walkF(t * 9.5, 1 - w * .4) : null;
        const g = E.back(u01(t, ta - .05, ta + .3)), tk = talk(t, [[1, 'nos']]);
        const inn = E.inOut(u01(t, 7.45, 7.95)) - E.inOut(u01(t, 9.5, 10.1)), stp = (t > 7.45 && t < 7.95) || (t > 9.5 && t < 10.1);
        const sar = P({ who: 'sar', id: 's', foot: [x + .45 * inn, FY, -0.72 + .08 * inn], face: 'k_rabia', talk: tk, blink: blink(t, 2), look: [-12, 0] }, life(t, 2), wk || (stp ? walkF(t * 11, .55) : {}),
          { lean: (wk ? wk.lean : 0) - 5 * g + (tk > 0 ? 3 * Math.sin(t * 7) : 0), rot: wk ? wk.rot : 0, pose: { L: { d: [lerp(-60, -520, g), lerp(400, -480, g) + (tk > 0 ? 40 * Math.sin(t * 14) : 0)], hand: g > .5 ? 'fist' : 'open', front: g > .3 ? 1 : 0 }, R: { d: [-260 * g + (tk > 0 ? 60 * Math.sin(t * 5) : 0), lerp(470, -90, g)], hand: 'open' } } });
        const tit = P({ who: 'tit', id: 't', foot: TA, face: faceAt(t, [[0, 'k_contento'], [ta + .05, 'k_sorpresa'], [8.3, 'k_chulo']]), look: [g > .3 ? 14 : -4, g > .3 ? -6 : 14], blink: blink(t, 1) }, life(t, 1),
          { lean: g > .3 && t < 8.3 ? -6 : 0, pose: g < .3 ? { L: { d: [210, 120], hand: 'fist' }, R: { d: [-60, 300], hand: 'open' } } : arms([-120, 150], [120, 150]) });
        const ra = E.inOut(u01(t, ta + .1, ta + .6)); sar.skin = rageSkin(ra); sar.rage = ra; if (tk > 0) sar.head = [(sar.head ? sar.head[0] : 0) + 4 * Math.sin(t * 47) * ra, sar.head ? sar.head[1] : 0, sar.head ? sar.head[2] : 0];
        const L = [sar, tit]; L.held = g < .3 ? [tit, 'L', [0, 0]] : [sar, 'L', [0, 0]]; return L; },
      fx: (t, T, cam, C) => { const [ch, side, off] = C.held, sh = ch.who === 'sar' ? Math.sin(t * 22) * 6 * (talk(t, [[1, 'nos']]) > 0) : 0;
        return rageFX(cam, C[0], t, C[0].rage || 0) + held(cam, ch, side, head({ id: 'h', face: 'k_chulo', stick: 300, cap: 0, bags: 0 }), 590, 1260, HEADH / 1.6, -8 + sh, off); } },
    // 10.8 · ni levanta la vista: recupera la cabeza sin mirar y suelta la frase
    { n: 'vista', at: () => LT(2).t0,
      chars: (t, T) => { const tq = tw(2, 'quiere'), take = E.inOut(u01(t, tw(2, 'levanta'), tw(2, 'levanta') + .7)), up = E.out(u01(t, tq - .3, tq + .1)), tk = talk(t, [[2, 'quiere']]);
        const tit = P({ who: 'tit', id: 't', foot: TA, face: 'k_chulo', talk: tk, blink: up < .5 ? 0 : blink(t, 1), look: [lerp(0, 16, up), lerp(22, -4, up)] }, life(t, 1),
          { head: [0, lerp(16, 0, up), 0], pose: take < 1 ? { L: { d: [lerp(-120, 230, take), lerp(150, -380, Math.sin(take * Math.PI)) * (1 - take) + 120 * take], hand: take > .5 ? 'fist' : 'open' }, R: { d: [-60, 300], hand: 'open' } } : { L: { d: [lerp(210, 260, E.out(u01(t, tw(2, 'pues') - .2, tw(2, 'pues') + .3))), lerp(120, -330, E.out(u01(t, tw(2, 'pues') - .2, tw(2, 'pues') + .3)))], hand: 'fist' }, R: { d: tk > 0 ? [-120 + 40 * Math.sin(t * 6), -120] : [-170, -60], hand: 'open', front: 1 } } });
        const sar = P({ who: 'sar', id: 's', foot: [-2.3, FY, -0.72], face: faceAt(t, [[0, 'k_rabia'], [tw(2, 'levanta') + .5, 'k_sorpresa'], [tw(2, 'pues'), 'k_sorpresa']]), blink: blink(t, 2), look: [-14, 6] }, life(t, 2),
          { lean: t > tq ? -5 : 0, pose: { L: { d: [lerp(-520, -10, take), lerp(-480, 470, take)], hand: take < .5 ? 'fist' : 'open', front: take < .5 ? 1 : 0 }, R: { d: t > tq ? [-200, -150] : [-120, 300], hand: 'open' } } });
        const ra = 1 - E.inOut(u01(t, T.t0, T.t0 + .9)); sar.skin = rageSkin(ra); sar.rage = ra;
        const L = [sar, tit]; L.held = take < .5 ? [sar, 'L', [0, 0]] : [tit, 'L', [0, 0]]; return L; },
      fx: (t, T, cam, C) => { const [ch, side, off] = C.held; return rageFX(cam, C[0], t, C[0].rage || 0) + held(cam, ch, side, head({ id: 'h', face: 'k_chulo', stick: 300, cap: 0, bags: 0 }), 590, 1260, HEADH / 1.6, -8, off); } },
    // 15.36 · deja la cabeza en la caja; le pone la gorra, le pinta las ojeras y le mete el cigarro (cuerpo entero, con SU mano)
    { n: 'gorra', at: () => LT(3).t0,
      chars: (t, T) => { const tg = tw(3, 'gorra'), to = tw(3, 'ojeras'), tc = tw(3, 'cigarro'), cp = E.out(u01(t, tg - .2, tg + .3)), cg = E.out(u01(t, tc - .2, tc + .2));
        const tit = P({ who: 'tit', id: 't', foot: TA, face: faceAt(t, [[0, 'k_contento'], [17.4, 'k_chulo'], [19.3, 'k_contento']]), lean: -4, look: [-18, 10], blink: blink(t, 1) }, life(t, 1, .6),
          { pose: { L: { d: [210, 120], hand: 'fist' }, R: { d: [-60, 300], hand: 'open' } } });
        const sar = P({ who: 'sar', id: 's', foot: [-2.3, FY, -0.72], face: faceAt(t, [[0, 'k_sorpresa'], [17.3, 'k_rabia'], [19.3, 'k_sorpresa']]), blink: blink(t, 2), look: [-16, 6] }, life(t, 2),
          { pose: { L: { d: [-260, -120], hand: 'open' }, R: { d: [-40, 420], hand: 'open' } } });
        const put = u01(t, T.t0, T.t0 + .55);
        const hd = { svg: head({ id: 'h', face: 'k_chulo', stick: 300, cap: cp, bags: E.inOut(u01(t, to - .1, to + .35)), cig: t > tc - .2 ? 1 : 0, cigIn: cg }), id: 'hh', foot: CRATE, pivot: [590, 1430], H: HEADH, cp, cg };
        const L = [sar, tit, hd]; L.put = put; return L; },
      fx: (t, T, cam, C) => { const ti = C[1], h = C[2], tg = tw(3, 'gorra'), to = tw(3, 'ojeras'), tc = tw(3, 'cigarro');
        // al principio todavía la tiene en la mano: la baja hasta la caja (la mano acaba justo donde se queda la cabeza)
        if (C.put < 1) { const [bx, by] = pt(cam, h, 590, 1260), k = E.inOut(C.put); const h0 = hand(ti, 'L'), [sx, sy] = pt(cam, ti, h0[0], h0[1]);
          grab(cam, ti, 'L', lerp(sx, bx, k), lerp(sy, by, k), k); C.splice(2, 1); return held(cam, ti, 'L', head({ id: 'h', face: 'k_chulo', stick: 300, cap: 0, bags: 0 }), 590, 1260, HEADH / 1.6, -8 * (1 - k)); }
        const eCap = env(t, tg - .75, tg - .3, tg + .35, tg + .7), eBr = env(t, to - .7, to - .25, to + .35, to + .7), eCg = env(t, tc - .7, tc - .25, tc + .3, tc + .7);
        let o = '';
        if (eCap > 0) { const [x, y] = pt(cam, h, 580, 420 - (1 - h.cp) * 500); grab(cam, ti, 'L', x + 10, y + 5, eCap);
          if (h.cp <= 0) { const [gx, gy, S] = pt(cam, h, 590, 470); o += ''; } }
        else if (eBr > 0) { const [x, y, S] = pt(cam, h, 710 - 130 * Math.sin(t * 9), 850), Lb = 190 * S, ang = 25 * Math.PI / 180, hx = x + Lb * Math.cos(ang), hy = y + Lb * Math.sin(ang); grab(cam, ti, 'L', hx, hy, eBr);
          o = brushSVG(x, y, hx, hy, S, cl(eBr * 3)); }
        else if (eCg > 0) { const [x, y] = pt(cam, h, 640 + (1 - h.cg) * 420 + 200, 985); grab(cam, ti, 'L', x, y, eCg); }
        // la gorra viene en su mano desde arriba (se la quita a un compañero)
        return o; } },
    // 21.1 · le clava un palo por debajo y la sube; luego coge una varilla recta y se la guarda en el bolsillo
    { n: 'palo', at: () => LT(4).t0,
      chars: (t, T) => { const tp = tw(4, 'palo'), lift = E.inOut(u01(t, T.t0, T.t0 + .4)), jab = E.back(u01(t, tp - .12, tp + .12)), up = E.inOut(u01(t, tp + .15, tp + .8));
        const c0 = HC_CRATE, c = [c0[0], c0[1] + .18 * lift + .06 * Math.sin(jab * Math.PI) + .55 * up, c0[2] + .24 * up];
        const Ls = t < tp ? 300 : 300 + 1000 * cl(jab * 1.2);
        const tit = P({ who: 'tit', id: 't', foot: TA, face: faceAt(t, [[0, 'k_chulo'], [tp - .25, 'k_esfuerzo'], [tp + .7, 'k_chulo'], [tw(4, 'varilla') - .1, 'k_contento']]), blink: blink(t, 1), look: [-14, t < tp + .8 ? -14 : 4], lean: -6 * up }, life(t, 1, .6),
          { pose: { L: { d: [-170, -60], hand: 'fist' }, R: { d: [-60, 300], hand: 'fist' } } });
        const hd = headObj(head({ id: 'h', face: 'k_chulo', stick: Ls, cap: 1, bags: 1, cig: 1 }), c, Ls);
        const sar = P({ who: 'sar', id: 's', foot: [-2.3, FY, -0.72], face: faceAt(t, [[0, 'k_sorpresa'], [tp + .6, 'k_rabia'], [tw(4, 'recta'), 'k_sorpresa']]), blink: blink(t, 2), look: [-16, t > tp ? -6 : 6] }, life(t, 2),
          { pose: { L: { d: [-260, -120], hand: 'open' }, R: { d: [-40, 420], hand: 'open' } } });
        const L = [sar, tit, hd]; Object.assign(L, { tp, lift, jab, up, Ls }); return L; },
      fx: (t, T, cam, C) => { const ti = C[1], h = C[2], tp = C.tp, tg = tw(4, 'guarda'), tb = tw(4, 'bolsillo'), tv = tw(4, 'varilla'), tr = tw(4, 'recta'); let o = '';
        // mano izquierda: en el palito al levantarla; luego en el palo, a media altura
        const bot = pt(cam, h, 590, 1130 + C.Ls), mid = pt(cam, h, 590, 1130 + Math.min(C.Ls, 300) * .8 + (C.Ls > 300 ? (C.Ls - 300) * .45 : 0));
        grab(cam, ti, 'L', mid[0], mid[1], 1);
        // mano derecha: trae el palo largo desde abajo y lo clava; luego sujeta abajo; luego coge la varilla
        if (t < tp + .15) { const k = E.inOut(u01(t, T.t0 + .1, tp - .1)); const top = pt(cam, h, 590, 1430 + 260 * (1 - k) + 40), b2 = pt(cam, h, 590, 1430 + 260 * (1 - k) + 1040);
          if (t < tp) { o += stickLine(top, b2, 44 * pt(cam, h, 0, 0)[2] * 1 + 4); grab(cam, ti, 'R', lerp(top[0], b2[0], .55), lerp(top[1], b2[1], .55), k); } else grab(cam, ti, 'R', bot[0], bot[1] - 60, 1); }
        else { const wv = env(t, tg - .3, tg + .1, 99, 100); const rb = pt(cam, h, 590, 1130 + C.Ls - 120); grab(cam, ti, 'R', rb[0], rb[1], 1 - wv);
          if (wv > 0) { // la varilla: la coge de la caja, la levanta en vertical, la mira (¡recta!) y se la mete en el bolsillo del pecho
            const crate = proj(cam, [CRATE[0] + .15, CRATE[1] + .02, CRATE[2] - .25]), pocket = pt(cam, ti, 470, 1350), lifted = pt(cam, ti, 330, 1150);
            const k1 = E.inOut(u01(t, tg - .1, tb)), k2 = E.inOut(u01(t, tr + .1, tr + .5));
            const hx = k2 > 0 ? lerp(lifted[0], pocket[0], k2) : lerp(crate[0], lifted[0], k1), hy = k2 > 0 ? lerp(lifted[1], pocket[1], k2) : lerp(crate[1], lifted[1], k1);
            grab(cam, ti, 'R', hx, hy, wv); const hh = hand(ti, 'R'), [x, y, S] = pt(cam, ti, hh[0], hh[1]), Lr = 1250 * S, ang = lerp(-10, -92, k1) * Math.PI / 180, sl = 1 - .62 * k2;
            const a = [x - Math.cos(ang) * Lr * .35 * sl, y - Math.sin(ang) * Lr * .35 * sl], b = [x + Math.cos(ang) * Lr * .65 * sl, y + Math.sin(ang) * Lr * .65 * sl];
            o += stickLine(k2 > 0 ? [x, y] : a, b, Math.max(4, 22 * S), '#b9a07a');
            const gq = u01(t, tr - .4, tr + .15); if (gq > 0 && gq < 1) o += glint(lerp(a[0], b[0], gq), lerp(a[1], b[1], gq), 26, Math.sin(gq * Math.PI)); } }
        return o; } },
    // 25.3 · de día: «el titiritero»; los compañeros se ríen
    { n: 'titiritero', at: () => 25.7,
      chars: (t, T) => { const lg = Math.abs(Math.sin(t * 9)), tt = tw(5, 'titiritero');
        const tit = P({ who: 'tit', id: 't', foot: [1.4, FY, .25], face: faceAt(t, [[0, 'k_chulo'], [tt + .2, 'k_contento']]), look: [14, -4], blink: blink(t, 1) }, life(t, 1), { pose: { L: { d: [150, -300], hand: 'fist' }, R: { d: [-10, 470] } } });
        const gor = P({ who: 'gor', id: 'g', foot: STEP, face: 'k_contento', talk: t > tw(5, 'llama') ? .4 + .6 * lg : 0, lean: 6 + 3 * lg, head: [0, 4 * lg, 8], look: [-14, 0], blink: blink(t, 3) }, { pose: { L: { d: [-420, -160 - 40 * lg], hand: 'open' }, R: { d: [120, 200], hand: 'fist' } } });
        const baj = P({ who: 'baj', id: 'b', foot: [-2.6, FY, -0.2], face: faceAt(t, [[0, 'k_chulo'], [tt - .2, 'k_contento']]), talk: t > tt ? .3 + .7 * Math.abs(Math.sin(t * 11)) : 0, lean: -4, head: [0, 3 * lg, -6], look: [-10, 0], blink: blink(t, 4) }, { pose: arms([60, 300], [-60, 300]) });
        return [tit, gor, baj]; },
      fx: (t, T, cam, C) => held(cam, C[0], 'L', head({ id: 'h', face: 'k_chulo', stick: 1300, cap: 1, bags: 1, cig: 1 }), 590, 1130 + 1300 * .85, HEADH / 1.6, 0, [-40, 0]) },
    // 28.06 · el gordo: «Oye, titiritero, ¿le ponemos también nombre?»
    { n: 'nombre', at: () => LT(6).t0,
      chars: (t, T) => { const lg = Math.abs(Math.sin(t * 9)), tk = talk(t, [[6, null]]);
        const tit = P({ who: 'tit', id: 't', foot: [1.4, FY, .25], face: faceAt(t, [[0, 'k_contento'], [tw(6, 'nombre'), 'k_chulo']]), look: [14, -4], blink: blink(t, 1) }, life(t, 1), { pose: { L: { d: [150, -300], hand: 'fist' }, R: { d: [-10, 470] } } });
        return [tit, P({ who: 'gor', id: 'g', foot: STEP, face: 'k_contento', talk: tk, blink: blink(t, 3), look: [12, 0], lean: 3 * lg, head: [0, 2 * lg, -4] }, life(t, 3), { pose: { L: { d: [-60, 300], hand: 'open' }, R: { d: [-260, -260 - 30 * lg], hand: 'open' } } }),
          P({ who: 'baj', id: 'b', foot: [-2.6, FY, -0.2], face: faceAt(t, [[0, 'k_contento'], [29.6, 'k_chulo']]), talk: t < 29.6 ? .3 + .6 * Math.abs(Math.sin(t * 10)) : 0, lean: -4, head: [0, 3 * lg, -6], look: [-10, 0], blink: blink(t, 4) }, { pose: arms([60, 300], [-60, 300]) })]; },
      fx: (t, T, cam, C) => held(cam, C[0], 'L', head({ id: 'h', face: 'k_chulo', stick: 1300, cap: 1, bags: 1, cig: 1 }), 590, 1130 + 1300 * .85, HEADH / 1.6, 0, [-40, 0]) },
    // 30.6 · al otro lado: el francotirador (lo pone el mundo); la trinchera sigue ahí mientras la cámara se va
    { n: 'sniper', at: () => LT(7).t0, carry: 32.6, chars: () => [] },
    // 38.18 · enciende el cigarro y levanta la cabeza despacito por encima del parapeto
    { n: 'levanta', at: () => 37.7,
      chars: (t, T) => { const r = liftR(t), c = headC(t), Ls = 1800;
        const tit = P({ who: 'tit', id: 't', foot: [-0.45, FY, -0.42], face: faceAt(t, [[0, 'k_chulo'], [tw(8, 'levanta'), 'k_contento'], [tw(8, 'despacito'), 'k_chulo']]), look: [-8, -14], blink: blink(t, 1), head: [0, 0, -6] }, life(t, 1, .5),
          { pose: { L: { d: [-170, -60], hand: 'fist' }, R: { d: [-60, 300], hand: 'fist' } } });
        const hd = headObj(head({ id: 'h', face: 'k_chulo', cig: 2, smoke: t * .45, stick: Ls, cap: 1, bags: 1 }), c, Ls); return [tit, hd]; },
      fx: (t, T, cam, C) => { const ti = C[0], h = C[1], te = tw(8, 'enciende'); let o = '';
        // sujeta el palo con las dos manos
        const a = pt(cam, h, 590, 1130 + 1800 - 160), b = pt(cam, h, 590, 1130 + 1800 - 520); grab(cam, ti, 'R', a[0], a[1], 1); grab(cam, ti, 'L', b[0], b[1], 1);
        const w = env(t, te - .6, te - .2, te + .6, te + 1.0); if (w <= 0) return o;
        const [x, y, S] = pt(cam, h, 840, 990), k = S * 4.5, mx = x + 70 * k, my = y + 30 * k;
        grab(cam, ti, 'L', mx + 30 * k, my + 10 * k, w);
        const lit = u01(t, te - .1, te + .1), fl = 1 + .15 * Math.sin(t * 40), g = lit * (1 - u01(t, te + .1, te + .5));
        return o + `<g opacity="${cl(w * 3).toFixed(2)}"><circle cx="${x}" cy="${y}" r="${(60 * k * g).toFixed(1)}" fill="#ffd060" opacity="${(.55 * g).toFixed(2)}"/>
          <path d="M${mx + 30 * k},${my + 10 * k} L${x + 6 * k},${y}" stroke="#1a1210" stroke-width="${(8 * k).toFixed(1)}" stroke-linecap="round"/><path d="M${mx + 30 * k},${my + 10 * k} L${x + 6 * k},${y}" stroke="#e8c890" stroke-width="${(5 * k).toFixed(1)}" stroke-linecap="round"/>
          <g transform="translate(${x + 4 * k},${y}) scale(${(k * fl).toFixed(3)})"><path d="M0,0 c-14,-16 -6,-36 6,-48 c6,18 18,26 8,48z" fill="#ffb02a" stroke="#1a1210" stroke-width="3"/><path d="M3,-4 c-5,-8 -2,-18 3,-24 c3,9 8,14 3,24z" fill="#fff2b0"/></g></g>`; } },
    // ¡PAM! (la bala llega en T.hit): la cabeza sale volando hacia atrás, el palo se queda en sus manos; él grita
    { n: 'pam', at: () => T_.hit,
      chars: (t, T) => { const u = u01(t, T.t0, T.t0 + 1.0), uf = E.out(u), c0 = headC(T.t0), tg = tw(9, 'grita');
        const hd = { svg: head({ id: 'h', face: 'k_chulo', cig: 0, holes: 1, stick: false, cap: u < .15 ? 1 : 0, bags: 1 }), id: 'hh', foot: [c0[0] - .5 * uf, c0[1] + .9 * Math.sin(u * Math.PI * .8) - 2.4 * u * u, c0[2] + 1.6 * uf], pivot: [590, 775], H: HEADH, rot: -35 - 540 * uf };
        const gr = t > tg - .1 ? 1 : 0, tk = talk(t, [[9, 'grita']]);
        const tit = P({ who: 'tit', id: 't', foot: [-0.15, FY, .15], face: 'k_miedo', talk: gr ? .8 + .2 * tk : .25, head: [-10, -10 - 6 * gr, -6], lean: 10 + 4 * gr * Math.sin(t * 20), look: [-16, -14 + 8 * gr] },
          { pose: { L: { d: [-200, -320 - 60 * gr], hand: 'open' }, R: { d: [-60, -200 - 60 * gr], hand: 'open' } }, legIK: { hip: [20, 90], L: [-70, 0], R: [70, -40], kneeOut: .55 } });
        return [tit, hd]; },
      fx: (t, T, cam, C) => { const t0 = T.t0, a = u01(t, t0, t0 + .35), c0 = headC(t0); let o = '';
        if (a < 1) { const [x, y] = proj(cam, c0); o = burst(x, y, 140 * (1 + a)) + [...Array(9)].map((_, i) => { const an = -2.4 + i * .35, d = (120 + i * 18) * (1 + 2.2 * a); return `<rect x="${x + Math.cos(an) * d}" y="${y + Math.sin(an) * d + 300 * a * a}" width="34" height="18" rx="4" fill="#e0c89c" stroke="#1a1210" stroke-width="5" transform="rotate(${i * 37 + 400 * a},${x + Math.cos(an) * d},${y + Math.sin(an) * d})"/>`; }).join('') + o; }
        const ug = u01(t, t0 + .05, t0 + 1.3); if (ug > 0 && ug < 1) { const [x, y] = proj(cam, [c0[0] + .4 * ug, c0[1] + .25 + .8 * Math.sin(ug * Math.PI) - 1.4 * ug, c0[2] + .8 * ug]); o += `<g transform="translate(${x},${y}) rotate(${300 * ug}) scale(.28) translate(-590,-520)">${gorra()}</g>`; }
        // el palo vacío se le cae
        const ti = C[0], sk = u01(t, t0, t0 + .8), [bx, by] = proj(cam, [c0[0], c0[1] - .3 - 1.2 * sk * sk, c0[2] + .3 * sk]), [ex, ey] = proj(cam, [c0[0] + .1 * sk, c0[1] - 1.55 - 1.0 * sk * sk, c0[2] + .45 * sk]);
        if (sk < 1) o = stickLine([bx, by], [ex, ey], 14, '#7a5030') + o;
        return o; } },
    // 46.66 · el francotirador sonríe… y recarga (lo pone el mundo)
    { n: 'sonrie', at: () => LT(10).t0, carry: 47.2, chars: () => [] },
    // 48.68 · la cabeza en las manos: agujero en la frente… y otro en la nuca
    { n: 'agujeros', at: () => LT(11).t0,
      chars: (t, T) => { const tn = tw(11, 'nuca'), fl = u01(t, tn - .45, tn - .05), sx = fl < .5 ? 1 - 2 * fl : -(2 * fl - 1);
        const tit = P({ who: 'tit', id: 't', foot: [-1.1, FY, 0.25], face: faceAt(t, [[0, 'k_chulo'], [tw(11, 'frente'), 'k_sorpresa'], [tn - .3, 'k_chulo'], [tn + .4, 'k_contento']]), blink: blink(t, 1), look: [-6, 10] }, life(t, 1, .5), { pose: { L: { d: [150, 40], hand: 'open' }, R: { d: [-230, -60], hand: 'open', front: 1 } } });
        const L = [tit]; L.hd = head({ id: 'h', face: 'k_chulo', holes: 1, stick: false, cap: 0, bags: 1, back: fl >= .5 }, Math.max(.02, Math.abs(sx))); return L; },
      fx: (t, T, cam, C) => { let o = held(cam, C[0], 'L', C.hd, 590, 775, HEADH / 1.6 * 1.05, 0, [250, -40]); const tf = tw(11, 'frente'), tn = tw(11, 'nuca');
        const ring = (tt, x, y) => { const a = u01(t, tt, tt + .25) * (1 - u01(t, tt + 1.0, tt + 1.3)); if (a <= 0) return ''; const h = hand(C[0], 'L'), [px, py, S] = pt(cam, C[0], h[0] + 170 + (x - 590) * HEADH / 1.6 * 1.05, h[1] - 150 + (y - 775) * HEADH / 1.6 * 1.05);
          return `<circle cx="${px}" cy="${py}" r="${(70 + 20 * Math.sin(t * 8)) * S * 4}" fill="none" stroke="#ffd23a" stroke-width="10" opacity="${a}"/>`; };
        return o + ring(tf, HOLE_F[0], HOLE_F[1]) + ring(tn + .1, HOLE_B[0], HOLE_B[1]); } },
    // 52.9 · vista alta: una bala va recta, como un hilo tenso (del árbol a la trinchera)
    { n: 'recta', at: () => LT(12).t0,
      chars: (t, T) => { const tit = P({ who: 'tit', id: 't', foot: [-1.1, FY, 0.25], face: faceAt(t, [[0, 'k_chulo'], [tw(12, 'recta'), 'k_contento'], [tw(12, 'hilo'), 'k_chulo']]), blink: blink(t, 1), look: [-6, 10] }, life(t, 1, .5), { pose: { L: { d: [150, 40], hand: 'open' }, R: { d: [-230, -60], hand: 'open', front: 1 } } });
        const L = [tit]; L.hd = head({ id: 'h', face: 'k_chulo', holes: 1, stick: false, cap: 0, bags: 1 }, 1); return L; },
      fx: (t, T, cam, C) => { let o = held(cam, C[0], 'L', C.hd, 590, 775, HEADH / 1.6 * 1.05, 0, [250, -40]); const k = HEADH / 1.6 * 1.05, h = hand(C[0], 'L');
        const [cx, cy0, S] = pt(cam, C[0], h[0] + 170 + (HOLE_F[0] - 590) * k, h[1] - 150 + (HOLE_F[1] - 775) * k), cy = cy0 + 26 * S * 4, tb = tw(12, 'bala'), th = tw(12, 'hilo'), sl = .05;
        const u = E.inOut(u01(t, tb - .1, tb + .6)); if (u <= 0) return o; const x0 = -60, x1 = lerp(-60, 1140, u), Y = x => cy + (x - cx) * sl;
        const tense = u01(t, th, th + .25), wob = 22 * Math.exp(-Math.max(0, t - th) * 5) * Math.sin((t - th) * 45) * (t > th), mx = (x0 + x1) / 2, my = (Y(x0) + Y(x1)) / 2 + wob;
        o += tense > 0 ? `<path d="M${x0},${Y(x0)} Q${mx},${my} ${x1},${Y(x1)}" stroke="#1a1210" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M${x0},${Y(x0)} Q${mx},${my} ${x1},${Y(x1)}" stroke="#fff3b0" stroke-width="7" fill="none" stroke-linecap="round"/>`
          : `<path d="M${x0},${Y(x0)} L${x1},${Y(x1)}" stroke="#fff3b0" stroke-width="9" stroke-dasharray="26 18" stroke-linecap="round"/>`;
        if (u < 1) o += `<circle cx="${x1}" cy="${Y(x1)}" r="13" fill="#ffd23a" stroke="#1a1210" stroke-width="5"/>`;
        return o; } },
    // 55.0 · sube a una caja en el escalón, pone la cabeza en su palo donde le dieron, mete la varilla por los dos agujeros y pone el ojo detrás
    { n: 'varilla', at: () => 55.0,
      chars: (t, T) => { const L = T_, to = tw(13, 'ojo'), e = E.inOut(u01(t, to - .3, to + .2)), ta = tw(13, 'apunta');
        const tit = P({ who: 'tit', id: 't', foot: L.titV, face: faceAt(t, [[0, 'k_chulo'], [tw(13, 'agujeros'), 'k_contento'], [to - .3, 'k_chulo'], [ta + .4, 'k_contento']]), look: [lerp(-10, 26, e), lerp(-10, -14, e)], head: [0, 0, -8 * e], lean: -4 * e, blink: e > .5 ? 0 : blink(t, 1) },
          { pose: { L: { d: [-170, -60], hand: 'fist' }, R: { d: [-60, 300], hand: 'fist' } } });
        const sar = P({ who: 'sar', id: 's', foot: L.sarV, face: faceAt(t, [[0, 'k_rabia'], [to, 'k_sorpresa'], [60.6, 'k_chulo']]), blink: blink(t, 2), look: [-16, -10] }, life(t, 2), { pose: { L: { d: [-260, -120], hand: 'open' }, R: { d: [-40, 420], hand: 'open' } } });
        const baj = P({ who: 'baj', id: 'b', foot: [-1.6, FY, -0.38], face: faceAt(t, [[0, 'k_chulo'], [ta, 'k_sorpresa'], [60.6, 'k_contento']]), blink: blink(t, 4), look: [-14, -6] }, life(t, 4), { pose: { L: { d: [-60, 260], hand: 'fist' }, R: { d: [-60, 260], hand: 'fist' } } });
        const cp = camAt(t).p, bk = Math.abs(cp[0] - L.vHC[0]) < 1.3 && cp[2] > L.vHC[2] + .3;   // desde detrás (POV) se ve la nuca con su agujero
        const hd = headObj(head({ id: 'h', face: 'k_chulo', holes: 1, stick: L.vLs, cap: 0, bags: 1, back: bk }), L.vHC, L.vLs, bk ? { pivot: [HOLE_B[0], 1130 + L.vLs] } : {});   // desde detrás: el agujero de la nuca justo en la línea de la varilla
        return [sar, baj, stack('bx', [L.titV[0], .14, L.titV[2]], L.titV[1]), tit, hd]; },
      fx: (t, T, cam, C) => { const L = T_, ti = C[3], h = C[4], tm = tw(13, 'mete'), ta = tw(13, 'apunta'), r = E.out(u01(t, tm, tm + .8)), ext = E.inOut(u01(t, ta - .1, ta + .9));
        // sujeta el palo con la izquierda
        const sb = pt(cam, h, 590, 1130 + L.vLs - 250); grab(cam, ti, 'L', sb[0], sb[1], 1);
        // la varilla en 3D: pasa por el centro de la cabeza en la dirección del árbol
        const c = L.vHC, back = V.add(c, V.mul(L.rodDir, -0.3 - .9 * (1 - r))), front = V.add(c, V.mul(L.rodDir, .55 - .9 * (1 - r)));
        const A = proj(cam, back), B = proj(cam, front), Sc = Math.hypot(...V.sub(proj(cam, c), proj(cam, V.add(c, [0, .1, 0])))) * 10;
        const pov = V.len(V.sub(camAt(t).p, c)) < .5, RT = pov ? { A, B } : rodThrough(cam, h, A, B, Math.max(5, .018 * Sc)), sh = [RT.B[0] - B[0], RT.B[1] - B[1]];
        grab(cam, ti, 'R', RT.A[0], RT.A[1], u01(t, tm - .4, tm) * (1 - u01(t, tw(13, 'ojo') - .5, tw(13, 'ojo') - .1)));
        if (pov) return ''; let o = '';
        if (ext > 0) { const F0 = proj(cam, V.add(c, V.mul(L.rodDir, .55 + 25 * ext))), F = F0 /* la línea acaba en la mira del francotirador */, B2 = RT.B; o += `<path d="M${B2[0].toFixed(1)},${B2[1].toFixed(1)} L${F[0].toFixed(1)},${F[1].toFixed(1)}" stroke="#fff3b0" stroke-width="9" stroke-dasharray="26 22" stroke-linecap="round" opacity="${(1 - u01(t, 62.3, 62.9)).toFixed(2)}"/>`; }
        return o; } },
    // 64.3 · el sargento le pide el fusil al de las gafas, sube al escalón, apunta por la misma línea y dispara
    { n: 'fusil', at: () => 64.3,
      chars: (t, T) => { const L = T_, tp = tw(15, 'pide'), tf = tw(15, 'fusil'), give = E.inOut(u01(t, tp - .1, tp + .35)), st = E.inOut(u01(t, tp - .3, tp + .6)), aim = E.inOut(u01(t, tp + .3, L.fire - .25)), k = M.spring(t, L.fire, 1, 3, 7);
        const hz = E.inOut(u01(st, 0, .72)), up = E.out(u01(st, .68, 1)), sf = [lerp(L.sarV[0], L.sarA[0], hz), lerp(FY, L.sarA[1], up), lerp(L.sarV[2], L.sarA[2], hz)], wk = st > 0 && st < .7 ? walkF(t * 10, .8) : null;   // anda hasta las cajas y luego sube (no flota)
        const sar = P({ who: 'sar', id: 's', foot: [sf[0], sf[1] + .1 * Math.sin(u01(st, .68, 1) * Math.PI), sf[2]], face: faceAt(t, [[0, 'k_chulo'], [tp - .1, 'k_rabia'], [tp + .5, 'k_chulo'], [L.fire + .15, 'k_contento']]), talk: t > tp - .15 && t < tp + .25 ? .5 + .4 * Math.sin(t * 20) : 0, blink: aim > .5 ? 0 : blink(t, 2), look: [lerp(-16, 22, aim), 0], head: [6 * aim, 0, 6 * aim], lean: 5 * aim - 4 * k, legIK: wk ? wk.legIK : undefined },
          { pose: { L: { d: t < tp ? [-260, -120] : [-420, -60], hand: 'open' }, R: { d: [-40, 420], hand: 'open' } } });
        const tit = P({ who: 'tit', id: 't', foot: L.titV, face: faceAt(t, [[0, 'k_contento'], [L.fire, 'k_sorpresa'], [L.fire + 1.4, 'k_contento']]), look: [16, -4], blink: blink(t, 1) }, life(t, 1, .5), { pose: { L: { d: [-170, -60], hand: 'fist' }, R: { d: [-60, 300], hand: 'open' } } });
        const baj = P({ who: 'baj', id: 'b', foot: [-1.6, FY, -0.38], face: faceAt(t, [[0, 'k_chulo'], [tp, 'k_sorpresa'], [L.fire, 'k_sorpresa'], [L.fire + 1.0, 'k_contento']]), blink: blink(t, 4), look: [-14, -6] }, life(t, 4), { pose: { L: { d: [-60, 260], hand: 'fist' }, R: { d: [-60, 260], hand: 'fist' } } });
        const hd = headObj(head({ id: 'h', face: 'k_chulo', holes: 1, stick: L.vLs, cap: 0, bags: 1 }), L.vHC, L.vLs);
        const C = [sar, baj, stack('bx', [L.titV[0], .14, L.titV[2]], L.titV[1]), tit, hd, stack('bx2', [L.sarA[0], .51, L.sarA[2]], L.sarA[1])]; Object.assign(C, { give, aim, k }); return C; },
      fx: (t, T, cam, C) => { const L = T_, s = C[0], b = C[1], ti = C[3], h = C[4]; let o = '';
        // la varilla sigue en la cabeza
        const c = L.vHC, A = proj(cam, V.add(c, V.mul(L.rodDir, -0.3))), B = proj(cam, V.add(c, V.mul(L.rodDir, .55))); if (V.len(V.sub(camAt(t).p, c)) > 2.2) rodThrough(cam, h, A, B, 7);
        const sb = pt(cam, h, 590, 1130 + L.vLs - 250); grab(cam, ti, 'L', sb[0], sb[1], 1);
        // el fusil: en las manos del de las gafas → pasa al sargento → al hombro apuntando a la derecha (hacia el árbol)
        const kick = 40 * C.k, ang = lerp(-55, -6, C.aim) - 8 * C.k, at = [lerp(520, 760, C.aim), lerp(1250, 830, C.aim)];
        const hb = hand(b, 'R'), hbS = pt(cam, b, hb[0], hb[1]); if (C.give > .2 && C.give < .7) grab(cam, s, 'L', hbS[0], hbS[1], Math.sin(u01(C.give, .2, .7) * Math.PI)); if (C.give < .5) { o += gun(cam, b, [hb[0] - 40, hb[1]], -70, 1.2); return o + black(u01(t, G.LINES[15].t1 + .3, G.LINES[15].t1 + .95)); }
        const R = gunBPt(cam, s, at, ang, 1.0, 0, 40, kick), Lh = gunBPt(cam, s, at, ang, 1.0, 270, 30, kick); grab(cam, s, 'R', R[0], R[1], 1); grab(cam, s, 'L', Lh[0], Lh[1], 1);
        // cerrojo después del disparo
        const bo = u01(t, L.fire + .45, L.fire + 1.05); if (bo > 0 && bo < 1) { const R2 = gunBPt(cam, s, at, ang, 1.0, 40 - 120 * Math.sin(bo * Math.PI), -45, kick); grab(cam, s, 'R', R2[0], R2[1], 1); }
        o = gunB(cam, s, at, ang, 1.0, kick) + o;
        const bb = u01(t, L.fire - .02, L.fire + .22); if (bb > 0 && bb < 1) { const m = gunBPt(cam, s, at, ang, 1.0, 640, 0, kick); o += burst(m[0], m[1], 80 * (1 - bb * .5)); }
        const sm = u01(t, L.fire, L.fire + 2.0); if (sm > 0) { const m = gunBPt(cam, s, at, ang, 1.0, 640, 0, 0); o += [0, 1, 2].map(i => { const q = cl(sm * 1.3 - i * .15); return q > 0 && q < 1 ? `<circle cx="${m[0] + 60 * q + i * 20}" cy="${m[1] - 160 * q - i * 30}" r="${20 + 60 * q}" fill="#e8e6e0" opacity="${(.6 * (1 - q)).toFixed(2)}"/>` : ''; }).join(''); }
        const q = u01(t, L.fire + .6, L.fire + 1.2); if (q > 0 && q < 1) { const m = gunBPt(cam, s, at, ang, 1.0, 20, -40, 0), S = pt(cam, s, 0, 0)[2] * 4, cx = m[0] - 200 * S * q, cy = m[1] - 260 * S * q + 520 * S * q * q;
          o += `<g transform="translate(${cx.toFixed(1)},${cy.toFixed(1)}) rotate(${(q * 720).toFixed(0)}) scale(${S.toFixed(3)})"><rect x="-22" y="-8" width="44" height="16" rx="4" fill="#e0b040" stroke="#1a1210" stroke-width="4"/></g>`; }
        // la bala vuela por delante de la cámara
        if (t > L.fire + .05 && t < L.shit) { o += `<g transform="translate(540,${(1000).toFixed(0)})"><ellipse rx="16" ry="10" fill="#d8b050" stroke="#1a1210" stroke-width="5"/>${[0, 1, 2, 3, 4, 5].map(i => { const a = i * 1.05 + t * 3, r0 = 140, r1 = 520; return `<path d="M${Math.cos(a) * r0},${Math.sin(a) * r0} L${Math.cos(a) * r1},${Math.sin(a) * r1}" stroke="#fffbe8" stroke-width="5" opacity=".55"/>`; }).join('')}</g>`; }
        return o; } },
  ];

  // ---------- tiempos y montaje del mundo ----------
  function build() { const L = T_;
    L.tl = tw(8, 'levanta'); L.humo = tw(8, 'humo'); L.pam = tw(9, 'pam'); L.hit = L.pam + .5;
    L.fire = tw(15, 'francotirador'); L.shit = L.fire + .6;
    // la varilla: el soldado sube a una caja en el escalón; la cabeza en su palo donde le dieron; la varilla apunta al árbol
    L.sarV = [-2.0, FY, 0.45]; L.sarA = [0.25, 1.3, -0.8]; L.vLs = 1500;
    // la cabeza asoma justo por encima del parapeto (2,82) y el titiritero, subido a una caja, pone el ojo detrás en la misma línea
    L.vHC = [HSPOT[0], 2.95, HSPOT[2]]; L.rodDir = V.norm(V.sub(TREE_SCOPE, L.vHC));
    L.eye = V.add(L.vHC, V.mul(L.rodDir, -1.05)); L.titV = [L.eye[0], 1.3, L.eye[2]]; L.pov0 = 61.2; L.pov1 = 64.4;
    buildCam();
    SH.forEach(s => { s.t0 = s.at(); }); SH.forEach((s, i) => { s.t1 = i + 1 < SH.length ? SH[i + 1].t0 : G.TOTAL; }); return SH; }
  const shotAt = t => { let s = SH[0]; for (const x of SH) if (t >= x.t0) s = x; return s; };
  const prevOf = s => SH[SH.indexOf(s) - 1];
  // personajes y efectos de un instante: momento actual (+ el anterior si «carry») + el francotirador; recorte detrás del parapeto si la cámara está fuera
  // ninguna cara igual más de 2 s (usuario): tramos de cara por personaje y alternancia con otra APROBADA
  const ALTF = { k_chulo: 'k_contento', k_contento: 'k_chulo', k_rabia: 'k_rabia2' };   // (07-12) la rabia alterna con otra rabia, no con sorpresa
  let RUNS = null;
  function buildRuns() { RUNS = {}; const st = {};
    for (let i = 0; i < 700; i++) { const t = i / 10; let C; try { const s = shotAt(t); C = s.chars(t, s); } catch (e) { continue; }
      for (const ch of C) { if (!ch || !ch.face || !ch.id) continue; const cur = st[ch.id];
        if (!cur || cur.f !== ch.face || t - cur.last > .25) { st[ch.id] = { f: ch.face, t0: t, last: t }; (RUNS[ch.id] = RUNS[ch.id] || []).push(st[ch.id]); } else cur.last = t; } } }
  function varyFace(ch, t) { if (!ch || !ch.face || !ch.id || !ALTF[ch.face]) return ch; if (!RUNS) buildRuns();
    const r = (RUNS[ch.id] || []).find(r => r.f === ch.face && t >= r.t0 - .06 && t <= r.last + .12); if (!r) return ch;
    const dt = t - r.t0, k = dt % 2.6; return (dt > 1.7 && k > 1.7 && r.last - t > .35) ? P(ch, { face: ALTF[ch.face] }) : ch; }
  // reposo vivo (usuario: personajes en movimiento constante): respiración, balanceo, cabeceo y miradas que cambian cada ~1,5 s.
  // Se aplica ANTES de los efectos para que lo que sujetan con la mano siga en su sitio.
  const hsh = s => { let h = 7; for (const ch of String(s)) h = (h * 31 + ch.charCodeAt(0)) % 997; return h; };
  const rnd = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return (x - Math.floor(x)) * 2 - 1; };
  function idle(C, t) { if (!C) return C; for (let i = 0; i < C.length; i++) { const ch = C[i]; if (!ch || !ch.who || ch.noIdle) continue; const sd = hsh(ch.id || ch.who), l = life(t * 1.6, sd + 20, 1.2);
      const per = 1.45 + (sd % 5) * .1, x = (t + sd * .37) / per, k = Math.floor(x), f = E.inOut(cl((x - k) / .18));
      const g = [lerp(rnd(k - 1, sd) * 9, rnd(k, sd) * 9, f), lerp(rnd(k - 1, sd + 1) * 4, rnd(k, sd + 1) * 4, f)], hd = ch.head || [0, 0, 0], lk = ch.look || [0, 0];
      C[i] = P(ch, { head: [(hd[0] || 0) + l.head[0], (hd[1] || 0) + l.head[1] + 2.5 * Math.sin(t * 2.1 + sd), (hd[2] || 0) + l.head[2]], lean: (ch.lean || 0) + l.lean, look: [lk[0] + g[0], lk[1] + g[1]], squash: (ch.squash || 0) + .012 * Math.sin(t * 2.1 + sd) }); }
    return C; }
  // cambio de cara animado: busca hacia atrás (fotograma a fotograma) la cara anterior de cada personaje y cuánto hace que cambió
  const FACEC = {}, MORPH_D = .3;
  const snFace = (sn, t) => sn.face === 'k_chulo' && t % 2.6 > 1.75 && t < 60 ? 'k_contento' : sn.face;
  function facesAt(t) { const key = Math.round(t * 30); if (FACEC[key]) return FACEC[key]; const m = {};
    try { const s = shotAt(t); let C = s.chars(t, s); if (s.carry && t < s.carry) { let pv = prevOf(s); if (pv.carry && pv.chars().length === 0) pv = prevOf(pv); C = pv.chars(t, pv).concat(C); }
      for (const ch of C) if (ch && ch.face) m[ch.id || ch.who] = varyFace(ch, t).face; } catch (e) { }
    try { const sn = SNIPER(t); if (sn && sn.face) m[sn.id || sn.who] = snFace(sn, t); } catch (e) { }
    return FACEC[key] = m; }
  function morphFace(ch, t) { if (!ch || !ch.face || typeof CARAS_CALCO === 'undefined' || !CARAS_CALCO[ch.face]) return ch; const id = ch.id || ch.who;
    for (let k = 1; k * (1 / 30) < MORPH_D + 1e-6; k++) { const tt = t - k / 30; if (tt < 0) break; const g = facesAt(tt)[id]; if (!g) break;
      if (g !== ch.face) return CARAS_CALCO[g] ? P(ch, { faceFrom: g, faceU: k / 30 / MORPH_D }) : ch; }
    return ch; }
  function frameAt(t, cam) { const c = camAt(t), s = shotAt(t); let C = idle(s.chars(t, s), t), fx = s.fx ? s.fx(t, s, cam, C) : '';
    if (s.carry && t < s.carry) { let pv = prevOf(s); if (pv.carry && pv.chars().length === 0) pv = prevOf(pv); const C2 = idle(pv.chars(t, pv), t); fx = (pv.fx ? pv.fx(t, pv, cam, C2) : '') + fx; C = C2.concat(C); }
    C = C.map(ch => morphFace(varyFace(ch, t), t));
    const out = c.p[2] < -1.15 && c.p[1] < 9;   // cámara en tierra de nadie: lo de la trinchera solo se ve por encima del parapeto
    const clipY = x => proj(cam, [x, 2.82, -1.12])[1];
    C = C.filter(ch => ch && V.len(V.sub(ch.foot, c.p)) > 1.0).map(ch => { if (ch.who) { const d = V.len(V.sub(V.add(ch.foot, [0, 1.35, 0]), c.p)); if (d < 1.6) ch = P(ch, { op: cl((d - .9) / .7) }); } return (out && ch.foot[2] > -1.3 && ch.foot[2] < 1.3) ? P(ch, { clipY: Math.max(0, clipY(ch.foot[0])) }) : ch; }).filter(ch => ch.op == null || ch.op > .02);
    if (out && fx) fx = `<defs><clipPath id="fxc"><rect x="-99" y="-5000" width="1300" height="${(5000 + Math.max(0, clipY(-0.6))).toFixed(1)}"/></clipPath></defs><g clip-path="url(#fxc)">${fx}</g>`;
    const sn = t < T_.shit ? idle([SNIPER(t)], t)[0] : SNIPER(t), seeSn = V.len(V.sub(SNIP, c.p)) > 1.6 && (() => { const f = V.sub(c.l, c.p), d = V.sub(SNIP, c.p); return (f[0] * d[0] + f[1] * d[1] + f[2] * d[2]) > .3 * V.len(f) * V.len(d); })(); let sfx = '';
    if (seeSn) { C.push(morphFace(P(sn, { face: snFace(sn, t) }), t)); sfx = sniperFx(t, cam, sn); }
    const sr = scopeR(t); return { C, fx: sfx + fx + (sr ? SCOPE(sr) : '') + black(u01(t, G.LINES[15].t1 + .3, G.LINES[15].t1 + .95)) + (t > 25.69 && t < 25.95 ? flash(.8 * (1 - u01(t, 25.69, 25.95))) : '') + (t > T_.pam - .01 && t < T_.pam + .1 ? flash(.85 * (1 - u01(t, T_.pam, T_.pam + .1))) : '') + (t >= T_.hit && t < T_.hit + .12 ? flash(.8 * (1 - u01(t, T_.hit, T_.hit + .12))) : '') }; }
  function word(t) { for (const L of G.LINES) for (const w of L.w) if (t >= w[0] - .02 && t < w[1] + .12) return [w[2].replace(/[¿?¡!,.:…«»]/g, '').toUpperCase(), t - w[0]]; return null; }
  // subtítulos de la VOZ NUEVA (tiempo real del audio, no el de las escenas)
  function wordN(t) { for (const L of (G.SUBLINES || G.LINES)) for (const w of L.w) if (t >= w[0] - .02 && t < w[1] + .12) return [w[2].replace(/[¿?¡!,.:…«»]/g, '').toUpperCase(), t - w[0]]; return null; }
  const wordSVG = (w, dt, top) => { const sc = 1 + .15 * Math.exp(-dt * 18), y = top ? 330 : 1330;
    return `<g font-family="Inter" font-weight="900" font-size="96" text-anchor="middle" transform="translate(540,${y}) scale(${sc.toFixed(3)}) translate(-540,${-y})">
    <text x="540" y="${y}" fill="#111" stroke="#111" stroke-width="22" stroke-linejoin="round" paint-order="stroke">${w}</text><text x="540" y="${y}" fill="#ffffff">${w}</text></g>`; };
  G.SC82 = { idle, varyFace, morphFace, facesAt, SH, build, shotAt, word, wordN, wordSVG, tw, hand, frameAt, camAt, T: T_, CAMOF: t => camAt(t) };
})(window);
