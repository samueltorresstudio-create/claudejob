// Bocetos del 80 (el cañón curvo): 7 fotos clave dentro del 3D. window.boceto(i) dibuja la foto i.
Object.assign(TINT, { calle: TINT.establo, calleTensa: TINT.establo, jardin: TINT.prado });
Object.assign(RIM, { calle: ['#fff0d0', 1, .7, '#a8c0ff', .3], calleTensa: ['#ffd8a8', 1, .6, '#8aa0d8', .3], jardin: RIM.prado });
// hombros de los soldados (cuerpos escalados en models80.js)
const SXY = { soldado2d: [.82, 1.04], sargento2d: [1.16, 1], soldadoB2d: [.9, .9], soldadoC2d: [1, 1], ametrallador2d: [1.45, 1.02] };
for (const [fn, [sx, sy]] of Object.entries(SXY)) { const f = (x, y) => `M${(595 + (x - 595) * sx).toFixed(1)},${(1066 + (y - 1066) * sy).toFixed(1)}`; SHO[fn] = { armL: f(305, 1250), armR: f(885, 1250) }; }
const P3b = (x, y, z) => { const a = W.proj(V3(x, y, z)); return { x: a.x, y: a.y, s: a.ppm / 900, ok: a.ok }; };
const Pj = (fn, x, z, face, act, o = {}, op = {}) => pj(fn, V3(x, 0, z), face, fn === 'ametrallador2d' ? 1.7 : 1.75, Object.assign({ act: act ? [[0, act]] : null, at: 1, o, life: { seed: x * 7 + z } }, op));
const RIFLE = (k, R = {}) => ({ R: Object.assign({ d: [330, 140], prop: 'rifle' + k, ps: .95, out: 'down', front: 1 }, R), L: { d: [190, 170], out: 'down', front: 1 } });
const bricks = (P, n, s, seed) => { let o = ''; for (let i = 0; i < n; i++) { const a = -2.4 + hs(i, seed) * 1.6, r = (60 + hs(i, seed + 1) * 260) * s * 4, x = P.x + Math.cos(a) * r, y = P.y + Math.sin(a) * r * .8;
  o += `<rect x="${(x - 22 * s * 4).toFixed(0)}" y="${(y - 11 * s * 4).toFixed(0)}" width="${(44 * s * 4).toFixed(0)}" height="${(22 * s * 4).toFixed(0)}" rx="${(4 * s * 4).toFixed(0)}" fill="${['#b4472e', '#c45636', '#9a3a26'][i % 3]}" stroke="#0e0c10" stroke-width="${(5 * s * 4).toFixed(1)}" transform="rotate(${(hs(i, seed + 2) * 180).toFixed(0)},${x.toFixed(0)},${y.toFixed(0)})"/>`; }
  for (let i = 0; i < 14; i++) { const a = hs(i, seed + 5) * 6.3, r = (20 + hs(i, seed + 6) * 120) * s * 4; o += `<circle cx="${(P.x + Math.cos(a) * r).toFixed(0)}" cy="${(P.y + Math.sin(a) * r).toFixed(0)}" r="${((10 + hs(i, seed + 7) * 26) * s * 4).toFixed(0)}" fill="#d8c0a0" opacity=".55"/>`; } return o; };
