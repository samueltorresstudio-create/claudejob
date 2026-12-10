> **24-11-2026 · Nivel a alcanzar**: ver `archivoraro_archivo/referencias/shorts_2026-11-24/ANALISIS.md` (expresión nueva casi en cada palabra, 60 % primeros planos, efectos exagerados, decorados texturizados con niebla y rayos de luz, menos paseos). **Texto escrito en objetos del decorado: SÍ** (calendario, cartel, tele, carrete; en español, 2–4 por vídeo); rótulos flotantes encima del vídeo: NO.

# ESTILO 3D: el estilo por defecto del canal desde noviembre de 2026

**Cuándo:** todos los vídeos nuevos, salvo que el usuario pida otra cosa. Los sucesos reales de una parte siguen usando `sucesos.md`. El motor SVG antiguo (`engine/`) queda solo para retocar vídeos o series que ya estaban hechos con él.

**Qué es:**
- Un **mundo en 3D** hecho con three.js dentro del propio render: decorados, objetos, luz y cámara.
- Encima, **personajes 2D muy simples**: cabeza redonda blanca, cuerpo en forma de judía, brazos y piernas de palo.

El usuario lo eligió a partir de dos vídeos de referencia («este estilo me encanta muchísimo, es todo 3D menos los personajes»). **Úsalos solo como base del estilo, nunca copies sus personajes ni sus diseños.** Los nuestros llevan el sello del canal: logo «AR», el 7, etc.

Referencias aprobadas:
- `example/gravedad_3d/personajes.jpg` (Dani e Iker, de día y de noche);
- `example/gravedad_3d/peinados.jpg`;
- `example/gravedad_3d/scenes_p.js` (escena completa de ejemplo).

## Motor

```bash
bash <skill>/scripts/new_3d.sh "$WS" 57_nombre        # copia engine_3d/
# script.json igual que siempre (sc, say, cap con |y |p |b |g, pause, cut). Sin hud: este estilo no lleva HUD.
python3 -I ../tools/sync_voice.py . voz.mp3 && python3 -I ../tools/check_sync.py .
cp scenes_p.js scenes.js                               # aquí no hace falta concatenar props/cast
node render.js preview 1,4,8,…                         # revisión (≈1–2 s por fotograma)
node render.js full 4 → audio.py --voice → finish.py   # igual que siempre (sin GRAIN)
```

| archivo | qué hace |
|---|---|
| `world3d.js` (`W2`) | Mundo 3D: cancha urbana con edificios de ladrillo y ventanas, valla, bancos, farolas, árboles, nubes, balón y objetos que flotan. |
| `stick.js` | Personajes 2D: `stick(o)` y `stickAt(o, pies, cabeza, W2, {blur, light})`. |
| `hair.js` | Peinados: `hair2: 'tupe' \| 'messy' \| 'side' \| 'curly' \| 'capHair'`. |
| `core3d.js` | Línea de tiempo según la voz, subtítulo de una palabra, destello en cada corte, viñeta y corte a negro. |
| `util3d.js` | Ayudas: `V3`, `L3`, `P`, `prog`, `eOut`, `motes`, `ring`, `puff`, `burstLines`. |

### Detalle de `world3d.js`

- **Técnica:** materiales con textura pintada en canvas, sol con sombras suaves, niebla, brillo (*bloom*) y desenfoque de fondo (`BokehPass`).
- **Contorno negro en el 3D:** casco invertido con grosor constante en pantalla (`inkM`).
- **Noche:** `setNight(true)` enciende ventanas y neones, pone luces de colores, cielo con estrellas y más brillo.
- **Detalle v2 (nov. 2026, pedido «escenarios más detallados»):** mural de grafiti «ARCHIVO RARO» en la fachada del fondo, carteles en la valla (torneo 3x3, fiesta del barrio, se busca perro, no balón de noche), letrero «PISTA MUNICIPAL», marcador 21-19 con reloj, fuente, papeleras con bolsa, conos, carro de balones, bici apoyada en la valla, monopatín, mochila en el banco, chaqueta en la valla, charcos que reflejan, alcantarilla, rayuela y sol de tiza, hojas secas en las esquinas, palomas, aires acondicionados, tendederos con ropa, antenas parabólicas, tiendas en el bajo con toldo y rótulo (BAR PACO, FRUTERÍA, KIOSCO), coche amarillo aparcado y máquina de bebidas. Hoja: `archivoraro_archivo/proyectos/escenarios_detalle/cancha_detalle.jpg`. **No pongas escaleras de incendios con cajas finas: el contorno negro (`inkM`) las convierte en bloques negros.** Cada sitio nuevo (`world_*.js`) debe llevar este nivel de relleno.
- **API:** `setCam(pos, look, fov, distFoco, apertura)`, `render()`, `proj(punto)` (punto 3D → pantalla, con `ppm` = píxeles por metro), `floaters(g)`, `setNet(t, lift)`, `BALL`.
- **Otros sitios:** para una historia en otro lugar (casa, colegio, cárcel, bosque…), crea su `world3d_<sitio>.js` con el mismo patrón:
  - textura pintada, objetos con volumen, paleta de color propia;
  - **llénalo de cosas:** carteles, estanterías, plantas, cuadros, lámparas.
- Guarda cada sitio en `engine_3d/` para reutilizarlo.

### Cada escena

1. Mueve el mundo (objetos, balón, flotantes).
2. Coloca la cámara: `W2.setCam(...)`.
3. Llama a `W2.render()`.
4. Devuelve el SVG de los personajes y los efectos.

Detalles:
- **Personajes:** se anclan con dos puntos 3D, los pies y el centro de la cabeza. `stickAt` calcula escala, giro y sombra en el suelo según el sol.
- **Orden:** dibuja primero el que está más lejos (`W2.proj(p).d`).
- **Desenfoque:** a los personajes fuera de foco pásales `{blur: 4–8}`.

## Personajes (lo que el usuario pidió, punto por punto)

Feedback que llevó a este diseño:
- Al primer intento le dije «personajes 3D». Respuesta: «no me gustan nada».
- A los cabezones 3D: «muy infantil, no lo hagas tan bebé».
- A las cabezas deformes: «quiero que sea redonda la cabeza».
- A la ropa con costuras: «están fatal».

Por eso:
- **Cabeza: un círculo perfecto blanco** con contorno grueso (`#1b1720`, ~10) y un sombreado suave en el lado de la sombra. Sin orejas y sin nariz.
- **Caras: pocas y muy claras**, las mismas que la referencia. Opciones en `face` y `mouth`:

  | expresión | `face` + `mouth` |
  |---|---|
  | chulo / normal (párpado pesado, medio disco negro) | `smug` + `smirk` |
  | neutro | `open` |
  | susto | `wide` (ojo redondo blanco con pupila de punto) + `grin` (dientes en rejilla) u `o` |
  | dormido | `closed` |
  | risa | `happy` + `laugh` |
  | grito | `open` |
  | enfado | `angry` |

  - Cejas gruesas cortas: `brows` (−1..1) y `browTilt`.
  - Gota de sudor: `sweat`.
  - Mirada: `look:[dx,dy]`.
- **Cuerpo = la prenda.** La judía entera es del color de la ropa, con volumen (degradado claro arriba a la izquierda, oscuro abajo a la derecha). Brazos y piernas son palos curvos (`armL/armR:[hombro,codo]`, `legL/legR:[cadera,rodilla]`, en grados). Las manos son óvalos negros.
- **Ropa: solo 2–3 detalles gruesos que se lean al instante**, nunca costuras ni bolsillos pequeños:
  - `outfit:'tee'`: cuello, `number`, y `strap` (correa cruzada con hebilla).
  - `outfit:'hood'`: capucha al cuello, cordones, bolsillo y bajo de canalé.
  - `outfit:'military'`: camuflaje, bolsillos con tapa, cinturón, cinta con el nombre (`nameTape`), pasadores (`medals`). Se combina con `hat:'helmet'` y `hair2:'buzz'`.
  - `outfit:'chef'`: chaquetilla cruzada con botones, pañuelo rojo y delantal (`apron`). Se combina con `hat:'toque'` y `prop:'pan'|'spoon'`.
  - `outfit:'cardigan'`: chaqueta de punto abierta con botones y bolsillos, camisa con cuello (`shirt`). Se combina con `hair2:'bald'`, `glasses`, `mustache`, `browCol` (cejas blancas), `wrinkles`, `cane`, `lean:4`.
  - Otros complementos: `hat:'beret'`.
  - `outfit:'cleaner'` (limpiadora, nov. 2026): uniforme de color con cuello blanco redondo, botones, delantal blanco con cinta rosa y bolsillo, cinta con el nombre (`nameTape`), bayeta opcional (`rag`). Se combina con `hat:'kerchief'` (pañuelo de lunares con lazo, `hatCol`), `gloves:'#ffd34a'` (manos con guantes de color) y `prop:'mop'` (fregona).
  - `outfit:'king'` (rey): manto rojo abierto con borde de armiño, jubón dorado, banda cruzada (`sash`), medalla y cinturón de oro con gema. Se combina con `cape` (capa por detrás con armiño abajo), `hat:'crown'` (corona con gemas), `beard` + `mustache` + `browCol` blancos y `prop:'scepter'`.
  - **Mezcla con el «estilo palo v1»** (prueba, 11-11-2026): `rich:true` añade el detalle extra de aquellos bocetos sin perder la cabeza redonda ni las caras: militar con cartucheras, tirantes, gafas en el casco y `prop:'radio'`; limpiadora con volante y spray en el delantal; rey con cuello de armiño y cruz en la corona. Más: `legLen:1.18` (piernas más largas, sube la cabeza a 1,84 m en `stickAt`), `bun` (moño detrás del pañuelo, color), `earrings` (pendientes). Hoja: `archivoraro_archivo/proyectos/bocetos_mezcla/mezcla.jpg`.
  - `eyeStyle:'palo'`: ojos del palo v1 (párpado largo y ojo en D pequeño debajo; susto con ojo blanco más grande). Pedido por el usuario para la mezcla: «deja los ojos de palo 1». Hoja: `bocetos_mezcla/mezcla2.jpg`.
  - Ejemplo de los tres (militar, limpiadora, rey) en `archivoraro_archivo/proyectos/bocetos_militar_limpiadora_rey/sheet.jpg`.
  - Ejemplo de los tres en `example/gravedad_3d/oficios.jpg`.
  - **Nuevas prendas, con el mismo criterio:**
    - cuello en V con camisa y corbata para oficinistas y jefes;
    - chaleco con pajarita;
    - uniforme con placa y gorra;
    - fajín cruzado para reyes y emperadores;
    - rayas horizontales para marineros;
    - armadura con placas;
    - correa de cámara o bolso.
  - Complementos que dicen quién es: corona, gorra con logo, gafas redondas, bigote, llaves, cámara.
- **Pelo (`hair.js`): mechones con forma.**
  - Lleva volumen detrás de la cabeza, 3–4 líneas de mechón, un brillo y una sombrita del flequillo en la frente.
  - **Ningún flequillo puede tapar las cejas.**
  - Cada personaje con un peinado distinto, para que se distinga por la silueta.
