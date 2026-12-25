// mov_v2.js (24-12-2026) · APROBADO: pasa por una lista de fotogramas y da inercia a los personajes. const { vivir } = require('./mov_v2.js'); vivir(F, 30)
// Cabeza, tronco y manos persiguen su pose con un muelle (llegan, se pasan un poco y se asientan), cada parte con su retraso; la pluma y el bigote cuelgan de la cabeza.
// ch.fijo = true: manos exactas (cuando tocan o sujetan algo). ch.quieto = true: no se toca.
const muelle = (f, z) => { let x = null, v = 0; const w = 2 * Math.PI * f; const s = (T, dt) => { if (x === null) { x = T; return x; } for (let i = 0; i < 4; i++) { const h = dt / 4; v += (w * w * (T - x) - 2 * z * w * v) * h; x += v * h; } return x; }; s.v = () => v; return s; };
const r = (x, n = 2) => +x.toFixed(n);
function vivir(F, fps = 30, CAMBIO = 6) { const M = {}, dt = 1 / fps;
  F.forEach((f, n) => { for (const c of f.chars || []) { if (c.quieto || !c.pose) continue; const id = c.id || c.who, t = n * dt;
    const m = M[id] = M[id] || { hx: muelle(3.4, .5), hy: muelle(3.6, .5), hr: muelle(2.9, .42), le: muelle(2.6, .55), sq: muelle(4.5, .45), Lx: muelle(3.3, .55), Ly: muelle(3.0, .5), Rx: muelle(3.1, .55), Ry: muelle(3.4, .5), pl: muelle(1.9, .2), bi: muelle(4, .3), fx: null, vx: 0, ca: c.face, de: c.face, n0: -99, fase: (id.charCodeAt(0) * 7 + id.length * 13) % 60 };
    // cambio de cara: 6 fotogramas con parpadeo y un gesto suave de cabeza
    if (c.face !== m.ca) { m.de = m.ca; m.ca = c.face; m.n0 = n; }
    const u = (n - m.n0 + 1) / CAMBIO, g = n - m.n0 < 9 ? Math.sin(Math.PI * (n - m.n0 + 1) / 9) : 0; if (u < 1) c.cara = { de: m.de, u: r(u, 3) };
    const h = c.head || [0, 0, 0], res = Math.sin(t * 2.1 + m.fase);
    c.head = [r(m.hx(h[0], dt)), r(m.hy(h[1] + 9 * g, dt) + 2 * res), r(m.hr(h[2] + 1.6 * g, dt) + .5 * Math.sin(t * 1.3 + m.fase))];
    c.lean = r(m.le(c.lean || 0, dt)); c.squash = r(m.sq(c.squash || 0, dt) + .006 * res, 4);
    if (!c.fijo) for (const k of ['L', 'R']) { const d = c.pose[k].d; c.pose[k].d = [r(m[k + 'x'](d[0], dt), 1), r(m[k + 'y'](d[1], dt) + 5 * res, 1)]; }
    const x = c.foot[0], y = c.foot[1], vx = m.fx === null ? 0 : (x - m.fx) / dt, vy = m.fy === undefined ? 0 : (y - m.fy) / dt; m.fx = x; m.fy = y;
    const tira = -vx * 9 - m.hr.v() * .16 - m.le.v() * .22 + vy * 7;   // lo que cuelga se queda atrás
    c.vida = { pluma: r(Math.max(-20, Math.min(20, m.pl(tira, dt) + 1.2 * Math.sin(t * 2.7)))), bigote: r(Math.max(-5, Math.min(5, m.bi(tira * .18, dt)))) };
    // parpadeo suelto cada 2,5 s, solo en caras de ojos de punto
    // (nunca pegado a un cambio de cara ni a un giro: se veía abrir los ojos un solo fotograma entre dos parpadeos)
    if ((n + m.fase) % 76 === 0) { m.pes = n - m.n0 > 16; for (let j = 1; j <= 14 && m.pes; j++) { const q = F[n + j] && (F[n + j].chars || []).find(q => (q.id || q.who) === id); if (q && (q.face !== c.face || (j < 5 && q.gira))) m.pes = false; } if (c.gira) m.pes = false; }
    if ((n + m.fase) % 76 < 5 && m.pes && !c.cara && /k_(chulo|malvado|preocupado|dudoso)$/.test(c.face)) c.cara = { de: c.face, u: [.24, .5, .5, .68, .84][(n + m.fase) % 76], solo: 1 }; } });
  return F; }
module.exports = { vivir, muelle };
