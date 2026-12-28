# TODAS LAS QUEJAS DEL USUARIO · lista OBLIGATORIA (10-12-2026)
Se pasa **3 veces**: (A) al terminar el guion, (B) con los bocetos/fotos y (C) con el vídeo renderizado EN MOVIMIENTO, antes de
enseñar NADA. Si un punto falla, no se enseña. Detalle e historia de cada queja en `lessons.md`. El listón es el 82 «el titiritero».

## A · GUION
- [ ] 61–70 s: **180–200 palabras** a ≈3 palabras/s de «Stickmans». Contarlo antes de animar (el 83 dio 1:34).
- [ ] Fórmula 80/82: absurdo → **burla con chiste o mote** → punto de vista del enemigo → **«Verás:»** + comparación de casa → funciona y **remata el que se burlaba**.
- [ ] Gancho = la acción rara en una frase completa (no telegráfica, no de ambiente, sin el resultado). La razón se guarda hasta el 60–70 %.
- [ ] Sin fechas ni países en el gancho, sin nombres que no aporten, sin bucle final, sin series nuevas.
- [ ] Historias INVENTADAS permitidas (el usuario, 10-12-2026): no hace falta comprobar datos en la web; solo que la historia tenga lógica y se entienda.
- [ ] **Ideas: nunca repetir una ya propuesta en otra tanda** (el usuario, 10-12-2026: «la 5 la repetiste»). Mirar `textos/ideas_*` antes.
- [ ] **Idea que se entiende en una línea**: el objetivo del protagonista (escapar, cazar al francotirador…) dicho claro desde el gancho (la del ataúd «no la entiendo»).
- [ ] Cada frase tiene una imagen que se puede dibujar con personajes (si una frase solo se puede ilustrar con paisaje u objeto, se reescribe).

## B · PLANOS Y BOCETOS (fotos dentro del mundo 3D, nunca fondos planos)
- [ ] **Gancho visual: el PROTAGONISTA haciendo lo absurdo en el fotograma 0** (nunca un vehículo, objeto o paisaje solo).
- [ ] **Personajes protagonistas**: grandes (plano medio o primer plano), reaccionando; máximo 2–3 s seguidos sin personajes. Vehículos y paisaje = fondo.
- [ ] **Pocos sitios y cercanos** (como la trinchera del 82). Máximo **2 cortes**; el resto, cámara que se mueve DENTRO del sitio (giro, acercarse, seguir una acción). **Nada de vuelos largos** entre sitios ni objetos que cambian de sitio durante el movimiento.
- [ ] **Escenas con detalles** en cada plano: atrezo de época, humo, gente al fondo, objetos en primer término, carteles con texto en español. Nada de campo vacío, pared vacía, suelo vacío en la mitad de abajo, ni fondo negro.
- [ ] Lo que dice cada frase SE VE a la vez (sobre todo el truco y el giro).
- [ ] Geografía con lógica: quién ve a quién, dónde está cada cosa, cámara del lado de los personajes (nada de alambradas delante).
- [ ] Nadie cortado por el borde, cabezas y manos dentro, caras sin tapar (> 30 %), subtítulo sin tapar caras.
- [ ] Colores naturales y apagados, como 82/86/88 (madera, chapa, cuero, caqui); NADA muy saturado (22-12, 87 v3 rechazado por eso). Lo protagonista destaca por luz y contraste; noche oscura pero legible.
- [ ] Ningún rótulo flotante, ni HUD, ni nube de pensamiento, ni bocadillos.

## B2 · PERSONAJES
- [ ] Solo los personajes pjT aprobados; distintos por silueta (casco, gorra, boina, gafas, bigote, altura), no solo por color.
- [ ] Caras: SOLO k_chulo, k_contento, k_rabia, k_sorpresa (+ k_esfuerzo haciendo fuerza) y las 8 nuevas aprobadas el 24-12-2026 (carcajada, triste, preocupado, miedo, malvado, dolor, guino, orgullo). Sin cambiar piel ni color de rasgos.
- [ ] **Manos = bolas de tinta SIN DEDOS** (nunca `hand:"open"`), tamaño normal (`hs` ≤ 1,2).
- [ ] Gafas centradas en el ojo con todas las caras; sombreros y cascos asentados en la cabeza.
- [ ] Objetos al tamaño real y siempre con una mano que los sujete; brazos que se vean (`front:1`, el que gesticula delante).
- [ ] Pies en el suelo o en la cara de arriba de la caja EN PANTALLA; agachados con hip +60–80, nunca colgando de patas largas.

- [ ] **La cara k_sorpresa original (ojos de aro con puntito) GUSTA: no cambiarla** (84, 11-12: la cambié por error y se enfadó: «usa la que estabas usando antes, así estaba muy bien»). Si una queja no está clara, PREGUNTAR antes de cambiar algo ya aprobado.

- [ ] **Nada de planos demasiado cerca** (84 gancho: «has hecho al principio un plano muy grande»): primer plano = cabeza entera con el gorro + hombros + algo de fondo; nunca la cara llenando la pantalla.

## C · ANIMACIÓN (se revisa EN MOVIMIENTO: clip de 2–3 s de cada tipo de acción, no fotogramas sueltos)
- [ ] **Andar natural**: pie de apoyo clavado, bote, peso, brazos al contrario; de frente pasos en el sitio, nunca piernas en X, nunca patinar ni flotar. Tira de 8–16 fotogramas seguidos.
- [ ] **Nada robótico ni repetitivo**: cada gesto dirigido a mano por la frase (anticipación → acción → exceso → asentamiento). Prohibidos los bucles automáticos de gestos y los vaivenes con senos.
- [ ] Nadie quieto más de 1 s (con acciones grandes que se vean en el móvil, no respiración).
- [ ] Cara distinta cada 1–2 s y que encaje con lo que pasa (nada de sonreír al recibir un disparo); el que habla mueve la boca.
- [ ] Algo nuevo en pantalla cada 2–3 s; cámara nunca quieta más de 1 s.
- [ ] Sin parpadeos, fotogramas rotos ni cámara atravesando cosas (`spikes.py`, COMPROBADOR).

## D · ENTREGA
- [ ] **Subtítulos SIEMPRE, y SIEMPRE BLANCOS con borde negro, NUNCA amarillos** (repetido el 06-12 y el 11-12: en el 84 salieron amarillos y se quejó), también en las pruebas sin voz.
- [ ] Sonido: efecto por acción, música, nada de silencios.
- [ ] Revisión final del MP4 entero a 3 fps + COMPROBADOR sin ERROR.
- [ ] No cambiar nada que el usuario ya vio sin preguntar (foto antes/después).
- [ ] Tres archivos: `_VER.mp4` (ligero), `_SUBIR.mp4` (≈35 MB) y el completo. Todo en español. Todo en GitHub.
- [ ] Comparación final lado a lado con el 82: ¿engancha igual? ¿hay tantas caras? ¿tanto detalle? Si no, no se enseña.
- (11-12, escena del cazador) «Muy parado, aburrido y robótico»: la cámara NO puede ir de punto a punto frenando en cada uno (smoothstep por tramo). Usar curva continua (Catmull-Rom), algo de cámara al hombro, y que los personajes ACTÚEN (gestos, reacciones, cambios de cara) en todo momento.
- (11-12) Humo de chimenea: el usuario lo quiere NEGRO (casi negro arriba, gris carbón al salir para que se lea sobre los abetos).
- (11-12) «Se corta el francotirador»: cuando la cámara se aleja de un personaje, que salga del plano limpio (por abajo y centrado en una grúa), nunca medio cortado por un lado ni con la cabeza cortada arriba.
- (11-12) Capucha del francotirador: NADA encima de la cabeza (quitado el montón de nieve).
- (11-12) Al llegar a un edificio: nada de sube-baja de cámara ni de planos pegados a un tejado o una esquina. Llegar en un solo arco a una vista 3/4 de frente a la altura de una persona y de ahí seguir hacia el siguiente objetivo. Fundidos a negro/gris cortos (≤0,3 s).
- (11-12) «La cámara parece que va a parones»: no interpolar con smoothstep por tramo (frena en cada punto) ni el zoom por tramos. Usar una sola curva recorrida por longitud de arco con perfil de velocidad suave, y COMPROBAR la velocidad por fotograma (que no baje a ~0 a mitad) antes de renderizar. Ejemplo: 84_helado/three/clip84d_def.js.
- (11-12) No bajar la cámara al suelo delante de una casa: mejor vista aérea 3/4 desde arriba.
- (11-12) Flechas que señalan a un personaje: la punta SIEMPRE con aire por encima de la cabeza, nunca tocándola («parece que le pincha la cabeza»).
- 84 v1 con voz (11-12): «muy mal, hay un montón de partes muy aburridas porque literalmente no pasa nada: está solo el personaje y el guion. Súper aburrido». → NUNCA un tramo con el personaje quieto y la voz narrando. En CADA frase tiene que PASAR algo que se vea (acción, gag, objeto, cambio de sitio o de tiempo) y que dibuje literalmente lo que dice la voz. Antes de renderizar, repasar tramo a tramo: «¿qué se MUEVE / qué PASA aquí aparte de la cámara?». Si la respuesta es «nada», no vale.
- 84 (11-12): «Tiene que ser entretenido. Que pase algo CONSTANTEMENTE en pantalla». Cada 1–2 s algo nuevo (gesto, objeto, gag, reacción, efecto), no solo en las frases clave.
- 84 (11-12): «El francotirador escondido parece que solo tiene cabeza y no cuerpo, rarísimo». Un personaje escondido/tumbado SIEMPRE con el cuerpo a la vista o con su forma marcada (bulto con la silueta del cuerpo, botas, fusil, sábana encima): nunca una cabeza suelta sobre la nieve.
- (84, 11-12) «¿Por qué pones un conejo? No lo pongas, queda raro»: los animales o gags de relleno tienen que tener que ver con la historia; si no, fuera.
- (84) La postura de tumbado del francotirador no le gustó: que parezca de verdad un tirador tumbado (cuerpo alargado detrás, codos apoyados, fusil apoyado), no un muñeco raro.
- (84) Un enemigo escondido tiene que estar LEJOS del protagonista (que se note la distancia); si está «muy cerca» no tiene sentido la historia.
- (84) Cuando la historia salta a otro sitio (la cabaña del cazador, un ejemplo), tiene que ser OTRO ESCENARIO de verdad, no el mismo con la cámara movida; ahí se puede usar un corte.
- (84) Si alguien dispara a alguien, se tiene que ver que le da (el impacto, cómico, sin sangre).
- (84) «Te dije que lo alejaras pero que se viera; lo estás complicando todo»: alejar = que se note la distancia, pero el personaje tiene que VERSE bien en el plano (teleobjetivo). Cambios simples, no rehacer medio decorado.
- (84) El francotirador «mira hacia el lado contrario» y «parece superpuesto»: un personaje que apunta a alguien tiene que mirar/apuntar HACIA él en el plano (desde la granja: de frente, fusil a cámara) y estar METIDO en el suelo (nieve delante, sombra), nunca como una pegatina encima.
- (84) «El personaje parece que no está dentro del escenario, muy superpuesto»: un dibujo 2D metido en el 3D necesita el TONO de la luz de la escena (nada de blanco puro), nieve/suelo delante SIN borde y del color del suelo, sombra suave y niebla si está lejos.

## 11-12-2026 (84 v6)
- **CARAS PROHIBIDAS: `k_decidido` y `k_abiertos` — no usarlas NUNCA** (el usuario: «estas caras no las uses nunca»).
- El francotirador tumbado «sigue pareciendo una pegatina» aun con tono/niebla/nieve dibujada: el personaje 2D va ENCIMA del fondo y nada lo tapa.
  Solución: objeto 3D de verdad (montón de nieve) que se pinta otra vez en una capa transparente justo encima de ese personaje (scene84 MONTON + `__FG` en comp84).
- **⛔ NUNCA cambiar el estilo de dibujo de los personajes** (11-12, v8: convertí al francotirador en un muñeco 3D con la cara del reparto → «¿por qué cojones has cambiado el estilo de dibujo? No, no y no»). Los personajes son SIEMPRE los dibujos 2D del reparto; solo el escenario es 3D. Si algo no encaja, se arregla sin tocar el estilo del personaje, y antes se pregunta.
- (11-12, 84) Se entregó con el suelo «transparente» (formas grises redondas gigantes que se ven a través del suelo, bajo las rocas). El comprobador dio 0 errores porque no busca esto → en las hojas, mirar SIEMPRE el suelo de cada plano: manchas, formas fantasma, agujeros o cosas que se transparentan.
- (11-12, 84 v10) «Del 28 al 44 está fatal: acciones quietas, no pasa nada, el vaho no se aprecia, sale por el pecho, el guion lo tapa». →
  · Un gag o acción en CADA frase (abrir los ojos con estallido de nieve, mirar a los lados, copo en la nariz y casi estornudo, prismáticos que pasan sin verle, guiño, nube enorme, tiritar, bocanadas, columna de chimenea).
  · El VAHO tiene que ser de DIBUJO con contorno de tinta (nube blanca con borde), grande, saliendo de la BOCA a la vista (la boca nunca detrás de la nieve) y alejándose de la cara. Vaho realista blanco sobre nieve blanca no se ve.
  · El personaje siempre ARRIBA del subtítulo (y = 1460): cara entre el 30 y el 60 % de la altura.
