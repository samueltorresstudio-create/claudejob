# Mega revisión de RicksClips (26-12-2026): caras, movimiento, luz, color, accesorios y animaciones especiales
Cinco vídeos mirados fotograma a fotograma (mina de oro, túnel al banco, aceite en la tormenta, celda rosa, muebles 2 cm): 13 hojas a 3,4 fps y 12 secuencias a 10 fps. Copiamos CÓMO está hecho, no sus personajes. Lo aplicado está en `proyectos/102_frontera/three/` (`pjn.js`, `comp102.html`, `boc102.py`, `mov102.js`).

## 1. Expresiones (lo que más le importa al usuario)
- **Una cara por idea, no por escena:** en 1,2 s el preso pasa por rabia con dientes → ilusión → guiño → media sonrisa. La cara cambia cada 0,4–0,8 s y casi siempre coincide con una palabra.
- **El cambio es de golpe:** 2–4 fotogramas, con un parpadeo en medio; no hay fundido lento de una cara a otra.
- **La cara base es SECA** (párpado a media asta, boca raya). Por eso, cuando los ojos se abren redondos, impacta. Si todos están siempre exagerados, no se nota nada.
- **Contraste en el plano:** uno grita y el otro ni se inmuta (capitán y cocinero). Regla: en un plano de dos, caras opuestas.
- **Cejas = la mitad de la expresión:** separadas del ojo, gruesas, una arriba y otra abajo para chulo/sospecha; el párpado se inclina con la ceja.
- Ojos que usan: media asta, círculo con pupila, círculo con pupila diminuta (pánico), ^ feliz, > < esfuerzo, raya (parpadeo o desprecio), entornado, uno abierto y otro cerrado.
- Bocas: raya, media sonrisa, sonrisa ladeada con dientes, dientes apretados en cuadrícula, o pequeña, boca grande con lengua, onda, bigote que sube con la risa. **Al hablar cambia cada ≈0,10 s entre 3–4 formas** (óvalo ancho, o, raya, dientes).
- Signos de cómic pequeños: gota de sudor, cara roja, media cara a oscuras con ojos rojos (el preso de la celda rosa), gafas que bajan para guiñar.
- **Hecho:** `pjn.js` tiene 27 expresiones (antes 13): nuevas guiño, pillo, sospecha, llanto, pucheros, maldad, alivio, asco, pánico, mareo, burla, aburrido, en blanco y «le hierve la cabeza». Hoja: `bocetos/102_v4_expresiones.jpg`, script `hoja_caras.js`. Cambio de cara: `faceFrom` + `faceU` (0..1, .13 s). Boca al hablar: `n.b` = habla, habla2, o, raya…

## 2. Cabeza
- Manda ella: ladea ANTES que el cuerpo (2–3 fotogramas) y se queda ladeada 8–15°. Asiente o niega con frases cortas.
- Los rasgos se desplazan hacia donde mira (no se estira la cara). De espaldas: cabeza lisa.
- **El gorro va por su cuenta:** llega tarde, se pasa y vuelve (el del cocinero se dobla entero; la chistera cae hacia delante al agacharse). → `n.hr`.

## 3. Cuerpo, brazos y tamaños
- Cuerpo ≈ alto de cabeza, piernas largas y finas, pies pequeños. Cada uno con silueta propia: judía, pera, campana, tubo.
- El tronco se dobla y se estira: al susto crece ≈7–10 %, al pararse se aplasta ≈6–9 %, en la risa bota. → `n.sq`, `n.bend`.
- Brazos: uno hace el gesto y el otro descansa (en la cadera, en la tripa). Codo siempre marcado. La mano va al sitio en ≈0,15 s, se pasa un poco y se queda.
- Los importantes ocupan mucho: la cabeza del que habla mide 25–45 % del ancho de la pantalla; al fondo, otro pequeño reaccionando.

## 4. Piernas y andar
- Andar ≈1,5 pasos/s, cuerpo inclinado 8–12° hacia delante, las piernas se CRUZAN y se doblan, el pie apoyado no resbala, el cuerpo sube y baja en cada paso y los brazos van al revés.
- La risa levanta una rodilla. El esfuerzo abre las piernas y hunde la cadera. Sentados: cruzadas o colgando.
- Prueba hecha: `mov102.js` (andar, me hago pis, carcajada, cadena de caras) → `102_v4_prueba_movimiento.mp4`.

