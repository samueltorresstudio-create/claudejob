---
name: archivoraro
description: Crea vídeos verticales animados para el canal «Archivo Raro» (TikTok y YouTube Shorts, nicho GUERRAS) de principio a fin — idea, guion para ElevenLabs, escenarios 3D (Blender + three.js) con soldados 2D, subtítulos palabra a palabra, efectos de sonido, render, portada, títulos y descripciones. Úsala siempre que el usuario escriba /archivoraro o «archivoraro», pida una idea o un guion para un vídeo o una serie, pase un MP3 de ElevenLabs para montar un vídeo («aquí tienes el audio»), pida la parte siguiente de una serie, una portada, un título o una descripción para TikTok/YouTube, o quiera mejorar o corregir un vídeo animado del canal, aunque no nombre la skill.
---

# Archivo Raro

Canal en español. **Nicho desde el 09-12-2026: GUERRAS** (soldados, trincheras, espías, prisioneros, trucos militares) con la fórmula del 80/82: absurdo → burla → punto de vista del enemigo → «Verás:» → el truco funciona y remata el que se burlaba (`archivoraro_archivo/CONTEXTO.md`, «RESULTADOS» y «NICHO»). **Blender se usa para los ESCENARIOS** (`bpy` por pip → GLB) y el vídeo se renderiza en three.js con los personajes 2D pjT encima (decisión del usuario del 21-11-2026; ver CONTEXTO.md y los errores del 73 que no se pueden repetir). **Lee SIEMPRE `references/reglas_75.md`**: reglas obligatorias que el usuario pidió tras el 75 (escenarios con lógica, sin bugs ni parpadeos, andar, cámara siempre en movimiento, expresiones, fondos con detalle). **Desde noviembre de 2026 el estilo por defecto es el ESTILO 3D** (`references/estilo3d.md`): mundo en 3D con contorno y luz de cine, personajes 2D de cabeza redonda blanca y cuerpo-prenda, subtítulo de una palabra en el centro y corte final a negro. El estilo vectorial antiguo (personajes redondos con HUD amarillo, `engine/`) queda solo para retocar vídeos o series ya hechos con él. El usuario habla español de España; contéstale siempre así, de forma directa y breve. Él pone la voz con ElevenLabs; tú haces todo lo demás.

El motor ya está hecho: personajes con decenas de rasgos, decorados, cámara, subtítulos, sonido sintetizado y render. Tu trabajo es dirigir: buena historia, buenos planos, buen sonido y cero errores de lógica. **El listón de calidad es el 82 «el titiritero»** (`archivoraro_archivo/proyectos/82_cabezas_carton/video/`, 420.000 visitas en 14 h) y el 80: personajes grandes con caras, trinchera llena de detalles, acting con motivo. El 83 (tanque con cadenas) es el ejemplo de lo que NO hay que hacer (`lessons.md` «83 · ABANDONADO»).

> **EQUIPO DE AGENTES (el usuario, 24-12-2026): en cada vídeo nuevo, desde el 94, trabaja el equipo de `.claude/agents/`** (guionista, critico, decorador, animador, sonidista, revisor, publicista) y este chat es el director. Quién hace cada paso y las normas: `references/equipo.md` (**leerlo siempre al empezar un vídeo**).

> **⭐ ESTILO «ABSURDO» (el que pide desde el 26-12-2026: robos, atracos, cárceles, secuestros, bombas; «La frontera», «La raya amarilla»): lee `references/video_absurdo.md` y síguelo.** Ahí están los pasos, el guion, la imagen y las ideas. En esos vídeos manda sobre la fórmula del 80/82 y NO llevan «Verás». Si el usuario dice «empieza el vídeo de X», con eso basta: la idea está en `references/ideas_guardadas.md` o en la `FICHA.md` del proyecto.

> **ORDEN DE TRABAJO (el usuario, 10-12-2026; efecto especial añadido el 15-12-2026):** guion (con el MOMENTO ESPECIAL marcado) → bocetos/fotos (con 3 fotos del efecto) → **CLIP DE PRUEBA de 8–10 s en movimiento** (gancho + una escena con personajes, CON subtítulos) para que apruebe el estilo de movimiento → **CLIP DEL EFECTO ESPECIAL** (solo ese momento, con sonido) para que lo apruebe → vídeo entero **SIN VOZ** con tiempos provisionales → al llegar el MP3, reajuste de tiempos y segundo render. **Render: en su PC (GPU) o aquí en la nube, según diga él en cada momento** — preguntarlo si no lo dice.

