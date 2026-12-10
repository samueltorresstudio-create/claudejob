// boc83c.js — bocetos del 83 CON PERSONAJES 2D de siempre: fondo de scene83 + reparto (COMP=comp83.html → chars83_2d.js; por defecto comp82.html).
// node boc83c.js shots_con_pj.json outdir     (cada plano: los campos de SHOT + chars:[{who,foot:[x,z] o [x,y,z],face,look,pose,lean,flip}])
const { chromium } = require('playwright'); const fs = require('fs'); const D = __dirname;
(async () => {
  const shots = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('PAGE ERROR bg', e.message));
  await p.goto('file://' + D + '/page_q.html?s=scene83'); await p.waitForFunction(() => window.DONE, null, { timeout: 900000 });
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log('PAGE ERROR comp', e.message)); q.on('console', m => { if (m.type() === 'error') console.log(m.text()); });
  await q.goto('file://' + D + '/' + (process.env.COMP || 'comp82.html') + '');
  for (const s of shots) {
    const d = await p.evaluate(s => { const r = window.SHOT(Object.assign({}, s, { chars: [], depth: !!(s.chars&&s.chars.length) })); r.feet = (s.chars || []).map(c => c.foot.length === 3 ? c.foot : [c.foot[0], window.HGT(c.foot[0], c.foot[1]), c.foot[1]]); return r; }, s);
    const chars = (s.chars || []).map((c, i) => Object.assign({}, c, { foot: d.feet[i], id: c.id || ('p' + i) }));
    await q.evaluate(async ([img, cam, chars, depth, sun]) => { if (window.DRAW2) { await DRAW2(cam, chars, img, depth, sun); return; } const el = document.getElementById('bg'); el.src = img; await el.decode(); DRAW(cam, chars); }, [d.img, d.cam, chars, d.depth, d.sun]);
    await q.screenshot({ path: `${out}/${s.name}.jpg`, type: 'jpeg', quality: 92 }); console.log(s.name);
  }
  await b.close();
})();
