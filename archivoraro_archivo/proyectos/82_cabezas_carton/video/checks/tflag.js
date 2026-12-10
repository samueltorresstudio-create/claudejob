// mide la inclinación EN PANTALLA del mástil en todo el vídeo (grados)
const { chromium } = require('playwright'); const D = __dirname; const fs = require('fs');
const src = fs.readFileSync(D + '/render82.js', 'utf8'); const MOVJS = eval(src.match(/MOVJS = ([^;]*)/)[1]); const V = '/tmp/claude-0/-home-user-claudejob/8cea376d-f800-5b44-9806-5327cac5d35c/scratchpad/v82/voice82.js';
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 540, height: 960 } }); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + D + '/page_q.html?s=scene82'); await p.waitForFunction(() => window.DONE, null, { timeout: 600000 });
  for (const f of [MOVJS, V, D + '/sc82.js']) await p.addScriptTag({ path: f }); await p.evaluate(() => SC82.build());
  const r = await p.evaluate(() => { let worst = [0, 0], n = 0, bad = [];
    for (let f = 0; f < 2079; f += 2) { const t = f / 30; window.__flagTilt = null; SHOT(Object.assign({}, SC82.CAMOF(t), { t, noimg: true })); const e = window.__flagTilt;
      if (e !== null && e !== undefined && window.__flagOn) { n++; const d = Math.abs(e) * 57.3; if (d > worst[0]) worst = [d, t]; if (d > .5) bad.push(+t.toFixed(2)); } }
    return { n, worst, bad: bad.slice(0, 30), nb: bad.length }; });
  console.log('fotogramas con el mástil a la vista', r.n, '| peor', r.worst[0].toFixed(2) + '° en', r.worst[1].toFixed(2), 's | >0,5°:', r.nb, r.bad.join(' ')); await b.close(); })();
