// contacto97.js — manos que tocan de verdad. actua() deja c.agarra = {L:[x,y,peso], R:[x,y,peso]} con el punto del MUNDO que toca cada mano; aquí se recalcula el brazo con la inclinación, la cadera y el achatado finales.
// Orden en pasa97: miradas → vivir → golpes → ensucia → contacto → cuerpo (por tramos entre cortes) → remata → codos.
const PH = { po: [760, 830, 1.38], sg: [820, 940, 1.44], f1: [720, 840, 1.40], f2: [860, 840, 1.38], ca: [700, 860, 1.42], m1: [700, 840, 1.40], m2: [860, 820, 1.38], m3: [740, 840, 1.38], fr: [740, 840, 1.38] };
const HOM = { L: [305, 1260, -1], R: [888, 1270, 1] }, PI = Math.PI, r = (x, n = 1) => +x.toFixed(n), LEG = w => PH[w][0] + PH[w][1] + 1066 - 2100;
const gira = (x, y, a) => { const c = Math.cos(a * PI / 180), s = Math.sin(a * PI / 180); return [x * c - y * s, x * s + y * c]; };
function dmano(c, k, P) { const s = 1700 / PH[c.who][2], f = c.foot, q0 = gira((P[0] - f[0]) * s, -(P[1] - f[1]) * s, -(c.rot || 0)), SQ = c.squash || 0, x = q0[0] / (1 + .6 * SQ), up = -q0[1] / (1 - SQ), h0 = (c.legIK && c.legIK.hip) || [0, 0], h = c.cad ? [h0[0] + c.cad[0], h0[1] + c.cad[1]] : h0;
  const q = gira(x - h[0], 100 + LEG(c.who) - up - h[1], -(c.lean || 0)), [sx, sy, g] = HOM[k]; return [(q[0] + 595 - sx) * g, q[1] + 2000 - sy]; }
function contacto(F) { for (const f of F) for (const c of f.chars || []) { if (!c.agarra) continue; c.sujeta = c.sujeta || {}; for (const k of ['L', 'R']) { const A = c.agarra[k]; if (!A || A[2] < .02) continue; const d = dmano(c, k, A), o = c.pose[k].d, w = A[2]; c.pose[k] = { ...c.pose[k], d: [r(o[0] + (d[0] - o[0]) * w), r(o[1] + (d[1] - o[1]) * w)] }; if (w > .6) c.sujeta[k] = 1; } delete c.agarra; } return F; }
// después de cuerpo(): lo que lleva en la mano mantiene su ángulo en el mundo; el palo mordido sigue clavado en el barro; la cintura le dice al agua dónde está
function remata(F) { for (const f of F) for (const c of f.chars || []) { if (!c.pose || !PH[c.who]) continue; const I = c.legIK || {}, cb = I.comba || 0, le = c.lean || 0;
    for (const k of ['oL', 'oR']) if (c[k] && !c.libreAng) c[k] = { ...c[k], rr: r((c[k].rr || 0) - le - cb, 2) };
    const s = 1700 / PH[c.who][2], h = I.hip || [0, 0], TB = Math.tan(cb * PI / 180);
    if (c.agua) { const y = { A: f.agua && f.agua.A && f.agua.A.y, B: f.agua && f.agua.B && f.agua.B.y, T: f.agua && f.agua.T && f.agua.T.y }[c.agua]; if (y != null) { const alt = (y - c.foot[1]) * s - (100 + LEG(c.who)) + h[1]; c.agx = r((h[0] + Math.tan((le + cb) * PI / 180) * Math.max(-150, Math.min(700, alt))) / s, 4); } }
    if (c.muerde && c.clavo) { const m = c.head || [0, 0, 0], q = gira(0, 1000 - 1160, m[2]), bx = 590 + q[0] + m[0], by = 1160 + q[1] + m[1], X0 = bx - 595 - TB * (by - 2000), w = gira(X0, by - 2000, le), M = [c.foot[0] + (w[0] + h[0]) / s, c.foot[1] + (100 + LEG(c.who) - w[1] - h[1]) / s];      // la boca en el mundo
      const v = gira((c.clavo[0] - M[0]) * s, -(c.clavo[1] - M[1]) * s, -(le + m[2])); c.muerde = r(v[1], 0); c.muX = r(v[0], 0); } } return F; }
module.exports = { contacto, remata };
