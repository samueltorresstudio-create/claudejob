// pinta91.js — pinta UN estado en la página de composición. s.mir = estado de lo que se ve en el espejo (se pinta antes y se pega dentro del marco).
module.exports = async function pinta(p, q, s) {
  const uno = async s => {
    const d = await p.evaluate(s => { const r = window.SHOT(Object.assign({}, s, { mir: null, chars: [], depth: true })); r.feet = (s.chars || []).map(c => c.foot.length === 3 ? c.foot : [c.foot[0], window.HGT(c.foot[0], c.foot[1]) + (c.dy || 0) + (c.air || 0), c.foot[1]]); return r; }, s);
    const chars = (s.chars || []).map((c, k) => Object.assign({}, c, { foot: d.feet[k], id: c.id || ('p' + k) }));
    await q.evaluate(async ([img, cam, chars, depth, sun, fx, bg, luz, sub]) => { window.__BGFX = bg; await DRAW2(cam, chars, img, depth, sun, luz); if (fx && fx.length) FX(cam, fx); if (sub) SUBT(sub); }, [d.img, d.cam, chars, d.depth, d.sun, s.fx || null, s.bgfx || null, d.luz, s.sub || null]);
  };
  if (s.mir) { await uno(s.mir); await q.evaluate(() => { const m = document.createElement('canvas'); m.width = 1080; m.height = 1920; m.getContext('2d').drawImage(document.getElementById('C'), 0, 0); window.__MIR = m; }); }
  await uno(s);
};
