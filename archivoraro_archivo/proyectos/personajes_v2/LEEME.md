# Personajes v2 · PROPUESTA (24-12-2026), pendiente del «sí» del usuario
- El usuario: «Quiero mejorar los personajes un poco». `pj_v2.js` es una capa que se carga la última en `compNN.html` (después de `fxNN.js`). No cambia ningún vídeo hasta que se añada ahí. `window.PJV2 = false` la apaga.
- Igual que antes: dibujo, caras, proporciones, manos sin dedos y botas.
- **BRAZOS Y PIERNAS: los de siempre, de línea fina.** El usuario vio la versión con mangas y pantalón y dijo: «Los brazos los quiero mantener así y las piernas también» (24-12-2026). No volver a proponer mangas ni pantalón. Quedan apagados en el código (`window.PJV2_ROPA`).
- Cambia: luz azul de la barbilla muy floja · sombra de la cabeza en la ropa · fuera la raya negra que cruzaba la ropa abajo a la derecha · cejas, ojos y boca siempre en tinta oscura.
- Hojas: `personajes_antes_despues.jpg` y `personajes_en_escena.jpg` (fotogramas del 92 repintados; el vídeo del 92 no se ha tocado).
- Probado con el reparto del 92, en fotos y en movimiento (`personajes_en_movimiento.mp4`, segundos 15 a 19 del 92, 120 fotogramas revisados). Falta probarlo con otros repartos.
- Rehacer: `bash ../92_lavandero/three/sync.sh TALLER`, copiar `pj_v2.js` y `antes_despues.js`, añadir `<script src="pj_v2.js">` tras `fx92.js` en `comp92.html` y `node antes_despues.js salida.jpg '[{"who":"lv","face":"k_contento"}]'`.

## Segunda tanda de ideas (24-12-2026): APROBADA («Me gustan las mejoras»)
El usuario, tras ver el clip: «Piensa más mejoras». Dibujadas en `pj_v3.js` (después de `pj_v2.js`; ejemplo de reparto en `reparto92_v3.js`; hoja con `mas_mejoras.js`):
1. `luz`: sol por un lado, cara y ropa con un costado en sombra. 2. `uso`: golpes y arañazos en los cascos y barro en el bajo de la ropa. 3. `rasgos`: uno propio por personaje (cicatriz, barba de días, tizne).
Solo contadas, sin hacer: 4. pluma, bigote y pelo que se mueven con un poco de retraso. 5. la ropa y la cara se ensucian según avanza la historia.
Hojas: `mas_mejoras.jpg` y `mas_mejoras_en_escena.jpg`. Descartado por feo: pliegues extra (la ropa ya los tiene), cicatriz con puntos (parecía hecha con cruces), ojeras (no se veían).

## Expresiones nuevas y mejor movimiento (24-12-2026), PENDIENTE de su «sí»
El usuario: «Me gustan las mejoras. También querría crear más expresiones y mejores movimiento. Las expresiones q se parezcan como las de ahora».
- **Primera versión de las caras: RECHAZADA** («Son raras las caras. Como mal dibujadas»). Eran 12, con piezas de las aprobadas giradas y estiradas: bordes a picos, ojos en gancho, bocas torcidas. No repetir ese método ni usar `k_dudoso`, `k_saltones`, `k_asco`, `k_alucina`.
- **Segunda versión** (`expresiones.jpg`, `caras_hoja.js`): 8 caras en `caras_v4.js` (`k_carcajada, k_triste` con lágrima, `k_preocupado, k_miedo, k_malvado, k_dolor, k_guino, k_orgullo`), generadas por `hacer_caras_v4.js` con un pincel de trazo liso y puntas redondas, al tamaño y grosor de las aprobadas, y sus ojos de chulo y cejas de rabia con el borde alisado. Mirarlas SIEMPRE ampliadas antes de enseñarlas.
- Personajes con bigote (`cp`, `cpB`, `gn`): `pj_v4.js` sube los ojos y baja el bigote en las caras nuevas para que no los tape. Si se crea otro personaje con bigote grande, añadirlo a `__BIG`.
- Las cinco de siempre no se han tocado.
- **Movimiento**: `mov_v2.js` (`vivir(fotogramas, 30)`: muelles en cabeza, tronco y manos, respiración, parpadeo, y datos de cambio de cara, pluma y bigote) + `pj_v4.js` (los dibuja: cambio de cara con parpadeo en 6 fotogramas; pluma y bigote con retraso). Si una mano toca o sujeta algo: `ch.fijo = true`.
- **Clip**: `expresiones_y_movimiento.mp4`, escena muda de 8 s (`escena_prueba.js`). Revisados los 240 fotogramas y los cambios de cara ampliados. Los ojos NO se aplastan al parpadear (quedaban hilos finos): se cambian por un trazo de ojo cerrado (`cerrado` en `pj_v4.js`).
- Orden de carga en `compNN.html`: `caras_v4.js` ANTES de `caras82.js`; tras `fxNN.js`: `pj_v2.js`, `pj_v3.js`, `reparto…`, `pj_v4.js`; y añadir las caras nuevas a `CARAS_OK83`.