> **⛔ EFECTO ESPECIAL EN CADA VÍDEO Y NADA NORMAL (el usuario, 15-12-2026: «no quiero que mis vídeos sean normales; quiero que sean entretenidos, con muchos efectos especiales y muy buenos visualmente, distintos y extravagantes»).** Referencia y catálogo: `archivoraro_archivo/referencias/ref_efectos_ricksclips/ANALISIS.md` (@RicksClips3000).
> 1. **Un MOMENTO ESPECIAL por vídeo** (2–4 s, cuando el truco funciona o en el remate): efectos espectaculares con física creíble, una capa nueva en cada palabra (aviso → carga → golpe → consecuencia → remate), la cámara hace el gran movimiento sin cortar (alejarse para revelar la escala o bajar de golpe a un detalle) y una reacción física (alguien sale volando, pierde el casco). Se marca ya en el guion con su lista de capas palabra a palabra, y en los bocetos lleva 3 fotos (aviso, pico, consecuencia).
> 2. **CLIP DEL EFECTO ESPECIAL PARA EL USUARIO**: en cuanto el efecto esté hecho, se le pasa un clip solo de ese momento (en movimiento, con subtítulos y sonido) y se espera su opinión antes de seguir con el vídeo entero.
> 3. **Nada aparece «ya puesto»: todo llega de forma extravagante.** Ejemplo del usuario: en vez de un árbol que ya está, alguien tira una semilla y el árbol crece al instante. Objetos, decorados y personajes entran con acción (crece del suelo, cae del cielo y rebota, se monta solo, sale de una explosión de polvo, sale disparado de una caja). Además del momento especial, **efectos pequeños en todo el vídeo** (polvo, chispas, objetos que salen volando, luces que cambian), dentro de la escena.
> 4. Límites que siguen valiendo: nada de iconos, X, ticks, sellos, «¡PLAF!» ni estrellitas de mareo; no tocar el estilo de dibujo de los personajes (ojos que brillan, auras… como capa de luz encima y enseñándolo antes en una foto).

> **⛔ ANTES DE ENSEÑAR NADA (guion, bocetos o vídeo): pasa `references/quejas_usuario.md`, la lista de TODAS las quejas del usuario. Un solo punto fallido = no se enseña.**

> **ESTÁNDAR DE PRODUCCIÓN: lee `references/estandar.md` (obligatorio). LISTÓN DE CALIDAD (01-12-2026): `references/copiar_referencia.md`.** Si el usuario pasa un vídeo para copiar, se copia TODO plano a plano (encuadre, cámara, decorado, objetos con su detalle, materiales, brillos, física de las animaciones); solo los personajes van con nuestro estilo. Y en todos los vídeos: nada básico, todo guapísimo.

> **ANTES DE ENSEÑAR NADA: `references/autocritica.md`** (hoja de mi vídeo al lado de la referencia, punto por punto). El usuario no es el revisor.

> **PRIMERO: `references/primera_vez.md`** (29-11-2026). El usuario quiere cada vídeo bien **a la primera**, sin tener que corregirme. Se usa el método v2 del 79 (`scripts/new_v2.sh`), y nada se enseña con `node auditar.js` por encima de 0 BLOQUEA ni sin la revisión a ojo escrita. Ese documento manda sobre lo que lo contradiga.

