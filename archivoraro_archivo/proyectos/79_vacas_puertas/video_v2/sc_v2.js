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
function pj(fn, F, face, h = 1.75, op = {}) { const a = W.proj(F), b = W.proj(V3(F.x, F.y + h, F.z)); if (!a.ok || a.d < .4) return [F, ''];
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
    const hw = (isCow ? (o.q34 ? 640 : 470) : 330) * s, hy = Math.round(hc.y - (o.jump || 0) * hc.s), hr = Math.round((isCow ? 330 : 375) * hc.s);
    (window.__PJ2 = window.__PJ2 || []).push({ fn, head: [Math.round(hc.x), hy, hr], hands, crowd: !!op.crowd, bg: !!op.bg, parcial: !!op.parcial, d: +a.d.toFixed(2), box: [Math.round(a.x - hw), hy - hr, Math.round(a.x + hw), Math.round(a.y)] }); }
  const svg = window[fn](o), fl = op.flip ? 'translate(1190,0) scale(-1,1)' : '';
  const [rc, rs, ra, bc, ba] = RIM[MOOD] || RIM.establo, k = 1 / s, dx = (rs * 11 * k * .9).toFixed(1), dy = (-6 * k * .9).toFixed(1);
  return [F, `<defs><filter id="rf${CUR}${i}" x="${o.q34 ? -75 : -15}%" y="-15%" width="${o.q34 ? 250 : 130}%" height="130%" color-interpolation-filters="sRGB"><feColorMatrix in="SourceGraphic" type="matrix" values="${TINT[MOOD] || TINT.establo}" result="t"/>
    <feOffset in="SourceAlpha" dx="${dx}" dy="${dy}" result="o1"/><feComposite in="SourceAlpha" in2="o1" operator="out" result="e1"/><feGaussianBlur in="e1" stdDeviation="${(1.8 * k).toFixed(1)}" result="b1"/><feFlood flood-color="${rc}" flood-opacity="${ra}"/><feComposite in2="b1" operator="in" result="r1"/><feComposite in="r1" in2="SourceAlpha" operator="in" result="r2"/>
    <feOffset in="SourceAlpha" dx="${(-dx * .8).toFixed(1)}" dy="${dy}" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="e2"/><feGaussianBlur in="e2" stdDeviation="${(1.5 * k).toFixed(1)}" result="b2"/><feFlood flood-color="${bc}" flood-opacity="${ba}"/><feComposite in2="b2" operator="in" result="k1"/><feComposite in="k1" in2="SourceAlpha" operator="in" result="k2"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="${(7 * k).toFixed(1)}" result="hb"/><feOffset in="hb" dy="${(3 * k).toFixed(1)}" result="hb2"/><feFlood flood-color="#000" flood-opacity=".26"/><feComposite in2="hb2" operator="in" result="halo"/>
    <feMerge><feMergeNode in="halo"/><feMergeNode in="t"/><feMergeNode in="r2"/><feMergeNode in="k2"/></feMerge></filter></defs>
    <g transform="translate(${(a.x - 595 * s).toFixed(1)},${(a.y - 2100 * s).toFixed(1)}) scale(${s.toFixed(4)})" filter="url(#rf${CUR}${i})" ${op.op != null ? `opacity="${op.op}"` : ''}><g transform="${fl}">${svg}</g></g>`]; }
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
// =====================================================================================================
// 79 v2 · 28 PLANOS (PLAN_v3). Cada escena = un plano. Cámara: PM por defecto, en diagonal, a la altura del pecho, siempre en movimiento.
// Actuación: op.act (ACT.play) con poses por palabra; op.faces por palabra. Sin rótulos flotantes; texto solo en pizarra, DÍA, saco PIENSO y caja GAFAS VR.
// =====================================================================================================
const D2R = Math.PI / 180;
const eM = k => .7 * k + .3 * (.5 - Math.cos(Math.PI * k) / 2);
// cámara en polares: yaw 0 = cámara en +z mirando hacia −z; yaw > 0 = la cámara se va a +x
const pc = (C, yaw, d, h, ly, fov = 40, side = 0) => { const y = yaw * D2R; return { pos: [C[0] + Math.sin(y) * d + Math.cos(y) * side, h, C[2] + Math.cos(y) * d - Math.sin(y) * side], look: [C[0] + Math.cos(y) * side, ly, C[2] - Math.sin(y) * side], fov }; };
const go = (t, D, A, B2, e = eM) => camC(camMixA(A, B2, e(clamp(t / Math.max(.01, D)))));
// sujetos para la cámara calculada (followcam): PM = de la cadera a la cabeza; PE = cuerpo entero; CH = cabeza y pecho de una vaca de frente; OB = objeto
const PM = (F, h = 1.75, w = .5) => ({ x: F.x, y: F.y + .42 * h, z: F.z, h: .6 * h / 1.12, w });
const PE = (F, h = 1.75, w = .45) => ({ x: F.x, y: F.y, z: F.z, h: 1.02 * h / 1.12, w });
const CH = F => ({ x: F.x, y: .5, z: F.z, h: 1.5 / 1.12, w: .62 });
const CHh = F => ({ x: F.x, y: .85, z: F.z, h: .95 / 1.12, w: .45 });   // cabeza de la vaca
const HD = (F, h = 1.75) => ({ x: F.x, y: F.y + .62 * h, z: F.z, h: .38 * h / 1.12, w: .33 });   // solo la cabeza (secundario)
const OB = (x, y, z, h, w) => ({ x, y, z, h: h / 1.12, w });
const cam2 = (fn, t, D, a, b, o = {}) => camC(SH(fn, t, D, Object.assign({ elev: 0 }, a), b, Object.assign({ fov: 40, margin: .84 }, o)));
const frm = (subs, o) => FR(subs, Object.assign({ fov: 40, margin: .84, elev: 0 }, o));
const wd = (B, word, nth = 0) => { const ws = capWords(CUR, 0), w = norm(word); let c = 0; for (let i = 0; i < ws.length; i++) if (ws[i] === w) { if (c === nth) return B[0] ? B[0].w[i] - B[0].s * 0 : 0; c++; } return 0; };
// pantalla → coordenadas del dibujo (con piernas), para que una mano llegue a un punto (gafas a la cara de la vaca, tiza a la pizarra)
const loc = (F, h, P, flip) => { const a = W.proj(F), b = W.proj(V3(F.x, F.y + h, F.z)); const s = (a.y - b.y) / (1700 + PJ_LEGX); let lx = (P.x - (a.x - 595 * s)) / s; const ly = (P.y - (a.y - 2100 * s)) / s + PJ_LEGX; if (flip) lx = 1190 - lx; return [lx, ly]; };
const hand = (fn, F, h, act, t, side = 'R', flip = false) => { const A = ACT.play(SHO[fn] || {}, act, t), p = A.arms[side].h; return scr(F, h, flip ? 1190 - p[0] : p[0], p[1]); };
const aimAt = (fn, F, h, P, side = 'R', flip = false, maxL = 560) => { const sh = ACT.shoulder((SHO[fn] || {})[side === 'R' ? 'armR' : 'armL'], side === 'R' ? [888, 1270] : [305, 1270]); const tgt = loc(F, h, P, flip);
  const dx = tgt[0] - sh[0], dy = tgt[1] - sh[1], d = Math.hypot(dx, dy) || 1, k = Math.min(1, maxL / d); return [sh[0] + dx * k, sh[1] + dy * k]; };
const P3 = (x, y, z) => { const p = W.proj(V3(x, y, z)); return { x: p.x, y: p.y, s: p.ppm / 1000 }; };
const cowPt = (F, lx, ly) => scr(F, 2.0, lx, ly, false);
const PJV = (fn, F, h, t, op) => pj(fn, F, op.face || 'serio', h, Object.assign({ at: t }, op));
const COW = (F, t, o = {}, face = 'serio', cow = {}, bg = false) => pj('vaca2d', F, face, 2.0, { seed: o.seed ?? 3, o: Object.assign({ var: 'frisona' }, o), cow, bg });
const fxBubbleTV = (x, y, k, T) => { if (k <= 0) return ''; const s = backOutS(clamp(k)); return `<g transform="translate(${x.toFixed(0)},${y.toFixed(0)}) scale(${s.toFixed(3)})">
  <circle cx="-120" cy="150" r="16" fill="#fff" stroke="#1e1313" stroke-width="6"/><circle cx="-80" cy="105" r="26" fill="#fff" stroke="#1e1313" stroke-width="7"/>
  <path d="M-200,-170 C-260,-170 -280,-120 -250,-80 C-290,-40 -250,30 -190,20 C-170,70 -80,80 -40,40 C10,90 120,70 140,20 C210,40 260,-20 230,-80 C270,-130 220,-200 150,-180 C120,-240 20,-250 -20,-200 C-60,-240 -160,-230 -200,-170Z" fill="#fff" stroke="#1e1313" stroke-width="9"/>
  <rect x="-150" y="-160" width="270" height="170" rx="18" fill="#2a2a34" stroke="#1e1313" stroke-width="8"/><rect x="-132" y="-144" width="234" height="136" rx="10" fill="#2a5ab0"/>
  <circle cx="-15" cy="-92" r="30" fill="#f2dcb8" stroke="#1e1313" stroke-width="5"/><path d="M-65,-8 C-60,-50 30,-50 35,-8Z" fill="#f6f6f2" stroke="#1e1313" stroke-width="5"/><path d="M-26,-92 l4,0 M-4,-92 l4,0" stroke="#1e1313" stroke-width="7" stroke-linecap="round"/>
  <path d="M-25,-75 Q-15,${(-70 + Math.sin(T * 9) * 6).toFixed(0)} -5,-75" stroke="#1e1313" stroke-width="5" fill="none"/><rect x="-132" y="-34" width="234" height="26" fill="#c8342c"/></g>`; };
