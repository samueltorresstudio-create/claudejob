# POR QUÉ SUS PERSONAJES SE VEN MEJOR (26-12-2026)
El usuario: «hay algo que tienen los personajes que el nuestro no tiene y no logro saber qué es… los veo mucho mejores». Puestos lado a lado y medidos; prueba hecha sobre nuestros propios bocetos (`proyectos/102_frontera/bocetos/102_personajes_antes_y_ahora.jpg`).
1. **LA CARA BLANCA (lo que lo cambia todo).** La suya es papel blanco liso (brillo ≈95-99 %, color ≈2 %) con una sombra suave en un borde: es lo más claro de la pantalla y las facciones negras saltan. La nuestra es crema con degradado y sombra marrón (brillo ≈76-86 %, color ≈9-33 %): parece una bola de plástico y se confunde con madera, pared y arena. La blanca además coge la luz del sitio (azulada de noche, cálida de día).
2. **Tinta gorda.** Contorno, brazos y piernas del mismo negro grueso. Los nuestros: brazos de alambre y botas de goma.
3. **Ropa lisa:** un color y dos detalles. La nuestra: rayas, costuras, barro, brillos y degradados.
4. **La postura.** Los suyos se doblan, se apoyan, ladean la cabeza y miran a un lado con la cara desplazada hacia donde miran. Los nuestros están de frente, rectos y simétricos.
5. **El fondo les ayuda:** claro y de pocos colores fuertes detrás del personaje; el nuestro suele ser marrón sobre marrón.
Prueba 1+2+3: `three/blanco102_prueba.js` (capa sobre PJ82; `ch.pb` o `window.PB` = 0/1/2). Falta la 4 y la 5, que se hacen al animar y al pintar los decorados.
OJO: (a) la cabeza crema es la del tendero (80), aprobada, y la de los vídeos con más visitas (80, 82, 86): el cambio es una apuesta de estilo, no un arreglo probado con visitas. (b) `lessons.md`: una versión antigua «medida» con cabeza blanca, óvalos en 3/4 y cara desplazada le pareció rara: aquí no se cambian los ojos ni la forma, solo color, trazo y ropa. ESPERA SU «SÍ» antes de aplicarlo.

# SEGUNDA VUELTA: 4 VÍDEOS MÁS (mina de oro, túnel del preso, aceite en la tormenta, celda rosa) → PERSONAJES NUEVOS
El usuario: «quiero mejorar nuestros personajes más… me vas a pasar bocetos de nuestros personajes mejorados con todas las mejoras». Lo que se repite en los cinco vídeos:
1. Cara blanca SIEMPRE; solo coge el color del sitio (lila en la celda rosa, azul de noche).
2. **Silueta propia:** cada cabeza y cada cuerpo tienen otra forma (huevo, triángulo, píldora, barril, tablón). Se reconocen en negro.
3. Cuerpo corto (≈ alto de la cabeza), piernas largas de tinta que acaban en un piececito doblado; nada de botas.
4. **Cuerpo que se dobla** y cabeza que se ladea; casi nunca de frente y rectos. La cara se corre hacia donde mira.
5. Un rasgo exagerado por personaje (bigote, gafas de espejo, chistera blanca, moño) y gorro más ancho que la cabeza, torcido, con sombra en la frente.
6. Ropa de un color fuerte + 2 detalles + una banda de brillo. Manos: bola de tinta con un aro.
7. Cejas y ojos desparejados (una ceja arriba, un ojo entornado), dientes blancos, boca con lengua roja.
**Hecho en `proyectos/102_frontera/three/pjn.js`** (dibujante nuevo; lee los mismos datos que PJ82 y las manos caen en el mismo punto del mundo). Se enciende con `PJN=1 bash boc.sh TALLER`. Formas en `window.PJNC`, caras en `EX`, ropa en `ROPAN`; posturas por escena en `PO` de `boc102.py` (`n={bend,tilt,yaw}`, `lean`). Hoja: `node hoja_n.js salida.jpg`. Los ojos NO se han encogido. Cuidado: con `lean` + `tilt` > 15 en grupo los gorros se tapan.
Pendiente al animar: comprobar brazos y doblez en movimiento, sentado 17 (hermano), fondos con menos marrón. ESPERA SU «SÍ».