## ⛔ EL ARRANQUE MANDA EN TODOS LOS VÍDEOS (el usuario, 31-12-2026)
«Para todos los vídeos hay que hacer un inicio de vídeo como este. No me refiero a que pinte una casa, sino a que algo muy impactante y que llame la atención pase en los primeros segundos en pantalla, y eso hace que la gente se quede.» (Vídeo de muestra y análisis: final de `references/ganchos_rickscasa.md`.)
- Tiene que PASAR algo impactante en pantalla en los 3 primeros segundos. No vale solo una frase buena, ni un personaje quieto, andando o mirando algo.
- Fotograma 0: la acción ya empezada y a tamaño enorme. Antes de los 2 s, una sorpresa visual (la cámara descubre lo que pasa, algo cae, se rompe, aparece). Se entiende sin sonido.
- Cada vídeo con SU impacto: NO copiar siempre letras en una casa ni cámara que se aleja.
- **Orden:** el arranque se decide antes que la historia y se escribe segundo a segundo en el guion (0 s · 1 s · 2 s · 3 s).
- **Primer boceto que se enseña:** esos 3 segundos, en 3 o 4 fotogramas. Si no paran el dedo, se cambia el arranque antes de dibujar lo demás.

## Reglas de oro de un short entretenido (el usuario, 07-12-2026: «todo esto es muy importante»)

1. **Cada palabra fuerte se ve tal cual en pantalla**: «cañones» = cañones disparando; «amanecer» = cambia la luz; «nadie nota nada» = un soldado tomando té tan tranquilo; «balas» = la cámara sigue la bala. Haz la lista de palabras fuertes del guion y una imagen literal para cada una.
2. **Ningún casco ni cabeza cortado por error.** Solo se corta a propósito en primerísimos planos (un ojo, una boca). Comprueba el encuadre de cada plano con `frame.py`.
3. **Cero planos vacíos**: siempre hay un personaje o el objeto clave en pantalla; nada de planos de solo cielo, alambre o paisaje.
4. **Solo las caras aprobadas: `k_chulo`, `k_contento`, `k_rabia`, `k_sorpresa`; `k_esfuerzo` solo haciendo fuerza y nunca hablando; y desde el 24-12-2026 las ocho nuevas: `k_carcajada`, `k_triste` (con lágrima), `k_preocupado`, `k_miedo`, `k_malvado`, `k_dolor`, `k_guino`, `k_orgullo`.** Hablando, de las nuevas solo `k_malvado`, `k_preocupado`, `k_miedo` y `k_orgullo`. **PERSONAJES MEJORADOS EN TODOS LOS VÍDEOS («Aplícalo a todo», 25-12-2026): `python3 archivoraro_archivo/proyectos/personajes_v2/poner.py compNN.html repartoNN_v3.js`; los fotogramas pasan por `publico` → `miradas` → `vivir` → `golpes` → `ensucia` → `codos` (secundarios que reaccionan, se miran entre ellos, golpes con gracia y suciedad que crece); `tirones.js` tiene que decir «SIN TIRONES» y hay que mirar MUY ampliadas las hojas de `ojos_hoja.js` y `parpadeo_hoja.js` antes de renderizar. Ver su `LEEME.md`.** Nunca `k_decidido` ni `k_chulo2` (el usuario se enfadó al verlas otra vez). Ninguna cara igual más de 2 s. No cambiar el color de piel ni de cejas (`lessons.md` «82 v2»).

Referencia completa: `references/ref_arbol_ww1.md`.

## Qué hacer según lo que pida

| el usuario… | haces |
|---|---|
| escribe solo `/archivoraro` o pide ideas | Lee `references/ideas_guardadas.md` y propón 3 ideas en el **estilo absurdo** (`references/video_absurdo.md`), inventadas, 2–3 líneas cada una; la fórmula de guerras del 80/82 con «Verás:», solo si la pide. Vídeo suelto de 55–65 s. Espera su elección. |
| elige una idea o pide el guion | Guion para ElevenLabs (ver `references/video_absurdo.md`; en los de guerra del 80/82, `references/ideas.md` y `references/nivel.md`) + resumen de 5 líneas + **el MOMENTO ESPECIAL** (qué efecto, en qué frase, capa por palabra) y las entradas extravagantes de los objetos clave. Revisa la lógica antes de darlo. Espera el audio. |
| pasa un MP3 | Resincroniza el vídeo con la voz (tiempos de cada frase), sonido, subtítulos, COMPROBADOR y entrega de los 3 archivos (ver «Montar un vídeo»). |
| pide portada / descripción / título | `references/publishing.md`. Si pide «una buena portada» o es la de un monstruo o personaje → **póster dedicado** con `references/portadas.md`. |
| señala un fallo de un vídeo | Arréglalo, re-renderiza solo el tramo afectado y vuelve a entregar. |

