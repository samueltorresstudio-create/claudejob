# Referencia del tanque (vídeo del usuario, 09-12-2026) — @segmentzero, «Why did this tank drive into a ditch?» (Churchill ARK, Italia 1944)
El usuario: «la diferencia entre 500k y 4-8 millones son las animaciones realistas y de movimiento; este vídeo me gusta mucho todo».
Lo que hace (hojas `hoja_2fps.jpg`, `claves.jpg`):
- Mundo 3D REALISTA-estilizado, SIN contorno: tanques con detalle real (ruedas, orugas con eslabones, rampas, remaches, números y letreros «WELCOME»).
- Luz de HORA DORADA: sol bajo lateral, sombras largas y nítidas, tierra naranja, cielo azul con nubes, bruma al fondo; colinas italianas, viñedos, cipreses, olivos.
- Personajes de cabeza redonda (como los nuestros) con casco o boina, DENTRO del mundo, a escala pequeña respecto al tanque.
- Cámara SIEMPRE en movimiento: aéreas cenitales que siguen al tanque, picados de 45°, plano a ras de suelo con la oruga pasando por encima de la cámara (el tanque pasa por encima del refugio y el soldado del té no se mueve), seguimientos laterales, zoom lento.
- Movimiento real: orugas que giran, ruedas que ruedan, polvo, humo de disparos, cañones que retroceden, el tanque se inclina al bajar a la zanja y rebota.
- Insertos: material de archivo en blanco y negro con rótulo («ARK IN POSITION · ITALY 1944») al final, como prueba de que es real.
- Subtítulo de una palabra en el centro, en blanco con borde.
Para el 83 (tanque con cadenas): copiar este nivel → tanque Sherman Crab detallado, orugas y ruedas animadas, cadenas que giran con física, tierra que salta, explosiones, cámara aérea y a ras de suelo.

## Variación 2 (otro canal, @HistoryZClips, en español) — el usuario prefiere CLARAMENTE la primera
Hoja: `variacion2_hoja.jpg`. Misma historia pero más «dibujo»: personajes 2D planos con contorno, decorados más pintados y planos
(fachadas rosas, pinos piñoneros, cipreses), mirilla circular, plano cenital del convoy. Subtítulos en mayúsculas.
→ Para el 83 seguimos la PRIMERA (mundo 3D realista con luz dorada, movimiento de cámara y peso). De esta solo vale como idea:
plano cenital de varios vehículos en la carretera, plano a través de prismáticos/mirilla y el pino piñonero en el paisaje.

## Segundo análisis (09-12-2026, antes de montar el 83) — hojas cada 0,5 s + recortes del Sherman (`sherman_ref.jpg`)
**Fluidez**
- El vídeo va a **60 fps** (nosotros a 30: por eso se ve menos suave). Montar el 83 a 60 fps.
- Planos LARGOS: cortes en 12,2 · 18 · 23 · 25 · 27,5 · 35 · 40 · 43 s → 3–12 s por plano, y dentro de cada plano la cámara se mueve sin parar y despacio (travelling, grúa, giro lento alrededor del tanque). Pocos cortes = sensación de fluidez.
- Desenfoque de movimiento en lo rápido (ruedas que pasan por encima de la cámara a los 31–34 s).
- Los tanques avanzan despacio y con peso; nada de golpes de cámara bruscos.
**Encuadres** (lo que pide el usuario: «que se vea más el tanque»)
- Casi siempre plano general o medio con el tanque ENTERO: picado a 45°, aéreo alto que sigue a la columna, lateral a media altura.
- Solo 1 plano muy cerca (las ruedas pasando sobre el soldado del té) y está justificado por la historia.
- Personajes pequeños respecto al tanque, dentro del mundo (asomados a la escotilla, en la trinchera, en grupo delante de la colina).
**El tanque Sherman de la referencia** (copiarlo lo más posible)
- Verde oliva LIMPIO y saturado (≈ #5f6a3a en luz, #2e3520 en sombra), poco polvo, sombras marcadas en las juntas (oclusión), aspecto «juguete realista».
- Marcas: cuadrado ROJO con número blanco («52») en el frontal del costado, cuadrado rojo con borde y «20» en la torreta, matrícula blanca «T152368» en el costado del casco. (Nuestro: estrella blanca + mismas marcas.)
- Tren de rodaje VVSS: 3 bogies por lado, cada uno con 2 ruedas de radios (6 agujeros), brazos del bogie y rodillo de retorno encima; rueda motriz dentada delante; oruga gruesa con tacos. Ruedas del MISMO verde que el casco (no claras).
- Torreta fundida redondeada, cañón corto, jefe asomado por la escotilla.
- Luz de hora dorada lateral: un lado del tanque muy iluminado y el otro en sombra fresca → volumen.
**Color general**: tierra naranja intensa, cielo azul limpio, sombras largas casi negras-azuladas, alto contraste. Nada de bruma lechosa delante del tanque.

## Cómo se mueven los personajes (análisis 09-12-2026, para el «acting» del 83)
- Casi no andan: lo que se mueve es la cámara. Los personajes, en cambio, **nunca están quietos**: respiran (bote suave) y miran alrededor.
- **Reacción en la palabra clave**: la cabeza gira hacia lo que pasa con inercia (se pasa un poco y vuelve) y la cara cambia de golpe (bizca → ojos abiertos → sorpresa).
- **En grupo no reaccionan a la vez**: cada uno 0,1–0,3 s después del anterior.
- Risa = ojos cerrados, cabeza atrás y bote del cuerpo.
- Objetos en uso (taza, palo, fusil) y **temblor/sacudida** cuando pasa el tanque o explota algo.
- En el 83: capa `life()` en video83.py (respirar, miradas, `react`, `sacude`, `risa`), `spring()` para gestos con rebote, `manos_arriba()`.