const backOutS = k => { const s = 1.7; k -= 1; return k * k * ((s + 1) * k + s) + 1; };
const cloudBolt = (P, T, s) => `<g transform="translate(${P.x.toFixed(0)},${(P.y + Math.sin(T * 6) * 6).toFixed(0)}) scale(${s.toFixed(3)})"><path d="M-120,0 C-160,0 -170,-50 -130,-66 C-130,-120 -60,-130 -36,-96 C-10,-140 70,-130 76,-84 C130,-90 150,-30 110,-6 C120,20 90,30 60,24 L-100,24 C-130,24 -140,10 -120,0Z" fill="#6a7080" stroke="#1e1313" stroke-width="9"/>
  <path d="M-10,24 L-40,84 L0,84 L-26,150 L46,60 L6,60 L30,24Z" fill="#ffe45a" stroke="#1e1313" stroke-width="8" stroke-linejoin="round" opacity="${(Math.sin(T * 20) > -.3 ? 1 : .2).toFixed(1)}"/></g>`;
const bucket = (P, s, fill = 0, rot = 0) => `<g transform="translate(${P.x.toFixed(0)},${P.y.toFixed(0)}) rotate(${rot.toFixed(1)}) scale(${s.toFixed(3)})"><path d="M-110,-150 L110,-150 L90,40 L-90,40Z" fill="#c9ced6" stroke="#1e1313" stroke-width="12" stroke-linejoin="round"/>
  <path d="M-100,-150 C-100,-250 100,-250 100,-150" stroke="#7a828c" stroke-width="10" fill="none"/><ellipse cx="0" cy="-150" rx="110" ry="24" fill="${fill > .02 ? '#fbf8f0' : '#5a6068'}" stroke="#1e1313" stroke-width="9"/>
  ${fill > .02 ? `<ellipse cx="0" cy="${(-150 + (1 - fill) * 20).toFixed(0)}" rx="98" ry="18" fill="#ffffff"/>` : ''}<path d="M-80,-120 L-70,20" stroke="#fff" stroke-width="12" opacity=".6"/></g>`;
const drip = (P0, P1, T, n = 1, s = 1) => { let o = ''; for (let i = 0; i < n; i++) { const ph = (T * 1.3 + i / n) % 1; const x = P0.x + (P1.x - P0.x) * ph, y = P0.y + (P1.y - P0.y) * ph * ph; o += `<path d="M0,-16 C10,-2 12,8 0,14 C-12,8 -10,-2 0,-16Z" transform="translate(${x.toFixed(0)},${y.toFixed(0)}) scale(${(s * 1.4).toFixed(2)})" fill="#ffffff" stroke="#1e1313" stroke-width="3"/>`; } return o; };
const stream = (P0, P1, T, w) => `<path d="M${P0.x.toFixed(0)},${P0.y.toFixed(0)} C${(P0.x + Math.sin(T * 30) * 4).toFixed(0)},${((P0.y + P1.y) / 2).toFixed(0)} ${P1.x.toFixed(0)},${((P0.y + P1.y) / 2).toFixed(0)} ${P1.x.toFixed(0)},${P1.y.toFixed(0)}" stroke="#1e1313" stroke-width="${(w + 8).toFixed(0)}" fill="none" stroke-linecap="round"/><path d="M${P0.x.toFixed(0)},${P0.y.toFixed(0)} C${(P0.x + Math.sin(T * 30) * 4).toFixed(0)},${((P0.y + P1.y) / 2).toFixed(0)} ${P1.x.toFixed(0)},${((P0.y + P1.y) / 2).toFixed(0)} ${P1.x.toFixed(0)},${P1.y.toFixed(0)}" stroke="#ffffff" stroke-width="${w.toFixed(0)}" fill="none" stroke-linecap="round"/>`;
const pellets = (P0, P1, T, s, on) => { if (!on) return ''; let o = ''; for (let i = 0; i < 18; i++) { const ph = (T * 1.6 + i / 18) % 1, x = P0.x + (P1.x - P0.x) * ph + (hs(i, 2) - .5) * 60 * s * 6, y = P0.y + (P1.y - P0.y) * ph * ph; o += `<ellipse cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" rx="${(9 * s * 6).toFixed(1)}" ry="${(6 * s * 6).toFixed(1)}" fill="${['#a8783a', '#c8964a', '#8a5a2a'][i % 3]}" stroke="#1e1313" stroke-width="2"/>`; } return o; };
// pienso realista: chorro continuo de gránulos (cilindros pequeños con brillo) que acelera al caer, montón que crece en el comedero, rebotes y polvo
const feedPour = (P0, P1, T, px, k) => { const C = ['#c8964a', '#a8783a', '#d8a85a', '#8a5a2a'], pel = (x, y, r, i) => `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${r.toFixed(0)})"><rect x="${(-px * .9).toFixed(1)}" y="${(-px * .45).toFixed(1)}" width="${(px * 1.8).toFixed(1)}" height="${(px * .9).toFixed(1)}" rx="${(px * .45).toFixed(1)}" fill="${C[i % 4]}" stroke="#3a2410" stroke-width="${Math.max(1, px * .14).toFixed(1)}"/><circle cx="${(-px * .35).toFixed(1)}" cy="${(-px * .15).toFixed(1)}" r="${(px * .18).toFixed(1)}" fill="#f4dca0" opacity=".8"/></g>`;
  let o = ''; const n = 46;
  for (let i = 0; i < n; i++) { const ph = (T * 1.9 + i / n) % 1, sp = (hs(i, 61) - .5) * px * 6 * ph, x = P0.x + (P1.x - P0.x) * ph + sp, y = P0.y + (P1.y - P0.y) * Math.pow(ph, 1.7); o += pel(x, y, i * 37 + T * 260, i); }
  const W = px * 16 * Math.min(1, .35 + k), Hh = px * 6 * Math.min(1, .2 + k);   // montón que crece
  o += `<ellipse cx="${P1.x.toFixed(0)}" cy="${(P1.y + px * .6).toFixed(0)}" rx="${W.toFixed(0)}" ry="${(Hh * .9).toFixed(0)}" fill="#a8783a" stroke="#3a2410" stroke-width="${Math.max(1, px * .15).toFixed(1)}"/>`;
  for (let i = 0; i < 26; i++) { const a = hs(i, 62), b = hs(i, 63), x = P1.x + (a - .5) * W * 1.7, y = P1.y + px * .4 - (1 - Math.abs(a - .5) * 2) * Hh * b; o += pel(x, y, i * 53, i + 1); }
  for (let i = 0; i < 5; i++) { const ph = (T * 2.6 + i / 5) % 1, d = (i % 2 ? 1 : -1) * (W * .6 + ph * px * 10), x = P1.x + d, y = P1.y - Math.sin(ph * Math.PI) * px * 7; o += pel(x, y, ph * 600 + i * 40, i + 2); }
  for (let i = 0; i < 4; i++) { const ph = (T * 1.3 + i / 4) % 1; o += `<circle cx="${(P1.x + (hs(i, 64) - .5) * W * 1.5).toFixed(0)}" cy="${(P1.y - ph * px * 10).toFixed(0)}" r="${(px * (2 + ph * 5)).toFixed(1)}" fill="#e8d0a0" opacity="${(.35 * (1 - ph)).toFixed(2)}"/>`; }
  return o; };
