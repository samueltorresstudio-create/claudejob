// prepara.js — monta el espacio de render del 83 DENTRO de esta carpeta, copiando del repo lo que hace falta.
// Uso (desde esta carpeta):  node prepara.js        (luego: npm install   y   npx playwright install chromium)
const fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../../../..');               // raíz del repo
const P83 = path.resolve(__dirname, '..');                       // proyecto 83
const here = f => path.join(__dirname, f);
const cp = (src, dst) => fs.copyFileSync(path.join(R, src), here(dst || path.basename(src)));
// 1) escena 3D y reparto del 83
for (const f of ['scene83.js', 'veg83.js', 'char83.js', 'chars83_2d.js', 'calle83.js']) fs.copyFileSync(path.join(P83, 'three', f), here(f));
// 2) página three.js y personajes de siempre (82, 80 y motor pjT)
const V82 = 'archivoraro_archivo/proyectos/82_cabezas_carton/video/', V80 = 'archivoraro_archivo/proyectos/80_canon_curvo/video/';
cp(V82 + 'page_q.html'); cp(V82 + 'caras82.js'); cp(V82 + 'chars82.js');
for (const f of ['tendero2d.js', 'pjt.js', 'models.js', 'acting.js', 'models80.js', 'caras_ref.js', 'caras_calco.js', 'cuerpos.js']) cp(V80 + f);
cp('.claude/skills/archivoraro/engine_3d/pjT/mov.js'); cp('.claude/skills/archivoraro/engine_3d/pj99/caras_nuevas.js');
cp('archivoraro_archivo/proyectos/pirata_boceto/pirata2d.js');
// 3) compositor: las rutas absolutas de la nube pasan a archivos locales
let html = fs.readFileSync(path.join(P83, 'three', 'comp83.html'), 'utf8').replace(/src="\/[^"]*\/([^"\/]+)"/g, 'src="$1"');
fs.writeFileSync(here('comp83.html'), html);
// 4) modelos .glb como módulos base64 (file:// no deja hacer fetch)
for (const n of ['campo', 'crab']) fs.writeFileSync(here(`glb83_${n}.js`), 'export default "' + fs.readFileSync(path.join(P83, 'blender', n + '83.glb')).toString('base64') + '";\n');
fs.writeFileSync(here('crab83_info.js'), 'export default ' + fs.readFileSync(path.join(P83, 'blender', 'crab83_info.json'), 'utf8') + ';\n');
console.log('PREPARA_OK');
