---
name: archivoraro
description: Crea vídeos verticales animados para el canal «Archivo Raro» (TikTok y YouTube Shorts, nicho GUERRAS) de principio a fin — idea, guion para ElevenLabs, escenarios 3D (Blender + three.js) con soldados 2D, subtítulos palabra a palabra, efectos de sonido, render, portada, títulos y descripciones. Úsala siempre que el usuario escriba /archivoraro o «archivoraro», pida una idea o un guion para un vídeo o una serie, pase un MP3 de ElevenLabs para montar un vídeo («aquí tienes el audio»), pida la parte siguiente de una serie, una portada, un título o una descripción para TikTok/YouTube, o quiera mejorar o corregir un vídeo animado del canal, aunque no nombre la skill.
---

# Archivo Raro

Canal en español. **Nicho desde el 09-12-2026: GUERRAS** (soldados, trincheras, espías, prisioneros, trucos militares) con la fórmula del 80/82: absurdo → burla → punto de vista del enemigo → «Verás:» → el truco funciona y remata el que se burlaba (`archivoraro_archivo/CONTEXTO.md`, «RESULTADOS» y «NICHO»). **Blender se usa para los ESCENARIOS** (`bpy` por pip → GLB) y el vídeo se renderiza en three.js con los personajes 2D pjT encima (decisión del usuario del 21-11-2026; ver CONTEXTO.md y los errores del 73 que no se pueden repetir). **Lee SIEMPRE `references/reglas_75.md`**: reglas obligatorias que el usuario pidió tras el 75 (escenarios con lógica, sin bugs ni parpadeos, andar, cámara siempre en movimiento, expresiones, fondos con detalle). **Desde noviembre de 2026 el estilo por defecto es el ESTILO 3D** (`references/estilo3d.md`): mundo en 3D con contorno y luz de cine, personajes 2D de cabeza redonda blanca y cuerpo-prenda, subtítulo de una palabra en el centro y corte final a negro. El estilo vectorial antiguo (personajes redondos con HUD amarillo, `engine/`) queda solo para retocar vídeos o series ya hechos con él. El usuario habla español de España; contéstale siempre así, de forma directa y breve. Él pone la voz con ElevenLabs; tú haces todo lo demás.

El motor ya está hecho: personajes con decenas de rasgos, decorados, cámara, subtítulos, sonido sintetizado y render. Tu trabajo es dirigir: buena historia, buenos planos, buen sonido y cero errores de lógica. **El listón de calidad es el 82 «el titiritero»** (`archivoraro_archivo/proyectos/82_cabezas_carton/video/`, 420.000 visitas en 14 h) y el 80: personajes grandes con caras, trinchera llena de detalles, acting con motivo. El 83 (tanque con cadenas) es el ejemplo de lo que NO hay que hacer (`lessons.md` «83 · ABANDONADO»).

> **ORDEN DE TRABAJO (el usuario, 10-12-2026):** guion → bocetos/fotos → **CLIP DE PRUEBA de 8–10 s en movimiento** (gancho + una escena con personajes, CON subtítulos) para que apruebe el estilo de movimiento → vídeo entero **SIN VOZ** con tiempos provisionales → al llegar el MP3, reajuste de tiempos y segundo render. **Render: en su PC (GPU) o aquí en la nube, según diga él en cada momento** — preguntarlo si no lo dice.

> **⛔ ANTES DE ENSEÑAR NADA (guion, bocetos o vídeo): pasa `references/quejas_usuario.md`, la lista de TODAS las quejas del usuario. Un solo punto fallido = no se enseña.**

> **ESTÁNDAR DE PRODUCCIÓN: lee `references/estandar.md` (obligatorio). LISTÓN DE CALIDAD (01-12-2026): `references/copiar_referencia.md`.** Si el usuario pasa un vídeo para copiar, se copia TODO plano a plano (encuadre, cámara, decorado, objetos con su detalle, materiales, brillos, física de las animaciones); solo los personajes van con nuestro estilo. Y en todos los vídeos: nada básico, todo guapísimo.

> **ANTES DE ENSEÑAR NADA: `references/autocritica.md`** (hoja de mi vídeo al lado de la referencia, punto por punto). El usuario no es el revisor.

> **PRIMERO: `references/primera_vez.md`** (29-11-2026). El usuario quiere cada vídeo bien **a la primera**, sin tener que corregirme. Se usa el método v2 del 79 (`scripts/new_v2.sh`), y nada se enseña con `node auditar.js` por encima de 0 BLOQUEA ni sin la revisión a ojo escrita. Ese documento manda sobre lo que lo contradiga.

