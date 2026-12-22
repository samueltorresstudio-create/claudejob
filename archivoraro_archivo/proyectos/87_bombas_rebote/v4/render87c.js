// render87.js — node render87.js estados.json carpeta [procesos] · caché por huella; si se corta, se relanza y sigue
const { chromium } = require('playwright'); const fs = require('fs'); const cr = require('crypto'); const { spawn } = require('child_process');
const [, , SF, OUT, NP = '1', PART] = process.argv; const N = +NP; const S = JSON.parse(fs.readFileSync(SF, 'utf8'));
const fn = s => `${OUT}/f_${String(s.idx).padStart(6, '0')}.jpg`; const VER = process.env.VER || '1'; const hs = s => cr.createHash('md5').update(VER + JSON.stringify(s)).digest('hex');
const ok = s => fs.existsSync(fn(s)) && fs.existsSync(fn(s) + '.h') && fs.readFileSync(fn(s) + '.h', 'utf8') === hs(s);
async function work(L) {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('ERR bg', e.message)); await p.goto(`file://${process.cwd()}/page_q.html?s=scene87c`); await p.waitForFunction(() => window.DONE, null, { timeout: 600000 });
  const q = await b.newPage({ viewport: { width: 1080, height: 1920 } }); q.on('pageerror', e => console.log('ERR comp', e.message)); q.on('console', m => { if (m.type() === 'error' && !/ERR_FILE/.test(m.text())) console.log(m.text().slice(0, 300)); }); await q.goto(`file://${process.cwd()}/comp87c.html`);
  for (const s of L) { if (ok(s)) continue; const d = await p.evaluate(s => window.SHOT(Object.assign({}, s, { chars: [], depth: !!(s.chars && s.chars.length) || !!(s.fx && s.fx.length) })), s);
    await q.evaluate(async ([d, chars, fx]) => { await DRAW2(d.cam, chars, d.img, d.depth, d.sun); if (fx && fx.length) FX(d.cam, fx); }, [d, s.chars || [], s.fx || null]);
    await q.screenshot({ path: fn(s) + '.tmp.jpg', type: 'jpeg', quality: 92 }); fs.renameSync(fn(s) + '.tmp.jpg', fn(s)); fs.writeFileSync(fn(s) + '.h', hs(s)); }
  await Promise.race([b.close(), new Promise(r => setTimeout(r, 4000))]); }
(async () => { fs.mkdirSync(OUT, { recursive: true });
  if (PART !== undefined) { for (let a = 0; a < 3; a++) { try { await work(S.filter((s, i) => i % N === +PART)); break; } catch (e) { console.log('reintento', PART, e.message.slice(0, 200)); } } process.exit(0); }
  const t0 = Date.now(); const T = setInterval(() => console.log(S.filter(s => fs.existsSync(fn(s))).length + '/' + S.length), 120000);
  await Promise.all([...Array(N).keys()].map(k => new Promise(r => spawn(process.execPath, [__filename, SF, OUT, NP, k], { stdio: 'inherit' }).on('exit', r)))); clearInterval(T);
  const f = S.filter(s => !ok(s)).length; console.log(f ? 'FALTAN ' + f : 'FULL_OK', ((Date.now() - t0) / 1000).toFixed(0) + ' s'); })();
