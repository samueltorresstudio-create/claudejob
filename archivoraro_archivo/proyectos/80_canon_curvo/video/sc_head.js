// 79 · «El Cine»: el granjero que le puso gafas de realidad virtual a sus vacas. Decorados de Blender (world79.js) + personajes .99 (pjt.js, models79*.js).
// Reglas (camara_animacion.md): cámara SIEMPRE en movimiento (máx. 1 s quieta), calculada desde los personajes (followcam.js) → nadie recortado;
// personajes vivos (life.js: parpadeo, mirada, cabeza, respiración, gestos, labial); vacas con cola, orejas, masticar y respirar; luz y color por emoción.
window.CFG = { capY: 1365, capSize: 92, transDur: .35, blurK: .4, antic: 0, blurChars: false, transDefault: 'cut', flash: false,
  trans: {} };
const norm = w => w.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
const EVS = {}; window.SCRIPT.forEach(l => { EVS[l.sc] = EVS[l.sc] || (() => ({})); });
const capWords = (sc, li) => { const L = window.SCRIPT.filter(l => l.sc === sc)[li]; return L ? L.cap.split(' ').map(w => norm(w.split('|')[0])) : []; };
const wt = (B, sc, li, word, nth = 0) => { const ws = capWords(sc, li); let c = 0; for (let i = 0; i < ws.length; i++) if (ws[i] === word) { if (c === nth) return B[li] ? B[li].w[i] : 0; c++; } return B[li] ? B[li].s : 0; };
const hs = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const S = {}, W = W2, PJ_LEGX = window.PJ_LEG ?? 380;
const seg = (t, a, b) => eIO(clamp((t - a) / Math.max(.001, b - a))), sOut = (t, a, b) => eOut(clamp((t - a) / Math.max(.001, b - a)));
const lin = (t, a, b) => clamp((t - a) / Math.max(.001, b - a));
// ---------- cámara: deriva de mano por encima de todo + ayudas para followcam ----------
{ const _sc = W2.setCam.bind(W2); W2.setCam = (p, l, f, fo, ap) => { const T = window.__T || 0, d = V3(Math.sin(T * 1.9) * .5 + Math.sin(T * 3.1) * .3, Math.sin(T * 2.3 + 1) * .5, 0).multiplyScalar(.006 * p.distanceTo(l) / 6);
  return _sc(p.clone().add(d), l.clone().add(d.multiplyScalar(.4)), f, fo, ap); }; }
const cam = (p, l, f = 40, ap = .0005, fo = null) => W.setCam(p, l, f, fo, ap);
const A2V = a => V3(a[0], a[1], a[2]);
const camC = (c, ap = .0005) => cam(A2V(c.pos), A2V(c.look), c.fov, ap);
const camMix = (ca, cb, k, ap = .0005) => cam(A2V(ca.pos).lerp(A2V(cb.pos), k), A2V(ca.look).lerp(A2V(cb.look), k), ca.fov + (cb.fov - ca.fov) * k, ap);
const camMixA = (A, B2, k) => ({ pos: A.pos.map((v, i) => v + (B2.pos[i] - v) * k), look: A.look.map((v, i) => v + (B2.look[i] - v) * k), fov: A.fov + (B2.fov - A.fov) * k });
const camK = (k, p0, l0, f0, p1, l1, f1, ap = .0005) => cam(V3(...p0).lerp(V3(...p1), k), V3(...l0).lerp(V3(...l1), k), f0 + (f1 - f0) * k, ap);
// sujetos para followcam: persona (h ≈ 1,75; w ≈ .3h) y vaca de frente (dibujo h 2.0 → altura real visible ≈ 1,55 m; ancho con orejas ≈ .5)
const P_ = (x, z, h = 1.75, w = .56, y = 0) => ({ x, y, z, h, w: w * .7 });   // medido: cuerpo+brazos ≈ ±0,35 m; con objeto en la mano ≈ ±0,5 m
const C_ = (x, z) => ({ x, y: 0, z, h: 1.42, w: .52 });
const O_ = (x, y, z, h, w) => ({ x, y, z, h: h / 1.12, w });             // objeto (pizarra, tele): h = alto real
// ---------- luz de contorno y tinte por ambiente (filtro por personaje; el volteo va dentro del grupo con filtro) ----------
const TINT = { establo: '.95 0 0 0 .01  0 .96 0 0 .01  0 0 .98 0 .02  0 0 0 1 0', establo27: '1.04 0 0 0 .04  0 .98 0 0 .01  0 0 .8 0 0  0 0 0 1 0', noche: '.78 0 0 0 0  0 .82 0 0 .01  0 0 .95 0 .03  0 0 0 1 0',
  nieve: '.94 0 0 0 .01  0 .96 0 0 .01  0 0 1.0 0 .02  0 0 0 1 0', prado: '.95 0 0 0 .02  0 .96 0 0 .02  0 0 .92 0 .01  0 0 0 1 0', sueno: '1.0 0 0 0 .04  0 .95 0 0 .02  0 0 .84 0 0  0 0 0 1 0',
  vecino: '1.0 0 0 0 .03  0 .93 0 0 .01  0 0 .84 0 0  0 0 0 1 0', tienda: '1.0 0 0 0 .02  0 .97 0 0 .01  0 0 .92 0 0  0 0 0 1 0' };
