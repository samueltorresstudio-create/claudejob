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

## DECISIÓN (09-12-2026): personajes DE SIEMPRE (pjT 2D), gente nueva
El usuario: «Usa los personajes de siempre pero distintos tamaños, vestimentas etc.» → los 3D de char83.js quedan DESCARTADOS (fueron idea mía).
Reparto en `three/chars83_2d.js` (se carga tras chars82.js, vía `comp83.html`; render con `COMP=comp83.html node boc83c.js shots.json out`):
- tq tanquista: flaco, mono verde con grasa, boina negra con gafas, pecas y tirita (1,62 m)
- sg sargento: fuerte y enorme (1,86), battledress con galones y silbato, casco con red, barba de 3 días
- by bayoneta: altísimo y fino (1,92), casco grande y torcido
- s1 gordito con casco con red (1,50) · s2 bajito en pera con gafas (1,42)
- al alemán del café: pera, Stahlhelm verdoso, rubio · of oficial alemán: alto, gorra de plato, monóculo y bigotito
Objetos nuevos: ACT.PROP.llave, ACT.PROP.prismaticos. Bocetos en `bocetos/reparto_clasico/`.

## ESCENARIO v2 «realista pero animado» (09-12-2026, el usuario: «fíjate en el vídeo»)
`three/veg83.js`: árboles de tarjetas de hojas (cipreses, olivos, robles) con viento (uniform WIND = t), setos de hojas, viñedo,
matas secas y piedras, cordilleras azuladas lejanas (sin niebla), casas de piedra con teja; suelo ocre (groundColor: tierra seca,
hierba agostada, campos en mosaico, camino). En scene83: luz más blanca y fuerte (exp 1.0, sol 4.3, hemi 1.15), bruma clara,
hierba seca a matas con viento, sacos sin cuadrícula. Los árboles/setos de bolas del glb se ocultan.
Bocetos: `bocetos/escenario_v2/`. Clip: `three/clip83v2.sh` → prueba_movimiento_v2.mp4.

## v3 «más detalle, fluidez y no robótico» (09-12-2026)
- crab83.py: objeto `carga` (cajas de munición, bidones laterales, cable de remolque, rueda de repuesto, almádena, petate y red en la torreta,
  cascos, argollas, asideros, tapones, soldaduras, guardabarros traseros) y `antena` aparte (origen en la base).
- scene83.js: arranque con rampa (SC.acc, tAtX inversa para las minas), suspensión (cabeceo por terreno, encabritarse al acelerar con rebote,
  sacudida amortiguada por cada mina, balanceo), antena que cimbrea, humo de escape, polvo/barro en la parte baja (dusty), cámara al hombro (s.hand).
- clip83.py: cámaras Catmull-Rom con ease y seguimiento con retraso (lag). Render: three/clip83v3.sh → prueba_movimiento_v3.mp4.

## v4 · arreglos del usuario (cadenas, explosión, minas)
- Cadenas más lentas: rotor 14,9 → 5,8 rad/s.
- Las minas explotan cuando las golpean las puntas de las cadenas (MREACH = .95 m por delante del rotor), no bajo el tambor.
- Minas reales: Teller 35 (plato de acero con borde, placa de presión con nervios, asa, tapones, remaches, óxido) medio enterradas en un anillo de tierra removida con terrones; en el campo, minas S con las tres puntas asomando.
- Explosión nueva: fogonazo cortísimo, bola de fuego breve, columna de tierra oscura que sube y cae, anillo de polvo a ras de suelo, humo con volumen iluminado por arriba y cráter quemado que se queda.
- Clip: three/clip83v4.sh (shots/shots_clip83v4.json).

## Opinión del usuario sobre la prueba v5 (09-12-2026)
- «Normalilla»: hay que mejorar sobre todo la FLUIDEZ.
- En el vídeo final, NADA de tomas tan cerca (como la c3 a ras de las cadenas): que se vea más el tanque entero.

## v6 · Vídeo completo: planos (09-12-2026)
- Tanque como el Sherman de la referencia: verde oliva limpio y saturado, ruedas del mismo verde, poco polvo, cuadrado rojo «52» y matrícula «T152368» en los costados.
- `three/video83.py`: 21 planos por frase del guion v5 (tiempos provisionales hasta el MP3). `python3 video83.py plan|bocetos|full 60`.
- Planos generales/medios con el tanque entero; cámara que se mueve despacio todo el plano (ease), planos largos; render final a 60 fps.
- Minas del pasillo reordenadas (las 3 primeras seguidas para «Y otra. Y otra.») + 3 minas de la bayoneta «en un solo metro» junto a la alambrada.
- SC.cleared: planos del final con todas las minas ya reventadas (cráteres, sin explosiones). STOPF: tanque parado encima de la trinchera enemiga.
- Personaje nuevo `ci` (ciego de la comparación): gorra plana, gafas negras, bastón blanco (ACT.PROP.baston).
- Bocetos: `bocetos/video_v6/hoja_planos.jpg`.

## v7 · personajes DENTRO del mundo (09-12-2026)
- Pase de profundidad en scene83 (SHOT con depth) + compositor DRAW2 en comp83.html: oclusión por profundidad (hierba, postes, sacos tapan a los personajes), sombra proyectada con la dirección del sol, luz cálida/fría lateral y oscurecido en los pies.
- Vida en reposo (cabeza, inclinación, parpadeo) en video83.py; explosiones de las colinas a escala (boom [x,z,t,escala]).
- Nido de la trinchera alemana: parte de atrás tapada con tierra (antes bloque negro). P19/P20 de lado, alemanes fuera del nido.
- Bocetos: bocetos/video_v7/ (hoja_planos.jpg). Pendiente: MP3 del guion v5 para tiempos y render final a 60 fps.
- P16 (09-12): el usuario: «tiene que ser un ciudadano en la calle normal, no un militar». Calle de pueblo nueva (`three/calle83.js`, solo visible con `calle=1`; coordenadas con `CW(lx,ly,lz)` en video83.py), sol propio del plano, ciego de paisano (abrigo, bufanda, sombrero, gafas oscuras), bastón hacia delante tocando el suelo (`brot`), caja en la acera.

## v8 (09-12-2026) · acting realista
Capa de vida en todos los planos (respirar, miradas, reacciones escalonadas con rebote, sacudidas con las explosiones, risa del alemán, manos arriba con impulso). Arreglos: humo P17 más pequeño, nido tapado P09/P19, agarrón P02, agachados P08 (hip +70, kneeOut .8), cámaras P03/P18/P21. Bocetos en `bocetos/video_v8/`. Falta: MP3 v5 → sync, render 60 fps en el PC (`node prepara.js` otra vez).