const pills = (P, T, t0, s) => { const k = T - t0; if (k < 0 || k > 1.4) return ''; let o = ''; for (let i = 0; i < 7; i++) { const vx = (hs(i, 5) - .5) * 500, vy = -300 - hs(i, 6) * 300, tt = Math.min(k, .9), x = P.x + vx * tt * s * 3, y = P.y + (vy * tt + 900 * tt * tt) * s * 3; o += `<ellipse cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" rx="${(20 * s * 3).toFixed(1)}" ry="${(11 * s * 3).toFixed(1)}" transform="rotate(${(i * 40 + k * 300).toFixed(0)},${x.toFixed(0)},${y.toFixed(0)})" fill="${i % 2 ? '#fff' : '#f2a83a'}" stroke="#1e1313" stroke-width="3"/>`; } return o; };
const sparks = (P, T, t0, s) => { const k = T - t0; if (k < 0 || k > .8) return ''; let o = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (hs(i, 8) - .5) * 2.4, r = k * (300 + hs(i, 9) * 300) * s * 3; o += `<circle cx="${(P.x + Math.cos(a) * r).toFixed(0)}" cy="${(P.y + Math.sin(a) * r + k * k * 400 * s * 3).toFixed(0)}" r="${(6 * (1 - k) * s * 4 + 2).toFixed(1)}" fill="#ffd060" opacity="${(1 - k).toFixed(2)}"/>`; } return o; };
const sweatStream = (P, T, s) => { let o = ''; for (let i = 0; i < 4; i++) { const ph = (T * 1.5 + i / 4) % 1, sd = i % 2 ? 1 : -1; o += `<path d="M0,-30 C14,-6 18,10 0,22 C-18,10 -14,-6 0,-30Z" transform="translate(${(P.x + sd * (60 + ph * 140) * s * 4).toFixed(0)},${(P.y - 40 * s * 4 + ph * ph * 400 * s * 4).toFixed(0)}) scale(${(s * 4).toFixed(2)})" fill="#8fd8ff" stroke="#1e1313" stroke-width="5" opacity="${(1 - ph).toFixed(2)}"/>`; } return o; };
const lensMask = (k = 1) => `<defs><mask id="lensM"><rect width="1080" height="1920" fill="#fff"/><rect x="${(60 - 60 * (1 - k)).toFixed(0)}" y="${(300 - 300 * (1 - k)).toFixed(0)}" width="${(960 + 120 * (1 - k)).toFixed(0)}" height="${(1320 + 600 * (1 - k)).toFixed(0)}" rx="${(260 * k).toFixed(0)}" fill="#000"/></mask></defs><rect width="1080" height="1920" fill="#14141c" mask="url(#lensM)"/>`;
const flowerPop = (P, s, k, col) => { if (k <= 0) return ''; const sc = backOutS(clamp(k)) * s; return `<g transform="translate(${P.x.toFixed(0)},${P.y.toFixed(0)}) scale(${sc.toFixed(3)})"><path d="M0,0 L0,-120" stroke="#2f8a3a" stroke-width="12"/>${[0, 72, 144, 216, 288].map(a => `<ellipse cx="0" cy="-160" rx="26" ry="40" transform="rotate(${a},0,-120)" fill="${col}" stroke="#1e1313" stroke-width="6"/>`).join('')}<circle cx="0" cy="-120" r="22" fill="#ffd84a" stroke="#1e1313" stroke-width="6"/></g>`; };
const bigSun = (x, y, k, T) => k <= 0 ? '' : `<g transform="translate(${x},${y}) scale(${backOutS(clamp(k)).toFixed(3)}) rotate(${(T * 12).toFixed(1)})"><circle r="250" fill="#ffb347" opacity=".35"/>${[...Array(12)].map((_, i) => `<path d="M0,-200 L22,-300 L-22,-300Z" transform="rotate(${i * 30})" fill="#ffe066" stroke="#1e1313" stroke-width="6"/>`).join('')}<circle r="170" fill="#ffe066" stroke="#1e1313" stroke-width="10"/><circle cx="-50" cy="-50" r="40" fill="#fff6c0" opacity=".7"/></g>`;
const tongue = (P, s, T) => `<g transform="translate(${P.x.toFixed(0)},${P.y.toFixed(0)}) scale(${s.toFixed(3)}) rotate(${(Math.sin(T * 9) * 25).toFixed(1)})"><path d="M-40,0 C-50,90 50,90 40,0Z" fill="#e0707a" stroke="#1e1313" stroke-width="9"/><path d="M0,10 L0,60" stroke="#b04a54" stroke-width="6"/></g>`;
const warm = (k, col = '#ffb060', a = .28) => k <= 0 ? '' : `<rect width="1080" height="1920" fill="${col}" opacity="${(a * clamp(k)).toFixed(3)}" style="mix-blend-mode:soft-light"/>`;
const SWAY = (T, a = 6) => Math.sin(T * 2.2) * a;

// ---------- 1 · El Cine le pone las gafas a la vaca (adelanto: al fondo, otra ya las lleva) ----------
S.p01 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t, tG = wd(B, 'gafas'), tV = wd(B, 'vacas'), tPut = tG + .35;
  const iz = V3(1.2, 0, -3.8), cA = V3(.45, 0, -4.45), cB = V3(-1.1, 0, -4.75);
  cam2(() => [PM(iz, 1.75, .42), CHh(cA)], t, D, { yaw: 30, occ: .98, side: .05 }, { yaw: 14, occ: 1.08, side: -.08 });
  const face = cowPt(cA, 595, 830), tgt = loc(iz, 1.75, face, true), on = t >= tPut;
  const act = [[0, 'levanta', { R: { prop: 'vr', ps: 1.0 } }], [tG - .45, { L: { d: [-10, 470] }, R: { d: [300, -300], out: 'down' } }, { dur: .5, R: { h: tgt, hand: 'open', prop: 'vr', ps: 1.0 } }],
    [tPut, { L: { d: [-10, 470] }, R: { d: [300, -300], out: 'down' } }, { dur: .25, R: { h: [tgt[0] - 40, tgt[1] + 40], hand: 'open' } }], [tV - .15, 'pulgar']];
  const L = [COW(cB, T, { var: 'frisona', q34: -1, vr: 1, screenShow: 1, seed: 2, tag: 14 }, 'feliz', { tail: Math.sin(T * 1.2) * 14 }, true),
    COW(cA, T, { var: 'gorda', q34: -1, vr: on ? 1 : 0, screenShow: on ? 1 : 0, seed: 7, tag: 33, head: on ? [0, 0, Math.sin(T * 9) * 3 * clamp(1 - (t - tPut))] : [0, 0, 0] }, on ? 'sorpresa' : 'serio'),
    PJV('granjero2d', iz, 1.75, t, { flip: true, act, faces: [[0, 'concentrado'], [tPut, 'confiado'], [tV, 'feliz']], life: { seed: 1, look: [-.8, -.2] } })];
  return out(L, (on ? sparkle(face.x, face.y, T, tPut, 12, 240) + glowAt(V3(cA.x + .05, 1.55, cA.z + .3), .18 * clamp(1 - (t - tPut) * 1.5), '#3cf0b0') : '')); };

// ---------- 2 · El vecino paga de un golpe y se carga el saco PIENSO PREMIUM; el tendero cuenta los billetes ----------
S.p02 = (t, D, B) => { setup(t, 'shop', 'tienda'); const T = t, tC = wd(B, 'compraba'), tP = wd(B, 'pienso');
  const ve = V3(5999.45, 0, -.5), te = V3(6000.3, 0, -1.7);
  cam2(() => [PM(ve, 1.86, .45), HD(te, 1.84)], t, D, { yaw: -30, occ: .92, elev: -.35, side: .15 }, { yaw: -12, occ: 1.0, elev: -.3, side: -.12 });
  const slam = t > tC && t < tC + .35 ? `translate(${(Math.sin(T * 80) * 8).toFixed(1)},0)` : '';
  const L = [PJV('abuelo2d', te, 1.84, t, { flip: true, act: [[0, 'ofrece', { L: { prop: 'sack', ps: 1.0 } }], [tP - .1, 'cargaDos', { L: { prop: 'bills', ps: 1.4 }, wig: 6, wigF: 5 }]], faces: [[0, 'feliz'], [tP, 'concentrado']], life: { seed: 5 } }),
    PJV('vecino2d', ve, 1.86, t, { act: [[0, 'reposo'], [tC - .25, 'paga', { dur: .25 }], [tP - .05, 'cargaHombro', { dur: .35 }]], faces: [[0, 'confiado'], [tP + .2, 'dientes']], o: tP + .2 < t ? { lean: Math.sin(T * 7) * 3 } : {}, life: { seed: 2, look: [.6, 0] } })];
  return `<g transform="${slam}">${out(L)}</g>`; };

// ---------- 3 · «¿Y qué les vas a poner, el telediario?» — el vecino se burla junto a la valla; bocadillo con la tele ----------
S.p03 = (t, D, B) => { setup(t, 'snow', 'nieve'); const T = t, tT = wd(B, 'telediario');
  const ve = V3(3003.05, 0, 1.4), iz = V3(3005.3, 0, -1.6);
  cam2(() => [PM(ve, 1.86, .5)], t, D, { yaw: 36, occ: .72, elev: -.3, side: -.35 }, { yaw: 52, occ: .66, elev: -.25, side: -.5 });
  const head = scr(ve, 1.86, 300, 260), sack = P3(3002.6, .95, .9);
  const L = [PJV('granjero2d', iz, 1.75, t, { act: [[0, 'cruzado']], faces: [[0, 'aburrido']], o: { invierno: 1 }, life: { seed: 1, look: [.7, 0] } }),
    PJV('vecino2d', ve, 1.86, t, { flip: true, act: [[0, 'señala'], [tT - .25, { L: { d: [300, -470], hand: 'open', out: 'down' }, R: { d: [300, -470], hand: 'open', out: 'down' } }, { dur: .3, wig: 6, wigF: 3 }]], faces: [[0, 'picaro'], [tT - .2, 'confiado'], [tT + .5, 'risa']], o: { invierno: 1 }, life: { seed: 2, words: LIFE.words(B, CUR, 0) } })];
  return out(L, ACT.prop('sack', [sack.x, sack.y], [1, 0], sack.s * .75, 70) + breath(ve, 1.86, T, 1, -1) ); };

// ---------- 4 · PG: el pueblo nevado de Turquía (minarete), el establo enterrado en nieve; grúa que baja ----------
S.p04 = (t, D, B) => { setup(t, 'snow', 'nieveCub'); const T = t;
  camK(eM(clamp(t / D)), [3008, 10, 20], [2990, 4.5, -40], 44, [3006, 3.4, 14], [2991, 3.4, -40], 42);
  return out([]); };