- **Siluetas distintas:** `belly` (más ancho) y alturas distintas. Los niños se hacen con menos altura entre pies y cabeza en `stickAt`.
- **Luz del sitio sobre el personaje** (lo que más se notó en la referencia):
  - Se activa con `W2.charLight = {tint, k, rim, rimA, rimX, rimY}`.
  - De día: `{tint:'#ffe2bd', k:.14, rim:'#fff6e6', rimA:.5}`.
  - De noche con neón: `{tint:'#8f80ff', k:.38, rim:'#ff5ad0', rimA:.85}`.
  - El brillo de contorno queda **por dentro** de la línea negra; si se sale, emborrona el contorno.
- **Personajes fijos:**
  - **Dani:** camiseta naranja con el 7, correa azul marino, tupé, deportivas con suela roja.
  - **Iker:** sudadera verde con capucha, gorra azul «AR», más ancho.
  - Defínelos al principio del `scenes_p.js` (ver ejemplo).

## Mundo, cámara y montaje (de las referencias)

- **Escenarios llenos de objetos.** Un color de acento por historia (rosa en la cárcel, rojo en el cañón, neón de noche).
- **MÁXIMO 2 CORTES POR VÍDEO (regla del usuario). Todo lo demás, la cámara VIAJA de un plano al siguiente DENTRO DEL MISMO SITIO (giro, alejarse y acercarse, seguir una acción; nada de vuelos largos entre sitios lejanos, 83). Cámara siempre en movimiento; dentro de ese viaje caben:**
  - picados, contrapicados, cenitales y planos subjetivos;
  - por encima del hombro;
  - **primerísimos planos de objetos** (el botón, el rasca, la tarjeta, la bala).
- **Efectos 2D encima del 3D:** astillas, grietas, humo (`puff`), ondas (`ring`), líneas rojas de tensión (`burstLines`), destello, polvo en la luz (`motes`) y desenfoque de movimiento en los vuelos rápidos.
- **Subtítulos:** **una sola palabra** en el centro (y ≈ 880), blanca, gruesa, con borde oscuro y un pequeño salto al aparecer. Las palabras clave van en color con `|y |p |b |g`. Sin HUD ni lista de reglas: si hace falta un dato, va como objeto o cartel dentro del 3D.
- **Primer fotograma con acción y el personaje en cámara** (nivel.md §1, sigue valiendo).

## Velocidad (medida en esta máquina, sin tarjeta gráfica)

| configuración | por fotograma |
|---|---|
| con oclusión ambiental (GTAO) | 3,2 s, demasiado lento |
| **por defecto: sin GTAO, con desenfoque y brillo** | **≈1,1–1,8 s → render de 87 s en ~50–70 min con 4 procesos** |

Si el usuario pregunta cuánto tarda:
- 2–3 h por vídeo cuando hay que construir un sitio nuevo;
- 1,5–2 h si el sitio ya existe.

## Proceso con el usuario

- Personajes o sitio nuevos: **enséñale fotos primero** (hoja de personajes o un par de planos) antes de renderizar vídeo. Si pide fotos, **no hagas vídeo**.
- Antes de enviar, revisa la hoja de fotogramas con lupa:
  - que no haya objetos fuera de sitio (el error del coche dentro de la cancha);
  - personajes cortados, cámaras dentro de objetos;
  - rótulos o subtítulos tapando caras.

## Sitios y animales ya hechos

- `world_rio.js`: el **río Magdalena** con la misma API que `W2`.
  - Incluye: agua animada con brillos y espuma en la orilla, orillas de barro y hierba, selva, palmeras, ceibas, palafitos de colores, muelle, canoas (`W2.HERO`, `W2.canoe()`), jacintos de agua, garzas y montañas.
  - Más funciones: `setTime(t)` anima el agua, `mid(z)` da el centro del río, `RW` es su semianchura y `hgt(x,z)` la altura del terreno.
- `hippo.js`:
  - `hippo2(o)`: hipopótamo de frente. Estilos `'A'` (simpático) y `'B'` (salvaje); opciones `open`, `turn`, `look`, `ear`, `wet`, `blink`.
  - `hippoAt(o, pies, cabeza, W2, {water: y})`: lo ancla en el 3D y lo recorta por la línea del agua, con ondas.
- `stick.js`:
  - Nuevas opciones: `hat:'vueltiao'`, `outfit:'shirt'` (camisa con pañuelo `scarf`), `bag` (carriel cruzado), `prop:'paddle'`.
  - Ciclo de paso fluido: `walkPose(fase)` con `lift`, `bob` y `lean`. Opciones `turn` (−1..1, tres cuartos) y `view:'back'`.

## Ejemplo completo: `example/hipopotamos_3d/` (curiosidad real, nov. 2026)

Primer vídeo con la **fórmula viral** de `ideas.md` y el río 3D. Sirve de plantilla para el resto de curiosidades:
- un plano por frase;
- los cuatro hipopótamos que andan;
- multitud en el agua (`crowd`) y contador animado;
- tarjeta 2D comparativa (ÁFRICA → COLOMBIA, con tachones);
- canoa con `hullFront`;
- bostezo con salpicadura;
- sello «ESPECIE INVASORA»;
- final en bucle con el «4».

Música: cumbia ligera, no suspense (este formato es «curiosidad divertida»).

### Encuadre en vertical (errores que hubo que corregir en la revisión)

- En vertical, el ancho visible es pequeño: a 10 m con fov 40 solo caben unos 4 m. **Grupos de personajes: sepáralos en profundidad Y de lado**, o se apilan uno encima de otro.
- Los objetos altos (portón de 6 m) piden la cámara a 17–18 m y mirando a mitad de altura.
- Las vistas aéreas empinadas aplastan a los personajes 2D. Usa una cámara baja (2–4 m) y mirada casi horizontal.
- **Quita la vegetación flotante, árboles o casas que queden delante de la cámara**: un jacinto gigante en primer plano estropea el plano.
- Cámara en un primer plano sobre el agua: siempre por encima de la superficie (y ≥ 0,8), mirando hacia abajo.
- Si un elemento 3D queda raro (la avioneta del portón), **quítalo antes que dejarlo mal**.

## Palomas, laboratorio y misil (vídeo 64, nov. 2026)

- `pigeon.js`: `pigeon(o)` paloma de perfil (gris, cuello irisado, ojo naranja con párpado pesado). Opciones `peck` (picotear), `bob` (cabeceo), `walk`, `flap` (ala), `eye` ('calm'|'wide'|'closed'|'angry'), `goggles` (gafas de piloto). `pigeonAt(o, pies, cimaCabeza, W2, {shadow, blur})`; `o.flip` la gira. Altura real ≈ 0,3 m.
- `stick.js`: `outfit:'labcoat'` (bata blanca con solapas, camisa y corbata, bolis en el bolsillo, faldón largo) y `outfit:'suit'` (traje con pañuelo en el bolsillo).
- `world_palomas.js`: varias zonas en una escena: laboratorio de 1943 (palomares `W2.PIGEONHOLES`, caja de entrenamiento `TRAIN`, morro del misil `NOSE_LAB`, pizarra, sacos de ALPISTE, cajas U.S. ARMY), interior del morro (`NX`, 3 puestos con pantalla; `W2.setScreen(x, hit)` mueve el barco), sala del comité (`MX`), escenario del premio (`SX`, `TROPHY`) y mar con buque de guerra y misil (`SEAX`, `SHIP`, `MISSILE`).
- **`W2.visible(p)`** (raycast): no dibujes un personaje 2D si un objeto 3D lo tapa (las palomas de los palomares salían pintadas encima del morro). Comprueba varios puntos (patas, cabeza, lados).
- **Personajes detrás de una mesa:** recórtalos con un `clipPath` a la altura del borde de la mesa (`W2.proj(borde).y`), o las piernas salen pintadas encima del tablero.
- La cámara siempre **dentro** de la sala (una cámara fuera de la pared enseñaba un plano marrón gigante).

### Calidad «como la referencia» (el usuario: «muy normalitos, mejóralos mucho», nov. 2026)

Lo que separa un escenario normalito de uno como la referencia (aplicado en `world_palomas.js` v2, úsalo de plantilla):
- **Texturas pintadas a mano en canvas, nunca colores planos:** `planksT()` (tablas con degradado por tabla, vetas, nudos, clavos, juntas oscuras), `wallT()` (papel pintado con motivo y suciedad abajo), `panelT()` (zócalo de paneles con biselado), `paper()` (carteles y papeles envejecidos) y `grain()` (ruido).
- **Sol de verdad entrando por ventanas con hueco:** las paredes y los parteluces proyectan sombra y dejan manchas de luz en el suelo. Añade haces de luz aditivos y degradados.
- **Fondo pintado tras las ventanas** (ciudad, nubes, árboles), nunca un plano azul liso.
- **Color saturado:** `GLC.style.filter = 'saturate(1.18) contrast(1.06)'`, más exposición y luz de relleno dentro.
- **Llénalo:** alfombra, carteles con dibujo, corcho con papeles e hilo rojo, archivador, estanterías con libros de colores, tarros, radio, máquina de escribir, ventilador, tuberías, plumas y alpiste en el suelo, macetas.
- **El latón sin mapa de entorno sale negro:** metalness bajo (.3) y un poco de emisivo.
- **Un interior cerrado (morro, cabina) necesita tapas:** si queda un extremo abierto se ve el cielo.
- **Cámara:** angular (fov 55–60), baja y cerca del personaje, con un objeto grande en el plano.

### Velocidad con el mundo «de calidad» (medido en el vídeo 64)

- **Coste por fotograma:** unos 0,7 s la escena sola, 1,8 s el AO a resolución completa, 1 s el desenfoque y 0,7 s el brillo. La captura con el SVG de los personajes suma de 1,5 a 2,5 s.
- **AO a media resolución** (`ao.setSize(W/2, H/2)`): casi igual y 1,6 s menos.
- **Nada de filtros CSS en el `<canvas>`:** encarecen cada captura. La saturación va en el shader de gradación.
- **Luces puntuales por zona:** `userData.zone` y encender solo las de la zona de la cámara.
- **Resultado:** unos 4 s por fotograma con 4 páginas, unas 2 h para 60 s.
- **No lances `audio.py` mientras se renderiza:** con la CPU ocupada pasa de 50 s a más de 15 min.
- **Transición `swish`** (barrido sin mover la cámara) para pasar entre zonas distintas del mundo, así la cámara no atraviesa paredes.

### Transiciones: lecciones del vídeo de las palomas (revisión fotograma a fotograma)
- `push`/`fly` entre dos planos del MISMO cuarto pueden atravesar a un personaje 2D (se dibuja gigante) o un objeto grande (el misil): si entre las dos cámaras hay algo, usa `swish`.
- `swish` gira la cámara sin moverla, así que el cuarto de destino tiene que estar CERRADO por todos los lados (paredes, techo, pared trasera). Si no, durante el barrido se ve el cielo. El escenario del premio necesitó telón lateral + techo + paredes oscuras.
- Revisión obligatoria: tira de fotogramas cada 3 alrededor de cada cambio de escena (de −12 a +12) antes de codificar.