- (11-12, 84 v10b) «Todas las cosas raras de círculos y X y ticks, no quiero NADA de eso, nunca te dije que pusieras nada de eso». → PROHIBIDO cualquier icono o gráfico encima: círculos rojos, X, ✓, sellos (ERROR…), relojes, «zzz», marcadores. Solo cosas que estén DENTRO de la escena (personajes, nieve, vaho, objetos). La mira y los prismáticos se mantienen porque son lo que ve el personaje.
- (11-12, 84 v10b) «Del 8 al 16 es muy parado, tiene que tener retención». → En los planos de diálogo NUNCA dos personajes quietos: en cada frase una acción que se vea (botar de rabia, zarandear, coger y comerse la nieve, ponerse azul y temblar, brazos al cielo, negar con la cabeza) y la cámara acompaña cada palabra fuerte (acercar, golpe de zoom, abrir). Ni un segundo sin que pase algo.
- (12-12, 84 v11) «¿Qué es esa animación de cuando le disparan? Horrible, mira la del vídeo del titiritero». → EL DISPARO SE HACE COMO EN EL 82: fogonazo → la cámara gira y SIGUE A LA BALA por encima del campo (bala dorada con rayas de velocidad) → cara de pasmo del enemigo → estrella de impacto SIN LETRAS → cae y desaparece (de espaldas, tras sacos/nieve) → el fusil y el casco salen volando girando y caen → plano quieto y fundido a negro. NUNCA ¡PLAF!, estrellitas de mareo, flechas gigantes con bombillas ni carteles.
- (12-12, 84 v11) «Sigue teniendo poca retención, hay muchos errores». Errores que había y que hay que buscar SIEMPRE en las hojas: giros que pasan por planos vacíos o blancos, planos generales con los personajes diminutos, texto de la escena (pintadas) debajo del subtítulo o cortado, nubes de vaho separadas de la boca (parecen de pensamiento), máscaras de prismáticos o mira que se cierran en un punto negro, un fusil de pie cruzando la cara.
- (12-12, 84 v12) «Cuando come la nieve se queda una marca de nieve en la boca, quítalas». → La nieve en la boca (bocaNieve) solo en el instante del mordisco; nunca una marca que se queda.

## 84 v13 (12-12)
- **Caras que cambian de golpe = robótico.** Al cambiar de cara: transición (~0,3 s) con parpadeo en medio y gesto de cabeza (se encoge/estira). En el enemigo de frente lo hace PRONE con faceFrom/faceU; el montaje busca hacia atrás la cara anterior.
- **Fusil de frente = «un cuadradito».** Un fusil se dibuja SIEMPRE de perfil (culata de madera, cuerpo, mira, cañón largo), bien visible por encima de la nieve.
- **Vaho que tapa la cara de otro personaje** (niebla encima de la cara) o que sale del pecho: el vaho sale de la boca y hacia el lado libre.
- **No quitar elementos que le gustan (la MEGA FLECHA ¡AQUÍ ESTÁ!)** al aplicar «nada de círculos/X/ticks»: esa prohibición es de iconos pequeños, no de la flecha 3D.
- Mano tapando la boca = «palo cruzando la cara»: no usarla.
- **Referencia de expresiones = el vídeo del ERIZO CHECO que pasó el usuario** (uploads, VIDEO-2026-12-10; NO el ref_tanque ni el 80/83). Ahí la cara nunca cambia sola: va con un gesto de cabeza grande (inclina 10–15°, respingo arriba, rebote y se asienta), pasa por ojos cerrados/entornados, y entre cambios la cabeza sigue viva (balanceo; bota al reírse).
- **«Has hecho mucho rebote al cambiar de expresión»**: el gesto al cambiar de cara debe ser SUAVE (inclinación ~5°, respingo pequeño). Y **ningún personaje puede pasar varios segundos con la misma cara** (aunque el chiste sea que «no se mueve»: que cambie el gesto).
- **Vaho saliendo del pecho / prismáticos** en casi todos los planos: la boca de los personajes de pie está a y≈305 (no 690). Comprobar SIEMPRE con puntos de prueba dónde sale el vaho.
- **«El francotirador cambia de cara demasiado rápido»**: cada cara debe durar ≥0,4 s y el cambio ≈0,55 s. Las caras que duran menos se quitan.
- **Cuadrado negro parpadeando arriba a la izquierda**: lo provocaba el vaho (humo con filtro) cuando la boca quedaba fuera de pantalla. Ahora no se dibuja el vaho si la boca está fuera. Comprobar SIEMPRE las esquinas de todos los fotogramas antes de entregar.

## 12-12-2026 (ideas del 85)
- Tanda 12 (fuelle de pimienta, trompeta que tapa un túnel, bufanda-cuerda del preso): «Son muy malas y aburridas». → Una idea sin PELIGRO DE MUERTE no vale. Siempre un DUELO contra un enemigo que mata (francotirador, ametrallador), un objeto absurdo GRANDE y físico que ES la solución, y un golpe final visible contra el enemigo. Nada de trucos tranquilos de ruido, olor o paciencia.
- Tanda 13 (bañera de hierro, campanario, veinte pipas, paisaje pintado, muñecos de nieve): «Son muy malas». → Nada de gags de dibujos animados. Lo que gustó (80, 82, 84) son TRUCOS DE GUERRA con base real y una explicación física que se entiende de casa (tubo = manguera, bala = hilo tenso, vaho = aliento): lo absurdo parece una locura o un sabotaje, hay una frase misteriosa del protagonista y el «Verás:» da un «¡ahhh!» de verdad.
- Tanda 14 (las 250 balas, la tercera cerilla, el rayo y el trueno): «Son aburridas». → Contar no se ve. El protagonista tiene que hacer con un OBJETO algo que parece destruir o desperdiciar lo único que tienen (doblar el único fusil, pintar una cabeza, comerse la nieve), delante de un enemigo que mata. Vale cualquier guerra y situación (aérea, naval, trinchera, nieve, desierto, asedio…).
- Tanda 15 (mira tirada, barco cebra, cerdo por la muralla, ropa del capitán, pis en la ametralladora): «Muy bien, pero ya las vi a otros creadores». → El tipo de idea ACIERTA, pero los trucos reales famosos ya están hechos: INVENTAR trucos nuevos con esa misma forma (objeto que parece desperdiciar algo + enemigo que mata + «¡ahhh!» con algo de casa).
- Tanda 16 (harina, girasoles, palomas, hoguera, lago helado): «Lamentables… piensa bien». La harina «no tiene sentido y es muy rara»; los girasoles y las palomas, «raras y básicas, no se entienden»; la hoguera, «¿porque se ciegan? No mola». → Nada de trucos de observar la naturaleza (flores, pájaros) ni de cegar al enemigo. Lo que gusta: el protagonista FABRICA un artilugio raro paso a paso, con detalles misteriosos que se pagan al final («y se pone más raro», como el titiritero), y gana el duelo de forma mecánica y clara (el fusil doblado: «interesante»; el titiritero: «buena retención y buen gancho»; la nieve: «normalilla»).
- Tanda 17 (sartén de billar, cometa con granada, telefonista, arco del somier, río desviado): «No me gustan, poca originalidad». Vale cualquier situación de guerra: tanques, aviones, bombas…
- Tanda 18 (tanque trineo, agujero en el tanque, patata en el tubo, puente serrado, tanque de cartón): «Son raras y no molan». → Lo inventado tipo dibujos animados le parece RARO. Lo que gusta es CREÍBLE (80, 82, tanda 15): un truco que podría haber pasado de verdad, en un duelo con un tirador o un ametrallador.
- Tanda 19 (saludo al saco, rifle de elefantes, bomba en el calcetín): «Vaya mierda de ideas, no estás pensando, me das las primeras que se te ocurren». → Antes de proponer, sacar MUCHAS (≈20) y quedarse solo con las que cumplen las 6 piezas del 80/82 (ver `textos/ideas_2026-12-12_guerras_tanda20_video85.txt`): gancho que parece locura o traición, peligro de muerte demostrado, frase misteriosa, enemigo confiado al que pierde su propia ventaja, «Verás:» creíble con algo de casa, remate del que se burlaba.
- Tanda 20 (el zombi, la mina devuelta, cañones contra su trinchera): «Quiero ideas que sean REALES, como la del vídeo del obstáculo para tanques» (el ERIZO CHECO, `referencias/ref_guerra_x2_analisis.md`). → Las ideas tienen que ser OBJETOS O INVENTOS DE GUERRA REALES que parecen una tontería y funcionan (el erizo), con la fórmula: objeto ridículo → el enemigo se ríe → lo prueba y falla → comparación de casa → enemigo humillado.

## 13-12-2026 (bocetos del 85)
- Poses de brazos (pjT/acting.js): `d:[dx,dy]` relativo al hombro y **dx>0 = hacia FUERA en los dos brazos** (se espejan solos). Poner L con dx negativo y R con dx positivo NO abre los brazos: uno cruza el cuerpo y tapa la cara. Brazos arriba = L y R `[300,-470]` (preset brazosArribaGrito).
- Revisar en la hoja de contacto, plano a plano: brazo por la cara, personajes solapados, cosas cortadas por el borde, media pantalla vacía, y que el tanque/objeto clave salga ENTERO.

## 13-12-2026 (bocetos v7 del 85, el usuario)
- «Quiero que hagas personajes NUEVOS. No reutilices lo de siempre, más variedad.» → cada vídeo, reparto nuevo (cuerpos, gorros, uniformes, detalles) dentro del mismo estilo de dibujo.
- «Los escenarios mejores, lo has reutilizado.» → NO reciclar el decorado del vídeo anterior. Pensar en DÓNDE pasaría de verdad la historia y crear el escenario perfecto con todos los detalles.
- «Aparte de los personajes que ya hay, mete alguno de FONDO para que todo sea más realista» → extras haciendo cosas (cargar sacos, cocinar, vigilar, reparar…).
- (13-12) «No les pongas COLORETES nunca» → nada de mejillas/nariz rosas en ninguna cara.
- (13-12) «Mira el vídeo del pincho y el tanque (erizo checo, @segmentzero), mírales los pies y cópiales las BOTAS; pónselas a TODOS los personajes» → botas altas negras de caña (≈2,5× el ancho de la pierna, punta pequeña). En pjT: opción `boots:true` (pjt.js del 80); comp85 la pone por defecto a todos.

## 13-12-2026 (bocetos v8 del 85): altura, movimiento y ROPA
- «Hay personajes que los hiciste demasiado bajitos»: nadie bajito salvo que la historia lo pida. En el 85: sx 1,84, gd 1,74, co 1,76, cb 1,78, cn 1,80, ce 1,82, eb 1,78 (eb deja de ser tipo `bajito`); piernas largas (pierna ≥ 500–620). En la referencia del pincho todos miden parecido y las piernas se ven bien.
- **Moverse como en el vídeo del pincho** (analizado fotograma a fotograma, `referencias/ref_guerra_x2/mov.jpg`, hojas 02 y 05):
  - El cuerpo entero se inclina (lean ±6–12) y la cabeza se ladea (head [0,±20,±12]) al reír, gritar o asustarse; nunca rígidos.
  - El oficial en la escotilla asoma hasta la cintura, se agarra al borde con una mano y agita la otra; se ríe echando la cabeza atrás; casi se cae (se inclina fuera).
  - Los de alrededor MIRAN a quien habla o a lo que pasa (look hacia él), se ríen mirándose; uno señala y los demás miran; el grupo reacciona a la vez.
  - Se suben a los vehículos (un soldado de pie en la cubierta del tanque junto al oficial).
  - Andares con bote y piernas alternas; el protagonista pasa andando por delante de la cámara.
  - Cámara: acercamientos lentos, cámara baja, giro alrededor del tanque, temblor en impactos (dentro de los 2 cortes).
  - ⚠️ Fallo arreglado: en comp85 la pose pisaba `lean`/`head`; ahora se aplican después.
- **«En ese vídeo la ropa tiene mucho estilo: no es solo el cuerpo, se nota que tiene realismo dentro del mundo.»** La ropa tiene que parecer de verdad: gorra de plato con visera y chapa, cuello con solapas y distintivos, hombreras, bolsillos con tapa y botón, cinturón con hebilla y correaje cruzado, brazalete o parche, pliegues y sombreado (lado de sombra más oscuro), costuras, cantimplora/cartuchera colgando, botas con caña. Nada de ropa plana de un color.
- Cómo se hizo la ropa con estilo en el 85 (reutilizable): `proyectos/85_mina_bailarin/three/chars85_2d.js` → `_vol`, `_pliegues`, `_cos`, `_equipo`, `_hg`. La ropa (bodyIn) se pinta ENCIMA del sombreado del cuerpo de pjT, por eso hay que volver a ponerle volumen por encima (si no, queda plana).

