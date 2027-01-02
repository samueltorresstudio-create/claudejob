# Lecciones aprendidas (feedback real del usuario)

Revisa esta lista con la hoja de contacto delante antes de entregar cualquier vídeo. Cada punto es algo que el usuario detectó y hubo que rehacer.

## Revisión final obligatoria (SIEMPRE, antes de dar cualquier vídeo)
**Primero el COMPROBADOR** (`scripts/comprobador.py`, ver SKILL.md paso 4b): con un solo ERROR no se entrega. En el 82 encontró
3 fotogramas rotos (cámara atravesando un poste en 31,5 y 63,07 s; cabeza de cartón cambiada en 15,03 s), la cámara atravesando
al sargento (9,3 s) y la cara de miedo que se rompía al hablar: todo eso se me había escapado mirando hojas. Después, la revisión a mano:

En el 82 v2 el usuario encontró fallos que se veían a simple vista: «no quiero gastar más tokens en tonterías, eso lo tienes que ver TÚ». Causas: solo se revisaron los tramos cambiados, se buscaron fallos técnicos y no de contenido, y con pocas miniaturas. Desde entonces:

- Revisa el **mp4 final entero** con `scripts/revision_final.py` (3 fps) y abre **todas** las hojas; también lo que «ya estaba bien» en la versión anterior.
- Míralo como espectador, no como programador: ¿se entiende cada plano sin sonido?, ¿engancha?
- En cada miniatura comprueba:
  - texto o marcas ajenas en texturas (en el 82 salía «DAILY…» en la cabeza de cartón);
  - fondos negros (cámara dentro de una pared) y planos vacíos o solo cielo;
  - personajes cortados por el borde o primeros planos enormes con el casco cortado (pierden retención);
  - objetos sin mano y brazo que los sujeten (pincel, palo, cerilla) o manos sueltas;
  - efectos sobre el personaje equivocado (vapor del enfadado saliendo de otro);
  - planos quietos más de 3 s o sin acción;
  - caras que no encajan (sonreír al recibir un disparo) y personajes que no miran lo que pasa;
  - subtítulos tapados;
  - que lo que dice la voz se vea, sobre todo el truco o giro principal;
  - personajes que aparecen sin presentarlos y saltos de luz sin motivo.
- Solo entregas cuando una revisión completa sale con **cero** fallos.

## Personajes

- **Caras copiadas de una referencia: redibújalas en vector limpio, no las calques por píxeles** (salen temblorosas, «como con mal pulso»). El bigote es un accesorio con su forma y color, nunca una boca (07-12-2026).

- Un personaje nuevo hecho con el cuerpo de otro y otros colores **parece el mismo**: «Lucía era el ladrón pero más bajito». Niños con cuerpo de niño (`kid`/`person`, o `A` a escala .5 con coletas), mujeres con `fem`, peinado distinto, ropa distinta. La madre llevaba moño: respétalo en todas las escenas.
- Si el guion dice cómo es alguien (moño, chaqueta roja, coletas), dibújalo así siempre, en todas las partes.
- Usa el reparto (`cast.js`) y combina rasgos del catálogo en lugar de recolorear al protagonista.

## Geografía y lógica de la escena

- Quien está escondido no puede salir al lado de quien le busca mirándole: «los ladrones están al lado de Marco, ¿cómo es que no le ven?». Separa a los personajes en el espacio, haz que miren hacia otro lado (`look`), escóndelos detrás de algo y, si hace falta, **parte la escena en dos planos** (uno del que se esconde, otro de los que buscan).
- Mantén un mapa mental del sitio: si los ladrones corren hacia la persiana, el héroe no puede aparecer luego junto a la persiana. Ni los cuatro juntos en el mismo plano si no lo están en la historia.
- Lo que se dice tiene que verse (si «se le cae un walkie», que caiga; si «se para delante del objetivo», que llene el plano).

## Composición

- «Fíjate en la pared, no hay nada, quiero detalles, que no sea un muermo, siempre, en cualquier escena». Toda pared, calle o interior lleva detalles (`decorWall`, `nivel.md` §2).
- El punto rojo parpadeante del rótulo de arriba se queda: «me gustaba más con el punto rojo que con un reloj».

- Rótulos y cuadros: «hazlos recuadros, no círculos, pero mejora el original». Estilo del canal = recuadro recto oscuro con borde amarillo y letra tipo máquina; se mejora con doble borde, esquinas, sombra e iconos cuadrados, nunca con pastillas redondeadas.

- «Tamaños descompensados y sonrisas muy raras» (la calle de «Apagón 1»): cada vecino a una escala distinta y con los pies a distinta altura, y una sonrisa enorme con los ojos cerrados. Usa `crowd()` para grupos y `mouth:'laugh', eyes:'happy'` para reír.

- «Se mueven como Legos»: piernas rectas, brazos tiesos. El motor v4 ya anda con zancada, rodillas, codos y rebote; no lo anules con `walk` lento ni con `aL/aR` fijos al andar.
- «Solo le has puesto contorno»: una mejora tiene que verse a la primera. Personajes grandes en el plano, decorado con perspectiva y luz, y enfoques en los momentos clave.
- Caras con ojos de blanco grande y pupila «daban repelús» en estilos nuevos: se mantiene el estilo original del canal.

- Nada de escenas con «solo Marco y un fondo marrón»: cada decorado lleva 3–4 capas (pared con detalles, objetos, suelo con textura, luz).
- Objetos al tamaño real: una nota de mano no puede ocupar media pantalla; un mapa tiene que parecer un mapa (costa, ciudad, ruta, monte con nombre).
- Rótulos (`tag`) que no tapen caras, ni la lista de pasos, ni el HUD; nada de texto encima de otro texto (la flecha, la hora y la frase de una pintada iban montadas una encima de otra). Si algo cruza una estantería, mueve la estantería.
- Amarillo sobre pared clara no se ve.
- Escenas nocturnas: oscuras pero legibles (`dark` .4–.5 con hueco de luz en los personajes).

## Cámara y animación (28-11-2026, tras el 78)

- «La cámara permanecía quieta demasiado tiempo»: el 78 tenía 16,8 s de cámara parada y personajes recortados en casi todas las escenas. Cada plano se mueve (zoom, trucking, grúa, órbita, seguimiento) y se audita con `check_cam` antes de renderizar. Ver `camara_animacion.md`.
- **Nunca recortar personajes** (cabeza, brazos, manos, piernas): la cámara se calcula desde las posiciones de los personajes (`followcam.js`), no a mano, y anticipa su movimiento.
- Personajes rígidos: parpadeo, mirada, cabeza, respiración, gestos y labial con las palabras (`life.js`); andar con fase ligada a la distancia.

- (28-11-2026) **Cámara quieta como mucho 1 s.** Todo lo que dice el guion se ve; algo pasa siempre. 4 revisores Sonnet (luces, cámara, personajes/escenarios, lógica/bugs) antes de enseñar guion y vídeo.

## Guiones (28-11-2026)

- **El gancho SIEMPRE empieza con la acción rara, dicha en una frase completa y con su resultado**: «Le pusieron gafas de realidad virtual a estas vacas… y empezaron a dar más leche», «Este hombre se metió en una caja… y se mandó por correo», «Un hombre lleva treinta años perdiendo al póker… a propósito». NO frases telegráficas («Gafas de realidad virtual… para vacas.» / «Turquía. Invierno.») ni ganchos de ambiente que escondan la acción («Estas vacas están pastando en un prado de verano…»): el usuario los rechazó los dos.
- **No explicar la duda nada más plantearla**: si la 1.ª frase abre la pregunta («¿por qué gafas a unas vacas?»), la 2.ª NO puede dar la razón («es invierno…»). La razón se guarda hasta el 60–70 %; antes van la pregunta agrandada, la prueba y el que se ríe. Y en imagen tampoco se enseña la respuesta antes de tiempo.
- **El gancho NO lleva el resultado**: «Le pusieron gafas a estas vacas… y empezaron a dar más leche» ya cuenta el final. El gancho es la acción rara + algo que agrande la duda («…y no es ninguna broma»); el resultado se descubre en pantalla a mitad (la pizarra: 27) y el porqué al 60–70 %.
- **Céntrate en la idea**: nada de nombres propios ni de cómo se enteró el protagonista («vio un vídeo de Rusia») si no aportan; el contexto que explica el plan («Resulta que en invierno pasan meses encerradas…») SÍ va al principio, como en las referencias. Molde de `referencias/shorts_2026-11-24/ANALISIS.md` §1: acción absurda → «Resulta que…» → el plan → broma del secundario → prueba → resultado → por qué funciona → remate. **Sin bucle** (el usuario, 28-11-2026: «lo del bucle no hace falta»): el vídeo acaba en el remate.

## Duración y formato

