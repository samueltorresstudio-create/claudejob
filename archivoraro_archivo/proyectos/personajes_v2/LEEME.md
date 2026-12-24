# Personajes v2 · PROPUESTA (24-12-2026), pendiente del «sí» del usuario
- El usuario: «Quiero mejorar los personajes un poco». `pj_v2.js` es una capa que se carga la última en `compNN.html` (después de `fxNN.js`). No cambia ningún vídeo hasta que se añada ahí. `window.PJV2 = false` la apaga.
- Igual que antes: dibujo, caras, proporciones, manos sin dedos y botas.
- **BRAZOS Y PIERNAS: los de siempre, de línea fina.** El usuario vio la versión con mangas y pantalón y dijo: «Los brazos los quiero mantener así y las piernas también» (24-12-2026). No volver a proponer mangas ni pantalón. Quedan apagados en el código (`window.PJV2_ROPA`).
- Cambia: luz azul de la barbilla muy floja · sombra de la cabeza en la ropa · fuera la raya negra que cruzaba la ropa abajo a la derecha · cejas, ojos y boca siempre en tinta oscura.
- Hojas: `personajes_antes_despues.jpg` y `personajes_en_escena.jpg` (fotogramas del 92 repintados; el vídeo del 92 no se ha tocado).
- Probado con el reparto del 92, en fotos y en movimiento (`personajes_en_movimiento.mp4`, segundos 15 a 19 del 92, 120 fotogramas revisados). Falta probarlo con otros repartos.
- Rehacer: `bash ../92_lavandero/three/sync.sh TALLER`, copiar `pj_v2.js` y `antes_despues.js`, añadir `<script src="pj_v2.js">` tras `fx92.js` en `comp92.html` y `node antes_despues.js salida.jpg '[{"who":"lv","face":"k_contento"}]'`.

## Segunda tanda de ideas (24-12-2026), PENDIENTE de que el usuario elija
El usuario, tras ver el clip: «Piensa más mejoras». Dibujadas en `pj_v3.js` (después de `pj_v2.js`; ejemplo de reparto en `reparto92_v3.js`; hoja con `mas_mejoras.js`):
1. `luz`: sol por un lado, cara y ropa con un costado en sombra. 2. `uso`: golpes y arañazos en los cascos y barro en el bajo de la ropa. 3. `rasgos`: uno propio por personaje (cicatriz, barba de días, tizne).
Solo contadas, sin hacer: 4. pluma, bigote y pelo que se mueven con un poco de retraso. 5. la ropa y la cara se ensucian según avanza la historia.
Hojas: `mas_mejoras.jpg` y `mas_mejoras_en_escena.jpg`. Descartado por feo: pliegues extra (la ropa ya los tiene), cicatriz con puntos (parecía hecha con cruces), ojeras (no se veían).
