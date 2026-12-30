// sprites87.js — exporta personajes del reparto 87 (mismo dibujo pjT de siempre) a PNG con fondo transparente, para meterlos en Blender
// como planos dentro de la escena (b87_personajes.py). Funciona en Windows y Linux: arma la página con las rutas del repo.
// Uso: node sprites87.js sprites.json carpeta_salida      · sprites.json: [{name, who, face, look:[x,y], pose:{L,R}, talk, lean, ...}]
// Cada PNG: lienzo 1400×2600 (17-12: antes 1400×2300 y cortaba gorras y cabezas; ahora 300 px de aire arriba, igual que anim87.js; pies en el PNG x=700, y=2400), 1 unidad = 1 px.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const REPO = path.resolve(__dirname, '../../../..');
const url = p => 'file:///' + path.join(REPO, p).replace(/\\/g, '/').replace(/ /g, '%20');
const SCR = ['.claude/skills/archivoraro/engine_3d/pjT/mov.js',
  'archivoraro_archivo/proyectos/80_canon_curvo/video/tendero2d.js', 'archivoraro_archivo/proyectos/80_canon_curvo/video/pjt.js',
  'archivoraro_archivo/proyectos/80_canon_curvo/video/models.js', 'archivoraro_archivo/proyectos/80_canon_curvo/video/acting.js',
  'archivoraro_archivo/proyectos/80_canon_curvo/video/models80.js', 'archivoraro_archivo/proyectos/pirata_boceto/pirata2d.js',
  'archivoraro_archivo/proyectos/80_canon_curvo/video/caras_calco.js', 'archivoraro_archivo/proyectos/80_canon_curvo/video/caras_ref.js',
  'archivoraro_archivo/proyectos/80_canon_curvo/video/cuerpos.js', '.claude/skills/archivoraro/engine_3d/pj99/caras_nuevas.js',
  'archivoraro_archivo/proyectos/82_cabezas_carton/video/caras82.js', 'archivoraro_archivo/proyectos/82_cabezas_carton/video/chars82.js',
  'archivoraro_archivo/proyectos/83_tanque_cadenas/three/chars83_2d.js', 'archivoraro_archivo/proyectos/85_mina_bailarin/three/chars85_2d.js',
  'archivoraro_archivo/proyectos/86_dormilon/three/chars86_2d.js', 'archivoraro_archivo/proyectos/87_bombas_rebote/three/chars87_2d.js'];
(async () => {
  const specs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const out = path.resolve(process.argv[3]); fs.mkdirSync(out, { recursive: true });
  // orden de scripts como comp87.html (primero los que no dependen de nada); se respeta el orden de la cabecera original
  const comp = fs.readFileSync(path.join(__dirname, 'comp87.html'), 'utf8');
  const order = [...comp.matchAll(/src="([^"]+)"/g)].map(m => m[1].replace('/home/user/claudejob/', ''))
    .map(s => SCR.find(x => x.endsWith('/' + s) || x === s) || SCR.find(x => x.endsWith(s))).filter(Boolean);
  const pj = comp.slice(comp.indexOf('const SKIN='), comp.indexOf('window.DRAW='));
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:transparent}</style>
    ${order.map(s => `<script src="${url(s)}"></script>`).join('\n')}</head><body><div id="S"></div><script>${pj}</script></body></html>`;
  const tmp = path.join(out, '_sprites87.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'], executablePath: process.env.CHROME_PATH || undefined, channel: process.env.PW_CHANNEL || undefined });   // en Windows sin el Chromium de Playwright: PW_CHANNEL=msedge
  const p = await b.newPage({ viewport: { width: 1400, height: 2600 } }); p.on('pageerror', e => console.log('PAGE ERROR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log(m.text()); });
  await p.goto('file:///' + tmp.replace(/\\/g, '/').replace(/ /g, '%20'));
  for (const s of specs) {
    // regla del canal (usuario, 15-12-2026): las manos de los personajes NO tienen dedos → la mano abierta (dibuja dedos) se cambia por la bola
    for (const k of ['L', 'R']) if (s.pose && s.pose[k] && s.pose[k].hand === 'open') s.pose[k].hand = 'fist';
    await p.evaluate(ch => { const svg = PJ82(ch); document.getElementById('S').innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="2600" viewBox="-105 -300 1400 2600">${svg}</svg>`; }, s);
    await p.locator('#S svg').screenshot({ path: path.join(out, s.name + '.png'), omitBackground: true }); console.log('ok', s.name);
  }
  await b.close();
})();
