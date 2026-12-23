// render86.js — render del 86 (copia de render85.js: scene86 + comp86 + efectos FX por fotograma) a 30 fps con varios navegadores en paralelo.
//   node render83.js prueba            → 3 fotogramas en prueba/ y el tiempo por fotograma
//   node render83.js full [workers]    → todos los fotogramas en frames/ (si se corta, se relanza y sigue donde iba)
//   node render83.js montar            → 91_clip.mp4 (60 fps) + _VER.mp4 (ligera)
// GPU=1 usa la tarjeta gráfica (más rápido); sin GPU usa SwiftShader (CPU, siempre funciona).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const { spawn, execSync } = require('child_process');
const D = process.env.WS || process.cwd(); const mode = process.argv[2] || 'prueba';
const ARGS = process.env.GPU === '1' ? ['--ignore-gpu-blocklist', '--enable-gpu', '--allow-file-access-from-files']
  : ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'];
const url = f => 'file:///' + path.join(D, f).replace(/\\/g, '/').replace(/^\/+/, '');
async function worker(list, out) {
  const b = await chromium.launch({ args: ARGS });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('PAGE ERROR bg', e.message));
  await p.goto(url('page_q.html') + '?s=scene91'); await p.waitForFunction(() => window.DONE, null, { timeout: 900000 });
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log('PAGE ERROR comp', e.message));
  await q.goto(url('comp91.html'));
  const r = await b.newPage({ viewport: { width: 64, height: 64 } });
  for (const [i, s] of list) {
    // v8: cada fotograma guarda la huella de su estado; si video86.py cambió, se vuelve a pintar (antes se reutilizaban fotogramas
    // viejos de otro render y la mira «parpadeaba»: 2 de cada 4 fotogramas eran de la versión anterior)
    const f = path.join(out, `f_${String(i).padStart(6, '0')}.jpg`), hf = f.replace(/\.jpg$/, '.h'), h = require('crypto').createHash('md5').update(JSON.stringify(s)).digest('hex');
    if (fs.existsSync(f) && fs.existsSync(hf) && fs.readFileSync(hf, 'utf8') === h) continue;
    const d = await p.evaluate(s => { const r = window.SHOT(Object.assign({}, s, { chars: [], depth: !!(s.chars && s.chars.length) || !!(s.fx && s.fx.length) })); r.feet = (s.chars || []).map(c => c.foot === 'hatch' ? [r.hatchW[0] + ((c.off && c.off[0]) || 0), r.hatchW[1] - (c.up ?? 1.0) + (c.air || 0), r.hatchW[2] + ((c.off && c.off[1]) || 0)] : c.foot.length === 3 ? c.foot : [c.foot[0], window.HGT(c.foot[0], c.foot[1]) + (c.dy || 0) + (c.air || 0), c.foot[1]]); return r; }, s);
    const chars = (s.chars || []).map((c, k) => Object.assign({}, c, { foot: d.feet[k], shY: undefined, id: c.id || ('p' + k) }));
    await q.evaluate(async ([img, cam, chars, depth, sun, fx, bg]) => { window.__BGFX = bg; await DRAW2(cam, chars, img, depth, sun); if (fx && fx.length) FX(cam, fx); }, [d.img, d.cam, chars, d.depth, d.sun, s.fx || null, s.bgfx || null]);
    if (s.dust > 0 || s.blur > 0) {   // transiciones sin corte: polvo que tapa la cámara y barrido con desenfoque de movimiento
      const b64 = (await q.screenshot({ type: 'jpeg', quality: 95 })).toString('base64');
      const o = await r.evaluate(async ([b64, dust, blur, i]) => {
        const im = new Image(); im.src = 'data:image/jpeg;base64,' + b64; await im.decode();
        const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const g = c.getContext('2d');
        if (blur > 0) { const n = 12, px = blur * im.width * .25; for (let k = 0; k < n; k++) { g.globalAlpha = 1 / (k + 1); g.drawImage(im, (k / (n - 1) - .5) * px, 0); } g.globalAlpha = 1; }
        else g.drawImage(im, 0, 0);
        if (dust > 0) { let sd = 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
          g.fillStyle = `rgba(150,118,82,${Math.min(1, dust * 1.1)})`; g.fillRect(0, 0, c.width, c.height);
          for (let k = 0; k < 90; k++) { const x = (rnd() * c.width + i * 9) % c.width, y = (rnd() * c.height + i * 4) % c.height, rr = 80 + rnd() * 380;
            const gr = g.createRadialGradient(x, y, 0, x, y, rr); gr.addColorStop(0, `rgba(120,92,62,${.5 * dust})`); gr.addColorStop(1, 'rgba(120,92,62,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); } }
        return c.toDataURL('image/jpeg', .92).split(',')[1];
      }, [b64, s.dust || 0, s.blur || 0, i]);
      fs.writeFileSync(f, Buffer.from(o, 'base64'));
    } else { await q.screenshot({ path: f + '.tmp.jpg', type: 'jpeg', quality: 92 }); fs.renameSync(f + '.tmp.jpg', f); }
    fs.writeFileSync(hf, h);
  }
  await b.close();
}
(async () => {
  const S = JSON.parse(fs.readFileSync(path.join(D, process.env.FR || 'frames86c.json'), 'utf8')).map((s, i) => [s.idx ?? i, s]);   // v9: la pasada de la mira lleva su nº de fotograma (idx)
  if (mode === 'prueba') {
    fs.mkdirSync(path.join(D, 'prueba'), { recursive: true }); const t0 = Date.now();
    const pick = [S[0], S[Math.floor(S.length / 3)], S[S.length - 1]];
    await worker(pick, path.join(D, 'prueba'));
    console.log(`PRUEBA_OK ${pick.length} fotogramas en ${((Date.now() - t0) / 1000).toFixed(0)} s (incluye la carga, ~30-60 s) · total a renderizar: ${S.length}`);
  } else if (mode === 'full') {
    const N = +(process.argv[3] || 4); fs.mkdirSync(path.join(D, process.env.OUTD || 'frames'), { recursive: true });
    const ps = [...Array(N).keys()].map(k => new Promise(r => { const c = spawn(process.execPath, [__filename, 'part', N, k], { stdio: 'inherit', env: process.env }); c.on('exit', r); }));
    const t = setInterval(() => { const n = fs.readdirSync(path.join(D, process.env.OUTD || 'frames')).filter(f => /^f_\d+\.jpg$/.test(f)).length; console.log(`${n}/${S.length} fotogramas`); }, 60000);
    await Promise.all(ps); clearInterval(t);
    const od = path.join(D, process.env.OUTD || 'frames'), cr = require('crypto');
    const n = S.filter(([i, s]) => { const f = path.join(od, `f_${String(i).padStart(6, '0')}`); return fs.existsSync(f + '.jpg') && fs.existsSync(f + '.h') && fs.readFileSync(f + '.h', 'utf8') === cr.createHash('md5').update(JSON.stringify(s)).digest('hex'); }).length;
    console.log(n === S.length ? 'FULL_OK' : `FALTAN ${S.length - n} (vuelve a lanzar: node render83.js full ${N})`);
  } else if (mode === 'part') {
    const N = +process.argv[3], k = +process.argv[4];
    for (let a = 0; a < 3; a++) { try { await worker(S.filter(([i]) => i % N === k && i % (+process.env.STEP || 1) === 0), path.join(D, process.env.OUTD || 'frames')); break; } catch (e) { console.log(`worker ${k} reintenta: ${e.message}`); } }
  } else if (mode === 'montar') {
    execSync(`ffmpeg -loglevel error -y -framerate ${process.env.FPS || 30} -i ${process.env.OUTD || 'frames'}/f_%06d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -preset slow 91_clip.mp4`, { cwd: D, stdio: 'inherit' });
    execSync(`ffmpeg -loglevel error -y -i 91_clip.mp4 -vf scale=540:-2 -c:v libx264 -crf 28 91_clip_VER.mp4`, { cwd: D, stdio: 'inherit' });
    console.log('MONTAR_OK');
  }
})();