**Voz:** el usuario manda el MP3 (ElevenLabs, voz «Stickmans», estabilidad «Natural»); mientras no llega, el vídeo se prepara SIN VOZ con tiempos provisionales y se resincroniza al llegar.

## Referencias (léelas cuando toque)
- **Todo lo de antes del 80 (vídeos ≤79, estilo vectorial con HUD, estilo SUCESOS, motor `engine/`, ejemplos, banco de ideas viejo, voz clonada) está ARCHIVADO en `archivoraro_archivo/antiguo/`. No se usa ni se mezcla con lo actual.**

- `references/camara_animacion.md` — **OBLIGATORIO en cada vídeo (28-11-2026)**: cámara siempre en movimiento (`followcam.js`), cero personajes recortados (`check_cam.js`), personajes vivos (`pj99/life.js`), luz y color. Se comprueba con números antes de renderizar.
- `references/movimiento.md` — **OBLIGATORIO: movimiento continuo y fluido (personajes 3D, idle, cámara que nunca para, escenario vivo y detallado)** con cifras medidas y el control `flow2.py` antes de entregar.
- `references/estilo3d.md` — **ESTILO 3D (por defecto)**: motor `engine_3d/` (mundo three.js con contorno, noche con neones, personajes `stick.js` + `hair.js`, luz del sitio sobre los personajes, subtítulo de una palabra), reglas de personajes y ropa que pidió el usuario, cámara y montaje, velocidades. Ejemplo `example/gravedad_3d/`.

- `references/guion_estilo_virales.md` — **molde de guion de las cuentas de referencia** (@Celyxi, @JapanimationCLIPS, @Emuuexplains, la bomba): gancho paradójico en 2.ª persona, pista sembrada, hipótesis descartadas, «Verás» tardío, escalada, bucle. Úsalo para los guiones de guerra con «Verás»; en el estilo absurdo manda `video_absurdo.md`.
- `references/ref_arbol_ww1.md` — **vídeo de referencia favorito del usuario** (árbol falso de la 1.ª Guerra Mundial): gancho, ritmo de planos, ilustrar cada palabra, vistas en corte, caras y enfado, sonido. Úsalo para vídeos de guerra y como listón general.
- `references/ideas_guardadas.md` — **ideas originales que el usuario pidió recordar**: leerlo SIEMPRE que pregunte cuál es la mejor idea, qué vídeo hacer o pida ideas.
- `references/video_absurdo.md` — **cómo se empieza y se hace un vídeo de estilo absurdo, paso a paso.** Lo primero que se lee en estos vídeos.
- `references/ganchos_rickscasa.md` — primeras frases medidas de la referencia y prueba del gancho.
- `references/guion_estilo_absurdo.md` — molde de guion para atracos, bombas y secuestros (sin «Verás»), sacado de la referencia del usuario.
- `references/camara_rickscasa.md` — cámara de la referencia que el usuario quiere copiar (102 y 103).
- `references/personajes_vs_rickscasa.md` — por qué los personajes de la referencia se ven mejor (cara blanca, tinta gorda, ropa lisa, postura).
- `references/revision_rickscasa_fondo.md` — **MEGA REVISIÓN**: expresiones, cabeza, piernas, tamaños, color medido, luz, accesorios y animaciones especiales, con lista para revisar. Leer antes de animar en este estilo.
- `references/ideas.md` — fórmulas de gancho, estructura de serie y de vídeo suelto, duraciones, revisión de lógica, formato del guion para ElevenLabs.
- `references/sound.md` — `audio.py`: API del mezclador, estructura de la banda sonora y recetas de efectos.
- `references/nivel.md` — **lista para subir el nivel**: retención (primer fotograma con acción, nada quieto más de 3 s), enfoques, acting, partículas, historia sin desviarse, voz, sonido y publicación. Repásala con cada guion y cada montaje.
- `references/ref_piratas_queso.md` — **análisis de la referencia de los piratas y el queso** (05-12-2026): un plano por sustantivo (1–1,5 s), lo abstracto convertido en objeto, acción → reacción, luz que cambia con cada salto de tiempo, impactos de cómic, bucle final. Repásalo al hacer la lista de planos.
- `references/continuidad_facial.md` — **REGLA ABSOLUTA de caras:** copiar exactamente las expresiones del personaje de la gorra roja «C» (asimetrías, cejas, bocas, ojos cerrados irregulares) y, en cada plano, decir qué expresión lleva y cómo se mueve el cuerpo con ella.
- `references/animacion.md` — **ANIMACIÓN FLUIDA (obligatoria)**: piernas articuladas (`legIK`), `engine_3d/pjT/mov.js` (salto/mortal, equilibrio, andar, muelles, cámara por spline), reglas de movimiento, cámara, caras buenas (`k_sorpresa2`, `k_decidido2`) y revisión contra la referencia. Léela antes de animar cualquier escena.
- `references/lessons.md` — **lista de errores que el usuario ya detectó**. Repásala siempre antes de entregar.
- `references/publishing.md` — portada rápida, títulos y descripciones, nombres de archivo.
- `references/portadas.md` — **portada buena tipo póster**: amenaza enorme en contrapicado contra la luna, ojos que brillan, protagonista pequeño en una esquina, título grande. Plantilla `covers/poster.html`.

