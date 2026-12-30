// pinta91.js — pinta UN estado en la página de composición. s.mir = estado de lo que se ve en el espejo (se pinta antes y se pega dentro del marco).
// 97: cada personaje con `ag` avisa al agua (espuma y ondas a su alrededor)
const RX97 = { po: .25, sg: .16, f1: .355, f2: .145, ca: .41, m1: .32, m2: .14, m3: .195, fr: .245 };
const cuerpos = s => { if (!s.agua) return s; const A = {}; for (const k in s.agua) A[k] = Object.assign({}, s.agua[k], { b: [...(s.agua[k].b || [])] }); const chars = (s.chars || []).map(c => { if (!c.agua) return c; const w = A[c.agua], rx = c.rx || RX97[c.who] || .2, rz = c.rz || .17; if (!w) return Object.assign({}, c, { ag: undefined }); if (!c.sinOnda) w.b.push([c.foot[0] + (c.agx || 0), c.foot[2], rx + .015, rz + .015]); return Object.assign({ ag: w.y + (c.dag || 0), rx, rz, agt: s.t || 0 }, c); }); return Object.assign({}, s, { agua: A, chars }); };
module.exports = async function pinta(p, q, s) { s = cuerpos(s);
  const uno = async s => {
    const d = await p.evaluate(s => { const r = window.SHOT(Object.assign({}, s, { mir: null, chars: [], depth: true })); r.feet = (s.chars || []).map(c => c.foot.length === 3 ? c.foot : [c.foot[0], window.HGT(c.foot[0], c.foot[1]) + (c.dy || 0) + (c.air || 0), c.foot[1]]); return r; }, s);
    const chars = (s.chars || []).map((c, k) => Object.assign({}, c, { foot: d.feet[k], id: c.id || ('p' + k) }));
    await q.evaluate(async ([img, cam, chars, depth, sun, fx, bg]) => { window.__BGFX = bg; await DRAW2(cam, chars, img, depth, sun); if (fx && fx.length) FX(cam, fx); }, [d.img, d.cam, chars, d.depth, d.sun, s.fx || null, s.bgfx || null]);
  };
  if (s.mir) { await uno(s.mir); await q.evaluate(() => { const m = document.createElement('canvas'); m.width = 1080; m.height = 1920; m.getContext('2d').drawImage(document.getElementById('C'), 0, 0); window.__MIR = m; }); }
  await uno(s);
};