- YouTube: más de 60 s, siempre (59,3 s no valió).
- Serie TikTok: lo que pida (la parte 6 pidió 80–90 s).
- Portadas: con el protagonista visible y sin rótulos del vídeo; «vaya portada más mala, solo aparece la pared y el perro». Busca un fotograma con personajes y sin `tag`/`bang` (`clean.js` quita el HUD y los subtítulos, pero no los rótulos de la escena).

## Proceso

- Descripciones de TikTok cortas: «vuelve a hacerlos cortos, de una línea y poco».

- «El audio está descoordinado con los subtítulos»: la sincronización por pausas se desfasó una frase en el gancho de «Apagón 1». Ejecuta siempre `check_sync.py` después de `sync_voice.py` y, si marca algo, fija los inicios con `LINE_STARTS`.

- Si el usuario te pasa el audio, haz el vídeo con ese audio; si pide primero el guion, revísalo por lógica antes, para que no gaste créditos de ElevenLabs en frases que habrá que regrabar.
- Conserva `frames/` hasta que el usuario dé el vídeo por bueno: un arreglo pequeño se renderiza solo en su tramo (`R0`/`R1`) en un par de minutos en lugar de diez.
- Al esperar procesos, borra el registro antiguo (`finish.log`) antes de relanzar; si no, la espera termina al instante con el «DONE» viejo.
- No uses `pkill -f` con un patrón que aparezca en tu propio comando (mata tu propio shell). Usa el truco `"[r]ender.js full"` y no metas «audio.py» en el patrón si el comando contiene ese texto.
- Antes de enviar, mira `final_sheet.png` (24 fotogramas del vídeo final). Si ves un fallo, arréglalo antes de entregar, no después.
- Responde en español de España, directo y breve; el usuario sube a TikTok y YouTube desde el móvil.

## Estilo 3D (noviembre de 2026)

- Personajes 3D hechos con piezas: «no me gustan nada». Cabezones 3D: «muy infantil, no lo hagas tan bebé». Los personajes se quedan en **2D** dentro del mundo 3D.
- Cabeza deforme u orgánica: «quiero que sea redonda». Caras: «cópialas de la captura» (párpado pesado, ojos redondos de susto, dientes en rejilla, gota de sudor).
- Ropa con costuras, bolsillos y parches pequeños: «están fatal». **El cuerpo es la prenda** con volumen, y 2–3 detalles gruesos (cuello, número, correa cruzada, corbata, pajarita, fajín, rayas).
- Pelo de casco liso: mejorable. Usa los peinados de `hair.js` (mechones, volumen detrás, brillo, sombra del flequillo).
- Coche que aparecía dentro de la cancha: «no quiero que cometas ningún error así». Cada objeto vive solo en su sitio; revisa la hoja entera antes de renderizar.
- Si pide **fotos**, no hagas vídeo.
- «Nunca tardas tanto»: el 3D con oclusión ambiental es lento. Por defecto va sin GTAO; da tiempos realistas (2–3 h con un sitio nuevo).

## Fallos de dibujo que el usuario detectó (no repetir)

- **Sombrero que «levita»** (pescador, nov. 2026):
  - El sombrero tiene que **asentarse en la cabeza**: el ala, a la altura de la frente (y ≈ −62 en la cabeza de r 100); la copa, igual de ancha que el cráneo y envolviéndolo.
  - La mitad de atrás del ala va **detrás de la cabeza** (`hatBack`).
  - Las cejas bajan para que queden bajo el ala.
  - Cualquier gorro o casco nuevo sigue esta regla. Compruébalo siempre de frente, de tres cuartos y de espaldas.
- **Fondos en 2D en un boceto** del estilo 3D: «no sé si te acuerdas que todo lo de detrás es 3D». **Los bocetos y las fotos se hacen siempre dentro del mundo 3D**, nunca sobre fondos planos.
- **Primer hipopótamo, de perfil y en bloque: «muy feo».** Los animales se diseñan como personajes:
  - de frente o de tres cuartos;
  - formas redondas;
  - cara expresiva con ojos grandes o de párpado pesado;
  - morro con mofletes, colmillos, orejas y brillo.
  - Haz dos versiones para que elija (`hippo2`, estilos A y B).
- Personaje que flota **sobre** la canoa en vez de ir dentro: los pies van al fondo del casco y el lado cercano del casco se dibuja encima de los pies.
- Animal en el agua:
  - **lo que queda bajo el agua no se dibuja** (nada de piernas fantasma transparentes);
  - el bostezo tiene que quedar **por encima** de la línea del agua.
- Personaje «normalito»: añade un objeto que le dé identidad cultural (carriel, sombrero vueltiao, canalete).

## 79 · Comparado con las referencias de 15 M (28-11-2026)
- **«Muy malo» comparado con naranjas/caballos.** Causa: personajes diminutos en plano general, cámara de frente a la pared, mitad inferior de suelo vacío, nadie hace nada con las manos, luz beige y apagada, todo en el mismo establo. Arreglo: **plano medio o medio-general**, con el protagonista ocupando el 40–60 % del alto; cámara a la altura del pecho y en diagonal (3/4) para que el fondo tenga profundidad; contorno de tinta también en el decorado; luz de sol fuerte y colores saturados.
- **NO hacer la vaca en 3D**: la de Blender salió «feísima». Las vacas son SIEMPRE el dibujo `vaca2d` aprobado, pero grandes y cerca de cámara, no en fila al fondo.
- **Método v2 del 79 (28-11-2026), para los próximos vídeos:**
  - Plan plano a plano revisado por los 4 agentes en 2 vueltas, más bocetos revisados otra vez antes del render.
  - Las referencias van grabadas a 2× → cortan cada 3,5 s reales; unos 28 planos en 70 s y una acción por palabra con carga.
  - Cámara calculada desde los personajes: protagonista en PM (de la cadera a la cabeza), secundarios con solo la cabeza dentro. Auditor `check2.js`: cabeza y manos dentro, cara fuera del subtítulo, cámara ≤1 s quieta.
  - Actuación con `acting.js`: brazos con codo, poses con nombre y caras nuevas; labial con cualquier cara.
  - El usuario quitó la nube de pensamiento («queda muy mal»): las ideas se cuentan con gestos, nunca con bocadillos.
- **Render en el PC del usuario: la fuente Inter va DENTRO del proyecto** (`fonts/*.otf` + `@font-face` en index.html). Sin eso, Windows pone una fuente con serifa en los subtítulos y en los letreros (28-11-2026).
- Establo largo: las lámparas cuelgan sobre el eje central → cámara y personaje desplazados 1 m del eje (si no, sale un cono verde gigante). El fondo del tejado se tapa con niebla. Transición «glide» entre sitios = fotograma negro → usar corte.

## 79 · Lo que tuvo que corregir el usuario (29-11-2026). Desde ahora lo detecta `auditar.js` o la revisión a ojo de `primera_vez.md`
- s. 15–17: «la leche rara y la cara de la vaca bugeada». Los objetos llevan su forma real (chorro fino y cubo) y las caras son solo las aprobadas.
- s. 20: «el fondo se queda en negro»; era la cámara dentro de una casa. Ahora → foto por plano con % de negro.
- s. 22–27: «pierde el interés, visualmente es mala»; la calle estaba vacía y el pienso eran manchas. Ahora → detalles al fondo en todos los planos, objetos con su forma real y algo nuevo a mitad de cada plano.
- s. 37: «las vacas se cortan». Ahora → cuerpo cortado por un lado.
- s. 38: «el vecino tapa al granjero». Ahora → cara tapada más del 30 %. El auditor encontró otro caso que se nos pasó a los dos: el plano 3, el de la burla en la nieve.
- s. 49: la nube de pensamiento. No se vuelve a usar.
- s. 53: la lengua y «la cámara se queda en la vaca demasiado tiempo». No hay lengua, y el plano dura 4 s como máximo.
- Calle: «bolas» flotantes (humo hecho con esferas). Nunca más.
- Al ver el resultado: «quiero que lo hagas a la primera en cada vídeo» → `primera_vez.md`.
- s. 13,5 (CON VOZ, 30-11): hueco negro entre pared y tejado al FINAL del empujón de «la misma pared». El auditor solo fotografiaba la mitad del plano → ahora hace 3 fotos por plano (inicio, mitad, final).

## 80 · Copiar la referencia del cañón curvo (01-12-2026)
- Hice «mi versión» en lugar de copiarla («eso no se parece nada al vídeo»). Después, objetos demasiado básicos:
  - el rifle «parece una tubería»;
  - la manguera era «una línea verde»;
  - el agujero del casco era «una pegatina»;
  - los ladrillos, feos;
  - las animaciones, pobres;
  - el ametrallador, «más cuadrado que gordo»;
  - la ametralladora, «súper básica».