// ---------- 5 · Dentro: las vacas giradas hacia la pared; la cámara sigue su mirada hasta la mancha ----------
S.p05 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t, k = eM(clamp(t / D)) ** 1.8;
  const A = { pos: [3.3, 1.4, -2.1], look: [.5, 1.15, -4.5], fov: 42 }, Bc = { pos: [2.2, 1.3, 2.4], look: [.8, 1.45, 6.0], fov: 40 };
  camC(camMixA(A, Bc, k));
  const L = [-.75, .75, 2.25].map((x, i) => COW(V3(x, 0, -4.5 + i * .08), T, { var: ['negra', 'gorda', 'parda'][i], q34: 1, seed: i * 5, look: [-26, -6] }, 'serio', { still: false, chew: i === 1 ? Math.sin(T * 2) * .9 : 0 }, true));
  const nose = cowPt(V3(.75, 0, -4.42), 595, 1220), M = P3(.8, 1.95, 6.0), ms = M.s * 1000;
  const stain = M.x > -400 && M.x < 1480 ? `<g transform="translate(${M.x.toFixed(0)},${M.y.toFixed(0)}) scale(${(ms / 420).toFixed(3)})" opacity=".85"><path d="M-220,-60 C-200,-170 -40,-210 60,-160 C180,-200 260,-80 220,20 C250,120 120,190 20,150 C-80,200 -230,140 -220,40 C-260,10 -250,-30 -220,-60Z" fill="#7a5a30" opacity=".35"/><path d="M-60,-200 L-40,-120 L-80,-60 L-30,0 L-60,80" stroke="#3a2a14" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M-40,-120 L20,-100 M-30,0 L40,20" stroke="#3a2a14" stroke-width="7" fill="none" stroke-linecap="round"/></g>` : '';
  return out(L, stain + fly(nose, T, .06)); };

// ---------- 6 · A) PP: la vaca aburrida (ojos medio cerrados, cabeza ladeada, resopla vaho) · B) la ubre: un hilillo de leche cae al cubo casi vacío ----------
S.p06 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t, cF = V3(.75, 0, -4.45), tL = wd(B, 'da') - .05;
  const cut = t >= tL, u = t - tL;
  if (!cut) go(t, tL, pc([.75, 0, -4.45], 10, 2.7, 1.35, 1.15, 40), pc([.75, 0, -4.45], 4, 2.35, 1.3, 1.12, 40));
  else go(u, D - tL, pc([.75, 0, -4.45], -18, 2.2, .75, .55, 40), pc([.75, 0, -4.45], -10, 1.9, .7, .5, 40));
  const L = [COW(cF, T, { var: 'gorda', seed: 7, tag: 33, head: [0, 8, -5 + Math.sin(T * .9) * 2], earL: -16, earR: -16 }, 'relajada', { chew: Math.sin(T * 1.6) * .5, tail: Math.sin(T * .7) * 8 }, true)];
  const nose = cowPt(cF, 595, 1215), ud = cowPt(cF, 640, 1760), bk = cowPt(cF, 640, 2085);
  const puff = !cut ? breath(cF, 2.0, T * .7, 2, 1).replace(/<ellipse/g, '<ellipse') : '';
  const vaho = !cut ? [0, 1].map(k => { const ph = ((T * .55) + k * .5) % 1; return `<ellipse cx="${(nose.x + (k ? 50 : -50) * nose.s * 4 + (k ? 1 : -1) * ph * 120).toFixed(0)}" cy="${(nose.y + 40 + ph * 60).toFixed(0)}" rx="${(30 + ph * 70).toFixed(0)}" ry="${(18 + ph * 40).toFixed(0)}" fill="#ffffff" opacity="${(.55 * (1 - ph)).toFixed(2)}"/>`; }).join('') : '';
  const milk = cut ? bucket({ x: bk.x, y: bk.y }, ud.s * 1.0, .04) + drip({ x: ud.x, y: ud.y + 10 }, { x: bk.x, y: bk.y - 150 * ud.s }, T * 1.3, 2, ud.s * 1.2) : '';
  return out(L, vaho + milk); };

// ---------- 7 · El Cine escribe el 22 en la pizarra y niega con el índice: ni uno más ----------
S.p07 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t, tN = wd(B, 'ni');
  const iz = V3(1.95, 0, -5.6), kw = clamp(t / (tN - .3));
  W.setChalk({ n: 22, w: kw }); W.setDay(0);
  cam2(() => [PM(iz, 1.75, .42), OB(1.4, 2.05, -6.0, .85, .6)], t, D, { yaw: 26, occ: .92, side: .1 }, { yaw: 12, occ: 1.0, side: -.12 });
  const num = P3(1.4 - .1 + .35 * kw, 2.5, -5.96), tgt = aimAt('granjero2d', iz, 1.75, num, 'R', true, 640);
  const act = [[0, 'escribe', { R: { h: tgt, out: 'down', prop: 'chalk', ps: 2.6 }, wig: 14, wigF: 4, wigY: 10 }], [tN - .1, 'golpea', { dur: .2, R: { h: aimAt('granjero2d', iz, 1.75, P3(1.4, 2.45, -5.96), 'R', true, 640), hand: 'point' } }], [tN + .35, 'niega', { wig: 30, wigF: 4, wigSide: 'R' }]];
  const L = [COW(V3(.75, 0, -4.5), T, { var: 'gorda', q34: 1, seed: 7, tag: 33, blink: 1 }, 'relajada'), PJV('granjero2d', iz, 1.75, t, { flip: true, act, faces: [[0, 'concentrado'], [tN, 'serio']], life: { seed: 1, look: [-.6, -.8] } })];
  return out(L, chalkDust(num, T, t < tN - .3)); };

// ---------- 8 · La calle del pueblo, mirando a lo largo: el Cine viene hacia la cámara con el visor; delante, dos del pueblo con palomitas se ríen: «el Cine» ----------
S.p08 = (t, D, B) => { setup(t, 'snow', 'nieve'); const T = t, tC = wd(B, 'cine');
  const z = -41.0 + 1.6 * seg(t, 0, D), iz = V3(2999.9, 0, z), v1 = V3(3001.75, 0, -39.4), v2 = V3(3001.15, 0, -38.7);
  cam2(tt => [PM(V3(2999.9, 0, -41.0 + 1.6 * seg(tt, 0, D)), 1.75, .45), HD(v1, 1.8), HD(v2, 1.7)], t, D, { yaw: 10, occ: .95, box: [2997.8, 3002.2, -46, -28] }, { yaw: 1, occ: 1.02, box: [2997.8, 3002.2, -46, -28] });
  const L = [PJV('granjero2d', iz, 1.75, t, { act: [[0, { L: { d: [-10, 470] }, R: { d: [-160, 150], out: 'down', front: 1, prop: 'vr', ps: .9 } }]], faces: [[0, 'serio'], [tC - .2, 'duda']], walk: walkPh(z + 41.0), o: { invierno: 1 }, life: { seed: 1, look: [t > tC - .3 ? .7 : 0, -.3] } }),
    PJV('abuelo2d', V3(2998.6 + 2.4 * lin(t, 0, D), 0, -46.5), 1.8, t, { bg: 1, walk: walkPh(2.4 * lin(t, 0, D)), act: [[0, 'cargaDos', { L: { prop: 'sack', ps: .9 } }]], faces: [[0, 'serio']], o: { invierno: 1 }, life: { seed: 11 } }),
    PJV('paco2d', v1, 1.8, t, { flip: true, act: [[0, { L: { d: [300, -470], hand: 'open', out: 'down' }, R: { d: [300, -470], hand: 'open', out: 'down' } }, { wig: 8, wigF: 3 }]], faces: [[0, 'picaro'], [tC - .3, 'risa']], life: { seed: 8 } }),
    PJV('remedios2d', v2, 1.7, t, { flip: true, o: { legX: 0 }, act: [[0, 'cargaDos', { L: { prop: 'popcorn', ps: 1.3 } }], [.5, 'tapaBoca', { L: { d: [-150, 260], front: 1, out: 'down', prop: 'popcorn', ps: 1.3 } }]], faces: [[0, 'feliz'], [.5, 'risa']], life: { seed: 9 } })];
  return out(L, breath(iz, 1.75, T, 0, 1)); };