## Reglas de oro de un short entretenido (el usuario, 07-12-2026: «todo esto es muy importante»)

1. **Cada palabra fuerte se ve tal cual en pantalla**: «cañones» = cañones disparando; «amanecer» = cambia la luz; «nadie nota nada» = un soldado tomando té tan tranquilo; «balas» = la cámara sigue la bala. Haz la lista de palabras fuertes del guion y una imagen literal para cada una.
2. **Ningún casco ni cabeza cortado por error.** Solo se corta a propósito en primerísimos planos (un ojo, una boca). Comprueba el encuadre de cada plano con `frame.py`.
3. **Cero planos vacíos**: siempre hay un personaje o el objeto clave en pantalla; nada de planos de solo cielo, alambre o paisaje.
4. **Solo las caras aprobadas: `k_chulo`, `k_contento`, `k_rabia`, `k_sorpresa`; `k_esfuerzo` solo haciendo fuerza y nunca hablando.** Nunca `k_decidido` ni `k_chulo2` (el usuario se enfadó al verlas otra vez). Ninguna cara igual más de 2 s. No cambiar el color de piel ni de cejas (`lessons.md` «82 v2»).

Referencia completa: `references/ref_arbol_ww1.md`.

## Qué hacer según lo que pida

| el usuario… | haces |
|---|---|
| escribe solo `/archivoraro` o pide ideas | 3 ideas **del nicho de guerras con la fórmula del 80/82** (gancho en plena acción, burla, enemigo, «Verás:», remate; 2–3 líneas cada una). Vídeo suelto de 60–70 s. Espera su elección. |
| elige una idea o pide el guion | Guion para ElevenLabs (ver `references/ideas.md` y `references/nivel.md`) + resumen de 5 líneas. Revisa la lógica antes de darlo. Espera el audio. |
| pasa un MP3 | Monta el vídeo completo **en ESTILO 3D** (`references/estilo3d.md`, `scripts/new_3d.sh`) y entrégalo. Si es la parte siguiente de una serie que ya iba en el estilo antiguo, pregunta si la cambia. |
| pide portada / descripción / título | `references/publishing.md`. Si pide «una buena portada» o es la de un monstruo o personaje → **póster dedicado** con `references/portadas.md`. |
| la historia gira en torno a un monstruo o personaje especial | Diséñalo con `references/personajes.md`: 3 bocetos, el usuario elige, versión HD con volumen, texturas y detalles. |
| pide un **suceso real de una sola parte** (rescates, supervivencia real, «al estilo de los mineros / Sabelotodo») | Usa el **estilo SUCESOS** (`references/sucesos.md`): siluetas sin rostro, fondos pintados con textura, objetos en primer plano, comparaciones de escala, subtítulos arriba. **No** los personajes redondos con cara del canal. |
| señala un fallo de un vídeo | Arréglalo, re-renderiza solo el tramo afectado y vuelve a entregar. |

**Voz:** desde el 79 el usuario manda él el MP3 (ElevenLabs, voz «Stickmans», estabilidad «Natural»); mientras no llega, el vídeo se prepara SIN VOZ con tiempos provisionales y se resincroniza al llegar. La voz clonada en local (`references/voz_local.md`) solo si él la pide.

## Referencias (léelas cuando toque)

- `references/banco_ideas.md` — **banco de ideas de curiosidades reales** con gancho y datos contrastados (y qué hay que decir con cuidado). Míralo cuando pida ideas; añade las nuevas y marca las hechas.
- `references/camara_animacion.md` — **OBLIGATORIO en cada vídeo (28-11-2026)**: cámara siempre en movimiento (`followcam.js`), cero personajes recortados (`check_cam.js`), personajes vivos (`pj99/life.js`), luz y color. Se comprueba con números antes de renderizar.
- `references/movimiento.md` — **OBLIGATORIO: movimiento continuo y fluido (personajes 3D, idle, cámara que nunca para, escenario vivo y detallado)** con cifras medidas y el control `flow2.py` antes de entregar.
- `references/estilo3d.md` — **ESTILO 3D (por defecto)**: motor `engine_3d/` (mundo three.js con contorno, noche con neones, personajes `stick.js` + `hair.js`, luz del sitio sobre los personajes, subtítulo de una palabra), reglas de personajes y ropa que pidió el usuario, cámara y montaje, velocidades. Ejemplo `example/gravedad_3d/`.