- Regla para siempre: `copiar_referencia.md`. Ficha de cada objeto, modelado con el detalle de la referencia, efectos con física y comparación lado a lado (también medida) antes de enseñar nada.

### 80 · Caras: la versión buena es la «cara grande v1»
- El usuario eligió la PRIMERA versión de ojos grandes (`faceBig` en `pjt.js`, opción `bigEyes: true`):
  - ojos redondos blancos grandes (r≈86) simétricos, con una pupila negra grande que mira y un brillo blanco;
  - cejas cortas y gruesas;
  - sonrisa en media luna;
  - risa con rejilla de dientes;
  - piel de siempre.
- La versión «medida» (óvalos en 3/4, cara desplazada, cabeza blanca, sargento morado) le pareció rara: no volver a ella.

## 80 · Personaje sentado tras sacos
- Sentado = `legs: null` + bajar `y` hasta que la barriga apoye en el cojín + clipPath a la altura de la parte de arriba de los sacos. Nunca dejar piernas colgando ni dibujadas por delante de los sacos.
- Los objetos 3D que están «detrás» de los sacos (la ametralladora y su trípode) van con la z detrás del frente de los sacos, no delante.

## 80 · Expresiones raras (el usuario, 04-12-2026)
- Copia EXACTA de la referencia (2.º intento, «siguen rarísimos»):
  - ojos ovalados casi pegados;
  - pupila negra grande (≈ .42 R), sin brillo ni sombra;
  - sin pecas.
- Enfadado = ojos cerrados en «> <» con cejas gruesas en diagonal justo encima, sin blanco del ojo. Debajo del bigote solo asoma una boquita de dientes.
- El bigote del sargento es plano, ancho y GRUESO, no el de morsa rizado.
- Ningún casco tapa las cejas ni la parte de arriba de los ojos: si las tapa, se sube el casco de ese personaje.
- La cara de enfado es roja (`rage`), no morada.
- Ojos de la referencia = trazo a mano alzada, nunca círculos perfectos:
  - contorno irregular de baja frecuencia (`wobP`) con grosor variable;
  - un ojo algo más grande que el otro;
  - pupila irregular, la mitad del ojo, sin brillo;
  - el trazo «tiembla» 8 veces por segundo (boil) para que tenga vida propia.
- Boca y contorno igual de irregulares: filtro de temblor (feTurbulence + feDisplacementMap, `window.WOBBLE` ≈ 11, semilla cambia 8 veces por segundo) sobre todo el personaje en `sc_head.js`.
- Cabeza blanca y lisa y sin luz de borde (RIM/TINT a cero en el 80): el halo gris claro parecía un fallo.

## 80 · Espejo y disparo (el usuario: «el espejo y la animación de disparo»)
- Espejo = aro de cromo en 3D (capa delantera) con un reflejo REAL:
  - se renderiza desde el espejo hacia lo que refleja, con los personajes 2D;
  - se recorta con la silueta proyectada del cristal y se da la vuelta;
  - un brillo diagonal encima.
  - Nunca un óvalo plano con un marco dibujado (`mirrorShot` en `bocetos80.js`).
  - Lo que se ve dentro del reflejo cumple las mismas reglas: el ametrallador sentado y detrás de los sacos.
- Disparo desde la esquina:
  - el fusil va a la cadera y el codo del cañón queda justo en el borde del muro;
  - lo que pasa de la esquina se esconde con `clip-path` sobre la capa delantera (`#gl2`), con la línea de la esquina proyectada;
  - al disparar: retroceso, sacudida de cámara, bocanada con contorno y humo gris rizado que sube por detrás de la esquina; él sonríe.

## 80 · «Parece un PNG quieto» (04-12-2026)
- Una animación corta con el personaje con brazos fijos y solo `life` (respiración y mirada leves) parece una pegatina. Usa siempre una pista `op.act` (ACT.play) con `op.at = t`, más `faces`, `walk` y `life.look`: entrada andando, anticipación (inclinarse y aplastarse), temblor al apuntar (`shake`), latigazo en el golpe (lean −9 y cabeza hacia atrás, con dur .14), asentamiento y saltito (`jump`).
- El contorno «tembloroso» (`WOBBLE` 11, desplazamiento a 8 fps) queda raro en vídeo aunque guste en una foto: dejarlo en 4.
- (04-12, 2.ª vuelta) «El rifle no parece un rifle ni está doblado»: el fusil se veía desde arriba (roll −90) y la curva quedaba de canto o tapada por la esquina. El fusil curvo se enseña SIEMPRE de lado (roll 0, yaw 0), entero en el plano, con la curva hacia abajo (bend .5 = 45°) y el espejo arriba; nada de esconder la curva tras el muro.
- «Cómo mueve la cabeza es raro»: la cabeza casi quieta (head ≤ 6 px, giro ≤ 2°); la actuación va en el cuerpo (lean ≤ 4–6, squash, saltito).
- La mano que sujeta un objeto 3D se coloca con `handsX` (sc_head: posición real con inclinación, aplastamiento, paso y salto) en 3 pasadas, para que agarre el guardamanos y no flote.
- (04-12, 3.ª vuelta) «¡Apunta al suelo!»: el cañón curvo NUNCA se dobla hacia abajo en el plano; el codo gira en HORIZONTAL rodeando la esquina (`P3D.rifle({ side: 1 })`, `holdRifle({ world: 1 })`: fusil paralelo a la pared, codo hacia la calle). Cámara algo alta (que se vea el suelo) y la sombra del fusil en L en el suelo, para que se lea que es horizontal. Visto de frente, un giro hacia el fondo parece que apunta al cielo: evitarlo.
- (04-12) «El rifle parece de juguete, muy fino»: en planos de dibujo el fusil va gordo como en la referencia: `holdRifle({ fat: 1.7, thick: [1.3, 1.45] })` (cañón 1,7× y gris pavonado oscuro, madera y cajón más gruesos; el espejo se compensa). Gris claro = plástico.
- Las caras actuales del 80 (ojos irregulares a mano con vida, bocas de la referencia) le ENCANTAN: no tocarlas.
- (04-12) Caras «muy infantiles» → eligió la A (ojos grandes blancos con pupila) pero mejor hecha: `FACE_V = 'A2'` (por defecto en el 80): ojos ×.9 con contorno limpio de un trazo, pupila SOLO negra (sin brillo, lo pidió) y sombra suave abajo, cejas afiladas rellenas, sin lengua fuera, dientes con líneas finas y sonrisas más estrechas. Descartadas B (ojos pequeños) y C (ojos de punto).
- (04-12) «Los ladrillos y el suelo parecen un PNG raro»: las texturas pintadas planas (rectángulos de color) no valen en primer plano. Ladrillo, adoquín y tierra van con RELIEVE: mapa de alturas dibujado a la vez que el color → mapa de normales (`H2N` en world80.js), 1024 px, colores apagados, aristas gastadas; el suelo de calle, adoquín pequeño grisáceo como la referencia.

### 80 · Marca de bala y decorado copiados de la referencia (04-12, «la tuya es muy rara y mala»)
- **Marca de bala**: NADA de hexágono con contorno negro y «cielo» dentro. Como la referencia: halo de hollín gris difuso, desconchón irregular color ladrillo claro, cráter más oscuro, agujero negro pequeño, 3–4 grietas finas; chispas cortas y finas + nube de polvo.
- **Ladrillo**: naranja vivo (no marrón oscuro), **junta clara gris-beige**, ladrillos de largo desigual, manchas de hollín grandes y difusas, agujeros pequeños repartidos. Textura 2048 a 3 m para que no se note la repetición. Puntos del mapa de alturas muy suaves (de cerca salen cráteres).
- **Ventanas**: geometría de verdad (Blender `ventana()`): marco crema con cruz de 6 cristales, cristal oscuro con 1–2 reflejos, alféizar y dintel de piedra, contraventanas de **lamas** gris azulado abiertas a ángulos distintos, alguna entornada, colgando de una bisagra o arrancada. Nunca cajas planas.
- **Yeso**: crema liso con manchas suaves; las rayas verticales parecen cartón.
- **Adoquín**: piezas rectangulares gris claro a matajunta con junta gris media (no negra). Montones de cascotes = sacos con ladrillos encima.
- **Cielo** azul con nubes blancas y columnas de humo (base oscura y estrecha que sube y se abre); el tinte cálido no debe volverlo marrón.