## 13-12-2026 · 85 v1: «Es muy soso, añade más animaciones, que no se repitan todo el rato; mira los vídeos que te pasé: a cada rato pasa algo distinto»
- En la referencia (ref_guerra_x2, hojas 03–04) CADA 0,5–1 s pasa algo nuevo: chispas de la radial, ráfaga con chispas, el tanque acelera y da un tirón, sube encima del obstáculo y se inclina, cara roja de rabia, el grupo vitorea con los brazos arriba, alguien cruza delante de la cámara, humo, polvo.
- Regla: antes de animar, hacer una LISTA DE MOMENTOS por frase (2–4 sucesos distintos por frase: efecto + gesto + reacción del grupo + algo del decorado). Nada se repite igual dos veces (ni el mismo salto, ni el mismo gesto de risa).
- Efectos que hay que tener a mano: polvo al caer, vapor de rabia, gorras que salen volando, gente que se cae de la risa, hollín tras una explosión, piezas que salen rodando, humo de motor, destellos.

## 13-12-2026 · 85 v2 escenas: «Movimientos muchísimo más fluidos, más realistas, el coche de la báscula mejor, que los personajes estén realmente dentro del mundo e interactúen con todo, constantemente una acción o movimiento nuevo. Nada aburrido.»
- FLUIDEZ: nunca cambiar de pose de golpe. Toda la animación pasa por un suavizado temporal (media ponderada de los últimos ~0,25 s; piernas y saltos ~0,1 s) y las caras cambian con transición (faceFrom/faceU). Anticipación antes de cada salto/gesto y asentamiento después.
- DENTRO DEL MUNDO: los personajes tocan cosas (escotilla, alambre, objetos que sujetan y sueltan), levantan arena al andar, sus golpes mueven el decorado (tapa de la escotilla, tanque que se mece), los extras trabajan con efectos (paladas de arena).
- Objetos de primer plano (el coche de juguete) con detalle de juguete real, no cajas.

## 13-12-2026 · v4 del 85 («un poco aburrida»)
- No centrar el principio en la MISMA acción (saltar sobre la mina una y otra vez): cada frase, una acción distinta y otros personajes haciendo cosas (pintar un cartel, sentarse, reverencia…).
- Comprobar SIEMPRE que los vehículos no atraviesan a ningún personaje (ancho del tanque ±1,5 m a cada lado de su camino).
- Prefiere escenas con más escala: varios tanques en lugar de uno, explotando uno a uno, con los nuestros tranquilos (sentados, riéndose) en primer plano.

- (v5 del 85) Un personaje que «se tira al suelo» NO puede girar 80° como una tabla rígida: queda rarísimo. Debe caerse de culo con las piernas abiertas pataleando (pies fuera del cuerpo, ±430) y las manos en la barriga.
- Las barbas deben ser una barba entera dentro de la cabeza, con mechones; nada de una banda negra alrededor de la mandíbula que se sale al mirar a un lado.
- Los vuelos de cámara no pueden enseñar solo arena desenfocada: desenfoque con tope y algo reconocible siempre en el cuadro.
- (v6 del 85, el usuario muy enfadado: «la barba está bug, no lo ves o q», «q es ese movimiento de risa, no es nada realista, hazlo bien joder», «los camiones de fondo parecen juguetes, lo haces sin esforzarte nada»):
  - REVISAR SIEMPRE A RESOLUCIÓN COMPLETA (recortes de 1:1) las caras, barbas y accesorios antes de entregar; en miniatura no se ven los fallos.
  - Accesorios de la cara (barbas…) RECORTADOS con clipPath al círculo de la cabeza (590,775,r≈350); nada que se mueva con la mirada salvo boca y bigote.
  - Risa realista = de pie: se dobla con las manos en las rodillas, hombros que tiemblan rápido y poco, cabeza atrás al arrancar, palmada en el muslo, balanceo lento. NUNCA tirarse al suelo de culo ni girar como una tabla.
  - Ningún vehículo de cajas: todo vehículo visible se modela en Blender con detalle (como tanque85/camion85).
  - Plano final con muchas cosas: los personajes abajo y abiertos a los lados; lo importante (tanques) arriba sin nada delante. Nada de sombrillas/extras tapando.
  - Vuelos de cámara: la mirada sube con la cámara (no mirar al suelo a mitad de vuelo).
- (13-12-2026, vídeo 85) Las frases de diálogo (enfado, pregunta) deben sonar DISTINTAS a la narración: generarlas aparte con otra ref/tono y comprobar que la pregunta sube al final.

## 13-12-2026 · vídeo 86 «el dormilón»: correcciones de los bocetos v2→v4 (valen para TODOS los vídeos)
El usuario: «todo lo que digo que corrijas añádelo a GitHub para no cometer los mismos errores en los siguientes vídeos».

- [ ] **ESCENARIO LLENO** («pon más detalles», «los campos de guerra los veo muy vacíos», «los fondos están muy sosos»).
  - Trinchera con vida: baldas con latas, fiambreras colgadas, papeles clavados, máscaras de gas, mesa con naipes, pico y pala, barril, cajas de munición, cable del teléfono, escalas, casquillos, camilla y brasero.
  - Tierra de nadie con cráteres, varios cinturones de alambrada, caballos de frisa, piquetes torcidos, árboles rotos, restos (cañón, carro volcado, cascos, sacos).
  - Horizonte con cosas que se reconozcan: globos cautivos, biplanos, molino, iglesia en ruinas, pueblo, filas de chopos, almiares, setos, postes del telégrafo, columnas de humo.
  - Nada de lomas lisas vacías.
- [ ] **OBJETOS CLAVE MODELADOS DE VERDAD** («la plancha metálica es rarísima, está muy mal y rara»).
  - Un objeto protagonista (plancha, puerta, arma) no puede ser 4 cajas.
  - Forma real: agujero de verdad con canto, remaches, aro alrededor del agujero, impactos con chorretones.
  - Va embutido en su sitio: sacos pegados al canto, sin rendijas por las que se vea el cielo.
  - El camuflaje pintado son pocas manchas grandes y SUAVES (curvas). Las manchas en estrella o con picos quedan rarísimas.
  - Para pegatinas finas usar `prism()`, no `box()`: obj_base engorda las cajas pequeñas unos mm y salen asteriscos gigantes.
- [ ] **NADA QUE TAPE A LOS PERSONAJES NI AL OBJETO CLAVE.**
  - Un toldo o red por encima del puesto tapaba al enemigo desde su cámara y se veía negro por debajo. La red va echada sobre los sacos de los lados.
  - Los flecos colgando dejaban sombras raras encima de la chapa.
  - El periscopio le tapaba la cara al enemigo.
  - Antes de dar por buena una pieza nueva, mirar TODOS los planos donde sale.
- [ ] **ALAMBRADA REALISTA** («la alambrada mejórala»).
  - Nunca aros negros sueltos (torus): parecen hulahops.
  - Concertina = espiral CONTINUA de alambre fino, algo irregular, con púas.
  - Piquetes de hierro con el rabo en espiral arriba, 3 hilos de espino tensos con comba y púas cada 25 cm, una diagonal en cruz y vientos a estaquillas.
  - Color acero oxidado (gris), no negro, y sin tinta.
  - Funciones `pua()`, `espino()`, `concertina()` y `piquete()` en `86_dormilon/blender/trinchera86.py`: reutilizarlas.
- [ ] **ACCESORIOS BIEN HECHOS** («mejora todo lo de gorros, cascos, bigotes, barbas»).
  - Bigotes con mechones y dos tonos (morsa) o con puntas enceradas y brillos (káiser).
  - Barba de días = sombra azulada + puntitos recortados a la zona de la mandíbula.
  - Gorra alemana con cinta y vivo rojo y escarapelas pequeñas.
  - Casco con barboquejo por debajo de la barbilla y con el logo del canal (nada de otros logos inventados).
  - Ningún gorro tapa la boca.
  - Revisarlos en una galería de cabezas a tamaño grande antes de los bocetos.
- [ ] **DISPARO CON TIEMPO** («mejora mucho la animación de disparo»).
  - Nunca un fogonazo suelto en un solo plano. Tres tiempos: anticipación (tira de la cuerda tensa, el fusil tiembla), DISPARO (fogonazo con estrella, núcleo blanco, chispas, onda, humo que sale en la dirección del cañón, luz del fogonazo en la escena y retroceso del arma) y después humo y reacción.
  - Cámara del disparo detrás del arma, mirando hacia donde va la bala, con el fogonazo entero dentro del cuadro.
- [ ] **VISTAS POR PRISMÁTICOS O MIRA.**
  - La máscara se pinta aparte (lienzo propio con destination-out) para que la zona donde se solapan las dos lentes NO salga negra. El borde oscuro va solo por fuera.
  - Lo que se mira va CENTRADO y grande dentro de las lentes; nada de enseñar sacos o hierba en primer plano.
- [ ] **ENCUADRES** (quejas de 07, 08, 09, 12 y 15).
  - Cámaras nunca dentro de paredes ni de sacos.
  - Planos de detalle con el objeto entero y algo de contexto alrededor, sin un nubarrón ocupando medio cielo.
  - Personajes que no se tapen la cabeza ni salgan cortados (pasar `chk86.py` o equivalente antes del render).
- [ ] **COMPROBADOR TAMBIÉN EN BOCETOS** («usa el comprobador»).
  - Montar los bocetos en un mp4 (1,5 s por plano) y pasar `comprobador.py`. En bocetos solo se aceptan los avisos de sonido, imagen quieta, cortes y subtítulos.
  - Después mirar a mano el suelo y el cielo de cada plano.
- (13-12-2026, vídeo 85) «La barba arréglala y hazla una sola pieza con la cabeza, está mal puesta»: una barba debe ser UNA forma cuyo borde exterior sea el propio contorno de la cabeza (mismo círculo, tapando su trazo) + barbilla; nunca una pieza recortada dentro de la cabeza con su propio borde aparte.
- [ ] **(86 v6) SUELO Y DETALLES DEL FONDO QUE NO QUEDEN FEOS** («esos detalles del fondo son feísimos»).
  - Hojas caídas = hojitas planas con silueta de hoja y colores apagados, nunca cajitas de color fuerte (parecen piezas de Lego).
  - El color del terreno nunca con una sola onda grande de borde duro (parece camuflaje). Usar ruido en varias escalas, bordes difuminados y tonos parecidos (hierba seca y barro seco); el barro más oscuro solo en los cráteres.
  - Cascos tirados = cúpula + ala. Una media esfera aplastada con tinta se ve como un agujero negro o un neumático.
- [ ] **(86 v6) ACCESORIOS BIEN PUESTOS** («la barba está mal, el gorro y algunos accesorios están mal puestos»).
  - La barba se recorta SIEMPRE también al círculo de la cabeza (590,775,r 350), no solo a su zona: si no, se sale del contorno. Sombra difuminada y puntitos finos (con muchos puntos gordos parece lija).
  - Gorro que tapa los ojos: se ESTIRA la copa hacia abajo, no se baja entero (si no, asoma la cabeza por encima).
  - Barboquejo: un arco por DEBAJO de la barbilla, de lado a lado; nunca una línea que cruza la cara hasta la boca.
  - Bigote káiser a la altura de la boca y con puntas cortas; demasiado alto parece una sonrisa.
- [ ] **(86 v6) LOGO DEL CANAL SIEMPRE** («que no se te olvide poner la bandera o algo que esté el logo del canal»).
  - Bandera negra con la carpeta y el ojo, «ARCHIVO RARO» (`logoCanvas` en scene82/85/86), colocada donde se vea en los planos principales: se calcula con la dirección de las cámaras, no se deja en un rincón.
  - Logo en los cascos de los nuestros (`helmetLogo`). No quitarlo salvo en cascos con funda de tela.
- [ ] **(86 v7) QUIEN SE NOMBRA EN EL GUION SE VE EN ESE MOMENTO** (el usuario: «¿se ve en pantalla al principio?», «¿no habría que explicar que vigila desde un agujerito?»).
  - Si el gancho nombra al enemigo, se le ve ya en la frase 1, sin gastar corte: la cámara sigue la línea del arma hasta él (01a2 del 86: el cañón asoma por el agujerito y dispara).
  - Si el truco depende de CÓMO hace algo el enemigo (mira y dispara por un agujero), el guion lo dice con palabras y la imagen lo enseña (cañón saliendo por el agujero).
  - Con los personajes 2D (siempre de frente) una pose de apuntar vista de espaldas no se entiende: se enseña con el objeto en 3D, no con la pose.
  - Un solo personaje por nombre: no llamar «francotirador» a dos personajes distintos.
  - CAUSA TÉCNICA (para no repetirlo): pjT dibuja la cara y `faceTop` con `bigEyes` (por defecto en models80) → `translate(fdx,18)·scale(1.16)` alrededor de (595,900); el círculo de la cabeza NO lleva ese transform. Todo lo que deba casar con el contorno de la cabeza (barbas, cascos pegados, patillas) se dibuja dentro de un `<g>` con el transform inverso (ver `barbaPoblada` v10 en chars85_2d.js).

