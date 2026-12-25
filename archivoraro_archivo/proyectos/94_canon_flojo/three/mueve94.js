// mueve94.js — node mueve94.js entrada.json salida.json · pasa los fotogramas por las capas de movimiento de personajes_v2 (orden del LEEME): miradas → vivir → golpes → codos
const fs = require('fs'), V = fs.existsSync(__dirname + '/mov_v2.js') ? './' : '../../personajes_v2/'; const { vivir } = require(V + 'mov_v2.js'), { miradas, golpes, codos } = require(V + 'actuar_v5.js');
const { F, golpes: G } = JSON.parse(fs.readFileSync(process.argv[2])); miradas(F, [], 30); vivir(F, 30); golpes(F, G); codos(F); fs.writeFileSync(process.argv[3], JSON.stringify(F));
