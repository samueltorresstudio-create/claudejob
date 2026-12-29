# 108 · EL MISMO CAJERO
**Estado (29-12-2026): GUION v6 APROBADO. BOCETOS TERMINADOS Y ENSEÑADOS (17 escenas, `bocetos/c_usuario_1..3.jpg`, numeradas): FALTA SU «SÍ» Y SU MP3** (→ `audio/voz108_original.mp3`). Calle `a_*`, reparto `b_*`, escenas `c_*`, 48 hinchas en `multitud108.js`. Después: sonidista (tiempos) → animador → render → revisor. Elegida por el usuario: «Haz el del cajero. Mira el guion q tiene y sus animaciones».
Original: https://www.youtube.com/shorts/PkBXFM-UE_w · análisis de su guion y sus planos: `ORIGINAL.md`.
Título propuesto (diecinueve, no diecisiete, por el usuario): **Robó el mismo cajero diecinueve veces… y siempre lo devolvió**.
Motor de partida: `../107_barrotes/three`. Guion: `archivoraro_archivo/textos/guion_108_cajero.txt`.
Momento especial propuesto: llueven ocho baños portátiles en fila y tapan el cajero.
Orden: guion (su «sí») → bocetos (su «sí») → su MP3 → vídeo entero. Personajes nuevos, nada de cárcel ni pintura.

## Lo que ha pedido el usuario
- 29-12-2026: «No reutilices mucho a los personajes de los otros vídeos, crea nuevos.» → reparto desde cero. No repetir los del 102 (boina, quepis verde, general de bigote de manillar, policía de casco azul), 105 (municipal de casco blanco y bigote de morsa, guardia de mandíbula enorme, guardia larguísimo con gafas, el de la grúa con gorra ladeada, patillas y palillo), 106 ni 107 (preso, alcaide de blanco, guardia viejo con capa y farol, guardias guasones, gallina). Tampoco los del original.
- 29-12-2026, sobre el guion: «En vez de decir que lo robó 17 di 19, porque no cambia nada y así se cambia un poco.» → 19 en la voz, el título, los palotes (16, 17, 18 y la final) y la portada. No ha pedido más cambios; falta su «sí».
- 29-12-2026, sobre el guion v3 (bar, casa, cama, café, fachada volando): «¿Por qué no lo haces a la salida del estadio, como en una pared, y no dentro de un bar? Haz lo que sea como parecido al del vídeo en los escenarios, pero cambiándolo. En vez de que sea un mercado, sea un estadio… que no cambie tanto.» → MISMOS ESCENARIOS QUE EL ORIGINAL (`ORIGINAL.md`): calle, entrada, pared, camión, garaje, acera de enfrente. Tabla escena a escena en el guion. El decorador tiene que seguirla.
- 29-12-2026, sobre el guion v5: «Ponle el localizador también. Pon también baños.» → localizador en vez de cámara y ocho baños en vez del portero hinchable (hacían lo mismo; se le ha dicho).
- 29-12-2026, al ver el reparto: «En el vídeo del canal aparecen un montón de personajes a veces. En lo de la cola para la caja y para entrar.» → MULTITUD de verdad en dos planos: la gente llegando a la entrada (desde arriba, frase «En los puestos…») y la cola sin fin del cajero rojo («Trescientas personas en la cola»). 24 hinchas distintos por piezas (`h01`…`h24`) más los cuatro con nombre; 40-60 a la vez en pantalla. Al reparto no le ha puesto pegas.

## Decisiones del director
- El jefe NO ve nunca a la señora hasta el final (si no, se cae el remate). El vigilante sí, y la saluda siempre.
- El 8.º baño cae sobre el cajero. El «10 €» del camión, con el número tapado de barro (`tapa: 1`) hasta la escena 11.
- Orden de trabajo de los bocetos: `ENCARGO_BOCETOS.md`. Cámaras y posturas de cada escena: `three/boc108.py`.
- Jefe (`je`): no usar las caras `k_panico` ni `k_hierve` (la gota o las cejas le pisan los ojos). La multitud solo sabe andar de frente o de espaldas, no de lado.

## Bocetos, primera vuelta del crítico (ya arreglado y mirado por el director)
Era: c_12 sin la señora ni el «10 €»; c_10a paga con billete (va tarjeta); c_09 sin giro y con gemelos (24 hinchas más, h25-h48); c_04a sin el cajero; c_04b sin volante; c_05 localizador en el aire y falta la c_05b (devuelto y cargado); barro que tape el número del «10 €»; c_11 mano rota y sin cajero rojo.
Para la animación: el móvil del jefe no cambia de mano solo (c_06 → c_07a) ni desaparece; ver el cajero justo antes de que caiga el octavo baño; en «No falta dinero», la puerta abierta con los fajos; el vigilante, un gesto distinto cada vez (encogerse, parar el tráfico, saludar); sol más bajo o focos en 11 y 12; palotes 17, 18 y 19 contables; cajero recto en la 3 y girado 16° en la 2; la cámara viaja por la cola hasta la esquina; la 10b tarda 16-19 s por fotograma.
Puntos flojos conocidos: c_08 parece en cuclillas (que se le vea sentarse); c_12 con cabezas al 17-19 % y mucha grada arriba (acercar en el vídeo); c_10a con cabeza al 15 % (empezar cerca y abrir); c_05 solo se nota garaje por la persiana. El final (c_12) es en la acera de enfrente, junto al camión: de la 11 a la 12 la cámara rodea el camión o gasta un corte. En la 4a, cajero y farola están movidos respecto a la 4b. Antes de animar: rellenar la tabla TORSO de `motor108.py` y probar en movimiento (nada se ha visto aún en vídeo).