- `references/guion_estilo_virales.md` — **molde de guion de las cuentas de referencia** (@Celyxi, @JapanimationCLIPS, @Emuuexplains, la bomba): gancho paradójico en 2.ª persona, pista sembrada, hipótesis descartadas, «Verás» tardío, escalada, bucle. Úsalo para TODO guion nuevo.
- `references/ref_arbol_ww1.md` — **vídeo de referencia favorito del usuario** (árbol falso de la 1.ª Guerra Mundial): gancho, ritmo de planos, ilustrar cada palabra, vistas en corte, caras y enfado, sonido. Úsalo para vídeos de guerra y como listón general.
- `references/ideas.md` — fórmulas de gancho, estructura de serie y de vídeo suelto, duraciones, revisión de lógica, formato del guion para ElevenLabs.
- `references/engine.md` — cómo funciona el motor, `script.json`, `scenes_p.js`, todas las opciones de personajes, helpers y atrezo.
- `references/sound.md` — `audio.py`: API del mezclador, estructura de la banda sonora y recetas de efectos.
- `references/nivel.md` — **lista para subir el nivel**: retención (primer fotograma con acción, nada quieto más de 3 s), enfoques, acting, partículas, historia sin desviarse, voz, sonido y publicación. Repásala con cada guion y cada montaje.
- `references/ref_piratas_queso.md` — **análisis de la referencia de los piratas y el queso** (05-12-2026): un plano por sustantivo (1–1,5 s), lo abstracto convertido en objeto, acción → reacción, luz que cambia con cada salto de tiempo, impactos de cómic, bucle final. Repásalo al hacer la lista de planos.
- `references/ref_cebras.md` — **segunda referencia del mismo canal (barcos cebra)**: proporciones de las caras (rasgos grandes, ojos a ⅓, cabeza crema sin violeta de día), un rasgo fijo enorme por secundario, números convertidos en objetos y cambio de técnica en la explicación.
- `references/continuidad_facial.md` — **REGLA ABSOLUTA de caras:** copiar exactamente las expresiones del personaje de la gorra roja «C» (asimetrías, cejas, bocas, ojos cerrados irregulares) y, en cada plano, decir qué expresión lleva y cómo se mueve el cuerpo con ella.
- `references/animacion.md` — **ANIMACIÓN FLUIDA (obligatoria)**: piernas articuladas (`legIK`), `engine_3d/pjT/mov.js` (salto/mortal, equilibrio, andar, muelles, cámara por spline), reglas de movimiento, cámara, caras buenas (`k_sorpresa2`, `k_decidido2`) y revisión contra la referencia. Léela antes de animar cualquier escena.
- `references/lessons.md` — **lista de errores que el usuario ya detectó**. Repásala siempre antes de entregar.
- `references/sucesos.md` — **estilo SUCESOS** para historias reales de una parte: motor en canvas (`engine_sucesos/`), personajes sin rostro, texturas pintadas, física en las caídas. Úsalo siempre para ese tipo de vídeo.
- `references/publishing.md` — portada rápida, títulos y descripciones, nombres de archivo.
- `references/portadas.md` — **portada buena tipo póster**: amenaza enorme en contrapicado contra la luna, ojos que brillan, protagonista pequeño en una esquina, título grande. Plantilla `covers/poster.html`.
- `references/personajes.md` — **personajes detallados** (monstruos y criaturas): proceso de bocetos → HD, volumen, texturas, ropa con historia y errores ya vistos. Ejemplo `example/silbon1/silbon.js`.
- `example/tsunami6/` (82 s, serie) y `example/camara/` (66 s, YouTube) — `script.json`, `scenes_p.js` y `audio.py` de dos vídeos aprobados.

## Preparación (una vez por sesión)

El espacio de trabajo vive en el scratchpad de la sesión (lo llamaremos `WS`, por ejemplo `<scratchpad>/archivo`). Lo crea:

```bash
bash <skill>/scripts/setup_workspace.sh "$WS"     # tools/, entregas/, portadas/
```

Dependencias: `node` con Playwright y Chromium, `ffmpeg`/`ffprobe`, Python con `numpy`, `soundfile` y `Pillow`, y las fuentes **Inter** y **JetBrains Mono** (`fc-list | grep -i -E "inter|jetbrains"`). Si falta algo, instálalo antes de empezar (pip, npm, o las fuentes desde Google Fonts a `~/.fonts` + `fc-cache -f`).