### Prohibido (feedback 12-11-2026)
- **Ni un recuadro de texto arriba** (fechas, nombres, «U.S. ARMY», «COMITÉ CIENTÍFICO»…). Solo subtítulo.
- Aspecto «plastilina»: objetos lisos de un color sin textura ni detalles (paneles, remaches, letras, desgaste), sombreado blando por todas partes, DOF y bloom fuertes, tono naranja general. Mira `archivoraro_archivo/referencias/ref3d_*` antes de diseñar: nitidez, textura pintada, luz de día, colores variados y planos medios.
- Detalles incoherentes (p. ej., bandera de España en un uniforme de EE. UU.): revisa cada insignia y cada cartel.

### Cómo se mueven los personajes (referencia «naranjas heladas», analizada fotograma a fotograma; hojas en `archivoraro_archivo/referencias/ref_naranjas_*`)
El usuario dijo que en las palomas «se mueven mal». En la referencia:
1. **Pies clavados al suelo.** Nunca se deslizan ni flotan, y nunca andan sin una animación de paso de verdad. Si un personaje cambia de sitio, anda (o la cámara se va a otro sitio y vuelve); nunca se le arrastra.
2. **Una acción concreta por plano, ligada a lo que se dice**: echa agua con una lata, clava agujeros con un martillo (golpe rápido y repetido), cuelga latas en el árbol, carga un cubo agachado, rompe el hielo de una naranja. Nada de gestos genéricos (brazos que ondean, saludos, botes).
3. **Objetos de verdad en la mano** (lata, martillo, cubo, naranja), con un tamaño coherente y que interactúan con el escenario (el agua cae sobre las naranjas, la lata está en el tocón).
4. **De pose a pose**: pose fija y, en la palabra clave, cambio rápido (2–4 fotogramas) a otra pose, que se mantiene. En medio solo hay respiración o un balanceo muy sutil del cuerpo (±1–2°). Nada de rebotes constantes.
5. **Pose de esfuerzo**: rodillas dobladas, cuerpo inclinado y cara apretada (ojos «> <», dientes). Para hablar: boca abierta en las frases entre comillas («¡oye, la helada!»).
6. **Tamaño**: plano medio o de cuerpo entero (el personaje ocupa del 40 al 60 % del alto), dentro del escenario. Primer plano solo para una reacción. Muchos planos **sin personaje**: el objeto que importa (termómetro, naranja helada, reloj) con un acercamiento lento de la cámara.
7. **Cámara**: acercamiento o deriva lenta y constante en cada plano. Entre planos, barrido corto o giro dentro del mismo sitio (no vuelos largos, 83).
8. **Aspecto del mundo**: low-poly estilizado, pero con **textura pintada a pinceladas** en todo (suelo, troncos, arbustos con trazos). Paleta de un solo ambiente por tramo (noche azul y violeta → amanecer rosa), luz cálida puntual (hogueras, farol). Por eso no parece plastilina.
9. Subtítulos de la referencia: 1–2 palabras, en minúscula, blanco con contorno negro, a media altura (los nuestros van en mayúscula y en color: no cambiar sin preguntar).

## Granja japonesa y vacas (62 · Las vacas cebra, nov. 2026)
- `world_kenji.js`: granja de vacas japonesa en verano (corral de tierra con huellas y paja, valla de madera con portón, establo abierto con tejado de chapa, casa japonesa con tejado de tejas y veranda, casa del vecino, balas envueltas en blanco, sacos de pienso, abrevadero, carretilla, rincón de pintura con cubos blanco y negro y brochas, camioneta kei, tractor naranja, carretera con postes y cables, máquina expendedora, buzón rojo, cartel «けんじ牧場», caquis, girasoles, arrozales con agua y montes con cedros). Corral x ∈ [-11, 11], z ∈ [-15, -1]; valla delantera en z = -1. `W2.PAINT` = rincón de pintura.
- `cow2d.js`: `cow2(o)` vaca 2D de perfil con la cabeza mirando a cámara (`stripes:'white'|'black'`, `paintTo` para pintarla a medias, `wet`, `eyes`, `mouth`, `chew`, `tail`, `twitch`, `tag`, `grass`); `cowAt(o, pies, W2, {face:'left'})`; `flySwarm(x, y, escala, n, t, {land, miss, big})` para moscas posadas o que se pasan de largo.
- `stick.js` nuevo: `hat:'tenugui'` (pañuelo japonés en la frente), `boots` (botas de agua), `prop:'brush'` + `paint` + `brushRot`, `splat` (manchas de pintura en la ropa), `noArms` (para dibujar brazos apoyados en una valla por encima de las barras).
- **Personajes detrás de una valla:** el 2D siempre queda encima del 3D. Dibuja después las barras en 2D (`rails2d` en `proyectos/62_vacas_cebra_bocetos/sheet.html`) y, si se apoya, los antebrazos encima (`leanArms`).
- Vertical: una vaca entera (≈2,3 m) necesita la cámara a ≈6,5 m con fov 46.

### Flechas en pantalla (el usuario: «hazlas bien bien, no mal puestas ni mal»)
- Usa la función `arrow(A, C, B, k, col, w)` de `archivoraro_archivo/proyectos/64_palomas/scenes_p.js`: curva suave, contorno de tinta y punta alineada con la tangente final. El trazo se dibuja en 0,3–0,4 s.
- **Siempre ancladas al objeto**: calcula A, C y B proyectando puntos 3D del objeto (`W.proj`). Nunca uses coordenadas fijas de pantalla. Si el objeto se mueve, la flecha se mueve con él.
- La punta indica exactamente la dirección real: «se va a la izquierda» es una flecha encima del barco, dentro de la pantalla, que apunta a la izquierda. «El misil gira» es una flecha que sale del morro hacia delante y se curva hacia su lado.
- Tamaño proporcional al objeto (grosor ≈ 1,5–3 % de su tamaño en píxeles). Nunca puede salirse del objeto que la contiene ni del encuadre. Compruébala en una foto de prueba antes del render.
### Movimiento con IK y acciones de verdad (vídeo 62, nov. 2026)
- `armIK(sd, objetivo, {brush, brushScale, brushRot, bob})` en `proyectos/62_vacas/scenes_p.js`: resuelve el brazo (2 segmentos 90/86) para que la mano o la punta de la brocha llegue EXACTAMENTE a un punto. `frameOf/toScr/toLoc` repiten las transformaciones de `stickAt`/`cowAt` para pasar de coordenadas del personaje o de la vaca a pantalla y al revés.
- `paintAction(...)`: la brocha baja por la raya y la raya fresca (`cow2({fresh})`) nace justo donde pasa la punta. Así nunca hay brocha «pintando en el aire».
- Un objeto que la mano tiene que tocar por dentro (cubo): dibújalo en 2D en dos capas (fondo + pintura, personaje, pared delantera) con `bucketBack/bucketFront`.
- Los brazos van DETRÁS del cuerpo en `stick()`: si el objetivo queda detrás del propio personaje en pantalla, la mano no se ve. Coloca al personaje al lado de lo que toca, no delante.
- Cámara mirando hacia +z: la derecha de la pantalla es −x del mundo. Comprueba con el producto vectorial en qué lado cae cada personaje antes de encuadrar.
- Transiciones: `push` entre planos que miran en sentidos opuestos barre el cielo; usa `swish`. `push` hacia una cara en primer plano la atraviesa; usa `swish`.
- Mañana: un cielo con mucho degradado rosa se rompe en bandas (8 bits); suaviza colores, iguala la niebla al horizonte y sube un poco el grano.
- Velocidad medida: ≈2,9 s por fotograma con 4 páginas cuando hay cientos de moscas 2D (cada mosca es un grupo SVG). 73 s de vídeo ≈ 1 h 45 min.

### Ritmo de cámara pedido por el usuario (12-11-2026)
- «La transición de cámara un poco más lenta y no tan de golpe»: `CFG.transDur: .95`, `CFG.blurK: .55` (menos desenfoque), `CFG.antic: .3` (anticipación más larga). Son los valores por defecto a partir de ahora.
- «Que la cámara nunca esté quieta, aunque se mueva un poco»: deriva tipo cámara en mano sobre `W2.setCam` (seno lento, ±5 cm de posición, 35 % en el punto de mira), además del movimiento de cada plano. Ver el bloque «cámara nunca quieta» de `proyectos/62_vacas/scenes_p.js`.
- «Cuando hay un movimiento de cámara, que el texto no se vea borroso»: el desenfoque de las transiciones se aplica SOLO a `#gl` (3D) y `#fx` (personajes), nunca a `#cap`. El subtítulo siempre nítido (ya está así en `core3d.js`). Para corregir un vídeo ya renderizado sin repetirlo entero: `FRAMES=lista.json node render.js full 4` re-renderiza solo esos fotogramas (calcula la lista replicando la lógica de transición + anticipación de `core3d.js`, como en `proyectos/62_vacas/blurlist.js`).

### Acercamiento a un objeto en la mano (contador, cartel…)
- Si la cámara se acerca a algo que lleva un personaje, la CARA debe seguir dentro del plano: encuadra cara + objeto (vacas 62: el primer intento cortaba la cabeza de Kenji en el 0056). Revisa ese plano con los tiempos de la voz real, porque al cambiar la duración de la escena el zoom puede durar más.

### Nunca un plano vacío al final de una escena
- Si el protagonista sale de cuadro (la mosca que «se pasa de largo»), que siga visible alejándose hasta el final de la escena. Con la voz real las escenas duran distinto que con la voz falsa: el hueco sin nada (solo valla y cielo) puede alargarse a casi 1 s. Revisa siempre el último segundo de cada escena tras sincronizar la voz.

### Personajes que HABLAN en pantalla (correcciones del usuario, 62 vacas)
- **Boca sincronizada con la voz real**: `python3 -I ../tools/mk_venv.py` (desde el proyecto, después de `sync_voice.py`) crea `venv.js` (envolvente de `narration.wav` por fotograma, normalizada en local para que las frases dichas bajito también abran la boca). Cárgalo en `index.html` después de `voice.js` y usa `mouthV(window.__T)` → 'open' / 'o' / 'line' (y la boca de reposo en silencio). Nunca un `talk()` con seno fijo: no coincide con la voz.
- **Que se le vea desde la primera sílaba**: si una frase de diálogo empieza justo al empezar la escena, NO uses una transición con desenfoque (`swish`/`whip`) que lo tape. Usa `'glide'` (deslizamiento suave sin desenfoque, con los personajes del plano nuevo desde el primer fotograma) y alárgala con `CFG.transDurBy = { escena: 1.4 }`.
- **Plano final de dos personajes**: los dos enteros y separados; calcula el encuadre proyectando posiciones (`W2.proj`) en vez de a ojo. Las cabezas del estilo son muy anchas (~0,9 m). Quien pide algo extiende el brazo HACIA el otro; quien tiene el objeto no se lo ofrece (lo lleva colgando en la mano).
- **Voz distinta para un personaje** (solo voces propias del usuario): `python3 -I tools/char_voice.py <proy> "a-b,c-d" -1.5 3.2` cambia solo esos tramos de `narration.wav` (guarda `narration_orig.wav`). Preset elegido por el usuario: −1,5 semitonos + saturación suave («grave y rasposo»). Pregunta siempre con 3 pruebas cortas antes de aplicarlo.