## 14-12-2026 · vídeo 85: «los gorros, cascos… están todos mal puestos», «la barba sigue mal», «el general al principio se mueve raro»
- Los gorros eran tapas planas más anchas que la cabeza, posadas encima (base recta a y≈520 con `translate(0,-40…-70)`); algunos tenían adornos que salían por fuera (brillos y rayas fuera de la silueta, que el contorno de pjT convertía en rayas negras flotando sobre la cabeza).
- REGLA: la copa del gorro es el casquete del círculo de la cabeza (590,775 r375 + 8–16 de holgura) y la base es una curva suave que abraza la frente. Los adornos van recortados dentro con clipPath (helpers `_cap`, `_hx`, `_clip` en chars85_2d.js). La base va como mucho a y≈560–590 en el centro, porque las cejas de k_contento/k_sorpresa llegan a y≈610–640 y no se tapan.
- Cómo comprobarlo antes de render: `t_heads.js` saca a todo el reparto en fila con caras distintas y mirada a un lado.
- Barba del sij: patillas que suben hasta el turbante (una sola pieza cabeza+turbante+barba), el hueco centrado, y nada fuera del círculo.
- Sargento: inclinarse ±14° con golpes secos de 8 rad/s parece un cajón que pivota. Inclinación máxima ±6°, movimientos suaves.

- (85 v12, 14-12-2026) «La barba sigue mal y se bugea»: dos causas.
  - El contorno de la barba se calculaba con la boca de CADA cara (contento y chulo tienen la boca a 73 px de distancia) y saltaba al cambiar de expresión. Regla: el contorno de un accesorio de cara (barba, bigote grande) es FIJO; solo el hueco de la boca sigue a la boca.
  - El morph de caras (faceFrom/faceU) mezclaba un ojo con la boca durante 3 fotogramas, dentro del hueco de la barba. Regla: a los personajes con barba, cambio de cara SIN morph; revisar SIEMPRE fotograma a fotograma los cambios de cara (en una hoja de muestras cada 10 fotogramas no se ve).
- (85 v12) «El sonido de cuando avanzan los tanques es como tuctuctuc, molesta un poco»: nada de pulsos regulares (onda cuadrada, trémolo rápido, clics cada 0,18 s) en sonidos largos de motor o cadenas. Motor = retumbo grave continuo que respira despacio; cadenas = traqueteo continuo bajo y apagado, con variación lenta al azar.

## 85 v14 (14-12-2026) — «la barba sigue mal, la barba y la boca tienen que ir juntas · algunos personajes traspasan el tanque»
- Barba con hueco para la boca: NUNCA dejar que se vea la boca de la cara a través del hueco (cada gesto la pone en otro sitio y queda descolocada). La barba tapa la boca de la cara y dibuja SU PROPIA boca dentro del hueco (piel opaca + boca según gesto, que se abre al hablar). Barba, hueco, boca y bigote en el mismo sitio fijo.
- Personajes junto a un tanque/vehículo: revisar a resolución completa que las ruedas/cadenas no les tapen las piernas (= están medio dentro) y que los que están encima no tengan los pies hundidos en la carrocería. Un personaje detrás del tanque del que solo asoma el casco parece una cabeza metida dentro: quitarlo o moverlo.

## 15-12-2026 · «Cada queja que te di y te dije que corrigieras, añádelas al comprobador para no volver a cometer esos errores»
- Hecho: el comprobador mide duración 61–71, escenas paradas, pantalla negra larga, huecos y final sin voz, escenario pobre, «tuctuctuc»,
  y con `--pistas` apariciones de golpe, saltos, atravesar paredes y personajes quietos. Lo que no se puede medir va en
  `revision_a_mano.txt` (26 puntos): sin marcarlo todo con --revision, el comprobador da ERROR. Cada queja NUEVA se añade también allí
  (o como prueba automática si se puede medir) en el momento en que el usuario la dice.

## 15-12-2026 · «No quiero que mis vídeos sean normales»: EFECTO ESPECIAL EN CADA VÍDEO y todo EXTRAVAGANTE
El usuario pasó 5 clips de @RicksClips3000 (análisis y catálogo en `archivoraro_archivo/referencias/ref_efectos_ricksclips/ANALISIS.md`):
«quiero que sean entretenidos, con muchos efectos especiales y muy buenos visualmente… distinto y extravagante».
- [ ] (A, guion) El guion marca el **MOMENTO ESPECIAL** (2–4 s, cuando el truco funciona o en el remate) con su lista de capas palabra a palabra: aviso → carga → golpe → consecuencia → remate. La voz no se para durante el efecto.
- [ ] (A, guion) Lista de **entradas extravagantes**: ningún objeto clave aparece ya puesto. Ejemplo del usuario: en vez de un árbol que ya está, se tira una semilla y el árbol crece al instante. Otros: cae del cielo y rebota, sale del suelo, se monta solo, sale de una nube de polvo.
- [ ] (B, bocetos) 3 fotos del momento especial (aviso, pico, consecuencia).
- [ ] (C) **Clip del efecto especial enviado al usuario** en cuanto esté hecho (en movimiento, con subtítulos y sonido), y su opinión antes del vídeo entero.
- [ ] (C) El efecto tiene física creíble (gravedad, rebotes, polvo que se asienta, la luz del efecto ilumina la escena), una reacción física (alguien sale volando, pierde el casco, se cae) y el gran movimiento de cámara SIN CORTE (alejarse para revelar la escala o bajar de golpe a un detalle).
- [ ] (C) Efectos pequeños en todo el vídeo (polvo, chispas, objetos volando, luces que cambian), siempre DENTRO de la escena.
- Siguen prohibidos: iconos, círculos-marcador, X, ticks, sellos, «¡PLAF!», estrellitas de mareo (84) y cambiar el dibujo de los personajes (84 v8). Ondas, aros de chispa, ojos que brillan o auras: solo como efecto de la escena o capa de luz, y antes se enseñan en una foto.

## 15-12-2026 (ideas de inventos reales)
- «No me estás dando inventos, me das curiosidades o trucos.» → Cuando pida INVENTOS: objetos diseñados y fabricados de verdad
  que parecían absurdos y funcionaron (pilum, balas encadenadas, preservativo en el cañón, torpedo con jinetes). No trucos de
  soldado ni anécdotas.
- Guardó: pilum, preservativo en el cañón, balas encadenadas, torpedo con jinetes (maiale). Rechazó por «muy básicas o no es lo que
  busco»: PIAT, paraván, Liberator, Sten, submarino Hunley, capucha antigás; la lancha explosiva «muy obvia»; la hwacha
  «ya la vi en otro canal».
- No le importan la época ni el tipo de protagonista (general, marinero, soldado): el problema era el tipo de idea.

## 15-12-2026 (vídeo 87, cabina y manos)
- «Sigue estando bug y feo de la cúpula esa, los dos pilotos»: personajes que se salen de la cúpula, arcos gruesos del marco cruzando
  las caras, cristal con brillo que lo empaña todo, y pilotos «saliendo de una chapa» porque el fuselaje estaba cerrado por encima.
  Cabina bien = hueco abierto con interior visible, pilotos SENTADOS (sprite cortado por el culo, en el asiento), cúpula burbuja sin
  barrotes delante de las caras, cristal casi invisible (solo borde claro). Ver blender/b87_cupula.py del 87.
- Volvió a recordar: **manos sin dedos**. La regla ya estaba arriba y se saltó con `hand:'open'` en el copiloto. sprites87.js ahora
  cambia cualquier 'open' por 'fist' automáticamente.
- Bigote: tiene que ser parte de la cara (sin contorno negro gordo de pegatina, recortado a la cabeza, con la misma luz) y NUNCA
  pisar los ojos; se ancla justo encima de la boca de cada cara.

## 15-12-2026 · ⛔ PERSONAJES DENTRO DEL MUNDO, NUNCA PEGATINAS (el usuario)
«Un error que no se ve mucho que cometías antes de empezar con Blender y que no quiero que siga: los personajes tienen que estar
dentro del escenario, dentro del mundo, y que no parezcan pegatinas; que interactúen con el escenario y con todo el mundo.»
Cómo cumplirlo en Blender (comprobar en CADA plano antes de enseñarlo):
- Luz de la escena sobre el personaje: el material del plano NO puede ir con mucha emisión propia (b87_personajes.py llevaba .55 → aspecto
  pegatina); que lo ilumine el sol/farol del sitio y se tiña de su color (naranja en interior cálido, azul en tormenta).
- Sombra propia proyectada en el suelo/asiento/cubierta + sombra de contacto oscura en los pies o donde se apoya.
- Tapado por lo que tiene delante (barandillas, mesas, cúpula, salpicaduras, humo); nunca siempre encima de todo.
- Apoyado de verdad: pies en el suelo, culo en el asiento, manos en la barandilla/palanca/taza; escala correcta respecto al atrezo.
- Interacción: lo que pasa en el mundo le afecta (salpicadura que lo moja, viento que mueve la ropa/bufanda, sacudida del avión que
  lo mueve, polvo, destello que lo ilumina) y él afecta al mundo (coge y mueve objetos, se refleja en el agua, deja huella/polvo).
- Mismo acabado que el fondo: mismo desenfoque/motion blur, misma neblina de distancia y mismo etalonaje.

## 16-12-2026 · ⛔ PROTAGONISMO DE LOS PERSONAJES (el usuario: «quiero protagonismo de los personajes, que la mayoría del tiempo aparezcan en pantalla. La mayoría del tiempo»)
- Los personajes salen en pantalla la MAYOR PARTE del vídeo (objetivo ≥ 70 % del tiempo). Los planos de efecto, objeto o escenario
  solos son cortos (1–2 s) y, siempre que se pueda, llevan a un personaje en el encuadre (en primer plano reaccionando, asomado, de
  fondo) — como Rick's Clips, donde casi cada plano tiene una cara grande.
- En la revisión antes de renderizar, contar cuántos segundos hay sin personajes y recortarlos.

## 16-12-2026 · NO PREGUNTAR CADA PASO (el usuario: «no me preguntes, tú hazlo lo mejor que puedas»)
- No pedir «¿vale o lo cambio?» tras cada boceto: enseñarlo y seguir con lo siguiente. Preguntar solo si algo choca con una regla (p. ej. cambiar planos ya vistos).

- **17-12-2026 (vídeo 87):** «el bigote está descuadrado y la taza no parece una taza; todo eso date cuenta tú». El bigote iba centrado en la boca (en caras con la boca de lado se iba con ella) y tapaba la boca; la taza era un cuadradito que giraba con el brazo. **Regla:** antes de enseñar nada, mirar de cerca (recorte grande) cada detalle de la cara y cada objeto de mano en TODAS las caras y poses; los bigotes van al eje de la cara (medio de los ojos) y apoyados encima del labio; los objetos de mano se dibujan grandes, reconocibles de lado (asa, plato, vapor) y derechos, sin girar con el brazo.

- **17-12-2026 (vídeo 87):** «estás cortando a los personajes la cabeza». Las fotos de prueba iban recortadas por arriba y el lienzo viejo de sprites87.js (1400×2300) cortaba la gorra del capitán. **Regla:** las fotos que se le pasan al usuario enseñan SIEMPRE la cabeza y el gorro enteros (nunca recortar por encima del gorro), los lienzos de los personajes llevan 300 px de aire arriba (1400×2600, viewBox -105 -300) y en cada plano la cámara deja aire por encima de la cabeza.

- **17-12-2026 (vídeo 87, me di cuenta yo):** la palanca del piloto era un palito fino encima del puño y parecía un DEDO levantado. **Regla:** ningún objeto fino que salga del puño hacia arriba (se lee como dedo); las palancas van con varilla gorda que baja y bola de color arriba.

- 18-12-2026 · 87, lago del «Verás»: «muy poco animadas, bastante malas, nada realistas… los árboles sin detalles, el fondo gris… el rebote tiene que ser realista, sin un círculo amarillo ni ninguna indicación, 4 rebotes… lo que falla son los colores: muy secos, no parece animado». → Escenarios con MUCHO detalle como RicksClips (terreno con relieve, montañas con nieve, cielo azul con nubes, cientos de árboles de pisos, rocas con musgo) y COLORES SATURADOS de dibujo: el AgX apaga lo que está muy iluminado; en exteriores luminosos usar Standard + «Medium High Contrast» (exposición -0,4) y materiales saturados con poco brillo especular. Nada de indicaciones dibujadas (flechas, círculos) en acciones que deben verse reales.
- 18-12-2026 · 87: «¿qué es esa jaula con misiles?» (la red antitorpedos parecía una jaula) y «la mesa, el asiento y la sombrilla parecen formas geométricas puestas al azar». → Todo objeto del guion tiene que LEERSE a la primera (una red parece una red: malla, flotadores, cabos) y el atrezo se construye con sus piezas reales (patas, mantel, lona, varillas), nunca con cilindros y conos sueltos.