## Montar un vídeo

> **Método actual (soldados pjT, 82–83):** decorado en Blender → GLB → escena three.js (`scene8x.js`), personajes pjT 2D compuestos con oclusión y sombra (`comp8x.html`), plano a plano en `video8x.py` (cámara, personajes, `life()` para que nunca estén quietos), bocetos de cada plano antes del vídeo, kit de render para el PC del usuario (`proyectos/83_tanque_cadenas/render/`, 60 fps si lo pide) y COMPROBADOR. Úsalo como plantilla copiando el proyecto 83. **Los pasos 1–3 de abajo son del motor 2D/3D antiguo** (`scenes_p.js`, `focusCam`, HUD): valen como lista de calidad, no como método.

### 1. Proyecto y guion de escenas

```bash
bash <skill>/scripts/new_project.sh "$WS" 45_nombre_corto
```

Escribe `script.json`: una entrada por frase del audio, en el mismo orden y con el texto exacto (ver `engine.md`). Agrupa las frases en escenas de 4–8 s: cada cambio de escena es un cambio de sitio, de plano o de ángulo, y eso mantiene la atención.

**Antes de programar, haz la lista de planos** (con `references/nivel.md` delante: qué pasa en el primer segundo, qué cambia cada 3 s, dónde van los 2–4 enfoques) (en tu cabeza o en un archivo): para cada escena, qué se ve, dónde está cada personaje y hacia dónde mira, qué se mueve, qué rótulo aparece y qué suena. Comprueba la geografía y la lógica con `lessons.md`: quién ve a quién, dónde está cada objeto, que lo que se dice se vea. Es mucho más barato corregir aquí que después de renderizar.

### 2. Escenas (`scenes_p.js`)

Copia la estructura de los ejemplos. Para cada escena, busca este nivel de calidad:
- **Ninguna pared vacía, nunca** (exigencia del usuario para todas las escenas): 5–6 detalles mínimo por decorado con `decorWall()` y los objetos `d*` (cuadros, estante, reloj, calendario, póster, enchufes, radiador, planta, perchero).
- **Decorado con 3–4 capas** (fondo, pared u horizonte con detalles, objetos, suelo) y luz (`dark` con huecos, `glowY`, cielo según la hora).
- **Personajes vivos**: andan (`walk`), miran a lo que importa (`look`), cambian de cara (`brows`, `mouth`, `eyes`) cuando cambia la historia; aspecto fijo en todo el vídeo.
- **Personajes grandes en el plano** (escala .6–.9, en primer plano, no muñequitos en medio de una pared) y **decorados con perspectiva y luz propia** (rayo de sol, velas, atardecer, fondo que se pierde a lo lejos).
- **Enfoques**: en 2–4 momentos clave por vídeo la cámara se mete en la cara con `focusCam` (fondo desenfocado, franjas de cine).
- **Cámara que se mueve**: un acercamiento lento (`cam` con zoom de 1.0 a 1.1) en casi todas, temblor (`shake`) en los golpes, primeros planos para los objetos clave (walkie, nota, mapa, radio).
- **Una acción por evento de la voz**: lo que se dice en ese momento pasa en pantalla a la vez (`EVS` + `prog`/`P`).
- **Ningún rótulo flotante** (el usuario lo prohibió): solo el subtítulo palabra a palabra. Texto SÍ en objetos del decorado (cartel, calendario, matrícula), en español.
- (Estilo antiguo) En series, cuenta atrás o reloj en el HUD (`CFG.hud`); en el ESTILO 3D no hay HUD.

Después:

```bash
cd "$WS/45_nombre_corto"
cat props.js props2.js cast.js scenes_p.js > scenes.js
python3 -I ../tools/sync_voice.py . /ruta/al/audio.mp3      # debe decir "N lines matched"
python3 -I ../tools/check_lines.py .
python3 -I ../tools/check_sync.py .                        # 0 líneas dudosas; si sale «REVISAR», ver abajo
python3 -I ../tools/whisper_boost.py . 1.3                  # si hay líneas whisper:true
python3 -I ../tools/extend_total.py . 62                    # solo si hace falta llegar a una duración (YouTube > 60 s)
```