### Fondos de los planos de diálogo: nunca sosos
- Detrás de quien habla tiene que haber algo (pedido del usuario): casita, seto con faroles de piedra, tendedero con ropa de colores, macetas, cobertizo, árboles. Con el desenfoque de fondo queda rico sin distraer.
- Antes de poner objetos, mira TODAS las cámaras del vídeo (`grep "cp = V3" scenes_p.js`): en la 62 el tendedero tapaba el plano del apodo porque esa cámara estaba justo ahí. Deja libre el cono de visión de las otras cámaras, y pon lo grande detrás de ellas.
- Al cambiar el mundo, re-renderiza todas las escenas donde se vea lo nuevo (compruébalo con un preview de cada escena), no solo la que pidió el usuario.

### Brazos apoyados en una valla (personaje detrás de la valla)
- `leanArms(F, { k, lean, bob, from, ask })` devuelve `{ back, front }`: `back` (brazo desde el hombro) va ANTES de `who()` para que el hombro quede escondido detrás del cuerpo; `front` (antebrazo y mano) DESPUÉS de `rails2d`, encima de la barra. Todo en coordenadas locales con la misma inclinación (`lean`) que el personaje: si no, un brazo flota fuera del cuerpo y el otro cruza la camisa (fallo que vio el usuario).
- Codos por fuera del cuerpo (±116), manos juntas sobre la barra (±28). Para apoyarse: dos fases (suben las manos doblando el codo, luego se abren los codos), ~0,45 s, nunca de golpe.

### Palo de barbería (o cualquier cilindro que gira)
- Textura de rayas en hélice SIN COSTURA (bandas por vuelta múltiplo del nº de colores); si no, se ve una línea de corte girando («bugueado»).
- Gira SOLO el cilindro de rayas; tapas, cristal y soportes quietos. Los soportes llegan a la pared de verdad (el palo va delante de la fachada, no en el aire junto a la esquina).

### Plano final con acercamiento
- En el último plano (push-in), el sujeto (trofeo, personaje) debe caber entero hasta el último fotograma: dolly corto (≤ 0,25 m) y desplaza el `look` a la vez para mantenerlo centrado. Comprueba el fotograma final antes del render.

### Subtítulos nítidos en las transiciones (fallo detectado por el usuario)
- Doble seguridad: `core3d.js` aplica el desenfoque SOLO a `#gl` y `#fx` (nunca a `#cap`), así funciona también con `index.html` antiguos.
- Antes el desenfoque se aplicaba a `#stage`. La capa `<svg id="cap">` va FUERA de `#stage` (después del `</div>`), para que el texto se lea siempre. Ya está corregido en `engine_3d/index.html`; revisa los `index.html` de proyectos antiguos.


## Estadio de fútbol de 1889 (68 · La red de la portería, nov. 2026)
- `engine_3d/world_futbol.js`: campo con barro en las áreas y tiza gastada, porterías de madera, **red deformable** (`setNet({hit:[x,y], t, amp, rest:[x]})`: onda al entrar el balón y bolsa donde reposa), balón de cuero de 1889 (`ball(p, rot, vis)`), valla blanca, gradas de madera con tejado, faldón con letreros y banderines, casas de ladrillo, chimeneas con humo (sprites), campanario.
- **Público**: sprites de nuestros personajes pre-renderizados (`proyectos/68_red_porteria/bake_crowd.js`, 16 variantes × quieto/celebrando) metidos en `crowd.js` como data-URI (Chromium bloquea texturas `file://`). `W2.crowd(imgs)` devuelve una promesa: esperar antes de renderizar. `setCheer(k)` = fracción del público celebrando (brazos arriba, saltando).
- `stick.js` nuevo: `hat:'bowler'|'flatcap'` (ENCAJADOS en la cabeza, con patillas por debajo; el usuario: «los sombreros bien puestos, no superpuestos»), `outfit:'kit1889'` (`hoops:true` = aros horizontales como la referencia, cuello con cordón), `knickers` (bombacho hasta la rodilla), `whistle` (silbato del árbitro, encima del cuerpo).
- **Futbolistas que parezcan futbolistas** (el usuario: «ese no lo parece mucho», por el bombacho blanco largo que parecía un pijama): `fshorts` (pantalón corto a medio muslo, de color que contraste), `fsocks` + `sockTop` (medias altas con vuelta a rayas), `fboots` (botas con caña, cordones y tacos) y escudo en el pecho (`badgeCol`). Portero: jersey liso de otro color + gorra + guantes.
- Detalle del público como la referencia: variedad de gorras/bombines inclinados, bigotes, barbas, gafas, bufandas, chalecos, pelo de colores.


## Reglas del tutorial de la referencia (3 vídeos «Creatorize» sobre el estilo Ricks Clips, 12-11-2026)
El usuario los pasó como «consejos a la hora de crear los vídeos». Orden real: `video_yt` → grabación 19:37 → grabación 20:34. Leídos de los textos en pantalla (sin audio).

**Personajes**
- La MISMA cara en todos: 2 óvalos negros, boca pequeña, cejas cortas de pincel. Sin nariz, orejas ni mofletes (nariz o pestañas «rompen el estilo»). La identidad viene del SOMBRERO y del cuerpo. (Nosotros: el usuario eligió antes «ojos de palo»; no cambiarlos sin preguntar.)
- Un solo color de piel; tinta cálida, nunca negro puro; el sombrero es la forma más grande tras la cabeza; prueba de la silueta (distinguirlos en negro).
- Unidad D = ancho de la cabeza. Extremidades 0,06 D de goma, curvas suaves; manos = bolas de tinta sin dedos; ~3 cabezas de alto.

**Animación**
- Pose nueva en cada fotograma, sin desenfoque de movimiento en los personajes.
- 60–70 % del movimiento en los primeros 4–5 fotogramas, luego asentamiento lento (ease-out fuerte: usar `snap()` = outQuart en ~0,5 s).
- Personaje parado = COMPLETAMENTE quieto (sin respiración, balanceo ni bob). No usar `breathe()` en este estilo.
- La cara gira (flip) en 1 fotograma; la cara se mueve 1 fotograma ANTES que el cuerpo; la boca cambia cada ~2 fotogramas al hablar; 0 parpadeos mientras habla.

**Cámara**
- Cada plano = posición + objetivo + lente que cambian en el tiempo. Tres movimientos: push-in (acaba 1,9× más cerca, outCubic), órbita (~98°, no 180°), whip (frena en 1 fotograma, sin rebote).
- La cámara solo está quieta el 4,5 % de los fotogramas. Lente estrecha (26°): el fondo se ve grande detrás de los personajes.
- 5 estilos: cortes secos (Dread Cuts), plano único, found footage, «el observador», «a través del acero» (la cámara sigue el sonido atravesando paredes).

**Acabado («los detalles importan más que nada»)**
- Ropa con degradado suave: lado claro, lado 1,4–2× más oscuro y una raya pálida de brillo.
- Sombra de cada personaje proyectada desde el sol.
- 9 capas: mundo, niebla, bruma, desenfoque de fondo, bloom, pantalla, PERSONAJES (encima, nunca desenfocados), partículas, etalonaje.

**Rendimiento**: no actualizar ni dibujar lo que no se ve (personajes fuera de cuadro), cachear las caras. Ellos: 84 → 19 ms por fotograma.


### Montaje del 68 (red de la portería): lo que hubo que corregir en la revisión
- **Brodie en la grada tapado por la fila de delante**: un personaje que tiene que verse entre el público va en la PRIMERA fila (o subido a algo), nunca detrás de otras cabezas (las cabezas miden ~0,8 m).
- **Red invisible de lejos**: la textura con `alphaTest` desaparece a más de ~10 m. La red lleva además líneas 3D (`LineSegments` que comparten los vértices de la malla deformable): se ven a cualquier distancia y siguen el golpe del balón.
- **Planos desde detrás de la red**: ocultar la red 3D y dibujar `net2d()` ENCIMA de los personajes y el balón; el portero se tira al lado contrario para que el balón se vea entrar.
- **El delantero tapaba el balón**: en planos por detrás del que chuta, cámara alta (2,5 m) y lejos (25 m) para que la trayectoria pase por encima de su cabeza; balón 2D más grande con estela (`ball2d(p, spin, prev, big)`).
- **Carteles con texto (año) cortados**: solo el número, cartel estrecho.
- **Nada importante durante la transición**: si un gesto clave pasa al principio de una escena, acorta su transición (`transDurBy`) o empieza el gesto después.
- **`glide` solo si el plano nuevo tiene personaje desde el primer fotograma**: de los bolsillos (Brodie de pie) al plano del dibujo (solo su mano con el lápiz) el `glide` dejaba ~0,3 s la habitación VACÍA sin desenfoque. Si el plano nuevo no tiene a nadie al principio → `swish` (≈0,4 s): el barrido esconde el cambio.
- **El tercer parámetro de `cam(p, l, f)` es el CAMPO DE VISIÓN en grados (más = más ancho), no la focal.** Un personaje tumbado (≈1,9 m) no cabe con 56°: abre a ~70° o acerca menos. Nunca dejes a alguien cortado por el borde con solo las piernas dentro durante segundos (parece un fallo): el portero se tira TARDE hacia el balón (el balón ya está dentro) y cae entero en el plano. No retrases la cámara por detrás de la valla: se cuelan postes en primer plano.
- **Nada clave debajo del subtítulo** (y ≈ 1420–1520): si el balón acaba en el suelo, inclina la cámara hacia abajo para que quede por encima.
- **Carteles con fecha en planos de «hoy»**: el cartel del año decía 1891 mientras la voz decía «Hoy…» → pon «HOY» (o lo que diga la voz). Revisa los textos del decorado contra la frase de cada plano.
- **«Todo el estadio grita»**: con el público tan apretado no se ven los brazos; lo que se lee son las GORRAS volando (≥40, grandes, escalonadas ~1 s).
- **Gancho rehecho (68 v2, el usuario: «los primeros 10 segundos han sido un poco caca»)**: el gancho tiene que ser una JUGADA entera que se entienda sin voz, en 4 planos cortos: (A) contrapicado del que chuta, ya con la pierna atrás en el fotograma 0, golpe con destello + onda + sacudida; (B) desde detrás de la portería a CÁMARA LENTA (×0,32, `hkTau`) con el portero estirándose a tope y el balón pasándole por encima de los dedos, con órbita lateral tipo «bullet time»; (C) contraplano: el balón sigue hasta la grada y le da a uno en la cabeza (gorra volando, estrellas, mareo); (D) la mitad que celebra… barrido en la palabra clave («jura») … y la otra mitad protestando, con un PROTAGONISTA en primer plano delante del público (los sprites apretados no leen los brazos).
- **El larguero no puede verse de canto contra el público**: una barra crema fina delante de cientos de caras blancas desaparece y parece un fallo. Usa `W.goalInk(.006)` (tinta gruesa solo en las porterías, se reinicia en `setup`) y encuadres en que el marco quede delante de los abrigos oscuros o contra la hierba: de frente y algo elevado, o primer plano del larguero recorriéndolo. Nunca a ras de suelo mirando al cielo (solo se ve cielo y una barra gris sin contexto).
- **«Detrás, nada»**: enséñalo literal y con chiste: hierba vacía detrás de la portería, pasa rodando un matojo (`tumble()`), viento, y al final la grada mirando aburrida.
- **Brazos invisibles sobre el público**: los brazos de tinta desaparecen delante de abrigos oscuros (y si suben mucho, quedan detrás de la cabeza). Para personajes en primer plano delante de la grada usa `armHalo: '#efe6d2'` (halo crema bajo el brazo, en `stick.js`) y brazos abiertos a los lados (`[110–125, 10–25]`), no rectos hacia arriba.
- **⭐ Golpeo de balón que le ENCANTÓ al usuario (68 v2, plano A del gancho) — reutilízalo en cualquier chut/golpe**: `S.gol` en `proyectos/68_red_porteria/scenes_a.js`. Receta: contrapicado lateral cercano (`orb` az 84→66°, el 2→6°, dist 6,6→5,0, fov 34) que gira mientras arranca con `snap`; el jugador ya con la pierna atrás en el fotograma 0 (`kick(.38 + u * .74)`), cara de rabia apretando los dientes (`face:'angry', mouth:'grin', brows:-.6`); en el contacto: estrella amarilla con tinta (`star`, .16 s), onda de choque blanca con tinta (`shock`, .22 s), sacudida de cámara que se apaga rápido (`exp(-dt*26)*.07`), balón 2D más grande (×1,35) con estela, y la cámara gira hacia donde sale el balón. Sonido: patada + golpe grave (`m.hit(140,40)`). Y justo después, corte a cámara lenta ×0,32 (`hkTau`).
- **Al llegar la voz real, los tiempos de las palabras cambian**: revisa cada momento atado a una palabra. En el 68: el matojo debía cruzar en «nada» (`t0 = E.nada - .54`), el chut del primer gol en «disparo» y la red temblando hasta «red» (`setNet({decay: 1.5})`, balón colgado ~1,5 s); y nada clave (balón) a la altura de la cabeza de un personaje tumbado detrás.
- **Render largo**: el render completo (~2000 fotogramas a ~3 s) supera el límite de una tarea en segundo plano (30 min por defecto). Lánzalo con `timeout` 7200000 o en tramos; si se corta, renderiza solo los que falten con `FRAMES=lista.json` (comprueba cuántos hay: `N = round(TOTAL × 30)`, no más; los de sobra alargan el vídeo). Y NO mezcles el audio a la vez: le roba CPU al render.
- **Herramientas**: `FAST=1 ./strip.sh nombre t1,t2…` (previsualización a media resolución, 3× más rápida) y `node probe.js t…` / `node probe2.js t "x,y,z"` para saber dónde cae algo en pantalla sin renderizar.