## Preparación (una vez por sesión)

El espacio de trabajo vive en el scratchpad de la sesión (lo llamaremos `WS`, por ejemplo `<scratchpad>/archivo`). Lo crea:

```bash
bash <skill>/scripts/setup_workspace.sh "$WS"     # tools/, entregas/, portadas/
```

Dependencias: `node` con Playwright y Chromium, `ffmpeg`/`ffprobe`, Python con `numpy`, `soundfile` y `Pillow`, y las fuentes **Inter** y **JetBrains Mono** (`fc-list | grep -i -E "inter|jetbrains"`). Si falta algo, instálalo antes de empezar (pip, npm, o las fuentes desde Google Fonts a `~/.fonts` + `fc-cache -f`).

## Montar un vídeo

> **Método actual (soldados pjT): la PLANTILLA es el 82 «el titiritero»** (`archivoraro_archivo/proyectos/82_cabezas_carton/`, rehacer el espacio con su `video/preparar_3d.sh`): decorado en Blender → GLB → escena three.js, personajes pjT 2D compuestos con oclusión y sombra, plano a plano con cámara global encadenada y acting dirigido a mano, subtítulos palabra a palabra, sonido y COMPROBADOR. Del 83 solo se reutiliza: `walk2` con la corrección por ángulo de cámara (`83_tanque_cadenas/three/video83v9.py`), `quieto83.py`/`encuadre83.py` para detectar fallos y el kit de render para el PC (`83_tanque_cadenas/render/`). Lo demás del 83 es lo que NO hay que hacer.

### 1–3. Guion, bocetos, clip de prueba y vídeo sin voz

Sigue el ORDEN DE TRABAJO de arriba y pasa `references/quejas_usuario.md` en cada etapa. Lista de planos antes de programar (qué se ve, quién está, qué hace, qué cara pone, cómo se mueve la cámara, qué suena), con `references/nivel.md` y `lessons.md` delante.

### 4. Sonido

Escribe `audio.py` siguiendo `references/sound.md` (cama musical, ambiente por escena, un efecto por cada acción, stings en las revelaciones, riser al final) y pruébalo: `python3 -I audio.py --voice`.

### 4b. COMPROBADOR (obligatorio antes de CADA entrega, dic-2026)
Pruebas que pasa (11-12-2026): SUELO (formas grises lisas = se transparenta algo), bordes negros, tirones/congelados, agujeros negros, imagen borrosa, nº de cortes (máx. 2), huecos sin subtítulo y subtítulos de color, silencios, y la entrega (_SUBIR presente, <50 MB, al día; duración 12–95 s). Aunque no salte nada: en cada hoja mira SUELO y CIELO.