## 80 · Caída del ametrallador: simple y sin cambiar al personaje
- Nunca le cambies el aspecto a un personaje en mitad de una acción (le puse de golpe piernas gordas con pantalón y zapatos y el usuario lo vio «rarísimo»). Si en la referencia no se ven las piernas, no las dibujes: el sillón las tapa.
- Copia la referencia y no compliques: frontal (impacto, casco sale volando) → corte a lateral → cae de espaldas sobre el sillón, cabeza asomando a la derecha, casco rebota hasta el suelo.
- (v4) Analiza la referencia a resolución completa y fotograma a fotograma, no con miniaturas. El segundo plano NO era lateral: es bajo y casi frontal (sacos de lado a lado, ametralladora a la izquierda, sillón en el centro). Cae de espaldas en unos 4 fotogramas y queda tumbado sobre el respaldo, con la cabeza asomando a la derecha. Luego la cámara BAJA siguiendo el casco hasta el suelo, delante de los sacos, donde se balancea y se para.
- La oclusión del respaldo, en la parte 2D, se recorta solo dentro de la anchura del respaldo; si no, la cabeza queda cortada en el aire.
- Prioridad del usuario: la máxima calidad en las animaciones de movimiento y en los escenarios 3D.
- (v6, «se queda flotando, traspasa el sofá») Para que un personaje 2D caiga sobre un objeto 3D sin flotar ni atravesarlo, hay que calcular el contacto. Se modela el cuerpo como un óvalo (huevo) y, en cada fotograma, el punto más bajo del óvalo girado se pone en la línea del borde del objeto (`hE(θ)`). Mide el borde con `Box3.setFromObject` después de `updateMatrixWorld(true)`, porque si no se usa la escala vieja.
- La oclusión se hace con la silueta del objeto (respaldo y brazos) y solo cuando el personaje ya está detrás.
- Los objetos 3D que pasan por delante del personaje 2D (el casco) van en la capa delantera (`P3D.front`); si no, el SVG los tapa.
- Revisa siempre con un agente revisor que compare fotograma a fotograma con la referencia antes de entregar (el usuario lo pidió). Cosas que encontró: un objeto que salta de forma al aterrizar porque la rotación no era continua, una mano suelta sin brazo, un giro de 90° en un solo fotograma (faltan intermedios), chispas encima de los ojos que parecen un cambio de cara y finales quietos demasiado largos.
- (v7, «¿no ves que está flotando el gordo?») En la referencia el SILLÓN VUELCA HACIA ATRÁS con él dentro; él no salta por encima del respaldo. Mira siempre los fotogramas clave AMPLIADOS a resolución completa antes de decidir la física. La solución robusta es un cuerpo rígido:
  - el objeto 3D gira sobre su arista de apoyo, con gravedad (ángulo ∝ t²) y rebote al chocar;
  - el personaje 2D va pegado a un punto fijo del objeto girado, así que no puede flotar ni atravesarlo;
  - sube la cámara lo justo para que lo volcado se vea por encima de los sacos.
- Un personaje en equilibrio sobre un único punto (el borde del respaldo) LEE COMO FLOTANDO aunque matemáticamente toque. Tiene que apoyarse en una superficie amplia.
- No escales en un solo eje un objeto que luego gira (el sillón a 1,3/1,0/1,3): se ve aplastado y deforma el giro.

## Guion de una referencia (80, 04-12-2026)
- El usuario preguntó «¿has copiado el guion del otro vídeo?» y lo tomé como queja: reescribí un guion propio. Lo que quería era justo eso: **el mismo guion de su vídeo de referencia, traducido al español**. Si pide copiar una referencia, se copia también el TEXTO (traducción fiel). Ante una frase ambigua, pregunta antes de rehacer.
- Para sacar el texto de la referencia: faster-whisper `medium` (pásale el audio como array de `soundfile`, porque con la ruta da error con av). Ojo con los bucles: la última frase cortada es el principio de la primera.
- «Los militares que han disparado están fatal; tiene que ser igual que en el vídeo, cada movimiento y cada escena» (04-12):
  - Si hay referencia, haz primero la lista de planos de la referencia (segundo → qué se ve, quién se mueve y cómo) y copia cada plano: encuadre, acción y orden.
  - Un muñeco 2D que cae NO se gira en la pantalla sin más (quedaba flotando, con las piernas como palillos). Se tumba en el PLANO DEL SUELO: `layPj(r, F, k, dx, dz)` en `sc80.js` proyecta la dirección de la caída con la cámara y aplica el escorzo.
  - Los abatidos llevan ojos en X (cara `ko` en `pjt.js`), sin casco, y el casco al lado. Así son en la referencia.
  - El polvo de los impactos son manchas blandas difuminadas (`dustB`), no círculos con borde (se veían como pompas grises).
  - Al reescribir bloques de escenas con un script, comprueba que no se borren funciones auxiliares que vivían entre dos escenas (se perdieron `gunner`, `nestProps`, `steamFx` y `mgWisp`). Haz `node --check` y luego un render de prueba, no solo el check.

### 80 · Lo que encontró la revisión con agentes del render final (05-12)
- **Un muerto no puede volver a salir vivo.** El de gafas moría en el plano 13 y seguía andando en el 14 y el 15, al lado de su propio cadáver. Repasa quién muere en cada plano y quítalo de los siguientes.
- Los muertos de los planos de «todos los que se asomaron antes» van con soldados anónimos (`soldadoD2d` y `soldadoE2d`), nunca con caras de la escuadra protagonista.
- **Los subtítulos largos se salían de la pantalla** («ESCUADRA ARRASTRÁNDOSE»). Ahora `core3d.js` encoge solo los grupos de 17 o más caracteres. Mira siempre los grupos más largos.
- **Comprueba que la acción se vea.** «Lo agarra del cuello» se tradujo en manos al aire: el sargento mira a la izquierda y la `d` del brazo va espejada, así que para alcanzar a la izquierda hace falta `d` positiva.
- **«Solo asoma la punta»** significa que no debe asomar la madera del fusil: mira la frase, ajusta la posición y vuelve a revisar el fotograma.
- Si el render se cae («Target crashed»), reanúdalo desde los fotogramas que faltan con `FRAMES=lista.json`, dentro de un bucle de reintentos. No vuelvas a empezar.

### 80 v3 · Lo que pidió el usuario tras ver el vídeo (05-12)
- **Duración: si pide 60–70 s, cúmplelo.** El 80 salió de 1:24. Se arregla sin tocar la animación: `acortar80.py` encoge las pausas (0,14 s dentro de la frase y 0,20 s en los cortes), acelera la voz con rubberband conservando los formantes y escribe `tmap80.js`, una tabla de tiempo nuevo a tiempo viejo por plano. El envoltorio `SCN80` pasa a cada plano su tiempo «largo», así que cada acción sigue cayendo en su palabra. En `audio.py`, `A('p04', x)` convierte al tiempo nuevo los efectos escritos en tiempo largo.
- **«La cámara se mueve demasiado lenta»**: los movimientos de cámara van ×1,5 (`CAMK`). Ningún plano puede quedarse con la cámara quieta.
- **Plano «bugueado» que no para de moverse**: nada de bamboleo ni temblor continuo en un punto de vista. Usa un empuje limpio y continuo hacia el objetivo.
- **El casco que asoma se salía del cuadro**: abre el plano hasta que el objeto de la frase y su impacto quepan enteros. Compruébalo en el fotograma del impacto.
- **«Que lo doble él solo, no mágicamente»**: una acción física la hace el personaje con el cuerpo (lo lanza, lo coge, sube la rodilla y empuja con las dos manos), copiando la referencia fotograma a fotograma.
- **Cara de esfuerzo** (copiada de la referencia):
  - Ojos de punto negro y dientes apretados en un cuadrado con rejilla. Nada de sonrisa.
  - SIN ponerse rojo.
  - Lleva la banda marrón de sombra en la cara y gotas de sudor.
- **«No estás viendo cada frame»**: la referencia grabada en bucle tenía el plano del doblado AL FINAL de la grabación. Saca TODOS los fotogramas de la referencia, incluido el final, y haz una hoja de comparación por escena: 5 de la referencia encima de 5 nuestros. Así se ven las diferencias de encuadre (diagonal o frontal, contrapicado, grúa alta) y de acción.
- **«Cada escena que esté mal, cópiala»**: en el 80 se rehicieron como la referencia:
  - p04: dos-planos, luego el muro y luego la esquina vista desde la calle.
  - p07: la mano engancha el espejo y en él aparece el sargento.
  - p12–p15: diagonal a lo largo del muro.
  - p23/p24: contrapicado, y luego un giro que descubre la calle.
  - p27: el vecino de la tumbona, mojado.
  - p29: grúa alta.