const tracer = (A, B) => `<path d="M${A.x.toFixed(0)},${A.y.toFixed(0)} L${B.x.toFixed(0)},${B.y.toFixed(0)}" stroke="#fff4b0" stroke-width="10" stroke-linecap="round" opacity=".9"/><path d="M${A.x.toFixed(0)},${A.y.toFixed(0)} L${B.x.toFixed(0)},${B.y.toFixed(0)}" stroke="#ffb030" stroke-width="22" stroke-linecap="round" opacity=".35"/>`;
const SHOTS = [
  // 1 · gancho: dobla el cañón del único fusil; el sargento le agarra del cuello
  () => { setup(1, 'street', 'calle'); cam(V3(1.7, 1.5, 12.6), V3(.15, 1.15, 7.4), 40);
    return out([Pj('soldado2d', .65, 7.8, 'concentrado', RIFLE(6, { d: [250, 30], ps: 1.0 })), Pj('sargento2d', -.45, 8.35, 'enfadado', { R: { d: [470, -260], hand: 'open', out: 'up', front: 1 }, L: { d: [-80, 300], hand: 'point' } }),
      Pj('soldadoB2d', -1.15, 5.4, 'sorpresa', 'reposo', {}, { bg: true }), Pj('soldadoC2d', 1.35, 5.2, 'sudor', 'cruzado', {}, { bg: true })]); },
  // 2 · la ametralladora se come la pared ladrillo a ladrillo; la escuadra pegada al muro
  () => { setup(2, 'street', 'calleTensa'); cam(V3(-1.2, 1.25, 11.8), V3(1.7, 1.45, 5.0), 44); const C = P3b(1.98, 1.55, 4.7);
    return out([Pj('soldadoB2d', 1.4, 5.9, 'platos', { L: { d: [150, -380], hand: 'open' }, R: { d: [150, -380], hand: 'open' } }), Pj('sargento2d', 1.4, 7.3, 'sudor', 'cruzado'), Pj('soldado2d', 1.35, 8.8, 'concentrado', RIFLE(10)), Pj('soldadoC2d', 1.3, 10.2, 'preocupado', 'tapaBoca')],
      bricks(C, 10, C.s, 3) + tracer(P3b(6, 1.5, 3.4), P3b(2.05, 1.55, 4.5))); },
  // 3 · el ametrallador gordo, tan tranquilo en su nido de sacos, apuntando a la esquina
  () => { setup(3, 'street', 'calle'); cam(V3(36.4, 1.85, -1.5), V3(25, 1.1, 1.8), 40);
    return out([Pj('ametrallador2d', 33.0, .15, 'confiado', { L: { d: [-220, 170], out: 'down' }, R: { d: [-120, 150], prop: 'bottle', ps: .7, front: 1 } }, {}, { flip: true })]); },
  // 4 · el sargento asoma el casco en un palo: vuelve agujereado
  () => { setup(4, 'street', 'calleTensa'); cam(V3(6.6, 1.7, 2.0), V3(2.0, 1.8, 4.2), 32); const H = P3b(1.8, 1.55, 4.3);
    return out([], `<g transform="translate(${H.x.toFixed(0)},${H.y.toFixed(0)}) rotate(-8)">${ACT.PROP.cascoPaloAgujero(H.s * 1.3)}</g>` + bricks(P3b(2.0, 2.35, 4.5), 5, H.s, 8) + tracer(P3b(9, 2.2, 2.6), P3b(1.95, 2.25, 4.35))); },
  // 5 · «un cañón es solo un tubo, como una manguera»: el agua sale hacia donde apunta la punta
  () => { setup(5, 'garden', 'jardin'); cam(V3(1000.4, 1.3, 3.6), V3(999.8, 1.0, -1.8), 40);
    const L = [Pj('soldado2d', 999.75, -.6, 'feliz', { L: { d: [-200, 120], hand: 'fist', out: 'down', front: 1 }, R: { d: [250, -60], hand: 'fist', out: 'down', front: 1 } }, { hat: null })], hd = window.__PJ2[window.__PJ2.length - 1].hands, s = P3b(999.75, 1, -.6).s;
    const [A, B] = hd.length === 2 ? hd : [[400, 1200], [700, 1100]], g0 = P3b(998.6, .05, -1.6);
    const hose = `M${g0.x.toFixed(0)},${g0.y.toFixed(0)} C${(g0.x + 60).toFixed(0)},${(g0.y - 40).toFixed(0)} ${(A[0] - 60).toFixed(0)},${(A[1] + 120).toFixed(0)} ${A[0]},${A[1]} C${(A[0] + 80).toFixed(0)},${(A[1] - 260).toFixed(0)} ${(B[0] - 160).toFixed(0)},${(B[1] - 300).toFixed(0)} ${B[0]},${B[1]}`;
    const nz = [B[0] + 40, B[1] + 50], water = [...Array(22)].map((_, i) => `<circle cx="${(nz[0] + i * 22).toFixed(0)}" cy="${(nz[1] + i * i * 1.6).toFixed(0)}" r="${(15 - i * .4).toFixed(1)}" fill="#bfe8ff" stroke="#0e0c10" stroke-width="3"/>`).join('');
    return out(L, `<path d="${hose}" stroke="#0e0c10" stroke-width="${(40 * s * 2).toFixed(0)}" fill="none" stroke-linecap="round"/><path d="${hose}" stroke="#3aa04a" stroke-width="${(26 * s * 2).toFixed(0)}" fill="none" stroke-linecap="round"/>
      <rect x="${(B[0] - 10).toFixed(0)}" y="${(B[1] - 4).toFixed(0)}" width="70" height="44" rx="10" fill="#e8b830" stroke="#0e0c10" stroke-width="8" transform="rotate(40,${B[0]},${B[1]})"/>` + water); },
  // 6 · solo la punta curva asoma por la esquina; en el espejito, el ametrallador esperando una cabeza
  () => { setup(6, 'street', 'calleTensa'); cam(V3(.55, 1.55, 7.6), V3(2.1, 1.3, 4.3), 38);
    return out([Pj('soldado2d', 1.5, 5.15, 'concentrado', { R: { d: [300, 40], prop: 'rifleCurvo', ps: 1.05, out: 'down', front: 1 }, L: { d: [200, 80], out: 'down', front: 1 } }), Pj('sargento2d', -1.35, 5.3, 'sudor', 'cruzado', {}, { bg: true })]); },
  // 7 · ¡PLONK!: el casco del ametrallador sale volando y él cae de espaldas tras los sacos
  () => { setup(7, 'street', 'calle'); cam(V3(29.4, 1.35, 2.7), V3(32.8, 1.2, 0), 38); const H = P3b(32.6, 2.55, .1);
    return out([Pj('ametrallador2d', 33.15, .2, 'platos', { L: { d: [-200, -420], hand: 'open' }, R: { d: [200, -420], hand: 'open' }, body: { lean: -14 } }, { hat: null }, { flip: true })],
      `<g transform="translate(${H.x.toFixed(0)},${(H.y - 120).toFixed(0)}) rotate(28) scale(${(H.s * 1.1).toFixed(3)}) translate(-595,-560)">${casco('fly', GRIS, true)}</g>` + sparkle(H.x, H.y - 60, .3, 0, 10, 220)); },
];
window.boceto = i => { CUR = 'b' + i; window.__T = 1; PJN = 0; const svg = SHOTS[i](); document.getElementById('fx').innerHTML = svg; W.render(); };
