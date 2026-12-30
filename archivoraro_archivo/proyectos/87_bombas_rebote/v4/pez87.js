// pez87.js — el pez del 87, dibujado a tinta como los personajes (v2, 22-12: «mejora el pez»). Cuerpo con espina que se dobla.
// PEZ87(X, x, y, k, o): k = píxeles por unidad (el pez mide 330) · o: ang, sx, sy, b (doblez), c (cola), al (aleta), m (boca 0-1), lk [x,y], ce (ceño 0-1), pa (párpado 0-1), as (susto 0-1)
window.PEZ87 = (X, x, y, k, o) => {
  const INK = '#241812', L = 330, NS = 48, b = o.b || 0, W = [[0, 26], [.04, 42], [.12, 66], [.25, 88], [.40, 92], [.55, 78], [.70, 52], [.82, 29], [.92, 20], [1, 12]];
  const w = s => { let i = 0; while (i < W.length - 2 && W[i + 1][0] < s) i++; const p = W[Math.max(0, i - 1)], a = W[i], d = W[i + 1], q = W[Math.min(W.length - 1, i + 2)], u = Math.min(1, (s - a[0]) / (d[0] - a[0])), h = d[0] - a[0];
    const m1 = i ? (d[1] - p[1]) / (d[0] - p[0]) * h : (d[1] - a[1]), m2 = i < W.length - 2 ? (q[1] - a[1]) / (q[0] - a[0]) * h : 0; return (2 * u ** 3 - 3 * u * u + 1) * a[1] + (u ** 3 - 2 * u * u + u) * m1 + (3 * u * u - 2 * u ** 3) * d[1] + (u ** 3 - u * u) * m2; };
  const sp = [[-L * .42, 0, 0]]; for (let i = 1; i <= NS * 1.4; i++) { const s = i / NS, t = b * Math.max(0, s - .28) ** 1.35 * 1.9 - b * .10, q = sp[i - 1]; sp.push([q[0] + Math.cos(t) * L / NS, q[1] + Math.sin(t) * L / NS, t]); }
  const M = (s, v) => { const f = Math.max(0, s) * NS, i = Math.min(sp.length - 2, Math.floor(f)), u = f - i, a = sp[i], d = sp[i + 1], t = a[2], h = v * w(Math.min(1, Math.max(0, s))) * (v > 0 ? 1.06 : .94), px = a[0] + (d[0] - a[0]) * u + Math.min(0, s) * L, py = a[1] + (d[1] - a[1]) * u; return [px - Math.sin(t) * h, py + Math.cos(t) * h]; };
  const poly = P => { const p = new Path2D(); P.forEach((q, i) => i ? p.lineTo(q[0], q[1]) : p.moveTo(q[0], q[1])); return p; }, seq = (a, d, n, f) => [...Array(n + 1).keys()].map(i => f(a + (d - a) * i / n));
  const sua = P => { const p = new Path2D(), n = P.length, m = (a, d) => [(a[0] + d[0]) / 2, (a[1] + d[1]) / 2]; let q = m(P[n - 1], P[0]); p.moveTo(...q); P.forEach((c, i) => p.quadraticCurveTo(...c, ...m(c, P[(i + 1) % n]))); p.closePath(); return p; };
  X.save(); X.translate(x, y); X.rotate(o.ang || 0); X.scale(k * (o.sx || 1), k * (o.sy || 1)); X.lineJoin = X.lineCap = 'round'; const LW = Math.max(5, 9.5 / k * .92);
  const trazo = (p, f, l = LW) => { X.fillStyle = f; X.fill(p); X.strokeStyle = INK; X.lineWidth = l; X.stroke(p); };
  const FIN = (a, d) => { const g = X.createLinearGradient(...a, ...d); g.addColorStop(0, '#b8683c'); g.addColorStop(.55, '#d98d56'); g.addColorStop(1, '#ecb57c'); return g; };
  const rayos = (p, R, n = 5) => { X.save(); X.clip(p); X.strokeStyle = 'rgba(110,52,24,.55)'; X.lineWidth = LW * .42; R.forEach(([a, d]) => { X.beginPath(); X.moveTo(...a); X.quadraticCurveTo((a[0] + d[0]) / 2 + 3, (a[1] + d[1]) / 2 - 3, ...d); X.stroke(); }); X.restore(); };
  // aletas de arriba y de abajo
  { const h = 1 + .10 * Math.sin((o.al || 0) * 1.3), D = seq(.24, .70, 6, s => { const u = (s - .24) / .46, q = M(s + .05 + .05 * u, -1); return [q[0] + 6, q[1] - h * (18 + 62 * Math.sin(Math.PI * Math.min(1, u * .82 + .16)) ** .8 - (u * 6 % 1) * 0)]; }), B = seq(.72, .22, 6, s => M(s, -.7)), p = sua([...D, ...B]); trazo(p, FIN(M(.45, -1), [M(.45, -1)[0], M(.45, -1)[1] - 80])); rayos(p, seq(.27, .66, 6, s => [M(s, -.9), (q => [q[0] + 20, q[1] - 90])(M(s, -1))]));
    const q = M(.66, .9), p2 = sua([M(.58, .7), [q[0] - 8, q[1] + 26], [q[0] + 30, q[1] + 52 * h], [q[0] + 44, q[1] + 30], M(.80, .6)]); trazo(p2, FIN(q, [q[0] + 20, q[1] + 50])); }
  // ojo de detrás: asoma por encima de la frente
  const ojo = (cx, cy, r, near) => { const lk = o.lk || [0, 0], as = o.as || 0; X.beginPath(); X.arc(cx, cy, r, 0, 7); X.fillStyle = near ? '#fff6e2' : '#efe0c2'; X.fill(); X.save(); X.clip();
      const pr = r * (.50 - .26 * as); X.fillStyle = INK; X.beginPath(); X.arc(cx + lk[0] * r * .42, cy + lk[1] * r * .42, pr, 0, 7); X.fill(); X.fillStyle = '#fffaf0'; X.beginPath(); X.arc(cx + lk[0] * r * .42 - pr * .32, cy + lk[1] * r * .42 - pr * .36, pr * .34, 0, 7); X.fill();
      const ce = o.ce || 0, pa = o.pa || 0; if (ce > .02 || pa > .02) { const h0 = cy - r + 2 * r * Math.max(pa * 1.05, ce * (near ? .46 : .62)), h1 = cy - r + 2 * r * Math.max(pa * 1.05, ce * (near ? .14 : .34)); X.beginPath(); X.moveTo(cx - r * 1.3, cy - r * 1.4); X.lineTo(cx + r * 1.3, cy - r * 1.4); X.lineTo(cx + r * 1.3, h1 - r * .04); X.lineTo(cx - r * 1.3, h0 + r * .04); X.closePath(); X.fillStyle = near ? '#6d9a98' : '#527c80'; X.fill(); X.strokeStyle = INK; X.lineWidth = LW * .85; X.stroke(); }
      X.restore(); X.beginPath(); X.arc(cx, cy, r, 0, 7); X.strokeStyle = INK; X.lineWidth = LW * .9; X.stroke(); };
  const E1 = M(.205, -.30), E2 = M(.085, -1.02), as = o.as || 0; ojo(E2[0] + 6, E2[1] - 9, 29 + 4 * as, false);
  // cuerpo
  const body = poly([...seq(0, 1, 40, s => M(s, -1)), ...seq(1, 0, 40, s => M(s, 1))]); body.closePath(); X.strokeStyle = INK; X.lineWidth = LW * 2; X.stroke(body);
  X.save(); X.clip(body); X.fillStyle = '#7fa9a2'; X.fill(body);
  const banda = (v0, v1, c, f = s => 0) => { const p = poly([...seq(-.02, 1, 30, s => M(s, v0 + f(s))), ...seq(1, -.02, 30, s => M(s, v1))]); X.fillStyle = c; X.fill(p); }, on = s => .05 * Math.sin(s * 26);
  banda(-.34, -1.2, '#64918f', on); banda(-.66, -1.2, '#4b7579', s => .05 * Math.sin(s * 22 + 1)); banda(.30, 1.2, '#dccfa4', s => .06 * Math.sin(s * 9) - .30 * Math.max(0, .3 - s) * 2); banda(.58, 1.2, '#f1e4bf', s => .05 * Math.sin(s * 11 + 2)); banda(.86, 1.2, '#cdb688');
  for (const [s, v, r] of [[.42, -.62, 9], [.50, -.42, 7], [.57, -.70, 8], [.64, -.36, 6], [.70, -.66, 7], [.36, -.80, 7], [.78, -.40, 5]]) { const q = M(s, v); X.fillStyle = '#3a5f66'; X.beginPath(); X.ellipse(q[0], q[1], r * 1.25, r, .3, 0, 7); X.fill(); }
  X.strokeStyle = 'rgba(38,66,70,.60)'; X.lineWidth = LW * .42; for (let i = 0; i < 9; i++) for (let j = 0; j < 5; j++) { const s = .40 + i * .062, v = -.62 + j * .27 + (i % 2) * .135; if (v > .42) continue; const a = M(s, v - .12), c = M(s + .034, v), d = M(s, v + .12); X.beginPath(); X.moveTo(...a); X.quadraticCurveTo(...c, ...d); X.stroke(); }
  X.strokeStyle = 'rgba(232,246,236,.75)'; X.lineWidth = 8; X.beginPath(); seq(.34, .66, 12, s => M(s, -.80)).forEach((q, i) => i ? X.lineTo(...q) : X.moveTo(...q)); X.stroke(); X.beginPath(); seq(.71, .745, 3, s => M(s, -.74)).forEach((q, i) => i ? X.lineTo(...q) : X.moveTo(...q)); X.stroke();
  { const q = M(.235, .40); X.fillStyle = 'rgba(224,122,92,.55)'; X.beginPath(); X.ellipse(q[0], q[1], 23, 14, 0, 0, 7); X.fill(); } X.restore();
  // cola: dos lóbulos que siguen a la espina y se quedan atrás (c)
  { const e = sp[Math.round(.93 * NS)], t = e[2] + (o.c || 0) * .7, R = (a, r) => [e[0] + Math.cos(t + a) * r, e[1] + Math.sin(t + a) * r], c2 = (o.c || 0) * .5;
    const P = [R(-1.25, 20), R(-.85, 62), R(-.80 + c2, 128), R(-.62 + c2, 150), R(-.40 + c2, 112), R(-.06, 66), R(.40 + c2, 108), R(.62 + c2, 146), R(.82 + c2, 124), R(.88, 60), R(1.25, 20), R(3.14, 16)], p = sua(P); trazo(p, FIN(R(0, 0), R(0, 130)));
    rayos(p, [-.74, -.56, -.40, -.2, .2, .40, .56, .74].map(a => [R(a * .8, 34), R(a + c2, 150)])); }
  // agalla
  X.strokeStyle = INK; X.lineWidth = LW * .72; X.beginPath(); seq(-.62, .72, 14, v => M(.335 + .045 * (1 - v * v) + .012 * (o.m || 0), v)).forEach((q, i) => i ? X.lineTo(...q) : X.moveTo(...q)); X.stroke();
  // aleta de la mano (colea), por delante
  { const q = M(.43, .30), a = .42 + .62 * Math.sin(o.al || 0), R = (t, r) => [q[0] + Math.cos(a + t) * r, q[1] + Math.sin(a + t) * r], p = sua([R(-2.2, 12), R(-.62, 36), R(-.36, 82), R(-.02, 96), R(.34, 84), R(.66, 38), R(2.2, 12)]); trazo(p, FIN(q, R(0, 92)), LW * .85); rayos(p, [-.3, -.1, .1, .3].map(t => [R(t, 24), R(t, 92)])); }
  // boca: labios gordos que hacen «glup»
  { const m = o.m || 0, ce = o.ce || 0, q = M(.012, .20), op = 7 + 25 * m, lab = (yy, s) => { const p = new Path2D(); p.ellipse(q[0] - 5 + 3 * m, q[1] + yy, 24 - 3 * m, 12.5, s, 0, 7); X.fillStyle = '#d98872'; X.fill(p); X.strokeStyle = INK; X.lineWidth = LW * .8; X.stroke(p); X.strokeStyle = 'rgba(255,224,206,.8)'; X.lineWidth = LW * .4; X.beginPath(); X.moveTo(q[0] - 15, q[1] + yy - 4); X.lineTo(q[0] - 3, q[1] + yy - 6); X.stroke(); };
    if (m > .08) { X.beginPath(); X.ellipse(q[0] - 2, q[1], 19, op + 4, 0, 0, 7); X.fillStyle = '#4a1f1c'; X.fill(); X.strokeStyle = INK; X.lineWidth = LW * .7; X.stroke(); } lab(-op + (ce > .3 ? 1 : 0), -.22 - .25 * m); lab(op, .20 + .25 * m);
    X.strokeStyle = INK; X.lineWidth = LW * .6; X.beginPath(); X.moveTo(q[0] + 19, q[1] - 2); X.quadraticCurveTo(q[0] + 30, q[1] + 2 + 12 * ce, q[0] + 32, q[1] - 4 + 20 * ce); X.stroke(); }
  ojo(E1[0], E1[1], 37 + 5 * as, true);
  if (o.taza) { const q = M(.17, -1.02);   // la taza rota del capitán, puesta de casco
    X.save(); X.translate(q[0] + 8, q[1] - 16 + (o.tz || 0)); X.rotate(-.10 - (o.ang || 0) * .45 + (o.tr || 0)); X.scale(1.05, 1.05); const p = new Path2D('M-58,18 L-40,30 L-26,16 L-8,32 L10,18 L28,31 L42,17 L58,20 C58,-44 42,-84 0,-84 C-42,-84 -58,-44 -58,18Z');
    const asa = new Path2D('M50,-14 C104,-18 100,-70 40,-62'); X.strokeStyle = INK; X.lineWidth = 31; X.stroke(asa); X.strokeStyle = '#ece3cf'; X.lineWidth = 14; X.stroke(asa); X.lineWidth = 10; X.fillStyle = '#ece3cf'; X.fill(p); X.save(); X.clip(p); X.fillStyle = '#5a6b82'; X.fillRect(-70, -18, 140, 19); X.fillStyle = 'rgba(90,60,40,.22)'; X.fillRect(18, -90, 60, 130); X.fillStyle = 'rgba(255,255,255,.85)'; X.fillRect(-42, -66, 11, 44); X.restore(); X.strokeStyle = INK; X.stroke(p);
    X.lineWidth = 5; X.beginPath(); X.moveTo(-6, 28); X.lineTo(4, 4); X.lineTo(-8, -14); X.lineTo(6, -36); X.stroke(); X.beginPath(); X.ellipse(0, -84, 30, 9, 0, 0, 7); X.fillStyle = '#d8ccb2'; X.fill(); X.lineWidth = 8; X.stroke(); X.restore(); }
  X.restore(); };
