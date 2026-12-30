// bocetos del 84 «El helado» (fotos dentro del mundo 3D). Trinchera a lo largo de x; enemigo hacia -z.
// Roca del francotirador en (5, G, -46); el francotirador, tumbado a su derecha (x≈6.6), medio enterrado en la nieve.
const GY = 2.135, KN = GY - .15, WT = GY + 1.05, FY = .13, STEPY = .47, G0 = 2.2;
const CROUCH = { hip: [0, 170], L: [-70, 0], R: [70, 0], kneeOut: .55, rotL: -10, rotR: 10 };
const ROJA = ['#ff9a88', '#f47664', '#e05a48', '#b83c30'];   // cara roja de rabia del sargento (aprobada 10-12)
const MOUTH_R = [-290, -330], MOUTH_L = [-290, -330];       // mano a la boca (brazo derecho / izquierdo)
const BOC = {
 escenario: { cam: { p: [-1.5, GY + 4.6, -27.5], l: [3.6, GY + 1.0, -15], fov: 50 }, word: '', chars: () => [] },
 roca: { cam: { p: [11.5, 4.2, -38.5], l: [5.2, 2.6, -46.3], fov: 44 }, word: '', chars: () => [] },
 // reparto y nuevo (11-12): en la calle del pueblo propio (casas con ventanas y humo), no en un campo vacío
 reparto: { cam: { p: [0, 3.15, 7.5], l: [0, 3.35, 19], fov: 34 }, word: '',
   chars: () => [
     { who: 'gor4', id: 'r1', foot: [1.5, 2.05, 18.5], face: 'k_contento', look: [8, 0], pose: { L: { d: [-120, 150] }, R: { d: [120, 150] } } },
     { who: 'sar4', id: 'r2', foot: [0.75, 2.032, 18.5], face: 'k_rabia', skin: ROJA, pose: { L: { d: [-60, 300] }, R: { d: [60, 300] } } },
     { who: 'hel', id: 'r3', foot: [0, 2.062, 18.5], face: 'k_chulo', pose: { L: { d: [-10, 470] }, R: { d: [180, -40], prop: 'nieve', ps: 1, front: 1 } } },
     { who: 'baj4', id: 'r4', foot: [-0.75, 2.135, 18.5], face: 'k_sorpresa', pose: { L: { d: [-120, 150] }, R: { d: [120, 150] } } },
     { who: 'ene', id: 'r5', foot: [-1.5, 2.211, 18.5], face: 'k_chulo', look: [-10, 0], pose: { L: { d: [-60, 300] }, R: { d: [60, 300] } } }] },
 traje: { cam: { p: [0, 3.15, 12.0], l: [0, 3.15, 17.5], fov: 25 }, word: '',
   chars: () => [{ who: 'ene', id: 'tj', foot: [0, 2.1, 17.5], face: 'k_chulo', look: [-10, 0], pose: { L: { d: [-60, 300] }, R: { d: [60, 300] } } }] },
 nuevo: { cam: { p: [0, 3.1, 11.0], l: [0, 2.95, 17.5], fov: 26 }, word: '',
   chars: () => [{ who: 'hel', id: 'n1', foot: [0.5, 2.1, 17.5], face: 'k_chulo', pose: { L: { d: [-60, 300] }, R: { d: [60, 300] } } },
     { who: 'com', id: 'n2', foot: [-0.5, 2.192, 17.5], face: 'k_contento', look: [-10, 0], pose: { L: { d: [-60, 300] }, R: { d: [60, 300] } } }] },
 // ---- v3 (11-12): ESCONDITE EN LAS RUINAS DE LA GRANJA (tierra de nadie). Muro de delante en z=-17.5 con tronera en x≈3.0; suelo GY.
 granja: { cam: { p: [4.2, GY + 3.0, -25], l: [3.4, GY + 1.0, -15], fov: 44 }, word: '',
   chars: () => [{ who: 'hel', id: 'h0', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', pose: { L: { d: [-140, 60] }, R: { d: [140, 60] } } }, { who: 'com', id: 'c0', foot: [4.05, KN, -16.7], wall: WT, face: 'k_chulo', look: [-12, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } }] },
 // Cámara en la tierra de nadie, DELANTE del muro: solo asoman cabeza y hombros (wall = altura del borde del muro); detrás, el pueblo.
 b1: { cam: { p: [3.6, GY + 1.75, -21.6], l: [3.5, GY + 1.6, -16.7], fov: 36 }, word: 'NIEVE', fx: ['bocaNieve:h1'],
   chars: () => [{ who: 'hel', id: 'h1', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', look: [4, 2], pose: { L: { d: [-140, -20] }, R: { d: MOUTH_R, prop: 'nieve', ps: .9, front: 1 } } },
     { who: 'com', id: 'c1', foot: [4.05, KN, -16.7], wall: WT, face: 'k_chulo', look: [-16, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } }] },
 b2: { cam: { p: [3.3, GY + 1.7, -21.3], l: [3.5, GY + 1.6, -16.7], fov: 34 }, word: 'MERENDANDO', fx: ['bocaNieve:h2', 'colleja:h2'],
   chars: () => [{ who: 'hel', id: 'h2', foot: [3.05, KN, -16.75], wall: WT, face: 'k_sorpresa', head: [10, -6, 12], lean: 8, pose: { L: { d: [-200, -60] }, R: { d: MOUTH_R, prop: 'nieve', ps: .9, front: 1 } } },
     { who: 'com', id: 'c2', foot: [4.0, KN, -16.6], wall: WT, face: 'k_rabia', talk: .8, lean: -6, look: [-14, 0], pose: { L: { d: [-120, 120] }, R: { to: ['h2', 330, 560], front: 1 } } }] },
 b3: { cam: { p: [3.55, GY + 1.75, -21.8], l: [3.5, GY + 1.7, -16.0], fov: 40 }, word: 'HELADO', fx: ['aliento:c3'],
   chars: () => [{ who: 'hel', id: 'h3', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', look: [0, 4], pose: { L: { d: [-140, 60] }, R: { d: [140, 60] } } },
     { who: 'com', id: 'c3', foot: [4.0, KN, -16.65], wall: WT, face: 'k_contento', talk: .9, lean: -8, look: [-18, 0], pose: { L: { d: [-460, -260], front: 1 }, R: { d: [140, 120] } } }] },
 // ---- (11-12) ESCENA SIGUIENTE a la del cazador: «Con la boca llena de nieve, el aliento del helado sale frío… y no echa humo.»
 s1: { cam: { p: [3.55, GY + 1.85, -21.2], l: [3.55, GY + 1.85, -16.7], fov: 40 }, word: 'NO ECHA HUMO', fx: ['alientoG:c11', 'bocaNieve:h11'],
   chars: () => [{ who: 'hel', id: 'h11', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', look: [4, 2], pose: { L: { d: [-140, 60] }, R: { d: [140, 60] } } },
     { who: 'com', id: 'c11', foot: [4.05, KN, -16.7], wall: WT, face: 'k_sorpresa', look: [-16, 0], pose: { L: { d: [-120, 120] }, R: { d: [-240, -330], front: 1 } } }] },
 s2: { cam: { p: [3.0, GY + 1.75, -21.4], l: [3.35, GY + 1.6, -16.7], fov: 40 }, word: 'ESPERA', fx: ['bocaNieve:h12'],
   chars: () => [{ who: 'hel', id: 'h12', foot: [3.05, KN, -16.75], wall: WT, face: 'k_chulo', look: [0, 4], head: [4, 0, -4], pose: { L: { d: [-420, -230] }, R: { d: [120, -180] } }, gun: { ang: 186, ps: 1.25, hand: 'R' }, flip: true },
     { who: 'com', id: 'c12', foot: [4.05, KN, -16.7], wall: WT, face: 'k_ahogo', look: [-16, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } }] },
 // ---- (11-12) FINAL: «Su compañero le quita el fusil, se mete un puñado de nieve en la boca… y dispara.»
 f1: { cam: { p: [2.6, GY + 1.75, -21.6], l: [2.6, GY + 1.6, -16.7], fov: 40 }, word: 'LE QUITA', fx: [],
   chars: () => [{ who: 'com', id: 'c21', foot: [3.1, KN, -16.75], wall: WT, face: 'k_esfuerzo', lean: 10, look: [-18, 0], flip: true, pose: { L: { d: [-380, -120] }, R: { d: [60, -120] } }, gun: { ang: 160, ps: 1.25, hand: 'R' } },
     { who: 'hel', id: 'h21', foot: [2.0, KN, -16.6], wall: WT, face: 'k_sorpresa', head: [-6, 0, -8], lean: -6, look: [18, 0], pose: { L: { d: [380, -60], front: 1 }, R: { d: [-120, 120] } } }] },
 f2: { cam: { p: [2.6, GY + 1.75, -21.4], l: [2.6, GY + 1.6, -16.7], fov: 38 }, word: 'NIEVE', fx: ['bocaNieve:c22', 'escalofrio:c22'],
   chars: () => [{ who: 'com', id: 'c22', foot: [3.1, KN, -16.75], wall: WT, face: 'k_ahogo', look: [-6, 2], skin: ['#eaf0ea', '#d7e0db', '#c4ccd0', '#a2a8b2'], pose: { L: { d: [-120, 150] }, R: { d: [-190, -400], prop: 'nieve', ps: 1.1, front: 1 } }, gun: { ang: -100, ps: 1.25, hand: 'L' } },
     { who: 'hel', id: 'h22', foot: [2.0, KN, -16.6], wall: WT, face: 'k_sorpresa', look: [18, 0], pose: { L: { d: [-120, 120] }, R: { d: [-120, 120] } } }] },
 f4: { cam: { p: [3.0, GY + 1.25, -18.0], l: [7.9, 4.5, -46], fov: 23 }, word: '', fx: [], scene: { arrow: { drop: 1, burst: 0 } }, chars: () => [] },
 b4: { cam: { p: [9.6, 3.15, -41.6], l: [5.8, 2.75, -46.1], fov: 40 }, word: 'BLANCO', fx: ['aliento:e4', 'enterrado:e4'],
   chars: () => [{ who: 'ene', id: 'e4', foot: [6.6, 'SUELO-', -45.6], face: 'k_chulo', look: [-18, 4], head: [-6, 0, -6], legIK: CROUCH, pose: { L: { d: [400, 60] }, R: { d: [-10, 470] } }, gun: { ang: 172, ps: 1.3, hand: 'L' } }] },
 b5: { cam: { p: [3.0, GY + 1.25, -18.0], l: [7.9, 4.5, -46], fov: 23 }, word: 'NUBECITA', fx: ['alientoG:e5', 'enterrado:e5'], scene: { arrow: { drop: 1, burst: 0 } },
   chars: () => [{ who: 'ene', id: 'e5', foot: [6.6, 'SUELO-', -45.6], face: 'k_chulo', look: [-10, 4], legIK: CROUCH, pose: { L: { d: [-380, -120] }, R: { d: [-120, -110] } }, flip: true, gun: { ang: 8, ps: 1.3, hand: 'L' } }] },
 // PUEBLO (comparación «Verás:»): la cámara se gira desde la trinchera hacia atrás y se ven las casas con humo en las chimeneas
 pueblo: { cam: { p: [3.4, GY + 2.1, -22.5], l: [3.0, GY + 3.2, 10], fov: 50 }, word: 'CHIMENEA', fx: ['aliento:c6'],
   chars: () => [{ who: 'hel', id: 'h6', foot: [2.9, KN, -16.75], wall: WT, face: 'k_chulo', look: [4, 0], pose: { L: { d: [-140, 60] }, R: { d: [140, 60] } } },
     { who: 'com', id: 'c6', foot: [3.95, KN, -16.65], wall: WT, face: 'k_chulo', look: [-6, 0], pose: { L: { d: [-120, 120] }, R: { d: [120, 150] } } }] },
 b6: { cam: { p: [1.8, GY + 1.7, -21.4], l: [2.8, GY + 1.6, -16.7], fov: 38 }, word: 'DISPARA', fx: ['bocaNieve:c7', 'disparo:c7'],
   chars: () => [{ who: 'com', id: 'c7', foot: [3.1, KN, -16.75], wall: WT, face: 'k_esfuerzo', head: [6, 0, 4], lean: 4, look: [-18, 0], flip: true, pose: { L: { d: [-420, -230] }, R: { d: [120, -180] } }, gun: { ang: 186, ps: 1.25, hand: 'R' } },
     { who: 'hel', id: 'h7', foot: [2.0, KN, -16.6], wall: WT, face: 'k_sorpresa', look: [-18, 0], pose: { L: { d: [-120, 120] }, R: { d: [-300, -330], front: 1 } } }] },
};
