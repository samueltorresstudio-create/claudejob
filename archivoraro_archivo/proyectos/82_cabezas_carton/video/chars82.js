// chars82.js — reparto del 82 con los CUERPOS DEL BOCETO (cuerpo()) + caras de calco + sombra suave, vestidos de 1.ª Guerra Mundial.
const TKc = '#0e0c10';
const PAL82 = {
  KAKI: ['#9a8a58', '#86764a', '#6a5c38', '#3e3420', '#c4b47e', '#e0d4a4'],
  KAKI2: ['#7e7448', '#6a603a', '#544a2c', '#2e2818', '#a89c6a', '#cfc496'],
  GRIS: ['#8a9098', '#6e747e', '#545a64', '#343840', '#b4bac4', '#dde2ea'],
};
// guerrera: cuello alto, 4 botones, dos bolsillos de pecho con solapa, cinturón con hebilla y correa cruzada
ROPA.guerrera = (P, y0, y1) => { const c = window.__ROPAC || PAL82.KAKI, W = P.wt * .62, by = y0 + P.h * .64;
  return `<path d="M${595 - 120},${y0 - 10} L595,${y0 + 70} L${595 + 120},${y0 - 10}" fill="${c[2]}" stroke="${TKc}" stroke-width="8"/>
  ${[-1, 1].map(sd => `<rect x="${595 + sd * W * .55 - 70}" y="${y0 + P.h * .2}" width="140" height="120" rx="10" fill="${c[1]}" stroke="${TKc}" stroke-width="8"/><path d="M${595 + sd * W * .55 - 74},${y0 + P.h * .2} L${595 + sd * W * .55 + 74},${y0 + P.h * .2} L${595 + sd * W * .55},${y0 + P.h * .2 + 50}Z" fill="${c[2]}" stroke="${TKc}" stroke-width="6"/>`).join('')}
  ${[0, 1, 2, 3].map(i => `<circle cx="595" cy="${y0 + 120 + i * (P.h * .5 - 120) / 3}" r="15" fill="#c8a848" stroke="${TKc}" stroke-width="5"/>`).join('')}
  <rect x="150" y="${by}" width="900" height="64" fill="#5a4426" stroke="${TKc}" stroke-width="8"/><rect x="${595 - 42}" y="${by - 8}" width="84" height="80" rx="8" fill="none" stroke="#c8a848" stroke-width="12"/>
  <path d="M${595 + W},${y0 + 30} L${595 - W * .8},${by}" stroke="#5a4026" stroke-width="40" stroke-linecap="round"/><path d="M${595 + W},${y0 + 30} L${595 - W * .8},${by}" stroke="#7a5836" stroke-width="10" opacity=".7"/>`; };
ROPA.sargento = (P, y0, y1) => ROPA.guerrera(P, y0, y1) + [0, 1, 2].map(k => `<path d="M${595 - P.wt * .9},${y0 + 200 + k * 40} L${595 - P.wt * .75},${y0 + 170 + k * 40} L${595 - P.wt * .6},${y0 + 200 + k * 40}" stroke="#e8c860" stroke-width="16" fill="none" stroke-linejoin="round"/>`).join('');
ROPA.enemigo = (P, y0, y1) => { const c = PAL82.GRIS, by = y0 + P.h * .64; return `${[0, 1, 2, 3, 4].map(i => `<circle cx="595" cy="${y0 + 110 + i * 90}" r="14" fill="#c8ccd4" stroke="${TKc}" stroke-width="5"/>`).join('')}
  <rect x="150" y="${by}" width="900" height="60" fill="#2e2a26" stroke="${TKc}" stroke-width="8"/><rect x="${595 - 40}" y="${by - 6}" width="80" height="72" rx="8" fill="#9aa0a8" stroke="${TKc}" stroke-width="7"/>`; };
