// pinta106.js — pinta UN estado en la página de composición. s.mir = estado de lo que se ve en el espejo (se pinta antes y se pega dentro del marco).
module.exports = async function pinta(p, q, s) {
  const uno = async s => {
    const PJ = s.sil3 !== 0; if (PJ) { const L = await q.evaluate(async l => { window.__SIL = true; const o = []; for (const c of l) o.push(await SILU(c)); return o; }, s.chars || []); const ok = L.map((v, i) => v ? i : -1).filter(i => i >= 0); await p.evaluate(l => SILTEX(l), ok.map(i => L[i])); s = Object.assign({}, s, { sil: ok.map(i => { const c = s.chars[i]; return c.foot.length === 3 ? c.foot : { x: c.foot[0], z: c.foot[1], dy: (c.dy || 0) + (c.air || 0) }; }) }); } else await q.evaluate(() => { window.__SIL = false; });
    const d = await p.evaluate(s => { const r = window.SHOT(Object.assign({}, s, { mir: null, chars: [], depth: true })); r.feet = (s.chars || []).map(c => c.foot.length === 3 ? c.foot : [c.foot[0], window.HGT(c.foot[0], c.foot[1]) + (c.dy || 0) + (c.air || 0), c.foot[1]]); return r; }, s);
    const chars = (s.chars || []).map((c, k) => Object.assign({}, c, { foot: d.feet[k], id: c.id || ('p' + k) }));
    if (s.somP !== 0) for (const c of chars) if (c.somP !== 0 && !c.ob2) c.somI = await p.evaluate(f => window.SOMC(f), c.foot);
    await q.evaluate(async ([img, cam, chars, depth, sun, fx, bg, luz, sub, gr]) => { window.__BGFX = bg; window.__GRAD = gr; await DRAW2(cam, chars, img, depth, sun, luz); if (fx && fx.length) FX(cam, fx); if (sub) SUBT(sub); }, [d.img, d.cam, chars, d.depth, d.sun, s.fx || null, s.bgfx || null, d.luz, s.sub || null, s.grad || null]);
  };
  await q.evaluate(c => { window.__MIR = null; window.__MIRC = c; }, s.mirC || null);
  if (s.mir) { await uno(Object.assign({}, s.mir, { sub: null })); await q.evaluate(() => { const m = document.createElement('canvas'); m.width = 1080; m.height = 1920; m.getContext('2d').drawImage(document.getElementById('C'), 0, 0); window.__MIR = m; }); }
  // s.fun = {s: estado, a}: fundido dentro del dibujo (mapa → campo). Se pinta el estado viejo, luego el nuevo sin subtítulo, se mezclan y el subtítulo va encima, limpio
  if (s.fun) {
    await uno(s.fun.s); await q.evaluate(() => { const m = document.createElement('canvas'); m.width = 1080; m.height = 1920; m.getContext('2d').drawImage(document.getElementById('C'), 0, 0); window.__FUN = m; });
    await uno(Object.assign({}, s, { fun: null, sub: null }));
    await q.evaluate(([a, sub]) => { const x = document.getElementById('C').getContext('2d'); x.save(); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = a; x.globalCompositeOperation = 'source-over'; x.drawImage(window.__FUN, 0, 0); x.restore(); if (sub) SUBT(sub); }, [s.fun.a, s.sub || null]);
    return;
  }
  await uno(s);
};