// ---------- 9 · El establo del vecino en 4 planos cortos: A) se toca la sien · B) PP: el pienso cae en cascada al comedero · C) agita las vitaminas junto a la cara · D) la estufa con chispas, se calienta las manos ----------
S.p09 = (t, D, B) => { setup(t, 'vbarn', 'vecino'); const T = t, tP = wd(B, 'pienso') - .12, tV = wd(B, 'vitaminas') - .12, tE = wd(B, 'estufa') - .25;
  const cows = (bg = true) => VC.map((cx, i) => COW(V3(cx, 0, -4.5 + (i % 2) * .12), T, { var: ['blanca', 'frisona', 'parda'][i], q34: 1, seed: 20 + i * 5, tag: [61, 74, 88][i] }, 'serio', { chew: Math.sin(T * 1.2 + i) * .3 }, bg));
  if (t < tP) { const ve = V3(5000.3, 0, -3.3);   // A
    cam2(() => [PM(ve, 1.86, .45)], t, tP, { yaw: 20, occ: 1.0, elev: -.3 }, { yaw: 8, occ: 1.1, elev: -.3 });
    return out([...cows(), PJV('vecino2d', ve, 1.86, t, { act: [[0, 'reposo'], [.25, 'señalaSien', { dur: .3 }]], faces: [[0, 'confiado']], life: { seed: 2, look: [.4, -.2] } })]); }
  if (t < tV) { const u = t - tP, ve = V3(4999.05, 0, -3.75), cF = V3(4998.35, 0, -4.5);   // B
    go(u, tV - tP, pc([4998.8, 0, -4.1], 28, 2.7, 1.2, 1.05, 40), pc([4998.8, 0, -4.1], 16, 2.45, 1.15, 1.0, 40));
    const act = [[0, 'cargaDos', { L: { prop: 'sack', ps: 1.2, pr: 50 } }]], sk = hand('vecino2d', ve, 1.86, act, u, 'L', true), feed = P3(4998.6, .42, -3.95);
    return out([COW(cF, T, { var: 'parda', seed: 30, tag: 88, head: [0, 30, 0] }, 'feliz', { chew: Math.sin(T * 6) }, true), PJV('vecino2d', ve, 1.86, u, { flip: true, parcial: true, act, faces: [[0, 'concentrado']], life: { seed: 2, look: [-.7, .6] } })], feedPour({ x: sk.x + 40 * sk.s * 4, y: sk.y + 30 * sk.s * 4 }, feed, T, feed.s * 15, clamp(u / (tV - tP)))); }
  if (t < tE) { const u = t - tV, ve = V3(5000.9, 0, -3.3);   // C
    cam2(() => [{ x: ve.x, y: 1.05, z: ve.z, h: .95 / 1.12, w: .55 }], u, tE - tV, { yaw: -16, occ: .95 }, { yaw: -4, occ: 1.05 });
    const act = [[0, 'levanta', { R: { prop: 'bottle', ps: 1.5, d: [220, -330], out: 'down', front: 1 }, wig: 34, wigF: 6 }]];
    return out([...cows(), PJV('vecino2d', ve, 1.86, u, { act, faces: [[0, 'confiado']], life: { seed: 2, look: [.6, -.5] } })], pills(hand('vecino2d', ve, 1.86, act, u, 'R'), T, tV + .2, .25)); }
  const u = t - tE, ve = V3(5003.15, 0, -3.65), st = P3(5004.2, 1.0, -4.3);   // D
  cam2(() => [PM(ve, 1.86, .5), OB(5004.2, 0, -4.6, 1.1, .5)], u, D - tE, { yaw: -20, occ: .95 }, { yaw: -8, occ: .85 });
  return out([...cows(), PJV('vecino2d', ve, 1.86, u, { act: [[0, 'calientaManos', { wig: 6, wigF: 8 }]], faces: [[0, 'feliz']], life: { seed: 2, look: [.6, .3] } })], sparks(st, T, tE + .05, st.s) + sparks(st, T, tE + .6, st.s)); };

// ---------- 10 · PP de las dos gafas → alejamiento que revela las dos vacas; «2» con los dedos ----------
S.p10 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t, tD = wd(B, 'dos', 1), tPr = wd(B, 'probar');
  const iz = V3(1.25, 0, -3.15);
  camC(camMixA(frm([OB(1.25, 1.25, -3.15, 1.25, .75)], { yaw: 12, occ: .9 }), frm([PM(iz, 1.75, .45), CHh(V3(.75, 0, -4.4))], { yaw: 22, occ: .86 }), eM(clamp(t / D)) ** 1.5));
  const act = [[0, { L: { d: [160, -470], out: 'out', prop: 'vr', ps: 1.0 }, R: { d: [160, -470], out: 'out', prop: 'vr', ps: 1.0 } }, { wig: 4, wigF: 2 }], [tD - .15, { L: { d: [-10, 470] }, R: { d: [260, -300], out: 'down', hand: 'two', hs: 1.4 } }, { L: { d: [160, -470], out: 'out', prop: 'vr', ps: 1.0 } }]];
  const L = [COW(V3(-.75, 0, -4.9), T, { var: 'frisona', q34: 1, seed: 2, tag: 14, look: [12, -10] }, 'sorpresa', {}, true), COW(V3(.75, 0, -4.4), T, { var: 'gorda', q34: 1, seed: 7, tag: 33 }, t > tPr - .1 ? 'muge' : 'serio', {}, true),
    PJV('granjero2d', iz, 1.75, t, { act, faces: [[0, 'feliz'], [tD, 'confiado']], life: { seed: 1, look: [0, -.4] } })];
  const g1 = hand('granjero2d', iz, 1.75, act, Math.min(t, tD - .2), 'L');
  return out(L, t < tD ? sparkle(g1.x, g1.y, T, .1, 10, 200) : ''); };

// ---------- 11 · Pulsa el botón del visor y la cámara se mete dentro ----------
S.p11 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t, cF = V3(.75, 0, -4.45), on = t > .42, k = eIO(clamp(t / D));
  // PP de la cara de la vaca; el Cine pulsa el botón del visor; se enciende con un resplandor verde que le ilumina el morro; al final la pantalla del visor se abre y llena el cuadro
  camC({ pos: [.75 + .35 * (1 - k), 1.24 + .04 * k, -4.45 + 2.05 - .75 * k], look: [.75, 1.2, -4.45], fov: 40 - 6 * k });
  const L = [COW(cF, T, { var: 'gorda', seed: 7, tag: 33, vr: 1, screenShow: on ? 1 : 0, vrGlow: on, head: [0, 0, on ? Math.sin(T * 10) * 2 * clamp(1 - (t - .42) * 2) : 0] }, on ? 'sorpresa' : 'serio', {}, true)];
  const btn = cowPt(cF, 790, 738), v0 = cowPt(cF, 404, 748), v1 = cowPt(cF, 786, 888), press = clamp((t - .12) / .22) * clamp((.62 - t) / .2);
  const finger = press > 0 ? `<g transform="translate(${(btn.x + 30 + 300 * (1 - press)).toFixed(0)},${(btn.y - 30 - 160 * (1 - press)).toFixed(0)})"><path d="M0,0 L260,-140" stroke="#261717" stroke-width="${(16 * btn.s * 4).toFixed(0)}" stroke-linecap="round"/><circle cx="6" cy="-4" r="${(14 * btn.s * 4).toFixed(0)}" fill="#261717"/></g>` : '';
  const glow = on ? `<defs><radialGradient id="vg11"><stop offset="0" stop-color="#3cf0b0" stop-opacity=".55"/><stop offset="1" stop-color="#3cf0b0" stop-opacity="0"/></radialGradient></defs><ellipse cx="${((v0.x + v1.x) / 2).toFixed(0)}" cy="${((v0.y + v1.y) / 2 + 60).toFixed(0)}" rx="${(Math.abs(v1.x - v0.x) * 1.1).toFixed(0)}" ry="${(Math.abs(v1.y - v0.y) * 2.6).toFixed(0)}" fill="url(#vg11)" style="mix-blend-mode:screen"/>` : '';
  // apertura: el rectángulo de la pantalla crece hasta llenar el cuadro (con el prado dentro) — empalma con la máscara de lente del plano 12
  const ko = clamp((t - (D - .45)) / .45), ex = eIO(ko);
  const rx0 = Math.min(v0.x, v1.x), ry0 = Math.min(v0.y, v1.y), rw0 = Math.abs(v1.x - v0.x), rh0 = Math.abs(v1.y - v0.y);
  const R = { x: rx0 + (60 - rx0) * ex, y: ry0 + (300 - ry0) * ex, w: rw0 + (960 - rw0) * ex, h: rh0 + (1320 - rh0) * ex };
  const open = ko > 0 ? `<defs><linearGradient id="sky11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fa0f0"/><stop offset=".55" stop-color="#9ad8ff"/><stop offset=".56" stop-color="#6ac04a"/><stop offset="1" stop-color="#3f8a2a"/></linearGradient></defs>
    <rect x="${R.x.toFixed(0)}" y="${R.y.toFixed(0)}" width="${R.w.toFixed(0)}" height="${R.h.toFixed(0)}" rx="${(40 + 220 * ex).toFixed(0)}" fill="url(#sky11)" stroke="#14141c" stroke-width="${(12 + 30 * ex).toFixed(0)}"/>
    <circle cx="${(R.x + R.w * .78).toFixed(0)}" cy="${(R.y + R.h * .2).toFixed(0)}" r="${(R.w * .09).toFixed(0)}" fill="#ffe066"/>` : '';
  return out(L, glow + finger + (on && t < .9 ? sparkle(btn.x, btn.y, T, .42, 10, 180) : '') + open); };

// ---------- 12 · Dentro del visor: el prado de verano visto a través de las gafas (borde y reflejos); hierba que se mece en primer término, flores que brotan, mariposas, sol enorme ----------
const grassFG = (T, n = 46) => { let o = ''; for (let i = 0; i < n; i++) { const x = (i / n) * 1180 - 50 + hs(i, 41) * 30, h = 260 + hs(i, 42) * 300, sw = Math.sin(T * 2.2 + i * .7) * 40, c = ['#3f8a2a', '#4caf3a', '#2f7a2a', '#6ac04a'][i % 4];
  o += `<path d="M${x.toFixed(0)},1720 Q${(x + sw * .5 + 10).toFixed(0)},${(1720 - h * .55).toFixed(0)} ${(x + sw).toFixed(0)},${(1720 - h).toFixed(0)} Q${(x + sw * .4 + 30).toFixed(0)},${(1720 - h * .5).toFixed(0)} ${(x + 46).toFixed(0)},1720Z" fill="${c}" stroke="#1e3a14" stroke-width="5"/>`; } return o; };