## 5. Color (medido)
| | Suyo (media) | Nuestro antes | Nuestro ahora |
|---|---|---|---|
| Zona casi blanca | 21 % | 7 % | 27 % |
| Contraste | 0,24–0,29 | 0,21 | 0,25 |
| Color (saturación) | 0,30–0,59 | 0,39 (celda 0,15) | 0,47 |
- **Un color fuerte por sitio** y no se repite: celda rosa, barco rojo, cocina amarilla y turquesa, noche azul. El personaje lleva el color contrario.
- Nuestros sitios del 102: casa turquesa, baño rosa, tienda del general roja, celda amarilla, cárcel azul, casa de los hermanos violeta, el otro país dorado, noche azul fuerte. Nada de grises ni marrones de fondo.

## 6. Luz y sombra
- La cara NUNCA pierde el blanco: ni de noche (allí, blanco azulado). El cuerpo sí oscurece. → en `DRAW2`, la cabeza se pinta aparte (`soloCab`) y no se multiplica por el azul.
- Sombra de **borde duro** en cara y cuerpo (dibujo recortado, lila, no gris). A veces una sombra recta cruza la cara. → automático con PJN; `ch.media=[x,ángulo]`.
- Haces de ventana con barrotes y mancha en el suelo que CRUZAN al personaje. → efecto `ventana` (`bgfx`/`fx`).
- Sombra gigante en la pared. → `ch.pared=[dx,dy,escala,fuerza]`.

## 7. Accesorios y detalles pequeños
- Uno por personaje y siempre a la vista: flor en la solapa, gafas de espejo, gorra con chapa, mancha de tatuaje, pañuelo. Sirve para reconocerlo de espaldas o en pequeño.
- Los nuestros: hombre = lápiz en la oreja, pañuelo rojo y metro; general = monóculo con cadenita; flaco = silbato; policía = porra; madre = pendientes; niño = tirita; alcaide = llaves.
- En los decorados: calendario, cartel, foto, gato. Siempre hay algo que mirar la segunda vez.

## 8. Animaciones especiales (elegir 1–2 por vídeo, además del efecto grande)
1. Grietas y venas rojas que salen del personaje al reírse o enfadarse. 2. Media cara a oscuras y ojos rojos. 3. Calle cortada por la mitad con el túnel debajo. 4. Vista a través de un objeto (mirilla, lupa, prismáticos, cámara de seguridad en blanco y negro). 5. Rayos X de una maleta. 6. Subida al cielo y bajada en otro sitio. 7. Fundido corto con los dos sitios a la vez. 8. Objeto gigante delante (cronómetro, olla, llave) y el personaje detrás. 9. Se tira de cabeza al agujero y solo se ven las piernas. 10. Puerta que explota hacia cámara. 11. Dinero volando y pegado al cuerpo. 12. Mecha que chisporrotea en primerísimo plano. 13. Chorro y corona de salpicadura. 14. Suelo que se agrieta con cada paso. 15. El personaje engorda con lo que se guarda dentro.
- **Para el 102:** la ola de postes (efecto grande), la frontera vista desde el cielo, el poste gigante delante, y media cara a oscuras cuando el hombre decide volver a hacerlo.

## Lista al revisar un vídeo de este estilo
- [ ] ¿La cara cambia al menos cada segundo y con la palabra? ¿Hay caras opuestas en el plano?
- [ ] ¿Cabeza primero, cuerpo después, gorro al final? ¿Alguien sentado o de pie más de 0,8 s igual?
- [ ] ¿La cara es lo más blanco del plano, también de noche?
- [ ] ¿Se puede decir el color del sitio en una palabra? ¿Se repite con otro sitio?
- [ ] ¿Hay sombra de borde duro y una luz con forma (ventana, lámpara, foco)?
- [ ] ¿Quien habla ocupa al menos un cuarto del ancho?

## 9. Lo aprendido al REDIBUJAR un personaje de cada vídeo (26-12-2026)
El usuario pidió «recrea un personaje de cada vídeo que te pasé y compara». Solo estudio: esos personajes NO se usan en nuestros vídeos. Código `102_frontera/three/estudio/recrea.js`, hojas en `102_frontera/bocetos/estudio/`.
- **Contorno desigual:** fino en el lado de la luz y unas 3 veces más gordo en el de la sombra y por debajo de la cabeza. El nuestro era igual por todos lados.
- **Cabeza = casi un círculo** que se estrecha un poco hacia la barbilla; la parte de arriba la tapa el gorro o el pelo.
- **Cara limpia:** sombra lila suave solo en una esquina de abajo. SIN franja gris bajo el gorro.
- **Rasgos juntos y mucho blanco alrededor**; boca muy pequeña cuando la cara es seca.
- **Gorro casi del ancho de la cabeza** (el nuestro sobresale más), con un par de rayitas de brillo.
- **Ropa con brillo metálico** (claro-oscuro-claro) y detalles finos: solapas, bolsillos, costuras.
- **Fondo con textura y luz** (madera, roca, manchas): es donde más lejos se queda un dibujo plano.
- En `pjn.js`: `window.TRAZO=1` (o `ch.trazo`, y `ch.ls=-1` si la sombra va a la izquierda) enciende el contorno desigual y quita la franja gris. APAGADO hasta que el usuario diga «sí».