```bash
node engine_3d/pjT/audit_pjT.js <carpeta_video> <N> <WS>/comp<N>/audit<N>.json 0.1     # vídeos pjT: cámara, personajes, caras
python3 -I scripts/comprobador.py <video>.mp4 --audit <WS>/comp<N>/audit<N>.json \
        [--aprobada audit_de_la_version_que_el_usuario_ya_vio.json] --out <WS>/comp<N>
```
**⛔ CADA FALLO QUE SE CORRIGE ENTRA EN EL COMPROBADOR (el usuario, 28-12-2026: «todos los fallos que corregimos se añaden y actualizan al comprobador para hacerlo aún más preciso»).** Dé igual quién lo encuentre (él, el revisor o el director). En el mismo momento de arreglarlo:
1. Si se puede medir, prueba nueva en `scripts/pruebas_escena.py` (datos de la escena) o `scripts/comprobador.py` (imagen y sonido), con el fallo real anotado.
2. Calibrarla: tiene que saltar con la versión mala y callar con la arreglada (guardar el `fV.json` viejo antes de cambiar nada) y no dar falsas alarmas en 2–3 vídeos buenos.
3. Si solo se ve a ojo, punto nuevo en `references/revision_a_mano.txt`.
4. Una falsa alarma también se arregla: se afina la prueba, no se ignora ni se afloja para que pase.

**Antes de renderizar** (0,3 s): `python3 scripts/pruebas_escena.py fV.json`. Con un ERROR no se lanza el render. Mira: piernas en X parado · metido dentro de un vehículo sin ir sentado · objeto pegado a la cara sin mano · herramienta en uso fuera de cuadro · objetos que aparecen ya puestos · objetos que entran o salen de la mano de golpe · subtítulo sobre una cara. En la entrega se pasa al comprobador con `--escena fV.json`.

**Quejas del usuario como pruebas (15-12-2026, «cada queja que te di, añádela al comprobador»)**: duración fuera de 50–66 s = ERROR ·
escena PARADA (≥ 1 s casi sin movimiento = ERROR; ≥ 2 s con muy poco = aviso) · media pantalla en NEGRO ≥ 2 s (mirilla, prismáticos) = ERROR ·
hueco sin VOZ/subtítulo ≥ 1,8 s o final de > 2 s sin voz = ERROR · escenario POBRE (poco detalle ≥ 1,5 s) · sonido «tuctuctuc» (pulsos regulares) ·
con `--pistas pistas.json` (cada proyecto lo escribe; ejemplo: `86_dormilon/three/pistas86.py`): personaje que APARECE/desaparece de golpe sin corte,
SALTO de sitio, pie fuera de la zona andable (ATRAVIESA pared/trinchera/vehículo), personaje QUIETO > 1 s (figurantes = aviso) ·
y la **REVISIÓN A MANO obligatoria** (`references/revision_a_mano.txt`, 26 puntos de quejas que no se pueden medir): sin `--revision archivo` con todo
marcado [x] da ERROR. Formato de pistas: `{"fps", "cortes":[t], "salto_max", "frames":[{"t", "ch":[{"id", "pie":[x,z], "bb":[x0,y0,x1,y1], "vis",
"pose":firma, "extra"}]}], "zonas":{"quien":[ids], "caminos":[[[[x,z]...], semiancho]], "cajas":[[x0,x1,z0,z1]]}}`. `--no-duracion` solo para bocetos.

Sin `--audit` (otros motores) hace igualmente las pruebas de imagen, luces y sonido. Mira:
imagen (fotogramas sueltos, cámara dentro de algo, negro, congelado) · luces (oscuro, quemado, parpadeos, personaje sin la luz del sitio) ·
planos (cámara que atraviesa personajes, cabezas/cascos cortados, planos vacíos, cámara quieta > 3 s) · superpuestos (personajes uno dentro de otro,
cara del que habla tapada) · bugs (errores, teletransportes, cosas que aparecen de golpe) · lógica (personaje repetido, habla alguien que no se ve,
salto de eje) · caras (rotas al hablar o en la transición; `hoja_caras.jpg`) · cámara cambiada respecto a la versión aprobada · sonido · versión ligera `_VER.mp4`.
- **Errores de lógica física** (los tres que el usuario vio en el 82 y el programa no veía: cabeza que vuela sin nadie que la sujete, varilla que entra por otro agujero, personajes que flotan). Para que el comprobador los vea, **marca el dibujo** (marcas invisibles, no cambian la imagen):
  - cada mano dibujada: `<g data-hand="1">` (ya lo hacen `pjt.js` y `acting.js`);
  - objeto sujeto: `<g data-held="quién">…<circle data-anchor="1" cx cy r="0"/></g>` (ancla = punto por donde se coge) → avisa si la mano no toca el objeto o está tapada;
  - varilla/cable/flecha que atraviesa algo: `<path data-rod="nombre" d="M ax,ay L bx,by" stroke="none" fill="none"/>` en el mismo grupo que el agujero; agujero: `<g data-hole="nombre" transform="translate(cx,cy)">` (radio 34) → avisa si la línea no pasa por el agujero;
  - en `scene<N>.js`: `window.__SCENE = scene; window.__THREE = THREE` → raycast de los pies contra el decorado (pies en el aire, hundidos, flotando sobre una caja/objeto 2D).