**Sincronización (obligatorio comprobarla).** Si `check_sync.py` marca una línea, la búsqueda de pausas se ha comido un trozo de la frase vecina y desde ahí los subtítulos van adelantados (le pasó a «Apagón 1»: hasta 3 s). Lista los tramos de voz, decide a mano dónde empieza cada frase y vuelve a sincronizar con `LINE_STARTS="7.81,15.74,…"` (segundos del MP3 original, de la 2.ª frase a la última). `sync_voice.py` guarda además los tramos de voz de cada frase y la hora de cada palabra anclada a sus pausas, así que el resaltado palabra a palabra sigue a la voz (error < 0,1 s).

### 3. Revisión visual (obligatoria)

```bash
node render.js preview 2,6,10,…            # ~20 tiempos repartidos por todo el vídeo, 1–2 por escena
python3 ../tools/sheet.py sheet.png preview/p_2.00.png …    # hoja de contacto; ábrela con Read y mírala
```

Si la consola muestra `PAGE ERROR`, arréglalo primero. **Mira también la fluidez** con `references/animacion.md` (12–16 fotogramas seguidos de cada acción, poses clave al lado de la referencia): nada rígido, piernas que doblan, cámara sin tirones, caras con boca y que digan lo que pasa. Mira la hoja con los ojos del usuario: ¿se entiende cada plano sin sonido?, ¿hay algo tapado, cortado o encima de otro texto?, ¿cada personaje se distingue?, ¿tiene lógica dónde está cada uno? Repasa `lessons.md`. Corrige y vuelve a mirar hasta que no encuentres nada.

### 4. Sonido

Escribe `audio.py` siguiendo `references/sound.md` (cama musical, ambiente por escena, un efecto por cada acción, stings en las revelaciones, riser al final) y pruébalo: `python3 -I audio.py --voice`.

### 4b. COMPROBADOR (obligatorio antes de CADA entrega, dic-2026)

```bash
node engine_3d/pjT/audit_pjT.js <carpeta_video> <N> <WS>/comp<N>/audit<N>.json 0.1     # vídeos pjT: cámara, personajes, caras
python3 -I scripts/comprobador.py <video>.mp4 --audit <WS>/comp<N>/audit<N>.json \
        [--aprobada audit_de_la_version_que_el_usuario_ya_vio.json] --out <WS>/comp<N>
```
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

```bash
rm -rf frames finish.log
(bash -c 'node render.js full 4 > render.log 2>&1 && cd .. && python3 -I 45_nombre_corto/audio.py --voice > 45_nombre_corto/audio.log 2>&1 && python3 tools/finish.py 45_nombre_corto 45_nombre_corto_CON_VOZ "45 · TÍTULO (para ElevenLabs, con etiquetas)" > 45_nombre_corto/finish.log 2>&1; echo DONE >> 45_nombre_corto/finish.log' &)
```

Espera en segundo plano con `until grep -q "^DONE" finish.log …` (el render de 80–90 s tarda unos 10 minutos). Al acabar:
1. Comprueba en `finish.log` la duración y que el corte a negro está bien.
2. Pasa `python3 -I tools/spikes.py <proyecto>`: encuentra fotogramas SUELTOS rotos (fallo puntual de render que una hoja cada 6 fotogramas no ve; en el 71 salió uno con el suelo en primer plano). Re-renderiza los que marque con `FRAMES=lista.json node render.js full 4`.
3. Mira `final_sheet.png`. Si ves algún fallo, arréglalo y re-renderiza **solo ese tramo**: `R0=<fotograma_inicial> R1=<fotograma_final> node render.js full 4` (fotograma = segundo × 30), y vuelve a ejecutar `finish.py`. Por eso no se borra `frames/` hasta que el usuario dé el vídeo por bueno.
4. **REVISIÓN FINAL OBLIGATORIA, SIEMPRE, SIN EXCEPCIÓN** (el usuario: «revisa todo antes de dármelo, eso lo tienes que ver TÚ»): `python3 -I <skill>/scripts/revision_final.py <mp4 final> /dev/shm/rev_final` y abre con Read **todas** las hojas (vídeo entero a 3 fps, también lo que no cambiaste). Repasa cada miniatura con la lista «Revisión final obligatoria» de `lessons.md`. Si sale un solo fallo, arréglalo, vuelve a renderizar y repite la revisión entera. El usuario no tiene que encontrar ningún fallo.
5. Pasa el **COMPROBADOR** (paso 4b) sin ningún ERROR. Entrega **tres archivos**: `_VER.mp4` (ligero, display `render`, para verlo en el móvil), `_SUBIR.mp4` (1080×1920, `-crf 23 -maxrate 4M`, ≈35 MB: el completo no le abre en el móvil ni para subirlo) y el completo (display `attach`); di cuánto dura y ofrece portada y descripciones.

