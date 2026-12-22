# 87 · ESTADO (22-12-2026)
**La v3 está RECHAZADA ENTERA por el usuario** («No me gusta nada… colores muy saturados, muy malas animaciones, malísimos diseños»). No reutilizar su aspecto; sí el guion v4, los tiempos por palabras (`v3/video87.py`) y el sonido.
**Vigente: `v4/`** (interior del bombardero al atardecer, con el lenguaje de los vídeos 82/86/88: texturas pintadas, contorno marrón, luz cálida lateral, colores de madera/chapa/cuero). `scene87c.js` decorado, `clip87c.py` actuación con muelles, `comp87c.html` composición, `render87c.js` render. Carpeta de trabajo: /tmp/ws87b.
El usuario, de la prueba de cabina: «Esto me gusta más. Pero se tendría que hacer un plano del avión al ras del agua» → hecho (`v4/87_prueba_exterior.mp4`, 10 s: exterior + espuma que tapa la cámara + cabina). Luego pidió «un poco más alto del agua, está demasiado cerca»: mar a -2,62 (antes -1,70).
**Avión rehecho (22-12, clip `v4/87_prueba_avion_nuevo.mp4`, falta su visto bueno)**: el usuario preguntó si el avión no era «un poco raro» (parecía un autobús con pico). Ahora es un bombardero inspirado en el Lancaster real de 1943: 4 motores, fuselaje largo y redondo, cabina de cristal arriba, morro acristalado con 2 ametralladoras, torretas de lomo y cola, cola doble y bomba-barril debajo. Todo en `v4/scene87c.js` (bloque BOMBARDERO; `XK` = piezas de la cabina que se ven desde fuera). La cámara empieza enseñando el avión entero. Desde fuera, no levantar manos delante de las caras (el ángulo las cruza).
**Altura del avión**: dos veces pidió más altura («está demasiado cerca», «sigo pensando que va muy pegado al agua»). Vigente: mar en y≈-5,6 desde fuera (la bomba a ≈4 m del agua) y -3,3 desde la cabina. NO volver a bajarlo en el resto del vídeo.
**TRAMO 2 (22-12, sesión nueva, «sigue con el 87 v4»)**: `v4/clip87d.py` = 9,9–24,8 s, SIN cortes: la cámara baja atravesando el suelo del avión (fx `suelo`) → la bomba gira hacia atrás → sube al morro: manos a la cabeza, un PEZ se estampa en el cristal en «¿a los peces?» → «una piedra plana» con la mano dando saltitos → palanca → la bomba cae, se hunde (cámara lenta, el copiloto cree que ha ganado) → sale disparada por delante de sus caras y va botando hacia el barco. Falta el visto bueno del usuario.
  - Uso: `python3 clip87d.py t2.json` (también escribe `blur.json`: 13 sub-fotogramas del latigazo para el desenfoque) · `node render87c.js t2.json p2 4` · sonido `python3 audio87d.py a2.wav`.
  - Piezas nuevas en `scene87c.js`: marcas pintadas y correa de la bomba, `FISH`, `crown()` (salpicadura de láminas con dedos redondeados: con picos rectos parecía hielo), espuma en anillos (`foam`), `est` (apaga las estelas al subir). En `comp87c.html`: `armLen` (brazos más largos para llegar a la cabeza) y `out` del codo ('down' evita el codo en pico delante de la boca).
  - Arreglado en el tramo 1: el brazo del copiloto ya no cruza la boca al gritar.
- Estados: `python3 clip87c.py todo t.json` (exterior hasta E1=4,63 s y cabina después); `node render87c.js t.json carpeta 4`. Exterior: `ext:1` en el estado; el barco se pone con `ship`/`shipz`.
- Pendiente: que valide el exterior; brazo del copiloto que pasa delante de la boca al gritar (≈6,6 s); resto del vídeo con este estilo; voz.

# Vídeo 87 · Bombas de rebote («Patitos») · estado

- 15-12-2026: idea del usuario: bombas de rebote (rasante + giro hacia atrás, salta sobre el agua como una piedra plana,
  pasa las redes y explota junto a la línea de flotación).
- Guion v4 (15-12): sin mote ni frase de las piedras; rebote enseñado al ≈38 % y «Verás:» detrás; el enemigo se ríe viendo la bomba saltar; remate del copiloto «los peces están a salvo»; hongo nuclear de fuego. PENDIENTE de su «sí». (v1 piedras; v2 a ras del agua; v3 Patitos.)
- Avisado: idea muy vista (Dambusters; ya la marqué así en la lista de 30) y los aviones son punto débil («los haces bastante mal»):
  plan = avión modelado en Blender con detalle, pocos planos de fuera, casi todo personajes (orilla, hangar, cubierta, cabina).