## 17-12-2026 (tanda de inventos en trinchera o campo de guerra)
- De 5 ideas (carro-fortaleza husita, papelera voladora del tanque, chaleco de algodón, cañón de cuero, proyector Livens) dijo:
  «la única buena es la 5». Rechazó las otras cuatro. Lo que gustó de la 5: objeto simple y absurdo (tubos clavados como un huerto),
  se entiende en una línea y final enorme con muchos disparos a la vez.
- De las 10 siguientes guardó el órgano de 25 fusiles (Requa) y la bala con balas dentro (shrapnel).
- Ya vistas por el usuario (no repetir): el potro de gimnasia (Stalag Luft III). Ya propuestas en otras tandas: túnel con escucha, la cuchara.

## 17-12-2026 · 88 (guion del arpista): «Lo de la piedra, ¿para qué es?» → «Quítala y haz el guion bien»
- Un detalle misterioso sembrado en el guion solo vale si se entiende al cobrarse. La piedra blanca a cien pasos servía de marca para disparar, pero el guion nunca lo decía.
  → Regla (A, guion): cada detalle sembrado se paga con una frase clara y dibujable; si el espectador no entiende para qué sirve, se quita. Mejor una señal que se oye y se ve («hasta verles el blanco de los ojos»).

## 17-12-2026 · bocetos v2 del 88 (el arpista)
- Enemigos distintos también por el pelo de la cara: si dos llevan bigote, uno pasa a llevar barba.
- Revisar los primeros planos de objetos de Blender por fallos de render (cañones «buggeados» con manchas grises: z-fighting, caras solapadas, normales).
- Objeto de comparación del «Verás» (el peine) REALISTA, y la acción de la comparación hecha de verdad: un dedo bien hecho pasando diente a diente.
- Caídas de enemigos variadas (hacia atrás, de rodillas, girando, de bruces, en distintos tiempos): nunca todas iguales ni a la vez.
- La animación de disparo nunca básica: fogonazo con forma, humo, chispas, casquillos, retroceso y onda.
- «Pulir lo normalito»: antes de enseñar, buscar en cada plano lo que se ve soso y añadir detalle.
- (88, 17-12) «El dedo y el peine está fatal»: objetos de primer plano hechos con primitivas 3D (cápsulas, palos) quedan de maniquí. Para un primer plano de un objeto de casa + mano, dibujarlo bien (vector con tinta, como los personajes) o modelarlo de verdad; nunca enseñar primitivas.
- (88, 17-12) Revisar SIEMPRE, plano a plano y a tamaño real, que ningún personaje flote (pies en el suelo, en la caja o en el escalón; sombra de contacto) y que INTERACTÚEN con el escenario (se apoyan, agarran, empujan, saltan la alambrada, levantan polvo).
- (88, 17-12) «Da yuyu ese dedo, da miedo»: partes del cuerpo sueltas y realistas (dedo largo, pálido, con arrugas y uña detallada) asustan. Manos de primer plano = estilo dibujo animado: regordetas, cortas, redondas, unidas a la manga y con el dueño visible.
- (88, 17-12) Texturas de manchas (carey) en objetos dibujados parecen «desgastado»: color liso + degradado suave + brillos limpios.
- 17-12-2026 (88): «ponles fusiles o armas a los enemigos cuando van». Los atacantes SIEMPRE con arma visible (fusil a `ps` ≥ 1.2; a `ps .55` no se ve).
- 17-12-2026 (88 v1 rechazada, «todo está muy mal»): piernas que alternan dos posturas = tambaleo (carrera con ciclo continuo y avance real) · caídas NO sincronizadas con los disparos (cada uno cae cuando le llega SU bala, en el mismo plano) · personaje que cambia de sitio entre planos seguidos = teletransporte · acciones con PNG en el aire no se entienden (objetos 3D que hacen la acción en la mano) · planos quietos (algo nuevo cada ≤2 s) · cámara con tirones entre planos (camino continuo y suave) · risa = temblequeo (risa con cuerpo) · si la voz dice «gira la manivela», la manivela GIRA y las manos la siguen.
- (88 v2, 18–21-12) Enemigos que «aparecen de repente como si se teletransportaran» (≈48 s): nadie puede nacer dentro del plano. Los atacantes tienen que estar ya en el campo (agachados/quietos) o entrar por detrás de la loma/fuera de cuadro, y arrancar a correr desde ahí.
- (88 v2) «Algunos enemigos caen después de disparar, descoordinados»: la caída tiene que empezar con un golpe seco EN EL MISMO FOTOGRAMA en que llega la bala (cabeza atrás, kepis volando, chispa) y el enemigo tiene que estar justo en el punto de impacto en ese instante. No ralentizar las balas para que se vean las trazadoras (bajé FLY de 80 a 45 y se descuadró); el golpe del audio también en ese instante, no +0,25 s.
- (88 v2) Descripciones para subir: «Así no hacemos nunca las descripciones» / «Haz las descripciones bien». Seguir AL PIE DE LA LETRA references/publishing.md (título sin hashtags, TikTok de una línea + 5–8 hashtags, etiquetas en una línea con comas, comentario fijado, bloques de código separados, guardar en entregas/titulos_y_descripciones.txt) y COPIAR el formato de las descripciones de un vídeo ya subido; si no hay ejemplo en el repo, pedírselo al usuario ANTES de escribirlas, no inventar un formato.
- (88 v2) Al usuario le queda poco uso semanal: ser breve, pocas llamadas, dar primero las descripciones/el plan («por si acaso») y no lanzar revisiones largas sin preguntar. Si pregunta «¿está terminado?», responder sí/no a la primera y qué falta.


## 21-12-2026 · ⛔ QUÉ ES UN «INVENTO» (el usuario, tras 6 tandas rechazadas seguidas)
- Pidió: «inventos ilógicos creados en medio de una guerra, que parezcan absurdos pero sean exitosos, con la trinchera o el campo de guerra como escenario». Referencia exacta: el titiritero (cabeza de cartón + varilla), el fusil doblado, el arpa (fusiles apilados), el erizo metálico (barras de metal unidas).
- DEFINICIÓN: un INVENTO es un OBJETO FABRICADO por un soldado, con piezas y nombre propio («el arpa», «el erizo», «el fusil columpio»), que se ve construido y que se entiende en UNA línea. NO vale: un objeto que ya existe usándolo de otra forma (bate de críquet: «¿te parece un invento?»), un obstáculo sin diseño (un tronco enterrado: «un tronco no es un invento»), trucos o tácticas (harina en el suelo, un cigarrillo de temporizador, un callejón falso), obras de ingeniería ni anécdotas históricas.
- NO hace falta que sea real ni verificado: «Invéntatelos... el del titiritero no lo ha hecho nadie... que puedan parecer reales». Lo que sí debe ser: verosímil («la cometa es irreal, que pasará» → rechazada). No perder tiempo verificando fuentes: pensar en ideas buenas, con buen gancho y muy visuales. Marcar en la ficha «inventado, verosímil».
- Cada idea en el formato de siempre (Peligro / Gancho / Burla con mote / Se pone más raro / Frase misteriosa / Enemigo confiado / Verás con comparación de casa / Remate + momento especial) y 1 soldado + 1 objeto + 1 enemigo que mata. Si pide 3, dar 3; no listas de 20 sin desarrollar si no las pide.
- De las 10 ideas de objetos (tostadora, báscula-tronco, fusil columpio, ballesta de somier, tirachinas, acordeón-reja, culebra, podador, barril, ventilador) GUARDÓ SOLO el fusil columpio (`textos/ideas_2026-12-21_guerras_inventos_GUARDADAS.txt`). Rechazó el resto por «no son inventos».
- Rechazadas antes en la misma sesión (no repetir): la cometa con granadas (irreal), el cartero (grenade por la rendija con palo), el gotero (fusil que dispara solo por agua: «ya la vi en otros canales»), el alambre de tobillo de Fort Sanders («no me gusta»), el piquete sacacorchos («basura»), las lentejas (tambor), el bateador/la cuchara, el campanero, la luz encendida, el bolo: no las eligió.

## 21-12-2026 · ⛔ INVENTO = ALGO QUE NO EXISTÍA, HECHO CON EQUIPO MILITAR (el usuario: «un piano existe ya, eso no es un invento»)
- Rechazó «el piano acorazado» (y antes bate, tronco, canalón, carrito, tubo de estufa): son OBJETOS CIVILES O YA EXISTENTES usados de otra forma. Un invento es una cosa NUEVA, con nombre propio, fabricada uniendo/modificando EQUIPO MILITAR (fusiles, granadas, balas, bayonetas, cascos, alambre, sacos, bengalas, cañones, obuses): fusil doblado, arpa de fusiles, erizo de barras, cabeza de cartón con varilla, fusil columpio, balas encadenadas, bala con balas dentro.
- Antes de proponer, pasar el filtro: «¿esta cosa ya existe en una tienda o en una casa?» → si sí, descartada. «¿Se ha fabricado juntando o modificando armas/munición/equipo?» → si sí, vale.
- 21-12-2026: de 5 (rosario de granadas, cardo, escopetón, sol de trinchera, parapeto pincho) GUARDÓ el cardo. Del resto: «son malas y no son impactantes ni ilógicas». Lo que tienen en común las dos guardadas (fusil columpio, cardo): UN arma de siempre + UNA cosa absurda añadida que nadie entiende al verla (muelles de somier, anzuelos) y que resuelve justo lo que hace el enemigo.
- 21-12-2026: «Inventos reales y realistas pero que parezcan ilógicos» (ej.: 25 cañones en una tabla = Requa; erizo checo). De 5 reales (ballesta Sauterelle, lanzallamas gigante Livens, bomba pegajosa nº 74, tanque alfombra Bobbin, tanques de goma Ghost Army) GUARDÓ la bomba pegajosa y pidió «más absurdas». Las inventadas con granadas (granadas de madera, barquito, paracaídas, curling) y las trampas lógicas (árbol de Navidad, bola de espino, cráter...) no gustaron («vaya mierdones»).
- 21-12-2026 (87): «Todo eso lo hizo blender y no me gustó nada nada. Lo harás como siempre. Le dio poco protagonismo a los personajes. Estaba todo fatal.» → vídeos con three.js + muñecos 2D, no Blender; personajes en pantalla y grandes casi todo el tiempo (planos sin nadie, 1–2 s como mucho).
- 22-12-2026 (87 v3, three.js con contorno y colores planos): «No me gusta nada nada. Los colores son muy saturados. Muy malas animaciones. Malísimos diseños. Todo fatal.» → versión RECHAZADA entera. No inventar un estilo nuevo: partir del aspecto de los vídeos aprobados y enseñar UN plano de prueba antes de hacer el vídeo entero.
- 22-12-2026 (85 v16): «la primera escena es muy mala. No me gusta». Diagnóstico: la mina se veía pequeña y tapada por el subtítulo y el polvo, él saltaba quieto de frente y nadie se asustaba, así que no se entendía el peligro. Reglas para la primera escena: el OBJETO de la historia enorme y a la vista desde el fotograma 0 (cámara a ras de suelo, encima del subtítulo), alguien que reaccione con miedo (compañeros gritando y huyendo), el polvo no tapa nada y la cámara se mete hasta el objeto cuando la voz lo nombra.