## Reglas que el usuario ya ha pedido

- **⛔ CÁMARA: MÁXIMO 2 CORTES EN TODO EL VÍDEO.** Entre un plano y el siguiente la cámara NO corta: se mueve DENTRO DEL MISMO SITIO (se acerca, gira, sigue a un personaje o una acción, un objeto o personaje tapa la cámara) y llega al siguiente encuadre. Por eso la historia se cuenta en POCOS SITIOS cercanos (como la trinchera del 82). **NO** vuelos largos entre sitios lejanos ni con objetos que cambian de posición durante el vuelo: el usuario los llamó «malas transiciones» (83). Los cortes solo se usan para un cambio de lugar real (como mucho 2). Esto manda sobre cualquier referencia que tenga más cortes. Antes de renderizar, cuenta los cortes de la lista de planos. Cómo hacerlo: cámara global encadenada (`mv`/`fly` del 82, `lessons.md` «82 v2 · Sin cortes»).

- Hashtags solo en la descripción, nunca en el título; en TikTok la primera línea es el gancho.
- **⛔ DURACIÓN: SIEMPRE entre 61 y 70 s.** También en las versiones sin voz: los tiempos provisionales se calculan a ~3 palabras/s (ritmo medido de «Stickmans»: 2,97, `guion_estilo_virales.md`), así que el guion tiene **180–200 palabras**. Si no cabe, se acorta el guion ANTES de animar (el 83 salió de 1:34 por no contarlo). Sin series nuevas: vídeos sueltos.
- **⛔ LO QUE DICE EL GUION SE VE (casi siempre):** cada frase tiene su imagen literal en pantalla en el momento en que se dice.
- **⛔ CARAS QUE CAMBIAN CADA POCO:** la expresión cambia cada 1–2 s (solo caras aprobadas), siguiendo lo que pasa.
- **⛔ NADIE QUIETO MÁS DE 1 s, PERO SIN BUCLES:** cada personaje en pantalla está siempre haciendo algo visible (gesto, paso, mirada con giro de cabeza, reacción, objeto en la mano). Cada gesto se dirige a mano según la frase (anticipación → acción → exceso → asentamiento). **Prohibidos los gestos automáticos en bucle y los vaivenes con senos**: el usuario los ve «robóticos y repetitivos» (83). El script `quieto83.py` solo sirve para encontrar huecos, no para rellenarlos con bucles.
- **⛔ SUBTÍTULOS SIEMPRE**, también en los renders de prueba sin voz (con los tiempos provisionales). Un render sin subtítulos no se enseña.
- **⛔ PROTAGONISMO DE LOS PERSONAJES:** casi todo el vídeo son personajes grandes (cara y torso o cuerpo entero cerca) reaccionando; vehículos, máquinas y paisaje son fondo. Nunca más de 2–3 s seguidos de plano sin personajes.
- **⛔ ESCENAS CON DETALLES:** cada plano tiene algo que mire el ojo (atrezo de época, humo, gente al fondo, objetos en primer término, carteles). Campo vacío con hierba = «escena superbásica».
- **⛔ NADA SOSO (83, «muy cutre y soso todo»):** gancho VISUAL fortísimo en el primer segundo: **EL PROTAGONISTA HACIENDO LO ABSURDO** (en el 83 tenía que salir alguien colgando las cadenas; un tanque solo moviéndose es «horrible»), con acción grande, algo nuevo cada 2–3 s, personajes que SIEMPRE hacen algo grande (gestos, pasos, reacciones exageradas, no solo respirar), andares con los pies clavados al suelo (nunca flotar ni patinar) y colores atractivos y saturados en lo protagonista (el tanque de un verde oliva apagado no luce).
- Portada con el protagonista visible y sin rótulos encima.
- Personajes distinguibles por silueta, no solo por color (casco, gorra, boina, gafas, bigote).
- **No cambiar planos ni cámara que el usuario ya vio sin preguntar** (foto antes/después).
- Historias INVENTADAS permitidas (el usuario, 10-12-2026): no hace falta comprobar datos en la web; solo que la historia tenga lógica y se entienda.
- Con cada descripción, da también un comentario para fijar con una pregunta.
- Si algo ya está publicado y tiene un fallo, no propongas resubirlo: corrígelo en la parte siguiente o con un comentario fijado.