const butterfly = (x, y, T, c, s = 1) => `<g transform="translate(${x.toFixed(0)},${y.toFixed(0)}) scale(${s})"><g transform="scale(${(.35 + .65 * Math.abs(Math.sin(T * 14))).toFixed(2)},1)"><path d="M0,0 C-60,-70 -110,-20 -70,20 C-100,60 -40,80 0,10Z" fill="${c}" stroke="#1e1313" stroke-width="6"/><path d="M0,0 C60,-70 110,-20 70,20 C100,60 40,80 0,10Z" fill="${c}" stroke="#1e1313" stroke-width="6"/></g><ellipse rx="8" ry="30" fill="#1e1313"/></g>`;
const goggleRim = () => `<defs><mask id="lensM2"><rect width="1080" height="1920" fill="#fff"/><rect x="40" y="250" width="1000" height="1420" rx="240" fill="#000"/></mask><radialGradient id="rimG" cx=".5" cy=".5" r=".75"><stop offset=".7" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a0a14" stop-opacity=".55"/></radialGradient></defs>
  <rect x="40" y="250" width="1000" height="1420" rx="240" fill="url(#rimG)"/><rect width="1080" height="1920" fill="#1a1a24" mask="url(#lensM2)"/>
  <rect x="40" y="250" width="1000" height="1420" rx="240" fill="none" stroke="#3a3a48" stroke-width="16"/><path d="M140,420 C220,330 360,300 480,300" stroke="#fff" stroke-width="22" fill="none" opacity=".25" stroke-linecap="round"/><path d="M930,1500 C980,1420 1000,1330 1000,1240" stroke="#fff" stroke-width="14" fill="none" opacity=".18" stroke-linecap="round"/>`;
S.p12 = (t, D, B) => { setup(t, 'meadow', 'prado'); const T = t, tF = wd(B, 'flores'), tS = wd(B, 'sol');
  camK(eM(clamp(t / D)), [1000, .55, 4.2], [1000, .95, -6], 46, [1000, 1.5, 3.4], [1000, 3.4, -8], 44);
  const fl = [[-2.2, 1.5, '#ff7ab8'], [1.6, 1.0, '#fff8e8'], [-.6, .2, '#9a6ae0'], [2.4, -1.2, '#ffd84a'], [-2.8, -1.6, '#e8423a'], [.4, -2.6, '#ff7ab8'], [-1.4, -.4, '#ffd84a'], [1.1, -.2, '#e8423a']].map(([x, z, c], i) => { const P = P3(1000 + x, 0, z); return flowerPop(P, P.s * 2.4, (t - tF - i * .06) / .3, c); }).join('');
  const rays = t > tS - .2 ? `<g opacity="${(.35 * clamp((t - tS + .2) / .4)).toFixed(2)}">${[...Array(6)].map((_, i) => `<path d="M780,420 L${(200 + i * 160).toFixed(0)},1800 L${(280 + i * 160).toFixed(0)},1800Z" fill="#fff6c0"/>`).join('')}</g>` : '';
  const pollen = [...Array(18)].map((_, i) => `<circle cx="${((hs(i, 51) * 1080 + T * 40 * (hs(i, 52) - .3)) % 1080).toFixed(0)}" cy="${(400 + hs(i, 53) * 1100 - T * 30).toFixed(0)}" r="${(4 + hs(i, 54) * 5).toFixed(1)}" fill="#fff8c0" opacity=".7"/>`).join('');
  const bf = butterfly(300 + Math.sin(T * 1.7) * 160, 900 + Math.sin(T * 2.6) * 120, T, '#ff9ad0', .9) + butterfly(760 + Math.sin(T * 1.3 + 2) * 140, 1100 + Math.cos(T * 2.1) * 140, T + .3, '#ffd84a', .75);
  return out([], rays + fl + pollen + bf + grassFG(T) + bigSun(780, 420, (t - tS + .1) / .35, T) + goggleRim()); };

// ---------- 13 · Música clásica: notas que salen de los visores; las vacas parpadean desconcertadas; el Cine dirige con la tiza ----------
S.p13 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t;
  const iz = V3(1.95, 0, -3.6);
  cam2(() => [PM(iz, 1.75, .45), CHh(V3(.75, 0, -4.45))], t, D, { yaw: -22, occ: .8 }, { yaw: -8, occ: .86 });
  const L = [COW(V3(-.75, 0, -4.5), T, { var: 'frisona', q34: -1, vr: 1, screenShow: 1, seed: 2, tag: 14, blink: (T % .9) < .12 ? 1 : 0 }, 'sorpresa', {}, true),
    COW(V3(.75, 0, -4.45), T, { var: 'gorda', q34: -1, vr: 1, screenShow: 1, seed: 7, tag: 33 }, 'sorpresa'),
    PJV('granjero2d', iz, 1.75, t, { flip: true, act: [[0, 'dirige', { wig: 40, wigF: 2.2, wigY: 30 }]], faces: [[0, 'concentrado']], life: { seed: 1, look: [-.6, -.3] } })];
  return out(L, notes(T, 8)); };

// ---------- 14 · DÍA 1: lateral del letrero a las vacas; ni se inmutan, ni con una mosca grande en el morro ----------
S.p14 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t, tN = wd(B, 'ni'), k = eM(clamp(t / (D * .55)));
  W.setDay(t > .25 ? 1 : 0);
  camC(camMixA({ pos: [2.75, 2.45, -4.5], look: [2.85, 2.6, -6.0], fov: 38 }, { pos: [.9, 1.45, .7], look: [0, 1.1, -4.5], fov: 40 }, k));
  const cF = V3(.75, 0, -4.45), nose = cowPt(cF, 640, 1170), land = clamp((t - tN - .3) / .5);
  const fx = { x: nose.x + (1 - land) * Math.sin(T * 7) * 220, y: nose.y - (1 - land) * (140 + Math.sin(T * 11) * 90) };
  const L = [COW(V3(-.75, 0, -4.5), T, { var: 'frisona', q34: 1, vr: 1, screenShow: 1, seed: 2, tag: 14 }, 'serio', { still: true }, true), COW(cF, T, { var: 'gorda', q34: 1, vr: 1, screenShow: 1, seed: 7, tag: 33 }, 'serio', { still: true }, true)];
  const sign = P3(2.75, 2.62, -5.98), flipFx = t > .2 && t < .55 ? `<circle cx="${sign.x.toFixed(0)}" cy="${sign.y.toFixed(0)}" r="${(120 * (t - .2) / .35 * sign.s * 6).toFixed(0)}" fill="none" stroke="#fff" stroke-width="10" opacity="${(1 - (t - .2) / .35).toFixed(2)}"/>` : '';
  return out(L, flipFx + `<g transform="translate(${fx.x.toFixed(0)},${fx.y.toFixed(0)}) scale(${(nose.s * 3.5).toFixed(2)})"><ellipse rx="22" ry="16" fill="#1e1418"/><ellipse cx="-14" cy="-20" rx="20" ry="11" fill="#cfe8ff" stroke="#1e1418" stroke-width="3" opacity=".9" transform="rotate(${(Math.sin(T * 90) * 30).toFixed(0)})"/><ellipse cx="14" cy="-20" rx="20" ry="11" fill="#cfe8ff" stroke="#1e1418" stroke-width="3" opacity=".9" transform="rotate(${(-Math.sin(T * 90) * 30).toFixed(0)})"/><circle cx="-8" cy="-2" r="5" fill="#c8342c"/><circle cx="8" cy="-2" r="5" fill="#c8342c"/></g>`); };

// ---------- 15 · El vecino se parte de risa en la puerta: cabeza atrás, se dobla, lágrimas; el Cine suspira al fondo ----------
S.p15 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t;
  const ve = V3(4.2, 0, 1.6), iz = V3(2.6, 0, -.2);
  cam2(() => [PM(ve, 1.86, .45), HD(iz)], t, D, { yaw: -58, occ: .9, elev: -.35, side: -.25 }, { yaw: -64, occ: .76, elev: -.3, side: -.35 });
  const L = [PJV('granjero2d', iz, 1.75, t, { act: [[0, 'reposo'], [.5, 'encoge', { dur: .5 }]], faces: [[0, 'aburrido']], life: { seed: 1, look: [.6, 0] } }),
    PJV('vecino2d', ve, 1.86, t, { flip: true, act: [[0, 'risaAtras', { shake: 4 }], [.75, 'tripaRisa', { dur: .3, shake: 5 }]], faces: [[0, 'risa'], [.75, 'lagrimas']], o: { tearT: T, invierno: 1 }, life: { seed: 2 } })];
  return `<g transform="${shake(t, .75, 6)}">${out(L)}</g>`; };