- **Para previsualizar**: cargar la página tarda ~2 min. Agrupa muchos tiempos y variables en una sola carga con `shot_m.js` ('VAR=json@t1,t2' …), no un proceso por plano.
- **«Target crashed» siempre en el mismo fotograma (80, p10)** no es mala suerte: ese fotograma es demasiado caro de componer. Era la suma de muchas nubes de polvo con `feGaussianBlur` sobre el WebGL. Ninguna mitad de la capa SVG se caía sola. Usa degradados radiales en vez de desenfoque y libera las geometrías al limpiar la escena (`clearScene`/`clearFront` con `geometry.dispose()`). Para acotarlo, renderiza ese fotograma solo y ve quitando capas (sin fx, sin gl, mitades de la capa fx).
- **Antes de culpar a la escena, mira `df -h /tmp`.** En el 80 v3, la mayoría de las caídas venían del disco lleno: el scratchpad tenía 14 GB de fotogramas viejos y entornos. Además, los fotogramas hechos con el disco casi lleno salieron sin texturas (el muro se veía negro) aunque no fallaron. Borra los fotogramas de versiones anteriores en cuanto ya no hagan falta, y después de cada render busca fotogramas negros o mucho más oscuros que sus vecinos. Usa 1 pestaña (`full 1`) en tandas de 120 fotogramas: con 2 pestañas a la vez, Chromium se cae más.

## 80 · Mapa de fallos del vídeo final que pasó el usuario (05-12-2026) — NO REPETIR
El usuario repasó el vídeo entregado («El soldado con más IQ de la guerra», 67 s) tramo a tramo. Fallos, por tiempo y zona del encuadre:
- **0:02–0:05 y 0:20–0:30, soldados pegados al muro:** cuerpos rígidos y esperas largas en pose recta, sin mover cuerpo ni piernas.
- **0:03–0:15, sargento en el centro del plano:** cambia de aspecto (cara morada ↔ normal con bigote) sin un gag claro que lo justifique, y el plano se alarga. Un cambio de cara tiene que ser un remate, no un vaivén.
- **0:07–0:09 y 0:28–0:30, encuentro de personaje, fusil y borde del muro:** cañón doblado y personajes forzados, pegados o rígidos contra la pared o el cuerpo. Deja aire entre el arma, el cuerpo y los ladrillos, y que el fusil se sujete con una pose natural.
- **0:20–0:47, todo el bloque central:** se cae el ritmo. Situaciones y poses repetidas (la escuadra contra el muro una y otra vez) y cortes lentos. Cada plano debe aportar algo nuevo; si repite, se acorta o se quita.
- **0:32–0:34, sillón rojo y sacos:** elementos sueltos o mal integrados (una mano o detalle flotando junto al sillón, un ladrillo delante de los sacos).
- **0:58, la punta del cañón asomando por la esquina:** encaja de golpe y poco natural. Tiene que deslizarse con suavidad y tocar el borde de los ladrillos de forma creíble.
- **0:59–1:02, la lupa/espejo y la ventana:** bordes de capa poco limpios y un trozo de arma raro cerca de la ventana. Revisa siempre los bordes de los recortes 2D sobre el 3D.
- **1:03–1:06, el cierre:** flojo y alargado, sin remate seco ni bucle. El último golpe va en seco y se corta a negro enseguida (o se engancha con el principio).

### Los 4 controles obligatorios antes de dar por bueno un plano o un guion
1. **Nadie quieto como una estatua más de 1–2 s:** siempre hay movimiento de cuerpo, cambio de peso o reacción (también los secundarios del fondo).
2. **Ningún objeto suelto ni borde raro** en esquinas, manos, armas, ventanas o capas. Mira las manos, los bordes de los recortes y lo que toca la pared, fotograma a fotograma.
3. **Sin tramos muertos ni repeticiones** que estiren el chiste: si dos planos cuentan lo mismo, sobra uno.
4. **Cierre seco** que golpee y conecte rápido con el principio.

## Caras: se copian las de la gorra roja «C» de las referencias (el usuario, 05–06-12-2026)
- El usuario comparó la «rabia» de la referencia con la nuestra: «esto no se parece a esto». Después dio la orden de copiar EXACTAMENTE las caras del personaje de la gorra «C» → `continuidad_facial.md` (regla absoluta).
- Fallos de v1–v3: cejas cortas y planas, ojos pequeños, boca de dientes blanca y diminuta, cara sin la luz azul de abajo y simetría de plantilla.
- **v4 (`caras_ref.js`):**
  - cejas largas y arqueadas, de pincel;
  - pupila en D bajo un párpado ancho;
  - ojo de rabia en almendra;
  - boca de rabia negra con dientes blancos;
  - rasgos ×1,3;
  - azul de cielo abajo (`cieloCara:false` en interiores).
- **Pendiente:** fichas calcadas con asimetrías.

## Caras calcadas: APROBADAS (06-12-2026)
- El usuario: «Muy bien, me gustan mucho esta vez» con el boceto `proyectos/pirata_boceto/boceto_5caras.jpg`.
- A partir de ahora, en todos los personajes pjT se usan las caras calcadas de `caras_calco.js` (`k_*`), no las paramétricas v4. Cada expresión va con su gesto de cuerpo.
- Nunca la de ojo negro (n288).

## Personajes: usar SIEMPRE los aprobados (dic 2026)
- No rehacer los personajes desde cero en otro motor (pasó con el queso: se modelaron muñecos 3D nuevos y el usuario se enfadó).
- Los personajes son los del boceto aprobado: `pjT` + `cuerpos.js` (normal, gordo, flaco, bajito, pera, fortachón) + caras `k_*` de `caras_calco.js` + sombra 0.3.
- En escenas 3D, el decorado va en three.js y los personajes aprobados se meten tal cual (SVG del motor renderizado y animado por pose), no se sustituyen.
- Prueba `pirata_boceto/pj3d_prueba.jpg` (boceto 2D pasado a 3D con textura de frente) RECHAZADA: «así no es». Los personajes del vídeo de referencia tienen cuerpo cilíndrico estrecho (mitad del ancho de la cabeza), chaleco abierto con camisa, fajín con nudo colgando, pantalón azul hasta la rodilla y luz mate. Copiar la construcción del vídeo, no la del boceto plano. Motor de prueba en `engine_3d/pj3d/` (solo cabeza/cara/IK aprovechables).
- **Escenas con decorado 3D (dic 2026, queso): APROBADO el método «personajes del boceto sobre 3D».** Personajes = los del boceto (pjT + cuerpos.js + caras k_*), dibujados en SVG encima de cada fotograma 3D, colocados con la proyección de la cámara (pies en el punto 3D, escala por profundidad). Nada de reconstruirlos en 3D. Proyecto `proyectos/queso_escena/` (bgall.js → fondo 3D + cámara por fotograma; compall.js + anim2d.js → poses por fotograma). Ojo: descartar personajes detrás de la cámara (si no, sombra gigante que oscurece todo) y que nada 3D tape a un personaje (sin atrezo en primer término).

## Escena del queso (dic. 2026): el usuario la dio por MALA. No rehacer; aplicar en lo siguiente
- **Todo rígido y robótico.** Las piernas del pjT son un trazado fijo (`legsRaw`): no doblan rodilla ni tobillo. Al saltar y en el mortal el cuerpo va «de una pieza», y sobre el queso los pies no se mueven. **Antes de otra escena de acción, hay que articular las piernas del pjT**: muslo, espinilla y pie con IK, rodillas que se doblan al agacharse y en el mortal (bolita), y pies que pisan y corrigen sobre la rueda. Hay que mantener el mismo dibujo y el mismo contorno.
- **Animación con arcos y solapamiento**, no senos sumados: anticipación, impulso, recogida, extensión y amortiguación. La cabeza, los brazos y la ropa llegan tarde (follow-through). Cada fotograma cambia, como en la referencia.
- **Cámara tosca.** Hacen falta curvas suaves (ease in/out, spline de posiciones) y ángulos de la referencia: más bajos y más cerca, contrapicado en el salto. Nada de saltos de órbita.
- **Queso poco realista.** Hace falta corteza con textura y desgaste, cara de corte con agujeros, peso al rodar (bamboleo y botes) y polvo o virutas.
- **Caras:**
  - `k_decidido` **NO TIENE BOCA**: no usarla sola o añadirle boca.
  - `k_sorpresa` en el capitán parece **triste** (cejas caídas por fuera). Para sorpresa, las cejas deben ir altas y arqueadas y la boca en «O» redonda. Hay que hacer una cara de sorpresa nueva y comprobarla de cerca antes de usarla.
- Antes de entregar una escena de acción, compararla fotograma a fotograma **con la referencia** (poses clave lado a lado), no solo buscar fallos técnicos.