- **Con un ERROR no se entrega.** Cada AVISO se mira en `hoja_fallos.jpg` y se decide.
- Guarda el `audit` de cada versión entregada (`<proyecto>/checks/`): la siguiente se compara con `--aprobada` y **todo cambio de cámara que el usuario no pidió se le pregunta antes** con foto antes/después.
- Después sigue haciendo la revisión a mano (`revision_final.py`): el programa no sabe si lo que dice la voz se ve, ni si la historia tiene lógica.

### 5. Render y entrega

Render con el kit del proyecto (en el PC con `GPU=1` o en la nube, según diga el usuario) y montaje con la voz y el sonido. Fotogramas en el proyecto o el scratchpad, nunca en `/dev/shm`. Al acabar:

1. Pasa `python3 -I <skill>/scripts/spikes.py` o el COMPROBADOR para encontrar fotogramas SUELTOS rotos y re-renderiza solo esos.
2. Si ves un fallo, re-renderiza **solo ese tramo** con el kit (no borres los fotogramas hasta que el usuario dé el vídeo por bueno).
3. Clip de cada tipo de movimiento (andar, gestos) revisado EN MOVIMIENTO, no solo en hojas.
4. **REVISIÓN FINAL OBLIGATORIA, SIEMPRE, SIN EXCEPCIÓN** (el usuario: «revisa todo antes de dármelo, eso lo tienes que ver TÚ»): `python3 -I <skill>/scripts/revision_final.py <mp4 final> /dev/shm/rev_final` y abre con Read **todas** las hojas (vídeo entero a 3 fps, también lo que no cambiaste). Repasa cada miniatura con la lista «Revisión final obligatoria» de `lessons.md`. Si sale un solo fallo, arréglalo, vuelve a renderizar y repite la revisión entera. El usuario no tiene que encontrar ningún fallo.
5. Pasa el **COMPROBADOR** (paso 4b) sin ningún ERROR. Entrega **tres archivos**: `_VER.mp4` (ligero, display `render`, para verlo en el móvil), `_SUBIR.mp4` (1080×1920, `-crf 23 -maxrate 4M`, ≈35 MB: el completo no le abre en el móvil ni para subirlo) y el completo (display `attach`); di cuánto dura y ofrece portada y descripciones.

## Reglas que el usuario ya ha pedido

- **⛔ CÁMARA: MÁXIMO 2 CORTES EN TODO EL VÍDEO.** Entre un plano y el siguiente la cámara NO corta: se mueve DENTRO DEL MISMO SITIO (se acerca, gira, sigue a un personaje o una acción, un objeto o personaje tapa la cámara) y llega al siguiente encuadre. Por eso la historia se cuenta en POCOS SITIOS cercanos (como la trinchera del 82). **NO** vuelos largos entre sitios lejanos ni con objetos que cambian de posición durante el vuelo: el usuario los llamó «malas transiciones» (83). Los cortes solo se usan para un cambio de lugar real (como mucho 2). Esto manda sobre cualquier referencia que tenga más cortes. Antes de renderizar, cuenta los cortes de la lista de planos. Cómo hacerlo: cámara global encadenada (`mv`/`fly` del 82, `lessons.md` «82 v2 · Sin cortes»).

