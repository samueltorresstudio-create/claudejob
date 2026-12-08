// acting.js — ACTUACIÓN de los personajes .99 (pjT): brazos con codo (IK de 2 huesos, «manguera» que se estira), manos con forma,
// objetos en la mano, biblioteca de POSES con nombre y secuencias por palabra con anticipación, exageración y asentamiento.
// Uso: o.arms = ACT.arms(o, poseOrBlend) — o mejor: Object.assign(o, ACT.play(track, t, base)) donde track = [[t0, 'pose', {opc}], …].
// Coordenadas: las del dibujo (1190×2100), dentro del grupo del cuerpo (las piernas ya están descontadas: hombros ≈ y 1270, cabeza c=(590,775) r=375).
window.ACT = (() => {
  const TK = '#1e1313';
  const lerp = (a, b, k) => a + (b - a) * k, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const backOut = k => { const s = 1.6; k -= 1; return k * k * ((s + 1) * k + s) + 1; };       // exagera y vuelve (asentamiento)
  const eIO = k => k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
  const P = (x, y) => [x, y];
  // ---------- IK de dos huesos: hombro s, mano h; si no llega, el brazo se estira recto (estilo manguera, como las referencias) ----------
  function elbow(s, h, U, L, out) {
    const dx = h[0] - s[0], dy = h[1] - s[1], d = Math.hypot(dx, dy) || 1;
    if (d >= U + L - 1) return null;
    const a = (U * U - L * L + d * d) / (2 * d), hh = Math.sqrt(Math.max(0, U * U - a * a)), ux = dx / d, uy = dy / d;
    const e1 = [s[0] + ux * a - uy * hh, s[1] + uy * a + ux * hh], e2 = [s[0] + ux * a + uy * hh, s[1] + uy * a - ux * hh];
    // «out»: el codo hacia fuera del cuerpo (lejos de x=595) salvo que se pida dentro; out = 'down' → el más bajo
    if (out === 'down') return e1[1] > e2[1] ? e1 : e2;
    if (out === 'up') return e1[1] < e2[1] ? e1 : e2;
    const far = Math.abs(e1[0] - 595) > Math.abs(e2[0] - 595) ? e1 : e2, near = far === e1 ? e2 : e1;
    return out === 'in' ? near : far;
  }
  // ---------- manos ----------
  function hand(h, dir, kind, glove, sc = 1) {
    const [x, y] = h, a = Math.atan2(dir[1], dir[0]) * 180 / Math.PI, col = glove || '#261717', r = 52 * sc;
    const fing = (ang, len, w = 20) => `<path d="M0,0 L${(len * sc).toFixed(0)},0" transform="rotate(${ang})" stroke="${col}" stroke-width="${w * sc}" stroke-linecap="round"/>`;
    let s = '';
    if (kind === 'point') s += fing(0, 120, 26);
    else if (kind === 'two') s += fing(-16, 120, 24) + fing(16, 120, 24);
    else if (kind === 'thumb') s += `<g transform="rotate(${-a - 90})">${fing(0, 0)}<path d="M0,0 L0,${-80 * sc}" stroke="${col}" stroke-width="${22 * sc}" stroke-linecap="round"/></g>`;
    else if (kind === 'open') s += [-50, -18, 14, 46].map(g => fing(g, 62, 16)).join('');
    const ring = glove ? `stroke="${TK}" stroke-width="12"` : '';
    return `<g data-hand="1" transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${a.toFixed(1)})">${s}<circle r="${r}" fill="${col}" ${ring}/>${glove ? `<path d="M-26,-14 A30,30 0 0 1 6,-30" stroke="#fff" stroke-width="8" fill="none" opacity=".7" stroke-linecap="round"/>` : ''}</g>`;
  }
  // ---------- objetos en la mano (se dibujan delante, orientados con el antebrazo) ----------
  const PROP = {
    vr: (s) => `<g transform="scale(${s})"><rect x="-120" y="-62" width="240" height="124" rx="34" fill="#22222c" stroke="${TK}" stroke-width="12"/><rect x="-96" y="-40" width="192" height="80" rx="22" fill="#5ad8ff"/><path d="M-80,-18 L-20,-36" stroke="#fff" stroke-width="10" opacity=".7" stroke-linecap="round"/><circle cx="96" cy="-50" r="10" fill="#4aff9a"/><path d="M-120,0 C-170,-30 -170,-80 -120,-100" stroke="#3a3a48" stroke-width="18" fill="none" stroke-linecap="round"/></g>`,
    phone: (s) => `<g transform="scale(${s}) rotate(-90)"><rect x="-38" y="-74" width="76" height="148" rx="14" fill="#1b1720" stroke="${TK}" stroke-width="9"/><rect x="-28" y="-60" width="56" height="112" rx="6" fill="#6ab0ff"/></g>`,
    chalk: (s) => `<g transform="scale(${s})"><rect x="-8" y="-60" width="22" height="74" rx="6" fill="#f6f2e4" stroke="${TK}" stroke-width="6" transform="rotate(30)"/></g>`,
    bills: (s) => `<g transform="scale(${s})">${[0, 1, 2].map(i => `<rect x="${-70 + i * 8}" y="${-40 - i * 10}" width="140" height="74" rx="8" fill="#7ac07a" stroke="${TK}" stroke-width="8" transform="rotate(${-10 + i * 8})"/><circle cx="${i * 8}" cy="${-3 - i * 10}" r="18" fill="#4a904a"/>`).join('')}</g>`,
    bottle: (s) => `<g transform="scale(${s})"><rect x="-50" y="-90" width="100" height="160" rx="22" fill="#f2a83a" stroke="${TK}" stroke-width="10"/><rect x="-36" y="-122" width="72" height="40" rx="8" fill="#f4f0e6" stroke="${TK}" stroke-width="9"/><ellipse cx="0" cy="-6" rx="30" ry="16" fill="#fff" stroke="${TK}" stroke-width="6" transform="rotate(-30)"/><path d="M-15,8 L15,-20" stroke="${TK}" stroke-width="5"/></g>`,
    popcorn: (s) => `<g transform="scale(${s})"><path d="M-80,-60 L80,-60 L60,120 L-60,120Z" fill="#fff" stroke="${TK}" stroke-width="10" stroke-linejoin="round"/>${[-50, -10, 30].map(x => `<path d="M${x},-58 L${x + 18},118" stroke="#d8342c" stroke-width="20"/>`).join('')}${[-60, -30, 0, 30, 60, -45, -15, 15, 45].map((x, i) => `<circle cx="${x}" cy="${-70 - (i > 4 ? 26 : 0)}" r="24" fill="#fff6d0" stroke="${TK}" stroke-width="6"/>`).join('')}</g>`,
    sack: (s) => `<g transform="scale(${s}) translate(150,-40) rotate(-18)"><path d="M-170,-110 C-120,-150 120,-150 170,-110 C196,-40 196,40 170,110 C120,150 -120,150 -170,110 C-196,40 -196,-40 -170,-110Z" fill="#dcc492" stroke="${TK}" stroke-width="12"/><rect x="-130" y="-50" width="260" height="100" rx="10" fill="#7a1a24" stroke="#e8c040" stroke-width="7"/><text x="0" y="16" text-anchor="middle" font-family="Inter" font-weight="900" font-size="52" fill="#f4e6c0">PIENSO</text></g>`,
    baton: (s) => `<g transform="scale(${s})"><path d="M0,0 L120,0" stroke="#f6f2e4" stroke-width="16" stroke-linecap="round"/><path d="M0,0 L120,0" stroke="${TK}" stroke-width="26" stroke-linecap="round" opacity="0"/></g>`,
  };
  function prop(kind, h, dir, sc = 1, rot = 0) { if (!PROP[kind]) return ''; const a = Math.atan2(dir[1], dir[0]) * 180 / Math.PI;
    const keep = kind === 'vr' || kind === 'bills' || kind === 'bottle' || kind === 'popcorn' || kind === 'sack';   // objetos que no giran con el brazo
    return `<g transform="translate(${h[0].toFixed(1)},${h[1].toFixed(1)}) rotate(${(keep ? rot : a + rot).toFixed(1)})">${PROP[kind](sc)}</g>`; }
  // ---------- dibujar un brazo: hombro → codo → mano (polilínea con junta redonda) ----------
  function drawArm(sh, A, o) { const U = o.armU || 285, L = o.armL2 || 285, h = A.h, e = elbow(sh, h, U, L, A.out);
    const w = o.armW || 26, d = e ? `M${sh[0]},${sh[1]} Q${e[0].toFixed(1)},${e[1].toFixed(1)} ${h[0].toFixed(1)},${h[1].toFixed(1)}` : `M${sh[0]},${sh[1]} L${h[0].toFixed(1)},${h[1].toFixed(1)}`;
    const e2 = e ? [2 * e[0] - (sh[0] + h[0]) / 2, 2 * e[1] - (sh[1] + h[1]) / 2] : null;   // control de la cuadrática para que la curva PASE por el codo
    const path = e ? `M${sh[0]},${sh[1]} Q${e2[0].toFixed(1)},${e2[1].toFixed(1)} ${h[0].toFixed(1)},${h[1].toFixed(1)}` : d;
    const dir = e ? [h[0] - e[0], h[1] - e[1]] : [h[0] - sh[0], h[1] - sh[1]];
    const sleeve = o.sleeve ? `<path d="${path}" stroke="${o.sleeve}" stroke-width="${w + 18}" fill="none" stroke-linecap="round" stroke-dasharray="${(U * .55).toFixed(0)} 4000"/>` : '';
    return `<path d="${path}" stroke="#261717" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>${sleeve}${A.prop ? prop(A.prop, h, dir, A.ps || 1, A.pr || 0) : ''}${hand(h, dir, A.hand, o.gloves, A.hs || 1)}`; }
  // hombros del personaje (del inicio de su armL/armR por defecto)
  const shoulder = (path, def) => { if (!path) return def; const n = path.match(/-?\d+(?:\.\d+)?/g); return n ? [+n[0], +n[1]] : def; };

  // ---------- POSES: posición de la mano RELATIVA al hombro (dx hacia fuera del cuerpo, dy hacia abajo) + cuerpo ----------
  // L y R se espejan solos (dx > 0 = hacia fuera). hand: fist|point|two|thumb|open; front: el brazo va DELANTE del cuerpo; out: codo fuera/dentro/abajo/arriba
  const POSES = {
    reposo:        { L: { d: [-10, 470] }, R: { d: [-10, 470] } },
    jarras:        { L: { d: [-40, 280], out: 'out' }, R: { d: [-40, 280], out: 'out' }, body: { sq: .02 } },
    brazosArriba:  { L: { d: [110, -560], hand: 'open' }, R: { d: [110, -560], hand: 'open' }, body: { sq: -.05, head: [0, -10, 0] } },
    brazosArribaGrito: { L: { d: [300, -470], hand: 'open' }, R: { d: [300, -470], hand: 'open' }, body: { sq: -.04 } },
    señala:        { L: { d: [-10, 470] }, R: { d: [520, -120], hand: 'point' }, body: { lean: -3 } },
    señalaSien:    { L: { d: [-10, 470] }, R: { d: [40, -470], hand: 'point', out: 'out' }, body: { head: [0, 0, -4] } },
    barbilla:      { L: { d: [-200, 260], front: 1, out: 'down' }, R: { d: [-230, -150], front: 1, out: 'down' }, body: { head: [0, 6, 4] } },
    rascaCabeza:   { L: { d: [-10, 470] }, R: { d: [-20, -640], hand: 'open', out: 'out' }, body: { head: [0, 0, 7] } },
    manoOreja:     { L: { d: [-10, 470] }, R: { d: [40, -440], out: 'out', prop: 'phone', ps: 1.5, front: 1 }, body: { head: [0, 0, 6] } },
    cruzado:       { L: { d: [-420, 170], front: 1, out: 'down' }, R: { d: [-400, 150], front: 1, out: 'down' }, body: { lean: 2 } },
    encoge:        { L: { d: [180, 220], hand: 'open', out: 'down' }, R: { d: [180, 220], hand: 'open', out: 'down' }, body: { sq: .05, head: [0, 30, -6] } },
    encorvado:     { L: { d: [40, 520] }, R: { d: [40, 520] }, body: { lean: 9, sq: .07, head: [0, 30, 0] } },
    niega:         { L: { d: [-10, 470] }, R: { d: [120, -330], hand: 'point', out: 'down' } },
    dos:           { L: { d: [-10, 470] }, R: { d: [250, -300], hand: 'two', out: 'down', hs: 1.3 } },
    pulgar:        { L: { d: [-10, 470] }, R: { d: [230, -160], hand: 'thumb', out: 'down' } },
    tapaBoca:      { L: { d: [-10, 470] }, R: { d: [-240, -210], hand: 'open', front: 1, out: 'down' } },
    risaAtras:     { L: { d: [-60, 300], front: 1 }, R: { d: [150, -600], out: 'out' }, body: { lean: -9, head: [0, -24, -12], sq: -.04 } },
    tripaRisa:     { L: { d: [-200, 290], hand: 'open', front: 1, out: 'down' }, R: { d: [-200, 300], hand: 'open', front: 1, out: 'down' }, body: { lean: 12, sq: .08, head: [0, 40, 6] } },
    cargaHombro:   { L: { d: [-10, 470] }, R: { d: [60, -200], out: 'down', prop: 'sack', ps: 1.5, front: 1 }, body: { lean: 6, sq: .05 } },
    cargaDos:      { L: { d: [-150, 260], front: 1, out: 'down' }, R: { d: [-150, 260], front: 1, out: 'down' }, body: { lean: -4 } },
    escribe:       { L: { d: [-10, 470] }, R: { d: [420, -260], out: 'down', prop: 'chalk', ps: 2.6 }, body: { lean: -4 } },
    golpea:        { L: { d: [-10, 470] }, R: { d: [470, -180], hand: 'point', out: 'down' }, body: { lean: -6 } },
    calientaManos: { L: { d: [-150, 160], hand: 'open', front: 1, out: 'down' }, R: { d: [-150, 160], hand: 'open', front: 1, out: 'down' }, body: { lean: -6, sq: .03 } },
    dirige:        { L: { d: [180, -200], hand: 'open', out: 'down' }, R: { d: [260, -420], out: 'down', prop: 'chalk', ps: 2.6 }, body: { head: [0, -8, -5] } },
    empuja:        { L: { d: [480, -40], hand: 'open' }, R: { d: [-10, 470] }, body: { lean: 6, head: [0, 0, 8] } },
    paga:          { L: { d: [-10, 470] }, R: { d: [380, 120], hand: 'open', out: 'up', prop: 'bills', ps: 1.7 }, body: { lean: -8 } },
    saluda:        { L: { d: [-10, 470] }, R: { d: [300, -500], hand: 'open' } },
    levanta:       { L: { d: [-10, 470] }, R: { d: [180, -560], out: 'out', prop: 'vr', ps: .9 }, body: { head: [0, -10, -6] } },
    ofrece:        { L: { d: [300, 180], hand: 'open', out: 'down' }, R: { d: [300, 180], hand: 'open', out: 'down' }, body: { lean: -5 } },
  };
  // pose → brazos absolutos (con los hombros del personaje)
  function resolve(o, pose) { const p = typeof pose === 'string' ? POSES[pose] : pose; if (!p) return null;
    const sL = shoulder(o.armL, [305, 1260]), sR = shoulder(o.armR, [888, 1270]), side = (sd, A, s) => A && ({ h: [s[0] + (sd < 0 ? -A.d[0] : A.d[0]), s[1] + A.d[1]], hand: A.hand || 'fist', front: !!A.front, out: A.out || 'out', prop: A.prop, ps: A.ps, pr: A.pr, hs: A.hs });
    return { L: side(-1, p.L, sL), R: side(1, p.R, sR), body: Object.assign({ lean: 0, sq: 0, head: [0, 0, 0] }, p.body || {}) }; }
  // mezcla de dos poses resueltas (k puede pasar de 1 por el backOut → exageración)
  function mix(A, B, k) { if (!A) return B; const arm = (a, b) => b && ({ h: [lerp(a.h[0], b.h[0], k), lerp(a.h[1], b.h[1], k)], hand: k < .5 ? a.hand : b.hand, front: k < .5 ? a.front : b.front, out: b.out, prop: b.prop || (k < .3 ? a.prop : undefined), ps: b.ps, pr: b.pr, hs: b.hs });
    return { L: arm(A.L, B.L), R: arm(A.R, B.R), body: { lean: lerp(A.body.lean, B.body.lean, k), sq: lerp(A.body.sq, B.body.sq, k), head: A.body.head.map((v, i) => lerp(v, B.body.head[i], k)) } }; }
  // sobreescribe una mano de una pose resuelta: {R: {h:[x,y]}} (para alcanzar un punto concreto, p. ej. la cara de la vaca)
  // track: [[t0, pose, {dur, wig (amplitud de meneo px), wigF (Hz), jump (px), R:{…}, L:{…}}], …]; a cada clave se llega en `dur` s con exageración.
  function play(o, track, t) {
    let cur = null;
    for (let i = 0; i < track.length; i++) { const [t0, pose, op = {}] = track[i]; if (t < t0 && i > 0) break;
      const dur = op.dur ?? .3, prev = cur || resolve(o, track[0][1]), nxt = resolve(o, pose);
      ['L', 'R'].forEach(sd => { if (op[sd] && nxt[sd]) Object.assign(nxt[sd], op[sd]); });
      const k = i === 0 ? 1 : clamp((t - t0) / dur), kk = k < 1 ? backOut(k) : 1;
      // anticipación: en los primeros 25 % la mano va un poco hacia atrás
      cur = mix(prev, nxt, k < .2 ? -.08 * (k / .2) : kk);
      cur._op = op; cur._k = k; cur._t0 = t0; }
    const op = cur._op || {};
    if (op.wig) { const f = op.wigF || 3, w = Math.sin((t - cur._t0) * f * Math.PI * 2) * op.wig;
      ['L', 'R'].forEach(sd => { if (cur[sd] && (op.wigSide ? op.wigSide === sd : true)) cur[sd].h = [cur[sd].h[0] + w, cur[sd].h[1] + (op.wigY ? Math.cos((t - cur._t0) * f * Math.PI * 2) * op.wigY : 0)]; }); }
    if (op.shake) cur.body.head = [cur.body.head[0] + Math.sin(t * 40) * op.shake, cur.body.head[1] + Math.abs(Math.sin(t * 22)) * op.shake * 2, cur.body.head[2] + Math.sin(t * 31) * op.shake * .4];
    const jump = op.jump ? Math.max(0, Math.sin(clamp((t - cur._t0) / (op.jumpT || .5)) * Math.PI)) * op.jump : 0;
    return { arms: { L: cur.L, R: cur.R }, lean: cur.body.lean, squash: cur.body.sq + (op.jump ? (jump > 0 ? -.06 : 0) : 0), head: cur.body.head, jump }; }
  return { POSES, resolve, play, drawArm, shoulder, hand, prop, elbow, backOut, PROP };   // PROP: cada proyecto puede añadir objetos (ACT.PROP.nombre = s => svg)
})();
