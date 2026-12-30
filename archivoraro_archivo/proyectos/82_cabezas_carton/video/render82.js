// render82.js — fondo 3D (scene82) + personajes (comp82) por fotograma.
//   node render82.js preview 1.0,3.5,...      → rev82/p_<t>.jpg
//   node render82.js full <W> <w> [f0 f1]     → frames82/f_00000.jpg (worker w de W)
const { chromium } = require('playwright'); const fs = require('fs'); const D = __dirname;
const V = process.env.V82 || D + '/voice82_escenas.js', WARP = D + '/warp82.js', FR = process.env.FR82 || '/dev/shm/frames82';   // escenas con la voz vieja; warp82 = voz nueva → tiempo de escena
const MOVJS = '/home/user/claudejob/.claude/skills/archivoraro/engine_3d/pjT/mov.js';
(async () => {
  const mode = process.argv[2];
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('PAGE ERROR bg', e.message));
  await p.goto('file://' + D + '/page_q.html?s=scene82'); await p.waitForFunction(() => window.DONE, null, { timeout: 600000 });
  for (const f of [MOVJS, V, WARP, D + '/sc82.js']) await p.addScriptTag({ path: f });
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log('PAGE ERROR comp', e.message)); q.on('console', m => { if (m.type() === 'error') console.log(m.text()); });
  await q.goto('file://' + D + '/comp82.html'); if (process.env.DBG) await q.evaluate(() => window.DBG = 1); for (const f of [V, WARP, D + '/sc82.js']) await q.addScriptTag({ path: f });
  await p.evaluate(() => SC82.build()); await q.evaluate(() => SC82.build());
  const TOTAL = await q.evaluate(() => window.TOTAL_NUEVO);
  async function frame(tn, out) {
    const t = await q.evaluate(tn => warp82(tn), tn);
    const d = await p.evaluate(t => { const c = SC82.CAMOF(t); return window.SHOT(Object.assign({}, c, { t })); }, t);
    await q.evaluate(async ([t, img, cam, tn]) => { const el = document.getElementById('bg'); el.src = img; await el.decode();
      const r = SC82.frameAt(t, cam), w = SC82.wordN(tn);
      DRAW(cam, r.C, r.fx + (w ? SC82.wordSVG(w[0], w[1], false) : '')); }, [t, d.img, d.cam, tn]);
    await q.screenshot({ path: out, type: 'jpeg', quality: 92 });
  }
  if (mode === 'preview') { fs.mkdirSync(D + '/rev82', { recursive: true });
    for (const t of process.argv[3].split(',').map(Number)) { await frame(t, `${D}/rev82/p_${t.toFixed(2)}.jpg`); console.log('p', t); } }
  else { const W = +process.argv[3], w = +process.argv[4], NF = Math.ceil(TOTAL * 30), f0 = +(process.argv[5] || 0), f1 = +(process.argv[6] || NF); fs.mkdirSync(FR, { recursive: true });
    for (let f = f0 + w; f < f1; f += W) { const out = `${FR}/f_${String(f).padStart(5, '0')}.jpg`; if (fs.existsSync(out) && !process.env.FORCE) continue; for (let k = 0; ; k++) { try { await frame(f / 30, out); break; } catch (e) { console.log('retry', f, e.message.split('\n')[0]); if (k > 3) throw e; } } if (f % 60 === w) console.log('f', f, '/', NF); } }
  await b.close(); console.log('ok');
})();