## 82 · Trinchera y bocetos (06-12-2026)
- Decorado «feo y raro» → estilo de las referencias de trincheras: zigzag, madera naranja con postes redondos, sacos gordos redondos, tarimas, farolillos, tierra con manchas de hierba suaves (colores por vértice, no por cara), amapolas, globos cautivos, pueblo con campanario, humo; toon de 3 tonos + contorno de tinta (casco invertido) + cielo pintado con nubes; ambientes día / atardecer rosa / noche con luna.
- Personajes gigantes: cámara a 5–7 m y personajes de 1,6 m en una trinchera de 2,2 m (como la referencia).
- Bigote y gafas van con la cara: se colocan según los ojos y la boca de CADA cara de calco y se desplazan con la mirada (calcoGeom en chars82.js). Con gafas, usar caras con los ojos separados de las cejas (k_chulo), no k_chulo2.
- Nadie superpuesto ni cortado en el borde: repartir a cada lado de la trinchera (z ±0,5) y a distinta profundidad; un personaje 2D nunca detrás de un objeto 3D (se dibuja encima).
- Piernas: de pie, sin legIK raro; solo la pose B para agacharse.
- Francotirador: al pie del árbol, no subido encima. Fusiles dibujados aparte con ángulo explícito a la altura de la cara.
- Plano de mira: ocultar matas/amapolas/alambre y adelgazar el contorno (con zoom la tinta sale enorme).

## 82 · Animación (06-12-2026)
- **Mano real de los pjT**: NO calcular la mano con ARMS_MIL/sx/sy (salía 350 px más abajo). Medirla con una sonda: un `ACT.PROP` invisible en la mano con d=[0,0], `getCTM()` del elemento, y luego mano = sonda + (L: −d.x, R: +d.x; d.y). Así lo que se sujeta (cabeza, varilla) queda EN la mano (`sc82.js` → `probe()/hand()`).
- La mano L con d.x POSITIVO va hacia FUERA (izquierda de pantalla); R con d.x positivo, también hacia fuera (derecha). Para sujetar algo delante del pecho: L y R con d.x ≈ −170 y `front:1`.
- `CARAS_CALCO` es `const`, no `window.CARAS_CALCO`: comprobar con `typeof`. Por esto `calcoGeom` no encontraba las caras y gafas/bigote usaban posiciones por defecto.
- Parpadeo y labial en caras de calco: variantes numéricas del trazo (boca = subtrayecto más grande entre los más bajos, se estira desde su borde de arriba; ojos = subtrayectos sin otro debajo, se aplastan; las cejas no se tocan).
- Andar HACIA la cámara: sin abrir las piernas a los lados (eso es andar de perfil); cadera que sube y baja, pies que se levantan por turnos, rot ±2° (`walkF`).
- Objeto en un palo sujeto por un personaje que está DELANTE: el personaje lo tapa si el palo es corto. Palo largo (1800) para que la cabeza asome por encima del casco.
- Plano subjetivo desde la trinchera: esconder sacos, postes, revestimiento y alambradas (la cámara queda dentro de ellos).
- **Subtítulos SIEMPRE blancos con borde negro (como en el 80), nunca amarillos** (usuario, 06-12-2026). Una palabra, Inter 900, a 2/3 de la pantalla.
- **Personaje 2D junto a un objeto 3D alto (árbol, poste)**: el 2D siempre se pinta delante, así que si queda encima del tronco parece pegado o «superpuesto». Ponerlo AL LADO (separación lateral > radio del tronco + medio cuerpo) y elegir cámaras desde las que el tronco quede a un lado, nunca detrás de él. Comprobarlo en TODOS los planos donde sale.

### 82 · Duración, pintar y suelo (06-12-2026)
- **Duración 61–70 s SIEMPRE** en YouTube. Si la voz sale larga, acelera los bloques (`TEMPO=1.22 GAP=.14 mk82.py join`) antes de renderizar; nunca entregar 84 s.
- **Lo que dice el guion tiene que pasar en pantalla**: «pintándole la cara» = primer plano del pincel pintando trazo a trazo (`paintFace(face, r)` en chars82.js: ojo, ojo, cejas, boca, con la punta siguiendo el trazo).
- **Disco lleno = fotogramas negros** (la captura falla y el fondo sale negro). Mira `df` antes de un render largo y borra frames viejos.
- **Personaje junto a un árbol 3D**: el pie a la altura real del terreno (imprime `hgt()` en Blender) y con detalles alrededor (nido de sacos, matas, amapolas, ramas caídas). Nada de suelo liso vacío en primer plano.
- **Las acciones las hace el personaje, de cuerpo entero**: nada de manga suelta en primer plano. Para que la mano llegue a un punto (pincel, gorra, cigarro) usa `reach(cam, ch, 'L', x, y)` en el fx (recalcula `pose.L.d` con la inversa `ptInv`).
- **Guerra = barro, sin flores ni matas** en tierra de nadie.
- **Ninguna cara igual más de 2 s**: `vary()` en sc82 alterna cada 1,7 s con una cara parecida (ALT). Las caras de cartón no cambian (están pintadas).
- Si el guion dice «le pone X», se ve una mano poniéndolo, no X apareciendo solo.
- **Contraplano**: si el objeto (cabeza) queda más cerca de cámara que el personaje, su mano queda tapada; dibuja el puño delante en el fx.

### 82 v2 · Sin cortes y caras aprobadas (07-12-2026)
- **Sin cortes de cámara** cuando el usuario lo pide: una sola cámara global (`CM` en sc82.js) hecha de movimientos encadenados (`mv(t1, pos[], look[], fov[], ease)` con Catmull-Rom). Los saltos entre sitios son vuelos por encima del campo; dentro de la mira, cierre del iris (no corte).
- **Comprobar la trayectoria con un script** (`tcam.js`): distancia > 0,5 m a farolas y cajas (dentro de una farola el fondo sale amarillo entero) y que la curva no atraviese paredes de la trinchera (Catmull-Rom se pasa de largo: añadir puntos intermedios).
- **Solo las caras aprobadas**: k_chulo, k_contento, k_rabia, k_sorpresa; k_esfuerzo solo haciendo fuerza y nunca hablando. Nunca k_decidido (no tiene boca) ni k_chulo2. Si una cara nueva no gusta, ofrecer variantes del trazo aprobado.
- **Ninguna cara igual más de 2 s, comprobado con script** (`tfaces.js`): `varyFace()` alterna con otra cara aprobada (chulo↔contento, rabia→sorpresa, sorpresa→chulo) a los 1,7 s de cada tramo.
- **Mira telescópica**: la retícula centrada en pantalla = punto al que mira la cámara; fijar el `look` en la cabeza (`headC(t)`) y hacer el zoom con fov = 2·atan(alto/dist). Así la cruz está en la cabeza antes del disparo.
- **Fusil**: anclar por la culata (`gunB`), no por el centro; si no, la culata cruza el cuerpo.
- Personajes a menos de 1,6 m de la cámara se desvanecen (si no, la cámara «entra» en la cabeza en los subjetivos).
- **Personajes en movimiento constante** (usuario, 07-12-2026): `idle()` en sc82 suma a TODOS respiración, balanceo, cabeceo y miradas que cambian cada ~1,5 s; se aplica ANTES de los fx para que lo que sujetan siga en la mano. Medir con `checks/tmove_all.js` (tramos sin movimiento claro): objetivo < 1,5 s.
- **Cámara continua: medir los giros por fotograma** (> 12–15° en un fotograma parece un corte). Los regresos largos con media vuelta: `fly()` (gira solo en horizontal), nunca Catmull-Rom del punto de mira (se va bajo tierra y la cámara mira al suelo). Suavizado temporal ±0,16 s, pero NUNCA en el disparo/bala (adelanta el plano y corta al personaje).
- Objetos 2D de un personaje que queda DETRÁS de la cámara (fusil del francotirador) salen reflejados en el cielo: dibujarlos solo si están delante (producto escalar con la dirección de la cámara).
- Destellos a pantalla completa fuera del recorte de los fx (si no, sale una franja).

### 82 · Sonido de cámara y música (12-2026)
- **Ningún sonido en los movimientos de cámara**: los soplos de cada vuelo y las rampas de ruido de la mira el usuario los oye «como engranajes». Las pinceladas repetidas (cada 0,3 s) suenan a carraca: máximo 2–3 s.
- **Música estilo referencias** (`archivoraro_archivo/referencias/musica_ref_analisis.md`): celesta y marimba agudas, casi sin graves (< 15 %), sin caja ni marcha, nivel constante ~11–12 dB bajo la voz (cama a `vr*.25`, ducking solo 0,3). Receta en `proyectos/82_cabezas_carton/video/audio82.py` (`music2`).