// casco plano «de plato» (Brodie) — ala ancha y cúpula baja, asentado en la frente
// logo del canal pintado en el casco (carpeta con ojo), curvado con la cúpula
// logo en el casco: solo la carpeta con el ojo, grande, recto y centrado en la cúpula, con la luz del casco encima
const helmetLogo = (id = 'h') => `<defs><linearGradient id="${id}Lf" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#f6d670"/><stop offset=".55" stop-color="#e6bd4e"/><stop offset="1" stop-color="#b98f2e"/></linearGradient>
  <linearGradient id="${id}Lf2" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#e2ba4f"/><stop offset="1" stop-color="#a98128"/></linearGradient></defs>
  <g transform="translate(590,448) scale(.58,.52)" stroke-linejoin="round">
  <path d="M-250,-150 L-90,-150 L-50,-110 L250,-110 L250,170 L-250,170Z" fill="url(#${id}Lf)" stroke="#1a1214" stroke-width="26"/>
  <path d="M-250,-80 L250,-80 L250,170 L-250,170Z" fill="url(#${id}Lf2)"/><path d="M-250,170 L-250,-150 L-90,-150 L-50,-110 L250,-110 L250,170Z" fill="none" stroke="#1a1214" stroke-width="26"/>
  <path d="M-160,40 Q0,-78 160,40 Q0,158 -160,40Z" fill="#14151a"/><circle cx="0" cy="40" r="50" fill="#ecc65a"/><circle cx="0" cy="40" r="22" fill="#14151a"/><circle cx="14" cy="26" r="9" fill="#fff4d0"/>
  <path d="M-215,-125 L-110,-125" stroke="#fff6d8" stroke-width="16" stroke-linecap="round" opacity=".6"/></g>`;
const HELMET_LOGO = typeof window !== 'undefined' && window.HELMET_LOGO !== undefined ? window.HELMET_LOGO : true;
function brodie(id, c) { return `<defs><radialGradient id="${id}Br" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="${c[4]}"/><stop offset=".4" stop-color="${c[0]}"/><stop offset="1" stop-color="${c[3]}"/></radialGradient></defs>
  <path d="M90,560 C150,520 1030,520 1090,560 C1110,600 1060,625 590,628 C120,625 70,600 90,560Z" fill="${c[1]}" stroke="${TKc}" stroke-width="16"/>
  <path d="M250,560 C250,380 400,300 590,298 C780,300 930,380 930,560 C800,590 380,590 250,560Z" fill="url(#${id}Br)" stroke="${TKc}" stroke-width="16"/>
  <path d="M330,440 C390,370 480,340 580,336" stroke="${c[5]}" stroke-width="20" fill="none" stroke-linecap="round" opacity=".55"/>
  <path d="M260,620 L250,760 M920,620 L930,760" stroke="#4a3a22" stroke-width="12"/>${HELMET_LOGO ? helmetLogo(id) : ''}`; }
function stahl(id, c) { return `<defs><radialGradient id="${id}St" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="${c[4]}"/><stop offset=".4" stop-color="${c[0]}"/><stop offset="1" stop-color="${c[3]}"/></radialGradient></defs>
  <path d="M196,640 C170,420 330,300 595,296 C860,300 1020,420 994,640 C1010,700 1020,760 990,800 L930,760 C900,700 880,660 860,640 L330,640 C310,660 290,700 260,760 L200,800 C170,760 180,700 196,640Z" fill="url(#${id}St)" stroke="${TKc}" stroke-width="16" stroke-linejoin="round"/>
  <path d="M330,640 L860,640" stroke="${c[2]}" stroke-width="14"/><path d="M320,440 C380,370 480,340 580,336" stroke="${c[5]}" stroke-width="20" fill="none" stroke-linecap="round" opacity=".5"/>`; }
// gorra de cuartel (la que le roba a un compañero para la cabeza de cartón)
const gorra = (c = PAL82.KAKI) => `<path d="M260,520 C260,380 420,330 590,330 C760,330 920,380 920,520 C800,545 380,545 260,520Z" fill="${c[0]}" stroke="${TKc}" stroke-width="16"/>
  <path d="M250,515 C380,560 800,560 930,515 L960,560 C800,620 380,620 220,560Z" fill="${c[2]}" stroke="${TKc}" stroke-width="14"/><path d="M560,560 C620,640 760,650 860,600 L840,575 C760,600 650,600 590,560Z" fill="#2a2216" stroke="${TKc}" stroke-width="10"/>`;