- **85 v17 (22-12-2026): «¿no es como que la respuesta de que pesa demasiado poco se da muy al principio del vídeo?»** → El protagonista decía «Yo no peso lo suficiente» en el segundo 10 y mataba el misterio. REGLA DE GUION: la explicación de por qué pasa lo raro NO se dice ni se insinúa hasta el 55–65 % del vídeo; al principio, el protagonista solo puede soltar una frase que aumente la duda («a mí no me hace nada»). Antes de dar un guion: buscar la palabra clave de la respuesta (peso, truco, causa) y comprobar que no sale antes.
- 22-12-2026, ideas: «Son malas. Más rebuscadas» (tanda 27: Vespa con cañón, escalera de bomberos, barcos con ruedas, tanque con alas…). Un vehículo raro no basta: se ve la gracia al momento y no hay misterio. Buscar que el soldado parezca SABOTEARSE A SÍ MISMO y que no se entienda por qué hasta el «Verás».
- 22-12-2026, ideas: «No son inventos» (tanda 28: disparar a la propia hélice, tanque con el cañón al revés, bala al revés…). Usar de forma rara un arma que ya existe NO es un invento. En el vídeo tiene que FABRICARSE un aparato nuevo juntando dos cosas, con nombre propio; y además conservar el misterio (parece una estupidez).
- 22-12-2026, qué es un INVENTO para el usuario: «lo de la bomba que gira» (87). Un inventor le mete a un arma un truco físico absurdo (girar hacia atrás) que resuelve un objetivo imposible. También le valen los aparatos de juntar dos cosas (guardó el fusil traidor, el guante pistola y la pistola en el casco).
- 22-12-2026, ideas: «no tiene que ser cosas físicas ni nada. Yo quiero de todo tipo, como el titiritero, el arpista, el fusil doblado, el que ató su dedo a un fusil, el de la bomba». No encerrarse en UNA receta por tanda (vehículos, sabotaje, aparatos, física): mezclar engaños, disfraces, obras, objetos y máquinas. Lo común: una cosa rarísima que nadie entiende y que es justo lo que gana.
- 22-12-2026, ideas: «No me gustan nada» (tanda 31: diana en el pecho, puente hundido, fotógrafo, samurái con globo, tanque con ancla, botas separadas, pata de palo, abrojo). PATRÓN de TODO lo que ha guardado (12): un soldado le hace UNA cosa rara a SU arma o munición (globito, pinchos, cadena, colgarla, coserla a un guante). No obras, disfraces, fotos ni señuelos. Dar 3 bien elegidas mejor que 8–10.
- 22-12-2026, ideas: «Son muy malas ideas, no tienen sentido. O sea, sí lo tienen, pero no es lo que busco» (tanda 33: arco con los pies, fusil flauta, flecha con zapatos). Tras varias tandas seguidas fallando: NO soltar otra lista; preguntar primero qué busca.
- 22-12-2026, qué busca en las IDEAS (respuesta directa): parecidas al TITIRITERO o al DORMILÓN. Las malas fallan porque «ni el gancho engancha ni son entretenidas, que den dopamina al verlas y quieras ver el vídeo completo, saber el porqué o qué pasa después». Presentar la idea como HISTORIA en miniatura (gancho, frase que deja una espera, escalada, deducción, espera tensa, remate), no como ficha de un arma.
- 22-12-2026, ideas: «Pero eso no son inventos. ¿Qué tiene que ver un chiste?» (tanda 34: chistes, botas con estrella, cascos). REGLA JUNTA Y DEFINITIVA: tiene que FABRICARSE un invento con equipo militar Y contarse con la intriga del titiritero/dormilón. Si falta una de las dos, no vale.
- 22-12-2026, ideas: «Nah. Es que no» (tanda 35: la araña, la sexta bala, la mina con correa). Rechazadas, no repetir. Pidió ver las guardadas.
- 22-12-2026 (89 v1): «Haz el guion bien». Mismo fallo que la piedra blanca del 88: metí un objeto de más (un palo con una muesca) que despistaba. REGLA (A, guion): UN solo objeto raro; el enemigo tiene que dar miedo con una consecuencia clara («si fallas, contestan los cinco»); espera tensa antes del golpe.
- 22-12-2026 (89, al empezar los bocetos): «No copies personajes, crea nuevos también». REGLA: cada vídeo lleva reparto NUEVO dibujado desde cero (gorro, ropa, pelo, bigote/barba, accesorios y silueta), nunca cambiar solo el color de uno de otro vídeo.
- 22-12-2026 (89, bocetos v1 aprobados): «Si . Pero mejora las animaciones en general y la de la escopeta solbretodo». → Animar con anticipación, golpe, rebote y asentamiento; la escopeta tiene que deformarse golpe a golpe (no cambiar de forma de repente), saltar en el yunque, y al disparar retroceder, echar humo y sacudir a quien la lleva.
- 22-12-2026 (89, clips de prueba v1): «El martillo está raro. La animación de cuando vean los enemigos es rara y algo descoordinada». → (A, animación) Herramienta pesada: a dos manos, arco por encima de la cabeza, el cuerpo tira de ella y el golpe lleva peso; nunca una maza flotando a un lado con un brazo de alambre. (B, animación) Una revelación va POR ORDEN: cámara quieta → cae lo que tapa → aparece quien ya estaba ahí → reacciona → siguiente cosa. No mover a la vez cámara, decorado y personajes. Plan en `proyectos/89_pato/ARREGLOS_v2.md`.
- 22-12-2026 (89): «No me gusta el mote» (el pato). REGLA (A, guion): el mote sale de lo que el soldado HACE (aplasta a martillazos → «herrero»), no de un animal ni de un chiste que hay que explicar. Decirle el mote al usuario al enseñar el guion.
- 22-12-2026 (87, descripciones): «Nunca emojis». REGLA: ningún emoji en título, descripción, etiquetas, TikTok ni comentario fijado, aunque los ejemplos viejos (86 y anteriores) los lleven.
- 23-12-2026 (90): «Cuando sale el tanque el fondo es entero blanco y es raro» y «¿por qué iba a estar el fondo blanco?». Detrás del campamento no había nada construido. REGLAS: (A, escenario) TODOS los lados a los que mira la cámara llevan paisaje (colinas, árboles, casas, nubes), nunca un color plano; (A, guion) si el truco depende del fondo, el fondo se tiene que VER y tener una razón (aquí: un banco de nubes blancas detrás del cañón).
- 23-12-2026, ideas: «Son bastante malas y nada rebuscadas» (tanda 39, diez de golpe: fusil atragantado, fusil arañado, soldado del globo, espada sin filo…). Fallo: una cosa rara con UNA sola explicación, que se adivina. REGLA (A, ideas): REBUSCADA = varias pistas que no encajan entre sí (3 o 4), lo que parece un fallo o una locura era el plan, y todas encajan de golpe al final. Dar 2 o 3 bien contadas, nunca 10.
- 23-12-2026 (90, segundo 11): «La escena que se presenta visualmente al enemigo el fondo está súper soso y es como que él levita». El suelo subía en rampa bajo el tanque y las orugas quedaban en el aire; detrás solo había campo vacío. REGLAS: (A, escenario) la PRESENTACIÓN DEL ENEMIGO es una escena de lujo: el fondo cuenta lo peligroso que es (aquí, sus presas ardiendo en la ladera); (A, animación) comprobar a tamaño real que vehículos y personajes APOYAN: suelo llano debajo, tierra o hierba en el contacto, y el tripulante METIDO en la escotilla (con brocal), no posado en el techo.
- 23-12-2026, ideas: «Son malísimas» (las 10 primeras de la tanda 41: mensaje en el árbol, misma canción, reloj devuelto, espejo, caca de camello, barco de dos mitades, espada recortada, gatillos, letras en balas, fusiles enterrados). Rechazadas, no repetir. PISTA: lo último que GUARDÓ (cañón a medio pintar, bala de plastilina, tanque con motores de avión) son INVENTOS REALES, un objeto raro que se ve en pantalla y funciona por un truco físico; lo rechazado son engaños, trampas y psicología (el enemigo pica). NO soltar otra lista: preguntar antes.
- 23-12-2026, qué busca en las IDEAS (respuesta directa): «El gancho no engancha», «No son espectaculares», «Quiero inventos pero que no siempre sea un truco físico». REGLA (A, ideas): (1) el INVENTO, grande y rarísimo, se ve funcionando en el fotograma 0; (2) peligro de muerte en la primera frase; (3) una imagen enorme (barco por los aires, mar ardiendo, sesenta cohetes); (4) variar: máquina bestia, fracaso glorioso, truco físico… no siempre lo mismo. Presentarlas empezando por la imagen.
- 23-12-2026, ideas: «Eso no es algo ilógico que parezca una tontería y alguien se ría de él» (tanda 42: mano gigante, mar en llamas, órgano del tanque, rueda loca). REGLA COMPLETA (A, ideas), las 4 A LA VEZ: (1) invento que PARECE UNA ESTUPIDEZ (que sea potente no basta); (2) alguien se ríe en su cara con una burla visual; (3) gancho con peligro; (4) final enorme que le da la razón.
- 23-12-2026, ideas: el misil con palomas YA ESTÁ PUBLICADO; quiere «esa idea» (algo ridiculísimo convertido en arma seria) pero «que no tengan animales que ver».
- 23-12-2026, ideas: «Ya no se me ocurre qué decirte para que me des ideas que me llamen la atención y no tan aburridas». REGLA (A, ideas), sacada de los dos vídeos con más de 1 M (80 y 82): POCOS HOMBRES ENCERRADOS, un enemigo ESPERÁNDOLOS a unos metros, y uno hace algo que PARECE EMPEORARLO TODO. Nada de inventores, generales ni flotas. Al proponer, enseñar SOLO la escena, corta y SIN contar el truco.
- 23-12-2026, ideas (visitas reales: 86 = 3,4 M, 82 = 3,1 M, 80 = 2,1 M, 88 = 600 mil, 84 = 40 mil). REGLA (A, ideas y guion): el FRANCOTIRADOR (o tirador que los caza) va en la PRIMERA frase, y el protagonista le hace una tontería a SU ÚNICO FUSIL o a un objeto hecho a mano.
- 23-12 (vídeo 91, clip anime v1): «No me gusta. Cuando mueve la cabeza está muy bug». Causa: la cámara daba la vuelta al personaje y la cabeza 2D se hacía mezclando media cara y media nuca, con la oreja resbalando. REGLA: un personaje 2D se ve ENTERO de frente (±25°) o ENTERO de espaldas, nunca a medias; el cambio va tapado por un golpe de zoom/destello; al ladear la cabeza se dobla desde el cuello y el cuerpo acompaña; los giros rápidos se hacen con barrido de peonza (`ch.giro`), no alternando cara y nuca.
- 23-12 (vídeo 91, clip anime v2): «No se aprecia cómo tira de la cuerda. El enemigo está bug: dispara pero no tiene el fusil en las manos. Y cuando gira lo de la peluquería tampoco me gusta». REGLAS: (1) la acción clave se ve en grande y por pasos (se enrolla la cuerda → se tensa → tira con todo el cuerpo → primer plano del gatillo → clic); cuerda gorda y trenzada (`soga`), nunca un hilito; (2) todo el que dispara lleva el fusil AGARRADO con las dos manos y la culata al hombro (`arma` en el personaje, prop dibujado en la mano) y el fogonazo sale de la boca del cañón; (3) nada de cosas dando vueltas como peonzas (ni sillón ni poste): el sillón PATINA hacia atrás con el retroceso.
- 23-12-2026 (89, vídeo completo sin voz): «Lo veo generalmente muy parado». REGLA (B, animación): cumplir «nadie quieto más de 1 s» con un balanceo NO basta. En cada plano tiene que PASAR algo cada 1–1,5 s (alguien hace una acción con todo el cuerpo, algo entra, cae, salta o se rompe), la cámara siempre viaja, y los secundarios tienen su propia tontería, no están de pie mirando.
- 23-12-2026 (91, vídeo entero sin voz): «Los primeros 10 segundos está muy mal, no se aprecia lo que hace». REGLA (B, planos): la cámara se pone donde se VE la acción, no donde se ve la cara. Si se ata algo a la espalda, se le ve de ESPALDAS, con el objeto entero en el plano, y por pasos (vuelta, vuelta, tirón); si se afeita, la navaja grande tocando la mejilla y nada detrás que la tape. En el gancho, máximo dos personajes en el plano y solo una acción a la vez. Antes de renderizar: mirar las fotos SIN leer el guion y decir qué hace; si no se sabe, se cambia el plano.
- 23-12-2026 (91 v2): «No se aprecia ni se entiende bien que se está atando una cuerda». REGLA: atar = LAZADA. Un par de vueltas finas no se leen como «atar»; hay que ver el gesto de siempre: la mano lleva el cabo de lado a lado, salen las dos orejas del lazo (enormes, media pantalla de ancho), las manos agarradas a ellas, y tirón seco. Soga dorada y clara, gorda, con cabos deshilachados colgando; cámara cerca y sin nadie más en el plano. Vale para cualquier acción: buscar el dibujo que la gente reconoce sin voz.
- 23-12-2026 (92, vídeo completo sin voz v1): «La escena del balón mejórala y la cara del lavandero naranja y no la quiero así». REGLAS: (1) personajes: cejas, ojos y boca SIEMPRE en tinta oscura (`brow` casi negro, `#2a1c14`): ese color pinta la cara entera, nunca naranja, ocre ni el color del pelo. (2) La comparación del «Verás» (patio, casa, cocina) se cuida como el resto: el personaje sale DE FRENTE y grande, nunca de espaldas; el golpe se ve de lado y con consecuencia (grieta, rebote, objeto que se aplasta); se ven a la vez quién lo hace y contra qué; cielo a la vista y luz clara en lo que recibe el golpe.
- 23-12-2026, ideas: «Vaya mierda de idea» (la muralla y la manguera, tanda 48 n.º 2). Lectura mía, sin confirmar por él: es un dato de ingeniería, sin nadie concreto en peligro ni un enemigo a la vista; no cumple la regla del francotirador y el objeto propio. Antes de recomendar una idea, pasarla por esa regla.