const RIM = { establo: ['#e8f0ff', 1, .7, '#ffd08a', .3], establo27: ['#ffe0a8', 1, .85, '#8ab0ff', .3], nieve: ['#e8f0ff', -1, .6, '#ffb070', .3], prado: ['#fff4d0', -1, .5, '#a8d0ff', .3],
  sueno: ['#ffe0a0', 1, .8, '#ffffff', .2], vecino: ['#ffa860', 1, .9, '#9ab8ff', .3], tienda: ['#ffe8c0', -1, .6, '#c8d8ff', .3] };
let MOOD = 'establo', PJN = 0, SITE = 'barn';
['vecinoMal', 'vecinoFrio'].forEach(k => { TINT[k] = TINT.vecino; RIM[k] = k === 'vecinoFrio' ? ['#9ab8ff', -1, .8, '#3cf0b0', .4] : RIM.vecino; });
// límites de cada sala para la cámara (dentro de las paredes)
const BOX = { barn: [-6.8, 6.8, -5.7, 5.8], vbarn: [4994.0, 5006.0, -5.7, 3.9], shop: [5996.0, 6004.0, -3.1, 3.7], long: [3993.5, 4006.5, -38, 6] };
const SH = (fn, t, T, a, b, o = {}) => FC.shot(fn, t, T, a, b, Object.assign({ box: BOX[SITE] }, o));
const FR = (subs, o = {}) => FC.frame(subs, Object.assign({ box: BOX[SITE] }, o));
// máquina de estados por plano (PLAN_v3): pizarra del Cine, letrero DÍA, cajas, estufa
const ST = { p01: [22, 0], p02: [22, 0], p03: [22, 0], p04: [22, 0], p05: [22, 0], p06: [22, 0], p07: [22, 0], p08: [22, 0], p09: [22, 0], p10: [22, 0], p11: [22, 0], p12: [22, 0], p13: [22, 0],
  p14: [22, 1], p15: [22, 1], p16: [24, 5], p17: [27, 10], p18: [27, 10], p19: [27, 10], p20: [27, 10], p21: [27, 10], p22: [27, 10], p23: [27, 10], p24: [27, 10], p25: [27, 10], p26: [27, 10], p27: [27, 10] };