### Recursos vistos en la ref. akiya (13-11-2026)
- Iconos «pop» sobre la cabeza: «!» rojo, «?» amarillo, ✔ verde y bocadillo de pensamiento con un dibujo dentro.
- Estallido de impacto (círculo blanco + rayos) en la palabra clave.
- Contadores animados: mapa que se llena de puntos, precio que baja, años que pasan.
- Dentro del mismo lugar, la cámara se mueve de un encuadre a otro (sin corte). Al cambiar de lugar, vuelo/barrido con desenfoque; corte o fundido corto (≈0,2 s) solo en los 2 cortes permitidos.
- Grandes movimientos de cámara solo en los planos de escala (dron sobre el pueblo, alejarse de una parada de autobús en mitad de la nada).
- En nuestros vídeos, los textos (FREE, ¥0, ×6) van como objetos del mundo, nunca como rótulos.

## Pueblo japonés con casas vacías (69 · Casas gratis en Japón, nov. 2026)
- `engine_3d/world_akiya.js`: pueblo de montaña (carretera con cuneta y rejillas, kominka con tejado de cuatro aguas `kominka(x,z,ry,{old,...})`, maleza, muros de piedra, espejo de curva, bambú, santuario con torii, arrozales en terrazas, valle con casitas instanciadas para la vista de dron). Zonas en x: interior con genkan y tatami (`IX`=400), piso del protagonista de noche (`AX`), ayuntamiento + inmobiliaria con maqueta de Japón (`OX`, `setPins(k)`, `setStamp(k)`), concesionario con plataformas giratorias (`SX`), Tokio (`TX`), parada de bus entre arrozales (`STOP`).
- Objetos con estado: `setGift(k,t,sq)` (lazo de regalo que cae y rebota, etiqueta «¥0»), `setDoor(H,k)` (puerta corredera), `setPhone({...})` (pantalla con canvas que se redibuja: web akiya bank, camas, precio, sello), `setDigger`, `setBills`, `setCoins(n)`, `setHouseGone`, `setAge(a)` (casa nueva que envejece: color, hiedra, maleza) y `setPrice(v)` (cartel 売出中 en 万円).
- `setMood(m, n)`: día / atardecer / noche (cielo con estrellas y luna, ventanas encendidas, faroles).
- Lecciones de la revisión:
  - **Overlays 2D junto a objetos escalados**: el móvil 3D va escalado ×0,1; las manos 2D se dimensionan con `ppm` del tamaño REAL (≈1–2 cm), no del modelo sin escalar (salían dos óvalos negros que tapaban todo el plano).
  - **`pushIn` no puede atravesar a un personaje**: si el personaje está en la línea cámara→objetivo, crece hasta tapar el plano. Ponlo fuera de esa línea o usa un desplazamiento lateral corto.
  - **Cámaras dentro de las salas**: comprueba que la cámara no queda detrás de la pared (`room()` con paredes a ±d/2); si no, el plano sale del color de la pared.
  - **Personaje detrás de un mostrador**: `clipAbove(svg, y)` con la y proyectada del borde del mostrador.
  - **Cámaras de interior** con su propia luz por zona (se encienden según `pos.x`).
  - Los cedros instanciados pueden quedar delante de una grúa: quita los que estén cerca del sitio del plano.
- **Coches (feedback del usuario, 14-11-2026: «parecen de plastilina» → «más estilo dibujo, no tan plasticoso»)**: lo que funcionó NO fue más realismo (reflejos de entorno, barniz, metal) sino **sombreado toon** (`MeshToonMaterial` con rampa de 4 tonos), colores planos, juntas de puertas en tinta gruesa, una franja blanca de brillo en el hombro y cristales azules con 2–3 reflejos blancos diagonales, más el contorno de tinta del mundo. Carrocería loft (`car3d({type:'sedan'|'kei'})` en `world_akiya.js`).
- **Plataformas giratorias (concesionario)**: el coche y la casa NUNCA en la misma línea; cada uno en su plataforma, a escala para caber dentro (coche ×0,76, casa construida a tamaño real y escalada ×0,36), uno delante a la izquierda y el otro detrás a la derecha sobre un podio. Así caben los dos en vertical. La primera versión metía el coche dentro de la casa y salía «bugueado».

## Cárcel, banco y túnel en corte (70 · El preso que pidió cinco años más, nov. 2026)
- `engine_3d/world_carcel.js` (se monta desde `proyectos/70_preso_cinco_anos/parts/`): juzgado (`JX`, estrado, banquillo con barandilla de latón, público, contador «CONDENA» `setCondena(n,k)`, orden de libertad 3D `ORDER`/`setOrder`), comedor (`KX`, cafetera `setCoffee`, buzón de quejas con telaraña), galería de dos pisos con la celda del preso (x ∈ [-1.5, 1.5]) y garita, muro exterior con ventanita, callejón, muro del banco con «BANCO» pintado, cámara acorazada (puerta redonda `setVaultDoor`, lingotes `GOLD`/`setGold`, fajos `CASH`, losa suelta `setVTile`), despacho del director (`setLedger`, `setCal`), vestíbulo, calle con coches de policía (`setPolice`).
- **Vista en corte tipo maqueta** (`setSection(true)`): `renderer.clippingPlanes` con un plano en z = `ZS` y **tapas** (`capRect`) para cada pieza gruesa cortada (tierra, losas, muros, techos); sin tapas se ve el hueco de las cajas. El contorno de tinta es un `ShaderMaterial`: necesita `clipping: true` y los `#include <clipping_planes_*>`, o quedan las líneas de lo recortado. El pase de gradación quita los planos al pintar el quad.
- **Personajes detrás de barrotes**: el 2D va siempre encima del 3D, así que los barrotes se vuelven a pintar en 2D por encima (`bars2d`, `winBars2d`); la cara en la ventanita se recorta con el polígono proyectado del hueco (`winClip`).
- **Ventanas por las que se ve una cara**: la cabeza mide ~0,8 m; un hueco de 0,8 × 0,7 no la contiene. Se agrandó a 1,1 × 1,0 y la cámara de fuera se aleja (≥ 2,7 m): si no, todo el encuadre cae dentro del hueco y no se ve el muro.
- **Personaje sentado detrás de una mesa vista desde arriba**: el recorte se hace con el borde DE ATRÁS de la mesa (lo que la tapa desde la cámara), no con el de delante.
- **Muchas luces de zona**: se apagan con `visible = false` fuera de su zona (menos coste por píxel). `userData.nightK` atenúa las de día cuando `setMood(…, 1)`.
- Encuadres verticales: a 2 m solo caben ~1,1 m de ancho. Para dos personajes y un objeto (cafetera, celda) la cámara va a 4 m o más.
- **Revisión del 70 (lo que salió mal en el primer render):**
  - Un objeto 3D que pasa DELANTE de un personaje 2D (la orden que vuela a la cámara) queda detrás del dibujo: hay que pintarlo en 2D encima (`paper2d`: proyección afín de 3 esquinas + `toDataURL` del lienzo) y ocultar el 3D mientras tanto.
  - Cámaras pegadas a un muro (x = 1,45 con el muro en 1,5): la deriva de cámara en mano la mete dentro y sale un fondo negro con los personajes flotando. Deja ≥ 0,3 m de margen.
  - Personaje tumbado (F y cabeza en horizontal): los brazos en reposo apuntan «hacia los pies» y uno sale como una antena. Para dormir, `noArms: true`; para las manos en la nuca, `[150, 122]`.
  - Barrotes delante de una cara: ninguna barra horizontal a la altura de los ojos.
  - Una transición `swish` que gira la cámara pegada a una caja oscura (la garita) da fotogramas negros: usa `glide` si los dos planos están en la misma sala.
  - Un gateo NO se puede hacer girando la figura de pie: hace falta una figura de perfil propia con IK y apoyos que no patinen (`crawl70.js`).
