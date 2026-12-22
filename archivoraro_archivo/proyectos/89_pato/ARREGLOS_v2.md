# 89 «El pato»: qué arreglar en los clips de prueba (v1 → v2)
Queja del usuario (22-12-2026): «El martillo está raro. La animación de cuando vean los enemigos es rara y algo descoordinada».
El resto no lo ha criticado: NO cambiarlo. Diagnóstico mirando los fotogramas (la causa es deducción de Claude, el usuario no la detalló).

## 1. El martillo (clip A, `three/prueba89.py`: `maza(t)`, y quien lo usa en `pato_A` y `stateA`)
Qué se ve mal:
- Sube a un LADO, a la altura de la cara, cogido con una mano por la punta del mango y un brazo de alambre: parece que flota. Nunca pasa por encima de la cabeza.
- Baja en 2–3 fotogramas (1,03 → 1,10 s) girando sobre la mano, sin arco ni peso; al subir pasa por delante del cuerpo.
- El pato casi no pone el cuerpo; la otra mano está en la escopeta.
- Con el sargento (6,6–10,7 s) la maza queda cruzada sobre el pecho del sargento.
Cómo tiene que ser:
- Las DOS manos en el mango (una abajo y otra a media altura, con `reach`), escopeta sola sobre el yunque.
- Arco grande de verdad: atrás y por ENCIMA de la cabeza (cuerpo estirado, de puntillas, un instante colgado) → baja acelerando en 4–5 fotogramas con la cabeza de la maza por delante → golpe → cuerpo doblado y rodillas flexionadas → rebote corto → vuelve a subir despacio, porque pesa.
- El cuerpo tira de la maza (cadera, torso, cabeza y maza en ese orden, no todo a la vez). La mirada va a la punta de la escopeta.
- La cara plana de la maza cae justo en la punta; el aplastamiento (`m`) cambia en ESE fotograma.
- Al llegar el sargento, la maza baja al suelo, apoyada, sin tapar a nadie.
- Mantener los momentos `HIT` (el sonido va con ellos) y que la punta crezca golpe a golpe.

## 2. Cuando se ven los enemigos (clip B, 4,0–6,35 s: `cinco_B`, `S['telon']` en `stateB`, cámara `KB`)
Qué se ve mal:
- Los enemigos SUBEN por encima de las hojas (4,20–4,50 s) ANTES de que las hojas caigan (4,57–4,80 s), y suben sonriendo. No se entiende que el disparo los descubre.
- Las hojas se hunden todas a la vez, en bloque, no cortadas de lado a lado como dice la voz.
- Todo ocurre a la vez: cámara avanzando, pato cruzando por abajo, hojas, enemigos y subtítulo. No se sabe dónde mirar.
- De 5,0 a 6,35 s se quedan casi quietos con la misma cara. Luego caen.
Cómo tiene que ser, por orden y una cosa cada vez:
1. Los perdigones cruzan y la cámara YA está colocada, quieta y sin el pato delante (que salga de cuadro antes).
2. Medio segundo de silencio: las hojas siguen en pie, con la línea del corte.
3. Las hojas caen en OLA de izquierda a derecha (retraso según la x), por delante de enemigos que YA estaban ahí, agachados y quietos (quitar la subida desde el suelo `-.85`). Cada uno queda descubierto cuando cae SU mata.
4. Cada uno reacciona justo al quedar descubierto (sonrisa → sorpresa, encogido), en el mismo orden que la ola; el pequeño, el último.
5. Se miran la barriga y entre ellos: una mirada clara, no cinco cosas distintas.
6. Caen como dominó en el MISMO sentido que la ola (ahora caen al revés, empezando por la derecha: comprobar que se lee mejor).
Ajustar `audio_prueba89.py` si se mueven tiempos. Quitar el subtítulo de encima de la cara del pato (4,1–4,3 y 7,4–7,5 s).

## Cómo trabajar
- `bash preparar_89.sh TALLER` y `bash three/todo_prueba89.sh TALLER` (en segundo plano; ~14 min los dos clips, y luego solo se rehace lo que cambia).
- Antes del render completo: previa con `three/previa.sh A|B paso salida` y mirar el movimiento con `tira.py carpeta hoja.jpg columnas ancho [desde hasta]` a fotogramas SEGUIDOS en los golpes y en la caída de las hojas.
- `saltos.py` y `destellos.py` siempre; comprobador con `--no-duracion`.