## 10. CÓMO VAN COLOCADAS LAS CABEZAS (el usuario, 26-12-2026: «Mira cómo están colocadas las cabezas»)
- **Tranquilo = cabeza RECTA y centrada** sobre el cuerpo, aunque el cuerpo se incline. Solo se ladea en acción o con cara fuerte (susto, risa, rabia, pánico, llanto). Nosotros las llevábamos torcidas 6–14° en casi todas las escenas.
- **Barbilla metida en el cuerpo:** sin cuello, la cabeza va por delante y tapa el borde de arriba del cuerpo.
- **Hombros estrechos escondidos bajo la barbilla:** arriba el cuerpo mide como la mitad de la cabeza y se ensancha hacia abajo.
- **Los brazos salen de debajo de la barbilla**, y uno pasa por delante del cuerpo.
- **Ojos justo en el centro del círculo**, boca a 0,4 del radio por debajo. Nosotros los teníamos más bajos.
- **Rasgos casi centrados** (se corren como mucho un 5–6 % hacia donde mira).
- Todo metido en `pjn.js` con `TRAZO=1` (junto al contorno del apartado 9). Pintar: `TRAZO=1 PJN=1 bash three/boc.sh TALLER`. Los `tilt` de las escenas se reducen solos (×0,22 tranquilo, ×0,6 cara fuerte).

## 11. ESCENARIOS (el usuario, 26-12-2026: «Analiza ahora los escenarios»)
139 fotogramas suyos (5 vídeos) contra nuestras 23 escenas v5 del 102. Hoja: `102_frontera/bocetos/estudio/escenarios_comparados.jpg`; medidor: `three/estudio/medir_escenarios.py`.

| Medido | Suyo | Nuestro |
|---|---|---|
| Parte oscura del plano | 27 % | 14 % |
| Luz de las esquinas frente al centro | 0,80 (esquinas más oscuras) | 1,06 (más claras) |
| Detalle en la parte de arriba (techo, cielo) | 6 % | 2 % |
| Parte del color que se llevan los dos tonos principales | 85 % | 79 % |

1. **Cámara en esquina, no de frente:** se ven techo, dos paredes y suelo, con el suelo en diagonal. De frente solo cuando manda un objeto gigante (la cámara del banco).
2. **Un color por sitio y el resto neutro** (celda rosa + suelo gris). Nosotros ponemos suelo, pared y techo de colores vivos a la vez.
3. **La luz cae encima de los personajes:** sombra de ventana o barrotes que parte cara y cuerpo; el fondo lejano, más claro y con neblina.
4. **Rincones oscuros:** la vista va al centro. El nuestro tiene el techo encendido y vacío (gran mancha amarilla).
5. **Textura pintada** (roca, madera, manchas, grietas) y piezas pequeñas (tablas y ladrillo fino). Nuestros ladrillos son enormes.
6. **Tres grosores de línea:** muy fina en el fondo, media-gorda en el objeto que importa (nevera, sofá), la más gorda en el personaje.
7. **5–8 cosas de verdad por sitio**, varias con letras (calendario, teléfono, notas, caja «CANDLES», contador). Alguna es un chiste.
8. **Un objeto gigante** junto a un personaje pequeño, y algo cortado muy cerca de cámara.
9. **El suelo llega hasta abajo.** En varias escenas nuestras (casa, baño, hermanos, tienda) se ve el canto del decorado, como una maqueta: QUITARLO SIEMPRE.
10. **El mismo sitio cambia de luz** (salón de día, de noche y al atardecer), y entre medias vistas raras: desde arriba, corte de la calle, primerísimo plano de un objeto.

**Lista para cada escena:** ¿se ven dos paredes? ¿un color + neutro? ¿sombra encima de alguien? ¿esquinas más oscuras que el centro? ¿5 objetos? ¿algo gigante o muy cerca? ¿el suelo llega abajo?

## 11 bis. TORSO (27-12-2026)
Barbilla → cadera = 0,90–1,02 del ancho de la cabeza; ancho del torso 0,60 (delgados) a 1,0 (guardia). Bajo del cuerpo curvo. Hecho en `pjn.js` (`ALTO`).