### 82 · Cambios de cara animados y logo del canal (12-2026)
- **Nunca cambiar la cara de golpe** (usuario: «es como un PNG que cambia, muy robótico»). La cara pasa a la nueva en ~0,3 s pieza a pieza: la boca se dobla, las cejas se mueven, los ojos se cierran o abren, los dientes encogen y crecen. Motor: `MORPH` en `proyectos/82_cabezas_carton/video/caras82.js` (separa la cara de calco en boca+huecos, ojos y cejas; remuestrea a 56 puntos, alinea e interpola) + `morphFace()`/`facesAt()` en `sc82.js` (busca hacia atrás fotograma a fotograma la cara anterior) + `faceFrom/faceU` en `PJ82` de `comp82.html`. Prueba: `checks/tmorph.js` (lista de cambios) y `checks/tmorph2.js` (hoja de todas las parejas).
- **Logo del canal** (`archivoraro_archivo/proyectos/logo/logo_oficial_perfil.png`: carpeta amarilla con ojo + «ARCHIVO RARO» sobre negro).
  - En cascos/gorras: **solo la carpeta con el ojo**, grande (≈45 % del ancho de la cúpula), recta, centrada, con contorno y luz; sin fondo ni óvalo, sin letras.
  - Bandera: tela de verdad (trama, dobladillo, anillas, cuerda, ondas que viajan al extremo libre, caída por peso), fondo negro del logo con la carpeta y el nombre. Mástil grueso y proporcionado (~2,7 m, radio 5–6,5 cm para una bandera de 1,5×1 m). De noche, una luz cálida cerca para que se lea.
- **Mástiles y postes verticales: rectos EN PANTALLA** (usuario: «está inclinado»). Con la cámara mirando arriba o abajo, la perspectiva inclina las verticales cerca del borde; `uprightFlag()` en `scene82.js` gira el mástil sobre su base alrededor del eje de la cámara (Newton, 5 iteraciones) hasta que base y punta quedan en la misma x. Comprobar con `checks/tflag.js` (debe dar < 0,5° en todos los fotogramas donde se ve). Mástil de bandera ALTO (~4 m sobre el suelo), no a la altura de la gente.

### 82 · Hablar, pincel y enfado (07-12-2026)
- **Hablar como en las referencias:** durante TODA la frase la boca del gesto se cambia por un óvalo negro pequeño (del tamaño de un ojo) que cambia de tamaño cada ~0,08 s (raya, óvalo, O, O grande). Ojos y cejas se quedan con su gesto; al acabar la frase vuelve la boca del gesto. Nada de boca ancha en «D» ni dientes al hablar.
- **Objetos en la mano (pincel, etc.):** pequeños y finos, en la mano del brazo del personaje. Nunca un palo gordo que parezca otro brazo.
- **Enfado fuerte:** cara morada (mezcla gradual), venita roja en cruz que late y vapor que sube por los lados de la cabeza, más un temblor leve al gritar.
- **Plano fijo largo = aburrido:** en una conversación, cambiar de plano cada 1–2 s (acercarse a quien grita, contrapicado, primeros planos de lo que se hace con las manos) y que los personajes se muevan (pasos hacia el otro). La cámara nunca dentro de paredes (fondo negro).
- **Accesorios de la cara (bigote, gafas) que «bailan»:** se colocaban con la geometría de la cara TEMPORAL (`__m`) de la transformación/habla, guardada en caché la primera vez → saltaban de sitio. Siempre con la geometría de la cara real (`CARAS_CALCO.__mf`). Revisar fotogramas SEGUIDOS (1/30 s), no sueltos.
- No usar [whispers] en los guiones de ElevenLabs: al usuario le quedan mal los susurros (07-12-2026).
- (07-12-2026, 82) **Mezcla de caras rota**: el cambio animado de cara (faceFrom/faceU) mezcla los trazos pieza a pieza; entre caras con distinto número de piezas (p. ej. rabia → sorpresa con ojos saltones) sale un ojo en aro y otro a medias. Solo se mezclan caras con las mismas piezas; si no, cambio directo. Y la alternancia «ninguna cara más de 2 s» nunca cambia de emoción (rabia ↔ rabia2, no rabia ↔ sorpresa).
- (07-12-2026, 82) **Cara rota al hablar**: la boca de hablar rehacía la cara con 5 piezas (boca, 2 ojos, 2 cejas); en las caras con ojos saltones (aro + pupila + brillo) o gota de sudor salía un solo ojo negro. En esas caras, al hablar solo se cambia la boca y el resto se deja igual (`caras82.js`, `talkOnly`). Revisa siempre de cerca una cara nueva hablando.
- (07-12-2026, 82) **Suavizado de cámara y cortes**: el suavizado temporal mezcla posiciones a los dos lados de un corte seco (sale un plano intermedio dentro de una pared o pegado a un personaje, que se vuelve transparente). Cada corte va en `CUTS` y no se suaviza a través de él. En planos que siguen un objeto (vértigo), sin suavizado.

## No cambiar planos que el usuario ya ha visto sin preguntar (82, dic-2026)
- En la revisión final del 82 cambié por mi cuenta los vuelos de cámara (intro, «mientras», «sonríe») por cortes secos y movi el primer plano del sargento. Al usuario le gustaba la cámara de antes y se enfadó.
- Regla: en la revisión final solo se arreglan fallos claros (cortes de cabeza, fantasmas, caras rotas). Si un plano «podría estar mejor» (vuelo por el campo, otro encuadre), **pregunta antes** y enseña el antes/después; no lo cambies tú.

## Proceso para no repetir fallos (dic-2026, el usuario lo pidió tras el 82)
1. **Fotos de todos los planos antes del render**; lo que el usuario aprueba queda bloqueado. Cambiarlo = preguntar con antes/después.
2. **Comprobador** sin errores antes de cada entrega, y `--aprobada` contra la última versión que vio.
3. **Siempre TRES archivos**: `_VER.mp4` ligero (se ve en el móvil), `_SUBIR.mp4` (≈35 MB) y el completo (ver punto 7).
4. **Fotogramas en un sitio que sobreviva a un reinicio** (`<proyecto>/frames` o el scratchpad, NO `/dev/shm`): en el 82 se borraron al reiniciarse el contenedor.
5. **Siempre en español**, también los mensajes cortos.
6. **Lógica física, que el usuario ve enseguida** (82, no se arregló a petición suya, pero no se repite): la cabeza de cartón volaba con el jefe enfadado porque la mano que la sujetaba quedaba tapada; la varilla entraba por otro agujero en vez de por la nuca; personajes que flotaban (el jefe al ir a disparar, el sargento sobre la caja al meter la varilla). Marca manos, objetos sujetos, varillas, agujeros y escena (`SKILL.md` 4b) y el comprobador lo detecta. Al subir a alguien a una caja dibujada en 2D, sus pies deben tocar la cara de arriba de la caja EN PANTALLA, no solo en 3D.
7. **El archivo para subir también tiene que abrirse en el móvil**: el de 75 MB no le cargaba ni para subirlo. Entrega `_SUBIR.mp4` a 1080×1920 con `-crf 23 -maxrate 4M` (≈35 MB) además del `_VER.mp4`.

### 83 · Reparto nuevo con los personajes de siempre (09-12-2026)
- **Se volvió a usar k_decidido y k_chulo2 y el usuario se enfadó** («te dije que las eliminaras»). Antes de elegir caras, mirar esta lista: SOLO k_chulo, k_contento, k_rabia, k_sorpresa (+ k_esfuerzo haciendo fuerza). Tampoco k_deadpan, k_abiertos, k_rabia2, k_sorpresa2. comp83.html avisa con «CARA PROHIBIDA» en consola.
- **No cambiar el color de las caras**: ni `skin` ni `brow` por personaje (brow pinta los rasgos de la cara de calco: salían marrones/dorados). Piel y rasgos, los de siempre.
- «Personajes nuevos» = MISMO estilo (pjT 2D), gente distinta: altura (H), complexión (tipo + medidas), ropa, casco y detalles (barba, pecas, gafas, monóculo). No inventar otro tipo de personaje (los muñecos 3D de char83.js se descartaron).

## 83 · Tanque: planos y fluidez
- No meter la cámara pegada a las cadenas/máquina: el usuario quiere ver el vehículo entero (planos medios y generales).
- La fluidez es prioridad: cámaras suaves, movimiento continuo, nada que dé tirones.

### 83 · Gafas descolocadas (09-12-2026)
- El usuario vio las gafas mal: `calcoGeom` da el ojo de «k_sorpresa» (círculo grande) en su parte de abajo, así que las gafas quedaban bajas y más pequeñas que el ojo, y las del ciego eran dos manchas sin montura.
- Arreglo: `eyeGeom(f)` + `gafas83()` en `83_tanque_cadenas/three/chars83_2d.js` (centro real del ojo redondo, lente = radio del ojo + 26, puente y patillas cortas). Comprobar SIEMPRE las gafas con TODAS las caras del reparto, de cerca, antes de los bocetos.

## 83 · Agachados que flotan
- legIK hip +150 con kneeOut .55 deja el cuerpo «colgado» sobre unas patas larguísimas. Para agacharse: hip +60–80, kneeOut ~.8, lean ≤ 12.