// geometría de cada cara de calco: centro de los ojos y de la boca (para que gafas y bigote sigan a la cara)
const _CG = {};
function calcoGeom(f) { if (f === '__m' && typeof CARAS_CALCO !== 'undefined' && CARAS_CALCO.__mf) f = CARAS_CALCO.__mf;   // cara transformándose/hablando: usa la geometría de la cara real (no la temporal)
  if (_CG[f]) return _CG[f]; const P = (typeof CARAS_CALCO !== 'undefined' ? CARAS_CALCO : {})[f]; if (!P) return null;
  const B = P.split(/(?=M)/).map(q => { const n = q.match(/-?[\d.]+/g).map(Number), xs = n.filter((_, i) => i % 2 == 0), ys = n.filter((_, i) => i % 2 == 1);
    const b = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]; return { b, a: (b[2] - b[0]) * (b[3] - b[1]), cx: (b[0] + b[2]) / 2, cy: (b[1] + b[3]) / 2 }; }).filter(o => o.a > 500);
  const myc = Math.max(...B.map(o => o.cy)), mouth = B.filter(o => o.cy > myc - 60).sort((a, b) => b.a - a.a)[0] || { cx: 595, b: [0, 960, 0, 1000] };
  const rest = B.filter(o => o !== mouth && o.cy < mouth.b[1] - 10).sort((a, b) => b.cy - a.cy);
  let L = null, R = null; for (const o of rest) { if (o.cx < 595 && !L) L = o; if (o.cx >= 595 && !R) R = o; }
  const eyeY = o => o.b[3] - Math.min(45, (o.b[3] - o.b[1]) * .45);   // si ojo y ceja van juntos, el ojo es la parte de abajo
  return _CG[f] = { L: L ? [L.cx, eyeY(L)] : [512, 848], R: R ? [R.cx, eyeY(R)] : [698, 848], m: [mouth.cx, mouth.b[1]] }; }
const lookSh = () => { const lk = window.__LOOK || [0, 0]; return Math.max(-40, Math.min(40, lk[0] * 1.2)); };
function glasses2(f, col, r) { const g = calcoGeom(f) || { L: [512, 848], R: [698, 848] }, [a, b] = [g.L, g.R], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  return `<g transform="translate(${lookSh()},0)"><circle cx="${a[0]}" cy="${a[1]}" r="${r}" fill="#dfeef4" fill-opacity=".16" stroke="${col}" stroke-width="13"/><circle cx="${b[0]}" cy="${b[1]}" r="${r}" fill="#dfeef4" fill-opacity=".16" stroke="${col}" stroke-width="13"/>
   <path d="M${a[0] + r},${a[1] - 6} Q${m[0]},${m[1] - 22} ${b[0] - r},${b[1] - 6}" stroke="${col}" stroke-width="11" fill="none"/><path d="M${a[0] - r},${a[1] - 10} L240,${a[1] - 40} M${b[0] + r},${b[1] - 10} L940,${b[1] - 40}" stroke="${col}" stroke-width="10"/></g>`; }
const MUS = 'M500,934 C556,922 634,922 690,934 C726,948 756,966 774,988 C778,998 772,1004 762,1004 C700,1002 646,996 595,992 C544,996 490,1002 428,1004 C418,1004 412,998 416,988 C434,966 464,948 500,934Z';
function mustache2(id, f) { const g = calcoGeom(f), m = g ? g.m : [595, 1000];   // el bigote se apoya justo encima de la boca
  return `<g transform="translate(${(lookSh() + m[0] - 595).toFixed(1)},${(Math.min(m[1], 1010) - 996).toFixed(1)}) translate(595,970) scale(.82) translate(-595,-970)">${mustache(id, MUS, '#4a3020', '#6a4630')}</g>`; }
