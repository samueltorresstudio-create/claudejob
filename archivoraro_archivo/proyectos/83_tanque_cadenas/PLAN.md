# 83 · El tanque con cadenas (Sherman Crab) — estado y plan (09-12-2026)

Guion: `archivoraro_archivo/textos/guion_83_tanque_cadenas.txt` (v5, estilo del 80; «Imagina» antes del ciego; remate «levanta las manos… y nadie ha pisado una sola mina»).
Referencia de estilo: `archivoraro_archivo/referencias/ref_tanque_2026-12-09/` (vídeo del ARK; análisis en `analisis.md`).
El usuario: «la diferencia entre 500k y 4-8 millones son las animaciones realistas y de movimiento».

## Cómo está hecho (nuevo en el 83: mundo REALISTA, no toon)
- `blender/crab83.py` → `crab83.glb` + `crab83_info.json`: Sherman Crab detallado (casco, glacis con escotillas y eslabones de repuesto,
  torreta fundida, cañón de 75, .50, antena, herramientas, bidones, estrella; 3 bogies VVSS por lado; ruedas, rodillos, rueda motriz y tensora
  SEPARADAS para que giren; brazos de celosía, gato hidráulico, rotor con 9 discos cortaalambres y 43 anclajes de cadena en hélice).
- `blender/campo83.py` → `campo83.glb`: campo de minas de Normandía (alambrada con carteles «ACHTUNG MINEN!», cráteres, tanque quemado,
  trinchera nuestra en la colina, línea enemiga con nido de ametralladora y búnker, setos, álamos, robles, granja, iglesia lejana, fardos).
- `three/scene83.js`: PBR + ACES, sol de hora dorada con sombras largas, bruma, nubes, 60.000 matas de hierba instanciadas;
  orugas de eslabones que circulan (contorno convexo de ruedas), ruedas que giran según la distancia, vibración del motor;
  43 cadenas con física sencilla (cuelgan / giran con estela / golpean y se arrastran por el suelo); minas que explotan cuando el rotor llega
  (destello, bola de fuego, columna de humo, terrones con trayectoria balística, luz naranja, temblor de cámara); tierra que salta del mayal,
  polvo de las orugas, pasillo de tierra removida que crece detrás y hierba aplastada en el pasillo. Todo es función de t (sin estado).
- `three/boc83.js` (planos) y `three/boc83c.js` (planos con personajes del 82 compuestos con `comp82.html`). `three/sync83.sh` copia todo al
  espacio de trabajo de three.js (los .glb como módulos base64: file:// no deja hacer fetch).
- Rendimiento: ≈3–4 s por fotograma en swiftshader.

## Pendiente
- Bocetos al usuario (planos + clip de prueba en movimiento) y esperar su opinión.
- Personajes: los mismos soldados del 82 (los británicos de 1944 llevaban el mismo casco). Enemigo gris con casco alemán.
- Luego: MP3 del usuario → planos animados, sonido, comprobador, render y entrega.

## Personajes NUEVOS (09-12-2026)
El usuario pidió «animado pero realista y personajes nuevos, no uses siempre los mismos».
Reparto 3D propio del 83 en `three/char83.js` (makeChar/CAST83: tanquista, sargento, bayoneta, soldado1, soldado2, aleman, oficial),
dentro del mundo realista (sol, sombras). En SHOT: `chars:[{who,pos:[x,z],ry,pose,poseT,face:{expr,look},o}]`.
Bocetos: `bocetos/personajes/D1..D7` (planos en `three/shots/shots_d83.json`). Clip de movimiento: `bocetos/prueba_movimiento_VER.mp4`.