- Reglas de este chat: español, sin emojis, estricto; 61–71 s; fórmula 80/82; estilo 3D; máx. 2 cortes; bocetos antes;
  COMPROBADOR con --pistas y --revision; entrega _VER, _SUBIR y completo; compartidos solo avisando.
- Siguiente: «sí» al guion → bocetos (reparto nuevo, base del lago, fondeadero enemigo, avión).

## Bocetos v1 (15-12-2026) — pendientes de validar
- Escenario 3D hecho: `blender/mar87.py` (avión bimotor con hélices de 3 palas, bomba-barril, acorazado con 4 torres, redes con boyas, fiordo, pueblo, faro, batería) + `three/scene87_main.js` (agua con shader, estela, salpicadura de LÁMINAS de agua —no bolas—, hongo de fuego).
- Reparto nuevo `three/chars87_2d.js`: piloto (`pi`, casco de cuero con gafas, cazadora de borrego, bufanda), copiloto (`cp`, casco de tela con auriculares, bigote de escoba pelirrojo, chaleco salvavidas amarillo), capitán enemigo (`ca7`, gorra naval, monóculo, bigote de lápiz, levita con botones dorados), camarero (`cw`) y marinero (`mr`).
- Bocetos en `bocetos/` (hoja: `hoja_bocetos_87_v1.jpg`): 01 entrada rasante con el barco al fondo · 02 bomba girando bajo la panza · 03 cabina con los dos · 04 capitán desayunando · 05 efecto bote · 06 efecto CLANG contra el casco · 07 hongo de fuego · 08–09 reparto.
- Montar el espacio de trabajo: `bash preparar_87.sh <carpeta>` y `WS=<carpeta> node boc87.js planos87.json <salida>`.
- Arreglado en esta vuelta: respaldos de asientos que asomaban por la cúpula, salpicadura de bolas (parecía jabón) → láminas, espuma del agua con forma de gusanos → vetas finas, bomba negra → oliva, montañas que tapaban el cielo, cubierta que se veía negra (cara única), marcos de la cúpula que tapaban caras, mesa del capitán bajo la barandilla.
- Pendiente: el texto «CLANG» y los destellos 2D de los efectos, el desenfoque de giro de la bomba y de las hélices, la vista submarina, el capitán cayendo al agua.

## Cámaras de los planos reales con personajes (16-12-2026, noche)
- Script nuevo `blender/b87_camaras.py`: diccionario PLANOS con una cámara por plano (`cam87_pXX`) que se mueve (clave en f0 y f1), AVION
  colocado por plano, personajes del plano visibles y mirando a su cámara, y efectos solo en su plano (hongo en p08, SIM87 en p04,
  SIMC87 en p07). Cada objeto guarda `_hr87` = si estaba oculto de origen: montar() nunca enseña dominios ni agua inicial.
  Uso en Blender: exec de b87_agua_camara.py, b87_personajes.py y b87_camaras.py; `montar('p05_capitan', sprite)`.
- 10 planos: p01 gancho rasante (pilotos en la cúpula) · p02 cabina (los dos de frente, cámara del boceto aprobado) · p03 bomba bajo la
  panza · p04 primer bote con el avión subiendo encima del barco · p05 capitán desayunando · p06 rebotes con el capitán en la borda, salvavidas,
  boyas y red detrás · p07 clank · p08 hongo con el avión delante · p09 capitán en el agua · p10 primer plano del copiloto.
- Hoja: `bocetos/hoja_planos_87_v1.jpg` (+ `bocetos/planos_v1_XX_*.jpg`). Escena guardada en `escena87.blend`.
- Fallos encontrados y arreglados: el hongo ya crecido y las metabolas salían en todos los planos; al enseñar SIM87 salía el dominio de la
  sim (pared blanca); las cámaras de cabina/copiloto quedaban dentro del morro; el capitán de p06 FLOTABA fuera del barco: la cubierta se
  estrecha hacia popa (borde y=-13,5 en x=40, -12,1 en x=50, -10,2 en x=56). Encuadre de p06 buscado por cálculo (cubierta bajo los pies y
  boyas por encima del borde).
- Blender se cerró solo con un `scene.ray_cast` global (sims/metabolas): usar `obj.ray_cast` sobre objetos sueltos.
- Falta: personajes animados (secuencias PNG por plano: boca, parpadeo, gestos; ANALISIS_3videos §9), la bomba saltando en p06, la taza que
  cae, protagonismo en p03/p07/p08 (pilotos/marinero muy pequeños), unir los planos con la cámara viajera (máx. 2 cortes) y los tiempos con la voz.