// ---------- 16 · DÍA 5: la pizarra sube 22 → 23 → 24; grúa que sube con los números; el Cine se acerca con ojos como platos ----------
S.p16 = (t, D, B) => { setup(t, 'barn', 'establo'); const T = t, tSu = wd(B, 'subir');
  W.setDay(5); W.setChalk(t < tSu - .5 ? 22 : t < tSu ? 23 : 24);
  const iz = V3(2.05, 0, -5.6);
  cam2(() => [PM(iz, 1.75, .45), OB(1.4, 2.0, -6.0, .95, .72)], t, D, { yaw: 16, occ: 1.08, elev: 0, aim: -.1 }, { yaw: 6, occ: 1.15, elev: .4, aim: .15 });
  const L = [PJV('granjero2d', iz, 1.75, t, { flip: true, act: [[0, 'barbilla'], [tSu - .4, 'jarras', { dur: .3 }]], faces: [[0, 'duda'], [tSu - .5, 'platos']], o: { lean: -5 * seg(t, 0, D) }, life: { seed: 1, look: [-.8, -.8] } })];
  const num = P3(1.4, 2.5, -5.96);
  return out(L, t > tSu - .5 ? sparkle(num.x, num.y, T, tSu - .5, 8, 160) + (t > tSu ? sparkle(num.x, num.y, T, tSu, 8, 160) : '') : ''); };

// ---------- 17 · DÍA 10: escribe el 27 en amarillo y salta con los brazos arriba (tiza en la mano); la luz se vuelve dorada ----------
S.p17 = (t, D, B) => { const T = t, tV = wd(B, 'veintisiete'), tJ = tV + .35, gold = clamp((t - tJ) / .6);
  setup(t, 'barn', gold >= 1 ? 'establo27' : 'establo'); W.setDay(10); W.setChalk(t < tV - .3 ? 24 : { n: 27, w: clamp((t - tV + .3) / .45) });
  const iz = V3(2.0, 0, -5.6);
  cam2(() => [PM(iz, 1.75, .45), OB(1.4, 2.0, -6.0, .95, .72), OB(iz.x, 1.6, iz.z, 1.0, .55)], t, D, { yaw: 18, occ: 1.08 }, { yaw: 30, occ: .92 });
  const num = P3(1.4, 2.5, -5.96), tgt = aimAt('granjero2d', iz, 1.75, num, 'R', true, 640);
  const act = [[0, 'escribe', { R: { h: tgt, out: 'down', prop: 'chalk', ps: 2.6 }, wig: 14, wigF: 4, wigY: 10 }], [tJ - .1, 'brazosArriba', { dur: .2, jump: 220, jumpT: .55, R: { d: [110, -560], hand: 'fist', prop: 'chalk', ps: 2.6 } }]];
  const L = [PJV('granjero2d', iz, 1.75, t, { flip: true, act, faces: [[0, 'concentrado'], [tJ - .1, 'risa']], life: { seed: 1, look: [-.7, -.8] } })];
  return out(L, (t > tV ? sparkle(num.x, num.y, T, tV + .1, 14, 300) : '') + (gold < 1 ? warm(gold, '#ffb060', .5) : '')); };

// ---------- 18 · El establo de al lado, más oscuro: el vecino suda junto a la estufa, se le escurren las vitaminas; termina en su 22 ----------
S.p18 = (t, D, B) => { setup(t, 'vbarn', 'vecinoMal'); const T = t, tVi = wd(B, 'vitaminas'), t22 = wd(B, 'veintidos');
  const ve = V3(5003.0, 0, -3.5);
  camC(camMixA(frm([PM(ve, 1.86, .45)], { yaw: 30 - 22 * eM(clamp(t / t22)), occ: .86 + .14 * clamp(t / t22) }), { pos: [5002.0, 2.2, -3.1], look: [5001.6, 2.4, -6.0], fov: 40 }, eM(clamp((t - (t22 - 1.0)) / 1.0))));
  if (t > t22) { const c = W.camera; c.position.z -= (t - t22) * .35; c.fov -= (t - t22) * 2; c.updateProjectionMatrix(); c.updateMatrixWorld(); }
  const act = [[0, 'levanta', { R: { prop: 'bottle', ps: 1.2, d: [140, -200], out: 'down' } }], [tVi + .1, 'encoge', { dur: .3 }]];
  const L = [...VC.map((cx, i) => COW(V3(cx, 0, -4.5 + (i % 2) * .12), T, { var: ['blanca', 'frisona', 'parda'][i], q34: 1, seed: 20 + i * 5, tag: [61, 74, 88][i], blink: 1 }, 'relajada', {}, true)),
    PJV('vecino2d', ve, 1.86, t, { flip: true, parcial: true, act, faces: [[0, 'sudor'], [tVi + .1, 'platos'], [t22 - .2, 'tristeza']], life: { seed: 2, look: [-.6, -.6] } })];
  const hd = scr(ve, 1.86, 595, 700), bt = hand('vecino2d', ve, 1.86, act, Math.min(t, tVi), 'R', true), fall = t - tVi - .1;
  const bot = fall > 0 ? `<g transform="translate(${bt.x.toFixed(0)},${(bt.y + 900 * fall * fall * bt.s * 4).toFixed(0)}) rotate(${(fall * 400).toFixed(0)})">${ACT.prop('bottle', [0, 0], [1, 0], bt.s * 1.2)}</g>` : '';
  return out(L, sweatStream(hd, T, hd.s) + bot + pills(bt, T, tVi + .35, bt.s)); };

// ---------- 19 · ¿Por qué? — el Cine se rasca la cabeza ----------
S.p19 = (t, D, B) => { setup(t, 'barn', 'establo27'); const T = t, iz = V3(.9, 0, -2.6);
  cam2(() => [PM(iz, 1.75, .42)], t, D, { yaw: -22, occ: .82 }, { yaw: -6, occ: .92 });
  return out([COW(V3(-.75, 0, -4.5), T, { var: 'frisona', q34: -1, vr: 1, screenShow: 1, seed: 2, tag: 14 }, 'relajada', {}, true), PJV('granjero2d', iz, 1.75, t, { act: [[0, 'rascaCabeza', { wig: 25, wigF: 4, R: { d: [-20, -640], hand: 'open', out: 'out', front: 1 } }]], faces: [[0, 'duda']], life: { seed: 1, look: [0, -.3] } })]); };

// ---------- 20 · La vaca del vecino, estresada junto a la estufa (suda, ojos como platos, tiembla, cola que azota); el vecino enseña el cubo VACÍO con pena ----------
S.p20 = (t, D, B) => { setup(t, 'vbarn', 'vecinoMal'); const T = t, cF = V3(4998.35, 0, -4.5), ve = V3(4999.35, 0, -3.7), tR = wd(B, 'retiene');
  cam2(() => [CHh(cF), PM(ve, 1.86, .45)], t, D, { yaw: -18, occ: .95 }, { yaw: -6, occ: 1.05 });
  const tr = Math.sin(T * 38) * 5;
  const act = [[0, 'reposo'], [tR - .2, { L: { d: [-10, 470] }, R: { d: [60, -120], out: 'down', front: 1 } }, { dur: .3 }]];
  const L = [COW(cF, T, { var: 'parda', seed: 30, tag: 88, head: [tr, 0, Math.sin(T * 31) * 2], earL: -20, earR: -20 }, 'sorpresa', { tail: Math.sin(T * 9) * 40 }, true),
    PJV('vecino2d', ve, 1.86, t, { flip: true, act, faces: [[0, 'sudor'], [tR, 'tristeza']], life: { seed: 2, look: [-.4, .3] } })];
  const hb = hand('vecino2d', ve, 1.86, act, t, 'R', true), hd = cowPt(cF, 595, 700);
  const heat = [0, 1, 2].map(k => `<path d="M${(900 + k * 50).toFixed(0)},${(1100 - ((T * 120 + k * 90) % 300)).toFixed(0)} q15,-30 0,-60 q-15,-30 0,-60" stroke="#ffcf8a" stroke-width="7" fill="none" opacity=".45"/>`).join('');
  return out(L, heat + sweatStream(hd, T, hd.s) + (t > tR - .1 ? bucket({ x: hb.x, y: hb.y + 40 }, hb.s * 1.25, 0, -25) : '')); };

// ---------- 21 · La vaca del Cine, tranquila con su visor: corazones y un chorro de leche que cae en el cubo ----------
S.p21 = (t, D, B) => { setup(t, 'barn', 'establo27'); const T = t, cF = V3(.75, 0, -4.45);
  go(t, D, pc([.75, 0, -4.45], -14, 2.9, 1.25, .95, 40), pc([.75, 0, -4.45], -8, 2.6, 1.2, .9, 40));
  const L = [COW(cF, T, { var: 'gorda', seed: 7, tag: 33, vr: 1, screenShow: 1, head: [0, 0, SWAY(T, 5)] }, 'feliz')];
  const ud = cowPt(cF, 595, 1745), bk = cowPt(cF, 700, 2080), top = cowPt(cF, 595, 560);
  return out(L, hearts(top, T, 3) + bucket(bk, ud.s * 1.0, clamp(t / D)) + stream(ud, { x: bk.x, y: bk.y - 150 * ud.s * 1.0 }, T, 18 * ud.s * 4)); };

