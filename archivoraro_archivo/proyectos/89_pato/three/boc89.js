// boc85.js — bocetos del 86 (fondo scene89 + personajes 2D de siempre con comp83.html, oclusión por profundidad y sombra).
// node boc89.js planos.json carpeta_salida      · cada plano: campos de SHOT + chars:[{who,foot:[x,z]|[x,y,z]|'hatch',up,face,look,pose,legIK,lean,flip}]
// foot:'hatch' = de pie dentro de la cúpula del tanque (up = cuánto asoma: los pies quedan up m por debajo del borde y el tanque tapa lo de abajo).
const { chromium } = require('playwright'); const fs = require('fs'); const W = process.env.WS || process.cwd();
(async () => {
  const shots = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const only = process.argv[4] ? process.argv[4].split(',') : null;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('PAGE ERROR bg', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('bg:', m.text()); });
  await p.goto('file://' + W + '/page_q.html?s=scene89'); await p.waitForFunction(() => window.DONE, null, { timeout: 900000 });
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log('PAGE ERROR comp', e.message)); q.on('console', m => { if (m.type() === 'error') console.log(m.text()); });
  await q.goto('file://' + W + '/' + (process.env.COMP || 'comp89.html'));
  for (const s of shots) {
    if (only && !only.includes(s.name)) continue;
    const d = await p.evaluate(s => { const r = window.SHOT(Object.assign({}, s, { chars: [], depth: !!(s.chars && s.chars.length) || !!s.fx }));
      r.feet = (s.chars || []).map(c => c.foot === 'hatch' ? [r.hatchW[0], r.hatchW[1] - (c.up ?? 1.0), r.hatchW[2]] : c.foot.length === 3 ? c.foot : [c.foot[0], window.HGT(c.foot[0], c.foot[1]) + (c.dy || 0) + (c.air || 0), c.foot[1]]); return r; }, s);
    const chars = (s.chars || []).map((c, i) => Object.assign({}, c, { foot: d.feet[i], id: c.id || ('p' + i) }));
    await q.evaluate(async ([img, cam, chars, depth, sun, fx]) => { await DRAW2(cam, chars, img, depth, sun); if (fx) FX(cam, fx); }, [d.img, d.cam, chars, d.depth, d.sun, s.fx || null]);
    await q.screenshot({ path: `${out}/${s.name}.jpg`, type: 'jpeg', quality: 92 });
    if (chars.length) { const fc = await q.evaluate(([cam, chars]) => window.FLOATCHK(cam, chars), [d.cam, chars]); const bad = fc.filter(r => !r.fuera && !r.air && r.dz > (process.env.FLT || .45)); if (bad.length) console.log('  FLOTA?', s.name, JSON.stringify(bad)); } console.log(s.name, JSON.stringify(d.feet.map(f => f.map(v => +v.toFixed(2)))));
  }
  await b.close();
})();
