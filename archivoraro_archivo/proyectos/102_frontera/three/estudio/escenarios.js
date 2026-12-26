// Hoja de comparación de ESCENARIOS: el suyo arriba, el nuestro abajo. node escenarios.js carpetaFotogramas salida.jpg
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [K, OUT] = process.argv.slice(2), N = path.join(__dirname, '../../bocetos/v5_sueltos/');
const u = f => `data:image/${f.endsWith('png') ? 'png' : 'jpeg'};base64,` + fs.readFileSync(f).toString('base64');
const P = [
  ['k1', '04_parte_una_casa', '1. LA CÁMARA', 'Esquina: techo, dos paredes y suelo', 'Pared plana de frente, como un teatro'],
  ['k3', '14_no_ha_hecho_nada', '2. EL COLOR', 'Un solo color y el resto gris', 'Naranja, amarillo y morado a la vez'],
  ['k4', '08_da_igual', '3. LA LUZ', 'La sombra cae encima de los personajes', 'La luz pasa por detrás y no los toca'],
  ['k5', '05_el_banio_en_el_otro', '4. LA TEXTURA', 'Roca y madera pintadas, rincones oscuros', 'Colores lisos y sin rincones oscuros'],
  ['k2', '15_le_piden_perdon', '5. EL DETALLE', 'Tablas finas, hierba, piedras, rejilla', 'Ladrillos enormes y paredes vacías'],
  ['k7', '12_trescientos_metros', '6. EL TAMAÑO', 'Un objeto gigante que manda', 'Un muro grande, pero sin nada que mirar'],
];
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 2400, height: 800 } });
  const im = (f, t, c) => `<div><div style="height:590px;border-radius:16px;overflow:hidden"><img src="${u(f)}" style="width:100%;height:100%;object-fit:cover;object-position:50% 25%"></div><div style="color:${c};padding:10px 4px 0;font-size:25px;line-height:1.2;height:66px">${t}</div></div>`;
  await p.setContent(`<body style="margin:0;background:#15121c;color:#fff;font-family:Inter,Arial,sans-serif;font-weight:800"><div style="padding:22px;display:grid;grid-template-columns:repeat(6,1fr);gap:8px 16px">${P.map(x => `<div style="font-size:32px;padding:4px">${x[2]}</div>`).join('')}<div style="grid-column:1/7;font-size:26px;color:#8fe3a0">ARRIBA: EL SUYO</div>${P.map(x => im(`${K}/${x[0]}.png`, x[3], '#8fe3a0')).join('')}<div style="grid-column:1/7;font-size:26px;color:#ffb27a">ABAJO: EL NUESTRO</div>${P.map(x => im(`${N}${x[1]}.jpg`, x[4], '#ffb27a')).join('')}</div>`);
  await p.screenshot({ path: OUT, type: 'jpeg', quality: 90, fullPage: true }); await b.close(); })();