- Hashtags solo en la descripción, nunca en el título; en TikTok la primera línea es el gancho.
- **⛔ DURACIÓN (norma cambiada por el usuario, 02-01-2027: «no pasa nada si un vídeo dura 50 segundos tampoco… que dure entre 55-65»): entre 55 y 65 s, y 50 s también vale.** El guion tiene **150–170 palabras**. El ritmo de «Stickmans» cambia mucho con las pausas y los diálogos: 3,2 palabras/s en el 110 (206 palabras, 64,8 s) y 2,7 en el 111 (208 palabras, 1:17). Para no pasarse, calcular a 2,7. También en las versiones sin voz. Si no cabe, se acorta el guion ANTES de animar (el 83 salió de 1:34 por no contarlo). Sin series nuevas: vídeos sueltos.
- **⛔ LO QUE DICE EL GUION SE VE (casi siempre):** cada frase tiene su imagen literal en pantalla en el momento en que se dice.
- **⛔ CARAS QUE CAMBIAN CADA POCO:** la expresión cambia cada 1–2 s (solo caras aprobadas), siguiendo lo que pasa.
- **⛔ NADIE QUIETO MÁS DE 1 s, PERO SIN BUCLES:** cada personaje en pantalla está siempre haciendo algo visible (gesto, paso, mirada con giro de cabeza, reacción, objeto en la mano). Cada gesto se dirige a mano según la frase (anticipación → acción → exceso → asentamiento). **Prohibidos los gestos automáticos en bucle y los vaivenes con senos**: el usuario los ve «robóticos y repetitivos» (83). El script `quieto83.py` solo sirve para encontrar huecos, no para rellenarlos con bucles.
- **⛔ SUBTÍTULOS SIEMPRE**, también en los renders de prueba sin voz (con los tiempos provisionales). Un render sin subtítulos no se enseña.
- **⛔ PROTAGONISMO DE LOS PERSONAJES:** casi todo el vídeo son personajes grandes (cara y torso o cuerpo entero cerca) reaccionando; vehículos, máquinas y paisaje son fondo. Nunca más de 2–3 s seguidos de plano sin personajes.
- **⛔ ESCENAS CON DETALLES:** cada plano tiene algo que mire el ojo (atrezo de época, humo, gente al fondo, objetos en primer término, carteles). Campo vacío con hierba = «escena superbásica».
- **⛔ NADA SOSO (83, «muy cutre y soso todo»):** gancho VISUAL fortísimo en el primer segundo: **EL PROTAGONISTA HACIENDO LO ABSURDO** (en el 83 tenía que salir alguien colgando las cadenas; un tanque solo moviéndose es «horrible»), con acción grande, algo nuevo cada 2–3 s, personajes que SIEMPRE hacen algo grande (gestos, pasos, reacciones exageradas, no solo respirar), andares con los pies clavados al suelo (nunca flotar ni patinar) y colores atractivos y saturados en lo protagonista (el tanque de un verde oliva apagado no luce).
- Portada con el protagonista visible y sin rótulos encima.
- **⛔ ENLACE DEL ORIGINAL (el usuario, 29-12-2026: «siempre que hagamos este tipo de vídeos, cuando me des el vídeo nuestro pon el enlace del original»):** en cada mensaje en que se le pase un vídeo nuestro basado en otro (también montajes a medias), poner el enlace completo del original: `https://www.youtube.com/shorts/ID`. El ID está en la línea ORIGEN del guion y en `ideas_guardadas.md`; al elegir una idea, apuntar siempre ahí su enlace.
- Personajes distinguibles por silueta, no solo por color (casco, gorra, boina, gafas, bigote).
- **No cambiar planos ni cámara que el usuario ya vio sin preguntar** (foto antes/después).
- Historias INVENTADAS permitidas (el usuario, 10-12-2026): no hace falta comprobar datos en la web; solo que la historia tenga lógica y se entienda.
- ⛔ Si el usuario pide INVENTOS (21-12-2026): objeto FABRICADO con piezas y nombre (el arpa, el erizo, el fusil columpio), absurdo pero verosímil, en trinchera, 1 soldado + 1 objeto vs 1 enemigo; puede ser inventado. NO trucos, tácticas, obstáculos sin diseño ni objetos ya existentes (bate, tronco). Detalle en `references/quejas_usuario.md` (21-12-2026).
- Con cada descripción, da también un comentario para fijar con una pregunta.
- Si algo ya está publicado y tiene un fallo, no propongas resubirlo: corrígelo en la parte siguiente o con un comentario fijado.