## v3 (21/22-12-2026) — REHECHO DESDE CERO EN THREE.JS · ES LA VERSIÓN VIGENTE
- El usuario RECHAZÓ entero lo hecho en Blender: «no me gustó nada nada», «le dio poco protagonismo a los personajes», «estaba todo fatal». No reutilizar `blender/`, `escena87.blend` ni `mar87`. Se hace «como siempre»: three.js + muñecos 2D.
- Todo en `v3/`: `scene87.js` y `scene87b.js` (escenario, avión, barco, red, lago, hongo), `comp87.html` (personajes con oclusión), `video87.py` (guion v4, tiempos, actores y cámara), `render87.js`, `audio87.py`, `montar87.sh`.
- Uso, en una carpeta de trabajo con enlaces a `v3/*`: `python3 video87.py frames > full.json; node render87.js full.json CARPETA 4; bash montar87.sh WS CARPETA`. Todo el vídeo son unos 5 minutos de render.
- La caché de `render87.js` NO mira el código de escena: si cambian `scene87*.js` o `comp87.html`, usar carpeta nueva o `VER=n`.
- Al parar un render hay que parar también a sus hijos (siguen vivos y escriben fotogramas viejos en la misma carpeta).
- FALTA LA VOZ: `audio/voz87.mp3` (Stickmans). Los tiempos son provisionales; al llegar, crear `audio/words87.json` ([t0,t1,palabra,línea]) y volver a renderizar: la línea de tiempo se recalcula sola.
- No usar `sed -i` sobre los enlaces de la carpeta de trabajo: los convierte en copias sueltas. Editar siempre en `v3/`. Antes de entregar: `python3 pistas87.py pistas.json full.json` y pasarlo al comprobador con --pistas.
- 22-12-2026: primera versión completa SIN VOZ montada (65,3 s) y enviada al usuario (_VER y clip del hongo). Comprobador con --pistas: 0 errores salvo la revisión a mano, que no se cierra hasta tener la voz y el visto bueno del clip. Siguiente: `audio/voz87.mp3` → alinear → `audio/words87.json` → render → montar87.sh → comprobador → tres archivos.

## v4 · tramos 3 y 4 (22-12-2026): río y barco, 24,8–51,4 s
- Visto bueno del usuario a los 25 s: «está bastante bien, pero mejora el pez». Pez NUEVO dibujado a tinta (`v4/pez87.js`, fx `pez`): dos ojos, labios, aletas y cola que se mueven, escucha y frunce el ceño al piloto en «peces».
- `v4/mundo87.js`: escenarios nuevos (LAGO = río del «Verás»; BARCO = cubierta, costado, superestructura, red, torpedos, bombas que caen, taza y trozos). Lo carga `scene87c.js`; en el estado se elige con `w:'lago'` o `w:'barco'`.
- `v4/clip87l.py` (río) y `v4/clip87m.py` (barco). Manos en coordenadas de cámara [derecha, altura, hacia la cámara]; los cuerpos dibujados miden más que su H: boca del capitán a 1,75 m, ojos del vigía a 1,70 m.
- El usuario pidió «algunos personajes más en el barco para que no sea tan soso»: camarero `cw` (bandeja), marinero `mr` (fregona) y vigía nuevo `vg` (prismáticos, barba, gorro de punto). Reaccionan a las bombas, se ríen con el capitán y huyen.
- La bomba llega en diagonal entre el capitán y el camarero, a cámara lenta desde el rebote 3 hasta que cae la taza. La espuma (`ola`) tapa la entrada y la salida del agua: no cuentan como cortes.
- Montaje: `python3 audio87f.py a4.wav` y `bash montar87f.sh WS` (carpetas p1, p2n, p3, p4, bl) → `87_tramos_1_4.mp4` y `_VER`.
- Pez, río y barco con tripulación APROBADOS por el usuario («está bastante bien»).