- **Lágrimas (fallo visto por el usuario en el 70: «descoordinadas y mal»)**: no las dibujes como capa aparte encima del personaje (se despegaban de los ojos y salían enormes delante de la cara). Van DENTRO de la cabeza con `stick({ cry: t })`: chorro desde cada ojo con gota en el párpado y gotas que caen, y así siguen el giro, la inclinación y el tamaño de la cabeza. Para suplicar, `clasp: true` (manos juntas delante del pecho) en vez de los brazos levantados.

## Bar de barrio y mesa de póker (71 · El que siempre pierde al póker, nov. 2026)
- `proyectos/71_poker/world_bar.js` = `parts/w1_base.js + w2_bar.js + w5_api.js`: bar con suelo hidráulico, azulejo, barra, vitrina de tapas, cafetera roja, caja registradora (`setTill(k, fill, scr)`), jamones, foto de 1995 (`drawPhoto`), licencia (`drawLicense`), pizarra de partidas (`setScore`), mesa de póker `TC/TR/TH` con lámpara, mesa de cenar `DT` (`setDinner`), flashback en sepia (`setSepia`).
- Fichas: `InstancedMesh` (`setChips`, `stack`). **Fajos de billetes 3D** (`setMoney(alto)`): 3 `InstancedMesh` (10 € rojo, 20 € azul, 50 € verde) con material por cara (canto de papel rayado + faja en el centro; cara de arriba con el billete), 8 fajos por capa girando 90° cada capa, la capa de arriba cae en cascada. Faja roja con la cifra que se reescribe (`setBand(valor, y, escala)`), texto solo en las caras de delante/detrás.
- **Sentados de verdad (feedback del usuario: «parece que están de pie en la silla»)**: misma escala que de pie (`ADULT`), cadera a la altura del asiento (origen = asiento − 0,80 m), piernas `[55, 58]` y `legLen = (asiento − suelo) / 0,636`. Helper `SIT(asiento, suelo)`.
- **Gafas (feedback: «las gafas están bug»)**: el puente y las patillas tienen que seguir el giro de la cara (`turn`): puente entre los bordes interiores de los cristales, patilla solo en el lado que se ve. Con bigote, el bigote se encoge (×0,7) para no pisar los cristales.
- **De espaldas**: la ropa no puede enseñar botones, bolsillos ni solapas (rebeca de espaldas = tela lisa con costura).
- Lecciones de la revisión:
  - **`cam()` pinta en el acto**: todo el estado 3D (fichas, torre, faja, caja, reloj) se pone ANTES de llamar a `cam()`; si no, ese fotograma sale con el estado del anterior (la torre no aparecía).
  - **Objeto 3D delante de personajes 2D** (la torre delante de los jugadores desenfocados): se recorta el dibujo con una **máscara** de agujeros = envolvente convexa proyectada de cada pieza (`holeMask`); con varias piezas, máscara (unión) y no `clip-path` evenodd (los solapes se anulan).
  - Mesa redonda de 4 en vertical: la cámara nunca justo detrás del que está de espaldas (tapa la mesa); mejor en diagonal a ~3,5 m, con él en el borde del encuadre.
  - Bocadillos de pensamiento: centro entre x 160–920 e y ≥ 210, o se salen del vertical.
  - Texto en pantallas/carteles con cifra variable: mide el texto y reduce la fuente para que quepa (la caja cortaba «9.999,99»).
  - Brazos que cruzan la cara (mano en la barbilla de otro personaje): revisa las poses `[a1, a2]` de los vecinos; a 110° el brazo va a la altura del hombro.
  - **Brazos y objetos en la mano (`armL/armR`, `holdL/holdR`)**: en vista de frente `L` sale por el lado IZQUIERDO de la pantalla y `R` por el DERECHO. En un grupo en fila (comensales), el objeto alzado (carta, cartera, copa, tenedor) va siempre por FUERA: el de la izquierda con `L`, el de la derecha con `R`, y el del centro con los brazos sobre la mesa (`[30, 30]`). Si no, la mano y el objeto tapan la cara del vecino.
  - **Personajes en fila**: las cabezas miden 0,78 m y el tupé o la gorra sobresalen. Separa a los sentados **1,02 m** (mesa de 2,4 m, sillas movidas con ellos) y encuadra con `dbg_fit.js`: para los tres de frente a ~4,1 m hace falta fov 68–74.
  - Al cambiar código de escenas a mitad de render, el resto del render sigue con el código viejo (cada worker lo cargó al empezar): para el render y vuelve a lanzar solo los fotogramas afectados (`FRAMES=lista.json`).
  - Nunca pongas un comentario `//` en mitad de una línea de código de una sola línea: se come lo que va detrás (pasó DOS veces con `const p0 = …` en «caja»: al sustituir texto, comprueba que tras el trozo cambiado no quedaba código en la misma línea). Un error así no avisa: la vista previa de ese instante no se regenera y ves la vieja. Borra las `preview/p_T.png` antes de comprobar un arreglo.
  - **Atrezo de primer plano (feedback: «la copa del peor, la copa de alcohol y la botella están rarísimos y feos»)**: nada de esferas y cilindros sueltos para objetos que salen en inserto. Se modelan con `LatheGeometry` y un perfil real: trofeo (peana de dos pisos con placa, pie con nudo, copa abierta con borde, asas de toro y cinta), copa de balón (pie, tallo, cuenco abierto de vidrio muy transparente con `depthWrite: false`, borde blanco + fino borde oscuro, brillo vertical, líquido con su propio torno, hielos `RB` y rodaja de lima con textura) y botella bordelesa (hombros, cuello, cápsula, anilla, reflejo y etiqueta curvada mirando a cámara, marca inventada). Con transparencias, `renderOrder`: líquido → hielos → vidrio → brillos.
  - Objeto alzado en la mano que pasa por delante de la propia cabeza: `holdTop: 1` lo dibuja encima de la cabeza (si no, el pelo lo tapa); en grupo, `diners(…, { last: 'luis' })` pinta a ese personaje el último.
  - **Plano siguiendo a alguien que camina hacia la mesa**: si la cámara va justo detrás de él, su cabeza (de espaldas) pasa por delante de las de los sentados. Pon la cámara a un lado del recorrido, que él quede en el tercio libre del encuadre y la mesa en el otro, y acaba su camino a ≥ 1 cabeza de distancia en pantalla del más cercano. Si un asiento queda alineado con otro desde esa cámara (el de espaldas delante tapando a medias al del fondo), sácalo de ese plano: mejor un hueco que dos cabezas pisándose. Revisa SIEMPRE el plano entero, no solo el final (en el 71 pasó en «condición» y solo se vio en la revisión de la versión con voz).
  - **Comensales y jugadores en fila (revisión de la versión con voz)**: los brazos abiertos (`[70, 60]`, `[64, 62]`, incluso `[30, 30]`) llevan la mano a la barbilla o a la mano del vecino («cadena de manos»). Poses seguras (helpers en `sc1.js`): `REST = [12, 10]` colgando (las manos quedan tras la mesa), `BELLY = [20, -110]` (risa), `SHOCK(q)` = manos bajo la barbilla pasando por delante del cuerpo, comer = `[60→88, 128→108]` (mano junto a la mejilla), objeto al costado del pecho = `[106, -116]` o copa alzada `[94, -100]` (mano a ~0,45 m del centro, nunca hacia el vecino).
  - **La capa de los brazos se dibuja DETRÁS del cuerpo y de la cabeza**: lo que se sujeta delante del pecho (cartas del menú, cartera) NO se ve, y una mano en la boca queda tapada por la cabeza. El objeto tiene que quedar fuera de la silueta (al costado) y con `holdTop: 1` para pintarse encima.
  - **El de espaldas en primer plano tapa caras** (Toni en la mesa de póker): sube la cámara (y ≈ 2,9–3,0 en vez de 2,3–2,4) para que el rayo a las cabezas del fondo pase por encima de su gorra.
  - **Brindis en grupo**: con las copas hacia el centro siempre pisan una cabeza (el brazo no llega por encima). Que cada uno alce la suya con la misma mano, al costado del pecho, con la copa a escala 0,85.
  - **Gag pequeño (polilla que sale de la cartera)**: calcula su recorrido en unidades del muñeco (`q = (proj(F).y − headScr(F).y) / 470` px por unidad), que suba por FUERA de la cabeza y cruce por ENCIMA de las cabezas (y < −680); si el personaje está pegado al borde, abre el plano hacia ese lado para que quepa.
  - **Encuadre con 4 en fila en vertical** (3 sentados + camarero de pie): no se calcula a ojo. `dbg_fit.js` proyecta el ancho de cada cabeza (centro ± 0,39 m en la dirección «derecha» de la cámara) para varias cámaras candidatas y se elige la que deja huecos ≥ 25 px y nadie cortado (en el 71: frontal, fov 76–78, camarero 0,87 m más allá del último).
  - **Fallo puntual de render**: un fotograma suelto puede salir roto (mismo plano, la mitad inferior con otra imagen) aunque cámara y escena sean idénticas. Pasa `scripts/spikes.py` antes de montar.

## Corte medieval, sala de guerra, puerto y fondo del mar (72 · El chiste más peligroso de Francia, nov. 2026)
Mundo `world_corte.js` (en `archivoraro_archivo/proyectos/72_bufon/parts/`). Zonas por x: salón del trono (x ±7), sala de guerra (x 60), plaza con horca (x 120), puerto de La Esclusa (x 300) y fondo del mar (x 420). Reparto en `cast72.js` (bufón, rey, nobles, guardia, mensajero).

### Medidas de los personajes: los planos cerrados salían pegadísimos
- La cabeza mide **0,8 m** de diámetro, y su centro está a 1,84 m de los pies (ADULT). El personaje entero mide unos 2,25 m.
- Primer plano de cara: cámara a **3,5–4,8 m** con fov 30–40. **Nunca a menos de 3 m.**
- Plano medio con dos personajes: a unos 5–6 m. Plano general de sala: a 9–10 m.
- **Antes de renderizar, calcula el encuadre con `scripts/frame.py`.** Da la posición de pies y cabeza en pantalla, el tamaño de la cabeza en px y avisa si se sale de cuadro. Coincide al píxel con `W2.proj`.
  ```
  python3 frame.py 'cx,cy,cz' 'lx,ly,lz' fov NOMBRE:x,y,z …
  ```
- `lean` desplaza la cabeza unos 100–120 px: tenlo en cuenta al separar cabezas.
- Cabezas separadas: centros a ≥ 1 m entre sí, o con profundidades muy distintas y sin solaparse en pantalla.

