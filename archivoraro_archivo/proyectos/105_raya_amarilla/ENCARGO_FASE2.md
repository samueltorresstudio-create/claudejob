# 105 · FASE 2: EL VÍDEO ENTERO (del director, 27-12-2026 noche). MANDA sobre lo anterior
**El usuario:** «Haz el vídeo. Noto como que los personajes no están dentro del mundo. ¿Sabes a lo que me refiero?». Es el «sí»: vídeo ENTERO, sin voz (falta su MP3), con subtítulos, efectos y música; 61–70 s (≈67), tiempos calculados a 3 palabras/s y todo colgado de las palabras (`tw`) para recolocarse solo con `voz105.json`.
Guion: `textos/guion_105_raya_amarilla.txt` (frase a frase «SE VE»). Taller: `/tmp/claude-0/s/483875084102/scratchpad/t105` (`bash three/sync.sh TALLER`). Siempre `PJN=1 TRAZO=1`. Sin git. Sin render entero (lo lanza el director).

## Lo que ya está en el motor (no quitar)
- **Sombra real:** `pinta105.js` pide a `comp105.html` la silueta de cada personaje (`SILU`) y `scene105.js` la planta en el 3D (`SILTEX`, `SILUETAS`): da sombra en suelo, pared, furgón y mostrador. Se apaga por personaje con `sinSil:1`. La sombra 2D antigua ya no se usa.
- **Pies:** `CONTACTO` asienta cada pie. **Color:** `METIDO` da a ropa, objetos y tinta el tono, la sombra y la textura del sitio; la cara se queda blanca. Mandos por personaje: `mTono` (.34), `mFilo` (.8).
- **Sombra del mundo sobre el personaje:** `SOMC` (hojas, columnas, farola). En la cara, casi nada: nunca parches ni franjas.

## DECORADOR: `escenario105.js`, `scene105.js`, `boc105.py`, `vida105.js`, `ayudas105.js`, `objetos105.js`
Objetivo: que en los 23 planos los personajes estén DENTRO. En cada plano, las cuatro cosas:
1. Sol con dirección que los pille y eche su sombra a la vista (suelo, pared o furgón). Ahora la 22, 10, 04 y 16 están en sombra general y salen planas. Interiores: luz de ventana en el suelo que cruce la cola.
2. Los pies (o por dónde apoyan) fuera del subtítulo; si no caben, plano más corto con un mueble que los tape de forma natural.
3. Algo 3D del sitio POR DELANTE que les tape un trozo: bordillo, retrovisor, papelera, cinta de la cola, silla, cono, farola, coche, mostrador, rama. Nunca la cara ni la prueba.
4. Tocan algo: codo en el mostrador, mano en el furgón, pie en el escalón, bota en la pintura con salpicadura y huellas.
Pendiente: 23 con el encuadre EXACTO de 01 (`primera()`), con sol; 21 con el volante de tinta, sin tapar boca; espejo de 20; furgón de 03, 06, 07 y 16 menos plano (es una pared verde); cubo 3D facetado de 03 y 06 → el cubo de tinta; el charco azul de 01 y 09 parece un pegote: reflejo de verdad o fuera; arbusto con forma de rana; onda de 18 como tinta (no plástico) y alguien dentro.
No cambiar posiciones del mundo, claves de `estado` ni nombres: el animador trabaja a la vez con ellas. Claves nuevas, explicadas en la cabecera de `escenario105.js`.

## ANIMADOR: `video105.py`, `escenas105.py`, `motor105.py`, `render105.js`, `pistas105.py`, `SUCESOS105.md`, `fx105.js`, `mov105.js`, `montar105.sh`
Plantilla técnica: `../102_frontera/three/` (video102, escenas102, motor102, render102, pistas102, tira.sh). `pinta105.js` ya está hecho. Las medidas `MD` y las ayudas (`mano`, `M`, `en`, `ob`, `agachado`) salen de `boc105.py`: que caigan igual.
1. Lista de sucesos por frase (`SUCESOS105.md`): algo nuevo cada 1–1,5 s, con sorpresas que no están en el texto. 2. Gancho (0–5 s) y momento especial «EL SELLAZO». 3. El resto.
- Máximo 2 cortes (previsto 0, más el del bucle): la cámara viaja. El último fotograma enlaza con el 0.
- Capas en este orden: `publico → miradas → vivir → golpes → ensucia → cuerpo_v1 → codos`. `tirones.js` «SIN TIRONES»; `traspasos.js` limpio.
- **Dentro del mundo también en movimiento:** cruzan sombras, pasan por detrás de farola, cinta y coches; lo que tocan responde.
- Cabeza de quien habla ≥ 25 % del ancho. Nadie quieto más de 0,7 s. Objetos siempre en el puño. El AMARILLO, solo pintura.
- PAGADO no se lee hasta la frase 12. La señora del bolso se ve en 4, 8 y 14.
- Sin «Verás», rótulos, iconos, X ni bocadillos. Subtítulo blanco con borde negro.

## Máquina
4 núcleos: como mucho 2 navegadores por agente. Órdenes de menos de 1 minuto o partidas en paralelo. Guardar en el repo (`three/`) según se avanza: el uso puede cortarse.
