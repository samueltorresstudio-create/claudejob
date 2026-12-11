// clip84.js — render del clip de prueba de 6 s (clip84_def.js): fondo 3D (scene84) + personajes y efectos (comp84 + fx84) por fotograma.
//   node clip84.js <W> preview 0.5,2.7,...      → <W>/clip84/p_<t>.jpg
//   node clip84.js <W> full <N> <w>             → <W>/clip84/f_00000.jpg (trabajador w de N)
// Luego: ffmpeg -framerate 30 -i <W>/clip84/f_%05d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 clip84.mp4
const { chromium } = require('playwright'); const fs = require('fs'); const D = __dirname;
const W = process.argv[2], mode = process.argv[3], GROUND = +(process.env.SUELO || 2.089), DEF = process.env.DEF || 'clip84_def.js', OUT = W + '/' + DEF.replace('_def.js', '');
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); for (const f of ['comp84.html', 'chars84.js', 'fx84.js', DEF]) fs.copyFileSync(D + '/' + f, W + '/' + f);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('PAGE ERROR bg', e.message));
  await p.goto('file://' + W + '/page_q.html?s=scene84'); await p.waitForFunction(() => window.DONE, null, { timeout: 900000 });
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log('PAGE ERROR comp', e.message));
  await q.goto('file://' + W + '/comp84.html'); await q.addScriptTag({ path: W + '/fx84.js' }); await q.addScriptTag({ path: W + '/' + DEF });
  async function frame(t, out) {
    const c = await q.evaluate(t => CLIP84.cam(t), t);
    // (v8) francotirador enemigo en 3D: su cara (textura) y su movimiento salen del personaje 'ene' del guion
    const ene = await q.evaluate(async t => { window.__ENE3D = true; const S = CLIP84.scene(t); const ch = (S.chars ? S.chars() : []).find(c => c.who === 'ene'); if (!ch) return null;
      const nv = (S.fx || []).find(f => typeof f === 'object' && f.k === 'nieveCabeza' && f.id === 'e');
      return { face: await FACE84(ch), breath: ch.breath || 0, kick: ch.kick || 0, head: ch.head || [0, 0, 0], y: 2.04, snowHead: nv ? (nv.a ?? 1) : 0 }; }, t);
    const d = await p.evaluate(s => window.SHOT(s), Object.assign({ t }, c, { ene }));
    await q.evaluate(async ([t, img, fg, cam, g]) => { const el = document.getElementById('bg'); el.src = img; await el.decode(); window.__FG = fg; FX84.draw(CLIP84.scene(t), cam, g); }, [t, d.img, d.fg, d.cam, GROUND]);
    await q.screenshot({ path: out, type: 'jpeg', quality: 92 });
  }
  if (mode === 'preview') for (const t of process.argv[4].split(',').map(Number)) { await frame(t, `${OUT}/p_${t.toFixed(2)}.jpg`); console.log('p', t); }
  else { const N = +process.argv[4], w = +process.argv[5], NF = Math.round(await q.evaluate(() => CLIP84.T * CLIP84.FPS));
    for (let f = w; f < NF; f += N) { const out = `${OUT}/f_${String(f).padStart(5, '0')}.jpg`; if (fs.existsSync(out) && !process.env.FORCE) continue; await frame(f / 30, out); if (f % 20 === w) console.log('f', f); } }
  await b.close(); console.log('ok');
})();
