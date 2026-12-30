# Personajes v2 · APROBADO ENTERO, las cuatro tandas (25-12-2026): «Está bien, aplícalo a todo»
Vale para todos los vídeos nuevos. Los publicados no se tocan. A los que estaban sin publicar (89, 90, 91 y 92) se les pone en una versión aparte, sin borrar la aprobada. Del 93 al 96 decide el chat que los lleva.
**OJO, 95 y 96:** llevan copiadas en su carpeta capas ANTERIORES a la v4 de los ojos (`pj_v3.js`, `pj_v4.js`, `pj_v5.js`, `mov_v2.js`). Antes de renderizar, volver a pasar `poner.py` para traer las nuevas y añadir `tope` en su reparto.

## OJOS v6 (26-12-2026) · OBLIGATORIO en todo vídeo nuevo
`ojos_v6.js`, justo después de `ojos_v5.js` (lo mete `poner.py`): cejas y ojos en espejo, centrados y sin tocarse, y bocas limpias. Hoja: `ojos_v6_antes_y_ahora.jpg`. Mirar cada reparto con `node caras_frente.js salida.jpg quien1,quien2 cara1,cara2` (copiarlo al taller; usa `comp100.html`: cambiar el nombre). Con bigote, evitar `k_carcajada` (roza los ojos). Los vídeos 94-99 siguen con la v5: ponérsela al meter la voz.

## OJOS v5 (25-12-2026, noche) · EN ESPERA DE SU VISTO BUENO
El usuario, tras ver el 94, 95 y 96: «Los ojos siguen mal, son como mirar raros, mal dibujados y raros inclinados». Causa: los ojos de las caras base (`CARAS_CALCO`) estaban calcados a mano y los dos eran distintos (altura, inclinación, picos). La v4 solo arregló cómo se mueven.
- `ojos_v5.js` (justo después de `caras82.js`; lo mete `poner.py`): los dos ojos iguales, a la misma altura, párpado recto, pupila centrada; solo en el enfado el párpado baja un poco hacia dentro, en espejo. Cejas en su sitio con el borde alisado; bocas sin tocar.
- `pj_v4.js`: con párpado, la pupila se corre como mucho 11 (antes 36): más parecía torcida.
- Hoja: `ojos_v5_antes_y_ahora.jpg`. Mirado ampliado en fotos (9 caras, 5 miradas, parpadeos). FALTA verlo en movimiento y pasar `tirones.js` con todos los fotogramas.
- Para ponerlo en un vídeo: volver a pasar `poner.py` y renderizar de nuevo.

## Cómo se pone en un vídeo
1. En el taller: `python3 poner.py compNN.html repartoNN_v3.js` (mete las capas en su orden y copia los archivos; se puede repetir). El reparto se escribe como `reparto92_v3.js`: golpes del casco y un rasgo propio por personaje.
2. En `charsNN_2d.js`: `pluma: [n, x, y]` si el gorro lleva pluma (los n primeros trazos giran sobre x,y). El bigote se detecta solo si su función se llama «bigote…»; con otro nombre, `bigote: 1`.
3. Movimiento, sobre la lista de fotogramas antes de renderizar y SIEMPRE en este orden: `publico` → `miradas` (aunque sea `miradas(F, [], 30, reparto)`) → `vivir(F, 30)` → `golpes` → `ensucia` → `codos(F)`. Después `node tirones.js compNN.html escena.json` tiene que decir «SIN TIRONES». Mano que toca o sujeta algo: `ch.fijo = true`.
4. `node repartos_hoja.js compNN.html hoja.jpg quien1,quien2` y MIRARLA antes de los bocetos.
Probado con los repartos del 90, 91 y 92 (caras y habla). El movimiento, solo con el lavandero y el capitán. Límites vistos: con monóculo, este baja con el bigote y se sale del ojo (dibujarlo aparte); una visera baja tapa las cejas; la perilla toca la boca en `k_carcajada`. Hablando se han mirado `k_malvado`, `k_preocupado`, `k_miedo` y `k_orgullo`; las otras cuatro, no.

