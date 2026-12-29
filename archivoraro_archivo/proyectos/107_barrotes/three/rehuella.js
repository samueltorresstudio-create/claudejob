// rehuella.js — tras un cambio de código (JS) que SOLO afecta a unos fotogramas: da por buenos los demás y evita repintar el vídeo entero.
//   node rehuella.js TALLER CARPETA_CON_EL_CODIGO_NUEVO "340-600,1410-1560" [nuca:pr]
// Se lanza ANTES de copiar el código nuevo al taller. Solo revalida los que ya estaban bien pintados con el código viejo y no están en la lista. Usa el fV.json con el que se pintaron.
const fs = require('fs'), path = require('path'), md5 = s => require('crypto').createHash('md5').update(s).digest('hex'), [, , W, N, R, NU] = process.argv;
const src = fs.readFileSync(path.join(W, 'render107.js'), 'utf8'), L = eval(src.match(/md5\((\[[^\]]+\])\.map/)[1]);
const cod = d => md5(L.map(f => fs.readFileSync(path.join(d, f), 'utf8')).join('\n')), a = cod(W), b = cod(N), S = JSON.parse(fs.readFileSync(path.join(W, 'fV.json'), 'utf8'));
const rs = (R || '').split(',').filter(Boolean).map(x => x.split('-').map(Number)), q = NU ? NU.split(':') : null; let ok = 0, no = 0;
S.forEach((s, i) => { i = s.idx ?? i; const h = path.join(W, 'frames', `f_${String(i).padStart(6, '0')}.h`); if (!fs.existsSync(h) || fs.readFileSync(h, 'utf8') !== md5(a + JSON.stringify(s))) { no++; return; }
  if (rs.some(([x, y]) => i >= x && i <= y) || (q && JSON.stringify(s.chars || []).includes(`"${q[0]}"`) && (s.chars || []).some(c => c[q[0]] && c.who === q[1]))) { no++; return; } fs.writeFileSync(h, md5(b + JSON.stringify(s))); ok++; });
console.log(`valen ${ok} · a repintar ${no}`);