## v4 · tramo 5 (22-12-2026): EFECTO ESPECIAL, 51,4–57,6 s
- `v4/clip87n.py`: golpe contra el costado (H1), rebote, segundo golpe (H2), el giro la pega al casco y baja rodando con chispas y surco al rojo; capitán y camarero lo miran por la borda y sonríen al verla hundirse; bajo el agua pasa el cinturón de blindaje, la chapa fina se raja y EXPLOTA (B = 54,82). Fuera: chorros de 25 m, el barco salta y se escora enseñando el boquete con fuego, y el capitán sale volando sin gorra.
- `mundo87.js`: `W.EXPL` (estado: `nave` [subida, escora, cabeceo], `hoyo`, `dent`, `surc`, `cha` trozos, `vuela` mesa/sombrilla, `nub` nubes de tinta 3D, `ojo`, `sinred`). `scene87c.js`: `crown` admite `H` y `ke`. `comp87c.html`: fx `raja`, `aroX`; `estrella` con colores; personaje con `vol:1` (sin sombra de pies).
- Sonido `audio87n.py` → `a5.wav`; montaje `montar87n.sh WS` → `87_efecto_explosion.mp4` y `_VER` (clip aparte para que lo apruebe).
- FALTA: visto bueno del efecto; capitán en el agua buscando la taza (57,5 s) y remate del copiloto «los peces están a salvo»; MP3 de la voz.
- Explosión v2 («yo creo que se puede mejorar»): el fuego se veía 1 fotograma y la espuma tapaba 12. Ahora `BO` = B + 0,44 es el reventón fuera del agua; estado nuevo `luz`/`luzp` (luz naranja), `glow` y `ring` (mar iluminado y onda), fx `resp` (resplandor), `ola` con `vert:1` (sube de abajo arriba). El capitán pasa pegado a la cámara (`VU`).

## v4 · tramo 6 (22-12-2026): FINAL, 57,6–65,3 s
- Explosión APROBADA («está bien»). `v4/clip87o.py`: el capitán sale a flote (SUB), le cae la gorra (GOR), busca la taza y sale el pez con ella rota de casco (PEZ); el avión pasa rasante dentro del mundo del barco (estado `avion`), su espuma (`ola`) nos lleva a la cabina sin corte; copiloto serio; ¡plaf! del pez con la taza (PLF).
- Nuevo: `pez87.js` opción `taza`/`tz`/`tr`; `comp87c.html` fx `collar` (espuma en la línea de agua) y `pez` con `ras` (se corta a ras de agua); `scene87c.js` `AVION`.
- Render: `python3 clip87o.py t6.json; VER=6 node render87c.js t6.json p6 4`; sonido `audio87o.py a6.wav`; montaje entero `montar87o.sh WS` (p1 p2n p3 p4 p5 p6 bl).
- Comprobador: solo falta la revisión a mano, `--pistas` y `_SUBIR` (se hacen con la voz). El aviso de «subtítulo de color» en 64,2 s es el pez: ahí no hay subtítulos.
- FALTA: visto bueno del final; `audio/voz87.mp3` → alinear → `words87.json` → volver a renderizar todo → tres archivos.

## v4 · tramo 3 v2 (22-12-2026): LA PIEDRA, 24,8–31,0 s
- Queja: «mejora bastante la escena de la piedra». Fallos de la v1: un solo bote, la piedra resbalaba casi parada 3 s y de canto (no se veía girar), el chico enano y quieto al fondo.
- `v4/clip87r.py` (sustituye a `clip87l.py`, que se queda por sus funciones): lanza la piedra al aire y la recoge, coge impulso, la tira de lado paralela a la orilla (TIR), tres botes con ondas (B1, B2, B3), él corre detrás; cámara lenta rasante y girando; toca (TOC) y se levanta. La cámara va pegada a la piedra a ras de agua.
- Nuevo en `mundo87.js`: `W.LAGOFX` (estado `ani` = ondas [x,z,radio,opacidad], `spi` = sombra de la piedra). La piedra queda por debajo de los subtítulos.
- Render: `python3 clip87r.py t3.json; VER=3 node render87c.js t3.json p3b 4`; sonido en `audio87o.py`; `montar87o.sh` usa `p3b`.
- APROBADOS la piedra v2 y el final («está bien»). Solo falta la voz (`audio/voz87.mp3`).

## v4 · VOZ REAL (22-12-2026)
- `audio/voz87_original.mp3` (ElevenLabs, 66,5 s) → `reconocer87.py` (reconocedor de voz que SÍ funciona en la nube: modelo en releases de GitHub) → `asr87.json` → `python3 audio/alinear87.py '{"7":0.30,"8":0.42,"12":0.32,"13":0.38,"14":0.45,"15":0.34}'` = `voz87.mp3` (pausas recortadas, voz a su velocidad) + `words87.json`. Dicen exactamente el guion (203 palabras).
- Taller `/tmp/ws87v`: estados t1–t6 regenerados con `words87.json`, `VER=v`, carpetas p1 p2n bl p3b p4 p5 p6; `audio87o.py a6.wav`; `montar87o.sh /tmp/ws87v`. Arreglos: `A1` (la bajada a la bomba no puede empezar tarde), `TIR/B2/B3` de la piedra con separación mínima.
- ENTREGADO CON VOZ (22-12): 65,5 s, comprobador 0 errores con `pistas87v4.py` y `checks/revision_87_v4.txt` (único aviso: el pez del final tomado por subtítulo de color). Volumen final −14,6 LUFS (limitador en `montar87o.sh`).