function setup(T, site, mood) { SITE = site; W.setTime(T); W.site(site); W.setMood(mood); MOOD = mood; PJN = 0; const st = ST[CUR] || [22, 0]; W.setChalk(st[0]); W.setDay(st[1]); W.showBoxes(0); W.stove(1); }
let CUR = '';
const SHO = {}; ['granjero2d', 'vecino2d', 'abuelo2d', 'tendero2d'].forEach(fn => { const f = window[fn]; if (!f) return; const src = f.toString(), mL = src.match(/armL: [^']*'(M[\d.]+,[\d.]+)/), mR = src.match(/armR: [^']*'(M[\d.]+,[\d.]+)/); SHO[fn] = { armL: mL ? mL[1] : null, armR: mR ? mR[1] : null }; });
// vida de las vacas: masticar, cola, orejas, respiración, parpadeo, visor que se mueve
function cowLife(T, seed, o = {}) { const still = o.still; const per = 3 + (seed % 3) * .7, ph = (T + seed * 1.3) % per;
  return Object.assign({ chew: still ? 0 : Math.sin(T * 5.2 + seed) * .9, tail: still ? 0 : Math.sin(T * 1.4 + seed * 2) * 16 + Math.sin(T * 3.1 + seed) * 5, earL: still ? 0 : Math.sin(T * .9 + seed) * 7 + (ph < .25 ? 14 : 0),
    earR: still ? 0 : Math.sin(T * 1.1 + seed * 3) * 7, breath: (Math.sin(T * 1.6 + seed) + 1) / 2, blink: (T + seed * .7) % 3.7 < .14 ? 1 : 0, screen: T * 1.4 + seed }, o); }
// personaje en el 3D: pies en F, altura del dibujo h; op: { o: opciones del modelo, life: {seed, words|talk, walk, look, gest}, cow: {…}, flip, op }
function pj(fn, F, face, h = 1.75, op = {}) { const a = W.proj(F), b = W.proj(V3(F.x, F.y + h, F.z)); if (!a.ok || a.d < .4 || Math.abs(a.y - b.y) > 7000) return [F, ''];
  const s = (a.y - b.y) / (1700 + PJ_LEGX), i = PJN++, T = window.__T || 0;
  if (op.crowd) { const hw = 470 * s, inside = Math.min(a.x - hw, 1080 - a.x - hw); if (inside < 0) { op.op = Math.max(0, 1 + inside / 140); if (op.op <= 0) return [F, '']; } }
  if (!(op.crowd && op.op < 1)) (window.__PJ = window.__PJ || []).push({ fn, face, x: a.x, y: a.y, h: (a.y - b.y) * (fn === 'vaca2d' ? .78 / 1.12 : 1), pt: !!(op.o && (op.o.hold || op.o.slap)), d: a.d });
  let o = Object.assign({ face, id: fn.slice(0, 3) + i }, op.o || {});
  if (fn === 'vaca2d') o = Object.assign(cowLife(T, op.seed ?? i, op.cow || {}), o);
  else if (op.life !== false) { const L = LIFE.of(T, (op.life || {}).seed ?? i, op.life || {}); const lo = L.o; if (o.hold || o.saco || o.slap) delete lo.armA; o = Object.assign({}, lo, o); if (L.walk) o.walk = L.walk; }
  if (op.walk) o.walk = op.walk;
  // v2 · actuación: op.act = [[t, pose, {…}], …] con op.at = tiempo de la escena; op.faces = [[t, cara], …]
  if (op.faces) { let fc = op.faces[0][1]; op.faces.forEach(([tt, ff]) => { if ((op.at ?? 0) >= tt) fc = ff; }); o.face = fc; }
  if (op.act && window.ACT) { const A = ACT.play(SHO[fn] || {}, op.act, op.at ?? 0); o.arms = A.arms; o.lean = (o.lean || 0) + A.lean; o.squash = A.squash; o.jump = A.jump;
    const lh = o.head || [0, 0, 0]; o.head = [lh[0] * .3 + A.head[0], lh[1] * .3 + A.head[1], lh[2] * .3 + A.head[2]]; delete o.armA; }
  { const isCow = fn === 'vaca2d', up = !isCow, mir = x => op.flip ? 1190 - x : x, hc = isCow ? scr(F, h, 595, 900, false) : scr(F, h, mir(590), 775 + (o.head ? o.head[1] : 0));
    const hands = o.arms ? ['L', 'R'].filter(k => o.arms[k]).map(k => { const q = scr(F, h, mir(o.arms[k].h[0]), o.arms[k].h[1] - (o.jump || 0)); return [Math.round(q.x), Math.round(q.y - (o.jump || 0) * q.s)]; }) : [];
    // handsX: la mano donde de verdad se dibuja (con inclinación, aplastamiento, respiración, salto y paso), para agarrar objetos 3D sin que floten
    const handsX = o.arms && !isCow ? ['L', 'R'].filter(k => o.arms[k]).map(k => { const W8 = o.walk, wa = W8 ? (W8.amp ?? 1) : 0, wph = W8 ? W8.ph : 0, BOBx = -wa * 26 * Math.abs(Math.sin(wph)), SW = wa * 2.2 * Math.sin(wph);
      let x = o.arms[k].h[0], y = o.arms[k].h[1]; y = 2000 + (y - 2000) * (1 + (o.breath || 0)); const an = (SW + (o.lean || 0)) * Math.PI / 180, dx = x - 595, dy = y - 2000; x = 595 + dx * Math.cos(an) - dy * Math.sin(an); y = 2000 + dx * Math.sin(an) + dy * Math.cos(an);
      y += -(o.legX ?? (window.PJ_LEG ?? 380)) + BOBx; const SQ = o.squash || 0; x = 595 + (x - 595) * (1 + SQ * .6); y = 2100 + (y - 2100) * (1 - SQ) - (o.jump || 0); const q = scr(F, h, mir(x), y, false); return [Math.round(q.x), Math.round(q.y)]; }) : null;
    const hw = (isCow ? (o.q34 ? 640 : 470) : 330) * s, hy = Math.round(hc.y - (o.jump || 0) * hc.s), hr = Math.round((isCow ? 330 : 375) * hc.s);
    (window.__PJ2 = window.__PJ2 || []).push({ fn, head: [Math.round(hc.x), hy, hr], hands, handsX, crowd: !!op.crowd, bg: !!op.bg, parcial: !!op.parcial, d: +a.d.toFixed(2), box: [Math.round(a.x - hw), hy - hr, Math.round(a.x + hw), Math.round(a.y)] }); }
  // contorno con grosor casi constante en pantalla (≈ OL_PX px el contorno de la cabeza, que mide 20 unidades) y más tenue en las escenas oscuras
  const olM = (window.OL_MOOD || {})[MOOD] || [1, null], olf = window.OL_PX ? Math.min(1.6, Math.max(.22, window.OL_PX / (20 * s))) * olM[0] : 1;
  window.OLK = olf; const svg = olFix(window[fn](o), olf, olM[1]), fl = op.flip ? 'translate(1190,0) scale(-1,1)' : ''; window.OLK = 1;
  const [rc, rs, ra, bc, ba] = RIM[MOOD] || RIM.establo, k = 1 / s, dx = (rs * 11 * k * .9).toFixed(1), dy = (-6 * k * .9).toFixed(1);
  return [F, `<defs><filter id="rf${CUR}${i}" x="${o.q34 ? -75 : -15}%" y="-15%" width="${o.q34 ? 250 : 130}%" height="130%" color-interpolation-filters="sRGB"><feColorMatrix in="SourceGraphic" type="matrix" values="${TINT[MOOD] || TINT.establo}" result="t"/>
    <feOffset in="SourceAlpha" dx="${dx}" dy="${dy}" result="o1"/><feComposite in="SourceAlpha" in2="o1" operator="out" result="e1"/><feGaussianBlur in="e1" stdDeviation="${(1.8 * k).toFixed(1)}" result="b1"/><feFlood flood-color="${rc}" flood-opacity="${ra}"/><feComposite in2="b1" operator="in" result="r1"/><feComposite in="r1" in2="SourceAlpha" operator="in" result="r2"/>
    <feOffset in="SourceAlpha" dx="${(-dx * .8).toFixed(1)}" dy="${dy}" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="e2"/><feGaussianBlur in="e2" stdDeviation="${(1.5 * k).toFixed(1)}" result="b2"/><feFlood flood-color="${bc}" flood-opacity="${ba}"/><feComposite in2="b2" operator="in" result="k1"/><feComposite in="k1" in2="SourceAlpha" operator="in" result="k2"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="${(7 * k).toFixed(1)}" result="hb"/><feOffset in="hb" dy="${(3 * k).toFixed(1)}" result="hb2"/><feFlood flood-color="#000" flood-opacity=".26"/><feComposite in2="hb2" operator="in" result="halo"/>
    <feMerge><feMergeNode in="halo"/><feMergeNode in="t"/><feMergeNode in="r2"/><feMergeNode in="k2"/></feMerge></filter><filter id="wb${CUR}${i}" x="-4%" y="-4%" width="108%" height="108%"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="${(Math.floor((window.__T || 0) * 8) * 7 + i) % 997}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="${window.WOBBLE ?? 0}" xChannelSelector="R" yChannelSelector="G"/></filter></defs>
    <g transform="translate(${(a.x - 595 * s).toFixed(1)},${(a.y - 2100 * s).toFixed(1)}) scale(${s.toFixed(4)})" filter="url(#rf${CUR}${i})" ${op.op != null ? `opacity="${op.op}"` : ''}><g transform="${fl}"><g filter="url(#wb${CUR}${i})">${svg}</g></g></g>`]; }
const depth = L => L.filter(x => x && x[1]).map(([p, s]) => [W.camera.position.distanceTo(p), s]).sort((a, b) => b[0] - a[0]).map(x => x[1]).join('');
const HAZE = { establo: ['#a8bcd8', .14, '#d8e4f0', .06], establo27: ['#ffd8a0', .12, '#fff0d0', .08], nieve: ['#dfe8f5', .14, '#ffffff', .1], prado: ['#fff0c0', .1, '#cfe8ff', .1], sueno: ['#ffd090', .16, '#fff0d0', .1], vecino: ['#ff9a50', .12, '#ffd8a0', .06], tienda: ['#ffe8c0', .1, '#fff4e0', .06] };
function dust(n = 24) { let o = ''; const T = window.__T || 0; for (let i = 0; i < n; i++) { const x = (hs(i, 21) * 1080 + T * (8 + hs(i, 22) * 14) + Math.sin(T * .7 + i) * 20) % 1080, y = (hs(i, 23) * 1700 + 80 - T * (6 + hs(i, 24) * 10) + 1920) % 1920, r = 1.5 + hs(i, 25) * 2.5, a = .12 + hs(i, 26) * .25;
  o += `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${r.toFixed(1)}" fill="#fff6e0" opacity="${a.toFixed(2)}"/>`; } return o; }
const haze = () => { const [c1, a1, c2, a2] = HAZE[MOOD] || HAZE.establo; return `<defs><linearGradient id="hzG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c2}" stop-opacity="${a2}"/><stop offset=".55" stop-color="${c1}" stop-opacity="0"/><stop offset="1" stop-color="${c1}" stop-opacity="${a1}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#hzG)"/>`; };
const out = (L, extra = '', pre = '') => pre + depth(L) + extra;   // v2: sin niebla ni polvo encima (PLAN_v3: niebla 0 dentro)
const flash = (k, col = '#fff') => k > 0 && k < 1 ? `<rect width="1080" height="1920" fill="${col}" opacity="${(.9 * (1 - k)).toFixed(3)}"/>` : '';
const shake = (t, t0, amp = 8) => { const k = clamp((t - t0) / .35); return k > 0 && k < 1 ? `translate(${(Math.sin(t * 90) * amp * (1 - k)).toFixed(1)},${(Math.cos(t * 77) * amp * (1 - k)).toFixed(1)})` : ''; };
const notes = (t, n = 9) => { let o = ''; for (let i = 0; i < n; i++) { const ph = (t * .35 + hs(i, 31)) % 1, x = 120 + hs(i, 32) * 840 + Math.sin(t * 2 + i) * 30, y = 1500 - ph * 1200, a = Math.sin(ph * Math.PI) * .9, sc = .8 + hs(i, 33) * .6;
  o += `<g transform="translate(${x.toFixed(0)},${y.toFixed(0)}) scale(${sc.toFixed(2)}) rotate(${(Math.sin(t * 3 + i) * 12).toFixed(1)})" opacity="${a.toFixed(2)}"><path d="M0,0 L0,-90 L50,-104 L50,-14" stroke="#1e1418" stroke-width="16" fill="none" stroke-linejoin="round"/><path d="M0,0 L0,-90 L50,-104 L50,-14" stroke="#fff" stroke-width="7" fill="none" stroke-linejoin="round"/>
    <ellipse cx="-14" cy="2" rx="20" ry="15" fill="#fff" stroke="#1e1418" stroke-width="7" transform="rotate(-20,-14,2)"/><ellipse cx="36" cy="-12" rx="20" ry="15" fill="#fff" stroke="#1e1418" stroke-width="7" transform="rotate(-20,36,-12)"/></g>`; } return o; };
const glowAt = (p, k, col = '#d8f0ff') => { const a = W.proj(p); if (!a.ok || k <= 0) return ''; const r = 80 + k * 2400; return `<defs><radialGradient id="gwG"><stop offset="0" stop-color="#ffffff" stop-opacity="${Math.min(1, k * 1.4).toFixed(2)}"/><stop offset=".5" stop-color="${col}" stop-opacity="${Math.min(1, k * 1.2).toFixed(2)}"/><stop offset="1" stop-color="${col}" stop-opacity="0"/></radialGradient></defs><circle cx="${a.x.toFixed(0)}" cy="${a.y.toFixed(0)}" r="${r.toFixed(0)}" fill="url(#gwG)"/>`; };
const walkPh = (d, stride = .55) => ({ ph: d / stride * Math.PI, amp: 1 });

// ---------- ACCIONES (análisis de los 3 vídeos de 15 M: cada verbo se hace con el cuerpo y los objetos se mueven solos) ----------
// punto local del dibujo (1190×2100) → pantalla; brazos y cara suben LEG px salvo en la vaca
const scr = (F, h, lx, ly, up = true) => { const a = W.proj(F), b = W.proj(V3(F.x, F.y + h, F.z)); const s = (a.y - b.y) / (1700 + PJ_LEGX); return { x: a.x - 595 * s + lx * s, y: a.y - 2100 * s + (ly - (up ? PJ_LEGX : 0)) * s, s }; };
// desplazamiento del brazo (armA) para llevar la mano desde su sitio hasta un punto de la pantalla
const reach = (F, h, hand, P, k = 1) => { const H = scr(F, h, hand[0], hand[1]); return [k * (P.x - H.x) / H.s, k * (P.y - H.y) / H.s]; };
const HAND = { granjero2d: { L: [218, 1690], R: [964, 1690] }, vecino2d: { L: [398, 1690], R: [792, 1690] }, abuelo2d: { L: [324, 1690], R: [866, 1690] } };
const vrProp = (x, y, s, rot = 0) => `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${rot.toFixed(1)}) scale(${s.toFixed(4)})"><path d="M-240,-20 C-300,-80 -280,-140 -200,-150" stroke="#1a1a22" stroke-width="30" fill="none" stroke-linecap="round"/><rect x="-235" y="-110" width="470" height="220" rx="68" fill="#8a8a96" stroke="#1e1313" stroke-width="12"/><rect x="-223" y="-102" width="446" height="204" rx="60" fill="#2a2a36" stroke="#1e1313" stroke-width="12"/><rect x="-191" y="-70" width="382" height="140" rx="40" fill="#7ac8ff"/><path d="M-191,30 C-120,0 -20,16 60,0 C120,-10 160,4 191,14 L191,70 L-191,70Z" fill="#6ac04a"/><path d="M-170,-56 C-120,-70 -40,-72 0,-66" stroke="#fff" stroke-width="10" opacity=".55" fill="none" stroke-linecap="round"/><circle cx="196" cy="-86" r="9" fill="#5fe08a"/></g>`;
const handDot = (P, s) => `<circle cx="${P.x.toFixed(1)}" cy="${P.y.toFixed(1)}" r="${(48 * s).toFixed(1)}" fill="#261717" stroke="#1e1313" stroke-width="${(6 * s).toFixed(1)}"/>`;
// vaho en el frío: nubecitas que salen de la boca
const breath = (F, h, T, seed = 0, side = 1) => { let o = ''; for (let k = 0; k < 2; k++) { const ph = ((T + seed * .7) / 2.4 + k * .5) % 1; if (ph > .55) continue; const P = scr(F, h, 600 + side * (40 + ph * 300), 1030 - ph * 200), r = (36 + ph * 110) * P.s; o += `<circle cx="${P.x.toFixed(0)}" cy="${P.y.toFixed(0)}" r="${r.toFixed(1)}" fill="#ffffff" opacity="${(.5 * (1 - ph / .55)).toFixed(2)}"/>`; } return o; };
const sweat = (F, h, T, t0) => { const k = clamp((T - t0) / .9); if (k <= 0 || k >= 1) return ''; const P = scr(F, h, 900, 620 + k * 200); return `<path d="M0,-30 C14,-6 18,10 0,22 C-18,10 -14,-6 0,-30Z" transform="translate(${P.x.toFixed(0)},${P.y.toFixed(0)}) scale(${(P.s * 2.6).toFixed(3)})" fill="#9ad6ff" stroke="#1e1313" stroke-width="5" opacity="${(1 - k * .5).toFixed(2)}"/>`; };
const tears = (F, h, T) => { let o = ''; for (const sd of [-1, 1]) { const ph = (T * 1.8 + (sd > 0 ? .5 : 0)) % 1, P = scr(F, h, 595 + sd * (210 + ph * 140), 850 + ph * 240); o += `<ellipse cx="${P.x.toFixed(0)}" cy="${P.y.toFixed(0)}" rx="${(20 * P.s).toFixed(1)}" ry="${(28 * P.s).toFixed(1)}" fill="#9ad6ff" stroke="#1e1313" stroke-width="${(4 * P.s).toFixed(1)}" opacity="${(1 - ph).toFixed(2)}"/>`; } return o; };
const sparkle = (x, y, T, t0, n = 12, R = 300) => { const k = clamp((T - t0) / .9); if (k <= 0 || k >= 1) return ''; let o = ''; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + i * .3, r = R * eOut(k) * (.6 + .4 * hs(i, 7)); o += `<path d="M0,-18 L5,-5 L18,0 L5,5 L0,18 L-5,5 L-18,0 L-5,-5Z" transform="translate(${(x + Math.cos(a) * r).toFixed(0)},${(y + Math.sin(a) * r).toFixed(0)}) scale(${(1.8 * (1 - k) + .4).toFixed(2)})" fill="${i % 2 ? '#ffe45a' : '#ffffff'}" stroke="#1e1313" stroke-width="3" opacity="${(1 - k).toFixed(2)}"/>`; } return o; };
const hearts = (P, T, n = 3) => { let o = ''; for (let i = 0; i < n; i++) { const ph = (T * .6 + i / n) % 1, x = P.x + Math.sin(ph * 6 + i) * 30 + (i - 1) * 40, y = P.y - ph * 300, sc = (.8 + ph * .6) * P.s * 3; o += `<path d="M0,10 C-30,-14 -18,-40 0,-24 C18,-40 30,-14 0,10Z" transform="translate(${x.toFixed(0)},${y.toFixed(0)}) scale(${sc.toFixed(3)})" fill="#ff6a8a" stroke="#1e1313" stroke-width="4" opacity="${Math.sin(ph * Math.PI).toFixed(2)}"/>`; } return o; };
const fly = (P, T, s) => { const x = P.x + Math.sin(T * 5.3) * 120 * s * 4 + Math.sin(T * 13) * 14, y = P.y + Math.sin(T * 7.1) * 70 * s * 4 + Math.cos(T * 11) * 10; let tr = ''; for (let k = 1; k < 6; k++) { const tt = T - k * .03; tr += `${(P.x + Math.sin(tt * 5.3) * 120 * s * 4).toFixed(0)},${(P.y + Math.sin(tt * 7.1) * 70 * s * 4).toFixed(0)} `; }
  return `<polyline points="${tr}" fill="none" stroke="#1e1313" stroke-width="2" stroke-dasharray="4 6" opacity=".5"/><g transform="translate(${x.toFixed(0)},${y.toFixed(0)})"><ellipse rx="9" ry="7" fill="#1e1418"/><ellipse cx="-6" cy="-8" rx="8" ry="5" fill="#dfefff" opacity=".8" transform="rotate(${(Math.sin(T * 60) * 30).toFixed(0)})"/><ellipse cx="6" cy="-8" rx="8" ry="5" fill="#dfefff" opacity=".8" transform="rotate(${(-Math.sin(T * 60) * 30).toFixed(0)})"/></g>`; };
const chalkDust = (P, T, on) => { if (!on) return ''; let o = ''; for (let i = 0; i < 6; i++) { const ph = (T * 2.5 + i / 6) % 1; o += `<circle cx="${(P.x + (hs(i, 3) - .5) * 40).toFixed(0)}" cy="${(P.y + ph * 90).toFixed(0)}" r="${(3 + hs(i, 4) * 4).toFixed(1)}" fill="#ffffff" opacity="${(.8 * (1 - ph)).toFixed(2)}"/>`; } return o; };
const steps = (F, h, T, ph) => { const k = (ph / Math.PI) % 1; if (k > .45) return ''; const P = scr(F, h, Math.floor(ph / Math.PI) % 2 ? 470 : 720, 2090, false), r = (40 + k * 120) * P.s; return `<ellipse cx="${P.x.toFixed(0)}" cy="${P.y.toFixed(0)}" rx="${(r * 1.6).toFixed(1)}" ry="${r.toFixed(1)}" fill="#ffffff" opacity="${(.7 * (1 - k / .45)).toFixed(2)}"/>`; };
// posiciones fijas
const COWS = [[-2.25, -4.5], [-.75, -4.5], [.75, -4.5], [2.25, -4.5]];
const VARS = ['frisona', 'negra', 'gorda', 'parda'], TAGS = [14, 21, 33, 52];
const vacas = (T, sel = [0, 1, 2, 3], o = {}, face = 'serio', co = {}) => sel.map(i => pj('vaca2d', V3(COWS[i][0], 0, COWS[i][1] + (i % 2 ? .15 : -.1)), (typeof face === 'function' ? face(i) : face), 2.0, { seed: i * 3 + 1, o: Object.assign({ var: VARS[i], tag: TAGS[i] }, typeof o === 'function' ? o(i) : o, (typeof face === 'function' && face(i) === 'muge') ? { head: [0, -24, -8] } : {}), cow: co }));
const VC = [5000 - 4.65, 5000 - 3.15, 5000 - 1.65];   // vacas del vecino
const vacasV = (T, o = {}, face = 'serio') => VC.map((x, i) => pj('vaca2d', V3(x, 0, -4.5 + (i % 2) * .12), face, 2.0, { seed: 20 + i * 5, o: Object.assign({ var: ['blanca', 'frisona', 'parda'][i], tag: [61, 74, 88][i] }, o), cow: { tail: Math.sin(T * .6 + i) * 4, chew: Math.sin(T * 2 + i) * .4 } }));

// =====================================================================================================
// 1 · GANCHO — fila de vacas con gafas; la cámara arranca en una vaca y se abre a toda la fila con el granjero orgulloso