## 24-12-2026 · Vídeo 93 «EL ENTERRADOR» (sin voz)
- **«Tiene poquísimos detalles el vídeo entero.»** → Un escenario con lo justo para la acción NO vale. Antes de pintar el vídeo entero, sacar 18-20 fotogramas repartidos y mirar cada uno: si más de un cuarto de la imagen es prado, colina, cielo, arena, pared o tierra lisa, llenarlo. Vale para TODAS las escenas, no solo la primera.
- Qué poner: ladera con camino, refugios, sacos, tiendas y pinos; objeto personal en cada tumba; baldas, faroles y papeles en la trinchera; pueblo, globo, avión y nubes al fondo; fósiles, cofres y raíces en la tierra cortada; sombrillas, barcos, cometas y gente en la playa; y secundarios haciendo algo suyo detrás.
- Cuidado: hierba, tallos, alambre y cuerdas SIN contorno negro. Con contorno, de lejos se convierten en una mancha negra.
- **v2: «Pero ahora hay demasiados. Muchísimos hay. No tantos.»** → PUNTO MEDIO: 3-5 cosas grandes y reconocibles por plano (tienda, refugio, globo, sombrilla, esqueleto) y casi nada menudo. Fuera lo que se reparte a cientos (florecitas, matas, cajas, piedras, conchas, alambre): de lejos es ruido y se come a los personajes. Alrededor del protagonista y detrás de su cabeza, fondo tranquilo. Las cifras de `93_enterrador/three/detalles93.js` (v3) son la referencia.
- **v3: «Un problema que creo que tiene es que el delineado negro de los escenarios es muy potente.»** → REGLA para todos los vídeos: el contorno negro y grueso es SOLO de los personajes. El decorado lleva contorno fino, más fino cuanto más lejos, y del color de cada cosa oscurecido (`inkDe` en `93_enterrador/three/scene93.js`; copiarlo al empezar un vídeo nuevo). Tampoco bordes negros gruesos en tierra cortada o túneles.
- **v4: «Está muy mal todo eh. Pero mal mal. Cuando baja las escaleras, la explosión. En sí todo está mal. Y lo de la playa también.»** → la acción era floja aunque el comprobador saliera limpio. REGLA: antes de entregar, juzgar cada escena EN MOVIMIENTO: (1) manos y pies tocan de verdad lo que usan (peldaños, pala, montón); (2) causa y efecto a la vista (la palada sale, cae y el montón crece a golpes); (3) el que actúa llena el cuadro y cambia de postura cada medio segundo; (4) nadie aparece ya colocado: se le ve ir; (5) la explosión se ve en el mismo sitio, sin saltar de plano, con fuego y humo dibujados (con borde), no manchas borrosas; (6) las caídas pesan: aceleran, chocan, rebotan.
- Técnico: el efecto `sacude` (fx91.js) ampliaba siempre un 5 % y daba un TIRÓN al empezar y al acabar cada temblor. Pasarle siempre `z` (amplía solo lo que mide el temblor). Y nada del decorado puede quedar en el recorrido de la cámara: una chimenea puesta detrás de la trinchera tapó medio cuadro en negro.
- 24-12-2026, ideas: «No entiendo el bumerán» y después «Me parece q no es entretenida» (tanda 52: se deja capturar cada día para robar la ametralladora por piezas). Lectura mía, sin confirmar por él: el enemigo se ríe y lo devuelve, así que no hay peligro, y repite tres veces lo mismo. REGLA (A, ideas): el protagonista se juega la vida en cada paso, cada paso es DISTINTO y peor que el anterior, y siempre hay una pregunta abierta. Al presentarla, primero una línea que se entienda sola y con el truco incluido; después la escena.
- 24-12-2026, ideas: «Piensa algunas q podrían pasar realmente» (tras La mamá: jersey que encoge en una noria; y El friolero: tala la torre del francotirador). REGLA (A, ideas): puede ser inventada, pero el truco tiene que FUNCIONAR en la vida real y el final también (nada de norias rodando ni olas gigantes). Lo exagerado va en el humor y la imagen, no en el truco. Prueba: ¿un soldado de verdad podría haberlo hecho?
- 24-12-2026, ideas: «No me gusta. Esq no las veo entretenidas» (en plural; tras El calcetín de la campana, tanda 54). Lectura mía, sin confirmar por él: todas salían del mismo molde (soldado hace una tontería + francotirador + sargento que dice «¡nos está matando… y tú…!» + truco de casa), y desde el principio se sabe cómo van a acabar. Cumplir la lista de reglas no hace entretenida una idea. Que el crítico la apruebe tampoco.
- 24-12-2026, qué busca en las IDEAS (respuesta directa, manda sobre lo anterior): «Yo quiero q un soldado haga algo absurdo q no tiene sentido. Pero q no tiene q ser una tontería infantil. Sino algo q no tiene sentido pero q es funcional y sirve». (Escribió «q lo tiene sentido»; por el resto de la frase se lee «no tiene».) REGLA (A, ideas): ABSURDO EN SERIO. Un acto militar que parece un disparate (doblar su único fusil), hecho en serio, y que SIRVE. Nada de payasadas: jerséis, calcetines, escobas, váteres, fregonas, roncar.

## 24-12-2026 · expresiones nuevas: «Son raras las caras. Como mal dibujadas»
- Causa: caras montadas girando y estirando trozos de las aprobadas. En pequeño colaban; ampliadas se veían bordes a picos, ojos en gancho y bocas torcidas o descentradas. Se enseñaron sin mirarlas ampliadas.
- REGLA: las caras nuevas se dibujan con trazo liso y puntas redondas, al tamaño y grosor de las aprobadas, y se revisan AMPLIADAS y también en personajes con bigote o gorro bajo. Pocas y que se entiendan de un vistazo.
- 24-12-2026, ideas: «No son lo q busco. La solución es como muy básica» (tanda 55: La puerta de fuego y Fuego sobre mí). EJEMPLO SUYO DE LO QUE SÍ: «Vi uno de un tanque q se tiraba al foso del enemigo. Y la razón era q el tanque q se tiró era un tanque puente q funcionaba de puente para q los tanques de cañones pasaran el foso. Esa idea me gustó». ACLARADO POR ÉL: «Lo q me interesa no es q el objeto sea diferente sino q la acción de tirarse al foso es ilógica y el enemigo se ríe de él pero realmente funciona». REGLA (A, ideas), LA MÁS CLARA QUE HA DADO: (1) una ACCIÓN ilógica, física, que se ve en un segundo (tirarse al foso); (2) el ENEMIGO la ve y se ríe; (3) esa misma acción funciona y les hace ganar, y se les corta la risa en una imagen. En serio, no infantil, y con una explicación que sorprenda.
- (24-12-2026, personajes) «Al girar la mirada para mirarse se bugean» → nunca giro de mirada y cambio de cara o parpadeo a la vez; giros suaves (`miradas()` de `personajes_v2/actuar_v5.js`) y comprobados con `giros.js` y ampliados fotograma a fotograma.
- 24-12-2026, ideas (94): «Los vídeos nuevos no están funcionando por ahora. Necesito q pienses en buenas q sean como las virales». Antes de proponer, comparar la idea con los guiones 80, 82 y 86: objeto raro que ES la solución, peligro demostrado antes, frase misteriosa que se cumple y golpe final claro. Es una pista sacada de tres vídeos, no una prueba.
- (24-12-2026, personajes, v2) «Sigue muy mal. Arréglalo hasta q esté perfecto» → solo se habían revisado los ojos, y lo roto era el cuerpo entero: codos que cambiaban de lado de golpe, boca que saltaba al hablar, cejas y manos que se cambiaban en un fotograma. REGLA: cuando diga que algo «se buguea», mirar el personaje ENTERO ampliado y seguido (brazos, manos, boca, cejas, cuerpo), no solo la parte que nombra, y pasar `personajes_v2/tirones.js` antes de renderizar («SIN TIRONES»).
- (25-12-2026, personajes, v3) «Siguen mal los ojos» → el medidor decía «SIN TIRONES» y el dibujo del ojo estaba mal: la pupila se estiraba con un gancho al mirar de lado y los ojos redondos se aplastaban como gafas al parpadear. REGLA: medir saltos no basta; comparar cada ojo MUY ampliado con la cara aprobada (`personajes_v2/ojos_hoja.js` y `parpadeo_hoja.js`). Nunca estirar ni aplastar un trozo de una cara aprobada: se mueve entero o se tapa.

## 25-12-2026 · Estatura de los personajes
- «¿Estás haciendo a los personajes más bajitos o soy yo q me he confundido?» → Tenía razón. En el 82/86/88 las piernas medían 600-860 y casi todos eran igual de altos; desde el 92 había piernas de 210-480. REGLA (C, reparto; repite la del 85): todos los adultos con `pierna` ≥ 620 y `h` ≥ 760, y el más bajo al menos al 88 % del más alto (medirlo con `medir_reparto.js`). Se distinguen por ancho, ropa, gorro y cara. Solo los niños son bajos.

## 25-12-2026 · «Haz animaciones realistas también y no tan robóticas» (dicho mientras se hacían 97, 98 y 99) → FIJO en todos los vídeos
- [ ] **El cuerpo entero trabaja.** Medido: el tronco estaba quieto el 70-95 % del tiempo y las piernas iban rectas; solo se movían cabeza y manos. Capa obligatoria `proyectos/personajes_v2/cuerpo_v1.js` (después de vivir, golpes y contacto de manos; antes de codos): peso en una pierna, rodillas que ceden, tronco que se CURVA (no gira como una tabla), cabeza que llega después, brazos sueltos que se balancean, manos en curva.
- [ ] **Actuación con peso:** prepararse → salir rápido → pasarse → asentarse, con la cadera primero. Nadie aguanta una postura más de 0,7 s. Los objetos pesan. Las piernas nunca en X. Los demás reaccionan uno detrás de otro.
- [ ] Mirarlo en tiras antes/después, no solo con números.
- (25-12-2026, 94, 95 y 96) «Los ojos siguen mal, son como mirar raros, mal dibujados y raros inclinados» → esta vez era el dibujo BASE: los dos ojos distintos, torcidos y con picos. REGLA: los dos ojos siempre iguales, a la misma altura, párpado recto y pupila centrada (`personajes_v2/ojos_v5.js`). Al revisar ojos, no comparar solo con «la cara aprobada»: mirar si en sí están rectos y son iguales.
- **Barbas (97, 26-12-2026):** «está muy mal su barba y mal colocada». Una barba no es una pieza lisa con un agujero (parece un pañuelo): nace en las patillas bajo el casco, sigue la mandíbula, acaba en mechones, bigote aparte y boca encima del pelo. Modelo: `proyectos/97_tapon/three/barbudo97.js`. Ampliar SIEMPRE la barba, no solo los ojos.
- **Ojos (100, 26-12-2026):** viendo los bocetos: «los ojos los estás haciendo mal, ¿no?» → la v5 igualó los ojos pero no las CEJAS: una más alta y gorda que la otra, montadas en el párpado; rabia, esfuerzo y malvado corridas a la derecha; sorpresa con los dos ojos tocándose; bocas con el borde roto. Rehecho en `personajes_v2/ojos_v6.js` (lo mete `poner.py`): cejas y ojos en espejo y centrados. REGLA: mirar la cara ENTERA (cejas, ojos y boca) de frente, recta y enorme (`personajes_v2/caras_frente.js`), con todo el reparto, ANTES de enseñar bocetos. Cabeza ladeada 8° como mucho salvo en golpes: si no, los ojos parecen torcidos.
- **Cara del capitán (100, 26-12-2026):** «las dos caras del marinero están fatal»… «el problema no es el bigote, son los ojos y la boca, que son como muy pequeños» → ojos, pupilas y bocas más grandes en todas las caras (`ojos_v6.js`) y sin copia reducida para los que llevan bigote. REGLA: los ojos y la boca NUNCA se encogen para hacer sitio a un bigote o un monóculo; se mueve el bigote.
- **26-12-2026 · Historias de atracos, bombas y secuestros:** «En estas historias no quiero un verás... sino historias absurdas o cosas así». Sin «Verás» ni analogía; absurdo que va a más. Las de guerras siguen con su fórmula.
- **26-12-2026 · Ideas (tanda 62, 10 absurdas):** «No son originales ni entretienen». Eran chistes de una frase, sin pregunta ni nada en juego. Cada idea necesita un misterio que no se adivine y un final que use el plan contra él; enseñar 3 buenas, no 10.
  - Lo mismo con la boca AL HABLAR: se quedaba en un puntito (8-10 % de la cabeza). Agrandada en `personajes_v2/pj_v4.js` (`hablando`). Mirar siempre también las caras hablando (`talk`), no solo en reposo. Nada de rayas de papada bajo la boca: parecen una segunda boca.
- **26-12-2026 · Ideas fuera de tema (la sombra, el «hola», la estatua):** «Pero esto q tiene q ver con robos, bombas, guerras… etc con lo q pedí antes». Todas las ideas, de esos temas y desde la primera frase.