// ---------- 22 · A) la vaca con el visor baja la cabeza al comedero y mastica feliz (en el visor, hierba) · B) el Cine se ríe con el pulgar arriba ----------
S.p22 = (t, D, B) => { setup(t, 'barn', 'establo27'); const T = t, cF = V3(.75, 0, -4.45), tC = D * .55;
  if (t < tC) { go(t, tC, pc([.75, 0, -4.45], -16, 2.7, 1.3, 1.05, 40), pc([.75, 0, -4.45], 8, 2.45, 1.25, 1.0, 40));
    const dip = Math.max(0, Math.sin(T * 2.6)) * 34;
    const L = [COW(cF, T, { var: 'gorda', seed: 7, tag: 33, vr: 1, screenShow: 1, head: [0, dip, SWAY(T, 4)] }, 'feliz', { chew: Math.sin(T * 7) }, true)];
    const top = cowPt(cF, 595, 560); return out(L, hearts(top, T, 3)); }
  const u = t - tC, iz = V3(1.7, 0, -3.6);
  cam2(() => [PM(iz, 1.75, .45), CHh(cF)], u, D - tC, { yaw: 18, occ: .95 }, { yaw: 6, occ: 1.05 });
  return out([COW(cF, T, { var: 'gorda', seed: 7, tag: 33, vr: 1, screenShow: 1, head: [0, Math.max(0, Math.sin(T * 2.6)) * 34, SWAY(T, 4)] }, 'feliz', { chew: Math.sin(T * 7) }, true),
    PJV('granjero2d', iz, 1.75, u, { flip: true, act: [[0, 'pulgar']], faces: [[0, 'risa']], o: { lean: Math.sin(T * 9) * 2 }, life: { seed: 1, look: [-.6, 0] } })]); };

// ---------- 23 · La tele: el experto (bata y corbata, sin gafas) niega; el Cine, brazos cruzados; lateral hasta la pizarra: 27 ----------
S.p23 = (t, D, B) => { setup(t, 'barn', 'establo27'); const T = t, tP = wd(B, 'pero'), k = eM(clamp(t / D));
  const iz = V3(-5.0, 0, -.6);
  camC(camMixA(camMixA(pc([-6.0, 0, -1.6], 60, 4.2, 1.5, 1.5, 40), pc([-6.0, 0, -1.6], 50, 3.8, 1.5, 1.55, 40), eM(clamp(k / .6))), { pos: [-.2, 1.9, -2.2], look: [1.4, 2.35, -6.0], fov: 40 }, k < .6 ? 0 : eM((k - .6) / .4)));
  const L = [PJV('granjero2d', iz, 1.75, t, { flip: true, act: [[0, 'cruzado'], [tP, 'señala', { dur: .3 }]], faces: [[0, 'duda'], [tP, 'confiado']], life: { seed: 1, look: [-.8, 0] } })];
  return out(L); };

// ---------- 24 · Pide por teléfono; caen DIEZ cajas GAFAS VR, una por pulso, y se apilan (abajo, fuera del subtítulo) ----------
S.p24 = (t, D, B) => { setup(t, 'barn', 'establo27'); const T = t, tD = wd(B, 'diez');
  const iz = V3(4.5, 0, .35);
  cam2(() => [PM(iz, 1.75, .45), OB(5.27, .3, -.3, 1.6, .5)], t, D, { yaw: -28, occ: .9, aim: -.3 }, { yaw: -12, occ: .98, aim: -.3 });
  for (let k = 0; k < 10; k++) { const g = W.G[`barn_bx${k}`]; if (!g) continue; const tk = t - tD - k * .08; g.visible = tk > -.35; const fall = Math.max(0, -tk); const b = tk > 0 && tk < .2 ? Math.sin(tk / .2 * Math.PI) * .06 : 0; g.position.y = fall * fall * 18 + b; }
  const L = [PJV('granjero2d', iz, 1.75, t, { act: [[0, 'manoOreja']], faces: [[0, 'feliz'], [tD + .3, 'platos']], life: { seed: 1, words: LIFE.words(B, CUR, 0), look: [.6, -.2] } })];
  return out(L); };

// ---------- 25 · El establo largo en penumbra: filas sin fin; se encienden 12 visores en ola; el Cine, pequeño, abre los brazos ----------
S.p25 = (t, D, B) => { setup(t, 'long', 'sueno'); const T = t, L0 = 4000, tC = wd(B, 'ciento');
  camK(eM(clamp(t / D)), [L0 + 1.3, 1.5, 1.0], [L0 + 1.0, 1.4, -6], 40, [L0 + 1.4, 3.0, 7.5], [L0 + .9, 1.0, -14], 46);
  const L = []; let n = 0;
  for (let r = 0; r < 14; r++) for (const sd of [-1, 1]) { const z = -3 - r * 2.6, x = L0 + sd * 2.6; const lit = n < 12 && r < 6; const on = lit && t > tC - .6 + n * .07; L.push(COW(V3(x, 0, z), T, { var: ['frisona', 'gorda', 'parda', 'negra'][(r + (sd > 0 ? 1 : 0)) % 4], seed: r * 2 + (sd > 0 ? 1 : 0), vr: on ? 1 : 0, screenShow: on ? 1 : 0, tag: 10 + r * 3 }, on ? 'feliz' : 'serio', {}, true)); if (lit) n++; }
  L.push(PJV('granjero2d', V3(L0 + 1.0, 0, -4.5), 1.75, t, { act: [[0, 'reposo'], [tC - .5, 'brazosArribaGrito', { dur: .4 }]], faces: [[0, 'feliz'], [tC, 'risa']], life: { seed: 1 } }));
  return out(L); };

// ---------- 26 · El vecino vuelve a la tienda (campanilla); el tendero le ofrece PIENSO y él lo aparta con la mano ----------
S.p26 = (t, D, B) => { setup(t, 'shop', 'tienda'); const T = t, tN = wd(B, 'no');
  const z = 1.6 - 1.7 * seg(t, 0, tN - .3), ve = V3(5999.6, 0, z), te = V3(6000.3, 0, -1.7);
  cam2(tt => [PM(V3(5999.55, 0, 1.6 - 1.7 * seg(tt, 0, tN - .3)), 1.86, .5), HD(te, 1.84)], t, D, { yaw: -24, occ: 1.02 }, { yaw: -8, occ: 1.1 }, { ahead: .3, back: .2 });
  const bell = t < .6 ? `<g transform="translate(150,330) rotate(${(Math.sin(T * 30) * 25 * (1 - t / .6)).toFixed(0)})"><path d="M0,-40 C40,-40 50,10 60,40 L-60,40 C-50,10 -40,-40 0,-40Z" fill="#e8b54a" stroke="#1e1313" stroke-width="8"/><circle cy="50" r="14" fill="#8a6418" stroke="#1e1313" stroke-width="6"/></g>` : '';
  const L = [PJV('abuelo2d', te, 1.84, t, { flip: true, act: [[0, 'reposo'], [tN - 1.0, 'ofrece', { L: { prop: 'sack', ps: 1.0 } }]], faces: [[0, 'feliz'], [tN + .2, 'sorpresaBoca']], life: { seed: 5 } }),
    PJV('vecino2d', ve, 1.86, t, { act: [[0, 'encorvado'], [tN - .1, 'empuja', { dur: .25 }]], faces: [[0, 'tristeza'], [tN, 'duda']], walk: t < tN - .3 ? walkPh(1.6 - z) : null, o: { invierno: 1 }, life: { seed: 2, look: [.6, 0] } })];
  return out(L, bell); };

// ---------- 27 · Señala la caja GAFAS VR (dedo enorme); el tendero, ojos como platos · luego, SIN VOZ: el chiste final ----------
S.p27 = (t, D, B) => { const T = t, tE = Math.min(D - 1.2, wd(B, 'gafas') + .5);
  if (t < tE) { setup(t, 'shop', 'tienda'); const ve = V3(6000.75, 0, -.55), te = V3(5999.75, 0, -1.6);
    cam2(() => [PM(ve, 1.86, .55), HD(te, 1.84)], t, tE, { yaw: -12, occ: .8, elev: -.2 }, { yaw: 4, occ: .86, elev: -.2 });
    return out([PJV('abuelo2d', te, 1.84, t, { act: [[0, 'cargaDos']], faces: [[0, 'platos']], life: { seed: 5, look: [.8, 0] } }),
      PJV('vecino2d', ve, 1.86, t, { act: [[0, 'señala', { R: { d: [420, -260], hand: 'point', hs: 1.5, out: 'down', front: 1 } }]], faces: [[0, 'confiado']], o: { invierno: 1 }, life: { seed: 2, look: [.8, -.2] } })]); }
  // chiste final: el establo del vecino con la estufa apagada; UNA vaca con el visor que ha comprado se balancea feliz; el vecino se asoma… y se balancea él también
  setup(t, 'vbarn', 'vecinoFrio'); W.stove(0); const u = t - tE, cF = V3(4996.85, 0, -4.4), ve = V3(4998.0, 0, -3.6);
  cam2(() => [PM(ve, 1.86, .45), CHh(cF)], u, D - tE, { yaw: -6, occ: .86 }, { yaw: -24, occ: .72 });
  const peek = clamp((u - .4) / .4), sway = u > 1.0;
  const L = [COW(cF, T, { var: 'frisona', q34: 1, seed: 25, tag: 74, vr: 1, screenShow: 1, head: [0, 0, SWAY(T, 7)] }, 'feliz'),
    PJV('vecino2d', ve, 1.86, u, { flip: true, act: [[0, 'cruzado'], [1.0, 'reposo', { dur: .4 }]], faces: [[0, 'duda'], [1.0, 'feliz']], o: { lean: 14 * peek * (sway ? .4 : 1) + (sway ? SWAY(T, 8) : 0) }, life: { seed: 2, look: [-.8, .2] } })];
  return out(L, sway ? notes(T, 5) : ''); };

Object.keys(S).forEach(k => { const f = S[k]; S[k] = (t, D, B) => { CUR = k; const r = f(t, D, B); W.render(); return r; }; });