// reparto: tipo de cuerpo (boceto), ropa, paleta, casco, extras de cara
const CAST82 = {
  tit: { tipo: 'normal', ropa: 'guerrera', pal: 'KAKI', hat: id => `<g transform="translate(0,-70) rotate(-4,590,600)">${brodie(id, PAL82.KAKI)}</g>` },
  sar: { tipo: 'fuerte', ropa: 'sargento', pal: 'KAKI2', hat: id => `<g transform="translate(0,-75)">${brodie(id, PAL82.KAKI2)}</g>`,
    faceTop: (id, f) => mustache2(id, f) },
  gor: { tipo: 'gordo', ropa: 'guerrera', pal: 'KAKI', hat: id => `<g transform="translate(0,-70)">${brodie(id, PAL82.KAKI)}</g>` },
  baj: { tipo: 'bajito', ropa: 'guerrera', pal: 'KAKI', hat: id => `<g transform="translate(0,-70) rotate(5,590,600)">${brodie(id, PAL82.KAKI)}</g>`, faceTop: (id, f) => glasses2(f, '#3a2a20', 80) },
  fra: { tipo: 'flaco', ropa: 'enemigo', pal: 'GRIS', hat: id => stahl(id, PAL82.GRIS) },
};
// ---------- LA CABEZA DE CARTÓN (papel maché pintado) ----------
// face: cara de calco pintada; cig: cigarro (0/1) con brasa; smoke: fase del humo; holes: 0 nada, 1 agujero en la frente; back: vista de la nuca (con su agujero)

// ---------- cara que se va pintando (06-12-2026, vídeo 82): r 0..1, trazo a trazo con barrido; devuelve svg y punta del pincel ----------
function paintFace(face, r, id) { const S = CARAS_CALCO[face].split(/(?=M)/), info = S.map(q => { const n = q.match(/-?[\d.]+/g).map(Number), xs = n.filter((_, i) => i % 2 == 0), ys = n.filter((_, i) => i % 2); return { x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys) }; });
  const my = Math.max(...info.map(o => o.y1)), ord = info.map((o, i) => i).sort((a, b) => { const A = info[a], B = info[b], ma = A.y1 > my - 60, mb = B.y1 > my - 60; if (ma !== mb) return ma ? 1 : -1; const ba = A.y1 < 760, bb = B.y1 < 760; if (ba !== bb) return ba ? 1 : -1; return A.x0 - B.x0; });
  const n = ord.length, k = Math.min(n - 1, Math.floor(r * n)), f = Math.min(1, r * n - k); let svg = '', tip = null;
  ord.forEach((i, j) => { const o = info[i]; if (j < k || (j === k && f >= 1)) svg += `<path d="${S[i]}" fill="#2a1c18" fill-rule="evenodd" opacity=".92"/>`;
    else if (j === k && f > 0) { const x = o.x0 - 10 + (o.x1 - o.x0 + 20) * f; svg += `<clipPath id="${id}pc${j}"><rect x="${o.x0 - 20}" y="${o.y0 - 20}" width="${(x - o.x0 + 20).toFixed(1)}" height="${o.y1 - o.y0 + 40}"/></clipPath><path d="${S[i]}" clip-path="url(#${id}pc${j})" fill="#2a1c18" fill-rule="evenodd" opacity=".92"/>`;
      tip = [x, (o.y0 + o.y1) / 2 + Math.sin(f * 9) * (o.y1 - o.y0) * .3]; } });
  if (!tip) { const o = info[ord[Math.min(n - 1, k)]]; tip = r >= 1 ? [o.x1 + 40, o.y1 + 30] : [o.x0, (o.y0 + o.y1) / 2]; }
  return { svg, tip }; }