## 83 · Manos arriba que no se ven
- Pose `d` = mano respecto al hombro (d[0]>0 = hacia fuera en los dos brazos; no cambiar el signo por lado ni por flip). El brazo mide ~570: si la mano está más lejos se dibuja recto.
- Sin `front:1` el brazo va DETRÁS de la cabeza enorme y desaparece. Rendición que se lee: `d=[420,-800]`, `front:1`, brazos en V.
- Revisar en el vídeo el momento de la acción, no solo el fotograma clave del boceto (P20 salió sin manos arriba en el render del PC).

## 83 · Opinión del usuario del render sin voz (09-12-2026): «muy cutre y soso todo»
1. **Todo eran cortes** (había 20). Máximo 2 por vídeo; la cámara se mueve entre planos DENTRO del mismo sitio (los vuelos largos de la v9 también fallaron).
2. **Personajes casi quietos**: la respiración y las miradas de `life()` no se notan en el móvil. Hacen falta acciones grandes y continuas: andar, señalar, agarrar, saltar del susto, agacharse, correr, encogerse.
3. **Andar malísimo, flotan por el suelo, robótico**: el pie que apoya tiene que quedarse CLAVADO en el suelo mientras el cuerpo avanza (velocidad del paso = velocidad del cuerpo), con bote del cuerpo, balanceo de brazos opuesto y peso. Comprobarlo en fotogramas seguidos.
4. **Sin gancho visual**: el primer segundo tiene que ser lo más espectacular del vídeo, y con el PROTAGONISTA haciendo lo absurdo (el tanque solo tampoco valió).
5. **Duró 1:34**: los tiempos provisionales eran demasiado lentos. Siempre 61–70 s.
6. **Colores del tanque sin atractivo**: verde oliva apagado. Más saturado, con brillos, luz de borde cálida y cadenas metálicas que brillen.
7. **Retención visual floja**: cada 2–3 s algo nuevo en pantalla.
8. **El usuario insistió (09-12-2026):** lo que dice el guion tiene que pasar visualmente casi siempre; la cara cambia cada poco tiempo; personajes siempre haciendo algo y **nunca quietos más de 1 s**.

## 83 · Herramientas del 83 (09-12-2026) — ⚠️ el 83 acabó en «basura»: usar SOLO walk2 (con la corrección por ángulo de cámara), encuadre83 y quieto83 (para DETECTAR huecos). La capa automática de gestos `busy` y los vuelos largos NO se usan
- **Andar con pies clavados** (`proyectos/83_tanque_cadenas/three/clip83.py`, `walk2(dist, sgn)`): la fase del paso sale de los METROS andados, no del tiempo; el pie de apoyo retrocede respecto al cuerpo justo lo que avanza el cuerpo (queda quieto en el suelo), el otro va por el aire; bote del cuerpo, peso al pie de apoyo y brazos al contrario. De frente, paso corto (STEP ≈ 200 de 2000) o las piernas se cruzan en X.
- **Cámara que gira alrededor de los personajes** (`cam_p02`; con mesura: 8 s girando alrededor de los mismos dos se hizo repetitivo): mira siempre al centro del grupo y las claves son (azimut, distancia, altura). Así nadie se sale del plano. `encuadre83.py` calcula sin renderizar dónde cae cada cabeza (|x| > 0,75 = borde/fuera).
- **`quieto83.py`**: por personaje, ventanas de 1 s sin cambio claro de pose ni de cara → QUIETO. Objetivo 0 antes de renderizar. Gestos pequeños (balanceo de 3–5 px) cuentan como quieto: en el móvil no se ven.
- **Brazos invisibles**: (1) si otro personaje está más cerca de la cámara, tapa la mano que le agarra → el que hace el gesto va delante; (2) con `flip` el brazo R/L cambia de lado y en el sargento desaparecían → mejor sin flip y elegir el brazo del lado correcto; (3) brazos finos oscuros sobre uniforme y tanque oscuros no se leen → `armW: 40` y manos `hs` ≤ 1,2 (a 1,7 el usuario las vio grandes).
- **Alambrada entre cámara y personajes** (x = -10 en el 83): la cámara va del mismo lado que ellos.

## 83 · «¿Por qué las manos tienen dedos?» (10-12-2026)
- En el estilo de soldados pjT las manos son **bolas de tinta SIN DEDOS** y de tamaño normal (`hs` máximo 1,2: a 1,7 el usuario las vio grandes) (estilo3d.md). NUNCA `hand: "open"` (dibuja dedos, y con `hs` grande se notan muchísimo). Usa siempre `"fist"`; `video83v9.py` lo fuerza al final de `frame()`.

## 83 · «Andaban fatal, parecían robots» (10-12-2026)
- Causas: (1) el andar viejo `walkF` arrastraba los pies (patinaban/flotaban); (2) el dibujo es PLANO: si el personaje anda hacia la cámara y el paso se dibuja hacia los lados, las piernas se cruzan en X.
- Arreglo (video83v9.py): `walk2` (pie de apoyo clavado al suelo, el paso depende de los metros andados, cabeceo, peso de un pie a otro, brazos al contrario) + al final de `frame()` el paso se multiplica por el ángulo entre la dirección de marcha (`wdir`) y la cámara: de lado → zancadas; de frente → pasos en el sitio levantando los pies con las rodillas abiertas; y siempre hacia donde avanza (nunca hacia atrás).
- Comprobar SIEMPRE el andar con una tira de 8–16 fotogramas seguidos antes de entregar.

## 83 · ABANDONADO por el usuario: «una completa basura» (10-12-2026) — NO REPETIR NADA DE ESTO
1. **Gancho**: un tanque feo moviéndose no engancha. El gancho tiene que enseñar AL PROTAGONISTA HACIENDO LO ABSURDO (aquí: alguien colgando las cadenas). Primer segundo = personaje + acción rara, nunca un objeto solo.
2. **Subtítulos**: SIEMPRE, también en los renders de prueba sin voz (con tiempos provisionales). Un render sin subtítulos se ve roto.
3. **Movimientos robóticos y repetitivos**: los gestos en bucle (busy cada ~1 s con la misma lista) y los vaivenes con senos se notan enseguida. Cada gesto tiene que tener un MOTIVO en la frase (acting dirigido plano a plano), con anticipación, exceso y asentamiento; nada de bucles automáticos.
4. **Escenas básicas sin detalles**: campo vacío y hierba no bastan. Cada plano necesita algo que llame la atención (objetos, humo, gente al fondo, atrezo de época, primer término).
5. **Poco protagonismo de los personajes**: el titiritero (82) era casi todo CARAS en primer plano. El tanque y el campo tienen que ser fondo; los personajes, siempre grandes y reaccionando.
6. **Malas transiciones**: los vuelos de cámara entre sitios lejanos (con objetos que saltan de posición) quedan peor que un corte. Mejor transiciones cortas y motivadas (barrido a un personaje, objeto que tapa, seguir una acción) dentro del mismo sitio.
7. Lección general: no enseñar NADA hasta que yo mismo lo haya visto EN MOVIMIENTO y compararlo con el 82 lado a lado. Hojas de fotogramas sueltos no detectan lo robótico ni lo aburrido.

## 111 · LAS BOTELLAS (02-01-2027): lo aprendido
1. **Objetos transparentes:** si la voz dice «vacía», el cristal es INCOLORO y se ve el fondo a través; lo único con color de cerveza es la última gota. En ámbar parece llena.
2. **Lluvia de objetos:** nunca en filas. Posición, giro, tamaño y velocidad distintos para cada uno, y 4–6 enormes rozando la cámara.
3. **Lo que nombra la voz se ve aunque dure medio segundo:** «nos hunden los barcos» pasó de ser solo una cara gritando a verse el barco hundiéndose (viaje sin corte de 1,2 s). Fue lo que más subió el gancho.
4. **Pasar de un sitio a otro sin cortar:** un objeto de la historia llena el cuadro (la etiqueta de la botella) y detrás ya es el otro sitio. El objeto tiene que ser el modelo 3D bueno, no un dibujo plano.
5. **Cara aplastada contra algo:** solo mientras toca; al despegarse recupera la forma en 3 fotogramas con un rebote.
6. **Objetos que se cogen del suelo:** mismo tamaño en el suelo y en la mano, tumbados de verdad (no apoyados en el cuello) y con la sombra pegada.
7. **Render:** se pinta a calidad completa por trozos ya aprobados mientras se acaban los demás; nunca más de 4 navegadores en la máquina de 16 GB. El motor solo repinta si cambian los DATOS del fotograma: si cambia el dibujo (.js), borrar los fotogramas.
8. **GitHub no admite archivos de más de 100 MB:** el completo va a 11 Mb/s como mucho (≈90 MB por minuto).
