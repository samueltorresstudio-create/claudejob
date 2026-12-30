# 108 · EL MISMO CAJERO
**29-12-2026, ÚLTIMO: el usuario lo ve «normalito» y NO quiere cambios («no lo cambies ya», «para el próximo te lo dije»). SE QUEDA COMO ESTÁ, no arreglar la lista de fallos salvo que lo pida. Lo de los planos muy cerrados es norma para el siguiente vídeo (`quejas_usuario.md`).**

**Estado (29-12-2026, 15:55 UTC): VÍDEO ENTERO MONTADO CON VOZ Y ENVIADO AL USUARIO (`video/108_cajero_con_voz_VER.mp4`) CON LA LISTA DE FALLOS: ESPERA QUE DECIDA CUÁLES SE ARREGLAN.** No arreglar nada antes. 70,67 s, 2.120 fotogramas, −15 LUFS (sin escuchar), cortes en 34,63 y 62,57. Bocetos dados por buenos porque mandó el MP3 sin poner pegas. Portada (enviada, sin opinión) y textos (`textos/publicar_108_cajero.txt`) hechos. Los fotogramas pintados están solo en la nube: si se cierra la sesión, `cd three; bash sync.sh TALLER; bash monta_todo.sh TALLER` lo rehace (≈1 h). Plan: `PLAN_ESCENAS.md`; sonidos: `three/SUCESOS108_A.md` y `_B.md`; revisión completa: `REVISION_CON_VOZ.txt`.

## Fallos encontrados (numerados como en la lista que tiene el usuario)
1. 52,90: un fotograma tapado, la cámara atraviesa una maceta (1587).
2. 21,4-23,0: la cadena y el candado aparecen ya puestos en la farola (643-692).
3. 59,2-59,9: ella sale del camión atravesando el volante y el parabrisas (1774-1800).
4. 25,3: el cajero ya está en su sitio antes de que vuelva la farola (756-790).
5. 16,4 y 19,6: el bocadillo le tapa el ojo al morder (489-497, 585-593).
6. 46,4-48,2: el vigilante parece de pie en el baño, le asoma la gorra con la puerta cerrada y pone LIBRE (1393-1449).
7. 56,1 y 57,5: el subtítulo pisa una cara (1678-1688, 1723-1730).
8. 4,1-4,8: suelta la carretilla y le sigue sola (124-146).
9. Pequeños: poste por delante 12,1 (362-364); cierra el cajero sin tocarlo 13,8 (410-417); giro en un fotograma 28,7 (857-866); piernas en X 38,1 · 42,5 · 44,2 · 44,5 · 60,6 · 61,0; móvil que sale sin bolsillo 28,6 · 30,8 · 37,2.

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
- 29-12-2026, al ver los 17 bocetos: «Los dos cajeros son muy infantiles.» Se hizo una v2 realista y muy detallada (sin enseñar) y añadió: «Mira los del vídeo. Son más básicos.» → **CAJEROS v3** (`salas108.js`): caja lisa de chapa apagada y gastada, una pantalla con una cifra (0 € / 10 €), teclado, dos ranuras, puerta con cerradura y nada más. El bueno, crema y azul grisáceo con «SIN COMISIÓN»; el caro, granate y gris oscuro. Letrero «10 €» rojo liso, sin bombillas y con dos caras. Primer plano: `bocetos/c_cajeros_cerca.jpg`; las 17 repintadas (`three/hojas_usuario.py` monta las hojas). Las vistas vacías `a_*` y `c_hoja.jpg` siguen con los viejos. Falta su «sí».

## Decisiones del director
- El jefe NO ve nunca a la señora hasta el final (si no, se cae el remate). El vigilante sí, y la saluda siempre.
- El 8.º baño cae sobre el cajero. El «10 €» del camión, con el número tapado de barro (`tapa: 1`) hasta la escena 11.
- Orden de trabajo de los bocetos: `ENCARGO_BOCETOS.md`. Cámaras y posturas de cada escena: `three/boc108.py`.
- Jefe (`je`): no usar las caras `k_panico` ni `k_hierve` (la gota o las cejas le pisan los ojos). La multitud solo sabe andar de frente o de espaldas, no de lado.

## Bocetos, primera vuelta del crítico (ya arreglado y mirado por el director)
Era: c_12 sin la señora ni el «10 €»; c_10a paga con billete (va tarjeta); c_09 sin giro y con gemelos (24 hinchas más, h25-h48); c_04a sin el cajero; c_04b sin volante; c_05 localizador en el aire y falta la c_05b (devuelto y cargado); barro que tape el número del «10 €»; c_11 mano rota y sin cajero rojo.
Para la animación: el móvil del jefe no cambia de mano solo (c_06 → c_07a) ni desaparece; ver el cajero justo antes de que caiga el octavo baño; en «No falta dinero», la puerta abierta con los fajos; el vigilante, un gesto distinto cada vez (encogerse, parar el tráfico, saludar); sol más bajo o focos en 11 y 12; palotes 17, 18 y 19 contables; cajero recto en la 3 y girado 16° en la 2; la cámara viaja por la cola hasta la esquina; la 10b tarda 16-19 s por fotograma.
Puntos flojos conocidos: c_08 parece en cuclillas (que se le vea sentarse); c_12 con cabezas al 17-19 % y mucha grada arriba (acercar en el vídeo); c_10a con cabeza al 15 % (empezar cerca y abrir); c_05 solo se nota garaje por la persiana. El final (c_12) es en la acera de enfrente, junto al camión: de la 11 a la 12 la cámara rodea el camión o gasta un corte. En la 4a, cajero y farola están movidos respecto a la 4b. Antes de animar: rellenar la tabla TORSO de `motor108.py` y probar en movimiento (nada se ha visto aún en vídeo).
