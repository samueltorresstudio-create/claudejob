// anim87.js — SECUENCIAS PNG de los personajes del 87 (un PNG por fotograma del vídeo) a partir de tracks87.json (timeline87.py).
// Mismo dibujo que sprites87.js (PJ82 de comp87.html), pero con lienzo más alto para que no se corten gorras al inclinarse:
// lienzo 1400×2600, viewBox (-105, -300): los pies (595+105, 2100 del dibujo) quedan en el PNG en x=700, y=2400.
// Los estados repetidos no se vuelven a dibujar: se copia el PNG anterior igual.
// Uso: node anim87.js tracks87.json carpeta_salida [solo_personaje] [f0] [f1]   (Windows: PW_CHANNEL=msedge, NODE_PATH al playwright)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const HERE = __dirname;
(async () => {
  const tracks = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).tracks; const out = path.resolve(process.argv[3]);
  const solo = process.argv[4] && process.argv[4] !== '-' ? process.argv[4] : null; const f0 = +(process.argv[5] || 0), f1 = +(process.argv[6] || 1e9);
  fs.mkdirSync(out, { recursive: true });
  // reutiliza la página que arma sprites87.js (mismos scripts en el mismo orden)
  const tmpSpec = path.join(out, '_vacio.json'); fs.writeFileSync(tmpSpec, '[]');
  require('child_process').execFileSync(process.execPath, [path.join(HERE, 'sprites87.js'), tmpSpec, out], { stdio: 'ignore', env: process.env });
  const html = fs.readFileSync(path.join(out, '_sprites87.html'), 'utf8');
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'], channel: process.env.PW_CHANNEL || undefined });
  const p = await b.newPage({ viewport: { width: 1400, height: 2600 } });
  p.on('pageerror', e => console.log('PAGE ERROR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log(m.text()); });
  const tmp = path.join(out, '_anim87.html'); fs.writeFileSync(tmp, html); await p.goto('file:///' + tmp.replace(/\\/g, '/').replace(/ /g, '%20'));
  let n = 0, c = 0;
  for (const [name, seq] of Object.entries(tracks)) {
    if (solo && solo !== name) continue;
    const dir = path.join(out, name); fs.mkdirSync(dir, { recursive: true }); let prevKey = null, prevFile = null;
    for (const { f, ch } of seq) {
      if (f < f0 || f > f1) continue;
      for (const k of ['L', 'R']) if (ch.pose && ch.pose[k] && ch.pose[k].hand === 'open') ch.pose[k].hand = 'fist';   // sin dedos (regla 15-12)
      const key = JSON.stringify(ch); const file = path.join(dir, `${name}_${String(f).padStart(4, '0')}.png`);
      if (key === prevKey) { fs.copyFileSync(prevFile, file); c++; continue; }
      await p.evaluate(ch => { const svg = PJ82(ch); document.getElementById('S').innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="2600" viewBox="-105 -300 1400 2600">${svg}</svg>`; }, ch);
      await p.locator('#S svg').screenshot({ path: file, omitBackground: true }); n++; prevKey = key; prevFile = file;
    }
    console.log('ok', name);
  }
  console.log('dibujados', n, 'copiados', c); await b.close();
})();