### Fallos feos detectados y su arreglo
- **Rayas de «cristal» en los primeros planos:** era el filtro de luz de contorno (rim), que crecía con la escala del personaje. Ahora el grosor está en píxeles de pantalla (`rs = 1/max(1, s)` en `stickAt`). Copia el `stick.js` del 72.
- **Personajes detrás de una mesa vistos desde arriba:** las piernas «cuelgan» por encima del tablero. Recórtalos con `clipAbove` en el borde lejano de la mesa. En planos cenitales muy cerrados, no los pongas.
- **Llamas en forma de cono** (parecían conos de tráfico de cerca): ahora son una gota con `LatheGeometry`.
- **Mapa quemado y todo naranja:** las luces cálidas encima de la mesa, con intensidad 22, lo blanqueaban. Usa luces suaves y casi blancas (6–8), y la luz de personaje CANDLE neutra (k .16).
- **Fondo del mar con línea de horizonte:** el color de borrado no pasa por el tone mapping. Oculta el cielo y pon una esfera de fondo con niebla (`SEABOX`, MeshBasic con `fog: true`).
- **Mano que agarra un objeto en primer plano:** con manos negras de muñeco se lee como una mancha. Mejor un primerísimo plano de la cara con líneas de tensión.
- **Barcos con almenas:** parecían de Lego. Ahora llevan castillos lisos con barandilla, y la vista va en diagonal desde detrás de los barcos que atacan (velas de cara).
- **Lágrimas de risa:** parecían llanto. Usa líneas de risa a los lados de la cabeza (`laughLines`).

### Recursos que funcionaron
- **Gancho en el fotograma 0:** las mangas del rey bajan el gorro de cascabeles sobre la cabeza del bufón, «¡ding!» y brillo.
- **Bucle:** el último plano repite la cámara del primero (`CAM0`).
- **Inserto de recorte de papel** para la parte delicada (marineros que se tiran al agua):
  - pergamino con viñeta, olas por capas y barcos y siluetas de tinta;
  - entra con una cortinilla de borde rasgado (`tornWipe`).
- **Franjas negras que se cierran** al «dejar de respirar», con los ojos centrados en la franja que queda.
- **«Solo se oyen tus cascabeles»:** en el audio se quita TODA la música y quedan solo los cascabeles.

### Segunda ronda del 72 (feedback del usuario, 17-11-2026)
- **«El bufón es raro»:** la capucha que enmarcaba la cara parecía un casco, el cuerpo era flaco, las piernas larguísimas y había cascabeles por todas partes. El bufón nuevo (`hat: 'jester2'`, `jv2: true` en `stick.js`):
  - gorro clásico partido en dos colores, con tres puntas blandas que caen y un cascabel en cada una;
  - sin capucha;
  - traje a cuartos rojo y amarillo, cuello de 6 picos con 3 cascabeles;
  - cuerpo y piernas normales.

  Si un personaje «es raro», simplifícalo y compáralo con el resto del reparto: misma silueta de cuerpo y pocas piezas que se lean bien.
- **«El rey parece superpuesto en el trono»:** el personaje 2D se pinta siempre encima del 3D. Arreglo: **capa de primer término**.
  - Las piezas marcadas con `fg` (brazos del trono, pomos, cojín) se recortan de la imagen final con una máscara y se pintan EN OTRO CANVAS (`gl2`) encima de los personajes.
  - Se activa por escena con `setup({ fg: true })`. **Solo cuando nadie está delante del trono.**
  - Además: asiento más alto (1,29 m), brazos metidos hacia dentro para que tapen los costados, el rey sin capa al sentarse, piernas casi rectas con calzas azules y pies en la tarima.
  - Sirve para cualquier mueble que deba tapar a un personaje (mesa, barra, mostrador).
  - **Corrección tras ver el resultado («cuando está sentado está bug»):**
    - el COJÍN no va en la capa de primer término: si lo tapa, el rey parece cortado por la cintura y las piernas salen sueltas. Solo van delante los brazos del trono y los pomos;
    - el cuerpo se apoya SOBRE el cojín (pies del personaje a mitad del asiento, z -13,75) y las piernas bajan por delante del asiento hasta la tarima;
    - sin sombra de suelo (`shadow: false`);
    - sin luz de contorno (`rimA: 0`): en primer plano el contorno dibujaba una raya gris entre el cuerpo y el brazo.
- **«Los escenarios parecen de plastilina de mala calidad»:** lo que más cambia el resultado:
  1. **Texturas con relieve** (`parts/w1b_pbr.js`): cada textura se pinta en color y en altura (bumpMap). Hay:
     - sillería con juntas hundidas y grietas;
     - mármol con vetas;
     - tablones con veta y nudos;
     - adoquines mojados;
     - revoco;
     - tejas;
     - trama de tela.
  2. **Mapa de entorno PMREM**, con `scene.environmentIntensity` por ambiente: el oro pasa a ser metal de verdad (metalness .85) y el mármol y los adoquines mojados reflejan.
  3. **Oclusión ambiental `GTAOPass`** (viene en `three_post.js`): sombras de contacto en rincones, pies de columnas y juntas.
  4. **Cantos menos redondeados** (`RB` con radio por defecto .02) y **contorno de tinta más fino** (k .0012).
  5. **Menos saturación** en la gradación (mezcla .98, no 1.14) y colores apagados en vez de primarios puros.
  6. **Detalle:**
     - tapiz con pliegues de verdad (geometría ondulada) y flecos;
     - arquería gótica entre columnas;
     - mantel con caída plisada;
     - barcos con castillos abiertos y jarcia.
  - Quita los haces de luz transparentes con GTAO: los toma como superficies y salen como barras negras.
  - Coste: el fotograma pasa de unos 3 s a 6–7 s en previsualización.

### Voz real más larga de lo pedido (72, 17-11-2026)
- El MP3 de «Stickmans» duraba 69,4 s y el usuario quería 63–67 s.
- **No se acelera la voz.** Se acortan solo las pausas largas: cada silencio de más de 0,30 s se queda en 0,30 s más el 40 % de lo que sobraba (ffmpeg `silencedetect` a -38 dB, d = 0,18).
- Con eso se ganaron 2,9 s y la voz quedó en 66,5 s. El vídeo dura 66,9 s, sin oír cortes.
- Después, `sync_voice.py` con el WAV recortado y `check_sync.py`: 0 líneas dudosas.
- **Renders de más de 2 h:** lánzalos desacoplados (`setsid nohup node render.js full 4 … &`). Para que avise al terminar, usa una espera en segundo plano (`until grep -q "^frames" log`): las tareas en segundo plano se cortan a las 2 h.

### Revisión del render final del 72 (17-11-2026): fallos que solo se ven en el vídeo entero
- **Bloques negros enormes (18,3 s y 20,9 s).** Un solo píxel NaN de la escena se convierte, con el `UnrealBloomPass`, en un rectángulo negro de media pantalla.
  - No es geometría: no aparece al hacer raycast ni al renderizar sin post. Se encuentra apagando los pases uno a uno (`W2.comp.passes[i].enabled = false`).
  - Arreglo fijo en `w5_api.js`: un pase de saneado antes del bloom. Con `isnan`/`isinf`, cambia el píxel malo por la media de sus vecinos.
  - Detector: `python3 -I scripts/blackblock.py <proyecto> [i0] [i1]` cuenta los píxeles de negro puro. Da falsos positivos con la tinta de los contornos y con los fundidos a negro; mira la hoja de los marcados.
- **Transición `whip` o `push` entre zonas lejanas del mundo.** La cámara cruza el mapa: de la sala de guerra (x = 60) al puerto (x = 300) pasaba por la plaza de noche y por el cielo.
  - Entre zonas distintas, usa `swish`, que gira sin moverse de sitio, o `cut`.
  - Usa `cut` si al plano anterior le pueden aparecer personajes pegados a la cámara al girar: con `blurChars: false` se ven nítidos y enormes, de espaldas.
- **Cabezas cortadas por el borde de arriba en un alejamiento.** El plano empezaba en el mapa y los nobles salían decapitados durante 0,5 s.
  - Arreglo: que entren andando desde los lados (`walkPose`) justo cuando la cabeza ya cabe. El momento se calcula con `frame.py`.
  - No los hagas aparecer de golpe.
- **Puntas del gorro del bufón tapando cabezas de nobles al fondo.** El gorro v2 mide unos ±0,85 m. En la proyección, quien esté detrás a menos de unos 0,2 rad del eje del bufón queda tapado.
  - Si la cámara se aleja (travelling hacia atrás), los del fondo convergen hacia el bufón y siempre acaban tapados.
  - En ese caso quítalos del plano, o sepáralos más de ±2 m si la cámara está quieta.
- **Re-render parcial:** `FRAMES=lista.json node render.js full 4` con los índices afectados. Incluye la transición de entrada y la de salida de cada escena que cambies: la transición dibuja el último fotograma de la escena anterior.

### 73 · El hombre que se mandó por correo (18-11-2026): lo aprendido
- **Personaje dentro de una caja abierta:** tablones bajos del frente, postes y herrajes en la capa FG (`fg()`), suelo de la caja y piernas cruzadas con los pies 0,49 m por debajo del suelo de la caja (si no, flota), sombra de contacto propia y luz de linterna. Así no parece superpuesto.
- **Llorar = cara triste, no cara seria + lágrimas:** `face: 'closed'`, `mouth: 'sad'` (nuevo en stick.js), `browTilt: -1`, y gotas pequeñas que nacen en el rabillo (`tears2d` con `toScr`). Las lágrimas grandes antiguas parecían un fallo.
- **«A oscuras»:** negro TOTAL (opacidad 1) y luego solo los ojos, del tamaño de los del personaje. Con negro al 90 % se veía el chico detrás y el usuario no lo entendió.
- **Render que falla con «Target crashed»:** casi siempre es el DISCO lleno (cuota de la sesión). Mira `df -h /tmp`; borra frames de vídeos ya entregados (pide permiso al usuario: el modo automático lo bloquea) y usa 2 workers.
- Deriva el decorado por zonas (`zone()` + `setMood`) para que cada sitio comparta coordenadas sin estorbarse.
- **No recortes el principio del MP3 a ojo.** En el 73 quité 2,33 s «de silencio» y eran «Este hombre se metió…»: el vídeo empezaba a mitad de frase. Mide la energía de los primeros 3 s antes de recortar (o no recortes: `sync_voice.py` ya ajusta el arranque).
- Arreglo barato si pasa: voz entera + `LINE_STARTS` (salidas antiguas + desfase) para que de la línea 2 en adelante todo quede desplazado un número entero de fotogramas; renombra los fotogramas viejos (+N) y re-renderiza solo la escena 1.
- **No fuerces `LINE_STARTS` con tiempos de una sincronización anterior** sin comprobarlos contra las pausas reales (`silencedetect`). En el 73 eso dejó los subtítulos una frase por detrás durante 33 s.
- **«Target crashed» con trap del Compositor (dmesg):** filtros CSS (`filter: blur()` o `brightness()`) sobre grupos SVG enormes en primeros planos. Quítalos en esos planos.
- Si un navegador con 2 pestañas se cae, lanza 2 navegadores de 1 pestaña con reintento (`loop6.sh`).