## Ponerlos en un vídeo YA HECHO (25-12-2026, «aplícalo a todo»)
No cambia guion, tiempos, planos ni acción: solo personajes, caras, miradas y movimiento. Un solo paso por vídeo: `bash proyectos/NN_…/three/personajesNN.sh TALLER` → deja `TALLER/fP.json`; luego render (`FR=fP.json OUTD=fV`) y `montarNN.sh TALLER NN_nombre_personajes`. La orden exacta va en la 2.ª línea de cada `personajesNN.sh`.
- `aplicar.js escena.json salida.json mejorasNN.js reparto.json tiempos.json`: aplica todas las capas en su orden, por apariciones (nada se arrastra de un plano a otro), y adelanta cada gesto lo que luego se retrasa al suavizarlo. `mejorasNN.js` lleva las caras nuevas, quién mira a quién, golpes y suciedad, con los tiempos de `videoNN.py tiempos`: en el 90, 91 y 92 se recolocan solos al llegar la voz; en el 89 parte de los segundos están escritos a mano, igual que en su `video89.py`, y habrá que repasarlos.
- `resolver90.js` y `resolver89.js` (antes de `aplicar.js`): para vídeos con manos agarradas a puntos del mundo (`reach`) o pies `[x, z]`. Marcan la mano con `toca: 1` para que las capas la respeten.
- `frenteOriginal: 1` en `mejorasNN.js`: la mano que sujeta algo va por delante o por detrás de la cabeza como en el original (89: con la maza en alto los brazos cruzaban la cara).
- `K.sobreOjos = ([x, y] izquierdo, [x, y] derecho) => svg` en el reparto: monóculo (`hz` del 90) y parche (`v4` del 89) centrados en el ojo de verdad, con cualquier cara.
- Los brazos estirables (`armK`) ya no dan codazos con el codo suave.
- **Texturas pintadas aparte** (los ejércitos del fondo del 92): hay que repintarlas también (`PERSONAJES=1 node hacer_tex92.js`), si no siguen con la cara antigua.
- Comprobar siempre: `tirones.js` del original y del mejorado (los avisos de manos agarradas fuera de cuadro son los mismos que tenía), `giros.js`, `medir_tope.js`, hojas de ojos ampliados y muestras de todo el vídeo comparadas con la versión aprobada.
- Con un render en marcha, no pasar dos `tirones.js` a la vez: la máquina se queda sin memoria y cae un navegador del render (se recupera solo, pero hay que mirar que acabe en `FULL_OK`).

## Tercera tanda (24-12-2026): secundarios, golpes y suciedad. APROBADA (25-12-2026)
El usuario eligió: «Haz las mejoras menos la 1» (la 1 eran los andares propios: NO, no volver a proponerlos).
- `actuar_v5.js` (se usa al calcular los fotogramas, en este orden): `publico(F, { quienes, eventos })` → `vivir(F, 30)` → `golpes(F, eventos)` → `ensucia(F, eventos)`. Tipos de reacción: mira, susto, risa, noMira (aparta la cara y luego espía con un ojo), duele, miedo, disimula, celebra. Tipos de golpe: salto, golpe, caida, temblor, casco. La suciedad va de 0 a 1 y no baja sola.
- `pj_v5.js` (la mete `poner.py`): dibuja `ch.casco = [dx, dy, giro]` y `ch.suciedad`. Las capuchas y el pelo no saltan. Si el casco lleva cofia pegada: `cascoDesde` en el reparto.
- `poner.py` arregla además la luz y la sombra de los tumbados en el html (antes se quedaban negros).
- Al caerse, el cuerpo ocupa 1,5 m a lo ancho: abrir el plano o subir `resbala` para que la cabeza no se salga.
- Aprendido: nadie se tapa los ojos con las manos (parecen dos ojos negros); la mano del protagonista no debe pasar por delante de la cara del de al lado; barro en pegotes redondos con gotas (las formas con picos parecían hojas); poca mancha en la cara.
- Probado solo con el reparto del 92 y su escenario.
- Clip: `reacciones_golpes_suciedad.mp4` (9 s, mudo, `escena_prueba2.js`). Hoja: `mejoras3_hoja.js`.

## Primera tanda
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

## Expresiones nuevas y mejor movimiento (24-12-2026): APROBADO
El usuario: «Me gustan las mejoras. También querría crear más expresiones y mejores movimiento. Las expresiones q se parezcan como las de ahora».
- **Primera versión de las caras: RECHAZADA** («Son raras las caras. Como mal dibujadas»). Eran 12, con piezas de las aprobadas giradas y estiradas: bordes a picos, ojos en gancho, bocas torcidas. No repetir ese método ni usar `k_dudoso`, `k_saltones`, `k_asco`, `k_alucina`.
- **Segunda versión** (`expresiones.jpg`, `caras_hoja.js`): 8 caras en `caras_v4.js` (`k_carcajada, k_triste` con lágrima, `k_preocupado, k_miedo, k_malvado, k_dolor, k_guino, k_orgullo`), generadas por `hacer_caras_v4.js` con un pincel de trazo liso y puntas redondas, al tamaño y grosor de las aprobadas, y sus ojos de chulo y cejas de rabia con el borde alisado. Mirarlas SIEMPRE ampliadas antes de enseñarlas.
- Personajes con bigote (`cp`, `cpB`, `gn`): `pj_v4.js` sube los ojos y baja el bigote en las caras nuevas para que no los tape. En otros repartos se detecta solo (ver arriba).
- Las cinco de siempre no se han tocado.
- **Movimiento**: `mov_v2.js` (`vivir(fotogramas, 30)`: muelles en cabeza, tronco y manos, respiración, parpadeo, y datos de cambio de cara, pluma y bigote) + `pj_v4.js` (los dibuja: cambio de cara con parpadeo en 6 fotogramas; pluma y bigote con retraso). Si una mano toca o sujeta algo: `ch.fijo = true`.
- **Clip**: `expresiones_y_movimiento.mp4`, escena muda de 8 s (`escena_prueba.js`). Revisados los 240 fotogramas y los cambios de cara ampliados. Los ojos NO se aplastan al parpadear (quedaban hilos finos): se cambian por un trazo de ojo cerrado (`cerrado` en `pj_v4.js`).
- Orden de carga en `compNN.html`: `caras_v4.js` ANTES de `caras82.js`; tras `fxNN.js`: `pj_v2.js`, `pj_v3.js`, `reparto…`, `pj_v4.js`; y añadir las caras nuevas a `CARAS_OK83`.