function cabezaCarton(o = {}) { const id = o.id || 'cc', R = 375, sm = o.smoke || 0;
  let s = `<defs><radialGradient id="${id}P" cx=".42" cy=".35" r=".7"><stop offset="0" stop-color="#f2e2c0"/><stop offset=".6" stop-color="#e0c89c"/><stop offset="1" stop-color="#b89a6c"/></radialGradient>
   <clipPath id="${id}Hc"><circle cx="590" cy="775" r="${R}"/></clipPath></defs>
   <circle cx="590" cy="775" r="${R}" fill="url(#${id}P)"/>
   <g clip-path="url(#${id}Hc)" opacity=".5">${[...Array(16)].map((_, i) => { const a = i * 1.7, x = 590 + Math.cos(a) * 200, y = 775 + Math.sin(a * 1.3) * 220; return `<path d="M${x - 150},${y - 30 + i % 3 * 20} L${x + 150},${y + 10 - i % 2 * 30}" stroke="${i % 2 ? '#c8ac80' : '#f8ecd4'}" stroke-width="${40 + i % 3 * 14}" stroke-linecap="round" opacity=".6"/>`; }).join('')}
   <text x="380" y="1040" font-family="serif" font-size="52" fill="#6a5a44" opacity=".45" transform="rotate(-12,380,1040)">DAILY · 1915</text></g>`;
  if (!o.back) {
    s += `<path d="M430,905 Q505,935 575,905 M615,905 Q690,935 760,905" stroke="#8a7a8a" stroke-width="16" fill="none" opacity="${(.75 * (o.bags ?? 1)).toFixed(2)}" stroke-linecap="round"/>`;   // ojeras pintadas
    if (o.reveal != null) s += paintFace(o.face || 'k_chulo', o.reveal, id).svg;
    else s += `<path d="${CARAS_CALCO[o.face || 'k_chulo']}" fill="#2a1c18" fill-rule="evenodd" opacity="${(.92 * (o.paint ?? 1)).toFixed(2)}"/>`;
    if (o.cig) s += `<g transform="translate(${(640 + (1 - (o.cigIn ?? 1)) * 420).toFixed(1)},985) rotate(12)" opacity="${Math.min(1, (o.cigIn ?? 1) * 4).toFixed(2)}"><rect x="0" y="-11" width="190" height="22" rx="6" fill="#f6f2ea" stroke="${TKc}" stroke-width="6"/><rect x="0" y="-11" width="40" height="22" fill="#d8a860" stroke="${TKc}" stroke-width="6"/>
      <circle cx="190" cy="0" r="${o.cig > 1 ? 15 : 12}" fill="#ff7a28"/><circle cx="192" cy="-2" r="6" fill="#ffe0a0"/></g>`;
    if (o.holes) s += `<g transform="translate(600,590)"><circle r="34" fill="#1a120c"/><circle r="34" fill="none" stroke="#8a6a40" stroke-width="10" stroke-dasharray="10 8"/>${[...Array(8)].map((_, i) => `<path d="M${Math.cos(i * .8) * 34},${Math.sin(i * .8) * 34} l${Math.cos(i * .8) * 30},${Math.sin(i * .8) * 30}" stroke="#a88a5a" stroke-width="8"/>`).join('')}</g>`;
  } else if (o.holes) s += `<g transform="translate(660,590)"><circle r="52" fill="#1a120c"/>${[...Array(10)].map((_, i) => `<path d="M${Math.cos(i * .63) * 50},${Math.sin(i * .63) * 50} l${Math.cos(i * .63) * 48},${Math.sin(i * .63) * 48}" stroke="#c8a87a" stroke-width="12"/>`).join('')}</g>`;
  s += `<circle cx="590" cy="775" r="${R}" fill="none" stroke="${TKc}" stroke-width="18"/>`;
  if ((o.cap ?? 1) > 0) { const c = o.cap ?? 1; s += `<g transform="translate(0,${(-(1 - c) * 500).toFixed(1)}) rotate(${(-(1 - c) * 25).toFixed(1)},590,500)" opacity="${Math.min(1, c * 3).toFixed(2)}">${gorra()}</g>`; }
  if (o.cig && sm > 0) s += [0, 1, 2].map(k => { const q = (sm + k / 3) % 1, x = 840 + Math.sin(q * 6 + k) * 40 * q, y = 1010 - q * 520; return `<circle cx="${x}" cy="${y}" r="${20 + q * 70}" fill="#e8e8e4" opacity="${(.55 * (1 - q)).toFixed(2)}"/>`; }).join('');
  if (o.stick !== false) s = `<path d="M590,1130 L590,${1130 + (o.stick || 900)}" stroke="#7a5030" stroke-width="44" stroke-linecap="round"/><path d="M590,1130 L590,${1130 + (o.stick || 900)}" stroke="#a87a4a" stroke-width="12" opacity=".6"/>` + s;
  return s; }