## Lecciones del 74 (primer vídeo con escenarios de Blender, 21-11-2026)
- **Flujo:** `blender/lago.py` (bpy, coordenadas de three.js convertidas al final) → `lago.glb` + `layout.json` → `mkglb.py` lo embebe en base64 (`glb_lago.js`; file:// no deja hacer fetch) → `GLTFLoader.parse`. El `index.html` carga `sc74.js` y `core3d.js` DESPUÉS de que el GLB esté listo (`window.READY`).
- **three.js r170** (el bundle `three_post.js` del motor). Si se recompila con GLTFLoader, usar la misma versión: con r160 `NeutralToneMapping` no existe y todo sale mal.
- **Hay que añadir `scene.add(gltf.scene)`**: los clones se veían y los originales no.
- **Colores de vértice:** exportar con `export_vertex_color='ACTIVE'` y poner el atributo como activo/render; si no, sale un COLOR_0 blanco.
- **Normales:** `bmesh.ops.recalc_face_normals` en mallas cerradas (si no, la sección se ve «por dentro»). En superficies abiertas (cuenca) usar `side: DoubleSide` para que la luz no salga negra.
- **Booleanos en Blender meten un mapa UV a cero** en toda la malla: rehacer las UV en three.js (boxUV) aunque exista `uv`.
- **GTAO:** toda malla propia necesita `normal` (si no, el agua sale casi negra) y hay que OCULTAR las transparentes (cascada, chorro, bruma) mientras se calcula, o salen rectángulos negros.
- **Shaders:** `smoothstep(a,b,x)` con a>b es indefinido (NaN → negro). `atan()` corta en ±π: para espirales usar `cos/sin` del ángulo como coordenada de ruido, o sale una costura recta.
- Suelos «infinitos» de horizonte: que no tapen otras zonas del mundo (el diorama en sección estaba a x = 3000).
- **Revisión del render completo del 74 (fallos que se escaparon a los previews):** (1) grietas dibujadas como rayos negros desde un punto = parecen una araña; en un techo, grietas finas, casi horizontales, color roca con halo claro y ramas cortas. (2) Cuando la cámara se aleja de un corte, comprobar que el encuadre nunca baja del fondo del bloque (franja gris vacía): limitar la altura con `y >= fondo + tan(fov/2)·dist`. (3) Los planos de agua que inundan un corte no pueden pasar de la cara del corte (ZF). (4) Niebla de cascada con sprites pequeños (≤18 m) y opacidad ≤ .17; si no, son manchas blancas. (5) El desenfoque de movimiento (`TR.blur`) en un plano largo lo hace ilegible: máximo 2–3 y solo en el centro del movimiento. (6) Grupos de personajes: dejar libre la franja del subtítulo (ninguna cabeza detrás de la palabra).
- **Revisión del render completo del 75 (Poyais):** (1) **`cam()` NO debe dibujar el 3D**: si `W.render()` va dentro de `cam()`, todo lo que la escena mueve DESPUÉS (bolsas de dinero, cartel que cae, edificios que se derrumban, bonos que llueven) no sale nunca, porque `setup()` lo vuelve a esconder en el fotograma siguiente; en el 75, MacGregor flotaba en el aire sin su montaña de bolsas. Solución: `cam()` solo coloca la cámara y al final del `sc*.js` se envuelve cada escena para dibujar al terminar: `Object.keys(S).forEach(k => { const f = S[k]; S[k] = (t, D, B) => { const r = f(t, D, B); W.render(); return r; }; });`. (2) Un plano de «se derrumba todo» no puede tener palmeras ni farolas entre la cámara y los decorados: esconder las de delante en ese plano y usar 2–3 planos cortos, uno por edificio que cae. (3) Velas de barco: nunca elipsoides apilados (parecen muñecos de nieve); lona rectangular colgada de la verga con una panza en el centro.
> **Desde el 28-11-2026 la cámara y la animación siguen `references/camara_animacion.md` (cámara siempre viva con `followcam.js`, 0 recortes comprobados con `check_cam`, personajes con `life.js`).** Lo de abajo es el complemento de montaje.

### Cámara «mezcla» (24-11-2026) — ⛔ ANULADA en sus cortes secos
> **⛔ Regla del usuario (09-12-2026, manda sobre todo lo demás): MÁXIMO 2 CORTES EN TODO EL VÍDEO.** Entre planos la cámara VIAJA (vuelo, giro, alejarse/acercarse) con una cámara global encadenada (`mv`/`fly`, ver `lessons.md` «82 v2 · Sin cortes»). Los cortes solo para un cambio de lugar real. Lo de abajo solo vale para cómo se mueve la cámara DENTRO de cada encuadre (acercamiento, deriva, plano de situación); los «cortes secos cada 1,4–2,6 s» ya NO se hacen: ese cambio de encuadre se hace con un movimiento de cámara.

Histórico: Análisis completo en `archivoraro_archivo/referencias/ref_99_analisis.md`.
- **Dentro de una escena (mismo sitio): cortes secos** (`'cut'`, y `CFG.flash = false`: la referencia no hace destello). Un plano nuevo cada **1,4–2,6 s** (cada 2–4 palabras), cambiando tamaño o ángulo: primer plano → por encima del hombro → detalle de objeto → plano de grupo…
- **Cada plano se mueve**: acercamiento lento del **3–6 %** (outCubic) + deriva lateral pequeña. Nunca cámara fija.
- **Al cambiar de sitio (escena nueva): nuestras transiciones** `fly` / `whip` / `swish` (las de la cuenta 3D), con desenfoque de movimiento. Reglas de siempre: `swish` entre zonas con paredes, `glide` si alguien habla en la primera sílaba.
- **Plano de situación** al llegar a un sitio nuevo (fachada, exterior): acercamiento fuerte + grúa hacia arriba (**×1,4 en 3–4 s**), con alguien desenfocado cruzando por delante.
- Fondo siempre desenfocado y personaje nítido.

## Personajes estilo «.99» (pedido del usuario 24-11-2026) — `engine_3d/pj99/`
Personajes 2D con el acabado aprobado del tendero (`tendero2d.js`): cabeza esfera crema con borde de luz frío a la izquierda y sombra cálida abajo a la derecha, contorno casi negro `#1e1313` (24–30 px, más grueso abajo a la derecha), cuerpo con sombra interior, franja oscura bajo la cabeza, cejas gruesas en bloque, ojos de párpado con media pupila, sombreros con brillo fino en el borde y sombra sobre el ala. Coordenadas: fotograma 1170×2080, cabeza en (590,775) R 375.
- `pjt.js` → `pjT(opciones)`: constructor común (cuerpo `bodyPath`, piernas `legs`, brazos `armL/armR/armW`, colores `top`/`hatC`, capas `back/under/bodyIn/front/headIn/faceTop/hat`, cara `brow/lashes/lips/cheeks/freckles/gap`). Expresiones: `serio, feliz, picaro, sorpresa, preocupado`. **Caras de la referencia de los piratas (12, `caras_ref.js` cargado tras `pjt.js`):** `decidido, contento, chulo` (por defecto del protagonista), `susto, ahogo, deadpan, rabia, silbar, paz, grito, presion, fija`; ver `ref_piratas_queso.md` §9.
- `models.js`: piezas (cuerpos `BODY.gordo/fuerte/nina/anciano/gabardina`, `PACO_BODY` flaco, `REM_BODY` reloj de arena, bigotes `MUST.morsa/fino`, `mustache()`, `glasses()`) y modelos de prueba: Paco, Doña Remedios, Don Anselmo, Bruno, Lucía, Tomás, Carmen, Sargento Ruiz (`catalogo_modelos_v2.jpg`), General, Rey y Chef (`militar_rey_chef_v2.jpg`, `rey_chef_v3.jpg`), Juez y Millonario (`juez_millonario_v2.jpg`), Legionario, Minero y Pirata (`romano_minero_pirata.jpg`; `metalDefs()` degradados de metal/madera/oro; `BODY_JUEZ` toga hasta el suelo, `BODY_MILL` tonel; cuerpos `BODY_MIL`, `BODY_REY` con capa hasta el suelo, `BODY_CHEF` en pera).
- **REGLA DEL USUARIO: los modelos del catálogo NO se reutilizan tal cual en los vídeos.** Para cada vídeo se diseñan personajes NUEVOS según la historia (época, país, oficio, edad, clase social, carácter) combinando y adaptando las piezas: **silueta distinta para cada personaje** (no todos con el mismo cuerpo), sombrero/pelo, vello facial, ropa con 3–5 detalles con sentido, atrezo propio.
- **Los personajes evolucionan con la historia**: si pasa el tiempo, envejecen (canas, gafas, bastón); si se arruinan o se hacen ricos, cambia la ropa; heridas, suciedad, uniforme nuevo… Lo que cambia se ve.
- Siempre bocetos primero (cuerpo entero + 5 expresiones) junto al tendero para comparar el acabado, y esperar el «sí».
- Nunca copiar personajes de vídeos de referencia: solo el estilo.
- **Contorno (v2, 24-11-2026)**: `pjOutline()` añade un contorno exterior de la silueta con filtro (dilatar + desplazar 3,5 px): más grueso abajo a la derecha y más fino arriba a la izquierda, borde algo suave. Las patas y los brazos quedan FUERA del filtro (siguen finos). Línea de la cabeza 20 px + dos arcos de sombra que la engordan abajo a la derecha + filo claro arriba a la izquierda. Brillo suave arriba a la izquierda del cuerpo. Catálogo: `catalogo_modelos_v2.jpg`.
- **Piernas largas** (pedido del usuario 24-11-2026: con +75 px «siguen igual»): `pjT` sube cuerpo y cabeza `legX` = **380 px** (window.PJ_LEG; con 480 el usuario pidió un 14 % menos) y deja los pies en el suelo (y = 2100) → piernas ≈ 30 % de la altura. En 3D la altura total (cabeza a pies) = h metros con escala `(a.y − b.y) / (1700 + PJ_LEG)`. Escala del decorado REAL (puerta 2,25 m): personajes 1,8 m, portero 2 m.
- **Sin coloretes** (pedido del usuario 24-11-2026): no poner mofletes rosados a ningún personaje (`cheeks` desactivado en `pjT`).
- **Objetos en la mano** (pedido 24-11-2026): el objeto pasa POR DENTRO del puño (mango visible por encima y por debajo de la mano bola, la mano se dibuja encima), con volumen (degradado, brillo, sombra), contorno y detalles (anillas, nudos, textura). Ejemplos: mazo del juez y saco de dinero del millonario en `models.js`. Nada cortado por el borde del encuadre.
- **EXIGENCIA DEL USUARIO (24-11-2026): cada modelo nuevo se entrega YA BIEN HECHO a la primera, nunca básico.** Antes de enseñarlo, revisa a 2× cada zona y corrige tú: (1) nivel de detalle como el rey/chef v3 — 6–10 detalles con volumen (degradados de metal/madera/oro con `metalDefs()`, brillos, sombras, remaches, costuras, texturas, pliegues); (2) objetos agarrados por dentro del puño y dentro del encuadre; (3) nada flotando ni pegado en sitios raros (animales posados sobre algo que se vea: el hombro queda tapado por la cabeza → sobre el ala del sombrero); (4) nada que tape mal la cara ni rasgos que asomen (el parche cubre el ojo en TODAS las expresiones); (5) manchas/hollín como manchas suaves, nunca trazos que parezcan cejas; (6) sombra de contacto en el suelo; (7) comprobar las 5 expresiones.