- **26-12-2026 · Personajes (mega revisión):** «sobre todo de las expresiones, porque las expresiones la verdad es que me importan bastante»; también cabeza, piernas, tamaños, colores, luz, sombras, accesorios y animaciones especiales. REGLA: pasar la lista de `revision_rickscasa_fondo.md` antes de enseñar nada.
- **26-12-2026 · «Mira cómo están colocadas las cabezas»:** cabezas torcidas y sueltas del cuerpo. Tranquilo = recta, barbilla metida en el cuerpo, brazos desde debajo de la barbilla; ladear solo con cara fuerte. Ver `revision_rickscasa_fondo.md` apartado 10.
- 27-12-2026 (102): «Noto como que los personajes son pequeñitos». Al abrir el plano para enseñar el decorado, los personajes encogieron, y además eran bajos para sus puertas y muebles. REGLA (A, bocetos): el decorado se enseña ALREDEDOR del personaje, nunca a su costa; quien habla, cabeza ≥ 25 % del ancho del plano (grupos ≥ 20 %); adultos casi tan altos como las puertas.
- 27-12-2026 (102): «¿Los torsos son más pequeños? Compara con los del vídeo». REGLA (A, personajes): el torso visible (barbilla → cadera) mide casi lo mismo que el ancho de la cabeza (0,9–1,0), con el bajo redondeado; la cabeza no se come al cuerpo. Medir con `estudio/torsos.js`.
- 27-12-2026 (102, bocetos v9): «Hay cosas de los escenarios q no me gustan. Pocos detalles y a veces pones carteles muy feos. Coño el de cárcel». REGLA (decorado): PROHIBIDA la tabla beige con marco marrón y letra de ordenador (la misma de los subtítulos). Cada cartel es un OBJETO de su sitio (hierro forjado, chapa esmaltada, pizarra con tiza, papel escrito a mano, tablón roto pintado a brocha), con letra propia irregular, volumen, desgaste y su sujeción (cadenas, clavos, celo). Máximo un cartel legible por plano; si no cuenta nada, fuera. Y ningún sitio vacío: 8–12 objetos con historia por plano, en tres distancias (algo cerca de cámara, medio y fondo), y suelo y paredes con cosas.
- 27-12-2026 (102): «Las sombras de la cara están mal». REGLA (personajes): la cara es casi toda BLANCA; solo un gris muy suave que bordea el círculo por el mismo lado que el trazo gordo. Prohibido: parches morados, bordes duros, picos con la forma de la gorra o el pelo y franjas que cruzan la cara. Hecho en `pjn.js` (degradado de la cabeza), `comp102.html` (`ch.duro` apagado) y `escenas102.py` (`gob` solo para los barrotes, gris).
- 27-12-2026 (102): «Ya de paso haz la vaca bien». REGLA (animales): con el mismo sistema que los personajes (blanco papel, tinta gorda a la derecha, patas de palo negras, los mismos ojos, cuello de verdad, cuerpo con forma) y moviendo algo propio (masca, oreja, cola, pata). Nada de barril con tablas por patas. Modelo: `SVGX.vaca102` en `chars102_2d.js` del 102.
- 27-12-2026: «Cuando se acabe el uso, ¿hay alguna manera de que cuando se restablezca empiece solo otra vez?». REGLA (trabajo): en los trabajos largos, crear una tarea programada cada hora en la misma sesión que retome lo parado, guardar en GitHub a menudo y borrarla al entregar.

## 27-12-2026 · 102: «mira este error de traspaso. Trata de no cometer estos fallos»
- El cabo y el general salían pintados ENCIMA de la mesa y medio transparentes, en vez de tapados por ella. Causa: el personaje estaba plantado dentro del mueble y el programa solo tapaba lo que estaba 35 cm por delante, con un difuminado de 12 cm.
- Regla: quien está detrás de un mueble queda cortado limpio por su borde. Antes de CADA render se pasa `102_frontera/three/traspasos.js` (mide personajes pintados sobre objetos más cercanos o medio transparentes) y se mira lo que marque. Se corrige con `zBias` (pequeño o negativo); `rampa` = .03.
- Lo que aprendimos al buscar más (102): un objeto LARGO (poste, cuerda) que cruza a un personaje cambia de lado a media altura y se disuelve. Se decide por tramos: o todo delante (`zBias` .02 o negativo, sin círculos `libre` en las manos) o todo detrás (`zBias` 1,6–4). Nadie cruza una puerta o el respaldo de una silla: o la rodea o salta por encima. Nada que se lleva en la mano se esfuma: se queda hasta que el personaje sale de plano.
- 27-12-2026, ideas: «No me gusta del todo» (el ladrón que riega la planta del banco, tanda 71). No dijo por qué.
- 27-12-2026, ideas: «Este no es el estilo de idea de cómo los vídeos q te pasé y como el de la frontera» («El puente»). REGLA (A, ideas): pasar toda idea por el FILTRO DE ESTILO de `guion_estilo_absurdo.md`: un hombre solo, acción tonta repetida, vecinos normales, motivo personal y una frase que da la vuelta a las palabras.
- 27-12-2026, ideas: «Haces mucho de cada noche...» (tanda 74: cuatro de cinco con ese arranque o esa repetición). REGLA (A, ideas): variar el arranque y la forma; preferir UNA locura seguida, con prisa y peligro, que se cuenta de un tirón.
- 27-12-2026, ganchos: mandó las primeras frases de 14 vídeos de RicksClips. REGLA (A, guion e ideas): pasar todo gancho por la prueba de `ganchos_rickscasa.md`.
- 27-12-2026, ideas: «Te recuerdo q no tienen q ser reales. Por ejemplo la del vídeo de q roba una casa para mover los muebles 2 cm eso es totalmente inventada y aun así es ultra viral». REGLA (A, ideas): inventadas por defecto, con una lógica que aguante; lo real no es obligatorio.
- 27-12-2026: «Toda esta info hay q añadirla a la skill» (el mensaje para empezar «La raya amarilla»). REGLA (trabajo): lo que se prepare para otro chat va a la skill y a la ficha del proyecto, para que le baste con decir «empieza el vídeo de X». Está en `video_absurdo.md`.
- 27-12-2026 (105, primeros 10 bocetos; a «¿cambiarías algo?»): «El escenario y los objetos de la mano como la brocha o más cosas». No dijo qué falla en ellos; lectura mía: la brocha, el cubo y el volante eran piezas 3D con aristas junto a personajes de tinta, y la calle salía lavada, gris y con un tercio de asfalto vacío. REGLA (B, bocetos): los objetos de mano se dibujan con la MISMA tinta que los personajes (gorda, desigual, con brillo), un solo diseño por objeto en todo el vídeo, siempre agarrados con el puño a la vista; hoja de objetos ampliada antes de los bocetos. Escenario: luz con dirección que cruza a los personajes, un color limpio por sitio, escaparates con cosas dentro y suelo con historia.
- 27-12-2026 (105, los 10 bocetos): «Haz el vídeo. Noto como que los personajes no están dentro del mundo. ¿Sabes a lo que me refiero?». REGLA (B y C, bocetos y animación): los personajes viven en el sitio, no van pegados encima. (1) Dan sombra de verdad dentro del 3D (`SILU` en `comp105.html` + `SILTEX`/`SILUETAS` en `scene105.js`), en suelo, pared, furgón y mostrador. (2) Cada pie apoya con su mancha oscura (`CONTACTO`). (3) Ropa, objetos y tinta toman el tono, la sombra y la textura del sitio (`METIDO`); la cara sigue blanca y sin parches. (4) En cada plano algo del sitio les pasa POR DELANTE y ellos TOCAN algo (se apoyan, pisan, salpican, dejan huella). Copiar estas tres funciones al vídeo siguiente.
- 28-12-2026 (105, durante el segundo render): «Por qué tarda tanto si nunca tarda tanto». Tiene razón: 27–31 fotogramas/min (≈70 min el render entero) frente a 15–30 min de otros vídeos, y además se pintó casi dos veces porque el revisor miró después del primer render. REGLA (trabajo): el REVISOR mira ANTES del render entero, con una tira de prueba de todas las escenas (≈2 fotos/s) y las acciones fotograma a fotograma; solo entonces se pinta todo, una vez. Antes de lanzarlo, medir los fotogramas/min y, si baja de 60, buscar qué lo frena. Decirle el tiempo real desde el principio.
- 28-12-2026 (105): pregunta si en los vídeos de RicksClips los personajes están «dentro del mundo». Mirado en `ref_estilo_ricksclips`: sí, pero sobre todo porque USAN el sitio (sentados en el coche, detrás del cristal, saliendo del agujero, agarrando la pala, objetos por delante); la sombra cambia según el sitio (fuerte en la pared de la mina, casi invisible en la carretera) y el blanco queda casi limpio, un poco cálido en interiores con farol. REGLA (B y C): lo primero es que toque, se siente, se asome o quede tapado por algo; la sombra y el tono, después y suaves.
- 28-12-2026 (105, avance de 25 s): «La animación principal de cuando pinta es mejorable. Sobre todo la acción de pintar». Visto: la brocha se salía de cuadro al decir «pintó una raya», él posaba de pie y la raya crecía sola. REGLA (C, animación): la acción que cuenta la frase se VE entera y en grande: herramienta siempre en cuadro, anticipación, esfuerzo de todo el cuerpo, la herramienta se deforma (cerdas que se doblan) y el resultado nace de ella. El gancho se enseña en movimiento (3–4 s) ANTES de pintar el vídeo entero.
- 28-12-2026 (105): «Todos los fallos que corregimos se añaden y actualizan al comprobador para hacerlo aún más preciso». REGLA (trabajo): ver SKILL.md 4b; cada arreglo termina con su prueba calibrada o su punto en la revisión a mano.
- 28-12-2026 (105, segundo clip del gancho): «El personaje se mueve súper rápido y la cámara igual. Es raro y no engancha». Medido: cámara 7,7 m/s, él 5,2 m/s, seis acciones en 3 s. REGLA (B y C, gancho): UNA sola acción, a ritmo natural, con la cámara casi quieta o en una curva lenta (personaje ≤ 2,2 m/s y cámara ≤ 3 m/s de media en 0–3,3 s). Extravagante es la IDEA, no la velocidad. Prueba [PRISAS] en `pruebas_escena.py`.
- 28-12-2026 (105, tercer gancho, una sola acción tranquila): «Sí». Aprobado: personaje a paso de paseo y cámara lenta que descubre la situación.
- 28-12-2026 (105, visto por nosotros antes de entregar): al cambiar la cámara del gancho, en 5,2 s salía UN fotograma casi negro (la cámara se metía en el techo del furgón) y el comprobador no lo veía. Arreglado y añadidas dos pruebas: CÁMARA en `pruebas_escena.py` (antes de pintar) y fotograma suelto roto con la cámara en marcha en `comprobador.py`.
- 28-12-2026 (105, vídeo entregado): «La animación de el sello no me gusta. No la hagas con tanta explosión ni nada. Hazla mucho más básica». El sellazo (sello gigante, ola de tinta, coches volando) RECHAZADO: sello normal, un golpe, PAGADO.
- 28-12-2026 (105): «¿No usas []?». Se le volvió a dar el guion sin etiquetas (ya pasó en el 87). Cuando pida EL GUION, se le da SIEMPRE la versión para ElevenLabs con 2–3 etiquetas, al principio de la línea.
- 28-12-2026 (105): «Quita el slow». La última frase, solo con [deadpan], sin [slowly].
- [ ] (105) «Cuando hablara un personaje directamente, el tono sea distinto»: corchete de tono en cada frase entre comillas del guion de ElevenLabs; no editar la voz por ordenador.
- [x] (105, visto por el COMPROBADOR) El novio cruzaba la pantalla UN fotograma al recolocarlo en la cola: prueba nueva DESTELLO en `pruebas_escena.py`. Para cambiar a alguien de sitio, de una vez y con él fuera de plano, nunca en un tramo de centésimas.
- [x] (105) Un fotograma suelto en la calle en mitad de «pagaba»: al recolocar los tiempos con la voz, el corte cayó entre dos fotogramas (`round` → `ceil`). Prueba nueva CÁMARA SUELTA en `pruebas_escena.py`. Tras meter la voz, mirar SIEMPRE todos los fotogramas de cortes y viajes de cámara.
- 28-12-2026 (102, voz puesta sobre el vídeo ya pintado, con pausas de 0,45–0,6 s para caer en cada dibujo): «Ajusta las pausas». REGLA (sonido): las pausas de la voz mandan y el vídeo se recoloca a ellas; nunca estirar silencios para que cuadre el dibujo. Medidas aprobadas en el 105: 0,24 s entre frases, 0,15 en comas, 0,4–0,7 solo en acción o remate.
- 28-12-2026, ideas: «La quiero más original» (tras recomendarle La puerta, que ya le había gustado). REGLA (A, ideas): si pide idea nueva, no recomendar una guardada con retoques: dar una de verdad nueva, sin papeleo ni funcionarios como chiste (ya usado en La frontera y La raya amarilla).
- 28-12-2026, ideas: «Hazlas más originales, pero q la originalidad no lo convierta infantil» (tanda 81: ejército posando para una foto, policía en calcetines, disfraz partido por la mitad). REGLA (A, ideas): absurdo de ADULTO. Lo raro es un plan listo con motivo serio y giro; el humor sale de la situación, no de payasadas, disfraces, animales ni gente cayendo en un engaño de dibujos animados. Prueba: ¿se lo creería un adulto si se lo contaran en un bar?
- 28-12-2026, ideas (bancos): «Más originales», tras repetirle siete. Lectura mía: todas eran «el banco le quitó la casa + truco + se lleva el dinero». REGLA (A, ideas): en una tanda, cada idea con otra FORMA y otro motivo; probar a que la víctima entregue el dinero encantada, a que no se robe dinero o a que el ladrón no sea el malo.