if (window.ACT && ACT.PROP) {
  ACT.PROP.pincel = s => `<g transform="scale(${s})"><path d="M0,0 L0,-200" stroke="#a87a4a" stroke-width="18" stroke-linecap="round"/><path d="M-10,-200 L10,-200 L4,-260 L-4,-260Z" fill="#2a1c18"/></g>`;
  ACT.PROP.varilla = s => `<g transform="scale(${s})"><path d="M-300,0 L300,0" stroke="#5a4a3a" stroke-width="12" stroke-linecap="round"/></g>`;
}
// ---------- parpadeo y labial sobre las caras de calco (06-12-2026, vídeo 82) ----------
// Se crean variantes numéricas del trazo: la boca se estira en vertical desde su borde de arriba (talk 0..1) y los ojos se aplastan (blink).
(function () { if (typeof CARAS_CALCO === 'undefined') return; const base = Object.assign({}, CARAS_CALCO);
  const subs = f => base[f].split(/(?=M)/);
  function variant(f, talk, blink) { const k = f + '~' + talk + '~' + blink; if (CARAS_CALCO[k]) return k; const g = calcoGeom(f); const S = subs(f);
    const info = S.map(q => { const n = q.match(/-?[\d.]+/g).map(Number), ys = n.filter((_, i) => i % 2), xs = n.filter((_, i) => i % 2 == 0); return { y0: Math.min(...ys), y1: Math.max(...ys), cx: (Math.min(...xs) + Math.max(...xs)) / 2, cy: (Math.min(...ys) + Math.max(...ys)) / 2, a: (Math.max(...xs) - Math.min(...xs)) * (Math.max(...ys) - Math.min(...ys)) }; });
    const myc = Math.max(...info.map(o => o.cy)); let mi = -1, best = 0; info.forEach((o, i) => { if (o.cy > myc - 60 && o.a > best) { best = o.a; mi = i; } });
    const my0 = info[mi].y0, NM = info.filter(o => o.y1 < my0 - 5), b0 = Math.min(...NM.map(o => o.y0)), b1 = Math.max(...NM.map(o => o.y1)), bl = b0 + .4 * (b1 - b0), ey = (bl + b1) / 2;
    const out = S.map((q, i) => { const o = info[i];
      if (o.cy >= my0 - 10 && talk > 0) { const sc = .55 + .9 * talk / 4; return q.replace(/(-?[\d.]+),(-?[\d.]+)/g, (m, x, y) => x + ',' + (my0 + (+y - my0) * sc).toFixed(1)); }
      if (blink && o.y1 < my0 - 5) { if (NM.some(p => p !== o && Math.abs(p.cx - o.cx) < 90 && p.cy > o.cy + 20)) return q;   // es ceja: no se toca
        if (o.y0 > bl - 20) { const c = o.y0 + (o.y1 - o.y0) * .6; return q.replace(/(-?[\d.]+),(-?[\d.]+)/g, (m, x, y) => x + ',' + (c + (+y - c) * .15).toFixed(1)); }
        return q.replace(/(-?[\d.]+),(-?[\d.]+)/g, (m, x, y) => x + ',' + (+y > bl ? ey + (+y - ey) * .15 : +y).toFixed(1)); }
      return q; });
    CARAS_CALCO[k] = out.join(''); _CG[k] = g; return k; }
  const prev = faceT; faceT = function (f, o, id) { if (base[f] && ((o.talk || 0) > .05 || (o.blink || 0) > .5)) f = variant(f, Math.round((o.talk || 0) * 4), (o.blink || 0) > .5 ? 1 : 0); return prev(f, o, id); };
})();
