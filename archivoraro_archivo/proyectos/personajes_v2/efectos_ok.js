// node efectos_ok.js TALLER NN [fV.json] → pasa los efectos (FX) de TODOS los fotogramas sin pintar la escena (≈1 min) y dice cuáles darían error.
// Por qué: en el 99 un resplandor detrás de la cámara daba radio negativo, el navegador fallaba y el render se quedaba con 179 fotogramas sin pintar.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [W, N, FR = 'fV.json'] = process.argv.slice(2);
const sub = (a, b) => a.map((v, i) => v - b[i]), cr = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], nr = a => { const l = Math.hypot(...a) || 1; return a.map(v => v / l); }, dt = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cam = s => { const z = nr(sub(s.p, s.l)); let x = cr([0, 1, 0], z); if (Math.hypot(...x) < 1e-6) x = [1, 0, 0]; x = nr(x); const y = cr(z, x), f = 1 / Math.tan((s.fov || 40) * Math.PI / 360), n = .05, F = 900;
  return { m: [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dt(x, s.p), -dt(y, s.p), -dt(z, s.p), 1], pr: [f * 1920 / 1080, 0, 0, 0, 0, f, 0, 0, 0, 0, -(F + n) / (F - n), -1, 0, 0, -2 * F * n / (F - n), 0] }; };
(async () => {
  const J = JSON.parse(fs.readFileSync(path.join(W, FR))), S = J.F || J, b = await chromium.launch(), q = await b.newPage();
  await q.goto('file://' + path.resolve(W, `comp${N}.html`)); await q.waitForFunction(() => window.FX);
  const mal = {}; let n = 0;
  for (let i = 0; i < S.length; i += 40) {
    const L = S.slice(i, i + 40).flatMap((s, k) => [s, s.mir].filter(Boolean).flatMap(e => [...(e.fx || []), ...(e.bgfx || [])].map(f => [i + k, cam(e), f]))); n += L.length;
    for (const [k, t, m] of await q.evaluate(L => { const R = []; for (const [k, c, f] of L) try { window.FX(c, [f]); } catch (e) { R.push([k, f.t, String(e.message).slice(0, 110)]); } return R; }, L)) (mal[t + ' · ' + m] ??= []).push(k);
  }
  console.log(`${N}: ${S.length} fotogramas, ${n} efectos`); for (const k in mal) console.log('  ERROR', k, `${mal[k].length} fotogramas, del ${mal[k][0]} al ${mal[k].at(-1)}`);
  console.log(Object.keys(mal).length ? 'EFECTOS_MAL' : 'EFECTOS_OK'); await b.close();
})().catch(e => { console.log('FALLO', e.message); process.exit(1); });