## Cuarta tanda: miradas, bigote y grupo sin tapados (24-12-2026) · APROBADA en su v4 (25-12-2026, «Está bien, aplícalo a todo»)
- **Miradas:** `miradas(F, [{ quien, t, a, lento, cab }], 30, reparto)` en `actuar_v5.js`. `a` = id de otro, `[x,y,z]`, `'camara'`, `{dir:[x,y]}` o null. Primero van los ojos y luego la cabeza. Los secundarios de `publico()` miran solos a su «de». El dibujo (`ch.mira`, `ch.ojos`) está en `pj_v4.js`.
- **Giros (la v1 no gustó: «Al girar la mirada para mirarse se bugean»):** la pupila saltaba casi todo el recorrido en un fotograma, a la vez había parpadeo, cambio de cara y bote, y el de atrás giraba cada medio segundo. Ahora arrancan y frenan suaves, nunca coinciden con un cambio de cara ni un parpadeo (`miradas()` hace esperar a uno de los dos) y recorren menos. En la escena: giro en t, cara nueva en t + .35; mínimo .7 s entre giros; quien sigue una conversación, `cab: .4` (casi solo ojos). Antes de renderizar: `node giros.js escena.json` tiene que decir «todos los giros bien»; después, mirar cada giro ampliado y seguido, no solo en hojas pequeñas.
- **La v2 tampoco gustó («Sigue muy mal. Arréglalo hasta q esté perfecto»). Lo gordo no eran los ojos:** el motor cambiaba el codo de lado de un fotograma a otro cuando la mano pasaba por el hombro (300-450 unidades de salto), la boca pasaba de dientes a óvalo de golpe al empezar y acabar de hablar, cejas y boca se cambiaban de golpe a mitad del parpadeo, la mano pasaba detrás del cuerpo de golpe y había parpadeos pegados. Arreglos de la v3, sin tocar el motor:
  - `codos(F)` (`actuar_v5.js`), SIEMPRE lo último: el codo cambia de lado estirando el brazo. Mismo brazo, mismo grosor.
  - `miradas()` arranca suave manos, cuerpo y cabeza, abre y cierra la boca poco a poco y deja 13 fotogramas entre dos cambios de cara. Llamarla aunque no haya miradas (`miradas(F, [], 30, reparto)`).
  - `pj_v4.js`: cejas y boca se transforman una en otra; al hablar, la boca de la cara (con sus dientes) se abre.
  - `vivir()`: no parpadea pegado a un cambio de cara ni a un giro.
  - En las escenas, nada de `Math.abs(S(...))` ni temblores rápidos: usar `S(...) ** 2`.
  - **`node tirones.js compNN.html escena.json`** mide brazos, boca, cejas, ojos, parpadeos y manos que desaparecen un instante de cada personaje ANTES de renderizar: tiene que decir «SIN TIRONES». La v2 daba 4 personajes mal de 5.
