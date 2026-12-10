// bocetos del 84 «El helado» (fotos dentro del mundo 3D). Trinchera a lo largo de x; enemigo hacia -z.
// Roca del francotirador en (5, G, -46); el francotirador, tumbado a su derecha (x≈6.6), medio enterrado en la nieve.
const FY = .13, STEPY = .47, G0 = 2.2;
const CROUCH = { hip: [0, 170], L: [-70, 0], R: [70, 0], kneeOut: .55, rotL: -10, rotR: 10 };
const ROJA = ['#ff9a88', '#f47664', '#e05a48', '#b83c30'];   // cara roja de rabia del sargento (aprobada 10-12)
const MOUTH_R = [-290, -330], MOUTH_L = [-290, -330];       // mano a la boca (brazo derecho / izquierdo)
const BOC = {
 escenario: { cam: { p: [2.7, 1.5, -0.7], l: [0.0, 1.35, 0.9], fov: 52 }, word: '', chars: () => [] },
 roca: { cam: { p: [11.5, 4.2, -38.5], l: [5.2, 2.6, -46.3], fov: 44 }, word: '', chars: () => [] },
 reparto: { cam: { p: [0, 3.0, -12.5], l: [0, 2.85, -24], fov: 34 }, word: '',
   chars: () => [
     { who: 'gor4', id: 'r1', foot: [-1.5, 'SUELO', -24], face: 'k_contento', look: [8, 0], pose: { L: { d: [-120, 150] }, R: { d: [120, 150] } } },
     { who: 'sar4', id: 'r2', foot: [-0.75, 'SUELO', -24], face: 'k_rabia', skin: ROJA, pose: { L: { d: [-60, 300] }, R: { d: [60, 300] } } },
     { who: 'hel', id: 'r3', foot: [0, 'SUELO', -24], face: 'k_chulo', pose: { L: { d: [-10, 470] }, R: { d: [180, -40], prop: 'nieve', ps: 1, front: 1 } } },
     { who: 'baj4', id: 'r4', foot: [0.75, 'SUELO', -24], face: 'k_sorpresa', pose: { L: { d: [-120, 150] }, R: { d: [120, 150] } } },
     { who: 'ene', id: 'r5', foot: [1.5, 'SUELO', -24], face: 'k_chulo', look: [-10, 0], pose: { L: { d: [-60, 300] }, R: { d: [60, 300] } } }] },
 b1: { cam: { p: [3.0, 1.35, 0.45], l: [-0.6, 1.55, -0.55], fov: 42 }, word: 'NIEVE', fx: ['bocaNieve:h1'],
   chars: () => [{ who: 'hel', id: 'h1', foot: [-0.35, STEPY, -0.7], face: 'k_chulo', head: [0, 0, -6], look: [10, -4], pose: { L: { d: [-140, 60] }, R: { d: MOUTH_R, prop: 'nieve', ps: .9, front: 1 } }, gun: { ang: -118, ps: 1.15, hand: 'L' } },
    { who: 'sol1', id: 'f1', foot: [-2.3, FY, 0.05], face: 'k_contento', look: [-12, 0], head: [0, 0, -6], pose: { L: { d: [-260, -60], front: 1 }, R: { d: [-120, -40], front: 1 } } },
    { who: 'sol2', id: 'f2', foot: [-3.2, FY, -0.1], face: 'k_chulo', look: [14, 0], flip: true, pose: { L: { d: [-260, -60], front: 1 }, R: { d: [-120, -40], front: 1 } } }] },
 b2: { cam: { p: [3.4, 1.4, 0.55], l: [-0.4, 1.6, -0.4], fov: 44 }, word: 'MERENDANDO', fx: ['bocaNieve:h2', 'colleja:h2'],
   chars: () => [{ who: 'hel', id: 'h2', foot: [-0.6, STEPY, -0.72], face: 'k_sorpresa', head: [10, -6, 12], lean: 8, pose: { L: { d: [-200, -60] }, R: { d: MOUTH_R, prop: 'nieve', ps: .9, front: 1 } } },
     { who: 'sar4', id: 's2', foot: [0.55, FY, 0.3], face: 'k_rabia', skin: ROJA, talk: .8, lean: 6, head: [8, 0, 6], look: [14, 0], pose: { L: { d: [-160, 60] }, R: { to: ['h2', 300, 600], front: 1 } } }] },
 b3: { cam: { p: [3.7, 1.45, 0.05], l: [-0.8, 1.45, -0.55], fov: 46 }, word: 'HELADO',
   chars: () => [{ who: 'hel', id: 'h3', foot: [0.4, STEPY, -0.72], face: 'k_chulo', look: [28, -6], head: [6, 0, 4], pose: { L: { d: [-140, 60] }, R: { d: [-10, 470] } }, gun: { ang: -118, ps: 1.15, hand: 'L' } },
     { who: 'gor4', id: 'g3', foot: [-0.7, FY, 0.05], face: 'k_contento', lean: 8, head: [0, 0, 10], look: [-16, 0], talk: .9, look: [16, 0], pose: { R: { d: [460, -200], front: 1 }, L: { d: [-140, 120] } } },
     { who: 'baj4', id: 'b3', foot: [-2.3, FY, 0.3], face: 'k_contento', lean: -6, head: [0, 0, -8], look: [16, 0], pose: { L: { d: [-120, 120] }, R: { d: [200, -150] } } }] },
 b4: { cam: { p: [9.6, 3.15, -41.6], l: [5.8, 2.75, -46.1], fov: 40 }, word: 'BLANCO', fx: ['aliento:e4', 'enterrado:e4'],
   chars: () => [{ who: 'ene', id: 'e4', foot: [6.6, 'SUELO-', -45.6], face: 'k_chulo', look: [-18, 4], head: [-6, 0, -6], legIK: CROUCH, pose: { L: { d: [400, 60] }, R: { d: [-10, 470] } }, gun: { ang: 172, ps: 1.3, hand: 'L' } }] },
 b5: { cam: { p: [3.0, 3.75, -1.4], l: [4.6, 4.0, -46], fov: 11.5 }, word: 'NUBECITA', fx: ['alientoG:e5', 'enterrado:e5'], scene: { arrow: { drop: 1, burst: 0 } },
   chars: () => [{ who: 'ene', id: 'e5', foot: [6.6, 'SUELO-', -45.6], face: 'k_chulo', look: [-10, 4], legIK: CROUCH, pose: { L: { d: [-380, -120] }, R: { d: [-120, -110] } }, flip: true, gun: { ang: 8, ps: 1.3, hand: 'L' } }] },
 // PUEBLO (comparación «Verás:»): la cámara se gira desde la trinchera hacia atrás y se ven las casas con humo en las chimeneas
 pueblo: { cam: { p: [-1.2, 3.1, -0.6], l: [-3.5, 3.9, 25], fov: 56 }, word: 'CHIMENEA', fx: ['aliento:p1'],
   chars: () => [{ who: 'sol1', id: 'p1', foot: [-1.25, 'SUELO', 2.6], face: 'k_contento', look: [10, -4], pose: { L: { d: [-120, 150] }, R: { d: [120, 150] } } }] },
 b6: { cam: { p: [3.3, 1.35, 0.85], l: [-0.2, 1.55, -1.45], fov: 46 }, word: 'DISPARA', fx: ['bocaNieve:s6', 'disparo:s6'],
   chars: () => [{ who: 'sar4', id: 's6', foot: [0.2, STEPY, -0.72], face: 'k_esfuerzo', skin: ROJA, head: [6, 0, 4], lean: 4, look: [18, 0], pose: { L: { d: [-420, -230] }, R: { d: [120, -180] } }, gun: { ang: -4, ps: 1.25, hand: 'R' } },
     { who: 'hel', id: 'h6', foot: [-1.3, FY, 0.3], face: 'k_contento', look: [18, 0], head: [0, 0, 8], pose: { L: { d: [-10, 470] }, R: { d: [180, -360] } } }] },
};