- **La v3 tampoco gustó («Siguen mal los ojos», 25-12). Era el DIBUJO del ojo:** en las caras de ojos entornados el párpado y la pupila son una sola pieza y al mirar de lado se estiraba (pupila torcida, con gancho; bultos en las cejas); los ojos redondos se aplastaban enteros al parpadear, como unas gafas. Rehecho en la v4 (`pj_v4.js`, apartado OJOS):
  - Mirar: el párpado no se mueve y la pupila se desliza entera por debajo. La cara ya no se deforma, solo se corre.
  - Parpadear: el párpado baja; el trazo mantiene su grosor y la pupila queda tapada, nunca aplastada.
  - Cejas siempre a la vista: `tope: N` en el reparto (`node medir_tope.js compNN.html quien1,quien2`; el del 92, en `reparto92_v3.js`).
  - Pecas en las mejillas (saltaban y se ponían sobre los ojos), cicatriz al lado del ojo y flequillo que asoma poco a poco al subir el casco (`pj_v5.js`).
  - **Con cada reparto nuevo, ANTES de renderizar, mirar dos hojas muy ampliadas:** `node ojos_hoja.js salida.jpg quien caras compNN.html` (la 1.ª columna es la cara aprobada; las demás, mirando) y `node parpadeo_hoja.js salida.jpg compNN.html "quien:cara1>cara2;quien:cara*"`.
- **Bigote:** en `k_rabia` y `k_sorpresa` los ojos suben para que el bigote no los tape (solo personajes con bigote; permiso del usuario). Desde la v4 también en `k_chulo`, `k_dudoso` y `k_contento` («Siguen mal los ojos»).
- **Cicatriz:** con los ojos muy abiertos pasa al lado del ojo (antes se veía a través).
- **Grupo:** `node medir_reparto.js compNN.html reparto.json` y luego `tapados(F, R)` avisa, ANTES de renderizar, de caras tapadas más de medio segundo. Truco: el de atrás, subido a algo y apartándose cuando el de delante se inclina.
- **Orden:** `publico` → `miradas` → `vivir` → `golpes` → `ensucia` → `codos`.
- **Límites:** el monóculo se sale del ojo en enfado, sorpresa y miedo (no usarlo con esas caras); la pintura de cara hecha en `faceTop` asoma fuera de la cabeza al mirar de lado (hacerla como rasgo, que va recortado).
- **Probado:** clip entero con el reparto del 92; hoja fija con los del 90 y 91 (`repartos_miradas.js`, hecha antes de acortar el recorrido; mirarla con cada reparto nuevo); miradas + reacciones juntas, solo en 12 fotos y con el giro antiguo. La escena de golpes (`escena_prueba2.js`) con `miradas` y `codos` añadidos pasa de 5 personajes mal a un solo aviso en el medidor (f152-158, la mano de `ni` apoyada en el borde del casco: no es un salto), pero su clip NO se ha vuelto a renderizar.
- Clip: `miradas_y_grupo_v4.mp4` (9,4 s, mudo). Escena: `escena_prueba3.js`. Hoja: `miradas_hoja.js`.

## cuerpo_v1.js (25-12-2026)
Cuerpo entero realista (peso, impulso, tronco que se curva, péndulo de brazos). Orden: miradas → vivir → golpes → contacto de manos → **cuerpo** → codos. Se apoya en `legIK.comba`, `kneeL` y `kneeR` de `80_canon_curvo/video/pjt.js` (sin ellos, los vídeos antiguos salen igual).

## Antes y después de cada render entero (25-12-2026)
- **Antes:** `node efectos_ok.js TALLER NN` pasa los efectos de todos los fotogramas sin pintar la escena y debe acabar en `EFECTOS_OK`. En el 99, un resplandor que quedó detrás de la cámara en UN fotograma dejó 179 sin pintar.
- **Después:** solo se monta si `r.log` acaba en `FULL_OK` (`cola_render.sh`, que lleva las rutas de la sesión del 97-99: cambiar `S`). Comprobar siempre que la duración del mp4 es la del guion: si faltan fotogramas, el montaje se corta en el primer hueco sin avisar.
- **Sonido que saturaba (99):** `loudnorm` trabaja a 192 kHz y el limitador iba antes de bajar a 48 kHz: al pasar a AAC los tiros llegaban a +1,4 dB. En `montarNN.sh` va así: `loudnorm=…,aresample=48000,alimiter=limit=0.70:attack=2:release=60:level=disabled` y AAC a 256k. El pico queda en −2,8 dB.
- **Ráfagas:** el fogonazo solo en la boca del cañón; la luz sobre la pared, suave y sin encender y apagar toda la imagen (parpadea; el comprobador lo da como «fotograma suelto roto»).

## Boca que se monta en los ojos (26-12-2026, vídeo 97)
Con `k_sorpresa` los ojos son grandes y todo lo que se dibuja a la altura de la boca (barba, bigote, dientes que muerden algo) se les sube encima. Es justo la queja «ojos mal dibujados». Arreglo: una copia de la cara solo para ese personaje, con los ojos algo más arriba y la boca más abajo (`97_tapon/three/barbudo97.js`: `cara`, `sorp` y `muerdeS`). Antes de pintar, hoja ampliada de cada personaje con barba, bigote o algo en la boca en TODAS sus caras. La huella del fotograma no nota estos cambios: borrar a mano los `.h` de esos tramos.

