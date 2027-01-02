# Archivo Raro: contexto completo para seguir trabajando (traspaso de cuenta, 10-11-2026)

Este documento resume TODO lo hablado y hecho con el usuario en la sesión larga anterior, para que una sesión nueva (otra cuenta) continúe exactamente igual, sin que se note el cambio. Léelo entero antes de responder. La skill `archivoraro` (`.claude/skills/archivoraro/`) contiene el método técnico; este archivo contiene la **historia, las preferencias y el estado**.

## 1. El usuario y el canal

- Creador del canal **«Archivo Raro»**: TikTok **@archivoraro9**, YouTube y Shorts. Español de España.
- **Contéstale siempre en español de España, directo y breve.** Sube desde el móvil.
- **Mayoría de público latinoamericano** (México, Colombia, Venezuela, Argentina, Perú…).
  - Lo que mejor funcionó fue **«Apagón» parte 1** (915 mil visitas), por el **debate en comentarios**: los latinos se reían del apagón de España y los españoles se defendían.
  - Ideas que enfrentan a países o generan discusión = más alcance.
- Metricool conectado (blogId 7875099, Europe/Madrid).
  - Mejores horas en TikTok: 10:00 y 18:00 entre semana.
  - Las series pierden apoyo en cada parte: Apagón 2 tuvo 49 mil; Apagón 3, 827 «me gusta» en 9 h.
- **Evitar aviones/vehículos como protagonistas en 3D** (23-11-2026: «los aviones los haces bastante mal»). Propuesta actual del 77: el testamento del derby de la cigüeña (`textos/guion_77_stork_derby_PROPUESTA.txt`).
- **Personajes (23-11-2026):** más detalle, mejores cabezas y rasgos faciales; **nunca rubor rosa en las mejillas** (ver `reglas_75.md`, «Personajes»).
- **Voz (estado actual, dic-2026): el usuario manda él el MP3 de ElevenLabs (voz «Stickmans»); mientras no llega, el vídeo se hace SIN VOZ y se resincroniza al llegar. La voz clonada en local solo si la pide.** Historial: el usuario genera el MP3 en ElevenLabs. **Tras el 76 dijo que la voz clonada en local era «muy robótica»: ver `voz_local.md` (frases largas, una referencia, más temperatura, 3 tomas, sin atempo, muestra antes de hacer el vídeo).** **23-11-2026: eligió la toma «alegre» generada en bloques largos sin trocear → voz por defecto de los próximos vídeos (método al principio de `voz_local.md`).** **Ojo: el modelo OmniVoice es CC-BY-NC (no comercial); si el canal monetiza, hay que volver a ElevenLabs de pago (se le avisó el 23-11-2026). Respuesta: **el canal NO está monetizado** → se sigue usando la voz alegre; si algún día monetiza, cambiar a ElevenLabs.**
  - Historias de miedo/suspense: Eleven v3, «Edoardo – Dark Measured Natural», estabilidad «Natural».
  - **Curiosidades nuevas: quiere OTRA voz más alegre y rápida**, y la elegirá él. Haz los vídeos **sin voz** hasta que la mande.
  - No clonar la voz de Edoardo. Nada de susurros.
  - **13-11-2026: el usuario creó la voz «Stickmans» (Eleven v4) con ese prompt y mandó el MP3 del 68.** Úsala por defecto para curiosidades.
  - **Voice Design (13-11-2026), voz nueva para curiosidades al estilo de los vídeos de referencia** (descrita, sin clonar a nadie). Prompt en inglés (funciona mejor): «Young adult male narrator, late 20s, speaking Spanish with a Castilian Spain accent. Warm, mid-low voice with a slight rasp. Fast, energetic storytelling pace with punchy rhythm, like a viral short-video narrator telling a friend a crazy true story. Playful and confident, with dry deadpan timing on punchlines and short pauses before reveals. Clear diction, close-mic studio quality, no background noise, no reverb.» Texto de prueba: las 3 primeras frases del guion del 68. **Versión en español (14-12-2026, el usuario: «en español joder»; dárselo SIEMPRE en español):** «Narrador joven, hombre, de unos 28 años, que habla español con acento de España (castellano). Voz cálida, de tono medio-grave, con un poco de ronquera. Ritmo de narración rápido y con energía, con golpes de ritmo, como un narrador de vídeos virales que le cuenta a un amigo una historia real alucinante. Divertido y seguro de sí mismo, con remates secos y serios en los chistes y pausas cortas antes de cada sorpresa. Dicción clara, calidad de estudio con el micrófono cerca, sin ruido de fondo y sin eco.»
  - **No volver a proponer `create_environment` para guardar la clave de ElevenLabs** (lo denegó).
- Correo del usuario: privado, no enviarlo a servicios externos.

## 2. Cómo trabaja contigo (preferencias firmes)

- Antes de un vídeo nuevo: **bocetos/fotos de los personajes Y del escenario dentro del mundo 3D**, y esperar su «sí».
  - Si pide fotos, **no hagas vídeo**.
  - Si un diseño no le gusta, rehazlo de verdad. No insistas.
- **Ideas inventadas (16-11-2026):** el usuario rechazó 10 anécdotas simpáticas («no son como la de la cárcel»). Las ideas inventadas tienen que seguir la estructura del preso: rechaza algo que todos querrían, despiste, pista, registro sin éxito, «Mientras tanto» con un inocente detenido, «Verás» con un plan ingenioso y bucle. Pero NO copies el robo (dinero, joyas, oro: el usuario lo rechazó). Quiere ideas **entretenidas y emocionantes**: peligro real, contrarreloj y giro visual y sobre todo con **un truco con gancho**: el protagonista parece tonto o loco y tiene un plan brillante (ver `textos/ideas_2026-11-16_con_truco.txt`). Último pedido: **más adictivo, más gancho y mejor giro**: giro que da la vuelta a todo + golpe final (segundo giro), menos ideas y más trabajadas (`textos/ideas_2026-11-16_giro_doble.txt`). **Después rechazó todas las inventadas y pidió «10 curiosidades explicadas de manera graciosa»** (`textos/ideas_2026-11-16_10_curiosidades.txt`), pero eso tampoco: lo que quiere es **«¿cómo hacían…?»** (ejemplo suyo: «cómo sobrevivían los reyes al veneno»), una pregunta curiosa de la historia contada con gracia y con giro (`textos/ideas_2026-11-16_como_hacian.txt`). **Por fin lo aclaró (16-11):** quiere **historias INVENTADAS y adictivas que partan de cosas que la gente hace de verdad o de curiosidades** (okupas, probadores de fidelidad, subastas de trasteros…), contadas como el preso (`textos/ideas_2026-11-16_inventadas_reales.txt`). Después pasó su referencia viral de la **mina salada** (trampa con truco real → experto que avisa → el tonto compra → giro del destino a su favor): `textos/ideas_2026-11-16_estilo_mina.txt`. OJO: no copiar la trama (rico tonto); lo que vale es el ESTILO: truco ingenioso y real + giro irónico.
- **«Ni un fallo»**: revisa hojas de fotogramas con lupa antes de enviar. Errores que ya detectó (están en `references/lessons.md`):
  - un coche dentro de la cancha;
  - un sombrero «levitando»;
  - personajes amontonados;
  - plantas delante de la cámara;
  - piernas fantasma bajo el agua;
  - un personaje encima de la canoa en vez de dentro.
- Primeros 2 s: el personaje o lo más interesante, en cámara y con acción. Gancho fortísimo.
- (ANULADO el 10-12-2026: las historias se pueden inventar, no hace falta comprobar en la web.) Antes: datos reales comprobados en la web. Si las fuentes no coinciden, di la cifra prudente y cuenta como «leyenda» lo que lo sea.
- Al entregar: vídeo con `SendUserFile` (attach), título y descripción de YouTube y TikTok en bloques de código y TAMBIÉN en un .txt de texto plano (copiar el bloque y pegarlo en YouTube Studio lo pega con fondo negro), y comentario para fijar con una pregunta. TikTok: descripción corta.
- **Flechas bien hechas**: ancladas al objeto que señalan, apuntando a la dirección real, curvas limpias con contorno; nada fuera de sitio (ver estilo3d.md → «Flechas»).
- **NUNCA recuadros/etiquetas de texto arriba** («1943», «U.S. ARMY», «FRED SKINNER», «COMITÉ CIENTÍFICO»…): ni uno. Solo el subtítulo palabra a palabra. (12-11-2026)
  - **Aclaración del usuario (24-11-2026)**: eso se refiere a rótulos flotantes encima del vídeo. **Texto escrito en objetos del decorado SÍ** (calendario «1995», carrete «CADUCA 1989», tele con la noticia, cartel luminoso), en español y en 2–4 objetos clave por vídeo, como en las referencias (`referencias/shorts_2026-11-24/`). Antes lo interpreté mal y quité todo el texto del mundo.
- Vídeo de las palomas (64) rechazado: «fondos y misil parecen plastilina, detalles mal puestos, movimientos mal». Causas vistas: objetos lisos sin textura ni detalle (misil = huevo gris), todo bañado en naranja y desenfocado (DOF/bloom), personajes en primerísimo plano tapando el escenario, motas de polvo que parecen manchas, bandera de España en el uniforme de un oficial de EE. UU. La referencia tiene escenarios nítidos con textura pintada a mano, luz de día, colores variados y planos medios con el personaje dentro del escenario.
- Todo lo que aprendas, **guárdalo en la skill y haz commit y push** en la rama `claude/archivoraro-skill`.

## 3. Estilos de animación (de más nuevo a más viejo)

1. **ESTILO 3D: el actual y por defecto** (`references/estilo3d.md`, motor `engine_3d/`).
   - Mundo three.js con contorno, luz de cine, niebla y desenfoque.
   - **Personajes 2D**: cabeza redonda blanca y caras como las de la cuenta de referencia (párpado pesado, susto con dientes en rejilla, sudor).
   - Cuerpo = prenda con volumen y 2–3 detalles gruesos; pelo con mechones (`hair.js`); luz del sitio sobre el personaje.
   - Subtítulo de **una palabra** en el centro (y ≈ 1460).
   - Lo eligió a partir de 2 vídeos de referencia de una cuenta (todo 3D menos los personajes).
   - **Es una base: no copiar sus personajes.** Nuestro sello: logos «AR», el 7 de Dani…
2. **SUCESOS** (`references/sucesos.md`, `engine_sucesos/`): historias reales de una parte con siluetas sin rostro y texturas. «La cuerda» (Joe Simpson) está hecha así, **sin voz, esperando el MP3**.
3. **Estilo 2D antiguo** (`engine/`, personajes redondos con HUD amarillo): solo para retocar vídeos o series antiguos.

### Cámara: MÁXIMO 2 CORTES POR VÍDEO (regla firme del usuario)

- **El usuario lo dejó claro y se enfadó en el 83 (09-12-2026) porque salió todo con cortes:** como mucho 2 cortes en todo el vídeo; todo lo demás, la cámara se mueve de un plano al siguiente. Varias guías de la skill decían «corte seco entre planos» y se corrigieron ese día.
- Historial: quiere que, como en la cuenta de referencia, **entre toma y toma la cámara no corte**: debe alejarse mucho, girar o acercarse y viajar al siguiente plano, con desenfoque de movimiento.
- **Ya está implementado en `engine_3d/core3d.js`.**
  - Config: `CFG.trans = { escena: 'fly'|'pull'|'push'|'whip'|'cut' }`, `CFG.transDefault`, `CFG.transDur` (0,55 s).
  - La cámara vuela de la última toma de la escena anterior a la primera de la nueva.
  - En la primera mitad se dibujan los personajes de la escena anterior y en la segunda los de la nueva; el cambio queda oculto en el pico de desenfoque.
  - Antes de cada transición hay un pequeño desenfoque de anticipación.
- **Pendiente:**
  - probarlo en un clip (`60_hipopotamos/clip.js` renderiza tramos) y enseñárselo;
  - aplicarlo al vídeo de la Isla de los Faisanes y volver a renderizar los hipopótamos con transiciones cuando llegue su voz.

## 4. Formato de guion que se hace viral (lo nuevo)

`references/ideas.md` → «Fórmula de guion viral» (analizada a partir de los subtítulos de la cuenta de referencia):
- curiosidad real en una sola parte de 40–60 s;
- línea 1 con un hecho raro como acción y línea 2 con la reacción de los demás;
- un número exacto, la bisagra «Verás,…», «Imagina…», escalada y final que da la razón al «loco», en bucle;
- frases cortas, un plano por frase;
- música alegre (cumbia o similar), no de suspense.

**Banco de 20 ideas contrastadas:** `references/banco_ideas.md`. Las que más le gustan:
- ✅ **hipopótamos de Colombia**: hecho sin voz;
- 👉 **Isla de los Faisanes (#18)**: la ha elegido; bocetos aprobados («está bien»).

## 5. Estado de los proyectos (pendientes primero)

> **Lo más reciente está al final de este archivo** (80, 82, 83 y el NICHO de guerras). Los pendientes de la tabla (61 Faisanes, 60 hipopótamos, 52 La cuerda) son de antes del cambio de nicho: no proponerlos salvo que el usuario los pida.

| proyecto | estado | siguiente paso |
|---|---|---|
| **68 · La red de la portería** (Liverpool 1889-1891, John Brodie) | Idea copiada de un vídeo de referencia del usuario con guion propio en español (`textos/guion_68_red_porteria_BORRADOR.txt`, versión propia). Estadio 3D `world_futbol.js`, público de sprites, futbolistas de 1889. **Entregado SIN VOZ el 13/11/2026; v2 con los primeros 11 s rehechos (gancho: chut, portero a cámara lenta, balonazo en la grada; larguero legible; matojo)** (68 s, `entregas/68_red_porteria_v2.mp4`; textos en `textos/publicar_68_red_porteria.txt`). **13/11/2026: entregado CON VOZ (voz «Stickmans», 66 s, `entregas/68_red_porteria_CON_VOZ.mp4`)**: sincronizado con `sync_voice.py` (0 líneas dudosas), matojo en «nada», balón colgado en la red hasta «red» | Hecho. Pendiente solo si el usuario pide cambios |
| **69 · Casas gratis en Japón** (akiya) | Referencia del usuario (@JapanimationCLIPS, «Why Japan Houses are FREE»), analizada fotograma a fotograma (`referencias/ref_akiya_analisis.md`). Guion PROPIO en español (`textos/guion_69_casas_gratis_japon.txt`), mismas escenas y orden. Mundo nuevo `world_akiya.js` (pueblo, interior, piso, ayuntamiento con mapa, inmobiliaria, Tokio, concesionario, casa que envejece). El usuario pidió coches mejores dos veces («parecen de plastilina») → coches v2 con carrocería loft y reflejos. Después coches toon (estilo dibujo, no plástico) y concesionario con dos peanas separadas (coche delante, casa detrás). Entregado SIN VOZ el 14/11/2026. **Entregado CON VOZ el 14/11/2026** (MP3 «Stickmans», 24 líneas sincronizadas, 0 dudosas; 69,8 s, `entregas/69_casas_gratis_CON_VOZ.mp4`; textos en `textos/publicar_69_casas_gratis.txt`) | Esperar opinión del usuario |
| **70 · El preso que pidió cinco años más** | Referencia del usuario (@Celyxi, «He Begged to Stay in Prison for 5 More Years!»), analizada fotograma a fotograma (`referencias/ref_carcel_analisis.md`). Historia inventada (fábula): el usuario dijo «da igual que no sea real». Guion PROPIO en español (`textos/guion_70_preso_cinco_anos.txt`), misma historia y estructura. Mundo nuevo `world_carcel.js` (juzgado, galería y celda, comedor, callejón, banco, cámara acorazada, túnel en vista de corte). Bocetos enviados 14/11/2026. El usuario pidió rehacer el gateo («muy malo, realista y fluido») → figura de perfil propia (`crawl70.js`). Revisión fotograma a fotograma antes de entregar (pidió «revisa fallos, imágenes superpuestas o bugeadas»). **Entregado SIN VOZ el 14/11/2026** (72 s). El usuario vio las lágrimas del principio «descoordinadas y mal» → lágrimas dentro de la cabeza (`cry`) y manos juntas → **v2** (`entregas/70_preso_cinco_anos_SIN_VOZ_v2.mp4`; textos en `textos/publicar_70_preso_cinco_anos.txt`) Con el MP3 «Stickmans» (`LINE_STARTS` a mano: el sync se comía «hasta el váter»), contador de condena 2 → 7 y corte a la noche. **Entregado CON VOZ el 15/11/2026** (70,1 s, `entregas/70_preso_cinco_anos_CON_VOZ.mp4`) | Esperar opinión del usuario |
| **71 · El que siempre pierde al póker** | Idea propia (del top de ideas inventadas; el usuario eligió la del póker: «¿la de póker no te mola?»). Historia inventada. Guion B de `textos/guiones_propuestas_71.txt` → guion final para ElevenLabs en `textos/guion_71_poker.txt`. Mundo nuevo `world_bar.js` (bar de barrio, mesa de póker, mesa de cenar, caja, pizarra, foto de 1995, licencia del cuñado) en `proyectos/71_poker/`. Durante el trabajo el usuario pidió: sentarlos de verdad («parece que están de pie en la silla»), arreglar las gafas («están bug») y una torre de billetes «mucho más bonita y visual» → torre 3D de fajos con faja roja que cuenta hasta 100.000 €. Revisión fotograma a fotograma; se rehicieron condición, cena, caja, hambre, brindis, gin-tonic y guiño (nada tapa caras). **Entregado SIN VOZ el 15/11/2026** (72,4 s, `entregas/71_poker_SIN_VOZ.mp4`; textos en `textos/publicar_71_poker.txt`). El usuario vio el trofeo «AL PEOR», la copa de gin-tonic y la botella «rarísimos y feos» → rehechos con torno (`LatheGeometry`) y copa 2D del brindis nueva → **v2** (`entregas/71_poker_SIN_VOZ_v2.mp4`). Con el MP3 «Stickmans» la revisión encontró más fallos (también en la v2): manos encadenadas entre vecinos, cabezas que se rozaban en la cena, Toni de espaldas tapando a Pepe, brindis con destello en la frente de Luis, cartera fuera de plano y polilla diminuta → poses seguras (brazos colgando), comensales a 1,02 m con mesa de 2,4 m, cámaras más altas, brindis con copas al costado. **Entregado CON VOZ el 15/11/2026** (72,8 s, `entregas/71_poker_CON_VOZ.mp4`) | Esperar opinión del usuario; siguiente vídeo |
| **72 · El chiste más peligroso de Francia** (el bufón y Felipe VI, batalla de La Esclusa, 1340) | Copia en nuestro estilo del Short de referencia @Emuuexplains «The deadliest joke in French history» (analizado fotograma a fotograma: `referencias/ref_bufon_analisis.md`). Guion v3 en español, de 63–67 s (`textos/guion_72_bufon.txt`); el usuario pidió: gancho como el de la referencia, buena retención, movimiento, revisar todo lo feo (como la copa del póker) y buenos detalles en los trajes. Bocetos de rey, bufón, reparto y sala enviados el 16/11/2026. Mundo nuevo `world_corte.js` (salón del trono, banquete, sala de guerra con mapa, plaza con horca, puerto con cocas, fondo del mar) en `proyectos/72_bufon/`. Inserto de recorte de papel para los marineros. Primera revisión: planos demasiado pegados (cabeza = 0,8 m) → `frame.py`; rayas de cristal del rim, mapa quemado, llamas-cono, horizonte bajo el agua, mano-mancha → arreglados. Feedback del 17/11: «el bufón es raro» → bufón v2 (gorro de 3 puntas con cascabeles); el rey sentado «superpuesto / bug» → trono rehecho y capa FG que tapa el cuerpo con los brazos del trono; «escenarios de plastilina» → materiales PBR con relieve, mapa de entorno, oclusión ambiental (GTAO). El usuario pasó el MP3 «Stickmans» (69,4 s) y pidió «hazlo todo bien»: pausas largas recortadas (sin acelerar) → 66,9 s. La revisión del render final encontró y arregló: nobles decapitados por el borde en la sala de guerra (ahora entran andando), barrido de cámara que cruzaba la ciudad y bloques negros (NaN del bloom → pase de saneado; corte seco a la flota), cabezas de nobles tapadas por las puntas del gorro (empujan/entra) y el bucle final encuadrado. **Entregado CON VOZ el 17/11/2026** (66,9 s, `entregas/72_bufon_CON_VOZ.mp4`; textos en `textos/publicar_72_bufon.txt`) | Esperar opinión del usuario; siguiente vídeo |
| **73 · El hombre que se mandó por correo** (Reg Spiers, Londres → Perth, 1964) | Idea propia del banco (#50), elegida por el usuario el 18-11-2026 tras varias rondas de ideas (gusto: imagen imposible que se entiende en 2 s, plan que escala, nada rebuscado; ver «Gusto del usuario» en `banco_ideas.md`). Guion v1 de 195 palabras (≈ 65 s) en `textos/guion_73_caja.txt`, con 3 etiquetas ligeras y bucle final («Y todo empezó el día en que…» → «Este hombre se metió en una caja…») El usuario pasó el MP3 (18-11) y pidió vídeo entretenido, buenos gráficos 3D y gancho visual potente; mundo nuevo `world_caja.js` (avión en corte sobre nubes con la caja en la bodega, Londres con niebla, taller, almacén Londres/Perth, pista de Bombay, salón del cumpleaños). Pidió la caja y el escenario «más bonitos» y que Reg no estuviera superpuesto → caja con herrajes, etiquetas y tablones bajos en capa FG, Reg sentado dentro con sombra y linterna. Revisión: buzón que tapaba a Reg, «fantasmas» por detrás de la caja, cara triste de verdad al llorar (lágrimas nuevas) y negro total con solo los ojos (pedido por el usuario). **Entregado CON VOZ el 18-11-2026** (68,2 s, `entregas/73_caja_CON_VOZ.mp4`; la 1.ª versión cortaba «Este hombre…» al quitar un silencio que no lo era → voz entera y escena 1 re-renderizada) | Esperar opinión; descripciones y portada si las pide |
| **77 · Las tres reglas secretas de los casinos** (relojes, ventanas, laberinto, pérdida disfrazada de ganancia) | Guion propio con datos comprobados (`textos/guion_77_casino_PROPUESTA.txt`), voz clonada «alegre», decorados de Blender (sala, despacho, cristal, laberinto, laboratorio). Correcciones del usuario: pantalones de la científica, paso de frente (no tijeras), parpadeo por caras coplanarias (+ MSAA), director detrás de la mesa; en revisión propia: taburetes en el pasillo y cámara que atravesaba al jugador. **Entregado CON VOZ el 24-11-2026** (64,7 s). Solo YouTube (sin TikTok). Portada 3D (`proyectos/77_casino/cover77.js`) y textos (`textos/publicar_77_casino.txt`) entregados | Esperar opinión |
| **65 · ¿Y si tu compañero de piso fuera un asesino?** (ficción, estilo 2D original `engine/`) | Vídeo CON VOZ entregado el 13-11-2026 (75 s; `entregas/65_companero_CON_VOZ.mp4`). Idea del usuario; él cambió el router por «Dani te quita el móvil». Proyecto en `proyectos/65_companero/` (escenas en `scenes_p.js` + `scenes_s.js`); textos en `textos/publicar_65_companero.txt` | Hecho (falta que lo publique). Posible serie: «Cómo salir de un piso con un asesino» |
| **62 · Las vacas cebra** (Japón, 2019; Ig Nobel 2025) | Vídeo CON VOZ entregado el 12-11-2026 (73,5 s; `entregas/62_vacas_cebra_CON_VOZ.mp4`); 2.ª versión: boca del vecino sincronizada con la voz, voz del vecino «grave y rasposa» (`char_voice.py`), brazos en la valla, palo de barbería arreglado, fondo con casita detrás del vecino: granja japonesa 3D (`world_kenji.js`), vacas 2D (`cow2d.js`), IK en brazos, transiciones lentas y suaves, cámara siempre en movimiento, subtítulos nítidos en las transiciones. Proyecto en `proyectos/62_vacas/`; guion y textos en `textos/` | Hecho (falta solo que el usuario lo publique) |
| **61 · Isla de los Faisanes** (España/Francia, cambia de país cada 6 meses) | **Guion ya escrito y con datos comprobados, con 4 etiquetas v3: `textos/guion_61_faisanes.txt`. Se espera el MP3.** Bocetos aprobados: mundo `world_bidasoa.js` (río, isla, monumento de 1659 «Paz de los Pirineos», casas vascas, banderas, puente) y personajes oficial español (`outfit:'navy'`, `hat:'peaked'`) y marinero francés (`outfit:'marin'`, `hat:'bachi'`). Bocetos en `proyectos/61_faisanes_bocetos/` | Escribir el guion con la fórmula viral (comprobar datos: tratado de Bayona de 1856; España del 1 de febrero al 31 de julio y Francia del 1 de agosto al 31 de enero; traspaso entre las armadas; Paz de los Pirineos de 1659 firmada allí; deshabitada y no visitable). Dárselo, esperar el «sí», hacer el vídeo **sin voz con transiciones de cámara** |
| **60 · Los hipopótamos de Colombia** | Entregado SIN VOZ (49 s): `proyectos/60_hipopotamos/`, ejemplo en la skill `example/hipopotamos_3d/` | Cuando mande el MP3 con la voz nueva: `sync_voice.py`, añadir las transiciones (`CFG.trans` ya está en `scenes_p.js`), render y audio con `--voice` |
| **52 · La cuerda (Joe Simpson)** | Entregado sin voz (estilo SUCESOS, para YouTube) | Cuando mande el MP3: sync, render con `GRAIN=1` y entrega |
| 54 · 10 segundos sin gravedad | Entregado con voz y subido (no le gustaron los personajes; de ahí salió el estilo 3D actual) | — |
| 53 · El Silbón parte 1 | Entregado con voz, portada póster (`references/portadas.md`) | Ofrecida la parte 2 (abuela sorda a los huesos; el látigo del abuelo; Canelo) |
| Apagón 1-3 | Entregados. **No seguir esa serie** | — |
| Serie kids (20 vídeos, 12-31) | Entregados (`proyectos/kids/PLAN.md`) | — |

Numeración de entregas:
- 01-11: primeros vídeos.
- 12-31: serie kids.
- 32-35: Desaparecen los adultos 2-5.
- 36: Prehistoria.
- 37-46: Tsunami 1-7 + El Hombre de la Estática + La cámara + Juliane.
- 47: Onoda.
- 48-50: Apagón.
- 51-52: La cuerda.
- 53: Silbón.
- 54: Gravedad.
- 60: Hipopótamos.
- 61: Faisanes.

## 6. Dónde está cada cosa

- **Skill:** `.claude/skills/archivoraro/`.
  - `SKILL.md` es el índice.
  - `references/`: `estilo3d`, `ideas` (+ fórmula viral), `banco_ideas`, `lessons`, `nivel`, `sound`, `portadas`, `personajes`, `publishing`, `sucesos`, `engine`.
  - `engine_3d/`: `world3d` (cancha), `world_rio` (río Magdalena), `world_bidasoa` (Faisanes), `stick`, `hair`, `hippo`, `core3d`, `util3d`, `render`, `index`, `three_post`.
  - `scripts/`: `new_3d.sh`, `sync_voice.py`, `fake_voice.py`, `finish.py`, `audio_core.py`, `silbido.py`…
  - `example/`.
- **Este archivo:** `archivoraro_archivo/`.
  - `proyectos/`: código de cada vídeo (`script.json`, `scenes_p.js`, `audio.py`, personajes propios como `silbon.js`).
  - `textos/`: todos los guiones (`guiones_elevenlabs.txt`), títulos y descripciones de YouTube.
  - `referencias/`: hojas de fotogramas de los vídeos de referencia de la cuenta 3D y de los mineros (Sabelotodo).
- **Los vídeos MP4 y los audios no están en el repo** (pesan varios GB): el usuario ya los tiene descargados.
- Para trabajar se crea el espacio en el scratchpad con `bash .claude/skills/archivoraro/scripts/setup_workspace.sh "$WS"`. Para un vídeo 3D: `bash .../scripts/new_3d.sh "$WS" 61_faisanes` y copiar el `world_*.js` que toque.

## 7. Entorno técnico (por si falla algo)

- Sin tarjeta gráfica y con 4 núcleos: el 3D tarda unos 2 s por fotograma (unos 50–60 min para 50 s de vídeo con 4 procesos).
  - Render en segundo plano y esperar con un bucle `until grep -q …`.
  - Borrar `frames/` viejos si el disco se llena.
- three.js va empaquetado en `engine_3d/three_post.js` (incluye `EffectComposer`, `GTAO`, `Bloom`, `Bokeh`, `OutputPass`, `RoundedBoxGeometry`, `mergeVertices`).
- No se puede acceder a TikTok, YouTube ni Instagram desde el entorno: el usuario sube los vídeos de referencia como archivo y se analizan fotograma a fotograma con ffmpeg.
- Fuentes Inter y JetBrains Mono instaladas en `~/.fonts`. Si faltan en la cuenta nueva, instálalas antes.

## 8. Lo último de la sesión anterior (11-11-2026)

- **Guion de los Faisanes** escrito: `textos/guion_61_faisanes.txt`. Se le propuso meter `[deadpan] [slowly] Pero no puedes.` como remate, sin respuesta aún. Siguiente paso: que mande el MP3 y hacer el vídeo con las transiciones de cámara.
- **Etiquetas de Eleven v3:** el usuario quiere variedad según la situación, sin ponerlas en cada frase. El catálogo está en `references/ideas.md`. Remate seco y alargado («Mala… idea»): `[deadpan] [slowly]` en su propia línea y con «…» dentro.
- **Guion de prueba de etiquetas** (Guerra de los Pasteles): `textos/guion_prueba_etiquetas_pasteles.txt`. Corregido en el banco: fue México quien declaró la guerra (nov. 1838) y en 1839 pagó los 600.000 pesos.
- **Prompt para ChatGPT** con las ideas al estilo de la cuenta de referencia (curiosidades de historia, ciencia, trucos y psicología, con el «loco contra todos»). Se basa en la «Fórmula de guion viral» de `ideas.md`.
- **Voz:**
  - Pidió clonar la voz del narrador de @KnoxClips7000 (la cuenta de referencia del estilo 3D) a partir de una grabación de pantalla. Dijo que era suya y se le dijo que no, porque no se puede comprobar. **No preparar audio para clonar voces de terceros.**
  - Alternativas ofrecidas:
    - Voice Design de ElevenLabs (narrador alegre en español latino neutro);
    - recuperar su cuenta de ElevenLabs (soporte) o descargar sus vídeos desde YouTube Studio.
- **Qwen3-TTS** (modelo de voz abierto de Alibaba): pidió instalarlo en la sesión, pero se interrumpió antes de hacerlo y está **sin instalar**.
  - Sin GPU irá lento.
  - Hay que comprobar si el entorno llega a huggingface.co.
  - Para clonar voces se aplica la misma regla: solo la voz del propio usuario o una con permiso.

## Estudio de YouTube con Metricool (17-11-2026)
- Datos desde el 25-10 (antes no hay). Visualizaciones 25-10 → 14-11: ≈220.000; pico el 13-11 (105.113 en un día), con 12-11 (34.418) y 14-11 (36.197). Otro pico menor el 28-10 (11.870: zombis en el avión + prehistoria).
- Suscriptores: 90 (04-11) → 676 (17-11). Ganados 25-10→14-11: 492; perdidos: 80. Conversión ≈0,22 % (suscriptores por visualización).
- Metricool no da todavía vídeo a vídeo (visualizaciones/retención salen vacías), ni fuentes de tráfico ni demografía; la lista de vídeos solo llega al 04-11.
- [ANTIGUO, ver «HORAS DE ACTIVIDAD» del 28-12-2026] Mejor hora (Europe/Madrid): martes–viernes a las 16:00 (pico miércoles y jueves); 2.ª franja 10:00; sábado y domingo rinden la mitad.

## Decisión del usuario (19-11-2026): todo el 3D con Blender
A partir del próximo vídeo, **todo el 3D se hace con Blender** (no con three.js).
- En este entorno no hay Blender instalado. download.blender.org está bloqueado (403), pero pip ofrece **`bpy` 5.3.0** (Blender como módulo de Python 3.13): `pip install bpy`.
- No hay GPU (4 núcleos): EEVEE puede no funcionar sin pantalla, y Cycles por CPU es lento.
- **Instalado el 21-11-2026:** `pip install --no-cache-dir bpy` (Blender 5.3.0, unos 1,5 GB de disco; en un contenedor nuevo hay que reinstalarlo).
- **Prueba de render (1080×1920):** Cycles por CPU tarda 32 s en una escena mínima (32 muestras + eliminador de ruido). EEVEE y Workbench no arrancan sin GPU.
- Para liberar disco se borraron los PNG de los fotogramas de 62, 68, 70 y 71 (con permiso del usuario). El código sigue en `proyectos/` y los MP4 siguen en entregas. Antes del primer vídeo hay que medir cuánto tarda un fotograma 1080×1920 y avisar al usuario del tiempo total de render.
- Los personajes 2D, los subtítulos y los efectos se pueden seguir componiendo encima (render de Blender a PNG + capa SVG), o pasar a planos dentro de Blender. Decidirlo con una prueba.

## Errores del 73 que no se pueden repetir (el usuario lo pidió: «aprende de tus errores»)
1. **Audio:** no recortar el principio del MP3 sin medir que es silencio. Se cortó «Este hombre…».
2. **Sincronía:** no forzar tiempos de una sincronización vieja. Comprobar las líneas contra las pausas reales y, antes de enviar, mirar en el MP4 FINAL que cada subtítulo sale con su frase.
3. **Renders:** comprobar el disco (`df -h /tmp`) antes de lanzar. Vigilar que el render avanza de verdad y no decir «va bien» sin mirarlo. Usar un bucle con reintento si se cae.
4. **Imagen:** revisar caras y efectos antes que el usuario (lágrimas raras, el chico visible tras los ojos «a oscuras»).
5. **Idioma:** contestar SIEMPRE en español.
6. **Tokens:** no gastar en pruebas inútiles; avisar del tiempo real y no prometer horas que no se pueden cumplir.

## Cómo se usa Blender (decisión del usuario, 21-11-2026)
**Blender se usa para hacer los ESCENARIOS 3D.** Los personajes 2D, subtítulos y efectos siguen como hasta ahora, sobre el render rápido en three.js.
- Flujo: modelar el decorado en Blender con `bpy` (script `.py` por vídeo) → exportar a **glTF/GLB** (`bpy.ops.export_scene.gltf`, probado: funciona) → cargarlo en el mundo de three.js (`GLTFLoader`) en lugar de construirlo con código.
- Así el decorado gana calidad (modelado, materiales, luz horneada si hace falta) y el render sigue en unas 3 h por vídeo. Cycles por CPU (32 s por fotograma mínimo) solo para fotogramas sueltos (portadas, planos fijos).
- Disco liberado el 21-11-2026: 23 GB libres tras borrar los fotogramas de 62, 68, 70, 71, 72 y 73.

## Reglas obligatorias tras el 75 (23-11-2026)
El usuario listó fallos «básicos» del 75 (no hay que rehacerlo; aplicar desde el 76): palmera en mitad del camino (todo tiene que ser lógico, nada en zonas de paso), personajes que pasan «por encima» de objetos (profundidad), agua/figuras que parpadean (z-fighting), andar muy malo, cortes de plano sin movimiento de cámara (cámara nunca quieta > 1–2 s), expresiones faciales que cambien con la historia, fondos vacíos en algunos planos y detalle desigual, escenarios «cutres» (diseñarlos mucho mejor). Detalle y lista de comprobación en `.claude/skills/archivoraro/references/reglas_75.md` (enlazado desde SKILL.md).

## Mejora extrema de cámara, animación y calidad (28-11-2026, aplica desde el 79)
El usuario pidió: cámara dinámica SIEMPRE (prioridad absoluta, nada quieto ≥ 1,5 s), animación de personajes viva (andar completo, brazos, cabeza, ojos, labial), PROHIBIDO recortar personajes, mejor luz/color y fluidez. Convertido en herramientas y reglas: `.claude/skills/archivoraro/references/camara_animacion.md` (análisis del 78: 16,8 s de cámara quieta y recortes en casi todas las escenas), `engine_3d/followcam.js` (cámara calculada desde las posiciones de los personajes), `engine_3d/check_cam.js`+`.py` (auditoría sin renderizar), `engine_3d/pj99/pjt.js` (animación ampliada) y `pj99/life.js` (parpadeo, mirada, labial, gestos). `new_3d.sh` los copia a cada proyecto. El 78 NO se rehizo con esto por orden del usuario («esto es para los siguientes vídeos»).

## 29-11-2026 · A LA PRIMERA
El usuario dio por bueno el 79 v2, pero no quiere tener que corregir más: «lo que quiero es que lo hagas a la primera en cada vídeo». Desde el 80 es obligatorio `.claude/skills/archivoraro/references/primera_vez.md`: método v2 (`scripts/new_v2.sh`), auditor `node auditar.js` con 0 BLOQUEA y revisión a ojo escrita antes de enseñar nada.
- **79 · Vacas con gafas VR**: ENTREGADO CON VOZ el 30-11-2026 (69,7 s; voz de ElevenLabs con pausas recortadas, música nueva acústica más suave y baja, efectos). Portada y textos en `textos/publicar_79_vacas.txt`. Listo para publicar.

- **80 · El cañón curvo** (copia en nuestro estilo de la referencia del fusil doblado con espejo; fábula, no hecho real):
  - Bocetos v4 de los 21 planos (04-12-2026, `proyectos/80_canon_curvo/bocetos_80_v4.jpg`): caras A2, fusil gordo, ladrillo/adoquín/tierra/yeso con relieve.
  - Animación del disparo aprobada a medias («mejorable»): `video/anim/disparo.mp4` (actuación con pista `act`, cañón doblado en HORIZONTAL rodeando la esquina, cámara alta, sombra en L). También `palo.mp4` e `impacto.mp4` re-renderizados con todo lo nuevo.
  - Preferencias del 04-12: caras A2 (ojos grandes con pupila SOLO negra, sin lengua, dientes finos); fusil gordo y oscuro (no de juguete); el cañón nunca apunta al suelo; cabeza casi quieta, la actuación va en el cuerpo; nada de texturas planas.
  - Caras copiadas de la referencia: ojos y contorno a mano alzada con temblor, cabeza blanca, enfado en «> <» y bigote plano. Ver `lessons.md`.
  - También: fusil cel con espejo, ametralladora nueva (`mg3d.js`), casco con dos agujeros, ametrallador sentado tras los sacos y manguera doblada.
  - Estándar de producción obligatorio en `references/estandar.md`.
  - Guion v3 (04-12-2026): traducción FIEL de la voz de la referencia, pedida por el usuario (la v2 propia queda descartada).
  - MP3 del usuario recibido (`video/voz80.mp3`, 83,2 s). `sc80.js` tiene 34 planos cortados en las pausas de la voz, copiados plano a plano de la referencia tras su queja («cada movimiento y escena igual»). Auditor a 0 BLOQUEA, sonido en `audio.py` y render en la nube (su app de Windows no tiene Remote Control). Si quiere renderizar en su PC: `video/RENDER_LOCAL.md` y `render_con_voz.bat`.

## Diciembre de 2026 · 82 (cabezas de cartón) y COMPROBADOR · cómo seguir EXACTAMENTE igual
**Lo que pidió el usuario (dic-2026) y no se puede olvidar:**
- **Todo se guarda en GitHub a medida que se hace** (rama `claude/archivoraro-skill`, commit + push tras cada paso): va a cambiar de cuenta y quiere seguir trabajando EXACTAMENTE igual.
- **Siempre en español**, también los mensajes cortos de estado. Nunca inglés.
- **No cambiar planos ni cámara que ya vio sin preguntar** (en el 82 le cambié la cámara y se enfadó mucho). Se pregunta con foto antes/después.
- **COMPROBADOR antes de cada entrega** (`SKILL.md` 4b): con un ERROR no se entrega. Lo pidió: «haz el comprobador con todo lo necesario… errores de cosas superpuestas o bugs, errores de lógica, luces».
- **Tres archivos en cada entrega**: `_VER.mp4` (ligero, verlo en el móvil), `_SUBIR.mp4` (1080×1920 a ≈35 MB, para subir; el de 75 MB no se le abría ni para subirlo) y el completo.
- Fallos «lógicos» que él ve enseguida y yo no veía: objeto que vuela sin mano que lo sujete, varilla que entra por otro agujero, personajes que flotan o que parecen estar de pie encima de otro. Ahora los detecta el comprobador si el dibujo lleva las marcas (`data-hand`, `data-held`+`data-anchor`, `data-rod`, `data-hole`, `window.__SCENE/__THREE`).

**Estado del 82 · Cabezas de cartón (francotirador y titiritero, 1.ª Guerra Mundial):**
- **ENTREGADO el 08-12-2026** con los fallos de lógica arreglados (mano del sargento visible al sujetar la cabeza, varilla por la nuca con la línea recta al francotirador, cajas apiladas hasta los pies, sargento que anda y sube a su caja, el de gafas ya no queda debajo del soldado).
  - Archivos: `proyectos/82_cabezas_carton/video/82_cabezas_carton_CON_VOZ.mp4` (completo), `_CON_VOZ_VER.mp4` (ligero) y `82_cabezas_carton_SUBIR.mp4` (34 MB); 70,4 s.
  - Informe del comprobador: `video/checks/informe82.txt`.
  - Auditorías: `checks/audit82_aprobada.json` (la versión con la cámara que vio) y `checks/audit82_v2.json` (esta).
- El comprobador aún marca fallos pequeños que ya estaban en lo que vio. Le pregunté y no los pidió:
  - caras tapadas a 7–10 s y 27–29 s;
  - fallos de 1 fotograma a 15,7, 66,3, 67,7 y 68,2 s;
  - mano tapada un instante a 25,7 y 52,4 s.
- Pendiente: si da el 82 por bueno, guardar `checks/audit82_v2.json` como `audit82_aprobada.json`.
- **Para volver a renderizar o tocar el 82 en una cuenta nueva:** `bash archivoraro_archivo/proyectos/82_cabezas_carton/video/preparar_3d.sh <scratchpad>/3d`.
  - Instala three 0.170, copia los archivos y regenera `glb82.js` desde `blender/trinchera82.glb`; da el mismo fotograma bit a bit.
  - Render: `FR82=<frames> FORCE=1 TMPDIR=/dev/shm/tmp node render82.js full 4 <w> [f0 f1]` (4 procesos, w = 0..3).
  - Montaje con `audio82.wav` (ffmpeg, crf 18).
  - Los fotogramas 451 y 1892 salen rotos por el propio cálculo de cámara: se copian del anterior (`cp f_00450.jpg f_00451.jpg; cp f_01891.jpg f_01892.jpg`).
  - Los fotogramas NO van en `/dev/shm` (se borra al reiniciar): van al scratchpad.

## RESULTADOS (09-12-2026) — LA FÓRMULA QUE FUNCIONA
- 80 · Fusil doblado: 300.000 visitas en 4 días.
- 82 · Las cabezas de cartón («el titiritero»): 420.000 visitas en 14 horas. El mejor vídeo del canal hasta ahora.
- Fórmula común: un soldado hace algo absurdo → se ríen de él (burla con chiste, mote) → punto de vista del enemigo → «Verás:» + explicación con comparación de casa → el truco funciona y el que se burlaba remata. Gancho en plena acción, sin fecha ni país. Trinchera/guerra, ESTILO 3D con soldados pjT.
- Seguir con esta serie: siguiente idea de soldados con el patrón «latas» (artilugio casero visible + engaño lógico + final grande). Ver textos/ideas_2026-12-08_soldados_absurdos.txt (tanda 8).

- **ACTUALIZADO por el usuario (23-12-2026): 86 dormilón 3,4 M (el mejor) · 82 titiritero 3,1 M · 80 fusil doblado 2,1 M · 88 arpista 600 mil · 84 heladero 40 mil.** Los tres mejores: tirador escondido que los caza + objeto trucado con las manos que se entiende sin voz + parece que desperdicia lo único que tienen. Análisis en `textos/ideas_2026-12-23_guerras_tanda47_francotirador.txt`.

## NICHO DEL CANAL (decisión del usuario, 09-12-2026)
- A partir de ahora el canal es de GUERRAS y cosas de ese estilo (soldados, trincheras, espías, prisioneros, batallas, trucos militares).
- Todas las ideas nuevas deben ser de este nicho y seguir la fórmula del 80/82 (absurdo → burla → enemigo → «Verás:» → funciona).
- Se pueden inventar historias (el usuario lo permite), mejor si están inspiradas en hechos o leyendas reales.

## 83 · El tanque con cadenas (Sherman Crab) · ABANDONADO por el usuario el 10-12-2026 (ver lessons.md «83 · ABANDONADO»)
- Proyecto: `proyectos/83_tanque_cadenas/` (PLAN.md, three/, render/ con kit para el PC del usuario, bocetos/video_v8/).
- El usuario renderizó en su PC la versión SIN VOZ a 60 fps (91,6 s, tiempos provisionales). Comprobador: solo «sin sonido» (normal, falta el MP3).
- **Lo que vio mal: todo son cortes.** Hay que rehacer la cámara como en el 82: una cámara global que viaja de plano a plano, máximo 2 cortes (entrar y salir de la calle del ciego, P16). El usuario iba a decir más fallos antes de tocar nada: esperar su lista.
- Arreglado ya: P20 manos arriba visibles (brazos en V delante de la cabeza).
- Falta: MP3 del guion v5 → sync, render, sonido, comprobador, entrega (_VER, _SUBIR y completo).

### 83 · v9 (09-12-2026, tras las críticas del usuario al render del PC)
- `three/video83v9.py` sustituye a `video83.py` para el montaje: UNA cámara que viaja entre planos (vuelos de 1 s con arco y barrido `blur`), solo 2 cortes (entrar y salir de la calle del ciego), 66 s, andar `walk2` con pies clavados, capa `busy` (gesto nuevo cada ~1 s y cara alternativa cada 1,7 s), gancho y escena del cuello del clip83.
- Guion: ahora **v7** (`textos/guion_83_tanque_cadenas_v7.txt`, 21 frases, ~69 s: burla «¡El tanque con fregona!», «Verás:» antes del ciego, remate del sargento pisando detrás). Antes v6 (`textos/guion_83_tanque_cadenas_v6.txt`): el v5 daba 93 s. **La voz hay que hacerla con el v6.**
- `render/render83.js` aplica en el PC el polvo (`dust`) y el barrido (`blur`) de cada fotograma.
- Comprobaciones: `quieto83.py` = 0 tramos quietos. Siguiente: render en el PC con `frames60.json` (v9) → voz v6 → resincronizar tiempos de `video83v9.py` (dur de cada segmento) → sonido → COMPROBADOR → 3 archivos.

## Forma de trabajar (decisión del usuario, 10-12-2026)
- Orden: guion → fotos → **clip de prueba de 8–10 s en movimiento con subtítulos** para aprobar el movimiento → vídeo entero sin voz (tiempos provisionales) → MP3 → reajuste y segundo render.
- Render: en su PC (GPU) o en la nube, según diga él cada vez; si no lo dice, preguntar.
- Historias inventadas permitidas (no hace falta comprobar datos en la web).

## Limpieza (10-12-2026, permiso del usuario)
- Todo lo anterior al 80 (vídeos ≤79 y pruebas viejas, 107 carpetas) está en `archivoraro_archivo/antiguo/proyectos/`; el motor viejo, SUCESOS, ejemplos y referencias viejas de la skill, en `archivoraro_archivo/antiguo/skill/`. Las rutas `proyectos/7x_…` que salgan más arriba ahora están en `antiguo/proyectos/`.
- En `proyectos/` quedan solo: 80, 82 (PLANTILLA), 83 (abandonado, ejemplo de lo que no hay que hacer), 83b, y lo que usan: pirata_boceto, ref9_caras, caras_nuevas, logo, queso_escena, idea_tanque_cadenas.

## Sesiones (10-12-2026)
- Una sesión por vídeo. Todo se guarda en GitHub en el momento (la sesión nueva solo sabe lo escrito). Sesión larga (≈400k tokens) → guardar estado y proponer sesión nueva. Detalle en `CLAUDE.md` «Sesiones y memoria».
- En el primer mensaje de cada sesión nueva hay que recordarle que active el autocompact (está en `CLAUDE.md`).
- Estado al cerrar esta sesión: no hay vídeo en curso. 83 abandonado. Siguiente paso: ideas nuevas del nicho de guerras con la fórmula 80/82 y el 82 como plantilla, pasando `quejas_usuario.md` en cada etapa.

## Sesión nueva (10-12-2026, tarde) · ideas tanda 10
- Propuestas 3 ideas del nicho de guerras (fórmula 80/82, pasadas por `quejas_usuario.md` A): espejo de barbería («la presumida»), cacharros en la alambrada («el chatarrero»), beicon en tierra de nadie («el chef»). Archivo: `textos/ideas_2026-12-10_guerras_tanda10.txt`.
- Estado: esperando que el usuario elija. Siguiente: guion de 180–200 palabras → bocetos → clip de prueba de 8–10 s → vídeo sin voz.
- El usuario pidió «5 ideas muy buenas» → tanda 11 (`textos/ideas_2026-12-10_guerras_tanda11.txt`): el helado (nieve en la boca), el trapecista (somier contra granadas), el cangrejo (andar hacia atrás), el enterrador (ataúd con «TIFUS») y la presumida (espejo). Esperando su elección.
- Respuesta del usuario a la tanda 11: «la 5 la repetiste» (no repetir ideas), «la 1 me gusta», «la 4 no la entiendo». Apuntado en `quejas_usuario.md`.
- **84 · El helado**: guion v1 hecho (`textos/guion_84_helado.txt`, ~199 palabras ≈ 67 s). Esperando su «sí» al guion. Siguiente: bocetos/fotos (trinchera nevada + roca enemiga) → clip de prueba 8–10 s → vídeo sin voz.
- Guion 84: «está bien menos el ejemplo de la ducha, que no me convence». Propuestas 3 comparaciones nuevas (chimenea, tetera, cristal del coche); esperando elección.
- Eligió la comparación de la chimenea («bastante buena») → guion v2 aprobado. Siguiente: fotos/bocetos dentro del mundo 3D.
- Pidió una **mega flecha** que señale al francotirador enemigo cuando se revela (en «sube una nubecita blanca»), «quedaría divertido». Detalle en `textos/guion_84_helado.txt` (final). No cambia el texto del guion.
- Blender: el usuario creía que ya estaba instalado. Se instala en cada sesión nueva (contenedor nuevo): `python3 -m pip install --no-cache-dir bpy` (bpy 5.3.1, unos 2 min). Hecho en esta sesión.
- **84 · Fotos v1 (10-12-2026)**: `proyectos/84_helado/boc/bocetos84_v1.jpg` (escenario, roca, reparto y 6 momentos: gancho, colleja, mote, francotirador, mega flecha y remate). Decorado: `blender/trinchera84.py` (la trinchera del 82 en invierno; roca del francotirador en (5, G, −46), suelo junto a ella y = 2.089). Escena: `three/scene84.js` (ambiente 'invierno', nieve que cae, llamas del bidón, cartel «¡NO ASOMES LA CABEZA!» y termómetro de −20º). Reparto: `three/chars84.js` (helado = bufanda roja; sargento = bigote y galones; gordo = gorro de lana azul con pompón; bajito = gafas; francotirador enemigo = traje y capucha BLANCOS). Fotos: `three/boc84_def.js` + `fx84.js` + `boc84.js` (rehacer el espacio con `three/preparar_84.sh`). Los fusiles se colocan en la mano REAL del dibujo (se busca `data-hand`).
- Cosas que miré y mejorar en el vídeo: en la colleja no se ve bien la mano del sargento; en el remate, el fogonazo sale junto a la mano y no en la punta del cañón. Esperando el «sí» del usuario a las fotos. Siguiente: clip de prueba de 8–10 s (gancho + colleja) CON subtítulos, preguntando antes si se renderiza en su PC o en la nube.
- **Opinión del usuario sobre las fotos v1 del 84 (10-12-2026, noche):**
  1. La **mega flecha**: la quiere REALISTA, muy detallada y ANIMADA en 3D. Ejemplo que pasó: cartel-flecha de neón curvo con bombillas (rojo y blanco, letrero «DON'T HIT THIS TREE»), de un vídeo de referencia (captura `referencias/ref_flecha_neon.png`).
  2. El gorro del gordo «parece un PNG quieto» → ponerle un **gorro de Papá Noel**, bien puesto.
  3. El traje blanco del francotirador: «muy básico y aburrido».
  4. El vaho de la boca: «nubecitas muy feas» → **humo realista**.
  5. «No es obligatorio usar los mismos personajes siempre.»
  6. Mejor **animación de disparo**.
  7. **Más detalles en el escenario.**
  8. La **nieve del casco** mejor (parece algo raro).
  9. Pasó un vídeo de referencia del nicho guerras (a x2) que le encanta entero: movimientos, escenarios, animaciones y sobre todo cómo se mueven e interactúan los personajes entre sí y con el ambiente. Pidió analizarlo en detalle → `referencias/ref_guerra_x2_analisis.md`.
- Análisis de la referencia x2 hecho: `referencias/ref_guerra_x2_analisis.md` (+ hojas en `referencias/ref_guerra_x2/`). Siguiente: fotos v2 del 84 aplicando sus 9 puntos y el análisis.
- 10-12-2026: el usuario dijo «Sí» a las fotos v2 con todos los cambios (y a la cara ROJA de rabia para el sargento) y pidió además un **clip de 6 s** de cómo interactúan y se mueven los personajes, **renderizado aquí en la nube**, hecho AL FINAL (después de las fotos v2).

### 84 · fotos v2 en curso (10-12, noche)
- Hecho: decorado v2 (pueblo con chimeneas y humo, bosque de abetos con hueco para ver el pueblo, postes de telégrafo, ropa tendida helada, estufa con cazo junto a dos soldados calentándose; rama caída que atravesaba la roca quitada).
- MEGA FLECHA 3D de neón (scene84.js, grupo ARROW): arco que baja desde arriba-izquierda y apunta HACIA ABAJO al francotirador, bombillas en persecución, letrero «¡AQUÍ ESTÁ!», plaquita «¡OJO!», cae del cielo con rebote y salta nieve (parámetros s.arrow = {drop, burst, wob}). En la foto b5 queda bien.
- Humo realista del aliento (fx84.js, humo()): bocanadas con degradado + turbulencia y desenfoque proporcionales al tamaño (si la deformación es fija, el humo pequeño desaparece).
- Disparo: fogonazo con degradado + humo del cañón + casquillo + nieve que salta. Colleja: mano del sargento va al casco del helado (pose.R.to = [id, x, y]) + nieve del casco que salta.
- Gorro de Papá Noel del gordo (santaHat, con ribete de pelo y pompón; __SANTA_SW balancea la punta). Traje del francotirador con manchas, bolsillos, cinturón con cartucheras, capucha con borde de pelo (tipo 'normal'). Nieve del casco rehecha (snowHat v2). Sargento con CARA ROJA (skin ROJA en boc84_def.js).
- Plano nuevo «pueblo» para la comparación de la chimenea (la cámara se gira hacia atrás desde la trinchera; no es corte).
- boc84.js: SOLO2D=1 reutiliza los fondos (meta.json) para probar solo los personajes.
- Falta: revisar hoja v2, enviarla; después clip de 6 s de interacción (renderizado en la nube).
- 23:40 · Hoja v2 enviada (proyectos/84_helado/boc/bocetos84_v2.jpg). Clip de 6 s en marcha: three/clip84_def.js (guion de movimientos) + three/clip84.js (render: `node clip84.js <W> preview 0.5,2.7` o `full 4 <w>`; fotogramas en <W>/clip84). fx84.js tiene ahora draw(B, cam, ground) con efectos graduables {k, id, a}.
- 23:45 · Clip de 6 s ENVIADO: proyectos/84_helado/clip/clip84_interaccion_6s.mp4 (nieve en la mano → boca; entra el sargento poniéndose rojo; colleja con nieve del casco; grita echando vaho; gordo con gorro de Noel se ríe; sin llamas del bidón en este plano: SHOT noFire). Esperando opinión del usuario sobre hoja v2 y clip. Siguiente: clip de prueba 8–10 s del vídeo real y después el vídeo entero sin voz.
- 11-12 · El usuario: «al ser un francotirador no está en una trinchera, está escondido en el campo de batalla». Hay que cambiar el escenario de NUESTRO lado (fuera de la trinchera). Propuesta enviada: escondite en la tierra de nadie nevada (ruinas de una granja con un muro roto o un cráter de obús), tumbado bajo una sábana blanca; el que se burla pasa a ser su OBSERVADOR (con prismáticos) tumbado a su lado, que también remata al final. Pendiente de que lo apruebe.
- 11-12 · El usuario: «regimiento» NO. Propuesto en su lugar: «Desde ese día, todos le llaman «el helado».»
- 11-12 · El usuario: «observador» NO. Propuesto «su compañero».
- 11-12 · APROBADO por el usuario: escondite = RUINAS DE UNA GRANJA en la tierra de nadie (no la trinchera) y un PERSONAJE NUEVO como compañero. Guion actualizado (198 palabras): «Su compañero le da una colleja…», «Desde ese día, todos le llaman «el helado».», «Su compañero le quita el fusil…». NO usar «regimiento» ni «observador».
- Hecho v3: granja en trinchera84.py (muro de delante en z=-17,5 de x -0,2 a 7,2 con tronera en x≈3, mampostería de piedras, carámbanos, nieve al pie, sábanas sobre el muro, paredes rotas, vigas caídas, tejas, paja, rueda, pala; suelo GY=2,135; cables del telégrafo movidos a z=14,5). Personaje nuevo `com` (chars84.js): flaco y alto, gorro de piel con orejeras (ushanka), prismáticos, sábana blanca abierta por delante; el helado pasa a `hel3` (con sábana). Personajes «escondidos»: foot y = GY-0,35 y `wall: WT` → se cortan en el borde del muro (fx84). Cámara delante del muro (lado enemigo) con el pueblo y sus chimeneas detrás. Hoja: proyectos/84_helado/boc/bocetos84_v3.jpg. El clip de 6 s de la trinchera queda obsoleto (hay que rehacerlo en la granja si lo pide).
- 11-12 · El usuario: «hay muchas cosas que mejorar, el gorro está bug y más cosas que las verás tú». Arreglado en v3b (boc/bocetos84_v3b.jpg): ushanka rehecha (orejeras por FUERA de la cabeza, sin la raya blanca flotando, nieve dentro de la copa); el corte del muro sigue el borde de arriba del muro y lleva un labio de nieve encima (fx84, `wall`); asoman cabeza y hombros (KN = GY-0,15); colleja con el brazo derecho del compañero al casco; fuera los cables del telégrafo, las sábanas-bloque y la tronera; piedras redondeadas también en las paredes de los lados; el helado vuelve a llevar solo su bufanda roja (sin sábana).
- 11-12 · El usuario: «mejora el vaho, la flecha y los escenarios muchísimo más; usa el vídeo de referencia (@segmentzero) como base; los movimientos y todo». Hecho en v4 (boc/bocetos84_v4.jpg, hoja con scripts/hoja84.py): MODO REALISTA en scene84.js (`REAL=true`: materiales Standard, ACES, desenfoque BokehPass, luz cálida de invierno, hierba de paja); FLECHA v4 en 3D: gancho rojo con bombillas que se encienden en cadena, letrero ¡AQUÍ ESTÁ! en el centro, plaquita ¡OJO!, postes de acero; la PUNTA BAJA RECTA hacia el francotirador (AR a0 -0,3 → a1 3,17; punta Wd .78 Ln 1.6). Vaho v4 (26 bocanadas, capas sombra/cuerpo/núcleo). Granja con chimenea de ladrillo en pie, pozo, carro volcado, árboles secos, valla rota, barriles, estacas con espino. Planos: escenario = plano general de la granja en ruinas; reparto movido a x -20 (antes salía marrón); b1-b3 y b6 con la cámara mirando más arriba (menos muro); b5 encuadra la flecha entera. FALTA: que el usuario vea la v4; después clip de prueba de la granja con movimientos (8-10 s) y vídeo entero sin voz.
- 11-12 · El usuario (viendo la v4): «el muro y los escenarios mejóralos, el muro parecen círculos raros». Hecho en v5 (boc/bocetos84_v5.jpg): fuera las bolas; MAMPOSTERÍA de piedras planas (stoneb en trinchera84.py: bloques con esquinas desplazadas al azar), en HILADAS SEGUIDAS a lo largo del muro de delante (juntas trabadas, sin rayas verticales cada columna), mortero oscuro (mat 'mortar'), losas de remate, textura T.piedra; luz de relleno fría desde el lado del enemigo (fillL) para que el muro de cara a cámara no salga negro; carámbanos movidos a z GZ-0,31. Casas del pueblo con zócalo de piedra, ventanas con luz cálida (mat 'ventana'), contraventanas verdes ('contra'), alféizar con nieve y puerta. El Blender tarda ≈6 min.
- 11-12 · El usuario (viendo la v5): «mejora los gorros, que sean UNA SOLA PIEZA; las gafas arréglalas; los SUBTÍTULOS SIEMPRE BLANCOS y no amarillos; mejora muchísimo la animación de comer nieve; mucho más realista la alambrada, y los escenarios». (REGLA NUEVA PARA TODOS LOS VÍDEOS: subtítulos blancos.)
- 11-12 · El usuario (captura de b6): «esa extensión qué es, es horrible, no la uses» → (malentendido: cambié los ojos de sorpresa y se enfadó) «usa la que estabas usando antes, así estaba muy bien; lo que quería cambiar era la ANIMACIÓN DE COMERSE LA NIEVE». k_sorpresa original se queda. Lo feo era la nieve en la boca (bocaNieve: bola blanca pegada a la boca).
- 11-12 · v6 (boc/bocetos84_v6.jpg) + clip de prueba clip/clip84_comer_nieve_5s(_VER).mp4 (clip84b_def.js; `DEF=clip84b_def.js node clip84.js $W full 4 w`): gorros de UNA PIEZA (ushanka1 y casco1 en chars84: una silueta, un contorno, partes pintadas dentro); subtítulos BLANCOS; alambrada de CONCERTINA (espiral con púas, piquetes de hierro, hilos; sin bisel → GLB 50 MB, antes 96); cráteres de obús con metralla; reparto y «nuevo» en la calle del pueblo. Comer nieve v2: mira a los lados → mano al muro (polvo de nieve) → sube el puñado → boca abierta (k_sorpresa) → ¡ñam! con migas → mastica ojos cerrados → cerebro congelado (azul, tiembla, rayitas, k_ahogo) → traga → chulo sin vaho; el compañero le mira. CARRILLOS HINCHADOS QUITADOS («están fatal animados»). Pendiente: respuesta del usuario sobre «las gafas» (¿prismáticos?).
- 11-12 · El usuario: «haz el gancho inicial visual más entretenido, con más retención». Hecho clip/clip84_gancho_6s(_VER).mp4 (clip84c_def.js, un plano sin cortes): fotograma 0 = primerísimo plano contrapicado del helado con la boca enorme y el puñado GIGANTE subiendo → ¡ñam! con migas y sacudida → la cámara se aleja rápido (escondido tras el muro, el compañero se gira) → segundo puñado sin parar → cerebro congelado (azul, zoom rápido) → apunta con el fusil (sale por abajo, nunca cruzando la cara) → la cámara viaja al TERMÓMETRO del poste (nuevo en scene84: `s.thermo {pos, v, frost}`, mercurio de +6 a −20 y escarcha) «A VEINTE BAJO CERO». COMPROBADOR: único error «sin sonido» (prueba sin voz, normal). El usuario: «has hecho al principio un plano muy grande» → el primer plano se abre (cabeza entera con gorro + hombros + muro), nada de cara llenando la pantalla. «Mejora un poco el termómetro» → termómetro v2: latón con la parte de arriba redonda, placa esmaltada envejecida, tornillos, tubo de cristal con brillo y abrazaderas, bulbo rojo brillante, franja roja en −20, nieve encima, carámbanos, colgado de un clavo con alambre y algo torcido; encuadrado entero por encima del subtítulo.
- 11-12 · Parte de la CHIMENEA (fotogramas 15-16): el usuario propone una escena nueva: «como si hubiera un cazador; delante tiene un bosque con muchos árboles, detrás se ve el humo, y la cámara vuela hasta un plano de la casa echando humo». El usuario: «móntala y luego te corrijo». HECHO clip/clip84_chimenea_cazador_7s(_VER).mp4 (clip84d_def.js): cazador = francotirador enemigo (capucha blanca) en el borde de un bosque espeso (Blender: «bosque del cazador» en x≈-66, z≈-36, 150 abetos + fila espesa delante); humo gris alto que asoma por encima de las copas (PUNTOS.chimeneaBosque, emisor grande); la cámara sube, sobrevuela los abetos, baja a la CABAÑA de troncos (tejado nevado, chimenea de piedra, ventanas con luz, leña, tocón con hacha) y termina metida en el humo (pantalla blanca = transición a la granja). Voz: «Y desde lejos, igual que sabes qué casa tiene gente por el humo del tejado… se sabe dónde hay alguien respirando». Esperando correcciones del usuario.

- 11-12 · Correcciones del usuario a la escena del cazador: «¿El humo no sería negro? Mejora muchísimo el traje del francotirador». HECHO:
  · Humo de la cabaña NEGRO (scene84.js): columna alta casi negra 0x2c2c30 + chorro gris carbón 0x5c5c62 pegado a la chimenea (fade-in rápido `fin:30`) para que se vea salir de la chimenea contra los abetos oscuros (negro puro no se veía sobre el bosque). El final ahora entra en humo NEGRO (transición por negro, no por blanco). Las chimeneas del pueblo siguen con humo blanco.
  · Traje del francotirador v3 (chars84.js, al final): bata de nieve con volumen, pliegues fruncidos por el cinturón, camuflaje roto suave, tapeta con botones, correaje de cuero en Y con hebillas, cinturón con 4 cartucheras, funda colgando, tiras de arpillera blanca; capucha de TELA de una pieza (sin las bolitas de antes) con borde fruncido, sombra alrededor de la cara, cordones con pasadores y nieve encima (`capucha3`, ids Cp3* para no chocar con las de la cara). Foto: boc/traje_francotirador_antes_despues.jpg (clave `traje` en boc84_def.js). Re-render: clip/clip84_chimenea_cazador_7s(_VER).mp4. Esperando opinión del usuario.
  · OJO: clip84.js NO copia scene84.js a la carpeta de trabajo: tras tocarlo, `cp three/scene84.js $W/`.
- 11-12 · El usuario sobre la escena del cazador v1: «No me gusta nada el clip, es muy parado, aburrido y robótico; también mejora el aspecto de esas escenas, casa, árboles…». EN MARCHA v2:
  · Blender: ABETO v2 `pine2` (6 pisos en ESTRELLA con puntas caídas, nieve en cada piso, 3 verdes pine/pine2/pine3, tronco `bark`, montículo al pie), 230 abetos + fila espesa del borde, abetitos y matorrales, rocas nevadas, troncos caídos, ventisqueros. PASILLO CURVO `PATHC` sin árboles para que la cámara vuele entre los abetos (curvo para que la cabaña NO se vea desde el cazador). Cabaña: testas claras de los troncos (`logend`), labio de nieve y CARÁMBANOS en los aleros, porche con tejadillo, farol encendido (`lantern`), nieve amontonada en las paredes, valla de palos, boca de chimenea negra. `cabanaLuz` en puntos84.json → luces cálidas (PointLight) en scene84.
  · Animación (clip84d_def.js v2): cámara Catmull-Rom (sin frenar en cada punto = no robótica) + cámara al hombro; el cazador agachado junto a la roca OLFATEA, gira la cabeza de golpe (k_sorpresa), sonríe (k_chulo) y APUNTA; latigazo de cámara al humo; vuelo rápido entre abetos; sale al claro y rodea la cabaña; sube a la chimenea y entra en el humo negro.
  · HECHO y entregado clip/clip84_chimenea_cazador_7s(_VER).mp4 v2 (GLB 57 MB). Esperando opinión del usuario.
  · v3 (11-12) el usuario sobre la v2: «no me gusta; que la cámara suba por encima de los árboles; se corta el francotirador; lo que tiene encima de la cabeza (traje) no me gusta». HECHO: grúa vertical desde el cazador (sale por ABAJO y centrado, nunca cortado de lado ni la cabeza por arriba), vuelo rasante por encima de las copas hacia el humo, picado a la cabaña, chimenea y humo negro. Capucha SIN el montón de nieve encima. Entregado clip/clip84_chimenea_cazador_7s(_VER).mp4 v3. Esperando opinión.
  · v4 (11-12) el usuario: «hay algo que no me gusta cuando se acerca a la casa, no sé». Diagnóstico: la cámara hacía sube-baja (bajaba pegada al tejado blanco con la chimenea cortada, se metía en la esquina de los carámbanos y volvía a subir), nunca se veía la casa de frente, y casi 1 s de pantalla gris al final. HECHO: bajada limpia por el final del pasillo despejado (sin rozar abetos) a una vista 3/4 de frente a la altura de una persona (ventanas encendidas, porche, farol, valla abajo), empuje suave y subida siguiendo el humo hasta meterse en él (gris solo los últimos ~0,2 s). Entregado clip84_chimenea_cazador_7s(_VER).mp4 v4. Esperando opinión.
  · v5 (11-12) el usuario: «no me gusta cuando baja al suelo enfrente de la casa; tampoco me gusta mucho la casa; la cámara parece que va a parones». HECHO: (1) la cámara YA NO baja al suelo: grúa desde el cazador, vuelo sobre las copas, vista AÉREA 3/4 de la cabaña en su claro y giro hasta la chimenea y el humo; (2) CABAÑA v2 en Blender: zócalo de piedras, troncos marrones naturales (`log`) con testas, tejado empinado de tejas oscuras (`shingle`) con nieve gruesa que deja ver una franja de tejas y carámbanos, frontones de tablas (`gable`) con ojo de buey encendido, contraventanas verdes y jardineras, porche con farol, leñero adosado, chimenea de piedras irregulares; (3) PARONES: el zoom iba con smoothstep por tramo y los tramos tenían velocidades distintas → ahora una sola curva Catmull-Rom recorrida por LONGITUD DE ARCO con perfil de velocidad suave (clip84d_def.js `spl`/`sAt`/`vel`), comprobado: la velocidad por fotograma no cae a cero en ningún momento. Entregado clip84_chimenea_cazador_7s(_VER).mp4 v5. Esperando opinión.
  · 11-12 · Propuesta de la ESCENA SIGUIENTE (tras el humo): 1) sale del humo negro y se convierte en el VAHO del compañero; el helado con la boca llena de nieve no echa humo («…y no echa humo»); 2) «el helado espera… espera…» apuntando por la tronera; 3) «…sube una nubecita blanca» + mega flecha (b5); 4) el compañero le quita el fusil, nieve en la boca, dispara (b6). Fotos enviadas: boc/frames84_escena_siguiente.jpg (claves s1, s2, b5, b6 de boc84_def.js). Esperando opinión.
  · 11-12 · El usuario: «el ¡OJO! quítalo» → quitada la plaquita ¡OJO! de la mega flecha (scene84.js). La flecha CAE DEL CIELO (arrow drop 0→1 con rebote, burst de nieve al clavarse, wob al vibrar), no aparece de golpe.
  · 11-12 · El usuario: «sube todo un poco, parece que le pincha la cabeza» → flecha subida 0,6 m (ARROW_TARGET y 2.85→3.45 en scene84.js): la punta queda con aire por encima de la capucha.
  · 11-12 · FINAL propuesto y fotos enviadas (boc/frames84_final.jpg; claves f1, f2, b6, f4): 1) el compañero le quita el fusil al helado (sorpresa); 2) se mete nieve en la boca, se pone azul y tiembla; 3) dispara sin vaho; 4) cierre en seco en la roca: la nubecita ya no está, solo la flecha. Esperando opinión.
  · 11-12 · El usuario: «monta el vídeo y luego corrijo». EN MARCHA el VÍDEO ENTERO SIN VOZ (73,2 s): three/clip84v_main.js (escena maestra) + scripts/montar84.py (genera three/clip84v_def.js pegando los clips aprobados gancho/comer nieve/cazador) → `python3 scripts/montar84.py; DEF=clip84v_def.js node clip84.js $W full 4 w` (fotogramas en $W/clip84v). Tramos: A gancho 0–6 · B colleja 6–12 · C comer nieve 12–17 · D «mirando una sola roca» 17–21,5 · E apodo con baj4/gor4/sar4 asomando 21,5–27 · CORTE 1 · F enemigo 27–35,5 · G respira 35,5–41,9 · H «Verás» (la cámara sigue el vaho y vuela al bosque) 41,9–47,2 · I cazador 47,2–54,2 · fundido por el humo negro (B.fade en fx84) · J «no echa humo» 54,2–59,7 · K espera + nubecita + flecha que cae 59,7–65,7 · CORTE 2 · L final (quita el fusil, nieve, dispara, la cámara sigue la bala a la roca) 65,7–73,2. Subtítulos repartidos a ojo (sin voz aún). fx84: fusil no se dibuja si el personaje está fuera de cuadro.
  · Regla aprendida: el usuario quiere ACCIÓN continua: personajes que hacen cosas y cámara que no para; nada de planos quietos ni movimientos que arrancan y frenan.

  · 11-12 · El usuario pasa la VOZ (ElevenLabs, 71,5 s) y pide: «en vez de el helado, EL HELADERO» (guion y subtítulos), «haz los recortes para que quede todo fluido y hazlo bien, usa el comprobador y arregla lo que veas mal, no hace falta que me preguntes». HECHO:
    - Guion (textos/guion_84_helado.txt) y subtítulos con «heladero». El vídeo pasa a llamarse «El heladero».
    - Voz en 84_helado/audio/voz84_original.mp3. Sin Whisper (huggingface bloqueado en la nube): scripts/alinear84.py alinea el guion con las PAUSAS de la voz (DP por tramos + sílabas) → audio/words84.json. scripts/recortar84.py acorta las pausas (dentro de frase ≤ 0,20 s, tras punto ≤ 0,27, entre frases ≤ 0,32, «espera… espera…» 0,42) → audio/voz84_recortada.wav (66,9 s) + words84_recortada.json.
    - clip84v_main.js: cada tramo dura lo que su frase (montar84.py pega `VOZ`; `TT('B')`, `wl('K','sube')`); los clips aprobados (gancho, comer nieve, cazador) se estiran/encogen a su frase; colleja en «colleja», flecha cae en «sube», disparo en «dispara» (tramo L acelerado hasta el disparo con addWarp). Subtítulos BLANCOS con los tiempos reales (trozos de 1–3 palabras, nunca cruzan una coma) y tamaño automático para que no se salgan (fx84 wordSVG). Vídeo 68,9 s.
    - Sonido: audio/audio84.py (música A del 82 vía musopts, viento de nieve, bocados, colleja, risas, latido con el enemigo, respiración, olfateo, flecha que cae con silbido+golpe+boing, disparo con eco).
    - El usuario (11-12): «sigue como ahora, me encanta que lo hagas rápido» → RENDER SIEMPRE CON 4 PROCESOS EN PARALELO (uno por núcleo): `for w in 0 1 2 3; do (DEF=x_def.js nohup node clip84.js $W full 4 $w > $W/r_$w.log 2>&1 &); done` (≈100 fotogramas/min en la nube; ojo: el último argumento es el número de proceso, no la letra «w»).
    - ENTREGADO 11-12 (v1 con voz, 68,9 s): 84_helado/video/84_el_heladero(_VER,_SUBIR).mp4. COMPROBADOR: 0 errores, 2 avisos (el fundido del humo negro en 51,4 s, buscado). Arreglos de esta vuelta: fotograma negro en «Verás» y 3 giros rotos (el punto de mira pasaba por la cámara) → `fixLook` en path() de clip84v_main.js (la cámara mira en dirección y gira por el lado); el final ya no gira antes del disparo (vel L .04); fx84 disparo sin fusil en cuadro no rompe. Revisión final hecha (9 hojas). Esperando opinión del usuario; falta portada y descripciones.
  · 11-12 · El usuario sobre la v1 con voz: «muy mal, hay un montón de partes muy aburridas, literalmente no pasa nada, solo el personaje y el guion». Apuntado en quejas_usuario.md. Tramos flojos: D «horas sin moverse», E apodo, F enemigo (8 s quieto), G respira, J «no echa humo», principio de K «espera… espera…». Propuesta de acciones nueva por tramo enviada; esperando respuesta.
  · 11-12 · El usuario: «tiene que ser entretenido, que pase algo constantemente en pantalla» y «el francotirador escondido parece que solo tiene cabeza y no cuerpo, rarísimo, muy mal todo». → rehacer tramos D, E, F, G, J, K con acción continua + enemigo TUMBADO con cuerpo visible (bulto con silueta, botas, sábana blanca). Primero fotos.
  · 11-12 · v2 HECHA (commit «84 v2»): francotirador TUMBADO con cuerpo entero (`window.PRONE` en chars84.js: cabeza PJ82 + bata, camuflaje, cartucheras, sábana con nieve, botas; `ENE()` en clip84v_main.js; respira con `breath`, mueve la bota con `kick`; su vaho sale hacia la roca oscura `breathDir -1`). Efectos nuevos `window.FXX` en chars84.js (gancho en fx84: nieveCabeza, pajaro, reloj, cartel, cono, icono ✓/✗, copos, zzz, carambano, conejo, mira, sello, cebo, bola). Acción por tramo: D bola de nieve al casco (ni se inmuta), reloj rápido, nieve en el casco, pájaro que picotea, carámbano, el compañero se duerme · E cartel «HELADERÍA», gor4 levanta un cucurucho vacío, ojos en blanco, el pájaro se va · F conejo que salta hasta el enemigo, le olfatea y se le sube a la espalda; abre los ojos, mueve la bota; la cámara se mete en la MIRA (vista por la mira) · G la cruz barre el muro, asoma un casco de cebo; fuera, vaho enorme, círculo rojo y sello ¡ERROR! · J bocado con migas, ✗ al compañero, el heladero sopla copos ✓, el compañero aguanta (rojo) y le explota la nube · K carámbano y nieve que crecen, reloj, ronquidos. Sonido de todo eso en audio84.py (aleteo, picotazos, tictac, ronquidos, saltos, clic de la mira, sello, buzz/ding, soplido, puf). Render v2 con 4 procesos.
  · 11-12 · Arreglos del comprobador de la v2: la mira ya no se cierra del todo en negro (radio mínimo 120); el enemigo se quita del plano en H a los 0,45 s (fotograma roto en 40,7).
  · 11-12 · El usuario sobre la v2 (renderizada, NO entregada): (1) quitar el CONEJO, queda raro; (2) la postura de tumbado no le gusta, mejorarla; (3) «se pasa horas mirando una sola roca» sigue aburrido; (4) ALEJAR al francotirador enemigo, está muy cerca; (5) la cabaña del cazador tiene que ser OTRO ESCENARIO (no el mismo moviendo la cámara): ahí se permite un CORTE; (6) al final, cuando dispara, el enemigo tiene que RECIBIR el balazo.
  · 11-12 · v3 EN CURSO: francotirador tumbado v3 (brazos finos y manos redondas del reparto, fusil con bípode; boc/francotirador_tumbado_v3.png) + versión DE FRENTE `ENE({front:true})` para los planos desde la granja (mira y apunta a cámara), nieve delante y sombra. Enemigo 28 m más lejos (roca en z −74; Blender con DZ en trinchera84.py; ARROW_TARGET z −73,25; YS 2.052) pero VISIBLE con teleobjetivo (ROCA fov 4,2). Cabaña en su propio escenario (x −220 en Blender, colinas, suelo `bosque_suelo`), tramo I con CORTE y luz de tarde. D = cámara rápida día→noche→día (mood en la cámara). F sin conejo: vuelo largo por la tierra de nadie, nieve encima, guiño, mira. H: tres bocanadas, sin vuelo. L: el enemigo RECIBE el balazo (FXX impacto «¡PLAF!» + estrellas). El usuario: «lo estás complicando todo» → cambios simples. Pendiente: ver fotos, render, comprobador, entrega.

### 84 — v6 (11-12-2026, en render)
- Quejas: «sigue pareciendo una pegatina» + **caras prohibidas `k_decidido` y `k_abiertos`** (no usarlas nunca).
- Hecho:
  - Francotirador enemigo con cabeza del reparto, cuerpo tumbado más largo y botas del vídeo del tanque.
  - Tono del dibujo ajustado a la luz de la escena (filtro `TONE(haze)`, `haze: .35` de lejos). Caras `k_picaro` y `k_sonrisa`, con los ojos abiertos.
  - **Nueva técnica:** un VENTISQUERO 3D (scene84 `MONTON`) se apoya en el suelo real (`fitMonton`, porque el rayo no da con el terreno). Cuando la cámara está delante (z > −72,5), se pinta otra vez solo la parte delantera en una capa PNG transparente (`fg`). comp84 la mete en el SVG justo encima del enemigo (`window.__FG`), y los personajes más cercanos siguen tapándola. Por eso se quitó la nieve dibujada de delante.
- Siguiente paso: render completo → comprobador → entregar los 3 archivos.
- **v7 (11-12, en curso):**
  - Quejas: «la línea blanca de nieve está fatal» y «¿y si rehaces las piedras y haces algo más currado?».
  - Se quita el ventisquero (MONTON, que ya no se añade a la escena).
  - En Blender: rocas nuevas (`boulder`: icosfera con bultos y nieve que cae por encima con borde ondulado suave) y un **NIDO de sacos nevados** (`nido_sacos`/`nido_nieve`, una fila en media luna delante de él).
  - Capa delantera POR PROFUNDIDAD en scene84: se repinta la escena recortada entre 3,5 m delante del enemigo y él, y va encima del enemigo. Sin desenfoque, porque el composer pierde la transparencia.
  - Enemigo con los pies en YS − .05.
- **v8 (11-12, en render):**
  - Queja: «súper feo, se traspasa, superpuesto… piensa bien cómo hacerlo» → **el francotirador enemigo ahora es un MUÑECO 3D** en scene84 (`SN`/`window.SNIPER`):
    - capucha blanca redonda con contorno negro de grosor fijo en pantalla (`sInk`);
    - CARA del reparto como textura: comp84 `FACE84(ch)` rasteriza el óvalo de PJ82 en cada fotograma (parpadeo, miradas y gestos del guion);
    - chaqueta con correaje, brazos finos oscuros con manos redondas, botas del tanque y fusil con mira y bípode;
    - nieve 3D en la capucha (sustituye a la fx `nieveCabeza` del enemigo);
    - cabeza girada hacia la cámara (±0,85 rad).
  - clip84.js saca el personaje `ene` de `CLIP84.scene(t)` y lo manda a SHOT (`ene`); el enemigo 2D ya no se dibuja (`__ENE3D`).
  - Quitados: el nido de sacos y la capa delantera. Se quedan las rocas nuevas.
- **v9 (11-12, en render):**
  - El usuario rechazó el muñeco 3D («¿por qué has cambiado el estilo de dibujo? no, no y no»): queja apuntada. Se volvió al dibujo 2D de la v5 (scene84, comp84, clip84 y fx84 = commit d1108b6).
  - El usuario eligió: «como la v5, pero que no parezca un PNG, que esté dentro del vídeo» + **las rocas nuevas**.
  - Hecho:
    - una roca pequeña nevada DELANTE de él con el fusil apoyado encima, y otra a su derecha (Blender, `boulder`);
    - capa delantera por profundidad: rocas y suelo cercano le tapan el cuerpo;
    - sombra radial suave bajo el dibujo de frente.
- **v9 ENTREGADA (11-12):** `video/84_el_heladero{,_VER,_SUBIR}.mp4`.
  - Comprobador: 0 errores. Avisos: la mira en 33,9 s y el fundido en 51,3 s, los dos buscados.
  - Arreglo: en L, tras el disparo, sin compañeros (su nieve dibujada flotaba en el cielo al volar la cámara).
  - Siguiente paso: esperar lo que diga el usuario; después, portada y descripciones.
- **Pendiente (el usuario, 11-12): «el suelo se ve transparente en el plano del francotirador tumbado»** (unas formas grises redondas gigantes bajo las rocas, en 27–33 s y en el final). Viene de la v3 (cuando se movió todo 28 m atrás). El comprobador no lo detecta y yo no lo vi en las hojas. **NO arreglarlo hasta que el usuario lo diga.**
- **Comprobador ampliado (11-12):** nuevas pruebas de suelo transparente, bordes, tirones, agujeros, borrosa, cortes, subtítulos, silencios y entrega. Con la v9: 0 errores, 8 avisos; el SUELO salta en 26–29, 41–43, 48,8 (tejado, falso) y 60,5–61,3.
- **v10 (11-12, en render):** el usuario: colleja no se ve, HELADERÍA fea, primer plano del enemigo muy rápido, enemigo de frente raro, vaho por sitios raros, cámaras lentas con planos vacíos, cosa rara en la mira. Arreglos:
  - SUELO TRANSPARENTE: la malla `nomansland` tenía las caras hacia abajo → `side:DoubleSide` en el material del terreno (scene84). Capa delantera: suelo solo en profundidad (sin escalón ni rocas «reflejadas»).
  - Colleja: plano de los dos antes del golpe. HELADERÍA: pintada en el muro (sin tablón). Cebo: casco en un palo.
  - Enemigo SIEMPRE de frente (F, G, H): sin cúpula ni botas, sin nieve encima, fusil a un lado de la cara; vaho desde la boca.
  - Giros rápidos (`chain`) en D, E, K, L en vez de vuelos lentos; zoom desde la granja en K y L (sin desenfoque y con near=1 para que no salgan rayas).
  - La mira muestra ya su vista al entrar.
- **v10b (11-12):** el usuario: «del 28 al 44 fatal, no pasa nada, el vaho no se ve y sale por el pecho, el guion lo tapa». F/G/H REHECHOS con gags por frase, nube de vaho de dibujo (`FXX.bocanada`), copo, estallido, prismáticos; enemigo 12 cm más alto (`EB`) y encuadres con la cara por encima del subtítulo. Copia de la v10 en scratchpad/clip84v_main_v10.js.
- **v11 (11-12):** el usuario: «del 8 al 16 muy parado, tiene que tener retención» y «nada de círculos, X ni ticks».
  - B (final) y C rehechos en `clip84v_main.js`. C ya NO usa el clip84b: el compañero bota de rabia y le zarandea en «cazándonos»; él se come una bola en «nieve?»; en «ni contesta» mastica girando la cara; en «traga» se pone azul y tiembla; en «otro puñado» coge uno gigante y el compañero levanta los brazos; al final niega con la cabeza. La cámara se mueve con cada palabra y acaba en `Cend`, donde arranca D.
  - Quitados: el círculo rojo y el sello ERROR (G), los iconos ✓/✗ (J), los relojes (D y K) y las «zzz» (K).
  - Copia de la v10b en scratchpad/clip84v_main_v10b.js.
- **v12 (12-12):** el usuario: «el disparo es horrible, mira el del titiritero; poca retención; muchos errores».
  - L rehecho como el disparo del 82: bala seguida por la cámara, impacto sin letras, el enemigo se hunde en la nieve (fx `recorte`), el fusil vuela (`FXX.fusilVuela`, `FXX.balazo`, `FXX.bala`) y fundido. Fuera la flecha ¡AQUÍ ESTÁ!, el ¡PLAF! y las estrellitas.
  - K: la nubecita es de dibujo y sube de la boca, con más zoom. F: sin prismáticos (en «nadie le ve» se pone blanco y cierra los ojos); la mira entra directa. G: nubes pegadas a la boca, hacia los lados. D: giro más corto a la roca. E: más cerca y la pintada en otro sitio. El compañero lleva el fusil bajo el brazo mientras come.
  - Copia de la v11 en scratchpad/clip84v_main_v11.js.

### 84 v13 (12-12)
- Enemigo: caras con transición (parpadeo + fundido + gesto de cabeza) — ENE perezoso (`_lazy`), el `scene(t)` del montaje pone faceFrom/faceU y llama a PRONE.
- Fusil del enemigo de frente rehecho de perfil bajo la barbilla (chars84.js PRONE).
- J: sin vaho del compañero al principio, vaho hacia la izquierda (breathDir -1, mouthY 500), sin la mano a la boca.
- Vuelve la MEGA FLECHA en K (cae en «sube») y L; final de K abre a f7.5 para verla entera.
- v13 entregada (12-12): comprobador 0 errores, 6 avisos de siempre. Vaho del compañero en K también corregido (breathDir -1, mouthY 500).
- v13c entregada (12-12): menos rebote; heladero en D cambia de cara (esfuerzo con la bola → serio → aburrido → medio dormido → chulo). Comprobador 0 errores.
- v13d entregada (12-12): vaho desde la boca (mouthY por defecto 305) y hacia fuera (com breathDir -1); caras del enemigo con mínimo 0,4 s y cambio de 0,55 s; sin parpadeo en caras de más piezas (guiño). Render completo, comprobador 0 errores.
- v13e entregada (12-12): quitado el cuadrado negro de la esquina (vaho con la boca fuera de pantalla). Render completo, comprobador 0 errores.
- Títulos y descripciones del 84: textos/descripciones_84_heladero.txt; portadas en proyectos/84_helado/portada/ (elegida 61.6). Vídeo 84 TERMINADO, listo para subir.
- Preferencia (12-12): textos para publicar SIN emojis y en bloques fáciles de copiar.
- Portada elegida del 84: portada84_9.0.jpg (heladero comiendo nieve + compañero rojo).

## Sesión nueva (12-12-2026) · VÍDEO 85
- 84 «El heladero» terminado. Empieza el 85.
- Propuestas 3 ideas (tanda 12, `textos/ideas_2026-12-12_guerras_tanda12_video85.txt`): fuelle de pimienta al trigal («el cocinillas»), trompeta desafinada que tapa un túnel («Beethoven») y bufanda-cuerda del prisionero («la abuela»). Esperando elección.
- El usuario: «son muy malas y aburridas, piensa 5 buenas» (queja apuntada). Tanda 13 (`textos/ideas_2026-12-12_guerras_tanda13_video85.txt`): bañera de hierro («la princesa»), campanario («el monaguillo»), veinte pipas («la locomotora»), paisaje pintado («Picasso»), muñecos de nieve («el niño»). Esperando elección.
- Tanda 13: «Son muy malas» (queja apuntada). Tanda 14 (`textos/ideas_2026-12-12_guerras_tanda14_video85.txt`), trucos con base real y «¡ahhh!»: las 250 balas del cañón al rojo («el contable»), la tercera cerilla («el supersticioso»), el rayo y el trueno («el contador»). Esperando elección.
- Tanda 14: «Son aburridas; puede ser cualquier guerra o situación». Tanda 15 (`textos/ideas_2026-12-12_guerras_tanda15_video85.txt`): mira tirada a la nieve («el cegato»), barco cebra («el payaso»), cerdo por la muralla («el loco»), ropa del capitán por el tubo del torpedo («el sastre»), pis en la ametralladora («el guarro»). Esperando elección.
- Tanda 15: «Muy bien, pero ya las vi a otros creadores». Tanda 16 INVENTADA (`textos/ideas_2026-12-12_guerras_tanda16_video85.txt`): harina al aire («el panadero»), girasoles («la florecilla»), palomas («el abuelo»), hoguera («el cocinero»), lago helado («el pescador»). Esperando elección.
- Tanda 16: «lamentables, piensa bien» (queja apuntada). Tanda 17 (`textos/ideas_2026-12-12_guerras_tanda17_video85.txt`), artilugios fabricados paso a paso: sartén de billar («el billarista»), cometa con granada («el niño»), telefonista («el cotilla»), arco del somier («Robin Hood»), río desviado («el fontanero»). Esperando elección.
- Tanda 17: «poca originalidad; vale cualquier situación: tanques, aviones, bombas». Tanda 18 (`textos/ideas_2026-12-12_guerras_tanda18_video85.txt`): tanque trineo («el esquiador»), agujero en el suelo del tanque («el fontanero»), patata en el tubo de escape («el cocinillas»), puente serrado («el carpintero»), tanque de cartón («el caballo»). Esperando elección.
- Tanda 18: «raras y no molan». Tanda 19 (`textos/ideas_2026-12-12_guerras_tanda19_video85.txt`), 3 creíbles: saludo al saco («el general»), rifle de elefantes («el cazador»), bomba en el calcetín («el lavandero»). Esperando elección.
- Tanda 19: «vaya mierda, no estás pensando». Tanda 20 (`textos/ideas_2026-12-12_guerras_tanda20_video85.txt`), filtradas con las 6 piezas del 80/82: el que no se muere («el zombi»), la mina devuelta («la niñera»), cañones contra su propia trinchera («el cobarde»). Esperando elección.
- Tanda 20: «quiero ideas REALES como la del erizo checo». Tanda 21 (`textos/ideas_2026-12-13_guerras_tanda21_video85.txt`), objetos de guerra reales: mina antitanque que no salta con personas («el bailarín»), mina con cuernos («el ganadero»), sumidero de granadas («el jardinero»), espárragos de Rommel («el agricultor»), globos de barrera («el payaso»). Esperando elección.
- Tanda 21 (13-12, pedida desde la sesión del 84): cristalero, pastor (balas al cielo), radio de las vacas, agua de beber en la ladera, tanque enterrado. Archivo textos/ideas_2026-12-13_guerras_tanda21_video85.txt. Esperando elección.

### 13-12-2026 · 85 elegido: idea 1 de la tanda 21 «LA MINA QUE NO EXPLOTA (el bailarín)»
- El usuario: «Haz bocetos de la uno… no quiero volver a ver un vídeo con tantos errores como el de la nieve».
- Guion v1: `textos/guion_85_mina_bailarin.txt` (≈188 palabras, aún sin aprobar).
- Bocetos v7 (10 planos: e1–e3 escenario/reparto, b1 gancho, b2 mote, b4 comandante prismáticos, b5 pisan, b6 avanza, b7 BUM, b8 final): `proyectos/85_mina_bailarin/boc/` (hoja: `hoja_bocetos_v7.jpg`). ESPERANDO el «sí» del usuario.
- Pipeline: decorado del 83 (campo de minas + Sherman sin rodillo, gris, nº 7, escotilla) parcheado con `three/hacer_scene85.py`; planos en `three/planos85.py` (encuadre automático `encuadre85.py`); render `boc85.js` + `comp85.html`. Montar el espacio de trabajo en sesión nueva: `bash proyectos/85_mina_bailarin/preparar_85.sh /tmp/ws85` (probado).
- Corregido en bocetos: brazos que cruzaban la cara (en pose `d`, dx>0 = HACIA FUERA en los dos brazos; dx<0 cruza el cuerpo), b8 solapado (ahora sargento izq., comandante al fondo en medio, bailarín dcha.), b7 tanque cortado (ahora entero + comandante en la escotilla).
- Falta: decorado de la comparación (báscula del baño + pluma, corte 1); tanque dañado/humeando en b8; luego clip de prueba 8–10 s (preguntar PC o nube).

### 13-12-2026 (tarde) · 85 rehecho: ESCENARIO NUEVO + REPARTO NUEVO (lo pidió el usuario tras ver v7)
- El usuario: «personajes nuevos, no lo de siempre, más variedad; escenarios mejores, no reutilices; piensa dónde pasaría y crea el escenario perfecto con todos los detalles; mete gente de fondo». Después: «NO les pongas coloretes NUNCA» y «cópiales las BOTAS del vídeo del pincho y el tanque (erizo checo) a TODOS».
- Escenario: `three/desierto85.js` (todo en three.js, sin Blender): desierto del norte de África 1942, campamento (red de camuflaje sobre el nido de ametralladora, 3 tiendas, camión con lona y bidones, cisterna «AGUA», cocina con trípode, fuego y humo, toldo con mesa, cajas «MINAS» (una abierta con minas), radio con mástil, tendedero, pasarela de tablas, ruedas, poste «EL CAIRO 240 km / COCINA / ¡MINAS!», palmeras), alambre de un hilo con triángulos rojos y carteles «¡PELIGRO! MINAS», calle de patrulla con cinta blanca, HUELLAS del bailarín en la arena, camión quemado y calavera de camello en el campo, línea enemiga (sacos, concertina, 2 tanques, tiendas, camión), dunas, mesetas, postes de telégrafo y oasis. El campamento está en z<0 para salir al fondo con la cámara mirando hacia él (yaw≈40, sol de cara).
- Reparto: `three/chars85_2d.js`: bl = EL BAILARÍN (1,94 m, salacot, pañuelo rojo) · sx = sargento (bajito y ancho, quepis, bigote pelirrojo de manillar) · sk = el sij (turbante, barba negra) · gd = gordito (pañuelo y gafas de moto) · ce = comandante enemigo (barrigón, gorra tropical con gafas, puro, cicatriz) · ea/eb soldados enemigos (salacot / gorra) · FONDO: cn centinela, ca/cb cavando y con sacos (sombrero australiano / pañuelo de 4 nudos), co cocinero, rd radio (auriculares, gafas).
- Botas: opción `boots:true` en pjT (`proyectos/80_canon_curvo/video/pjt.js`), botas altas negras; comp85 las pone a todos.
- Minas de la historia (hacer_scene85.py): 0 (-7,4, 3,4) la del bailarín (b1, y b8 la del sargento), 1 (-5,9, 2,7) (b2 y b8 el bailarín), 4 (1,5, 1,25) la que revienta el tanque.
- Bocetos v8 desierto (12 planos): `boc/hoja_bocetos_v8_desierto.jpg` y `boc/v8_desierto/`. ESPERANDO el «sí» del usuario. Pendiente: comparación de la báscula del baño (corte 1); el tanque sigue siendo el modelo del 83 pintado de arena.

### 13-12-2026 (noche) · 85 bocetos v9: altura, movimiento y ROPA con estilo
- El usuario: personajes demasiado bajitos → todos ≈1,74–1,94 m con piernas largas (eb ya no es `bajito`).
- «Analiza y copia cómo se mueven los personajes del vídeo del pincho» → reglas en `quejas_usuario.md` y plan por plano en `proyectos/85_mina_bailarin/movimiento85.md`. En los bocetos: cuerpos inclinados, cabezas ladeadas, miradas al que habla, el comandante riéndose agarrado a la escotilla, un soldado SUBIDO al tanque señalándole. Arreglado `comp85.html`: la pose pisaba `lean`/`head`.
- «La ropa tiene mucho estilo en ese vídeo, se nota que tiene realismo dentro del mundo» → `chars85_2d.js`: `_vol` (volumen con luz arriba-izquierda, borde y bajo oscuros, trama de tela, sombra bajo el cuello), `_pliegues`, costuras punteadas, `_equipo` (CAST.equip: hombreras, parche de unidad, correaje cruzado, tirantes de lona, cartucheras, cantimplora, funda de pistola, medalla); gorros con degradado y brillo (`_hg`); quitado el logotipo del 82 del casco del centinela. `comp85.html` pasa `window.__EQUIP`.
- Guion v2 con los nombres del reparto nuevo (`textos/guion_85_mina_bailarin.txt`).
- Entregado: `boc/hoja_bocetos_v9_ropa_mov.jpg` (+ `boc/v9/*.jpg`, `boc/reparto_ropa_v9.png`). **Esperando OK del usuario** → luego escena de la báscula (corte 1) y clip de prueba 8–10 s con subtítulos (preguntar PC o nube).

### 13-12-2026 (madrugada) · 85 VÍDEO MONTADO SIN VOZ NI SUBTÍTULOS (v1)
- Petición: «Más detalles en los escenarios, y tanques mucho mejor. Monta el vídeo sin subtítulos por ahora».
- Tanque nuevo en Blender (`blender/tanque85.py` → `tanque85.glb`; `preparar_85.sh` instala bpy si falta). Más detalle en `desierto85.js` (motos, banderines, manga de viento, piedras pintadas, letrina, cañón con red, camellos, blindado quemado, antiaéreo enemigo, mojones en el campo de minas…). Decorado aparte del BAÑO (corte 1) con báscula, pluma y coche de juguete rojo.
- Línea de tiempo: `three/video85.py` (16 frases, 69,1 s, BUM en 56,6 s, cortes = entrar y salir del baño). `fit()` encuadra solo a los personajes indicados para que nadie quede cortado. Render: `three/render85.js` (como render83, 30 fps, 4 navegadores; algún navegador se queda sin memoria y se relanza solo). Revisión rápida de bordes: `three/encuadre_v85.py`.
- Entregado: `video/85_bailarin_SIN_VOZ_VER.mp4` y `_SUBIR.mp4` (en GitHub); el completo (114 MB) no cabe en GitHub: se rehace con `node render85.js full 4` + `montar`.
- COMPROBADOR: único ERROR «sin sonido» (es la versión sin voz que pidió); los avisos de subtítulos son porque pidió SIN subtítulos.
- Puntos flojos que he visto (para preguntar): 7 s del baño sin personajes, 1–2 s vacíos a los 39–40 s, vuelos largos campamento → línea enemiga (en el 83 se quejó de los vuelos largos).
- Falta: que el usuario lo vea; luego voz (MP3 → DURS) y subtítulos blancos.

### 85 · v3 y v4 (13-12-2026)
- v3 (fluidez): suavizado de poses (media de 8 muestras), anticipación antes de cada salto, arena en los pasos, pala, tapa que rebota, coche de hojalata. Previa a 15 fps enviada (`video/85_bailarin_v3_PREVIA_15fps.mp4`).
- El usuario tras la v3: «cambia el coche de la báscula por un mini tanque; arregla la báscula que está bugueada; el tanque grande hazlo mejor, más animado, mira los vídeos; animaciones fluidas y ultrarrealistas».
- v4 hecho:
  - Báscula nueva en `desierto85.js`: base y tapa que se hunde, alfombrilla, esfera hundida con cristal abombado, la aguja parte del 0 y los números no se pisan. Nada la atraviesa.
  - La pluma se posa en la alfombrilla y sale volando con el golpe.
  - Mini tanque de hojalata de cuerda (cadenas que giran, llave que gira, «85» en la torreta) en lugar del coche.
  - Tanque grande animado (como la ref. @segmentzero):
    - el cañón es pieza aparte (`canon` en `blender/tanque85.py`) y la torreta gira (grupo `turpivot`, sección K de `hacer_scene85.py`);
    - faros encendidos; el tanque se mece con la risa, los golpes y los botes del comandante;
    - humo negro al acelerar, morro que se levanta, baches, arena de las cadenas;
    - en el BUM la torreta salta y el cañón cae (`tank_anim` en `video85.py`).
  - Revisión automática de tirones (segundas diferencias de air/lean/rot/up/foot): arreglados el giro fantasma -360→0 del comandante, su caída de 0,9 m y el paso teletransportado del sargento.
- v4 renderizada y entregada (13-12): `video/85_bailarin_v4_SIN_VOZ{,_VER,_SUBIR}.mp4` (el completo no está en git, 118 MB). Comprobador: solo el ERROR esperado «sin sonido» (versión sin voz). Pendiente: opinión del usuario; luego voz MP3 y subtítulos blancos. Ojo: a los 47 s el salacot del soldado del baño roza el borde de arriba (avisado).
- El usuario tras la v4 (13-12): «es un poco aburrida; al principio te centras demasiado en saltar encima de la bomba, es repetitivo; hay bugs de que el tanque traspasa a un soldado; no quiero un solo tanque: una toma con varios tanques que van explotando uno a uno mientras los otros están riéndose sentados tan tranquilos».
- v5 hecho:
  - Guion v5 de 17 frases (199 palabras, 68,9 s). Cambios:
    - textos más cortos en las frases 2, 4, 5, 6, 7, 9 y 12;
    - frase 13: «Necesita algo que pese de verdad… como un tanque»;
    - frase 17 nueva: «Desde entonces, cada tanque que lo intenta… ¡BUM! Y los nuestros ni se levantan de la silla.»
  - Principio con menos saltos:
    - gancho de 3 saltos (antes 5);
    - mientras el sargento grita, el bailarín pasa de él (puntillas, pirueta) y se sienta encima de la mina;
    - el gordito pinta la pancarta «EL BAILARÍN» con brocha (`window.__LET`, `fr.letrero`);
    - reverencia al enemigo en lugar de saltos.
  - Fallo del tanque arreglado: en las frases 10–11 los dos soldados enemigos estaban en el camino del tanque (eb en z=0,9); ahora están en z=3,0 y 3,3.
  - Frase 17:
    - 4 tanques (copias del tanque: sana y quemada, `s.xt`, sección L de `hacer_scene85.py`) avanzan y revientan uno a uno, con humo negro y llamas;
    - en primer plano, sk, gd y cn sentados en cajas de «MUNICIÓN» con mesita, tetera y sombrilla (`window.__SILLAS`, en el campo en x≈-1,3), de espaldas a los tanques y riéndose;
    - el sargento y el bailarín bailan al fondo.
- v5 renderizada y entregada (13-12): `video/85_bailarin_v5_SIN_VOZ{,_VER,_SUBIR}.mp4` (el completo fuera de git, 122 MB). Comprobador: solo «sin sonido». Arreglados además: salacot del baño (cámara más abierta al empezar la frase 12) y fotograma roto a 18,37 s (mezcla de vecinos). Pendiente: opinión del usuario; luego voz MP3 (guion v5 de 17 frases en video85.py) y subtítulos blancos.

## Sesión nueva (13-12-2026) · VÍDEO 86 (chat aparte; el 85 sigue en su propio chat)
- Reglas de este chat (el usuario): no tocar la carpeta del 85 ni los archivos compartidos (skill, engine_3d, quejas, CONTEXTO) sin avisar; antes de cada push `git pull --rebase origin claude/archivoraro-skill`; si hay conflicto en CONTEXTO.md o en las quejas, quedarse con las DOS versiones.
- Tanda 22 (`textos/ideas_2026-12-13_guerras_tanda22_video86.txt`): desmontaje del 80/82/84 en 9 piezas + 31 ideas en sucio con el motivo de descarte + 5 finales: el acomodador (quitar la barricada, el cañón largo del tanque se atasca en el callejón: escalera en el pasillo), el almirante (barca boca abajo hundida para cruzar el río bajo el agua: vaso en el fregadero), el cerrajero (puertas del refugio para cruzar el hielo fino tumbados: chincheta), el topo (casa a oscuras con un agujerito que proyecta al francotirador en la pared: persiana) y el mudanzas (vaciar el barco para que el torpedo pase por debajo: mochila en la piscina). Recomendada: el acomodador.
- Estado: esperando la elección del usuario. Siguiente: guion de 180–200 palabras.
- (86) El usuario: «Piensa 10 más, inventadas o reales, y haz un top de todas». Tanda 23 (`textos/ideas_2026-12-13_guerras_tanda23_video86.txt`): ciclista (viga en la cadena del tanque), lavacoches (agua en las cadenas que se congela), peluquero (tijeras al cable del tanque bomba Goliath), aguador (pozos vaciados: la torre de asedio se hunde en el barro), pirómano (contrafuego), saboteador (ruedas pinchadas en las dunas), aguafiestas (tren blindado sin agua), playero (arena caliente en las armaduras), electricista (desimantar el barco), tapicero (colchones contra el ariete). Top de las 15 en el mismo archivo: 1 acomodador, 2 lavacoches, 3 ciclista, 4 almirante, 5 peluquero. Esperando elección.
- (86, 13-12) DATO DEL USUARIO: el 82 «el titiritero» llegó a **1,6 M** de visitas y el 80 «fusil doblado» a **1,4 M**.
- (86) El usuario: «Piensa 5 muchísimo mejores que el acomodador». Tanda 24 (`textos/ideas_2026-12-13_guerras_tanda24_video86.txt`), con la misma forma que el 80/82: un soldado y un objeto contra un tirador que mata. Ideas: dormilón (fusil atado y el agujero de la plancha que se apaga como una mirilla), pastelero (carga hueca: le saca explosivo con una cuchara; embudo), hortelano (rincones del búnker; limpiaparabrisas), farolero (sombra chinesca del francotirador en la pared de la iglesia) y sabueso (seguir el cable del vigía; cable del cargador). Recomendada: el dormilón. Esperando elección.

### Vídeo 85 · v6 (13-12-2026, en render)
- Queja: «En el segundo 27 se tira al suelo un soldado y está muy raro, la barba arréglala, y haz otra comprobación para retener más».
- Hecho:
  - `tumbado()` ya no gira al personaje como una tabla: se cae DE CULO, patalea con las piernas abiertas y se agarra la barriga de risa. Afecta al sargento (frase 2), al cocinero (frase 4), a eb (frase 6, segundo 27) y a los enemigos del BUM. Lleva `legIK.fijo=1` para que el post-proceso de andar no cruce las piernas.
  - Barba del sij (`barbaPoblada`): ahora es una barba entera con mechones, en vez de una correa negra que se salía de la cabeza.
  - Retención:
    - el desenfoque de los vuelos se limita a .3 (antes los segundos 18, 32 y 36 eran pura papilla de arena);
    - la frase 15 tiene la cámara más cerca del sargento.
- ENTREGADA: video/85_bailarin_v6_SIN_VOZ{_VER,_SUBIR}.mp4 (completo 123 MB, gitignored). Desenfoque de vuelos con tope .3; fotogramas rotos 1404-1405 (46,8 s, cámara dentro de algo en el baño) sustituidos por mezcla 1403/1406. Comprobador: solo «sin sonido» (esperado). Quedan avisos de «plano relleno» de ~0,3 s en los barridos de 18, 32 y 62 s (la cámara mira al suelo a mitad de vuelo); propuesta al usuario: cambiarlos por barridos más cortos.
- (86) El usuario pasó una lista de 30 inventos bélicos reales contraintuitivos para elegir. Valoración en `textos/ideas_2026-12-13_guerras_lista30_video86.txt`: valen blindaje reactivo (el mejor), cañón sin retroceso, buceo sin burbujas, señuelo de tuberías contra torpedo acústico y tanque con falda de lona; el resto, modernos/invisibles, ya hechos u obvios. Esperando elección.
- (86) Corrección: el blindaje reactivo y el pastelero NO se entienden (el usuario: «no entiendo la del blindaje», «¿qué chorro?»). Regla nueva: una idea que necesita explicar cómo funciona un arma por dentro no vale. De la lista de 30 la mejor es el buceo sin burbujas. Sigue recomendado el dormilón (tanda 24).
- (86) Top 5 de todo lo propuesto en este chat (tandas 22-24 y lista de 30), mirando primero que se entienda: 1 dormilón, 2 farolero, 3 hortelano, 4 almirante, 5 lavacoches. Esperando elección.
- (86) ELEGIDA: el dormilón. El usuario: «no está mal, pero hay que hacerla muy interactiva y fluida, con muchas animaciones y efectos especiales para que no sea aburrida». Esquema: `proyectos/86_dormilon/boc/esquema_dormilon.png`. Guion v1 con lista de momentos: `textos/guion_86_dormilon.txt` (≈199 palabras, 2 cortes: puerta con mirilla). Esperando su «sí» al guion.

### Vídeo 85 · v7 (13-12-2026, ENTREGADA)
- Quejas del usuario sobre la v6 (muy enfadado): la barba con fallos, la risa del segundo 27 nada realista, los camiones de fondo parecen juguetes, la historia lenta visualmente, y en la última escena (la de la sombrilla) los de delante tapan los tanques.
- Hecho:
  - `barbaPoblada` v6b: recortada con clipPath al círculo de la cabeza (r 350) más una barbilla festoneada; patillas finas, hueco de la boca y bigote que siguen a la boca.
  - `carcajada()`: risa de pie, que sustituye a la caída para eb (frase 6, segundo 27) y gd (frase 4). El sargento (frase 2, cae del susto) y los enemigos del BUM siguen con `tumbado()`.
  - `blender/camion85.py` → `camion85.glb`, camión de 3 t detallado:
    - desierto85 `truck()` solo apunta el sitio en `window.__TRUCKS`;
    - scene85 (patch M de `hacer_scene85.py`) carga `glb85_camion.js` y lo coloca en ese sitio;
    - los nuestros con pintura sucia, el quemado sin lona;
    - `glb85_camion.js` se genera en el workspace con base64 desde el .glb.
  - Frase 17:
    - XT más cerca (revientan a x≈13–18) y dentro del encuadre;
    - SEAT abajo y abiertos;
    - cámara alta: (-11.6,4.7) mirando a (14,-1.5);
    - sombrilla en el borde (-1.1,2.35); mesa en (-1.0,-1.95);
    - el sargento y el bailarín ya no salen en esa toma.
  - Ritmo:
    - FL 1.25 → .9;
    - en los vuelos el arco tiene tope de 3 m y la mirada sube con la cámara.
### Vídeo 86 · el dormilón — estado (13-12-2026, tarde)
- Guion v1c (`textos/guion_86_dormilon.txt`): cambios pedidos por el usuario «caballete → poste», «estrella → lucecita», «cordel → cuerda». El usuario NO lo ha aprobado formalmente: dijo «Por ahora haz los bocetos».
- BOCETOS v1 hechos (`proyectos/86_dormilon/boc/hoja86_v1.jpg` y `boc/bocetos86_v1/`). Sistema nuevo, todo dentro de `86_dormilon/` (no toca el 85):
  - `blender/trinchera86.py` → trinchera de OTOÑO nueva (tiza blanca, mimbre trenzado entre estacas, chapas onduladas, hojas caídas, abedules amarillos, refugio con estufa, teléfono, tinaja de ron), POSTE con el fusil atado y la cuerda del gatillo cruzando la trinchera hasta la caja donde duerme; COLINA enemiga con la PLANCHA de acero y su agujerito contra el cielo (objeto `ojo_plancha` para apagarla); RECIBIDOR con puerta y MIRILLA en x=-220 (`ojo_mirilla` para ponerla negra). El .glb no se sube (se regenera, ~2 min).
  - `three/scene86.js` (derivado de scene82: ambientes otono/mediodia, SHOT con profundidad y sol, `show`/`hide`, HGT por rayo), `chars86_2d.js` (reparto NUEVO: dm dormilón con gorro de lana y capote, dmT con el gorro tapándole los ojos, dmP en pijama; sg sargento gorra de plato y bigote de morsa; pc pecoso; fg flaco gafas; gr grandullón; fondo tl/vd/ps; en francotirador enemigo con bigote de puntas), `comp86.html` (DRAW2 del 85 + FX86: mira, prismáticos, chispa, brillo, estrella, fogonazo, bala dorada, vapor, gota, latido, cuerda), `boc86.js`, `planos86.py`, `encuadre86.py`, `hoja.py`. Montar: `bash proyectos/86_dormilon/preparar_86.sh /tmp/ws86`.
  - Pendiente de mejorar: el dormilón «sentado» en la caja se lee regular; dentro de la trinchera estrecha los personajes salen muy grandes; el sargento tapa al dormilón en b16.
- v7 ENTREGADA: video/85_bailarin_v7_SIN_VOZ{_VER,_SUBIR}.mp4 (completo 122 MB, gitignored).
  - Comprobador: solo «sin sonido» (esperado) y ya ningún «plano relleno».
  - Fotogramas 1404–1405 (cámara dentro de algo en el baño) mezclados de nuevo.
- GUION v9 (fórmula del 80/82) en `85_mina_bailarin/guion85_ELEVENLABS.txt`, 213 palabras:
  - el usuario pidió «salta» en vez de «baila» y «hazlo como lo hago yo normalmente, con buen gancho y retención»;
  - frase misteriosa «Yo no peso lo suficiente», que se paga con la báscula;
  - [angry] en el sargento y [deadpan] en el remate.
  - TXT de video85.py actualizado; los tiempos definitivos saldrán del MP3 (DURS).
- Siguiente: el MP3 del usuario → DURS + subtítulos blancos + sonido → render final.

### Vídeo 86 · el dormilón — bocetos v2 (13-12-2026, noche)
- Pedido: «Revisa todo y mejora todo: más fluido, más detalles, mejores animaciones y movimientos». Entregada `86_dormilon/boc/hoja86_v2.jpg` (36 planos en `boc/bocetos86_v2/`).
- Cambio de fondo: la trinchera de 2 m solo dejaba cámaras a lo largo y la gente se tapaba. Ahora hay una **BAHÍA ancha** detrás del poste (x -3.4..5.4, pared de atrás z 2.4) con la caja del dormilón en (0.8, 2.12). Los personajes se reparten en profundidad z y la cámara (yaw -100, elev 14, `m=2.1`) los ve lado a lado.
- Nuevo `three/chk86.py`: avisa antes del render si las cabezas se tapan, si alguien queda cortado o sale demasiado cerca. La estufa se movió a x 7 (tapaba la vista). Los momentos clave van en tiras de 2–3 fotos (anticipación → acción → reacción). El 06 se partió en 06a (almohada y manta) y 06b (risa de pie).
- Pendiente o mejorable: 16b y 02c quedan algo lejos; en 03 casi no se ve el dedo levantado; 01c tiene una estaca en primer plano a la derecha; 09 (agujero de cerca) se lee raro. El guion v1c sigue sin aprobar. Siguiente paso: clip de prueba.
- Rehacer: `bash preparar_86.sh <carpeta>` y después `WS=<carpeta> node boc86.js planos86.json bocN`.

### Vídeo 86 · bocetos v3: más detalle en el escenario (13-12-2026, noche)
- Pedido: «Pon más detalles al escenario». Entregada `86_dormilon/boc/hoja86_v3.jpg` (36 planos en `boc/bocetos86_v3/`). Los planos y encuadres no cambian respecto a la v2.
- Añadido en `trinchera86.py`:
  - bloque `detalles3`: balda con latas, vela, botella y taza; fiambreras colgadas; espejito de afeitar; papeles clavados y una foto; bolsas de máscara de gas; mesa de caja con naipes y taburete; pico y pala; barril de agua; cajas de munición; cable del teléfono con comba; 2 escalas de asalto; casquillos junto al poste; camilla, brasero y sacos al este; bobina de alambre, piquetes y rueda de carro arriba;
  - bloque `campo_detalle`: granero en ruinas, carro con sacos, postes del telégrafo, tiendas de campaña, cajas apiladas;
  - 7 árboles de otoño más en el campo de detrás, que es lo que se ve en la mitad de arriba de los planos de la bahía.
- (85, 13-12) El usuario: «vas a tener que crear tú la voz como hacíamos antes» → voz local OmniVoice (método por defecto de `antiguo/skill/references/voz_local.md`: referencia «alegre» de SU voz, bloques largos, speed 1.05, num_step 64, temp .3, 2 tomas por bloque, sin atempo).
  - La red no dejaba Hugging Face → el usuario aprobó un ENTORNO NUEVO «claudejob» (personal) con huggingface.co y sus CDN (us.aws.cdn.hf.co, cdn-lfs*.hf.co, *.xethub.hf.co). Usar ese entorno en las sesiones siguientes.
  - Instalación: venv en scratchpad `ovenv` (`pip install omnivoice faster-whisper`). Script: `85_mina_bailarin/gen85.py` (bloques en `bloques.json`, 5 bloques del guion v9; quitar las etiquetas [angry]/[deadpan], que no entiende).
- (85) VOZ HECHA (local, OmniVoice «alegre»): `85_mina_bailarin/audio/voz85.{wav,mp3}`, 62,7 s.
  - 5 bloques, toma 1 de cada uno (todas pasan Whisper); el usuario pidió que tarde menos, así que se cortó la última toma.
  - Palabras: `audio/words85.json` ([t0,t1,palabra,línea]). Tiempos del vídeo: `audio/durs.txt`.
  - Variables para el render: `DURS=$(cat audio/durs.txt) BOOM1=48.11 BOOM2=59.74`.
  - video85: `tau6()` comprime la frase 7 a su duración real; el destello de los prismáticos se mantiene antes de T0[6]-.75.
  - Sonido: `three/audio85.py` → `audio/audio85.wav`.
  - Subtítulos: `three/subs85.py` (pinta encima de los fotogramas).
  - Render final en curso (out8, 1910 fotogramas, 4 procesos).

### 85 · 13-12-2026 — v8 CON VOZ entregada
- Queja: «no se diferencia los tonos enfadado ni de pregunta» → se regeneraron solo las frases de diálogo (A sargento enfadado: ref «serio» +1,5 semitonos y +2 dB; B «¿vals o pasodoble?»: ref «plan»; C «¿esas son sus minas?»: toma con final que sube), encajadas en los mismos huecos de voz85.wav (no hubo que re-renderizar). Script: tonos85.py.
- Entregado: render/85_bailarin_FINAL_VER.mp4, _FINAL_SUBIR.mp4 (34 MB); el completo (116 MB) solo en local/gitignore. Comprobador: 0 errores (aviso de «subtítulo de color» al final = falso positivo, no hay subtítulo).
- Pendiente: lo que diga el usuario; luego portada, títulos y descripción.
- 13-12-2026: el usuario pidió QUITAR LA VOZ («lo subo mañana con voz de ElevenLabs»). Entregado render/85_bailarin_SIN_VOZ_VER/_SUBIR (música + efectos, SIN subtítulos; los subtítulos dependen del ritmo de la voz nueva). audio85.py tiene SINVOZ=1. PASO SIGUIENTE: cuando pase el MP3 de ElevenLabs → alinear con Whisper, nuevos DURS/BOOM1/BOOM2, re-render, subs85.py, audio85.py con la voz nueva.

### Vídeo 86 · bocetos v4 (13-12-2026, noche): accesorios, disparo, plancha y fondos
- Pedidos del usuario, en orden:
  - «el campo de guerra está muy vacío»;
  - «mejora brutalmente 07, 08, 09, 12 y 15; la plancha metálica es rarísima»;
  - «mejora los accesorios (gorros, cascos, bigotes, barbas), la animación del disparo, la zona de la plancha y los fondos, que están muy sosos»;
  - «los prismáticos y la plancha siguen raros; usa el comprobador».
- Entregada `86_dormilon/boc/hoja86_v4.jpg`, con 38 planos en `boc/bocetos86_v4/`.
- Campo de batalla (v3 del escenario): 21 cráteres más; dos cinturones de alambrada con caballos de frisa; cañón destrozado; carro volcado; árboles rotos; puesto del francotirador enemigo con cajas, cafetera, periscopio y fusil apoyado.
- Plancha rehecha:
  - chapa con agujero ovalado de verdad, remaches por todo el borde y aro de hierro remachado alrededor del agujero;
  - pocas manchas de camuflaje suaves (las de picos parecían rarísimas) e impactos de plomo con chorretones de óxido;
  - embutida entre sacos, con sacos pegados al canto para que no se vea cielo por las rendijas;
  - red de camuflaje echada sobre los sacos a los lados.
  - Lo que NO funcionó: un toldo de red por encima tapaba al enemigo y se veía negro por debajo, y los flecos dejaban sombras raras en la chapa.
- Nido de la plancha: ramas clavadas en los sacos, matas, piedras, tablas detrás (por debajo de la línea del agujero, que sigue mostrando cielo), tarima, caja de munición y manta.
- Prismáticos (07b): antes la zona donde se solapan las dos lentes salía NEGRA. Ahora la máscara se pinta aparte (lienzo propio con destination-out), el borde va solo por fuera y la plancha queda centrada (fov 3).
- Fondos (bloque `fondo_lejos`): 3 globos cautivos, 3 biplanos, 2 molinos, 2 iglesias (la enemiga en ruinas), pueblo enemigo, filas de chopos, almiares, setos, línea de postes, camión y más columnas de humo.
- Accesorios en `chars86_2d.js`:
  - bigoteMorsa y bigoteKaiser nuevos, barba de días (sombra y puntos) y venda en la cabeza;
  - gorra alemana con cinta y vivo rojo;
  - casco brodie con barboquejo y sin logo;
  - el gorro de lana deja ver la boca de dmT.
- Disparo partido en tres planos:
  - 14b_tira: tira de la cuerda, que va tensa, y el fusil tiembla;
  - 14c_disparo: cámara detrás del fusil mirando a la tierra de nadie, con fogonazo, estrella, onda, chispas, humo y luz del fogonazo;
  - 14d_humo: el humo en la bahía.
  - FX nuevos en `comp86.html`: `disparo`, `humoD`, `onda`. `scene86.js` admite `flash` (luz) y `offs` (retroceso del fusil).
- Comprobador sobre un vídeo de los bocetos (1,5 s por plano):
  - sin fallos de imagen;
  - solo lo esperable en bocetos sueltos: sin sonido, imagen quieta, un corte por plano, subtítulos.
  - `chk86.py`: los «se tapan» son personajes de fondo detrás (aceptado desde la v2); en 11 dmP roza el borde izquierdo (igual que en las versiones que ya vio).
- Pendiente:
  - que el usuario vea la v4;
  - aprobar el guion v1c;
  - clip de prueba.

### Vídeo 86 · bocetos v5 (13-12-2026, noche): alambrada realista
- El usuario pidió: «la alambrada mejórala, y mejora lo que puedas; todo lo que digo que corrijas añádelo a GitHub para no cometer los mismos errores en los siguientes vídeos».
- Entregada `86_dormilon/boc/hoja86_v5.jpg`, con los 38 planos en `boc/bocetos86_v5/`.
- La alambrada ya no son aros negros:
  - concertina en espiral continua con púas;
  - piquetes de hierro con rabo en espiral;
  - 3 hilos de espino con comba y púas, más una diagonal y los vientos;
  - caballos de frisa con espiral;
  - color gris acero (material `barb`).
  - Funciones `pua`, `espino`, `concertina` y `piquete` en `trinchera86.py`.
- Todas las correcciones del 86 están apuntadas como reglas generales en la skill: `references/quejas_usuario.md`, sección «vídeo 86».
- Comprobador sobre los bocetos: solo lo esperable (no hay sonido, imagen quieta).
- Pendiente:
  - que el usuario vea la v5;
  - aprobar el guion v1c;
  - clip de prueba.

### Vídeo 86 · bocetos v6 (13-12-2026, noche): suelo, accesorios y logo del canal
- El usuario: «esos detalles del fondo son feísimos; la barba está mal, el gorro y algunos accesorios están mal puestos; que no se te olvide poner la bandera o algo con el logo del canal».
- Entregada `86_dormilon/boc/hoja86_v6.jpg`, con los 38 planos en `boc/bocetos86_v6/`.
- Suelo:
  - colores del terreno con ruido en varias escalas y bordes difuminados (`nz2` en `scene86.js`), hierba seca y barro seco de tonos parecidos, barro oscuro solo en los cráteres;
  - hojas = hojitas planas con silueta de hoja (antes cajitas tipo Lego);
  - cascos tirados con cúpula y ala (antes aros negros).
- Accesorios:
  - barba recortada también a la cabeza;
  - el gorro de dmT estira la copa (ya no asoma la cabeza por encima);
  - el pecoso lleva el barboquejo bajo la barbilla y el LOGO del canal en el casco;
  - bigote káiser más bajo.
- Bandera del canal: FLAG_POS = [9.5, 1.05, 1.75], al fondo de la trinchera; sale en casi todos los planos de la bahía.
- Reglas nuevas en `quejas_usuario.md` (86 v6). En la fusión se conservó también lo que había añadido el chat del 85.
- Comprobador: solo lo esperable en bocetos (sin sonido).
- Pendiente:
  - que el usuario vea la v6;
  - aprobar el guion v1c;
  - clip de prueba.
- (13-12-2026, el usuario, REGLA PARA SIEMPRE) «Quiero que seas estricto y sincero siempre, sin darme siempre la razón; sé realista y justo». Cuando proponga un cambio: decir si tiene razón, si la tiene a medias o si no, con el porqué, y proponer la alternativa mejor.
- (86) Pregunta del usuario sobre el guion v1c: «¿habría que presentar al francotirador antes?». Respuesta: razón a medias. La amenaza ya está en el gancho y en la patada del sargento, pero es vaga («un enemigo»). El fallo de verdad es que hay DOS «francotiradores» (el nuestro en el gancho y el enemigo en la frase 7), y eso confunde. Propuesta: gancho «Este soldado ata su fusil a un poste… y se echa a dormir, con un francotirador enemigo cazándolos.» y frase 7 «…ese francotirador está tranquilo detrás de una plancha de acero». No adelantar el bloque entero del enemigo: rompe la fórmula (gancho = el absurdo del protagonista) y costaría un corte. Esperando su respuesta.

### Vídeo 86 · guion v1d y bocetos v7 (13-12-2026, noche)
- Guion v1d en `textos/guion_86_dormilon.txt` (196 palabras, ≈66 s, «Verás:» al 66 %). El usuario aceptó los cambios y pidió quitar «en la bota»:
  - solo un francotirador (el nuestro es «soldado»), presentado en el gancho;
  - «Mira y dispara por un agujerito»;
  - «si no está, se ve una lucecita»;
  - «Los demás ya le llaman».
  - Falta su «sí» final al guion completo.
- Bocetos v7: `boc/hoja86_v7.jpg`, con 39 planos en `boc/bocetos86_v7/`.
  - Plano NUEVO 01ab_francotirador: la cámara sigue la línea del fusil hasta la colina y el cañón del enemigo asoma por el agujerito y dispara.
  - 08b: el cañón por el agujero mientras nuestras balas rebotan.
  - Objeto `ojo_canon` en el GLB, que solo se ve con show.
  - Se probó un 08d con el enemigo apuntando, pero con los personajes 2D de frente no se entendía y se quitó. Lección en las quejas.
- Comprobador: solo lo esperable en bocetos.
- Siguiente paso: que el usuario vea la v7 y apruebe el guion; luego el clip de prueba.
- (13-12-2026, el usuario, REGLA PARA TODOS LOS CHATS) «Apunta que me avise cada vez que la sesión se alargue mucho, en cualquier tipo de chat». Está en CLAUDE.md: aviso al final de la respuesta cada vez que la sesión sea larga (≈400k tokens, tras un autocompact o más de 10–15 vueltas de cambios), con el estado guardado y el mensaje para la sesión nueva.

### Vídeo 86 · guion v1e APROBADO (13-12-2026, noche)
- El usuario mantiene «cazándolos» y «Nos están cazando», aunque se repite (le propuse «matando» y dijo «da igual»), y acepta cambiar «si no está» por «si el enemigo no mira». Son 198 palabras. Está en `textos/guion_86_dormilon.txt`, en el bloque v1d con el cambio ya hecho.
- Siguiente: clip de prueba del gancho (frases 1-2, ≈9 s, sin cortes, sin voz, con subtítulos provisionales, render en la nube).

### Vídeo 86 · CLIP DE PRUEBA del gancho ENTREGADO (13-12-2026, noche)
- `86_dormilon/clip/86_clip_gancho_{VER,SUBIR}.mp4`: 11,9 s, frases 1-2 del guion v1e, SIN cortes, sin voz, con subtítulos y tiempos provisionales, música y efectos. El completo (20 MB) se queda en local, no se sube.
- Scripts en `86_dormilon/three/`:
  - `clip86.py`: la cámara viaja y la mirada se interpola como DIRECCIÓN, porque con la colina a 60 m el spline se desbocaba; los tramos marcados 'fijo' van sin tirones;
  - `render86.js`: render85 con scene86/comp86 y los FX;
  - `audio86c.py`.
  - Para montarlo: `preparar_86.sh` → `python3 clip86.py frames 30 > WS/frames86c.json` → `WS=... node render86.js full 4` → `subs85.py words86c.json frames frames_s` → ffmpeg con `audio86c.py`.
- Lo que pasa en el clip:
  - aprieta el nudo a tirones, con polvo y el fusil que tiembla;
  - bosteza, va a su caja y se baja el gorro;
  - la cámara se pone detrás del fusil atado al poste y, con un golpe de zoom, sigue su línea hasta la plancha, donde el cañón asoma y dispara;
  - barrido de vuelta: ¡ping! en el saco junto a su cabeza y el telefonista se agacha;
  - el sargento llega echando vapor, le da la patada y le grita.
- Comprobador: 0 errores (solo el aviso de «dura 12 s», normal en un clip). En la revisión arreglé que el disparo quedaba fuera de cuadro y que el sargento tapaba la cabeza del dormilón.
- Puntos flojos que le dije al usuario:
  - sentado no se lee bien, parece de pie;
  - el cañón enemigo apenas se distingue en el agujerito;
  - mientras grita, la gorra del sargento todavía roza el gorro del dormilón.
- Siguiente: lo que diga el usuario del clip → vídeo entero sin voz.
- (86, clip v2) El usuario: «No me gusta nada la animación de atar, no se aprecia nada». Tenía razón. El dormilón tapaba el poste, las vueltas de cuerda eran un objeto fijo que ya estaba puesto desde el principio y el «tirón» era un leve movimiento de brazos. Rehecho así:
  - la cámara está detrás, mirando a la colina, y el dormilón queda en el escalón AL LADO del poste, en plano medio;
  - las vueltas se dibujan en 2D y aparecen una a una (5 vueltas, una cada 0,22 s), y el cabo da la vuelta al poste hasta su mano;
  - anticipación y ¡TIRÓN!: el nudo se aprieta y salta polvo;
  - después se sacude las manos, bosteza y la cámara sube y gira hacia la bahía.
- Cosas nuevas:
  - `HANDXY` en comp86: un punto `{hand:'dm', near:[x,y,z]}` dentro de un FX `cuerda` se engancha a la mano dibujada de verdad. Calibrar la mano a ojo falla en cuanto cambia la cámara.
  - Se oculta la cuerda del gatillo en todo el gancho: la ata en la frase 5 y antes se veía por error.
- Clip v2 ENTREGADO en `clip/`. Comprobador: 0 errores.
- PROPUESTA DE REGLA para `quejas_usuario.md` (sin añadir aún: es un archivo compartido y hay que pedir permiso): «Una acción con las manos tiene que verse entera: la cámara donde el personaje 2D no tape el objeto, personaje al lado y en plano medio; lo que cambia, que cambie en pantalla; anticipación → acción grande → reacción; no enseñar cosas que en la historia aún no existen».
- (86, VÍDEO COMPLETO en marcha, 13-12-2026) Quejas del usuario sobre el clip v2:
  - no es fluido;
  - el cordón está mal;
  - la cámara se mueve rara o demasiado rápido;
  - las plantas (las de la plancha) tienen un contorno muy grueso.
  - Pidió: «Hazlo todo muy fluido y no robótico… crea el vídeo completo y usa el comprobador estrictamente antes de renderizar. No me preguntes nada».
- Hecho para corregirlo:
  - **Cámara medida**: `scratchpad/camspeed.py` saca la velocidad por medio segundo. Antes daba picos de 97 m/s y 355°/s; ahora el máximo ronda 60-75°/s en movimientos largos y solo hay UN movimiento por cambio de escena.
  - **La mira es un ZOOM sin moverse**: primero gira hacia la colina y luego acerca (1,5-1,8 s), desde un sitio detrás del fusil (`SCP`). Antes volaba por encima del parapeto.
  - Si dos claves tienen el mismo sitio y la misma mirada, la cámara se queda quieta: el Catmull-Rom se pasaba y la mira se desviaba.
  - Filtro gaussiano de σ = 0,24 s.
  - **Prismáticos**: zoom y luego «zoom inverso» hacia la plancha, que se acerca manteniendo el encuadre. Después, órbita alta (r 7, h 2,2) para que no se meta entre las matas.
  - **Nudo**: plano medio con fov 47 (él a la izquierda, el poste y el fusil enteros) y vueltas cruzadas en X, más gruesas, que abrazan el fusil y el poste.
  - **Contorno fino** (inkThin) para `nido_veg`, `nido_red`, `copas`, `campo_detalle`, `cresta_detalle`, `detalles`, `tierra_nadie` y `tocones`. El grosor del contorno también se escala con el fov.
  - Los paseos con prisa ahora son a paso normal (vuelta a la caja 1,5 s, al fusil 1,45 s). El sargento se aparta antes para no tapar la cámara y vigila un poco a la derecha del fusil.
  - En la frase 1 la bala enemiga pega en los sacos, vista desde la bahía: ya no va a la mira, porque eran dos viajes de más.
- Scripts del vídeo completo:
  - `three/video86.py` (modos `frames`, `key`, `words`, `plan`); `three/audio86.py` (sonido completo).
  - Fotogramas clave en paralelo: `scratchpad/kv4.sh 2 kv`.
- Duración ≈ 75,5 s, con tiempos de voz PROVISIONALES: cuando llegue el MP3 de ElevenLabs hay que volver a cuadrar `WORDS`.
- Estado: fotogramas clave revisados (3 vueltas) → previsualización a 6 fps + comprobador → render a 30 fps → entrega.
- 13-12-2026 (noche): barba del sij rehecha (v10): una sola pieza con la cabeza, toda dentro del círculo. La causa de que se saliera era `bigEyes` (la cara va escalada 1.16 y la cabeza no). Render completo en marcha en scratchpad/3d/out10 → luego montar otra vez 85_bailarin_SIN_VOZ (_VER/_SUBIR/completo) con audio/audio85_SIN_VOZ.wav. Sigue pendiente la voz de ElevenLabs del usuario.

- 14-12-2026 · Vídeo 85: render out10 con barba v10 terminado y montado → render/85_bailarin_SIN_VOZ (completo, _VER, _SUBIR). Comprobador 0 errores. ENTREGADO al usuario. Falta: mañana el MP3 de ElevenLabs → alinear, nuevos DURS/BOOM, re-render con voz y subtítulos.
- (86, 14-12-2026) **VÍDEO COMPLETO ENTREGADO** en `86_dormilon/video/` (`86_dormilon_VER.mp4`, `86_dormilon_SUBIR.mp4`; el completo de 95 MB no se sube a git, está en .gitignore, y se regenera con el render).
  - Comprobador: 0 errores. Los 5 avisos son falsos positivos: el «subtítulo de color» es el cielo rosa o el brillo; los 4,7 s sin subtítulo son el final, sin voz; el «relleno» es la máscara de la mira.
  - Últimos arreglos tras revisar fotograma a fotograma:
    - en «cuerda al gatillo» se ve al dormilón (antes, la colina);
    - las gafas (fg) entran por el fondo y no tapan al dormilón;
    - en «dedo» sube la mano delante, se enrolla la cuerda y la cámara le encuadra entero; la cuerda 2D se engancha a la mano que sube (`near` alto);
    - la mira sale antes (`T_SCOPE_OUT=fin(3)-.4`);
    - el prisma tiene un fundido más corto (`pa=ss(11,4,fov)`);
    - el gesto del dedo de la frase 3 es `DEDO=P2([-60,470],[250,-340],fr=1)`.
  - Fallo de render visto: al parar y reanudar `render86.js`, a veces sale un fotograma con el estado anterior («fotograma suelto roto» en el comprobador). Se arregla borrándolo y renderizando otra vez.
  - Puntos flojos conocidos:
    - la voz es PROVISIONAL: con el MP3 de ElevenLabs hay que volver a cuadrar `WORDS` y rehacer el render;
    - sentado en la caja, el dormilón parece casi de pie;
    - en la órbita de la plancha hay un poste de cartel en primer plano.
  - Siguiente paso: la opinión del usuario sobre el vídeo y el MP3 de la voz.
- (86, 14-12-2026, v2 tras las quejas del usuario) El usuario pidió: «que se presente en escena al principio al francotirador», «cuando apunta con la mirilla se buguea y se empieza a mover y parpadear» y «el soldado está detrás de la plancha pero no le cubre nada, es raro. Haz esa escena bien».
  - **Parpadeo de la mira (frase 4)**: NO era la cámara. Eran fotogramas viejos de un render anterior que `render86.js` daba por buenos porque ya existían (i%4 = 2 y 3, con el zoom antiguo). Arreglo: cada fotograma guarda la huella md5 de su estado (`f_xxxxxx.h`) y solo se salta si existe y coincide. Lección: NUNCA reutilizar fotogramas sin comprobar que son del estado actual.
  - **Francotirador presentado en la frase 1** («con un francotirador enemigo cazándolos»): giro a la colina → teleobjetivo a la plancha (de frente no se le ve) → zoom inverso → rodeo por encima del muro de sacos → de lado, él DETRÁS de la chapa apuntando por el agujero (fusil 3D `ojo_canon` por su mejilla) → ¡pum! → la cámara sigue la bala colina abajo → ¡ping! en el saco junto al gorro del dormilón. Frase 1 alargada: todo lo demás va `D1` ≈ 2,48 s más tarde.
  - **Plancha que le cubre de verdad**: 1,4 × 2,0 m, agujero a la altura de su ojo sentado, sacos laterales más altos, pletinas remachadas detrás (de espaldas se lee acero). Quitados los puntales (le cruzaban el cuerpo).
  - **Frases 7-8 rehechas**: recostado con su café DETRÁS de la chapa, retuerce el bigote, saluda; vuelve a apuntar; de lado se ve el fusil por el agujerito; de frente solo el cañón en el agujero; respingos con los rebotes; «su error» con el agujero ya sin cañón.
  - Mejoras sin pedir: red `nido_red` sin contorno negro (salía como una lona negra), banderín enemigo movido (era el «poste negro» en primer plano de la órbita), periscopio y fusil apoyado apartados del tirador, las órbitas cruzan la zona de 60–85° (muro de sacos) por encima y deprisa, el fogonazo de la frase 8 se ve de lado.
  - Herramientas nuevas: `three/prev86.py` (fotogramas sueltos para probar sin renderizar todo) y `three/montar86.sh WS` (subtítulos + audio + los tres archivos).
  - Duración: ≈ 78 s (antes 75,5), fuera de la regla 61–70 s; sigue con la voz PROVISIONAL. Con el MP3 de ElevenLabs hay que volver a cuadrar `WORDS` (y probablemente recortar).
  - Punto flojo conocido: de 41,5 a 46,5 s (frase 8, de frente) no se ve ningún personaje (está tapado por la chapa, que es lo lógico); al final del empuje se le intuye por el agujero.

- 14-12-2026 · Vídeo 85, el usuario: «la barba sigue mal, el general al principio se mueve raro, los gorros/cascos están todos mal puestos». Hecho: gorros v2 (abrazan la cabeza, ver quejas_usuario), barba v11 con patillas hasta el turbante, sargento más suave al principio. Render completo out11 en marcha → montar SIN_VOZ otra vez.
- (86, 14-12-2026, v9) El usuario: «Para el render y mejora mucho la escena de la mirilla y toda esa escena». Diagnóstico sincero de la versión anterior:
  - 3 veces la cámara giraba a una colina vacía (2–3 s sin personajes) para meterse en la mira;
  - dentro de la mira había 6 s de la misma imagen;
  - «milímetro a milímetro» no se movía nada;
  - la lucecita era un puntito.
- Rehecho (v9):
  - **La mira es un CÍRCULO grande arriba** (`ins86.py`), compuesto encima de cada fotograma a partir de una 2.ª pasada de render desde el fusil (`video86.py scope`, que lleva `idx`; render86.js nombra por idx). Abajo siempre está el personaje. Hay retícula con puntos de milésima, tubo con brillo, viñeta y sombra.
  - Frase 3: la vista salta a saltitos (`OFF3`, uno por cada palabra de `SALTOS`) hasta el agujero, con clic y temblor en el fusil; la cara del dormilón va chulo → concentrado → chulo → contento.
  - Frases 11-12: el círculo se abre y hace zoom de la colina al agujerito. La lucecita se enciende con «lucecita», crece con cada «brilla» (sin bucles) y se apaga. El sargento cambia de cara cada 1–2 s, la cámara se acerca a su cara y, al apagarse, da un respingo.
  - Frase 13: la cámara retrocede y sube (`CAM_DOS`): el dormilón roncando delante y el sargento al fondo tirando de la cuerda; el círculo se hace pequeño arriba a la izquierda (la mira, negra).
  - Disparo: el círculo crece a pantalla completa (bala, impacto, gorro volando) y se cierra sobre la bahía. Ya no hay colinas vacías.
  - Sombra fantasma: con el sol bajo, la sombra 2D del sargento se alargaba hasta el cielo (silueta gris gigante). Arreglo: `noCast` del sargento entre C2 y T_CB14. **Lección: con el sol bajo y la cámara junto a un personaje, mirar si su sombra sale al cielo.**
  - Montaje: `bash montar86.sh $WS` (ins86 → subs85 → audio → 3 archivos). Render: `video86.py frames 30` → frames/ y `video86.py scope` → scope/.
- (86, 14-12-2026) **v9 ENTREGADO** en `86_dormilon/video/` (_VER 9 MB, _SUBIR 35 MB; el completo de 118 MB no está en git). 78,0 s. Comprobador: 0 errores y 7 avisos revisados:
  - el oscuro o «relleno» es la mira a pantalla completa;
  - lo borroso de 46–48 s es el zoom al agujero (ya aprobado);
  - los huecos sin subtítulo son pausas sin voz;
  - el «subtítulo de color» es un falso positivo.
  - El silencio de la bala final se arregló con un silbido y con el latido hasta el impacto.
  - Puntos flojos: «vuelve a brillar» sale ~0,6 s antes de que brille (voz provisional); en el primer plano del sargento el subtítulo le tapa el bigote.
  - Siguiente: la opinión del usuario y el MP3 de ElevenLabs.

- 14-12-2026 · Vídeo 85: ENTREGADO SIN_VOZ v11 (render out11, gorros v2 + barba v11 + sargento suave). Comprobador 0 errores, 6 avisos esperados (sin subtítulos por no haber voz). Pendiente: MP3 de ElevenLabs del usuario → alinear, DURS/BOOM nuevos, render con voz y subtítulos blancos, comprobador, 3 archivos.
### 86 «El dormilón» — v10 ENTREGADO (14-12-2026)
Quejas del usuario sobre la v9 y cómo se han arreglado:
- **El cordón atravesaba la gorra del sargento:** la cuerda 2D del poste ya no se pinta si él está delante (`tapado()`). Con la cámara alta, la cuerda 3D del gatillo le tapaba el cuerpo: arreglado con `zBias` 1.0 del sargento entre C2 y T_IN15.
- **La bala era mala:** ahora es una bala de latón vista desde detrás, que se aleja en perspectiva, con anillos de aire, estela y giro (FX `balaT`).
- **El final se quedaba quieto unos 9 s:** ahora hay celebración, el sargento hace «chsss», le pone la almohada, el dormilón la abraza, salen las Zzz y acaba con un dedo a cámara. Ese tramo no tiene voz, son 4 s sin subtítulo y es a propósito.
- **El personaje de la mirilla estaba quieto unos 5 s:** ahora entra con la taza, señala, se agacha a mirar, explica, vuelve a mirar, se asusta y se aparta.
- **Al recibidor le faltaban detalles y techo:** se ha añadido en Blender el techo con vigas, una lámpara corta, zócalo, reloj, consola con flores, cuadros, espejo, estantería, radiador, zapatos, paraguas y un gato dormido.
- **La mirilla estaba a la altura del pecho:** subida a y = 1.86.

Datos de esta versión:
- Duración: 76,65 s, por encima de la regla de 61–70 s. Si el usuario quiere recortar, hay que acortar la voz y los tiempos.
- Comprobador sobre el vídeo completo: 0 errores y 7 avisos, aceptados. Son los mismos que en la v9 más el final sin voz.
- Archivos en `86_dormilon/video/`: `_VER` y `_SUBIR` están en git; el completo, de 122 MB, no.

### 86 «El dormilón» — v11 ENTREGADO (14-12-2026)
- **Queja del usuario sobre la v10:** «La última escena que no ha voz ni nada no la entiendo».
- **Arreglo:** frase final nueva en el guion, la 14: «¿Y el dormilón? Ni se enteró.»
  - «¿Y el dormilón?» sale con el «chsss» del sargento.
  - «Ni se enteró» sale con la almohada abrazada y las Zzz.
  - He quitado el dedo final, que no se leía.
- **Regla aprendida:** el final necesita voz; una escena muda no se entiende.
- **Al grabar en ElevenLabs:** el MP3 tiene que incluir la frase nueva.
- **Duración:** 75,87 s.
- **Comprobador:** 0 errores y 7 avisos, los mismos que en la v10.

- 14-12-2026 · Vídeo 85: el usuario aún no ha pasado el MP3 de ElevenLabs (no llegó adjunto). Le di otra vez el guion v9 para pegar en ElevenLabs. Pidió «pon los subtítulos del vídeo» → subtítulos BLANCOS (subs85.py, words85.json = tiempos de la voz local con los que se montó la v11) pintados sobre la v11 SIN_VOZ sin tocar la imagen (decodificado de render/85_bailarin_SIN_VOZ_SUBIR.mp4, porque los fotogramas de out11 se perdieron). Entregado render/85_bailarin_SIN_VOZ_SUBS{_VER,_SUBIR}.mp4 (el completo, 80 MB, gitignored y hecho a partir del _SUBIR: no es un render nuevo). Comprobador: 0 errores, 1 aviso falso (62,8–63,6 s «subtítulo de color»: ahí no hay subtítulo). OJO: cuando llegue la voz de ElevenLabs los subtítulos se rehacen con sus tiempos (Whisper → words, DURS, BOOM1/BOOM2, render completo).
- 14-12-2026 · Vídeo 85 v12 (el usuario: «la barba sigue mal y se bugea; arregla el sonido de cuando avanzan los tanques, tuctuctuc, molesta»):
  - Barba: contorno fijo (`barbaPoblada` en chars85_2d.js, boca media de sus dos caras) y el sij cambia de cara sin morph (video85.py, línea de faceFrom). El fallo del morph ya estaba en la v11 (ojo en el hueco de la boca a 59,9 s y en los cambios de 15,8 y 18,5 s).
  - Sonido: `engine()` y `tracks()` de audio85.py rehechos sin pulsos.
  - Render completo out en scratchpad/ws85/frames (sin voz; subtítulos con words85.json como la entrega anterior). Luego mezclar 1404–1405 (como siempre), subs85.py, audio con SINVOZ=1, montar 3 archivos.
- 14-12-2026 · Vídeo 85 **v12 ENTREGADA** (sin voz, con subtítulos blancos de words85.json): `render/85_bailarin_v12{_VER,_SUBIR}.mp4` (el completo, 112 MB, gitignored). Barba fija + sin morph en el sij; tanques sin tuc-tuc (`audio/audio85_SIN_VOZ.wav` actualizado). Fotogramas rotos del baño (ahora 1333–1335, 44,4 s) fundidos entre 1332 y 1336. Comprobador: 0 errores, solo el aviso falso del final. Pendiente: opinión del usuario y el MP3 de ElevenLabs (entonces: Whisper → words/DURS/BOOM1/BOOM2 → render y subtítulos con la voz).

### 86 «El dormilón» · v12 ENTREGADO (14-12-2026)
- Queja: extras «como bug» atravesando la trinchera en la patada; mejorar disparo del sargento y la bala.
- Hecho: telefonista a [4.55,0.45] y el que cava a [3.55,1.65] (dentro de la bahía, sin farol en la cara); la cámara sube al tirar del cordón para que se vea la boca del fusil; fogonazo, onda y humo más grandes; el sargento se encoge al instante; retroceso en la mira; bala más rápida (k=(1-u)/(1+2.2u)) que entra en «vuelve a brillar»; sombrero gigante de la mira quitado y fusil enemigo pequeño.
- Duración 75,12 s. Comprobador: 0 errores, 7 avisos (los de siempre: 7.6 s subtítulo de color y 1.7 s sin texto, la mirilla borrosa a 46.5–48 y la mira a pantalla completa oscura a 71.4–72).
- Archivos: 86_dormilon/video/ (_VER, _SUBIR, completo). Pendiente: lo que diga el usuario.
- 14-12-2026 · 85: el usuario cambió «¿Hoy toca vals o pasodoble?» por **«¿Hoy toca bachata o flamenco?»** (guion85_ELEVENLABS.txt, video85.py, tonos85.py y words85.json). Entregada `render/85_bailarin_v12b{_VER,_SUBIR}.mp4` (igual que la v12 con ese subtítulo; completo gitignored). Comprobador 0 errores.

### 86 «El dormilón» · v13 ENTREGADO (14-12-2026)
- Quejas: «el bigote del francotirador está raro»; «el general (el sargento) aparece de repente atravesando una pared».
- Hecho:
  - Bigote káiser rehecho en chars86_2d.js: dos alas gruesas que se afinan, con las puntas enroscadas hacia arriba, y sin el arco central que parecía una boca.
  - El sargento nacía a T_SG0 en [4.6,1.3], en mitad del plano y pegado al muro de la bahía. Ahora sale 0,9 s antes desde la trinchera principal ([7.0,0.1], fuera de plano) y entra andando por el borde izquierdo hacia los 9,0 s.
- Lección: el render reutiliza los fotogramas guardados si no cambia su huella, y la huella solo depende de video86.py. Si se cambia chars86_2d.js, hay que borrar a mano los fotogramas en los que sale ese personaje.
- Comprobador: 0 errores y 7 avisos, los de siempre. Duración: 75,12 s.
- 14-12-2026 · 85 **v13 CON VOZ LOCAL (OmniVoice «alegre»)**. El usuario pidió un guion sin cambios de tono ni preguntas, todo narrado («verás, él no pesa lo suficiente»): `guion85_OMNIVOICE.txt` (v10). Voz: bloques `voz/bloques.json` en scratchpad (5 bloques, tomas elegidas con `three/tomas85.py`: b0_t2,b1_t1,b2_t1,b3_t2,b4_t1), unidos y alineados con `three/alinear85.py` → `audio/voz85.{wav,mp3}`, `words85.json`, `durs.txt`, `boom.txt` (BOOM1=49.04, BOOM2=60.78). Total 64,6 s. Audio con voz: `audio/audio85.wav`. Render out frames13 en marcha. Sesión en el entorno «claudejob» (Hugging Face).

### 85 «El bailarín» — v13 ENTREGADA (14-12-2026)
- Voz OmniVoice (guion85_OMNIVOICE.txt, todo narrado, sin enfados ni preguntas; «Verás, él no pesa lo suficiente»). Tiempos en audio/durs.txt, BOOM 49.04 y 60.78.
- Entregados render/85_bailarin_v13{_VER,_SUBIR}.mp4 (completo 114 MB solo local, en .gitignore). Comprobador: 0 errores, 1 aviso falso (subtítulo de color al final, no hay).
- Fotogramas rotos del baño (cámara dentro de algo) en 1361–1363 → mezclados entre 1360 y 1364.
- Pendiente de opinión del usuario: los personajes siguen moviendo la boca aunque ahora lo narra todo el narrador (no se tocó la imagen). Licencia OmniVoice: no comercial.
- **85 v14 en curso (14-12-2026):** quejas de la v13: «la barba sigue mal, barba y boca tienen que ir juntas» y «algunos personajes traspasan el tanque». Hecho: barbaPoblada dibuja su propia boca (comp85.html pasa window.__TALK); en el plano del comandante con prismáticos (23–29 s) eb z 1.65→2.5, ea dy 1.42→1.80, fuera ea2. Re-render solo de los fotogramas que cambian (frames14) + resto de frames13.

### ⛔ REGLA NUEVA (el usuario, 14-12-2026): todos los vídeos deben durar ENTRE 61 Y 71 SEGUNDOS («para YouTube siempre»).
### 86 «El dormilón» · v14 EN CURSO (14-12-2026)
- El usuario pidió las mejoras 1, 2, 3, 4, 5 y 7 de mi lista. La 6 (final en bucle) NO la quiere.
- Hecho en video86.py y comp86.html:
  1. La frase 2 entra 0,8 s antes (D2 = D1 − 0,8). Ya no hay 1,7 s sin voz tras el ¡ping!
  2. Voz algo más rápida: RATE = (.052, .037, .15, .24, .2), antes .06 + .042·letras con pausas .2/.3/.25. GAP = {9: .7, 11: .25, 14: .65}. Duración: 75,1 s → 66,3 s.
  3. La mira negra a pantalla completa dura menos y sale antes (T_OUT16 = T_BRILLA + .6).
  4. Bala: líneas de velocidad hacia el agujero; en el impacto, destello en la mira, chispas con gravedad y esquirlas.
  5. Disparo: destello blanco en toda la pantalla, fogonazo de .3 s y temblor más fuerte (.13).
  7. Francotirador en «tranquilo»: pose RELAJA (antes, las manos en las mejillas).
- Ajustes por el recorte: T_FUSIL = T_LEV + 1.45; T_ZIN1 limitado por T_SCOPE_OUT; T_PZ1 = T_VUELO0 + .85.
- **85 v14 ENTREGADA (14-12-2026):** render/85_bailarin_v14{_VER,_SUBIR}.mp4 (completo solo local). Comprobador 0 errores (1 aviso falso del final). Barba con boca propia revisada en los planos del baile y del final; tanque: soldado de delante ya no queda tras las ruedas, el de encima pisa la carrocería, fuera el casco que asomaba. Pendiente: opinión del usuario.

### Vídeo 86 «El dormilón» — v14 ENTREGADO (15-12-2026)
- 66,28 s (regla 61–71). Comprobador: 0 errores, 4 avisos (subtítulo de color 7,6 s ya existente; zoom a la plancha 41,4–42,7 s «borroso/relleno», es el plano de la aspillera; salida de mirilla 63,1 s).
- Hecho: sin hueco tras el ping, mirilla oscura más corta, bala con líneas de velocidad + destello y chispas al impactar, fogonazo más largo + flash blanco + temblor fuerte, pose RELAJA del francotirador riendo. NO se hizo el #6 (final en bucle), el usuario no lo quiere.
- Pendiente/débil: la taza del francotirador no se dibuja; subtítulos algo rápidos; la voz real de ElevenLabs cambiará los tiempos (rehacer words con la voz y volver a montar).
- Archivos: 86_dormilon/video/86_dormilon{,_SUBIR,_VER}.mp4. Lección: si el render en segundo plano se corta por tiempo, comprobar rf/rs/mt.log por separado (rs.log y mt.log pueden ser de la versión anterior).

### 15-12-2026 · COMPROBADOR ampliado con las quejas del usuario (pedido: «cada queja… añádelas al comprobador»)
- Nuevas pruebas en `scripts/comprobador.py` (ver SKILL.md 4b): duración 61–71 = ERROR, escena PARADA, media pantalla NEGRA ≥ 2 s, huecos/final SIN VOZ, escenario POBRE, sonido «tuctuctuc»; con `--pistas` (86: `three/pistas86.py`): APARECE de golpe, SALTO, ATRAVIESA paredes (zona andable), QUIETO > 1 s.
- Revisión a mano obligatoria: `references/revision_a_mano.txt` (26 puntos); sin `--revision` todo marcado → ERROR. Cada queja nueva se añade ahí o como prueba.
- Calibrado con 86 viejos (782d49f, e31715a: saltan sus fallos: parado 5,5 s, negro 7,7 s, final sin voz 5,8 s, duración) y con la v14.
- **La v14 del 86 da 2 errores nuevos de verdad**: 26,0 s el de las gafas (fg) aparece de golpe delante del de la radio; 50,6–52,3 s el sargento totalmente quieto apuntando (1,7 s). Pendiente arreglar en la v15 (junto con la voz de ElevenLabs) si el usuario quiere.

## Sesión nueva (15-12-2026) · VÍDEO 87 (chat aparte; 85 y 86 no se tocan)
- Carpeta: `proyectos/87_bombas_rebote/` (idea del usuario: bombas de rebote; guion v1 en `textos/guion_87_bombas_rebote.txt`, pendiente de aprobar). Estado detallado en su `ESTADO.md`.
- Mismas reglas que el chat del 86 (pull --rebase antes de cada push; en conflicto de CONTEXTO/quejas, quedarse con las dos versiones).
- Siguiente: el usuario da la idea → guion.

## 15-12-2026 · REGLA NUEVA: EFECTO ESPECIAL EN CADA VÍDEO y nada normal (chat aparte; 85, 86 y 87 no se tocan)
- El usuario pasó 5 clips de @RicksClips3000 (árbol que crece de golpe, preso de 150 kg, bofetón que agrieta el fuerte, banco arrancado, vaquero con aura que se cae). Análisis, hojas y catálogo: `referencias/ref_efectos_ricksclips/ANALISIS.md`.
- El usuario: «no quiero que mis vídeos sean normales, quiero que sean entretenidos, con muchos efectos especiales y muy buenos visualmente… distinto y extravagante». Ejemplo: en vez de un árbol que ya está, se tira una semilla y el árbol crece al instante.
- Regla (SKILL.md arriba, quejas_usuario.md y revision_a_mano.txt): un MOMENTO ESPECIAL de 2–4 s por vídeo, marcado en el guion con capas por palabra, 3 fotos en los bocetos y **clip del efecto enviado al usuario en cuanto esté hecho**, antes del vídeo entero. Nada aparece ya puesto (entradas extravagantes) y efectos pequeños en todo el vídeo.
- Lo dije sincero: la referencia es dibujo con 3D estilizado, no fotorrealismo (aquí «realista» = física creíble); los aros, ojos que brillan y auras rozan prohibiciones del 84: solo como efecto de la escena y enseñándolos antes en foto. Cada efecto lleva medio día o un día.
- Idea para el 87 (sin aplicar, su chat decide): rebote a cámara lenta con gotas al trasluz, golpe con destello, columna de agua gigante y la taza del capitán volando.

### 86 v15 EN CURSO (15-12-2026) · EFECTO ESPECIAL en el final (aprobado por el usuario)
- Pedido: «añádelo, pero que no tenga bugs: ni traspasos ni nada que no sea realista y lógico (el fusil traspasando algo no es lógico); súper bien animado, ultra, nada básico, muy exótico, que llame muchísimo la atención. Si al final no me gusta, me quedo con la primera opción (v14)».
- Plan (frase 14 «Tira él de la cuerda… y la lucecita vuelve a brillar» + frase 15): carga (cuerda que se tensa, polvo, casquillos que tiemblan y flotan) → vibración que corre por la cuerda («twang») + bajada relámpago al gatillo → disparo con onda de aire, gorra del sargento volando, arena de los sacos → la cámara SIGUE A LA BALA hasta el agujerito (sustituye a la bala dentro de la mira) → destello, la plancha tiembla, el francotirador sale despedido y su casco de pincho sube girando → la cámara sigue al casco de vuelta a nuestra trinchera → cae y rebota «clonk» en el casco del dormilón, que sigue durmiendo («¿Y el dormilón? Ni se enteró»).
- Además: arreglar los 2 fallos del comprobador nuevo (fg aparece de golpe a los 26,0 s; sargento quieto 50,6–52,3 s). La v14 queda guardada como opción de reserva.

## 15-12-2026 · Inventos de guerra REALES (chat nuevo)
- El usuario pidió ideas de inventos de guerra reales que parecían absurdos y funcionaron, con la fórmula del 80/82. Guardó 3:
  las lanzas chapuceras (pilum), el fusil con globito (preservativo, ya salió el 08-12) y las bolas encadenadas.
  Archivo: `textos/ideas_2026-12-15_guerras_inventos_reales_GUARDADAS.txt`. Quiere ideas REALES (preguntó «¿pero eso son reales?»):
  decir siempre qué es real y qué es inventado o leyenda.
- Estado: sin vídeo elegido todavía.
- 15-12 (más tarde): aclara que quiere INVENTOS (objetos), no trucos ni curiosidades. Guardó también el torpedo con jinetes
  (maiale italiano). Detalle y rechazos en el archivo de ideas y en `quejas_usuario.md`.

### 86 v15 HECHO, PENDIENTE DEL VISTO BUENO DEL CLIP (15-12-2026)
- Clip del efecto (59,6–65,6 s, con voz y sonido): `86_dormilon/video/86_efecto_especial_clip.mp4`. Vídeo completo v15 montado: `86_dormilon/video/86_dormilon{_VER,_SUBIR}.mp4` (+ completo solo local, 112 MB). 66,28 s. La v14 de reserva está en `video/v14/`.
- Comprobador: 0 errores automáticos; 1 ERROR de revisión a mano porque quedan 2 puntos sin marcar con sinceridad: «el usuario vio y aprobó el clip» y «efectos pequeños en TODO el vídeo» (solo revisé el tramo del efecto y los tramos tocados). Por la regla, el vídeo NO se ha entregado: se mandó solo el clip. Si el usuario dice que le gusta → marcar ese punto, revisar lo de los efectos pequeños y entregar los 3 archivos.
- Lo que hay en el efecto: cuerda tensa que tiembla y polvo de los sacos → «twang» que corre por la cuerda → cámara relámpago al gatillo → disparo a cámara lenta visto de perfil (fogonazo, onda, arena y casquillos saltando) → la cámara se pone detrás de la bala 3D (gira sobre sí misma, aros de aire, rayas de velocidad, humo que se abre) → ¡clang! en el agujerito (destello, chispas 3D, la plancha vibra) → el tirador cae de espaldas y su GORRA (no casco de pincho: el personaje lleva gorra y no lo cambié sin preguntar) sale recta hacia arriba por encima de la plancha, cruza el campo seguida de lado por la cámara, con estela, y cae girando en la cabeza del dormilón: ¡clonk!, rebota y se queda torcida encima del gorro de lana. Sonido nuevo: crujido de cuerda, twang, clic, disparo grave, silbido de bala, clang + riiing, ¡fiu!, silbido de caída, clonk.
- Fallos encontrados y arreglados en el camino: la gorra atravesaba la plancha (ahora sube primero y luego cruza); borde del mundo visible desde muy alto (gorra más baja, cámara mirando al suelo); estela de la bala y aros proyectados desde detrás de la cámara (al revés); fotograma tapado por el dibujo del dormilón cuando la cámara le pasa por encima; fotograma oscuro suelto (un personaje casi en el plano de la cámara se proyectaba gigante: arreglado en comp86.html; también estaba en la v14 a 6,4 s y 36,6 s, ya corregidos); figurante agachado completamente quieto 8,7–14,9 s (ahora tiembla un poco); el tirador aparecía de golpe a 61,6 s; el de las gafas (26 s) y el sargento quieto (50,6 s).
- Débil: el tramo 62,5–63,4 s va muy deprisa y con mucho desenfoque; la gorra es un dibujo 2D que gira en el plano (de canto se ve como un disco); a 63,8 s hay un barrido rápido al bajar a la trinchera.
- Para retomar: WS de render = scratchpad/ws86 (se pierde al cerrar). Código: three/video86.py (bloque «v15 · EFECTO ESPECIAL»), scene86.js (objetos 3D obj3), comp86.html (FX aro3/rastro/tunel/tension, hat2), audio86.py.
- **85 v15 en curso (15-12-2026):** el usuario: «el audio dice que le agarra del cuello pero no le agarra; quita el audio y vuelve al guion original con los subtítulos de antes, que voy a usar ElevenLabs otra vez». Hecho: TXT de video85 = guion v9 de ElevenLabs; durs.txt, words85.json, voz85.*, audio85.wav vueltos a la v12b (commit 97691f8); boom.txt borrado (sin BOOM env). Elegido por el usuario: cambiar el texto, no la imagen → frase 2 «Su sargento le pega un grito: …», frase 16 «Y el sargento que tanto le gritaba…» (guion85_ELEVENLABS.txt, video85.py y words85.json). Se mantienen barba con boca propia y tanque de la v14. Audio: audio85_SIN_VOZ.wav. Render completo frames15 (1910 fotogramas).

## 86 v16 HECHO (15-12-2026), PENDIENTE DEL VISTO BUENO DEL CLIP
- Cambio pedido: la gorra ya no le cae encima, le GOLPEA la cabeza y se despierta de golpe. Guion frase 14: «¿Y el dormilón? La gorra le dio en la cabeza… y se despertó de golpe: «¿Ya se ha apagado la lucecita?»». Fuera chsss, almohada y ronquido. TOT 69,86 s.
- Cámara: sigue a la gorra por el campo sin corte y se coloca a la izquierda del dormilón (CAM_ESPERA ≈ BAYW abierto, fov 50) justo cuando llega: ¡clonk! (65,8 s) → boing, salto, ojos abiertos (66,6) → «¿Ya se ha apagado la lucecita?» → todos se ríen (68,9). HEADW vuelve a [0.855, 2.27, 1.56].
- Audio: silbido de caída solo en la bajada, boing + susto al despertar, risas al final.
- Comprobador (comp19): solo el error de la revisión a mano (faltan «el usuario aprobó el clip» y «efectos pequeños en todo el vídeo»). Clip: video/86_efecto_especial_clip.mp4 (59,6–69,9 s).
- Punto débil: en «¿Y el dormilón?» todavía se ve la gorra volando, no al dormilón (sale 1,5 s después).
- Copias anteriores: scratchpad video86_v15.py / audio86_v15.py (se pierden al cerrar la sesión; v15 está en el commit a082011).
- **85 v15 entregada como VERSIÓN DE TRABAJO sin voz (15-12-2026):** render/85_bailarin_v15{_VER,_SUBIR}.mp4. Fotogramas rotos del baño 1333–1335 fundidos. El comprobador nuevo (revisión a mano de 29 puntos) da 1 ERROR: solo 6 puntos comprobados de verdad (comprobador_v15/revision_hecha.txt); faltan, entre otros, el momento de efecto especial, la entrada extravagante de objetos, el logo del canal y la voz con diálogos distintos. NO es el final: el final se hace con el MP3 de ElevenLabs (Whisper → words/DURS/BOOM → render) y tiene que pasar la revisión completa.

## 86 v17 (15-12-2026): el usuario no quiso la gorra quedándose en la cabeza
- Pidió: «que el gorro viaje más rápido y que le golpee en la cabeza, pero que no se quede en la cabeza; al instante del golpe se despierta». Y pidió el vídeo completo.
- Hecho: vuelo de 1,86 s (antes 3,8; CAP_G 20), ¡clonk! en «¡Zas!» (63,86 s), rebota girando y cae al suelo delante de él (CAP_SUELO [0.4, 1.3], ~1,07 s, polvillo y «paf»), se despierta en el mismo instante (T_DESP = T_CLONK + .03). gorra_cabeza ya no dibuja gorra en la cabeza.
- Guion frase 14: «¡Zas! En toda la cabeza del dormilón, que se despierta de golpe: «¿Ya se ha apagado la lucecita?»». TOT 69,45 s.
- Comprobador (comp20): 1 error, el punto «Nada aparece ya puesto / efectos pequeños en todo el vídeo», que no está comprobado en todo el vídeo (no se marcó por honestidad). Se le pasó al usuario el _VER como vista previa.
- Pedido del usuario (15-12-2026), al recibir su audio de voz: 1) montar el vídeo final con su voz (volver a calcular los tiempos de las palabras con el audio real y, si cambian, ajustar los momentos y renderizar), 2) comprobador + entregar _VER, _SUBIR y el completo, 3) junto con el final darle las DESCRIPCIONES (TikTok y YouTube, skill archivoraro) y el SEGUNDO EXACTO del mejor fotograma para la portada.
- (87, 15-12) **REGLA DEL USUARIO: la IDEA y el INVENTO tienen que ser REALES; los EFECTOS ESPECIALES pueden ser lo más ilógicos y exagerados posible** (una bomba pequeña con explosión de hongo nuclear, un puñetazo al suelo que hace un cráter). No poner pegas de realismo a los efectos. Guion v3 del 87: explosión = hongo nuclear de fuego.

- (87, 15-12) **Bocetos v1 hechos y subidos**, pendientes de validar: `proyectos/87_bombas_rebote/bocetos/` (hoja `hoja_bocetos_87_v1.jpg`). Estado al detalle y lo que falta en `proyectos/87_bombas_rebote/ESTADO.md`.

## 86 v18 CON VOZ (16-12-2026)
- Voz del usuario: audio/voz86_original.mp3 (ElevenLabs, 73,3 s, «muchas pausas»). Sin Whisper: three/alinear86.py (pausas + DP, como el 84) → audio/words86_voz.json; three/recortar86.py: voz al 104 %, pausas recortadas (coma .10, fin de trozo .15, entre frases .20, suspense .26), «con un francotirador…» en 5,0 s, frase 2 en 8,53 s (tras el ¡ping!), respiro antes de los cortes, «¡Zas!» 1,55 s tras «vuelve» → audio/voz86_recortada.wav + audio/words86.json (los wav no se suben: se regeneran).
- video86.py usa audio/words86.json si existe (SINVOZ=1 para la versión sin voz); audio86.py mezcla la voz (música agachada, como el 85). TOT 70,66 s.
- Arreglos: hueco de 2,2 s sin voz (6,4–8,5) → «con un francotirador…» más tarde; dm quieto 1 s al ajustar el fusil (19,2 s) → nueva clave T_FUSIL+.55.
- Comprobador (comp23): 1 error = el punto a mano «nada aparece ya puesto / entradas extravagantes y efectos pequeños en todo el vídeo», no comprobado (no se marcó por honestidad). Se le pasó el _VER, descripciones (textos/publicar_86_dormilon.txt) y portada: segundo 21,5 (su cara grande con la mira del francotirador encima).
- 86 v18c (16-12-2026), el usuario: «hay muchísimas pausas, pero muchísimas». Quitados los huecos grandes: la presentación del francotirador ahora se ajusta a la voz (T_DISP1 = fin de «cazándolos» + .05; GIRO/HILL/TELE/ACER/LADO relativos; ¡ping! .6 s), frase 2 a 0,75 s, la patada en «patada», +.10 antes de los cortes, vuelo de la gorra 1,3 s. Pausas ≥ .35 s: solo el ¡pum!+¡ping! (.74) y el vuelo de la gorra (.63). TOT 67,83 s. Comprobador (comp24): solo el error de la revisión a mano (entradas extravagantes). Portada: segundo 18,0 (antes 21,5).

### 86 v19 (16-12-2026): voz sin mini pausas
- Queja: «hay como mini pausas entre las palabras que no hacen el audio fluido». recortar86.py: pausas entre frases .08, tras puntuación .05, coma 0, suspense «negra…/brilla…» .14; además recorta cualquier silencio real medido > .08 s (la alineación metía silencios dentro de palabras, p. ej. «lucecita, despiértame»). Solo quedan los huecos de acción: disparo+ping .74 y vuelo de la gorra .63. Voz sola: audio/voz86_v19_sola.mp3.
- Duración 63,17 s. Arreglos al cambiar el ritmo: paseo del sargento al escalón de 0,5 s (SALTO) → mínimo 1,8 s (T_SG_PRIS0); el telefonista se deslizaba 2 m en la burla → ahora va andando.
- Comprobador comp26: solo el error A MANO de «entradas extravagantes» (pendiente de que el usuario lo dé por bueno o pida añadirlas). Portada: segundo 18,7 (cara del dormilón con la mira mostrando la plancha; antes 18,0).
- v20 (16-12-2026): queja «entre "este soldado" y "ata su fusil" hay una mini pausa». recortar86.py quita la cola floja de «soldado» (0,24 s) y retrasa el principio lo mismo: desde «ata» el audio es idéntico (comprobado, diferencia 0) y la imagen no cambia; solo se remontó. Comprobador comp27: solo el error A MANO de entradas extravagantes. 63,17 s.
- Aprendido: un cambio que no mueve tiempos solo pide repintar lo cambiado (caché por fotograma) + montar (~5 min); los fotogramas viven en el scratchpad y en sesión nueva hay que renderizar entero (~30–35 min).
- **86 (16-12-2026): el usuario rechazó la v20** («sale como descoordinado la voz»; «déjalo, subo el de antes») y va a subir la v19. recortar86.py vuelto a la v19 (audio idéntico, comprobado). Le pasé 86_dormilon_SUBIR_v19.mp4 (sacado del commit 049cc04), las descripciones de textos/publicar_86_dormilon.txt y la portada en el segundo 18,7. El comprobador de la v19 seguía con 1 error A MANO (entradas extravagantes) sin resolver: lo decidió subir él así. Lección: no retrasar el arranque de una frase para tapar una pausa.
## 15-12-2026 (tarde) · VÍDEO 87 EN PAUSA (el usuario cierra el PC: «cuando te diga que continúes, hazlo»)
- Ahora se trabaja EN BLENDER DE VERDAD (abierto, add-on MCP en localhost:9876). Scripts en `proyectos/87_bombas_rebote/blender/`
  (b87_materiales, b87_agua_camara [plano(p,l,fov) en coords three], b87_barco_detalle, b87_botes, b87_logo, b87_estilo_animado,
  b87_hongo, b87_rebote_sim, b87_clank_sim, b87_bomba_fix, b87_personajes, b87_cupula). Personajes 2D → PNG con `three/sprites87.js`
  (en Windows: `PW_CHANNEL=msedge`, Playwright instalado en el scratchpad ws87) y metidos como planos en Blender.
- Estilo pedido: ANIMADO tipo Rick's Clips (no fotorrealista; colores limpios, agua turquesa, explosión de dibujos). Ver
  `referencias/ref_estilo_ricksclips/ESTILO.md`.
- Hecho y visto por el usuario: cabina v2 (`bocetos/03_cabina_v2.jpg`): hueco abierto, pilotos sentados, cúpula burbuja sin barrotes,
  bigote integrado en la cara, manos sin dedos. Respuesta del usuario: «sí, cámbiala si es mejor» → se puede pulir más (encuadre,
  cielo algo gris, aro de la base en primer plano) pero ya vale.
- Pendiente al continuar: 1) clank (render t06 f13/f19: agua bien; chispas demasiado realistas → hacerlas de dibujo animado);
  2) hongo: recolocar el avión en el plano 07 y render final; 3) pasar a los scripts lo aplicado solo en vivo (mundo Light Path + sol 6
  en b87_estilo_animado; partículas .022/.028, sampling 400, shutter .25 en b87_rebote_sim); 4) bocetos v2 01–09 a resolución
  completa + hoja; 5) actualizar ESTADO.md.
- Escena de Blender guardada tal cual en `proyectos/87_bombas_rebote/blender/escena87.blend` (las cachés de las sims siguen en el scratchpad y pueden perderse; se re-simulan con los scripts).
- 15-12 (noche): el usuario pasó 3 vídeos más de Rick's Clips (preso/banco, mina de oro, barco pirata) SOLO para analizar; análisis completo en `referencias/ref_estilo_ricksclips/ANALISIS_3videos_15-12.md` (sección 7 = qué aplicar al 87). Leerlo antes de seguir.
- ⛔ REGLA (15-12): personajes DENTRO del mundo, nunca pegatinas; que interactúen con escenario y personajes. Detalle y lista de comprobación en quejas_usuario.md (15-12).
- ⛔ REGLA (16-12): PROTAGONISMO de los personajes: en pantalla la mayor parte del tiempo (≥70 %); planos sin personaje cortos y, si se puede, con alguien reaccionando en el encuadre.
- 16-12: CLANK rehecho A MANO (b87_clank_dibujo.py: cortina blanca de metabolas que trepa por el casco, gotas blancas, anillo, estela) porque Mantaflow se volvía inestable tras el golpe (3 horneados de 18 min fallidos). Encima b87_clank_toon.py: estrella amarilla, chispas en trazos amarillos, grietas, marinero en el ojo de buey (se ve pequeño: en el vídeo la cámara se acerca a él). Boceto: bocetos/06_clang_v2.jpg. Hongo con el avión delante: bocetos/07_hongo_v2_prueba.jpg. Blender se cae a veces: guardar escena87.blend a menudo.
- 16-12: REBOTE también hecho a mano (b87_rebote_dibujo.py, se ejecuta tras b87_rebote_sim.py; reutiliza las funciones de b87_clank_dibujo.py): cortina en V de metabolas blancas a los dos lados, pico que sigue a la bomba al despegar, gotas blancas y dos anillos. La colección SIM87 estaba apagada para render: el script la enciende. Boceto con cámara de prueba (cam_prueba_rebote): bocetos/05_bote_v2.jpg. Falta: elegir la cámara del plano real y meter personajes (protagonismo: avión/pilotos en el plano).
- 16-12: HONGO estilo dibujo (b87_hongo_toon.py): mismos puntos que b87_hongo.py pero puntos→volumen→MALLA lisa con material Toon de colores planos (fuego naranja/rojo/amarillo saturado, humo marrón 2 tonos, vapor blanco), rayas amarillas rectas desde la base y bola de destello (hongo_destello, oculta: animar escala 0→R→0 en el montaje). Boceto: bocetos/07_hongo_v3_dibujo.jpg. Falta: animar el crecimiento (t) y el destello en el plano.
- 16-12: hongo ANIMADO (anim(F0=200) en b87_hongo_toon.py; fotogramas 200-290, los 1-30 son clank/rebote): destello F0-F0+6 que tapa la pantalla, el hongo nace de la base (vacío hongo_raiz, escala) y se hincha, rayas amarillas F0+2-F0+16, luz con picos. Boceto: bocetos/07_hongo_v3_animado.jpg (f202/205/210/225). Falta: cámara que se mueva en el plano (ahora quieta) y que la oleada de la base se abra en vez de escalar.
- 16-12 REGLA (el usuario): «no me preguntes, tú hazlo lo mejor que puedas» → no pedir aprobación de cada boceto; enseñar avances y seguir.
- 16-12: el push desde este PC YA FUNCIONA (el usuario inició sesión en GitHub con git credential-manager github login --device; si vuelve a fallar, repetirlo con $env:GCM_GUI_PROMPT = 'false' y pasarle el código). Subir tras cada paso.

- 16-12 (noche): CÁMARAS de los 10 planos reales con personajes hechas (`blender/b87_camaras.py`, hoja `bocetos/hoja_planos_87_v1.jpg`). Detalle, fallos arreglados (capitán flotando: el barco se estrecha hacia popa) y lo que falta en el ESTADO.md del 87. Siguiente: personajes animados con secuencias PNG por plano y unir los planos con la cámara viajera.

- **87 (17-12):** bigote v3 del copiloto (eje de la cara, sobre el labio, sigue al habla) y taza v2 del capitán (porcelana de lado, asa, plato y vapor; mira a la boca al beber). Foto: `bocetos/arreglo_bigote_taza_v3.jpg`. Pilotos añadidos a S07 y S13 en timeline87.py. Secuencias regenerándose; siguiente: montaje en Blender (b87_montaje.py, hacer antes copia escena87_pre_montaje.blend).

- **17-12-2026, el usuario: «nunca en inglés»** (se le escapó «siempre en inglés» y lo corrigió): TODAS las respuestas en ESPAÑOL de España, también los mensajes cortos de estado. Nunca en inglés.

- **17-12-2026 · 87, «Verás» rehecho (queja del usuario: «¿qué tiene que ver el Verás con el piloto encima del agua? Tiene que ser como siempre: una toma de un montañero que tira la piedra plana al lago y va rebotando»).** Regla: la comparación del «Verás» se ENSEÑA literal, en su propio sitio, con un personaje nuevo, aunque gaste los 2 cortes. Hecho: montañero nuevo 'mo' (gorro de lana rojo con borla, jersey verde, chars87_2d.js), lago de montaña en Blender (b87_props.lago_s07: orilla, playa, rocas, montañas, pinos, piedra con flecha de giro, 6 rebotes con anillos y gotas), cámara S07 en el lago con CORTE SECO de entrada y salida (b87_montaje: LAGO, LAGO_H, CORTES). Fuera el piloto de pie y la flecha junto a la bomba. Foto: bocetos/veras_montanero_lago_v1.jpg. Sonido del Verás cambiado (pájaros, lanzamiento, plic de cada rebote, plop). El render completo en marcha es de ANTES del lago: al acabar, volver a renderizar los fotogramas 595–750 con escena87.blend nuevo. Después: subtítulos (subs87.py), audio87.py, montar, comprobador y entregar.

- **18-12-2026 · 87:** lago del «Verás» rehecho (v2) tras la queja del usuario (ver quejas_usuario.md): terreno real, cielo con nubes, ~1600 pinos, rocas, agua turquesa con olas dibujadas, piedra que rebota 4 veces sin flechas (ondas y gotas) y cámara que la sigue a ras de agua. El lago se renderiza con b87_render_lago.py (Standard + Medium High Contrast, exp -0,4); el resto con AgX Punchy. Foto: bocetos/veras_lago_v2.jpg. Comparación de color del barco: bocetos/colores_barco_antes_despues.jpg (pendiente: el usuario decide si todo el vídeo va con color vivo). Render: hechos f87_0001–0218 (AgX); falta el resto.

- **18-12-2026 · 87:** el usuario eligió COLOR VIVO EN TODO EL VÍDEO. b87_montaje.render_cfg: Standard + Medium High Contrast, exposición -0,5, mar agua87 con Specular .18 / Roughness .12 (antes se quemaba de blanco). Render completo lanzado (render/frames/f87_####.jpg, ~4 h). Después: subs87.py sobre los fotogramas, audio87.py, montar, comprobador, entregar (_VER, _SUBIR, completo) y clip del efecto.

- **18-12-2026 · 87:** el usuario preguntó qué era la «jaula con misiles» (S09) y se quejó de la mesa, el asiento y la sombrilla del capitán (S08), que eran «formas geométricas al azar». Rehechos en b87_props.py: red antitorpedos de verdad (paño de malla izado por la pluma de la balsa, cabo con flotadores, torpedos enredados dentro de la bolsa, gotas) y desayuno87() (mesa de café con mantel y cenefa, silla de director de lona a rayas, sombrilla de 8 gajos con varillas, faldón y remate, cafetera de plata, taza, cruasán, periódico, flores); bq_desayuno oculto. Foto: bocetos/red_y_desayuno_v2.jpg. Render relanzado desde el fotograma 68 (1–67 hechos).

- **17-12-2026 · 87 · render más rápido sin perder calidad:** el PC es un HP EliteDesk 800 G4 mini con Intel UHD 630; Blender ya la usa (OpenGL), así que el driver no arregla nada (el de Intel genérico tampoco instala sobre el de HP). El cuello de botella eran los 2.000 objetos del lago (px_lago_*, mo_lago) que Blender revisa en cada fotograma. Ahora se renderiza con blender/escena87_sinlago.blend (copia sin ellos, idéntica píxel a píxel fuera del lago, ~8,9 s/fotograma en vez de 13) salvo los fotogramas 598–747 (el lago), que van con escena87.blend. Si se cambia escena87.blend hay que volver a sacar la copia: borrar objetos px_lago*/mo_lago, purgar y guardar. Fotogramas 1–400 hechos; el resto renderizándose (logs render87_a/b/c.log).
- 17-12: guardó dos ideas más de inventos reales: el órgano de 25 fusiles (Requa) y la bala con balas dentro (shrapnel). Ya son
  seis guardadas en `textos/ideas_2026-12-15_guerras_inventos_reales_GUARDADAS.txt`. Dijo que la mejor de una tanda era el proyector
  Livens (tubos enterrados que disparan a la vez). Detalle en `quejas_usuario.md`.

## Sesión nueva (17-12-2026) · VÍDEO 88 · EL ARPISTA (órgano de 25 fusiles) (chat aparte; 85, 86 y 87 no se tocan)
- Idea elegida por el usuario entre las 6 guardadas de inventos reales: el órgano de 25 fusiles (batería Billinghurst-Requa).
- Guion v3 (17-12, sin la piedra blanca que no se entendía; v1 y v2 guardadas abajo en el mismo archivo): `textos/guion_88_organo.txt` (193 palabras ≈ 65 s, «Verás:» al 58 %, momento especial marcado: la onda de 25 fogonazos y la carga que cae como dominó; v1 guardada abajo en el mismo archivo). PENDIENTE de su «sí».
- Pedido del usuario: hacerlo con Blender como el 87 (decorado + cámaras por plano) y con el mismo proceso que el 82 y el 86 (guion → bocetos → clip de prueba → clip del efecto → vídeo sin voz → MP3).
- Siguiente: «sí» al guion → bocetos con decorado de Blender (`blender/organo88.py`, estilo `mar87.py`) y reparto nuevo; 3 fotos del efecto; preguntar si se renderiza en su PC o en la nube.
- Antes de este vídeo, en este chat: 6 ideas de inventos reales guardadas (`textos/ideas_2026-12-15_guerras_inventos_reales_GUARDADAS.txt`); el usuario rechazó las que eran trucos o curiosidades y quiere INVENTOS (objetos), obscuros, y con la forma del Livens (objeto simple, absurdo, final enorme).
- 17-12 (88): el usuario APROBÓ el guion v3 del arpista («me gusta»). Siguiente: bocetos con Blender como el 87 (decorado, reparto nuevo, 3 fotos del efecto), sin preguntar cada paso; preguntar solo si se renderiza en su PC o en la nube.

### Vídeo 88 · el arpista — bocetos v1 (17-12-2026)
- Método: el MISMO que el 86 (dormilón): trinchera en `blender/trinchera88.py` (se genera el .glb, ~5 min; NO se sube) + three.js + personajes 2D. El usuario NO quiere renderizar en Blender (Eevee). Montar: `bash proyectos/88_arpista/preparar_88.sh /tmp/ws88` y `WS=/tmp/ws88 node boc88.js planos88.json bocN [plano1,plano2]` + `python3 hoja.py bocN hoja.jpg 6`.
- Hecho: tabla-arpa (25 cañones de acero en abanico, abrazaderas doradas, marco de arpa con cuerdas, manivela gorda con bola), peine gigante en x=-231, reparto nuevo `chars88_2d.js` (ar arpista, sg sargento, bo/gr/fg de fondo, ca capitán con casco de pincho y monóculo, e1/e2/e3 atacantes), 29 planos en `three/planos88.py` incl. 3 fotos del momento especial (11a aviso, 11b golpe con 25 fogonazos, 12a/12b dominó). Hoja: `boc/hoja88_v1.jpg`.
- El usuario dijo de la 1.ª versión de la tabla: «los fusiles no se ven bien, están muy juntos y buggeados» → arreglado (abanico ancho, cañones más gordos y separados).
- FALLOS de la v1 (por arreglar): tabla demasiado grande frente a la gente; el arpista queda tapado por la tabla/parapeto; plano de la colina/capitán sale en el cielo (HGT falla); peine sin contexto; atacantes caídos muy pequeños; falta fogonazo escalonado de izquierda a derecha.
- Audio ElevenLabs subido: 72,36 s (tope 71). Plan: acortar pausas largas (>0,3 s) a ~0,15 s para bajar a ≈67 s, sin atempo.

### Vídeo 88 · bocetos v2 (17-12-2026)
- Pedido del usuario: «Pon a muchos más enemigos corriendo a atacar, revisa todo bien con el comprobador, haz muy bien la animación especial y mejora todo lo que puedas».
- `boc/hoja88_v2.jpg` (38 planos en `boc/bocetos88_v2/`): tabla más pequeña y con menos fondo, enjambres de 30–36 atacantes (09a–d, 10b, 12a–c), capitán en el suelo de la colina con prismáticos (POV 06b), peine con el arpista detrás, momento especial en 11a–11g (aviso, barrido de 25 fogonazos en 3 instantes, anillos, sargento despedido) y 12a–c (dominó con kepis volando, cámara sube).
- El COMPROBADOR (`comprobador.py`) es solo para vídeo MP4: se pasará al clip/vídeo. `chk88.py` (copiado del 86) NO se ha portado al reparto 88 (falla con 'bo'). Revisión hecha a ojo en hojas y recortes.
- Pendiente: 11a el arpista sale algo bajo y sin la mano visible en la manivela; clip de prueba 8–10 s; recorte del audio a ≈67 s (pausas >0,3 s a 0,15 s); clip del efecto especial animado; vídeo completo + COMPROBADOR.

### Vídeo 88 · correcciones del usuario a los bocetos v2 (17-12-2026, sesión nueva)
1. A uno de los dos enemigos con bigote, cambiarle el bigote por una BARBA.
2. Los cañones «se buguean y aparece algo gris» (fallo de render en la tabla): arreglarlo.
3. El PEINE mucho más realista, y un DEDO bien hecho que pase por cada diente.
4. Cuando caen los enemigos al dispararles, que NO caigan todos igual (nada robótico): caídas variadas.
5. La animación de DISPARO mucho mejor, no tan básica.
6. Revisar todo, más detalles, pulir lo que esté «normalito».
- Audio subido de nuevo (72,36 s): `/root/.claude/uploads/.../7623c916-ElevenLabs_2026-12-17T15_52_26_Stickman_1__eleven_v4.mp3` (se pierde al cerrar la sesión).

### Vídeo 88 · bocetos v3 (17-12-2026) — correcciones aplicadas
- `boc/hoja88_v3.jpg` (40 planos en `boc/bocetos88_v3/`). Hecho:
  1. e3 lleva BARBA (`barbaPoblada`); el capitán conserva bigote káiser + monóculo.
  2. Cañones «buggeados»: eran tapas de cilindros en el mismo plano (cañón/culata y boca). En `trinchera88.py` ya no coincide ninguna; además ánima negra, segunda abrazadera y botón de culata. Se regeneró el .glb.
  3. Peine: fuera las cajas azules. Peine de carey de 30 cm en three.js (`obj3 'peine3'`, 25 púas, mitad gruesa y mitad fina, que se doblan y vibran según `dk`), sobre una caja de MUNICIÓN (`caja3`) en el ensanche del refugio (x=-2,6, z=1,25), con casquillos y una bala encima. Dedo del arpista en 3D (`dedo3`: falanges, uña con borde blanco, pliegues, mano cerrada y manga oliva). Planos 08a–08d (púa 1, 12 y 21) + fx 2D `vibra`.
  4. Caídas variadas (`CAIDAS` en `planos88.py`): de espaldas, de bruces, de rodillas, de culo, girando por el aire, encogido, lanzado hacia atrás; orden de la onda con desorden.
  5. Disparo nuevo en 3D (`fogon()`): fogonazo `fogon3` (núcleo, chorro, lenguas), anillos de humo `anillo3` que avanzan y crecen, humo, casquillos saltando, trazadora, destello y onda 2D, polvo, retroceso de la tabla y luz de destello (`flash`/`flashP`). 11c–11d de lado, 11e = POV del enemigo.
  6. 11a: el arpista subido a una caja de munición en el escalón (`ARC`, pose `CRANK2`): ya llega a la manivela. 11f plano abierto por detrás.
- Fallo resuelto por el camino: en objetos obj3 la tinta debe ir como HIJA de cada pieza (si no, mancha negra en el origen).
- Audio: `audio/voz88_recortada.mp3` (64,8 s, pausas >0,3 s → 0,15 s; con 0,22 s saldría ≈67 s). Script `audio/recortar88.py`.
- Siguiente: «sí» del usuario a la v3 → clip de prueba 8–10 s con subtítulos → clip del efecto animado → vídeo completo + COMPROBADOR.
- 17-12 (88, v3): el usuario: «El dedo y el peine está fatal». El peine 3D de piezas (púas como palos) y el dedo de cápsulas (maniquí de madera) NO valen. Rehacer. Y: «revisar detalladamente: que los personajes no estén flotando y que interactúen con el escenario». Después, seguir con el clip de prueba.
- 17-12 (88): el dedo dibujado largo y pálido: «Da yuyu ese dedo. Da miedo, hazlo mejor». Nada de dedos largos, pálidos, sueltos ni con arrugas: mano de dibujo animado regordeta (puño redondo + índice corto), con la manga pegada y la cara del arpista detrás para que se sepa de quién es.
- 17-12 (88): mano de dibujo animado + vista subjetiva: «Así está mejor». Falla un poco: los dedos, el fondo, y el peine «es un poco raro, como desgastado» (las manchas de carey parecen desgaste) → peine liso y brillante, dedos mejor dibujados, fondo más limpio.
- 17-12 (88, revisión a fondo pedida por el usuario): en 01a, 01b, 02a, 02b, 03, 04a, 04b, 05, 07, 10a, 11g y 13b los nuestros quedaban ESCONDIDOS en la trinchera (2,2 m de hondo; la tabla está sobre el parapeto): solo asomaba el casco o nada. Regla: el arpista y el sargento, cuando tocan la tabla, van subidos al escalón + caja de munición (pies en la cara de arriba de la caja, caja apoyada en el suelo de verdad), y la cámara dentro de la trinchera a su altura.

### Vídeo 88 · bocetos v4 (17-12-2026)
- `boc/hoja88_v4.jpg` (40 planos, `boc/bocetos88_v4/`).
- Peine y dedo: DIBUJO vectorial (fx `peineD` en `comp88.html`, k = púa, z = zoom): peine liso marrón brillante, VISTA SUBJETIVA (las manos «son las tuyas»), mano izquierda en puño agarrando el lomo, mano derecha de dibujo animado regordeta (puño + índice corto, pulgar encima, manga oliva), fondo de sacos y cielo muy desenfocado. Gustó la dirección («así está mejor»); los 3D `peine3`/`dedo3` ya no se usan.
- Trinchera: plataformas de cajas (`cajas()`, `PL_AR` 2 cajas → pies a 0,91; `PL_SG` 1 caja), cámaras dentro de la trinchera (`CAM_LADO` = sargento delante, arpista detrás). Planos rehechos con `redo()` al final de `planos88.py`.
- Comprobación automática de flotar: `FLOATCHK` en `comp88.html` + aviso «FLOTA?» en `boc88.js` (solo salen los kepis que vuelan, a propósito). Alturas medidas: suelo 0, pasarela 0,15 en z≈0, escalón 0,56 en z -0,9..-0,5 (debajo de la tabla).
- Siguiente: clip de prueba 8–10 s con subtítulos.

### Vídeo 88 · vídeo completo (17-12-2026, «termina tú todo; ponles fusiles o armas a los enemigos cuando van»)
- Enemigos: cargan con FUSIL (posturas `ASALTO` cruzado, `BAYONETA` por delante, `ALTO` en alto; `ps 1.3`, `pr` gira el fusil respecto al antebrazo). Con `ps .55` el fusil no se veía (RECARGA de los nuestros también arreglado).
- `three/alinear88.py`: tiempos por palabra (pausas de la voz original → voz recortada) → `audio/words88.json`. Voz 64,9 s, vídeo 66,0 s.
- `three/video88.py`: línea de tiempo (SEG: plano, comienzo, viaje). Cámara viaja entre planos (arco si es lejos, desenfoque a mitad). 2 CORTES: 31,2 s (prismáticos → recarga) y 36,9 s («Verás»). Peine entra y sale con fundido. Animado: cañones volando, martillazos, golpe del sargento, clongs, risas, enemigos corriendo, dedo púa a púa, 25 disparos en 1,05 s (fogon por fotograma), sargento despedido, dominó con kepis, bocas con la voz.
- `three/audio88.py` (música A del 82 + efectos; glissando de arpa + 25 tiros) y `three/montar88.sh` (subs85 blancos, tres archivos y clip del efecto).
- Render: `python3 video88.py frames > WS/frames88.json; WS=$WS FR=frames88.json OUTD=frames node render88.js full 4` (≈30 min en la nube, 4 CPU); luego `bash montar88.sh $WS`.
- 17-12-2026 · VÍDEO ENTREGADO PARA REVISAR (v1): `proyectos/88_arpista/video/` → `88_arpista_VER.mp4`, `88_arpista_SUBIR.mp4`, `88_efecto_especial_clip.mp4` (54,0–60,5 s). El completo (105 MB) NO se sube a GitHub (se rehace con `montar88.sh` tras el render).
  COMPROBADOR: 0 errores automáticos (arreglados: temblor que daba fotograma «roto», prismáticos >2 s, destellos de pantalla entera que contaban como cortes, fundido del peine corto). Queda solo la revisión A MANO: falta que el usuario apruebe el clip del efecto.
  Cambios v2 tras revisar: enemigos del «blanco de los ojos» más lejos (cabezas cortadas), cara del sargento manchada de humo en 13b (skin = lista de 4 colores, no un color suelto), cámara que sube 0,5 m en los viajes cortos (no atraviesa caras).
  Pendiente si el usuario pide: el sargento despedido (11g) se lee poco; los enemigos del dominó se ven pequeños.

### Vídeo 88 · v1 RECHAZADA (17-12-2026, usuario: «No me gusta nada… todo está muy mal»). Quejas y causa de cada una (para la v2):
1. «Los enemigos andan como si se tambalearan; tienen que ser pasos realistas hacia delante» → `corren()` en video88.py alterna DOS posturas fijas de piernas (CORRE_A/B) sin pasos intermedios. Arreglo: ciclo de carrera continuo como `walk2()` del 86 (pie de apoyo clavado, el cuerpo avanza lo mismo que la zancada, brazos y fusil acompasados).
2. «Los disparos no van coordinados con cuando caen los enemigos» → los 25 disparos (56,3–57,4 s) y el dominó (58–60 s) están en planos y tiempos distintos. Arreglo: cada enemigo cae cuando le llega la bala de SU cañón (disparo i + vuelo); trazadoras del cañón al enemigo; un plano donde se vean a la vez la tabla disparando y la fila cayendo.
3. «Al principio la cámara se mueve y el de gafas se teletransporta» → 01a/01b ponen al arpista en el centro de la tabla (FCc) y 01c en la manivela (FA). Arreglo: un solo sitio, o que ande de uno a otro.
4. «Clavar los cañones no se entiende, solo salen PNG de fusiles en el aire» → fx 2D `fusil`. Arreglo: cañones 3D que salen de la caja y entran en su hueco de la tabla uno a uno, martillo visible en su mano, golpe → el cañón queda clavado (la tabla se va llenando).
5. «Muchísimas escenas quietas sin que pase nada» → planos de 3–4 s con solo un acercamiento (02b, 03, 05, 06a, 06b, 10a, 13b). Regla: algo nuevo cada 2 s como mucho.
6. «La cámara se mueve mal» → viajes cortos con arco y desenfoque entre cada plano (tirones). Arreglo: menos planos y un camino de cámara continuo y suave (spline), sin barridos.
7. «Los compañeros cuando se ríen se mueven muy raro» → `lean ± 6·sin(14t)` (temblequeo). Arreglo: risa de verdad: echarse atrás, sacudidas cortas de hombros, mano a la barriga, señalarle.
8. «Cuando dice "gira la manivela" no se ve cómo la gira» → la manivela 3D está quieta. Arreglo: girar la manivela en three.js por fotograma y las manos del arpista siguiendo la bola en círculo.

### Vídeo 88 · v2 (18–21-12-2026): qué se mejoró y lecciones técnicas (para no repetir errores)
- Motor nuevo (comp88.html): `runW` = pies plantados en el MUNDO (zancada real, el cuerpo avanza lo mismo que el paso); `reach` = la mano va a un punto 3D (5 iteraciones midiendo la mano dibujada). Cañones 3D (`canon3`), manivela 3D que gira de verdad (`manivela3`, a = ángulo), cajón abierto (`cajon3`), martillo (`ACT.PROP.martillo`), trazadoras (`fx traz`).
- Disparos: cada tiro sale en el ángulo de la manivela θ=0,5π+2π(i+.3)/25; cada enemigo de la fila cae en TF[i]+(D+1,3)/FLY. Mantener FLY=80 (más lento descoordina).
- OCLUSIÓN: el muñeco es un plano vertical; su profundidad debe cambiar con la altura (RZ por fila). Con la profundidad del pie para todo el sprite, mirando desde arriba la tabla de DETRÁS le tapaba la cara.
- Cámara: si el objeto de la acción (tabla de cañones) está a la altura de la cabeza, desde detrás la cabeza lo tapa → cámara ALTA y de lado (≈[x+1.2, 5, 3]). En las claves Catmull, los puntos de mira deben estar a distancias parecidas (saltar de z 0 a z −18 hace que la cámara se vaya a mirar el suelo entre claves). El zoom «blanco de los ojos» con la cámara detrás del protagonista llena el plano con su cabeza: subir la cámara para que quede fuera.
- Atrezo: soltar el martillo cuando ya no se usa (a la manivela va con las manos).
- Render: NUNCA dos renders a la vez (el kernel mata procesos por memoria y quedan fotogramas viejos). Antes de montar, comprobar que no quedan `render88.js` vivos y que los .jpg son nuevos; render88 a veces se queda en bucle «447/447» con un worker colgado: matar y seguir. Script de prueba rápida: /tmp/ws88/tst.sh "t1 t2…" hoja.jpg; candidatos de cámara: three/cand88.py + cand.sh.
- Entregado: 88_arpista (completo, no se sube), _SUBIR, _VER y efecto especial (21-12). PENDIENTE: enemigos que aparecen de golpe ≈48 s; caídas descoordinadas; encuadres flojos 21, 28, 32, 44–46, 61–65 s; huecos >2 s en 19,8 y 29,1 s; COMPROBADOR; descripciones con el formato correcto (textos/publicar_88_arpista.txt NO vale).

## 22-12-2026 · VÍDEO 87 v3: rehecho desde cero en three.js
- Blender rechazado por el usuario para el 87 (poco protagonismo de los personajes). Versión vigente en `proyectos/87_bombas_rebote/v3/`; estado y uso en su `ESTADO.md`. Falta la voz.

- 22-12 (87): v3 RECHAZADA ENTERA por color, animación y diseño. Se rehace el aspecto en `proyectos/87_bombas_rebote/v4/`; primero un clip de prueba de 7 s, después el vídeo.

- 22-12 (87, sesión nueva «sigue con el 87 v4»): hecho el TRAMO 2 (10–25 s) y unido al 1 → `v4/87_tramos_1_2.mp4` (y `_VER`). Falta su visto bueno. Siguiente: «Verás» (lago, corte 1) → capitán en cubierta (corte 2), redes, rebotes, choque, EXPLOSIÓN (efecto especial: clip aparte) y final; y el MP3 de la voz. Detalle en `proyectos/87_bombas_rebote/ESTADO.md`.

- 22-12 (87): los 25 s gustaron («está bastante bien, pero mejora el pez»). Hechos el pez nuevo, el río y el barco con tripulación (camarero, marinero, vigía; petición del usuario) → `v4/87_tramos_1_4.mp4` y `_VER` (0–51,4 s), enviado; APROBADO («está bastante bien»). Siguiente: choque contra el costado y EXPLOSIÓN en clip aparte para aprobar → capitán en el agua → remate del copiloto → voz. Detalle en `ESTADO.md`. Sesión muy larga: seguir en una nueva con «sigue con el 87 v4».
- 22-12 (87): hecho el EFECTO ESPECIAL (choque, giro pegado al casco, explosión; 51,4–57,6 s) → `v4/87_efecto_explosion_VER.mp4`, enviado como clip aparte; el usuario dice «yo creo que se puede mejorar» → se rehace con más fuego, luz y capitán cerca. Siguiente: capitán en el agua buscando la taza → remate del copiloto → montar los 65 s → voz. Detalle en `ESTADO.md`.
- 22-12 (87): explosión v2 enviada (bola de fuego que crece bajo el agua, luz sobre el casco y el mar, hongo de fuego y humo, onda en el mar, capitán pasa cerca de la cámara; la espuma solo tapa unos 5 fotogramas). APROBADA («está bien»).
- 22-12 (87): VÍDEO ENTERO v4 montado sin voz (65,3 s): `v4/87_v4_completo.mp4` y `_VER`, enviado. Falta visto bueno del final (57,6–65,3 s) y el MP3 de la voz del usuario → `audio/voz87.mp3`.
- 22-12 (87): el usuario pidió «mejora bastante la escena de la piedra» → rehecha (24,8–31 s; `v4/clip87r.py`), enviada en clip aparte `v4/87_piedra_v2_VER.mp4` y metida en `87_v4_completo`. APROBADO todo el vídeo, piedra y final incluidos («está bien»). SOLO FALTA el MP3 de la voz → `audio/voz87.mp3`, alinear, renderizar, comprobador con `--pistas` y `--revision`, y los tres archivos.
- 22-12 (85): el usuario pidió «viendo todo lo nuevo quiero que mejores este vídeo por completo» → v16 EN MARCHA (plan en `proyectos/85_mina_bailarin/plan_v16.md`). Mismo guion, tiempos y subtítulos que la v15.
  - Hecho en código: efecto especial del ¡BUM! (`three/efecto85.py`), gancho que cae del cielo, planos más cercanos, letrero que brota de la arena, bandera del canal, soldados en los viajes de cámara, el comandante cae en su escotilla, baño sin cabezas cortadas, final con 4 hongos y los sentados grandes. `three/pistas85.py` para el comprobador.
  - Clip del efecto enviado al usuario (`render/v16/85_efecto_BUM.mp4`): PENDIENTE de que diga si le gusta.
  - v16 ENTREGADA AL USUARIO (22-12, sin voz): `render/v16/85_bailarin_v16{,_VER,_SUBIR}.mp4` (el completo no está en GitHub por tamaño; _VER, _SUBIR y el clip sí). Comprobador: 0 errores de imagen/sonido; queda 1 error «A MANO» por 4 puntos sin cumplir: voz de los diálogos, voz del final, visto bueno del clip del BUM y revisión fotograma a fotograma a tamaño real (hecha solo en muestra: 1 de cada 9-10 en hojas + detector de saltos `three/saltos.py` en los 1910). Detalle en `render/comprobador_v16/revision_hecha.txt`.
  - Observación sin tocar: en la última frase el subtítulo tapa parte de las caras de los sentados.
  - 22-12: el usuario ve la v16: «la primera escena es muy mala, no me gusta» y pide el guion de ElevenLabs (dado: `guion85_ELEVENLABS.txt`, sin cambios). Escena 1 REHECHA (v17: mina enorme a ras de suelo, el sij y el gordito gritan y huyen, 2 golpes, cámara pegada a la mina en «mina»; en `video85.py` `huyen`, `PISA`, `T_CLIC`). Solo cambian los fotogramas 0–170; el resto de la v16 no se toca. Clip `render/v17/85_escena1_v17.mp4` enviado, PENDIENTE de su visto bueno.
  - 22-12 (tarde): el usuario manda el MP3 de ElevenLabs (`audio/voz85_elevenlabs_v17.mp3`, 69,8 s). Alineado: `audio/voz85.wav` (silencios largos recortados con `pausas85.py`, 67,4 s), `words85.json`, `durs.txt`, `boom.txt` (BOOM1 BOOM2). Vídeo de 68,56 s = 2056 fotogramas. Escenas cuadradas con la voz (2.º salto en «mina», pisadas, tanque de juguete en «como un tanque», ¡BUM! final). RENDER COMPLETO v17 CON VOZ en marcha en la nube; después `three/montar17.sh`, comprobador y los 3 archivos en `render/v17/`.
  - **ENTREGADA v17 CON VOZ (22-12)**: `render/v17/85_bailarin_v17_VER.mp4`, `_SUBIR.mp4` (34,5 MB) y completo (118 MB, no cabe en GitHub: se rehace con `three/render85.js` + `three/montar17.sh`). Comprobador: 0 errores de imagen y sonido; quedan 2 puntos a mano (visto bueno expreso del efecto ¡BUM! y revisión a tamaño real, hecha solo en parte). El aviso «tuctuctuc» de 27,5 s es la voz (música y efectos solos: sin pulsos, `three/tuc.py`).
  - **ENTREGADA v18 CON LA FRASE NUEVA (22-12)** (`render/v18/85_bailarin_v18_VER.mp4`, `_SUBIR.mp4` 34,5 MB; completo 122 MB solo enviado por el chat). Comprobador: 0 errores de imagen y sonido, 2 puntos a mano (visto bueno expreso del ¡BUM! y revisión a tamaño real parcial). FALTA: opinión del usuario: el usuario se quejó de que la respuesta («no peso lo suficiente») salía demasiado pronto. Frase 3 nueva: «Tranquilo, sargento… a mí no me hace nada… y salta a la siguiente» (`audio/frase3_elevenlabs_v18.mp3`, metida con `three/frase3.py`, pausas de ~0,3 s). Plano rehecho a ese ritmo (calma con la mano, tres pisotones, salta en «y salta»). 69,96 s = 2098 fotogramas, BOOM1 53,72 y BOOM2 65,76. Montaje: `three/montar18.sh`. No subir la v17.
  - Duda abierta: en la última frase el subtítulo tapa un poco a los sentados (no ha dicho nada). Si pide descripciones: `references/publishing.md`.
  - La voz de ElevenLabs la hace él: SIGUE FALTANDO el MP3.
- 22-12 (87): **ENTREGADO CON VOZ** (65,5 s): `proyectos/87_bombas_rebote/v4/87_v4_completo{_VER,_SUBIR}.mp4`. Voz de ElevenLabs con pausas recortadas, escenas ajustadas a sus palabras, efectos que se apartan de la voz, −14,6 LUFS. Comprobador 0 errores (informe y revisión en `checks/`). Pendiente: opinión del usuario; portada y descripciones si las pide.
- 22-12 (87): pidió «5 ideas más» antes de las descripciones → tanda 25 (`textos/ideas_2026-12-22_guerras_inventos_tanda25.txt`): cañón en camello, cohete con hilo, bomba con nariz, puercoespín, puente con pico. Esperando elección. Portada y descripciones del 87 pendientes.
- 22-12 (87): pidió 20 más y un top → `textos/ideas_2026-12-22_guerras_inventos_tanda26_TOP25.txt` (1.º pistola en el casco, 2.º flecha con silbato, 3.º cañón en camello). Esperando elección.
- 22-12 (87): GUARDÓ la pistola en el casco → `textos/ideas_2026-12-22_guerras_inventos_GUARDADAS.txt`. Pidió 10 más con mejor gancho → `textos/ideas_2026-12-22_guerras_inventos_tanda27.txt` (recomendada la Vespa con cañón). Esperando elección.
- 22-12 (87): tanda 27 (Vespa con cañón, escalera de bomberos…) «Son malas. Más rebuscadas» → `textos/ideas_2026-12-22_guerras_inventos_tanda28_sabotaje.txt` (8; recomendada: dispara a su propia hélice). Esperando elección.
- 22-12 (87): tanda 28 «No son inventos» → `textos/ideas_2026-12-22_guerras_inventos_tanda29_aparatos.txt` (7 aparatos; recomendada: el fusil traidor). Esperando elección.
- 22-12 (87): GUARDÓ el fusil traidor y el guante pistola (en `ideas_2026-12-22_guerras_inventos_GUARDADAS.txt`). Para él un INVENTO es «lo de la bomba que gira» (87). Pidió 5 así → `textos/ideas_2026-12-22_guerras_inventos_tanda30_truco_fisico.txt` (recomendada: el avión con anillo). Esperando elección.
- 22-12 (87): quiere ideas DE TODO TIPO (no solo aparatos ni trucos físicos), como 80, 82, 86, 87 y 88 → `textos/ideas_2026-12-22_guerras_tanda31_variadas.txt` (8; recomendada: la diana en el pecho). Esperando elección.
- 22-12 (87): tanda 31 «No me gustan nada». Analizadas las 12 guardadas: patrón = UN soldado + SU arma + UNA cosa rara que le hace al arma → `textos/ideas_2026-12-22_guerras_tanda32_un_arma.txt` (3; recomendada: la escopeta aplastada). Esperando respuesta.
- 22-12 (87): GUARDÓ la escopeta aplastada («la única normal»). Pidió 3 muy rebuscadas y visuales → `textos/ideas_2026-12-22_guerras_tanda33_rebuscadas.txt` (recomendada: el arco de pies). Esperando elección.
- 22-12 (87): tanda 33 rechazada («no es lo que busco»). Preguntado qué tipo quiere antes de pensar más.
- 22-12 (87): respondió: quiere historias como el TITIRITERO o el DORMILÓN, con intriga por saber qué pasa después → `textos/ideas_2026-12-22_guerras_tanda34_historias.txt` (3: el payaso, el descalzo, el de los cascos; recomendada: el payaso). Esperando elección.
- 22-12 (87): tanda 34 «eso no son inventos» → `textos/ideas_2026-12-22_guerras_tanda35_inventos_con_historia.txt` (3 inventos contados como historia; recomendada: la araña). Esperando elección.
- 22-12 (87): tanda 35 (araña, sexta bala, mina con correa) «Nah. Es que no». Pidió la lista de guardadas: 12 sin hacer.
- 22-12: el usuario eligió la ESCOPETA APLASTADA («Haz la 4») → vídeo 89 «el pato», guion v1 en `textos/guion_89_pato.txt` (pendiente del sí). Después: bocetos → clip de prueba. Del 87 siguen pendientes portada y descripciones.
- 22-12 (89): sobre el guion v1, «Haz el guion bien» → v2 en `textos/guion_89_pato.txt` (sin palo ni muesca, con los ojos cerrados y un solo disparo). Pendiente del sí.
- 22-12 (89): guion v2 APROBADO («Si»). Bocetos en marcha: `proyectos/89_pato/` (selva y jardín en three.js, `selva89.js` + `hacer_scene89.py`; montar con `preparar_89.sh`). Reparto: TODO nuevo, el usuario pidió no copiar personajes.
- 22-12 (89): BOCETOS v1 hechos y enviados, pendientes del «sí» (36 planos en `proyectos/89_pato/boc/bocetos89_v1/`; 3 hojas `boc/hoja89_v1_1..3.jpg`). Planos en `three/planos89.py`; se renderizan con `preparar_89.sh [carpeta]` y luego `bash boc.sh salida [01a,14f]` (3 procesos, 1 min todos). Los personajes son carteles que miran siempre a cámara. En el vídeo real, mejorar: 01a (el casco que vuela se ve oscuro sobre las hojas) y 11b (que se vea la punta de la manguera aplastada). SIGUIENTE PASO: con el sí → clip de prueba de 8–10 s con subtítulos → clip del efecto (14a–14g) → vídeo sin voz → MP3 → final. Preguntar si se renderiza en su PC o en la nube. Del 87 siguen pendientes portada y descripciones.
- 22-12 (89): bocetos v1 APROBADOS («Si . Pero mejora las animaciones en general y la de la escopeta sobre todo»). En marcha: clip de prueba 8–10 s con subtítulos, en la nube (no hay PC conectado).
- 22-12 (89): CLIPS DE PRUEBA v1 hechos y enviados, PENDIENTES DEL «SÍ» del usuario: `proyectos/89_pato/video/89_prueba_v1.mp4` (10,7 s: martillazos, tiros, sargento) y `89_disparo_v1.mp4` (9,7 s: rama, ¡BUM!, dominó, clac-clac), con sus `_VER`. Sin voz, con subtítulos y sonido. Código: `three/prueba89.py` (A|B), `render89.js`, `audio_prueba89.py`, `montar_prueba89.sh`; `three/destellos.py carpeta` detecta cosas que aparecen un solo fotograma (pasarlo SIEMPRE). Lecciones: la escopeta delante del cuerpo (z del pato + .50) para que no se la coma, puños asomando por debajo; el fogonazo se ancla a la boca real del arma; extras fuera de plano hasta que entran corriendo. Por mejorar en el vídeo entero: el subtítulo pisa la cara del pato unas décimas (B 4,1–4,3 y 7,4–7,5 s). SIGUIENTE con el «sí»: vídeo completo sin voz (67 s, guion v2, mejorar 11b), luego MP3 y final. Del 87 siguen pendientes portada y descripciones.
- 22-12 (89): el usuario vio los clips v1 y NO están aprobados: «El martillo está raro. La animación de cuando vean los enemigos es rara y algo descoordinada». SIGUIENTE (en otro chat): clips v2 con el plan de `proyectos/89_pato/ARREGLOS_v2.md` (qué falla, cómo tiene que ser y comandos), enviarlos y esperar su «sí» antes del vídeo completo.
- 22-12 (89): CLIPS v2 (martillo y enemigos rehechos). Qué cambia: (A) `maza(t)` en `three/prueba89.py`: maza de mango largo (`L`), a DOS manos, sube pesada por el lado, se cuelga por encima de la cabeza y cae en 4–5 fotogramas; cadera → torso → maza → cabeza; rebote; al mirar la punta y al llegar el sargento se queda apoyada en el suelo. El pato está 27 cm más a la izquierda (`PX`) y la cámara un poco más abierta para que quepa el arco. Puños por delante del mango (`punos`) y codos abiertos (`armK`) en `comp89.html`. (B) Orden: perdigones 4,5 s con la cámara ya quieta → raya del corte y silencio → ola de hojas `s.ola` (`selva89.js`) desde 5,05 s → cada enemigo estaba agachado y se sorprende cuando cae SU mata (`REAC`; el pequeño, el último) → barriga 7,06 → se miran 7,50 → dominó 7,96 en el sentido de la ola. El clip B pasa de 9,7 a 11,6 s: en la voz hará falta una pausa entre «de lado a lado» y «y caen los cinco». Subtítulo apagado (palabra «…») antes de que vuelva la cara del pato. `three/ver.sh TALLER A|B salida "20-40,60-90/2"` pinta solo esos fotogramas y saca la tira (1 min).
- 22-12 (89): clips v2 ENVIADOS, PENDIENTES DEL «SÍ»: `proyectos/89_pato/video/89_prueba_v2.mp4` (10,7 s) y `89_disparo_v2.mp4` (11,6 s), con sus `_VER`. Saltos y destellos: limpios. Comprobador: solo saltan «sin voz» (es a propósito) y la revisión a mano, que se rellena en el vídeo entero. Con el «sí» → vídeo completo sin voz (67 s, guion v2, mejorar 11b), luego MP3 y final. Del 87 siguen pendientes portada y descripciones.
- 22-12 (89): el usuario: «No me gusta el mote. Ponle herrero o algo así. Cambia el guion un poco para que encaje» → el vídeo pasa a llamarse «EL HERRERO». Guion v3 en `textos/guion_89_pato.txt` (cambian 4 frases), PENDIENTE del «sí». Los clips v2 siguen pendientes del «sí»; el subtítulo «El herrero escucha…» ya está cambiado en el código y saldrá en el vídeo completo. Rehacer 04, 05, 15a y 15b. No usar «pato» ni «cuac» en título, portada ni descripciones.
- 22-12 (89): «En vez de herraduras, espada» → la burla queda «Oye, herrero, ¿y la espada para cuándo?» (guion v3 corregido, sigue pendiente del «sí»).
- 22-12 (89): guion v3 y clips v2 APROBADOS («Si»). En marcha: vídeo completo sin voz (`three/video89.py`), en la nube.
- 22-12 (87): el usuario pidió el vídeo final y las descripciones → enviado `v4/87_v4_completo_SUBIR.mp4` y `textos/publicar_87_bomba_rebota.txt`. Falta solo la portada, si la pide.
- 24-12 (87): vuelve a pedir el vídeo y las descripciones («la bomba giratoria» = 87) → reenviado `v4/87_v4_completo_SUBIR.mp4` y el texto de `textos/publicar_87_bomba_rebota.txt`.
- **87 (la bomba que rebota): PUBLICADO por el usuario (lo dijo el 25-12-2026, «Ya lo publiqué»).** No volver a proponerlo para publicar. Faltan las visitas cuando las diga.
- 22-12 (89): vídeo completo sin voz EN RENDER: `three/video89.py` (68,9 s; 2 cortes: 37,25 y 45,05), `audio89.py`, `montar89.sh`, `pistas89.py`, `ver89.sh` (tiras). Si se cierra la sesión: `bash preparar_89.sh TALLER`, copiar `three/*` al taller, `python3 video89.py frames > frV.json`, `WS=TALLER FR=frV.json OUTD=fV node render89.js full 4` y `bash three/montar89.sh TALLER`. Idea nueva para «a lo ancho»: los perdigones salen a cámara lenta y rebobinan (es una explicación; el disparo de verdad es uno solo).
- 23-12: «Piensa 5 que sean muy muy buenas» → `textos/ideas_2026-12-23_guerras_tanda36.txt` (periscopio sin submarino, escudo blando, mosquete con tejado, fusil mentiroso, ametralladoras de escoba; recomendada: el periscopio). Esperando elección.
- 23-12: «Piensa 5 de tanques» → `textos/ideas_2026-12-23_guerras_tanda37_tanques.txt` (cañón a medio pintar, tanque de cemento, tanque felpudo, bala de plastilina, tanque de dos cabezas; recomendada: el cañón a medio pintar). Esperando elección.
- 23-12: GUARDÓ de los tanques el cañón a medio pintar («se puede hacer muy buena visualmente») y la bala de plastilina → `textos/ideas_2026-12-23_guerras_tanques_GUARDADAS.txt`. Pidió 5 más, rebuscadas, visuales y que enganchen hasta el final → `textos/ideas_2026-12-23_guerras_tanda38_tanques_visuales.txt` (tanque en llamas, motores de avión, casa que se acerca, tanque enterrado, tractores que rugen; recomendada: el tanque en llamas). Esperando elección.
- 23-12: GUARDÓ también el tanque con motores de avión (mismo archivo GUARDADAS de tanques). Preguntó cuál es la mejor de todas para hacer ahora: recomendado EL CAÑÓN A MEDIO PINTAR («el pintor»). Esperando su sí para el guion.


## Vídeo 90 (guerras): «EL CAÑÓN A MEDIO PINTAR» — ENTREGADO SIN VOZ, FALTA EL MP3 (23-12-2026)
- **Encargo:** tanquista que pinta de blanco medio cañón; el cazador de tanques dispara primero al del cañón largo. Pidió «hazlo entero, no preguntes». La voz de ElevenLabs la pasa él después: se entrega primero SIN VOZ (tiempos estimados) y al llegar el MP3 se resincroniza.
- **Guion:** `textos/guion_90_canon_medio_pintar.txt` (187 palabras, 68,6 s).
- **Proyecto:** `proyectos/90_canon_medio_pintar/` · `blender/tanques90.py` (tanques; F = pintor, S/V = cañón corto, H = cazador) · `three/video90.py` (línea de tiempo entera, todo cuelga de las frases FR) · `three/fx90.js` (brochazo de pintura = transición) · `three/audio90.py` · `three/montar90.sh TALLER` · `three/pistas90.py` (para el comprobador).
- **Rehacer el render:** `bash three/sync90.sh TALLER` (hace falta `TALLER/node_modules/three` y `page_q.html`), `python3 video90.py frames > frV.json`, `WS=TALLER FR=frV.json OUTD=fV node render90.js 4`, `bash montar90.sh TALLER`. El render va por tandas de 120 (si no, se come la memoria). Para pararlo: matar también a los hijos (`kill -9`), porque si no se reintentan solos y compiten.
- **Para meter la voz:** crear `three/words90.json` = {clave de frase: [[ini, fin, palabra], …]} con los tiempos reales; el vídeo y el sonido se recolocan solos.
- **Reglas del encargo:** explicación al 55 %; momento estrella = vista de prismáticos (cielo claro detrás del blanco); fuera de los prismáticos el cañón se ve largo; nadie atraviesa el tanque; no decir bandos (se quitó la estrella que traía el tanque del 83); motor sin ruido molesto; 2 cortes (entrar y salir de la cocina).
- **ESTADO (23-12-2026):** entregada la versión sin voz (`video/90_canon_medio_pintar_sinvoz_{VER,SUBIR}.mp4` y el completo, 85 MB) + clips `video/90_efecto_BUM.mp4` y `video/90_efecto_prismaticos.mp4`. Textos para publicar: `textos/publicar_90_canon_medio_pintar.txt`. Aún SIN opinión del usuario.
- **Comprobador:** 0 errores técnicos; quedan 6 puntos a mano pendientes (voz, escuchar el sonido, visto bueno del efecto): `revision_90_sinvoz.txt`.
- **TODO DE UNA VEZ:** `bash three/entrega90.sh TALLER revision_90_sinvoz.txt` (render de lo cambiado + montaje + pistas + comprobador + hojas). Render entero desde cero ≈ 15 min en la nube; los fotogramas se pierden al cerrar la sesión.
- **v2 (23-12-2026):** el usuario dijo que el fondo entero blanco detrás del tanque era raro → paisaje nuevo a ese lado (`campo90.js`, grupos `FO` colinas/pueblo y `NU` nubes; se escalan según la distancia de la cámara para que en los prismáticos solo haya nube detrás del cañón) y cielo azul al amanecer. Propuesto cambiar en la voz «contra el cielo» por «contra las nubes» (pendiente de lo que grabe).
- **v3 (23-12-2026):** queja «la escena que presenta al enemigo (segundo 11) tiene el fondo súper soso y parece que levita». Arreglado en `campo90.js` (loma llana bajo el tanque, tierra amontonada en las orugas, ladera con trigo, árboles y nubes: función `paisaje`), `suelo90.py` (misma altura, tocar SIEMPRE los dos), `tanque90.js` (escotilla con brocal: el cazador va metido dentro, en todo el vídeo) y `video90.py` (tres presas ardiendo detrás, `humo_col`; `YH` = 1,98). Clip suelto: `video/90_escena_cazador.mp4`. Pendiente de su opinión.
- **Siguiente paso:** cuando llegue el MP3 → sacar tiempos por palabra → `three/words90.json`, mezclar la voz en `audio90.py` (ahora solo música y efectos), `entrega90.sh`, y repasar los 6 puntos. Falta también la portada.
- **Arreglos hechos por el comprobador (sirven para otros):** en prismáticos, abrir el círculo hasta casi llenar la pantalla (r 830) para no tener media pantalla negra; el enemigo asoma por detrás de la loma en vez de aparecer; la cámara sigue al proyectil hasta que se ve dar; nada importante debajo del subtítulo (y ≈ 1460).
- 23-12: el fusil traidor «no la veo muy buena», pidió 10 mejores → `textos/ideas_2026-12-23_guerras_tanda39_diez.txt` (fusil atragantado, fusil arañado, soldado del globo, espada sin filo, fusil de tres metros, avión sin vuelta, armadura de papel, torpedo con cuerda, submarino con ruedas, avión encima de otro; recomendada: el fusil atragantado). Esperando elección.
- 23-12: tanda 39 (diez) «Son bastante malas y nada rebuscadas» → solo 2, con varias capas: `textos/ideas_2026-12-23_guerras_tanda40_rebuscadas.txt` (el que siempre falla, el casco con agujero; recomendada: la 1). Esperando elección.
- 23-12: pidió «100 más, ni una menos», rebuscadas y visuales → `textos/ideas_2026-12-23_guerras_tanda41_CIEN.md` (100 numeradas; 25 reales, 10 con base real, 14 leyendas, 51 inventadas; las 10 mejores van primero). Recomendada: la 1, «El mensaje en el árbol» (Sun Bin). Antes de cada guion, comprobar datos. Esperando elección.
- 23-12: las 10 primeras de la tanda 41 «Son malísimas». No hacer más listas hasta saber qué falla (ver quejas_usuario.md).
- 23-12: respondió qué falla: gancho flojo, poco espectaculares, y quiere INVENTOS que no siempre sean un truco físico → `textos/ideas_2026-12-23_guerras_tanda42_espectaculares.txt` (mano gigante, mar en llamas, órgano del tanque, rueda loca; recomendada: la mano gigante). Esperando elección.
- 23-12: sobre la 42, «no es algo ilógico que parezca una tontería y alguien se ría de él» → `textos/ideas_2026-12-23_guerras_tanda43_tonterias.txt` (bombardero de madera, puerto de cemento, cohete con hilo; recomendada: el bombardero de madera). Esperando elección.
- 23-12: pegó una lista de 40 inventos → analizada en `textos/ideas_2026-12-23_guerras_lista40_analisis.txt`; pasan el misil con palomas (recomendada) y la bomba de murciélagos. Esperando elección.
- 23-12: «La de las palomas ya la subí» (PUBLICADA: misil con palomas). Pidió otras con esa idea y nuestro estilo → `textos/ideas_2026-12-23_guerras_tanda44_bichos.txt` (bomba con gallinas, gaviotas y periscopio, zorros que brillan, fusil de la araña; recomendada: las gallinas). Esperando elección.
- 23-12: tanda 44 → «Que no tengan animales que ver» → `textos/ideas_2026-12-23_guerras_tanda45_ridiculas.txt` (los calzoncillos con picapica, el perfume, el bigote; recomendada: los calzoncillos). Esperando elección.
- 23-12: preguntó si no me gustaban 7 de la lista (rayas, periscopio, barcos trampa, fuego griego, murciélagos, cerdos, cañones de madera) → me quedo con el barco trampa: `textos/ideas_2026-12-23_guerras_barco_trampa.txt`. Compite con los calzoncillos (tanda 45). Esperando elección.
- 23-12: «¿La de las bicis?» → `textos/ideas_2026-12-23_guerras_bicicletas.txt` (cien bicis sin goma que suenan a tanques; recomendada por delante de la abuela y los calzoncillos). Esperando elección.
- 23-12: «Ya no se me ocurre qué decirte para que me des ideas que me llamen la atención y no tan aburridas» → `textos/ideas_2026-12-23_guerras_tanda46_encerrados.txt` (la pared, el puente, el ala; recomendada: la pared). Esperando elección.
- 23-12: visitas nuevas → tanda 47 (`textos/ideas_2026-12-23_guerras_tanda47_francotirador.txt`): el barbero, el feriante, el topo; recomendada: el barbero. Esperando elección.

## Vídeo 91 (guerras): «EL BARBERO» — GUION v1 y CLIP ANIME HECHOS (23-12-2026)

**Estado 91 (23-12, tarde): CLIP DEL MOMENTO ANIME HECHO** → `proyectos/91_barbero/clip/91_clip_anime.mp4` (14,4 s, con sonido y subtítulos, sin voz). Falta la opinión del usuario; después, el vídeo entero sin voz con el mismo decorado.
- **Clip anime v2 (23-12):** el v1 NO gustó («cuando mueve la cabeza está muy bug»). Rehecho: cabeza siempre entera (frente o espaldas), la bala llega de frente desde el molino, cuello que se dobla con el cuerpo, giro de peonza (`ch.giro`), poste centrado. Enviado; falta su opinión antes de hacer el vídeo entero sin voz.
- **Clip anime v3 (23-12):** el v2 tampoco gustó (cuerda que no se ve, enemigo sin fusil en las manos, giros). Rehecho: cuerda gorda enrollada en el puño + tirón + primer plano del gatillo; francotirador con el fusil agarrado (`arma`); fuera el giro del sillón y el poste cortado, ahora el sillón patina (`SL(T)`). FX nuevos: `soga`, `gatillo2`; marcas `MARCAXY` (ax, mano, boca, lente). **APROBADO por el usuario («Así está bien»): no tocarlo.** Siguiente: vídeo entero SIN VOZ (en marcha).
- **VÍDEO ENTERO SIN VOZ HECHO (23-12, 69,8 s)** → `proyectos/91_barbero/video/91_barbero_sin_voz_v3_SUBIR.mp4` y `_v3_VER.mp4` (los que no llevan v3 son los viejos) (el completo, 90 MB, no cabe en GitHub: `bash three/montar91.sh TALLER` lo rehace). Falta la opinión del usuario; después, MP3 de ElevenLabs (guion en `textos/guion_91_barbero.txt`) y final.
  - Render: `python3 video91.py frames > fV.json; WS=$PWD FR=fV.json OUTD=fV node render91.js full 4` (solo repinta lo que cambia; NO lanzar dos a la vez). El clip aprobado va dentro sin tocar (fotogramas 1503–1934, idénticos).
  - Acción añadida para que no quede parado: cámara que recorre el cañón hasta el molino, bala desviada con la navaja, bala que vuela la borla del gorro, zoom a través de la mira (máx. 1,2 s en negro), navajazo final a la patilla.
  - **v2 (23-12):** «los primeros 10 segundos está muy mal, no se aprecia lo que hace» → 0–11 s rehechos: de espaldas atándose el fusil con tres vueltas de soga y tirón, vuelo por el cañón, espuma y navaja de frente con la soga puesta (`laz`), toallazo solo con el sargento. Del segundo 18 en adelante no cambia nada.
  - **v3 (23-12):** «no se entiende que se está atando una cuerda» → 0–2,4 s: `atar()` en `video91.py` + efecto `atar` en `fx91b.js` (soga en unidades del dibujo, lazada gigante con las manos y tirón); fuera el sargento y los frascos de ese plano; soga de delante del mismo dorado.
  - **v3 APROBADA por el usuario (23-12, «Así está bien»).** No tocar los planos. Falta solo: MP3 de ElevenLabs → ajustar los tiempos a la voz (`WORDS` en `video91.py`; modelo de alineado en `86_dormilon/three/alinear86.py`), renderizar, montar y entregar el final. El clip anime (50,1–64,5 s) tampoco se toca.
  - Comprobador con `pistas91.py`: lo que queda son avisos del clip aprobado y transiciones buscadas. La revisión a mano se cierra con la voz puesta.
  - Para la voz: los tiempos salen de `tw()/ult()` en `video91.py`; falta que lea los tiempos reales de la voz (variable `AL`, `voz91.json`, con `86_dormilon/three/alinear86.py`).
- Todo en `proyectos/91_barbero/three/`: `escenario91.js` (barbería, campo y molino, sin Blender) · `scene91.js` · `chars91_2d.js` (barbero, sargento de patillas, francotirador; espuma en 3 estados; `nu` = giro de cabeza continuo cara↔nuca) · `fx91.js` (alas de fuego, onda, masa/espuma, líneas manga, destello, espejo con reflejo real, fotograma de impacto) · `anim91.py` (tiempos, cámara y estados del clip) · `audio_clip91.py`.
- Cómo: `bash sync.sh TALLER`; fotos sueltas `bash ver.sh TALLER "1.2,3.4" hoja.jpg`; render `python3 anim91.py frames > fc.json; WS=$PWD FR=fc.json OUTD=fC node render91.js full 4`; montar `bash montar_clip91.sh TALLER`.
- OJO: `render91.js` ya no usa capturas de pantalla (se colgaban y dejaban el render parado); lee el lienzo directamente y corta si un fotograma tarda más de 90 s.

- Elegido por el usuario: «Bueno, hazlo, va. Hazlo muy animado, con una animación especial que parezca de anime; cuando digo anime me refiero a una acción súper emocionante. Muchos efectos especiales».
- Todo en `textos/guion_91_barbero.txt`: guion para ElevenLabs, sitio nuevo (barbería en ruinas con sillón que gira), reparto nuevo, planos y el MOMENTO ANIME capa a capa (la bala enemiga le afeita la otra media cara; el disparo hace girar el sillón; la cámara va con la bala hasta el molino).
- Motor y método: como el 86 (Blender → GLB → three.js + personajes 2D). Carpeta por crear: `proyectos/91_barbero/`.
- SIGUIENTE: bocetos (con 3 del momento anime) → clip del momento anime con sonido y subtítulos, que lo vea el usuario → vídeo entero sin voz → MP3 → final. Render en la nube.
- 23-12 (85): el usuario pidió el vídeo y las descripciones («el vídeo de las minas») → enviados la v18 (`render/v18/85_bailarin_v18_SUBIR.mp4`) y `textos/publicar_85_mina_bailarin.txt`. Falta solo la portada, si la pide.
- 23-12 (85): portada = fotograma del segundo 0,2 de la v18 (él saltando, los dos asustados, la mina a la vista); PNG con y sin subtítulo en `render/v18/`.
- 23-12 (89): el usuario ve el vídeo completo sin voz: «Continúa con el vídeo de la escopeta. Lo veo generalmente muy parado» → v2 EN MARCHA con mucha más acción (cuerpo, secundarios, cámara y efectos) en todo el vídeo.
  - **Estado de la v2 (23-12, tarde):** acción nueva hecha en `proyectos/89_pato/three/vida89.py` (capa encima de `video89.py`: botes del topo con el casco saltando, carreras al fondo, el sargento se cae y sale disparado, coco en la cabeza, la espada se le escapa y se clava, balas rozando y todos al suelo, correr en el sitio, la ola en el jardín, manguera sacudida, clac-clac + cámara lenta con todos en el aire, sargento hinchado con la CARA roja, bolos con gorros al aire, celebración, empujones en la cola, maza lanzada y cazada). Sonidos en `audio89.py`. `quieto.py frV.json` mide por segundo quién está parado. Falta: render completo → `cadena.sh` (montar + comprobador) → revisar → entregar. Los fotogramas están solo en la nube.
  - **v2 TERMINADA Y ENTREGADA SIN VOZ (23-12):** render, montaje, 9 hojas y tiras vistas. Arreglado al final: chispazos sobre la cara (8,1 s) y el sombrero (1,45 s) del herrero, y encuadres abiertos en 13,6–15 · 17,8–20,4 · 32,2–33,7 · 62–63,5 s (nadie cortado). Comprobador: solo quedan los 4 puntos que dependen de la voz (`revision_89_sinvoz.txt`). PENDIENTE: que el usuario diga si le gusta y mande el MP3 de voz → medir palabras, ajustar `WORDS`/tiempos y las acciones de `vida89.py`, volver a pintar, montar y entregar. Vídeos: `proyectos/89_pato/video/89_herrero_sinvoz_VER.mp4` y `_SUBIR.mp4` (el completo no está en GitHub, solo en el chat). Los fotogramas pintados se pierden al cerrar la sesión: volver a pintarlo entero son ≈45 min.

## Vídeo 92 (guerras): «EL LAVANDERO» — VÍDEO ENTERO SIN VOZ HECHO (23-12-2026)
- El usuario pidió «100 más buenísimas ampliando a todo tipo de guerras. De las 100 haz el vídeo completo de la mejor idea. No hagas preguntas» → tanda 48 (`textos/ideas_2026-12-23_guerras_tanda48_CIEN_todas_las_guerras.md`) y elegida la 1, «La colada en la muralla».
- **Archivos:** `proyectos/92_lavandero/video/`: `_VER.mp4`, `_SUBIR.mp4` (36 MB), `92_clip_momento_especial.mp4` (44,7–57,3 s) y `portada_92.jpg`. El completo (95 MB) no se sube: `bash three/montar92.sh TALLER` lo rehace. Dura 69,7 s. Guion para ElevenLabs: `textos/guion_92_lavandero.txt`. Textos: `textos/publicar_92_lavandero.txt`.
- **Falta:** la opinión del usuario (también del clip especial) y el MP3 de la voz. Con la voz: sacar tiempos por palabra → `three/voz92.json` (`[[ini, fin, palabra, línea 0-18]…]`; `video92.py` ya lo lee solo), mezclar la voz en `audio92.py`, repintar y montar.
- **Comprobador:** 0 errores técnicos; quedan 3 puntos de la revisión a mano sin marcar a propósito (`revision_92_sinvoz.txt`): entonación de la voz, clip aprobado y sonido escuchado de oído (solo medido). El aviso de «subtítulo de color» en 69,1 s es falso: ahí ya no hay subtítulo.
- **Cómo se hace:** `three/sync.sh TALLER` · fotos sueltas `three/ver.sh TALLER "1.2,3.4" hoja.jpg 6` · render en el taller: `python3 video92.py frames > fV.json; WS=$PWD FR=fV.json OUTD=fV node render92.js full 4` (solo repinta lo que cambia; ~2 fotogramas/s).
- **Piezas nuevas que sirven para otros:** telas que ondean, se hinchan y guardan flechas clavadas (`extra92.js`), ejército de 500 con poses, nubes de flechas, castillo entero por dentro y por fuera (`escenario92.js`), y `suaviza()` en `video92.py` (inercia automática: ningún cambio de postura en un solo fotograma; quita los tirones de manos y cabezas). En `fx91.js` la sacudida ya no acaba con un salto de zoom (parámetro `am`).
- **Correcciones del usuario al 92 (23-12):** «La escena del balón mejórala y la cara del lavandero naranja y no la quiero así» → v2: (1) lavandero con cejas, ojos y boca en tinta oscura (`brow: '#2a1c14'` en `chars92_2d.js`; ese color pinta TODA la cara) y pelo castaño; (2) escena del balón rehecha: niño de frente y grande dando toques, chut de lado contra la pared (grieta, polvo, el balón se aplasta y le rebota en la cabeza), volea con rabia y la sábana se hincha como una vela, lo frena y cae. Patio nuevo en `escenario92.js`; telas del patio giradas con `TR` en `extra92.js`; `s.esc` aplasta el balón.
- **92 v2 ENTREGADA (23-12):** mismos nombres de archivo en `video/`, más `92_clip_balon.mp4` (37,0–44,8 s). Comprobador igual que la v1 (solo los 3 puntos a mano pendientes). Falta su opinión de la v2 y el MP3. Si el render se queda en «worker reintenta: Target crashed», parar ese proceso y relanzar: solo pinta lo que falta.
- **92 v2: el usuario dice «Está bien así» (23-12).** Aprobado el vídeo sin voz; solo falta el MP3 de ElevenLabs para montar la versión final.
- **92 CON VOZ (26-12-2026):** el usuario pidió el vídeo terminado «para antes de las 5» y mandó el MP3 (`92_lavandero/audio/voz92_original.mp3`, 72,6 s). La voz se coloca frase a frase sobre los tiempos ya pintados, sin repintar: `three/encaja92.py VOZ.mp3 TALLER` (máx. +7 % de velocidad, peor desfase 0,27 s) → `three/final92.sh TALLER` (subtítulos con la voz, mezcla y tres archivos `92_lavandero_con_voz*`). Método útil para el resto de vídeos sin voz. Enviada a las 16:42 una versión rápida con las imágenes ya aprobadas; la definitiva lleva los ojos v6 (pintándose; si se pierde: `personajes92.sh TALLER` → render → `encaja92.py` → `final92.sh`).
- **92 definitivo (26-12-2026, 17:05):** `92_lavandero/video/92_lavandero_con_voz_{SUBIR,VER}.mp4`, con ojos v6 y subtítulos de la voz. Comprobador: 0 fallos técnicos; la lista a mano sin rellenar. El usuario preguntó «¿Por qué estás renderizando el lavandero?»: el repintado con ojos nuevos NO lo había pedido. Con un vídeo terminado y con prisa, entregar y PREGUNTAR antes de repintar.
- **26-12-2026, otra vez «Más originales»:** tanda 69 en `references/ideas_guardadas.md` (Toby, Sobra un preso, El alcalde); recomendada «Toby» como segundo vídeo. El 102 «La frontera» sigue elegido; falta su OK y si acepta fundidos cortos.
- **26-12-2026, «Las originales» y luego «Más originales»:** se le enseñaron las nueve guardadas y pidió más → tanda 68 en `references/ideas_guardadas.md` (El paquete, El banco a trozos, La multa); recomendada «El paquete» como segundo vídeo. El 102 «La frontera» sigue elegido; falta su OK y si acepta fundidos cortos.
- **26-12-2026: tanda 66 RECHAZADA por salirse del tema** (robos, bombas, guerras, secuestros). Tanda 67 en `references/ideas_guardadas.md`: El ladrón que deja un euro (recomendada para ser el segundo vídeo), El sastre, La bomba del salón. El 102 «La frontera» sigue elegido; falta su OK y si acepta fundidos cortos.
- **26-12-2026, después:** de «La abuela» dice «no está mal pero quiero una mucho mejor. Piensa 3 más» → tanda 65 en `references/ideas_guardadas.md` (La cola, La casa que no existe, La playa); recomendada «La cola» como segundo vídeo (103). El 102 «La frontera» sigue elegido. Falta: que elija, su OK y si acepta fundidos cortos.
- **SIGUIENTE (26-12-2026): 102 «La frontera» (elegida) y 103 «La abuela que hace punto» (propuesta).** El usuario: «primero piensa otra más y cuando te diga el ok crea los dos vídeos». Guiones borrador en `textos/guion_102_*` y `guion_103_*`; análisis de cámara a copiar en `references/camara_rickscasa.md`. NO empezar los vídeos sin su OK; preguntado también si acepta fundidos cortos (cambia la regla de máximo 2 cortes).
- **⭐ ESTILO QUE BUSCA (26-12-2026):** «Analiza esta idea. Es muy buena esta. Este estilo busco» (RicksClips, el ladrón que solo mueve los muebles). Análisis y molde «La rareza de cada noche» en `references/guion_estilo_absurdo.md`; 3 ideas en `references/ideas_guardadas.md`, tanda 64; recomendada «La frontera». Espera que elija.
- **Tanda 62 (10 ideas) RECHAZADA (26-12-2026): «No son originales ni entretienen».** Tanda 63 con misterio (3 ideas) en `references/ideas_guardadas.md`; recomendada «El ladrón de un zapato». Espera que elija.
- **101 «El tren que no se movía»:** guion borrador 1 en `textos/guion_101_tren_BORRADOR.txt`, escrito con el molde nuevo `references/guion_estilo_absurdo.md` (vídeo de referencia del usuario). Enseñado el 26-12-2026; ESPERA SU «SÍ». No empezar el vídeo antes.
- **IDEAS GUARDADAS (26-12-2026):** 9 originales (las 5 de la tanda 61 y 4 nuevas) en `.claude/skills/archivoraro/references/ideas_guardadas.md`, ordenadas. El usuario quiere que se tengan en cuenta cada vez que pregunte cuál es la mejor. Primera: «El tren que no se movía».
- **ESTILO NUEVO (26-12-2026):** el usuario quiere probar «atentados terroristas, bombas, atracos o cosas de este estilo». Queda levantado el veto antiguo a los robos. 6 ideas en `textos/ideas_2026-12-26_atracos_bombas_tanda60.txt`, recomendada «Veinte ladrones iguales»; espera que elija. **DESPUÉS pidió «originalidad pura», ideas que no le dé a todo el mundo y que no haya hecho otro canal en español**: nada de casos reales conocidos. 5 inventadas en `textos/ideas_2026-12-26_originales_tanda61.txt`; recomendada «El tren que no se movía»; espera que elija.
- **85 (la mina del bailarín, la que revienta el tanque): PUBLICADO por el usuario (23-12-2026, «He publicado el de las minas tanque»).** No volver a proponerlo como idea. Falta apuntar las visitas cuando las diga.
- **84 (heladero), 86 (dormilón), 87 (bomba que gira y rebota) y 88 (arpista): PUBLICADOS por el usuario (lo dijo el 26-12-2026, molesto porque se los propuse para publicar: «ya están todos subidos y lo sabes»).** Con el 80, 82, 85 y 91, está subido TODO lo que tiene voz. Sin publicar: 89, 90 y 92 a 99, todos a falta de su voz. Recomendado el 26-12 para grabar primero: el 92 (el único que aprobó sin voz con «Está bien así»); al meter la voz, pasarle los ojos v6. REGLA: cuando pida el vídeo y las descripciones para publicar, apuntar aquí que lo va a subir; no recomendar publicar nada sin mirar esta lista.
- 23-12: la idea 2 de la tanda 48, «La muralla y la manguera» (Suez 1973): «Vaya mierda de idea». RECHAZADA, no volver a proponerla. No dijo por qué. Le propongo en su lugar la 3, «El charco del francotirador». Esperando respuesta.
- 23-12: «Piensa uno como el de el lavandero en esa época» → UNA idea: «El pescador de la muralla» (`textos/ideas_2026-12-23_guerras_tanda49_pescador_muralla.txt`): pesca el ariete enemigo con un ancla. Esperando respuesta. Señal: el tipo «lavandero» (tarea de casa absurda en pleno asedio) le gusta.
- 23-12: «Piensa 100 más y de todas las ideas q has pegado hasta ahora dime cuál harías ahora» → tanda 50 (`textos/ideas_2026-12-23_guerras_tanda50_CIEN_tipo_lavandero.md`, 100 del tipo «lavandero», sin animales). RECOMENDADA entre todas: la 1, «El castillo sin puerta» (el ariete no encuentra puerta, cruza el castillo engrasado y sale volando por detrás). Reutiliza castillo y personajes del 92. Esperando respuesta.
- 23-12: preguntó qué vídeo haría ahora; «El castillo sin puerta» → «No es buena. Más rebuscada e interesante» (RECHAZADA, no volver a proponerla). Le propongo «El enterrador» (`textos/ideas_2026-12-23_guerras_tanda51_enterrador.txt`): cava una tumba cada noche sin que haya muerto nadie, para esconder la tierra de un túnel. Esperando respuesta.
- **93 «EL ENTERRADOR», v5 sin voz (24/25-12-2026)**: tras «Está muy mal todo… cuando baja las escaleras, la explosión… y lo de la playa también» se rehízo la ACCIÓN: playa (el crío se hunde al cavar, el montón crece a golpes, llega el socorrista, clava la cruz saltando desde el montón), bajada de espaldas por los peldaños y resbalón por los largueros con chispas, viaje en vagoneta-ataúd visto desde DENTRO de la galería, cámara de la pólvora, mecha hasta el barril final, y explosión en el mismo sitio sin cambiar de plano (la loma sale entera, se parte en tres; el general flota cazando el vino y cae). También los cañonazos (12,5–13,6 s): la cámara va con el obús y cae donde el enterrador. Piezas 3D nuevas en `three/accion93.js`; fuego y humo dibujados con borde: `bolas()` y `MASA` en `video93.py`. ESTA es la buena (sustituye a la v4). ENTREGADA el 25-12; comprobador sin fallos automáticos (quedan a mano: voz, sonido y su visto bueno). Clip nuevo: 40,5–62,5 s (playa, túnel, explosión, caída). Falta: su opinión y el MP3.
- **93 «EL ENTERRADOR», v4 sin voz entregada (24-12-2026)**: la v2 tenía «demasiados» detalles; en la v3 quedan pocos y grandes (punto medio); en la v4 el contorno del escenario es fino y de color (`inkDe` en `three/scene93.js`), negro solo en los personajes. ESTA es la buena. Cómo se hizo la v2: tras la queja «tiene poquísimos detalles el vídeo entero»: `three/detalles93.js` (decorado extra, se llama desde `escenario93.js`), `vida()` en `video93.py` (aviones, molino, artilleros, llorón, bañistas) y sonidos en `audio93.py`. Historia, planos y tiempos iguales. Falta: opinión del usuario y su MP3 → alinear (modelo `86_dormilon/three/alinear86.py`) y final. Rehacer: `sync.sh` → `video93.py frames` → `render93.js full 4` (≈35 min; repetir hasta `FULL_OK`, a veces deja fotogramas sin hacer) → `montar93.sh`.
- 23-12: «Haz esta» → **93 · EL ENTERRADOR: guion v1 HECHO** (`textos/guion_93_enterrador.txt`; texto para ElevenLabs, lógica, planos y momento especial). Base real comprobada: Messines 1917, 19 minas; lo de las tumbas falsas es inventado. **Guion APROBADO («Hazlo», 23-12).** Decorado, reparto (12 personajes nuevos) y **14 BOCETOS HECHOS y enviados (23-12), pendientes de su opinión**: `proyectos/93_enterrador/bocetos/`.
  - **24-12: VÍDEO ENTERO SIN VOZ HECHO y entregado (69,7 s, 2 cortes, con sonido y subtítulos) + clip del momento especial**: `proyectos/93_enterrador/video/`. PENDIENTE: su opinión y el MP3 de ElevenLabs (texto en `textos/guion_93_enterrador.txt`). Con el MP3: alinear como en `86_dormilon/three/alinear86.py`, cambiar duraciones de `LINES` en `video93.py` por las reales y repintar. Comprobador sin fallos de imagen ni saltos; queda sin marcar lo que depende de la voz, del oído y de su visto bueno.
  - Rehacer: `cd three; bash sync.sh TALLER`; en TALLER `python3 video93.py frames > fV.json; WS=$PWD FR=fV.json OUTD=fV node render93.js full 4` (≈25 min entero; solo repinta lo cambiado; si solo cambia un .js, borrar los `.h` afectados); `bash montar93.sh TALLER`; `python3 pistas93.py TALLER/fV.json > p.json` y comprobador con `--pistas`.
  - Código en `proyectos/93_enterrador/three/`: `escenario93.js` (trinchera, prado con 19 tumbas `tumba00`–`tumba18`, hoyo, `relleno`, colina entera en el grupo `colina93`, `gorroC` = cañones con gorro de dormir, `manoF` = mano con pala, túnel en corte en X=400, playa en X=200), `chars93_2d.js` (en, ca, tr, b3, b4, s5, s6, ge, a1, a2, n3, so; objetos pala, trompeta, prism, copa…), `boc93.py` (un estado por boceto). Volver a pintarlos: `bash boc.sh TALLER [nombre]`.
  - Idea añadida en los bocetos: el enterrador lleva chistera con una vela encima (con ella cava de noche) y el general acuesta a los cañones con gorro y manta.
  - Por mejorar al animar: en el aire el general se ve de pie delante del sillón (tiene que ir sentado); al trompetista, que se le vea salir del ataúd; bajo la colina, manchas negras en la unión de las capas de tierra.
  - SIGUIENTE: clip del momento especial (mecha → colina que salta → general volando → cae ante su cruz) con sonido y subtítulos → vídeo entero sin voz → MP3 → final.
- 24-12: «Piensa 10 más pero q no sean básicas y las sepa todo el mundo… algo q hicieran los soldados antes y parecía absurdo pero realmente funcionaba» → tanda 51 (`textos/ideas_2026-12-24_guerras_tanda51_diez_absurdas_reales.md`), con fuentes. RECOMENDADA: la 1, «La serpentina» (Irak 2006: serpentina en espray para ver los hilos de las bombas). Sigue sin contestar sobre «El castillo sin puerta» (tanda 50, n.º 1). El siguiente vídeo libre es el 94 (el 93 es «El enterrador», en otra sesión). Esperando respuesta.

## EQUIPO DE AGENTES (24-12-2026)
- El usuario: «Quiero crear un equipo de agentes para q trabajen en mis vídeos. Cada agente q tenga su función y la haga constantemente cuando se crea un vídeo». Creados 7 en `.claude/agents/`: guionista, critico, decorador, animador, sonidista, revisor y publicista. El chat principal es el director. Orden y normas en `.claude/skills/archivoraro/references/equipo.md`.
- Se usan solos en cada vídeo nuevo, desde el 94. Los vídeos 89-93 no cambian. Aún no se ha hecho ningún vídeo entero con el equipo: el 94 es el estreno.
- Prueba del `critico` (24-12) con la tanda 51: NO PASA ninguna tal cual. «La serpentina» (que era la recomendada) es muy conocida, enseña el truco al primer chorro y no tiene enemigo a la vista. Solo ve rescatable la 3, «El castillo que se come», si el gancho no cuenta el truco, hay un arquero que los caza y el final es enorme (lo comestible es tradición; el asedio, inventado). Es opinión del agente, no del usuario: él aún no ha contestado. Esa prueba gastó unos 116.000 tokens.

## Vídeo 94 · IDEAS (24-12-2026) — esperando que el usuario elija
- El usuario: «Empieza el 94 con el equipo: ideas nuevas, y enséñame solo las que pase el crítico». Primer trabajo real del equipo: `guionista` (20 ideas → 5) → `critico` (0 pasan tal cual, 3 con arreglo) → `guionista` arregla → `critico` (pasan 2).
- Archivo: `textos/ideas_2026-12-24_guerras_tanda52_equipo.txt` (veredicto y pegas para el guion, arriba del todo).
- **Enseñadas:** «El bumerán» (RECOMENDADA: ataca a cien enemigos con una escoba) y «El maestro» (los van a fusilar y enseña a roncar). Ninguna lleva francotirador en la primera frase; se le ha avisado.
- **No enseñadas:** «La mamá» (jersey al francotirador; gran gancho, la lógica no aguanta), «El campeón» y «El forzudo».
- SIGUIENTE: que elija → crear `proyectos/94_NOMBRE/FICHA.md` → `guionista` (guion) → `critico` → usuario.
- 24-12 (94): «El bumerán»: primero «No entiendo el bumerán» (se la conté sin el truco) y, ya explicada, «Me parece q no es entretenida» → RECHAZADA, no volver a proponerla. De «El maestro» no ha dicho nada. El equipo busca otras (tanda 53), con francotirador en la primera frase y peligro que crece.
- 24-12 (94): tanda 53 (`textos/ideas_2026-12-24_guerras_tanda53_equipo.txt`), dos vueltas con el crítico. **Enseñadas: «La mamá»** (RECOMENDADA: teje un jersey al francotirador; la noria de vapor hace de lavadora y lo encoge) **y «El friolero»** (sale a por leña; la leña es la torre del francotirador). Las dos están ya casi escritas como guion (197 y 192 palabras). «El estreñido» NO pasó: no enseñada. SIGUIENTE: que elija → `proyectos/94_NOMBRE/FICHA.md` → guion → crítico → usuario.
- 24-12 (94): tras ver La mamá y El friolero: «Piensa algunas q podrían pasar realmente» → ninguna de las dos elegida (no las ha rechazado con palabras). Tanda 54 en marcha: trucos que funcionarían de verdad.
- 24-12 (94): tanda 54 (`textos/ideas_2026-12-24_guerras_tanda54_equipo.txt`): de cuatro ideas realistas pasa UNA, **«El calcetín de la campana»** (el francotirador dispara a la vez que la campana; el soldado calla la última y el tiro suena solo). Enseñada al usuario; se le avisa de que es inventada y de que no está comprobado que alguien usara campanas así. SIGUIENTE: con su sí → `proyectos/94_campana/FICHA.md` → guion final → crítico → usuario.
- 24-12 (94): «El calcetín de la campana»: «No me gusta. Esq no las veo entretenidas» → RECHAZADA. Van tres tandas seguidas (52, 53 y 54) sin acertar: NO lanzar otra sin saber antes qué tipo de historia le apetece. Se le ha preguntado.
- 24-12 (94): su respuesta: quiere «algo absurdo» que «no tiene sentido pero q es funcional y sirve», «no una tontería infantil». Tanda 55 en marcha con esa regla.
- 24-12 (94): tanda 55 (`textos/ideas_2026-12-24_guerras_tanda55_equipo.txt`), absurdo en serio con base real. **Enseñadas: «La puerta de fuego»** (RECOMENDADA: le queman la puerta del castillo y él echa más leña) **y «Fuego sobre mí»** (pide que bombardeen el sitio donde está). «De pie en el gas» no pasó. SIGUIENTE: que elija → `proyectos/94_NOMBRE/FICHA.md` → guion → crítico → usuario. Repasar las fuentes antes del guion.
- 24-12 (94): La puerta de fuego y Fuego sobre mí RECHAZADAS («no son lo q busco, la solución es muy básica»). Referencia que le gustó, vista en otro canal: un tanque se tira al foso enemigo porque es un tanque puente. Tanda 56 en marcha con ese modelo (ver `quejas_usuario.md`).
- 24-12 (94): aclara el modelo: «la acción de tirarse al foso es ilógica y el enemigo se ríe de él pero realmente funciona». Eso es lo que manda en la tanda 56, no que el objeto sea otra cosa.
- 24-12 (94): tanda 56 (`textos/ideas_2026-12-24_guerras_tanda56_equipo.txt`), con su modelo del foso. **Enseñadas: «La cadena»** (RECOMENDADA: capitán vikingo que se lanza contra la cadena del puerto y se queda colgado encima; saga de Harald Hardrada) **y «Los camiones al mar»** (Dunkerque, 1940). Reserva: «El barco clavado» (Saint-Nazaire). SIGUIENTE: que elija → `proyectos/94_NOMBRE/FICHA.md` → guion → crítico → usuario. Repasar las fuentes antes del guion.
- 24-12 (94): «Los vídeos nuevos no están funcionando por ahora. Necesito q pienses en buenas q sean como las virales». No eligió La cadena ni Los camiones al mar. Faltan sus cifras: qué vídeos y cuántas visitas. Comparados los guiones del 80, 82 y 86 con el 84, 85, 87 y 88: los tres virales cuentan el MISMO problema («si te asomas, te matan») y la ventaja del enemigo lo acaba matando. Tanda 57 (`textos/ideas_2026-12-24_guerras_tanda57_molde_viral.txt`), con el análisis arriba.
- 24-12 (94): crítico de la tanda 57: El cañón flojo PASA CON ARREGLO (v2 en el archivo, enseñada, ESPERANDO RESPUESTA); El que apunta al lado NO PASA. Análisis de los virales corregido por el crítico (al final del archivo).
- 24-12 (94): «Está hazla entera sin preguntar. Pero piensa dos más súper buenas como estas virales… y haz esas 3, la de este cañón y las dos mejores. Haz los vídeos enteros sin preguntar» → SÍ a El cañón flojo. EN MARCHA TRES VÍDEOS ENTEROS SIN VOZ, sin paradas: **94 El cañón flojo** (asedio), **95 La anilla** (trincheras) y **96 El regalo** (selva). Guiones: `textos/guion_94_canon_flojo.txt`, `guion_95_anilla.txt`, `guion_96_regalo.txt`. Carpetas en `proyectos/`. La voz la pone él (ElevenLabs).
- 24-12 (94, 95, 96): escenario, reparto y BOCETOS HECHOS de los tres (`proyectos/94_canon_flojo`, `95_anilla` y `96_regalo`, carpeta `bocetos/`), revisados por el director; el usuario pidió no parar a enseñar nada. Un agente por vídeo hace decorado, animación y sonido. En marcha: animación y sonido; después render (uno cada vez), revisor y entrega sin voz.
- 25-12: ANIMACIÓN Y SONIDO HECHOS de los tres. 95: pintado entero y montado (67,3 s, comprobador sin errores técnicos); el revisor NO lo dejó entregar por tres fallos (la anilla no parecía anillo al final, cuerpo cortado en el charco, hilo a trozos): arreglándose. 94 (69,5 s): pintándose. 96 (67,1 s): en cola. Rehacer: `three/sync.sh TALLER` → `videoNN.py frames` (en el 95, además `node pasa95.js fV0.json fV.json`) → `renderNN.js full 3` hasta `FULL_OK` → `montarNN.sh TALLER`.
- **95 · La anilla: TERMINADO SIN VOZ** (25-12), con los 11 arreglos del revisor hechos y mirados. Comprobador: 0 errores técnicos; los avisos de «subtítulo de color» (54,1 y 66,7 s) son falsos, ahí no hay subtítulo, y el de 54,93 es el fogonazo. Sin marcar en `revision_95_sinvoz.txt`: voz, oído y su visto bueno. FALTA: su opinión y su voz (`textos/guion_95_anilla.txt`); con ella, ajustar tiempos y repintar.
- 25-12, 02:10 UTC: 95 ENTREGADO al usuario con clip y portada (espera su opinión). 94 y 96 pintados enteros y montados, pero EN ARREGLOS del revisor (94: subtítulo sobre los ojos 4-5 s, artillero fuera de la muralla 39-42 s, brazos 27 s, cuerda 20-22 s, general que salta 53,9 s; 96: fuera el loro —queja del conejo del 84—, tercer corte en el ¡BUM! 54,3 s, llama 43 s). Después: repintar lo cambiado, montar, comprobador, clip y entregar.
- **96 · El regalo: TERMINADO SIN VOZ y entregado** (25-12), con los 7 arreglos hechos y mirados (sin loro, dos cortes). Comprobador: 0 errores técnicos; avisos falsos: 52,6-52,7 s es la entrada por la boca del cañón (negro a propósito) y a los 66,4 s no hay subtítulo. Sin marcar en `revision_96_sinvoz.txt`: voz, oído y su visto bueno. FALTA: su opinión y su voz (`textos/guion_96_regalo.txt`; dejar 1,35 s de silencio antes de «¡BUM!»).
- **94 · El cañón flojo: TERMINADO SIN VOZ y entregado** (25-12), con los 14 arreglos hechos y mirados. Comprobador: 0 errores técnicos; los avisos de «subtítulo de color» son falsos (ahí no hay subtítulo). Para regenerar los fotogramas hace falta el JSON del primer render como segundo argumento (`video94.py frames fV_render1.json`), si no se repinta todo.
- **ESTADO (25-12): 94, 95 y 96 ENTREGADOS sin voz, con clip, portada y textos (`textos/publicar_94/95/96_*.txt`).** Esperan: 1) su opinión de cada uno; 2) sus MP3 de ElevenLabs con los guiones `textos/guion_94/95/96_*.txt`. Con la voz: tiempos reales → repintar → sincronizar bocas y subtítulos → comprobador con la revisión completa → entregar.

## Vídeos 97, 98 y 99 · TRINCHERAS (encargo del 25-12-2026)
- El usuario, tras recibir el 94-96: «Piensa 10 que sea en una trinchera. Como los virales del canal. Piensa 10 súper buenas y haz el top 3, haz los vídeos enteros sin preguntarme nada. Hazlo sin errores, haz varias revisiones.» → 10 ideas de trinchera → crítico → top 3 → tres vídeos enteros sin voz, sin parar a enseñar bocetos y con DOS revisiones completas de cada uno.
- Diez ideas en `textos/ideas_2026-12-25_guerras_tanda58_trincheras.txt`. ELEGIDAS tras el crítico: **97 El tapón · 98 No cabe · 99 La estufa** (La cuesta, repetida del 08-12, fuera; La raya, de reserva). Guiones v2 en `textos/guion_97/98/99_*.txt`, fichas en `proyectos/97_tapon`, `98_no_cabe`, `99_estufa`. En fase 1 (decorado y bocetos), tres agentes a la vez.
- Fase 1 hecha en los tres (bocetos en `proyectos/9[789]_*/bocetos/`), vistos por el director. En fase 2 (animación y sonido) los tres. Al 98 se le rehace el decorado: parecía una granja con vallas y no una trinchera.
- 25-12, el usuario: «¿Estás haciendo a los personajes más bajitos…?». Era verdad (desde el 92). Corregido en 97, 98 y 99 antes de renderizar; 94, 95 y 96 están entregados con los bajitos y se le ha ofrecido alargarlos al meter la voz.
- 25-12, 16:25 UTC: los tres se pararon por el límite de uso de 5 horas y se retoman. Orden: 99 y 98 primero (más avanzados), 97 cuando acabe uno. Los guiones de animación están en `three/video9N.py`.
- 25-12, 17:30 UTC: animación y sonido terminados y vistos por el director en los tres (personajes ya altos). 98 pintándose → 97 en cola → 99 con más acción al principio. Después: comprobador, revisor y segunda revisión de cada uno, y entrega. Órdenes de render y montaje: `three/renderNN.js full` y `three/montarNN.sh TALLER`.
- 25-12, 18:30 UTC, el usuario: «Haz animaciones realistas también y no tan robóticas». Cola parada: el 98 ya pintado NO se entrega, se repinta. Capa nueva `personajes_v2/cuerpo_v1.js` + actuación con peso en los tres; luego render uno a uno, dos revisiones y entrega.
- 25-12, 21:50 UTC: el usuario pidió ver los vídeos. Enviados el 98 VIEJO (movimiento robótico, no publicar) y una muestra de 8 s del 99 con el movimiento nuevo (6,2-14,2 s). Agentes retomados tras el límite; orden de render: 98 → 97 → 99.

## HERRAMIENTA · outliers de YouTube (24-12-2026)
- El usuario pidió un script para detectar Shorts virales en otros canales → `archivoraro_archivo/herramientas/outlier_finder.py` (YouTube Data API v3; mediana por canal, CSV para Excel). Configuración arriba del archivo; instalación y clave, al final.
- Probado solo con respuestas simuladas de la API (falta una clave real). Los canales puestos son las cuentas de referencia de este archivo; sus @ de YouTube están sin comprobar.
- `MAX_DURACION_SEG = 65` lo pidió él; nuestros vídeos duran 61–71 s, así que se le propuso subirlo a 75.

## PERSONAJES v2: TODO APROBADO, las cuatro tandas (25-12-2026, «Está bien, aplícalo a todo»)
- **25-12: aprobadas también la 3.ª (secundarios que reaccionan, golpes y caídas, suciedad) y la 4.ª (miradas, ojos v4, bigote, grupo sin tapados).** Obligatorias en todos los vídeos nuevos. «Aplícalo a todo»: se ponen además en los que están hechos y sin publicar, 92, 91, 90 y 89, en archivos nuevos (`*_personajes_*.mp4`), sin borrar las versiones que ya aprobó. Lo de abajo que diga «falta su opinión» es historia.
- **Estado de «aplícalo a todo» (25-12):** 92 HECHO y entregado (`92_lavandero/video/92_lavandero_personajes_{SUBIR,VER}.mp4`, 69,7 s, sin voz, con sonido y subtítulos). 91 HECHO y entregado (`91_barbero/video/91_barbero_personajes_{SUBIR,VER}.mp4`, 69,8 s; la espuma, un poco más baja para no tapar las pupilas). 90 HECHO y entregado (`90_canon_medio_pintar/video/90_canon_medio_pintar_personajes_{SUBIR,VER}.mp4`, 68,6 s; ya sin las barbillas azules del anterior). 89 HECHO y entregado (`89_pato/video/89_herrero_personajes_{SUBIR,VER}.mp4`, 68,9 s; la mano que escucha, a la oreja). LOS CUATRO TERMINADOS: falta la opinión del usuario y el MP3 de voz de cada uno. Las versiones anteriores siguen en su sitio, sin tocar. Del 93 al 96: los lleva otro chat. Cómo rehacer cada uno: `bash proyectos/NN_…/three/personajesNN.sh TALLER` y lo que dice su 2.ª línea; detalles en `personajes_v2/LEEME.md`, «Ponerlos en un vídeo YA HECHO». Cuando llegue el MP3 de la voz, usar estas versiones.
- **Para el chat del 93 al 96:** la 95 y la 96 llevan copiadas capas anteriores a los ojos v4. Antes de renderizar, volver a pasar `personajes_v2/poner.py` y seguir «Cómo se pone en un vídeo» de su `LEEME.md`. Este chat no toca esos vídeos.
- Cómo se pone: `proyectos/personajes_v2/LEEME.md` (`poner.py`). Ideas de mejora contadas el 24-12 y sin hacer: andares propios de cada personaje, secundarios que reaccionan, suciedad que crece con la historia (esta ya aprobada). El usuario (24-12): «Haz las mejoras menos la 1» → SÍ a secundarios que reaccionan, golpes y caídas con gracia y suciedad que crece; NO a los andares propios (no volver a proponerlos). HECHAS (`pj_v5.js`, `actuar_v5.js`) y enseñado el clip `reacciones_golpes_suciedad.mp4` (9 s, mudo): falta su opinión; hasta su «sí» no se usan en vídeos. Volvió a preguntar «¿Algo más que mejorar?» (24-12) y se le propuso (dijo «Hazlo»: HECHO; la v1 no gustó, «Al girar la mirada para mirarse se bugean»; rehechos los giros en la v2, y «Sigue muy mal. Arréglalo hasta q esté perfecto»; en la v3 se arregla el cuerpo entero (codos, boca, cejas, manos y parpadeos) y se le envía la v3: «Siguen mal los ojos» (25-12). En la v4 se rehace el dibujo del ojo (párpado quieto, pupila entera, parpadeo de verdad) y se le envía `miradas_y_grupo_v4.mp4`, falta su opinión; ver LEEME, «Cuarta tanda». En vídeos nuevos, `codos(F)` va lo último y `tirones.js` tiene que decir «SIN TIRONES» antes de renderizar): que se miren entre ellos (hoy miran casi siempre al frente), que el bigote no tape los ojos en `k_rabia` y `k_sorpresa` (caras de siempre: pedir su «sí» antes) y colocar al grupo sin que nadie quede tapado. Después de eso, dejar los personajes y terminar vídeos (91 y 92 solo esperan su MP3).
- El usuario: «Quiero mejorar los personajes un poco» (no dijo qué). Hecha una prueba con el reparto del 92 en `proyectos/personajes_v2/` (leer su `LEEME.md`): barbilla casi sin azul, sombra de la cabeza en la ropa, fuera la raya negra de la ropa y rasgos siempre en tinta oscura. Mismo dibujo, caras, manos y botas.
- **Brazos y piernas: se quedan como siempre (línea fina).** El usuario vio mangas y pantalón y dijo «los quiero mantener así»; no volver a proponerlo.
- (24-12) «Piensa más mejoras» → segunda tanda (luz de lado, cascos golpeados y barro, rasgo propio de cada uno, pluma/bigote con retraso, se ensucian con la historia): **APROBADA, «Me gustan las mejoras»**. Usarla en los vídeos nuevos, desde el 95.
- (24-12) Pidió también «más expresiones» que «se parezcan como las de ahora» y «mejores movimiento»: las 12 primeras caras NO gustaron («raras, como mal dibujadas»: piezas viejas giradas, bordes a picos). Rehechas: 8 con trazo liso y un clip mudo de 8 s; **APROBADAS**. Ver `LEEME.md`, «Expresiones nuevas».
- Hojas rehechas sin mangas ni pantalón y clip `personajes_en_movimiento.mp4`. Los vídeos hechos no se han tocado.

### 91 «El barbero» CON VOZ: entregado el 25-12-2026 (70,3 s)
- Vídeo: `proyectos/91_barbero/video/91_barbero_con_voz_{SUBIR,VER}.mp4` (el completo, 89 MB, no está en GitHub). Textos: `textos/publicar_91_barbero.txt`. Portada: `video/portada_91.jpg` (segundo 61,7, la explosión).
- Rehacerlo (desde `three/`): `voz91.py TALLER` → `sync.sh` → `personajes91.sh TALLER` → `render91.js full 4` → `montar91.sh TALLER 91_barbero_con_voz`.
- FALLO que pasó: el taller no tenía `voz91.json` y pintó las imágenes con los tiempos SIN voz; se entregó un vídeo malo (69,8 s) y hubo que rehacerlo. Ahora `sync.sh` lo copia y `montar91.sh` para si los fotogramas no cuadran con la voz. Lección para todos: comparar imagen y palabra sobre el vídeo final ANTES de enviarlo.
- El comprobador sigue marcando apariciones y saltos (16,0 / 31,0 / 51,7 / 62,3–63,9 s) y 5 cortes de cámara. No está pasada la plantilla de revisión a mano. Falta la opinión del usuario.
- **91 PUBLICADO (25-12, dicho por el usuario: «Este ya lo publiqué. Da igual»).** No se sabe si subió la versión buena (70,3 s) o la primera, descoordinada (69,8 s). Apuntar las visitas cuando las diga.

### OJOS v5 (25-12-2026) — LEER antes de renderizar CUALQUIER vídeo, también 97, 98 y 99
- El usuario, viendo 94, 95 y 96: «Los ojos siguen mal, son como mirar raros, mal dibujados y raros inclinados». Rehechos en el dibujo base: `proyectos/personajes_v2/ojos_v5.js` (ver su LEEME). Puestos en el código del 94, 95 y 96; NO renderizados enteros: se le ha enseñado la hoja de antes y ahora y se espera su sí.
- **97, 98 y 99 (otro chat): hay que volver a pasar `poner.py`; lo que esté pintado lleva los ojos que el usuario ha rechazado.** Este chat no ha tocado sus archivos.
- El `sync.sh` del 94 ya no usa `pj_fijo/` (llevaba las capas viejas): el 94 hay que pintarlo entero de nuevo, no a trozos.
- **97, 98 y 99 (25-12, 22:10 UTC): ojos v5 PUESTOS** con `poner.py`, a petición del usuario. Miradas las 130 combinaciones de personaje y cara (`personajes_v2/ojos_reparto_hoja.js`): los dos ojos iguales y rectos en todas. Además, en estos tres, la cara `k_contento` centrada (venía corrida a la derecha y con las cejas torcidas): está al final de cada `repartoNN_v3.js`; el 94, 95 y 96 NO la llevan. El 99 se está pintando entero; después 98 y 97. Las tres portadas llevan los ojos viejos: rehacerlas antes de entregar. El 98 y la muestra de 8 s del 99 que vio el usuario llevaban los ojos viejos: no valen.
- **97, 98 y 99, estado (25-12, 22:55 UTC):** las tres portadas YA tienen los ojos nuevos. 99: pintado entero y montado (68,6 s), NO entregado; la 1.ª revisión pidió arreglos (el sargento tapa el tubo a los 18 s, cara tapada a los 9 s, oficina repetitiva a los 40 s) y se repintan solo esos trozos. 97: movimiento y ojos nuevos en el código, pintándose. 98: movimiento terminado; se mete al protagonista bajo la panza del tanque (había 5 s sin personajes) y va detrás del 97. Antes de pintar, `personajes_v2/efectos_ok.js`; después, montar solo con `FULL_OK`. Los fotogramas están en el taller de la sesión: si se cierra, hay que pintar de nuevo (1-1,5 h cada uno), pero el código está todo en GitHub.
- **99 «La estufa» ENTREGADO SIN VOZ (26-12-2026, 68,6 s):** `99_estufa/video/99_estufa_sin_voz_{SUBIR,VER}.mp4`, clip `99_estufa_momento_especial.mp4`, portada, guion y textos. Dos revisiones completas, comprobador sin fallos salvo los puntos a mano que necesitan la voz o el oído (`99_estufa/revision_99_sinvoz.txt`). Nadie ha escuchado el sonido. Falta: opinión del usuario y su MP3 de voz.
- **99, PEGA DEL USUARIO (26-12-2026): «¿Y por qué sale disparado?»** Tiene razón: ni la voz ni la imagen enseñan qué empuja la lata (solo se mete en el tubo y hace ¡pof!). Propuesto, PENDIENTE DE SU SÍ: frase 6 → «Vacía tres balas en el fondo del tubo… y encima mete una lata de sardinas. ¡Pof! Se queda corta. Otra. ¡Pof! Demasiado larga.» + plano corto: abre las balas, cae el polvo negro al fondo, prende la mecha de abajo y sale el fogonazo. No decir «pólvora» ahí para no pisar el «No. Pólvora.» del final. NO grabar la voz del 99 con el guion viejo hasta que conteste. Orden recomendado para subir de trincheras: 97, 99, 98, 95.
  - **26-12, 2.ª pega:** «No tiene lógica que aun metiendo pólvora salga la lata despedida así por así». El arreglo de arriba NO le vale. Es verdad: tubo abierto por abajo y lata suelta = la pólvora solo haría humo. Nuevo arreglo propuesto, PENDIENTE DE SU SÍ: que se vea (1) el tubo tapado por abajo con la tapa de hierro de la estufa, (2) la lata encajada a presión como un corcho, (3) la mecha. Frase 6: «Tapa el tubo por abajo, vacía dentro tres balas… y encaja una lata de sardinas, como un corcho. ¡Pof! Se queda corta. Otra. ¡Pof! Demasiado larga.» Recomendado: subir antes el 97 y dejar el 99 aparcado hasta que le convenza.
- **98 (26-12):** pintado y montado; 1.ª revisión en marcha. Las tres «apariciones» que marca el comprobador (35,2 / 42,0 / 60,9 s) son cambios de nombre interno, miradas y falsas. **97:** montado, pero hay que repintar trozos (ojos del barbudo y 8 puntos más); el agente está con ello.
- **97 «El tapón» ENTREGADO SIN VOZ (26-12-2026, 66,4 s):** `97_tapon/video/97_tapon_sin_voz_{SUBIR,VER}.mp4`, clip `97_tapon_momento_especial.mp4`, portada, guion y textos. Dos revisiones y arreglos (ojos del barbudo y del pocero al morder el palo, subtítulo sobre la cara, barril y pala que aparecían de golpe); comprobador sin fallos salvo los puntos a mano que necesitan la voz o el oído. Nadie ha escuchado el sonido. Falta: opinión del usuario y su MP3 de voz. **98:** arreglado y repintado; falta la 2.ª revisión y entregarlo.
- **97, 26-12-2026: el usuario, al recomendárselo para subir: «¿Seguro? Es que no me convence esta».** No ha dicho qué falla (preguntado). No insistir con el 97. Recomendado en su lugar el 92 «El lavandero», el único sin publicar que aprobó («Está bien así»); reenviado `92_lavandero_personajes_VER.mp4`. Falta su MP3.
- **98 «No cabe» ENTREGADO SIN VOZ (26-12-2026, 67,6 s):** `98_no_cabe/video/98_no_cabe_sin_voz_{SUBIR,VER}.mp4`, clip `98_no_cabe_momento_especial.mp4`, portada, guion y textos. Dos revisiones; al final, el bigote del sargento ya no tapa los ojos abiertos (`three/ojosg98.js`). Nadie ha escuchado el sonido. Falta: opinión del usuario y su MP3.
- **97, QUEJA DEL USUARIO (26-12-2026):** «El tío de la barba naranja está muy mal su barba y mal colocada». Rehecha en `97_tapon/three/barbudo97.js`: va DEBAJO de los trazos de la cara, nace en las patillas bajo el casco, sigue la mandíbula y acaba en mechones; el bigote va aparte y la boca se dibuja sobre el pelo. Usar esta barba como modelo. Repintado, montado, revisado y VUELTO A ENTREGAR el 26-12-2026 (la versión anterior del 97 no vale).
- **Tanda 59 (26-12-2026), tres ideas para el vídeo 100:** El precipicio (recomendada), La caída y El barranco. `textos/ideas_2026-12-26_guerras_tanda59_tres.txt`, con los arreglos del crítico al final. Esperando que el usuario elija.
- **26-12-2026, «de todas las ideas que sabes, cuáles harías ahora»:** recomendadas, por orden, 1 El precipicio (tanda 59), 2 El tanque con motores de avión y 3 La bala de plastilina (las dos GUARDADAS de tanques, sin hacer). Esperando su sí.
- **26-12-2026, «¿de TODAS las ideas hasta hoy esas son las mejores?»:** no. Repasados los ganchos de todas las listas de guerra (unos 480; enteras solo las finalistas). TOP CORREGIDO, sustituye al anterior: 1 La cadena (tanda 56, enseñada, sin respuesta), 2 El barco torcido (tanda 22 del 87, idea «mete el mar en su propio barco»), 3 El precipicio (tanda 59; riesgo: en la tanda 18 los tanques inventados le parecieron «raras y no molan»). Reserva: La bala de plastilina. Baja el tanque con motores de avión: no hay enemigo delante que se ría. Esperando su sí.

### VÍDEO 100 «El barco torcido» (elegido por el usuario el 26-12-2026)
- «Haz la del barco torcido. Con buenísimo gancho en el principio del vídeo y buenísima retención. Y mucha retención visualmente.» Se hace entero y sin voz. Guion v2 cerrado con el crítico: `textos/guion_100_barco_torcido.txt`. Plan de planos y retención: `proyectos/100_barco_torcido/FICHA.md`. Paso: fase 1, decorado y bocetos.
- 100, 26-12: el usuario vio los bocetos: «los ojos los estás haciendo mal, ¿no?». Tenía razón (cejas). Hecho `personajes_v2/ojos_v6.js`, obligatorio desde ahora; 94-99 aún llevan la v5. El 100 sigue en fase 2 (animación); se paró por el límite de uso y se retoma.
- 100, 26-12: «los ojos y la boca son como muy pequeños» (capitán): agrandados en todas las caras (`ojos_v6.js`); hoja en `100_barco_torcido/bocetos/100_caras_antes_y_ahora.jpg`. La animación sigue.
- 100, 26-12: animación y sonido montados (69,7 s, 2 cortes). Visto por el director cada medio segundo: pedidos 6 arreglos (niño con la pistola parado, cañón fuera de cuadro en cubierta, fogonazo y estallido cortados por el borde, remate muy quieto). Después: render, comprobador, dos revisiones y entrega.
- 100, 26-12: primer render hecho (sin voz, en `video/`), pero la revisión 1 dio NO: personajes duplicados al pasar de planta (8,5 y 23,4), bala hacia el lado contrario (54,2), bala que desaparece (57,0), subtítulo en la cara (53,4), boca al hablar diminuta (YA arreglada). El animador está con la lista (20 puntos); después, segundo render, comprobador y revisión 2. NO entregar el primer render.

### VÍDEO 102 «La frontera» (elegido; EN MARCHA desde el 26-12-2026)
- El usuario: «Bueno. Por ahora haz la de la frontera. Analiza el del vídeo que te pasé. Y haz un buen gancho visual». Guion cerrado `textos/guion_102_frontera.txt`; plan, gancho y planos en `proyectos/102_frontera/FICHA.md`; encargo del decorado en `ENCARGO_FASE1.md`. Paso: fase 1 (decorado, reparto y bocetos). Se hace sin voz; falta su MP3. El segundo vídeo queda SIN decidir: tandas 67, 68 y 69 enseñadas, sin respuesta.
- 102, 26-12: bocetos v1 enseñados (`proyectos/102_frontera/bocetos/102_bocetos_{1_gancho,2,3}.jpg`); el decorador arregla 10 fallos vistos por el director (F0 más dramático, raya más visible desde el cielo, brazos cruzados, platos, puerta de la cárcel…). ESPERA EL «SÍ» del usuario antes de animar.
- 102, 26-12: bocetos v2 (los 10 arreglos, más la barbilla del guardia, que parecía una barba): `bocetos/102_bocetos_v2_{1,2}.jpg` y `102_reparto.jpg`, enviados al usuario. ESPERA SU «SÍ». Después: `ENCARGO_FASE2.md` (primero el clip del gancho, luego el vídeo entero). Falta su MP3.
- **100 «El barco torcido» ENTREGADO SIN VOZ (26-12-2026):** 69,7 s, 2 cortes, dos revisiones con agente y sus fallos graves y medios arreglados; quedan LEVES apuntados en `100_barco_torcido/revision_100_sinvoz.txt`. Archivos en `video/` (`_VER`, `_SUBIR`, completo, `_momento_especial`, `portada_100.jpg`), textos en `textos/publicar_100_barco_torcido.txt`. FALTA: MP3 del usuario → ajustar tiempos (`video100.py`), render, comprobador y revisión. También faltan los MP3 del 97, 98 y 99; al montarlos, ponerles `ojos_v6.js` y el `pj_v4.js` nuevo (94-99 llevan los ojos antiguos).
- 102, 26-12: el usuario pregunta por qué los personajes de la referencia se ven mejor. Respuesta: la CARA BLANCA, la tinta gorda, la ropa lisa y la postura (`references/personajes_vs_rickscasa.md`; prueba en `bocetos/102_personajes_antes_y_ahora.jpg`, código `three/blanco102_prueba.js`). ESPERA SU «SÍ» a la cara blanca; no se empieza a animar hasta que conteste.
- 102, 26-12, PARADO a petición del usuario: «Te voy a pasar varios vídeos más del mismo canal (RicksClips) para que los analices, porque quiero mejorar nuestros personajes más… me vas a pasar bocetos de nuestros personajes mejorados con todas las mejoras». Paso: esperar los 2-3 vídeos → analizarlos (personajes: cara, trazo, ropa, postura, manos, luz) → hoja de personajes mejorados → su «sí» → animar. No ha contestado aún a la cara blanca.
- 102, 26-12 (noche): llegaron 4 vídeos más de RicksClips, analizados, y PERSONAJES NUEVOS hechos (`three/pjn.js`, `PJN=1`), con las 23 escenas repintadas. Enviadas tres hojas: `bocetos/102_v3_personajes.jpg`, `102_v3_antes_y_ahora.jpg`, `102_v3_escenas.jpg` (sueltas en `bocetos/v3_sueltos/`). ESPERA SU «SÍ» a los personajes; después, fase 2: primero el clip del gancho en movimiento con sonido. Falta el MP3 de voz. Preguntarle si se quedan fijos para todos los vídeos.
- 102, 26-12: pidió «Haz una comparación»: enviada `bocetos/102_comparacion_3.jpg` (su vídeo | antes | ahora). Lo que aún nos falta frente a los suyos: de noche su cara sigue blanca y la nuestra se pone lila; personajes más grandes en pantalla; fondos de un color fuerte y luz de ventana marcada. Propuesto arreglarlo al hacer el gancho; ESPERA SU «SÍ».
- 102, 26-12, MEGA REVISIÓN pedida por el usuario («mucho más a fondo… sobre todo las expresiones… también las animaciones especiales», y «Vale» a arreglar cara de noche, fondos, tamaño y luz): análisis en `references/revision_rickscasa_fondo.md`. Hecho: 27 expresiones, cara blanca de noche, sombra de borde duro, luz de ventana, un color por sitio, planos más cercanos, accesorios. Bocetos v4 (`bocetos/v4_sueltos/`, hojas `102_v4_*.jpg`) y prueba de movimiento de 13 s (`102_v4_prueba_movimiento.mp4`, `three/mov102.js`). ESPERA SU «SÍ» para el gancho en movimiento con sonido (`ENCARGO_FASE2.md`, siempre con `PJN=1`). Falta su MP3 de voz y preguntarle si estos personajes quedan fijos para todos los vídeos.

**102 «La frontera», 26-12-2026 (última petición):** «Recrea un personaje de cada vídeo que te pasé y compara». Hecho (`102_frontera/bocetos/estudio/`: `recreados_todos.jpg`, `par_1..5.jpg`, `trazo.jpg`). Salió que su contorno es desigual (fino a la luz, gordo a la sombra) y que no ponen franja gris bajo el gorro. Probado en los nuestros con `window.TRAZO=1` en `pjn.js`; APAGADO hasta su «sí». Pendiente: su «sí» al trazo y al gancho en movimiento, si los personajes quedan fijos, y su MP3 de voz.

**102 «La frontera», 26-12-2026 (última petición):** «Mira cómo están colocadas las cabezas». Corregido y repintadas las 23 escenas (`102_frontera/bocetos/v5_sueltos/`, hojas `102_v5_*.jpg`): cabeza recta, barbilla metida en el cuerpo, brazos desde debajo de la barbilla, ojos centrados y contorno desigual. SIEMPRE con `TRAZO=1 PJN=1`. Regla en `references/revision_rickscasa_fondo.md` apartado 10. Espera su «sí» para el gancho en movimiento con sonido (la prueba de movimiento de 13 s es de ANTES de este cambio).

**102, 26-12-2026 (después de los bocetos v5):** «Nono, digo que crees un personaje que sea como el del vídeo y compares». Quería la copia lo más igual posible a los suyos, no los nuestros cambiados. Rehechas las cinco copias (`102_frontera/bocetos/estudio/cerca.jpg`, `recreados_todos.jpg`, `par_1..5.jpg`; código `three/estudio/recrea.js`): el cuerpo sube y se esconde detrás de la barbilla, tonos y cejas como los suyos, textura en el fondo. Son estudio, no se publican. Pendiente: que diga si nuestros personajes nuevos se dibujan con ese acabado.

**102, 26-12-2026, escenarios:** «Analiza ahora los escenarios». Hecho: apartado 11 de `revision_rickscasa_fondo.md` y hoja `102_frontera/bocetos/estudio/escenarios_comparados.jpg`. NO se ha cambiado ningún escenario nuestro todavía. Propuesto: rehacer tres (casa partida, celda, noche de la frontera) con esas reglas y enseñar antes/ahora; se espera su «sí».


**102, 26-12-2026: el usuario dice «Monta el vídeo de la frontera» = «SÍ» a la fase 2.** Se hace el vídeo ENTERO sin voz (falta su MP3), con los personajes `PJN=1 TRAZO=1` y los escenarios corregidos según el apartado 11. Encargo al día en `102_frontera/ENCARGO_FASE2.md` (añadido final). Reparto: decorador (escenarios) y animador a la vez; luego sonidista, render, comprobador y revisor.

**102, 27-12-2026:** «Antes analiza los guiones de los vídeos y monta el guion nuestro perfecto». Animación PARADA (hay un principio hecho con el guion viejo: `three/{video102,escenas102,motor102}.py`, a medias). Análisis en `references/guion_estilo_absurdo.md` (final). Guion v2 en `textos/guion_102_frontera.txt`, enviado; ESPERA SU «SÍ» y su MP3. Cambios de planos con el v2: fuera 11 (robar un metro), 12/12b (a trescientos metros, su hermano) y 16 (juntos en casa); nuevos: «cuatro palos y una cuerda», «¿para qué?», la raya se traga la cárcel, y el hombre esperando fuera con el poste al hombro. El decorador sigue con los escenarios.


**102, 27-12-2026, escenarios HECHOS (v6):** `102_frontera/bocetos/102_v6_sitios.jpg` (enviada), `102_v6_escenarios.jpg` y `v6_sueltos/`. Zona oscura 14 % → 26 %, esquinas más oscuras que el centro (de día, viñeta suave). Interiores girados en esquina: cámaras en `ESQUINA` de `boc102.py`; `video102.py` (a medias) aún usa las viejas de frente. Con el guion v2 faltan escenarios para sus planos nuevos: la raya se traga la cárcel y el hombre esperando fuera. Carteles del mundo nuevos con texto (NO MOVER, VUELVA PRONTO, PLATOS «TÚ»): preguntar si gustan. Sigue ESPERANDO el «sí» al guion v2 y el MP3.


**102, 27-12-2026:** «Noto como que los personajes son pequeñitos». Hecho: todos un 18 % más grandes dentro del mundo (`KP=1.18` en `boc102.py`; puertas y muebles igual) y cámara más cerca y centrada en ellos (`ACERCA`, `MIRA_X`, `PIES`). Bocetos `v7_sueltos/`, hoja `102_v7_mas_grandes.jpg`. OJO al animar: `motor102.py` tiene su propia tabla `MD` con las medidas viejas; ponerle la misma escala. Sigue esperando el «sí» al guion v2 y el MP3.


**102, 27-12-2026:** «¿Los torsos son más pequeños? Compara con los del vídeo». Era verdad: barbilla → cadera = 0,90–1,02 del ancho de la cabeza en los suyos, 0,67–0,71 en los nuestros. Corregido en `pjn.js` (`ALTO`, `torso()`, solo con TRAZO; `TORSO0=1` = como antes): 0,94–0,98, un 6–8 % más anchos y bajo del cuerpo redondeado. `KP` baja a 1,12 porque ahora son más altos. Bocetos `v8_sueltos/`, hojas `102_v8_torsos.jpg` y `estudio/torsos.jpg` (código `three/estudio/torsos.js`). Sigue esperando el «sí» al guion v2 y el MP3.

**102, 27-12-2026:** el usuario dice «Sí» al guion v2 y a los personajes v8 → ANIMANDO. Sin MP3 todavía: se monta con tiempos estimados y se reajusta cuando llegue la voz.

**102, 27-12-2026:** queja: escenarios con pocos detalles y carteles feos (sobre todo «CÁRCEL»). Decorador rehaciendo decorados y carteles (hoja v10) mientras el animador sigue; no cambian personajes, cámaras ni posiciones.

**102, 27-12-2026:** animación entera hecha (68,97 s, 2.069 fotogramas, 2 cortes; `three/SUCESOS102.md`, `render102.js`, `montar102.sh`). Queja «las sombras de la cara están mal» corregida (hoja `bocetos/estudio/sombras_cara.jpg`). Falta: decorados v10 → sonido → render entero (≈1 h con 2 navegadores) → comprobador → revisor → entrega.

**102, 27-12-2026:** «haz la vaca bien» → vaca rehecha entera (`chars102_2d.js`, hoja `bocetos/102_vaca.jpg`); masca una margarita, mueve oreja, cola y pata.

**102, 27-12-2026:** perros rehechos como la vaca (el usuario: «Sí»; `bocetos/102_perros.jpg`). El usuario pidió que, si se acaba el uso, siga solo cuando se restablezca: hay una TAREA PROGRAMADA cada hora (minuto 33) que despierta la sesión y retoma lo parado; al entregar el vídeo hay que BORRARLA. En marcha: decorador (v10, `escenario102.js`/`scene102.js` guardados a medias) y sonidista (`audio102.py`).

**⛔ 102 «LA FRONTERA», 27-12-2026 01:50 UTC: PASA A OTRO CHAT.** El usuario pidió «Haz un mensaje para otro chat que termine el vídeo». Todo lo que falta y en qué orden: `proyectos/102_frontera/TRASPASO_102.md` (manda sobre lo anterior). La tarea programada de cada hora se ha borrado para que no trabajen dos chats a la vez.

**102, 27-12-2026 (chat nuevo, lo está terminando):** tarea programada de cada hora creada (minuto 33); BORRARLA al entregar. Queja con foto: «mira este error de traspaso… trata de no cometer estos fallos» (el cabo pintado encima de la mesa del general, 21–27 s). Corregido con `zBias` en `escenas102.py` y sin difuminado; medidor nuevo `three/traspasos.js`, pasado por todo el vídeo: no hay más. Sigue: puntos flojos → sonido + render → comprobador → revisor → entrega. Sin MP3.

**102, 27-12-2026, 02:15 UTC:** render entero lanzado (`node render102.js full 4` en el taller, ≈30 min; si el contenedor se perdió, rehacer taller con `sync.sh` y repetir). Sonido afinado (menos graves, más presencia) y `montar102.sh TALLER` ya saca completo, _SUBIR, _VER y clip especial. Arreglado además: profundidad mal en el primer fotograma de cada navegador (`scene102.js`), cuerda en la nariz (8,5–9,2), sello de la gallina, ventana de 20,87 y cielo vacío de 59 s.

**102, 27-12-2026, 03:40 UTC:** 1.ª revisión: el revisor lo echó atrás por 6 traspasos cortos más (lista en `102_frontera/REVISION_1.md`). Corregidos todos los graves, el plato contra la viga, la boina cortada, la cuerda que desaparecía al tragarse la cárcel y el hueco entre boina y patilla. No se tocan (están en lo aprobado): mejillas rosadas de la cara contenta, hermano al borde del sofá. Portada y textos HECHOS. Repintando; después: `montar102.sh` → comprobador con la hoja a mano → 2.ª vuelta del revisor → entrega → borrar la tarea programada.

**✅ 102 «LA FRONTERA», 27-12-2026, 05:00 UTC: ENTREGADO SIN VOZ** (completo, _SUBIR, _VER, clip de la cárcel, portada y textos; están en `102_frontera/video/`, menos el completo, que pesa 120 MB y se saca con `montar102.sh`). 2.ª vuelta del revisor: quedaba un traspaso (40,77–41,03, la nuca se comía el poste) y leves en 5,07, 16,10 y el plato de 63,1–63,5; corregidos después y mirados fotograma a fotograma por el director (el revisor no los ha vuelto a ver). Comprobador: 0 errores salvo la hoja a mano (`102_frontera/revision_a_mano.txt`, 13 puntos sin marcar: voz, oído y cosas aprobadas). NADIE HA ESCUCHADO el sonido. Pisadas limitadas a una cada 0,13 s por personaje (sonaban a repiqueteo). FALTA: que el usuario lo vea, y su MP3 si quiere voz (entonces ajustar tiempos y repintar). Pendiente de su opinión: mejillas rosadas de la cara contenta (tiene dicho «sin coloretes», pero estaban en los bocetos aprobados).
**Lección de traspasos (102):** `traspasos.js` no ve los agujeros que abre `libre`; `libre` en una mano que agarra algo cercano abre un agujero redondo en el objeto. De espaldas o con el objeto delante: `zBias` muy negativo y `libre` solo en los pies. Mirar siempre a tamaño real, no fiarse solo del medidor.

**⛔ VOCES, 27-12-2026 (el usuario): «No edites nada visualmente. Solo pones la voz cuando te la dé».** Vale para los vídeos ya hechos sin voz (95, 96, 100, 102…): NO repintar ojos, personajes ni escenas; solo colocar su MP3 sobre las imágenes que hay (método del 92: `92_lavandero/three/encaja92.py`), con los subtítulos y la mezcla. Orden recomendado para grabar: 100, 96, 95. El 102: «El de la frontera todavía no» → en espera. Preguntado si el 92 con voz está subido; sin respuesta.

**✅ 95, 96 y 100 CON VOZ, 27-12-2026:** entregados `*_con_voz_{SUBIR,VER}.mp4` (el 100, también completo) con los MP3 del usuario (`audio/vozNN_original.mp3` de cada proyecto). La imagen es la misma bit a bit (`-c:v copy`), con los subtítulos ya grabados. Método para los demás: `proyectos/voz_sobre_hecho/encaja.py` (coloca la voz, máx. ±7 %; el 95 con `AIRE=.01,.02,.03,.00`, los otros `.02,.03,.07,.03`, `MINT=.97`) → `audioNN.py CARPETA/V.wav` → `pega.sh`. Voz y subtítulo: mediana <0,1 s; el peor del 95, 0,43 s (5–7 s). Medido, NADIE lo ha escuchado. Falta su opinión y saber cuáles publica.

**95, 96 y 100, PAUSAS (27-12-2026, el usuario: «Ajusta las pausas»):** al clavar cada frase a su subtítulo las pausas salían desiguales. `encaja.py` ahora reparte las pausas para que se parezcan a las de su audio (la voz puede ir 0,2–0,4 s separada del subtítulo; los golpes, clavados). Ajustes usados: 95 `HOLG=.26 LIM=.5 MINT=.97 MAXT=1.10`; 96 `MINT=.94 MAXT=1.07`; 100 `MINT=.95 MAXT=1.07`. Vueltos a entregar con los mismos nombres; los anteriores no valen. Límite: el 95 tiene 74 s de voz para 67 s de vídeo, así que el principio (5–14 s) sigue algo seguido. REGLA: usar siempre este reparto.

**LA OFICINA, 28-12-2026:** el usuario preguntó «si nuestro canal fuera una empresa, cuántos trabajadores tendría» (respuesta: 12) y pidió «una especie de escenario, la vista desde arriba con las habitaciones de cada trabajador, cada uno una personita, y cada sala ambientada en algo que me gusta». Hecha: página en 3D (`proyectos/oficina/`: `index.html`, `salas.js` = las 12 salas, `trabajadores.js` → `sprites.js`; fotos con `mira.js`, prueba de uso con `prueba.js`, servidas en localhost:8123). Como sus aficiones no están apuntadas, las salas son vídeos del canal: frontera (dirección), titiritero, fusil doblado, barbero, barco torcido, heladero, bomba que rebota, bailarín, dormilón, arpista, lavandero y banco (revisor). Se le han pedido sus aficiones para cambiar salas. ESPERANDO SU OPINIÓN. También sin respuesta la idea 104 «El reloj» (preguntó «¿estas son ideas como la de la frontera?» y cortó).
**IDEAS, 27-12-2026:** al usuario le gustan las diez inventadas de la tanda 78 (`references/ideas_guardadas.md`). La siguiente que quiere: «LA RAYA AMARILLA» (el furgón blindado y la grúa). Falta escribir el guion y que lo apruebe.

**105 «LA RAYA AMARILLA», 27-12-2026:** SIN EMPEZAR, ficha creada (`proyectos/105_raya_amarilla/FICHA.md`). Lo siguiente: guion y esperar su «sí». Las normas de este estilo están ahora en la skill: `references/video_absurdo.md`.

**105 «LA RAYA AMARILLA», 27-12-2026 (chat nuevo):** «Empieza el vídeo de la raya amarilla. Y dame los bocetos». Guion v2 HECHO y pasado por el crítico (200 palabras, `textos/guion_105_raya_amarilla.txt`), enseñado; ESPERA SU «SÍ». Cambios sobre la idea: la multa la pide él (los guardias solo ven el rectángulo vacío), las llaves las llevan los guardias y el furgón se lo arrancan en el depósito, y al final la señora de la cola le copia el truco. Reparto (13 personajes nuevos) y 10 bocetos enviados (`proyectos/105_raya_amarilla/bocetos/105_bocetos_1.jpg`, `105_reparto.jpg`). En marcha: arreglos de esos 10 (sobre todo el 18, momento especial) y los 13 que faltan → crítico → enviar. Pintar: `TRAZO=1 PJN=1 bash three/boc.sh TALLER 01,05`. Falta su opinión de guion, personajes y bocetos, y su MP3.

**105, 27-12-2026, su opinión de los 10 bocetos:** «El escenario y los objetos de la mano como la brocha o más cosas» (quiere mejorarlos; no dijo cómo). Decorador rehaciendo objetos con la tinta de los personajes y escenario con más luz, color y detalle: primero 01, 09, 13 y hoja de objetos; luego el resto. Del guion y de los personajes no ha dicho nada: sigue faltando su «sí».

**105, 27-12-2026 (noche):** «Haz el vídeo. Noto como que los personajes no están dentro del mundo». Es el «sí» al guion y a los personajes: SE HACE EL VÍDEO ENTERO sin voz, sin parar a enseñar más bocetos. Integración arreglada en el motor (`SILU`, `CONTACTO`, `METIDO`). Encargo de esta fase: `proyectos/105_raya_amarilla/ENCARGO_FASE2.md`. En marcha: decorador (los 23 planos con luz, sombra y cosas por delante) y animador. Después: sonido → render → comprobador → revisor → entrega. Falta su MP3.
**105, 27-12-2026 (estado):** animación ENTERA hecha (67,03 s, 2.011 fotogramas, 0 cortes salvo el bucle; `three/SUCESOS105.md`). El director la ha revisado a 2 fotos por segundo y el animador corrige 12 fallos: PAGADO se lee solo al decir «pagó la multa»; luz de día en el café; nada de brocha 3D; puño en la brocha de la señora; la cámara no atraviesa el banco; gancho más cerca. A la vez, el sonidista escribe `three/audio105.py`. Después: render (`bash three/sync.sh TALLER; python3 video105.py frames sub > fV.json; node render105.js full 2`), `montar105.sh`, comprobador, revisor y entrega. El final es junto al bar, decisión del director.

**VISITAS (captura de YouTube Studio del usuario, 27-12-2026, 22:08):** 100 barco 4,3 mil en 4 h (298 me gusta) · 92 lavandero 71 mil en 1 día (924) · 91 barbero 68 mil en 2 días (905) · 87 bomba que rebota 27 mil en 3 días (1,1 mil) · 85 mina 24 mil en 4 días (1 mil) · 88 arpista 636 mil en 8 días (15 mil). PUBLICADOS: el 92 (26-12) y el 100 (27-12), no volver a proponerlos. Queja: «algo está fallando en los últimos vídeos… los anteriores llegaban a 2 millones, 3 millones».
- Comparado: el 80 llevaba 300 mil en 4 días y acabó en 2,1 M, así que el 92 va a un ritmo parecido; no darlo por muerto. El 84 (40 mil) salió antes que el 88: ya había flojos entre los buenos.
- Pistas (NO pruebas; faltan retención y «vistos frente a deslizados»): el mismo guion con otros nombres (el 91 es casi el 86: cuerda en el gatillo, francotirador, sargento «…y tú…», mote, «Verás: es como»), y cinco publicados en cinco días.

**RETENCIÓN (capturas de YouTube Studio del usuario, 27-12-2026, 22:20):** se quedaron viendo / retención media: 86 dormilón (3,4 M) 79,5 % / 0:57 de 1:03 (90,4 %) · 91 barbero (68 mil) 81,8 % / 0:59 de 1:10 (85,1 %) · 85 mina (24 mil) 84,6 % / 1:01 de 1:10 (88,4 %). → El ARRANQUE NO es el problema: los flojos retienen al principio igual o mejor que el de 3,4 M. Se descarta la sospecha «el barbero falla por el gancho». El dormilón publicado dura 1:03 (el nuestro, 1:06): lo acortó el usuario. El barbero pierde gente unos 6 s antes de acabar; el dormilón aguanta hasta el último segundo.
- Medido en las curvas: empiezan en ≈169 % (86), 149 % (91) y 145 % (85): el dormilón se repite más. Final corto → regla en `video_absurdo.md`. No explica por sí solo la diferencia de visitas; falta ver «Cobertura» (veces mostrado en el feed) del 85 y del 86. Mi sospecha de que la gente se cansa del mismo guion pierde fuerza: no lo saltan más.
- **86 «El dormilón»: 4 MILLONES de visitas** (dicho por el usuario, 27-12-2026, noche; antes 3,4 M). El mejor del canal, y sigue subiendo.
- **COBERTURA (capturas, 27-12-2026, 22:25):** 86: 4,0 M en 11 días, «3,9 M más de lo habitual»; 97,1 % feed de Shorts, 1,6 % búsqueda. 85: 24,5 mil en 4 días, «casi igual que siempre» (la franja normal del canal a 4 días llega hasta ≈480 mil); 96,9 % feed, 1,5 % búsqueda. → No hay señal de bloqueo: mismo origen de visitas, y YouTube considera normal la mina. Lo excepcional son los virales. El reparto de la mina se paró el primer día.

**105, 27-12-2026, 23:20 UTC:** primer render entero hecho y montado (`proyectos/105_raya_amarilla/video/`, 67,03 s sin voz). NO ENTREGADO: el revisor encontró 5 fallos graves (gruista que atraviesa la cabina, salto al volante, piernas en X, prismáticos sin agarrar, mancha que gira con la brocha) y la oficina con los personajes a medio meter en el sitio. Notas en `REVISION_1.txt`. El animador hace la segunda tanda; después se repintan solo los fotogramas que cambian, se monta, comprobador y entrega.
Pendiente de preguntarle: si acorta el final (de «pagó la multa» al último fotograma van 8,6 s; la regla nueva de retención dice 3 s salvo que el remate sea la resolución).
**105, 28-12-2026:** se queja de que tarda más que nunca (ver `quejas_usuario.md`). Pendiente para el siguiente vídeo: medir qué frena el dibujo del taller del 105 (sin medir aún; candidatos: sombras de silueta de los personajes, 3 navegadores en vez de 4) antes de reutilizarlo.

**105, 28-12-2026, 00:35 UTC:** render de la segunda tanda completo y montándose. El usuario vio los primeros 25 s y pide mejorar la acción de PINTAR del gancho (0–3 s). El animador la rehace y saca un clip de 3,5 s; se le enseña, y después se repinta solo ese trozo. Sin respuesta aún sobre la melodía.

**Comprobador, 28-12-2026:** nuevo `scripts/pruebas_escena.py` (`--escena fV.json`) con 7 pruebas nacidas del 105, prueba de luz de un fotograma, y saltos y apariciones afinados. Calibrado con el 105 malo y el arreglado: encontró dos fallos que nadie había visto (piernas del guardia largo 25,7 s y toldo del bar 60,4 s), pasados al animador. Queda una falsa alarma conocida: `gg` a 9,93 s (lo tapa el furgón).

**LA OFICINA v2, 28-12-2026:** a la v1 (salas de los vídeos, muñecos del canal) respondió: «Nono pero que las salas no tengan que ver con los vídeos. Sino realistas y los personajes que sean trabajadores reales. Con su vestimenta adecuada». REHECHA entera: `proyectos/oficina/piezas.js` (muebles y personas en metros), `salas.js` (12 oficios: dirección, dos de guion, personajes, maquetas, luz, captura de movimiento, animación, cámara, sonido, montaje, revisión), `index.html`. Es una página privada suya en claude.ai («La oficina de Archivo Raro»). La v1 queda solo en el historial de git. Sus aficiones siguen sin apuntar: se le han pedido para decorar las salas. ESPERANDO SU OPINIÓN.

**105, 28-12-2026, 01:20 UTC:** gancho rehecho y enviado (`video/105_clip_pintar.mp4`), ESPERANDO SU SÍ. Con el sí: `sync.sh` al taller, `video105.py frames sub > fV.json`, repintar 0–149, 744, 769–807, 831 y 1780–1812 (los demás `.h` se dan por buenos con `iguales.js`, porque cambió scene105.js), `montar105.sh`, comprobador con `--pistas --escena --revision` y entregar. El sonido ya está al día en `audio105.py`.

**105, 28-12-2026, 01:30 UTC:** NO le gustó el clip del gancho: «súper rápido, raro, no engancha». El animador lo rehace con una sola acción tranquila (tres lados ya pintados, él pinta el último a paso normal). Clip nuevo: `scratchpad/clip_pintar2.mp4`; el sonido del gancho en `audio105.py` (función `ag`) habrá que ajustarlo a los tiempos nuevos.

**105, 28-12-2026, 02:00 UTC:** segundo gancho (una sola acción tranquila) enviado: `video/105_clip_pintar_2.mp4`, ESPERANDO SU SÍ. Repintar con el sí: 0–166, 744, 769–807, 831 y 1780–1812. Sonido ya ajustado.

**105, 28-12-2026, 02:10 UTC:** dijo SÍ al gancho tranquilo. Repintando 332 fotogramas y montando; después comprobador con `--pistas --escena --revision` y ENTREGA.

**105, 28-12-2026, 09:55 UTC: ENTREGADO SIN VOZ** (67,03 s, `_VER`, `_SUBIR`, completo fuera de git por tamaño y clip del sellazo; portada y textos ya enviados). Comprobador: 0 errores técnicos; 6 puntos a mano sin marcar (`REVISION_2.txt`): voz (2), su opinión del sellazo, botas altas en el de la brocha/inspector/señora, sonido sin escuchar, repaso uno a uno a tamaño real. FALTA: su opinión, su MP3 de ElevenLabs (`three/voz105.json` recoloca todo, luego sonido y render de lo que cambie), si gusta la melodía y si se quita la frase 13 (recomendado dejarla). Siguiente vídeo: medir qué frena el render (27–31 fotogramas/min).

**105, 28-12-2026:** pidió el sello «mucho más básico, sin explosión». Rehecha la frase 10 (43,7–50,4 s, fotogramas 1311–1513): sello normal, PAGADO, enseña que no tiene llaves. Quitado el sellazo del código y del sonido. Repintando y montando; luego reentregar. Siguen abiertas: melodía, botas, frase 13, voz.

**105, 28-12-2026, 10:35 UTC: REENTREGADO** con el sello sencillo (clip `105_clip_sello.mp4`). Comprobador: 0 errores técnicos. Arreglado un fotograma tapado por un poste (49,0 s) y añadida esa prueba (0 falsas alarmas en 11 vídeos). Esperando su opinión del sello, melodía, botas, frase 13 y la voz.

**105, 28-12-2026, 11:55 UTC: VOZ RECIBIDA** (`audio/voz105_original.mp3`, Rico, eleven v4, 65,9 s). Sin permiso para huggingface: los tiempos se sacan con `three/voz105.py` (espeak-ng + DTW, en local) → `voz105.wav` y `voz105.json`; aire extra tras «paga», antes de «La grúa», «fijamente…» y «sello…». Vídeo de 67,9 s (2.037 fotogramas), `pruebas_escena` 0 errores. Se repinta entero en `scratchpad/tvoz`; luego `montar105.sh` (saca los `_con_voz`), `pistas105`, comprobador y entrega.

**105, 11:52 UTC:** prueba rápida con voz enviada; el usuario dice «Hazlo como decías tú»: seguir con el pintado bueno a los tiempos de la voz (en marcha en `scratchpad/tvoz`, luego montaje y comprobador solos) y entregar.

**105, 12:05 UTC:** el usuario: «También en el mismo render ajusta la voz y sus pausas». `voz105.py` ahora iguala el volumen por trozos (5,3 → 1,9 dB) y pone cada pausa a medida (tabla PAUSA: 0,24 entre frases, 0,15 en comas, 0,4–0,7 solo en acción o chiste). 66,3 s, 1.989 fotogramas. Render definitivo relanzado en `scratchpad/tvoz`.

**105, 12:33 UTC: 2.ª GRABACIÓN (la buena)** `audio/voz105_original2.mp3`, sin corchetes («queda bien») y con «Son SOLO dos minutos» en las dos frases (cambiado en guion, subtítulos y textos). Se usa entera: `voz105.py` la encaja en el ritmo ya pintado (`voz105_ritmo.json`) hasta el sello y desde ahí sigue su ritmo; solo se repintan 923 de 2.027 fotogramas. Vídeo de 67,6 s. Render + montaje + comprobador en marcha (`scratchpad/final/todo.sh`).

**105, 28-12-2026, 13:10 UTC: ENTREGADO CON VOZ** (2.ª grabación, 67,6 s, −15,2 LUFS): `video/105_raya_amarilla_con_voz_{VER,SUBIR}.mp4` (el completo, 115 MB, fuera de git), portada y textos. Comprobador: 0 fallos técnicos; a mano quedan botas altas (sin respuesta del usuario), sonido sin escuchar y repaso uno a uno a tamaño real. Falta: su visto bueno.

**105, 28-12-2026: APROBADO por el usuario («Está bien»).** Vídeo 105 cerrado. Pidió otra idea: propuesta **E1, EL DIBUJO** (tanda 79 en `ideas_guardadas.md`), sin respuesta. Siguiente vídeo (106): chat nuevo; pedir la voz ANTES del pintado final.

**102 «LA FRONTERA», 28-12-2026, 13:35 UTC: VOZ PUESTA** (`audio/voz102_original.mp3`, Rico, 68,7 s). Sin tocar la animación (0 estados cambiados): `three/voz102.py` coloca cada trozo de voz sobre lo pintado, con pausas a medida y el volumen igualado; solo se recolocan los subtítulos (`voz102_subs.json`, 373 fotogramas). Repintado idéntico al entregado, comprobado en 12 fotogramas. Render + montaje + comprobador en marcha (`scratchpad/t102v`); luego entregar `_con_voz`.

**102, 28-12-2026, 13:50 UTC:** el usuario, tras oír la voz puesta encima del vídeo ya pintado: «Ajusta las pausas». Ahora `three/voz102.py` pone las pausas a medida (0,24 entre frases, 0,13–0,18 dentro, 0,3–0,5 en remates, 0,8 en el mordisco) y el vídeo se recoloca con `voz102.json`: 67,4 s, 2.023 fotogramas, mismos dibujos y acciones. Render + montaje + comprobador en marcha (`scratchpad/final102/todo.sh`, taller `t102v`); después entregar `_con_voz`.

**102 «LA FRONTERA» CON VOZ: TERMINADO Y ENTREGADO, 28-12-2026.** 67,43 s, 2.023 fotogramas, −15 LUFS. `video/102_frontera_con_voz_{VER,SUBIR}.mp4` en git (el completo, 118 MB, no cabe). Comprobador: 8 errores, sin corregir porque el usuario pidió no tocar lo visual de este vídeo: gancho con cámara rápida (norma posterior al vídeo), piernas en X en 5 momentos (16,4 · 17,5 · 33,7 · 40,9 · 53,5 s), quejas de la lista a mano sin repasar, y la luz de 10,4 s, que es el flash de la foto de la vaca (buscado). Sonido medido, no escuchado. Falta su visto bueno.

**QUÉ PUBLICAR, 28-12-2026 (16:40 de Madrid):** preguntó «qué vídeo publico hoy». Recomendado el 105 LA RAYA AMARILLA (hoy) y el 102 LA FRONTERA el miércoles 30 a las 16:00. FALTA que confirme si los ha subido: preguntarlo antes de volver a proponerlos. Apuntar visitas cuando las diga.

**GUERRAS O ESTILO NUEVO, 28-12-2026:** el usuario pregunta si se apartan los de guerra («no están subiendo visitas») y se pasa del todo al estilo de La raya amarilla y La frontera. Mi respuesta: aparcarlos, no borrarlos. No hacer guerras nuevas ni grabar más voces (89, 90, 93, 94, 97, 98, 99) de momento; 95 y 96, ya con voz, de reserva. Prueba: subir 105 y 102 y comparar a los 2 días con el 91 (68 mil) y el 92 (71 mil en 1 día). Ojo: los récords (86, 82, 80) son de guerra y del estilo nuevo aún no hay datos. FALTA su decisión.

**DECIDIDO, 28-12-2026 («Vale»):** guerras aparcadas, 95 y 96 de reserva, y a comparar 105 y 102 a los dos días. Después pidió que le repitiera las ideas de bancos (las mismas, sin nuevas): J1, H1, H3, F1, G3, G4 y G10. Sin elegir todavía.

**HORAS DE ACTIVIDAD (captura de YouTube Studio del usuario, 28-12-2026, hora de España, últimos 28 días). MANDA SOBRE «martes–viernes a las 16:00»:** máximo L y M 21–23 h · X 21–24 · J 20–24 · V 18–24 · S 17–24 · D 18–24; también de 0 a 1 (L, V) y de 0 a 2 (S, D). De 6 a 14 h, casi nadie. Publicar 1–2 h antes: L, M y X a las 20:00, J 19:00, V y D 17:00, S 16:00. El propio YouTube avisa de que la hora no afecta a largo plazo. Recomendado: 105 hoy lunes a las 20:00; 102 el miércoles a las 20:00.

**105 PUBLICADO (28-12-2026, dicho por el usuario):** «está subiendo las visitas más lento q los demás». Sin cifras todavía. No volver a proponerlo para publicar. Pedidas: hora de subida, visitas, «se quedaron viendo» y retención media.
- 28-12-2026: el entorno ya permite buscar en YouTube (títulos y visitas; no se ven los vídeos). TikTok abre, pero no deja buscar. N1 LA RENDIJA rechazada por estilo; recomendada M1 EL VALS, a la espera de que elija.
- 28-12-2026: tanda 88 propuesta (P1 LA HORA REPETIDA recomendada, P2 EL PIJAMA, P3 LA DIETA), a la espera de que elija.
- 28-12-2026: tanda 89 propuesta, de canales en inglés (Q1 LOS DOBLES recomendada, Q2 EL GORILA, Q3 LA ALCANTARILLA), a la espera de que elija.
- 28-12-2026: tanda 90 propuesta (R1 LA FRUTA recomendada, R2 LA MONEDA, R3 EL HOTEL), a la espera de que elija.
- 28-12-2026: NICHO ACTUAL dicho por el usuario: bancos, robos, cárceles y cosas tipo RicksClips, sacadas de canales en inglés poco conocidos (1–8 M). Tanda 91 propuesta (S1 EL METRO recomendada, S2 EL ARROZ), a la espera de que elija.
- 28-12-2026: tanda 92 propuesta (T1 EL DORADO recomendada, T2 LA ÚLTIMA CENA), de Nathanooss (82 mil suscriptores). S1 EL METRO sigue disponible, pero The Outliners tiene 2 M de suscriptores. A la espera de que elija.
- 28-12-2026: guardadas LAS MEJORES 10 (tanda 93, U1 LA PUERTA PINTADA recomendada, U2 EL DATÁFONO segunda). A la espera de que elija; guion en chat nuevo.
- **29-12-2026: 107 «LOS BARROTES» ENTREGADO Y APROBADO** («No arregles ninguna, está bien así»). Todo en `proyectos/107_barrotes/FICHA.md`; textos en `textos/publicar_107_barrotes.txt`. No publicarlo justo después del 106. NORMA NUEVA: con cada vídeo nuestro, el enlace del original (https://www.youtube.com/shorts/8S33JTpQq24 en este). SIGUIENTE: elegir idea para el 108 (guardadas en `ideas_guardadas.md`).
- **29-12-2026: el usuario ELIGE «El mismo cajero» = vídeo 108** («Haz el del cajero. Mira el guion q tiene y sus animaciones»; personajes nuevos). Guion v6 (con localizador y baños, pedidos por él), con los mismos escenarios del original pero en un ESTADIO (rechazó el bar, la casa y la cama) (roba el cajero DIECINUEVE veces, no diecisiete: lo pidió él) en `textos/guion_108_cajero.txt`, APROBADO («Ve haciendo bocetos»); 17 BOCETOS TERMINADOS Y ENSEÑADOS (`bocetos/c_usuario_1..3.jpg`): le parecieron «muy infantiles» los dos cajeros y se han rehecho más básicos y serios, como los del original (v3); MP3 recibido y VÍDEO ENTERO MONTADO Y ENVIADO con la lista de fallos: espera que el usuario diga cuáles se arreglan. Todo en `proyectos/108_cajero/FICHA.md`; el original analizado, en `ORIGINAL.md`.
- (Anterior, ya cumplida) **29-12-2026: VÍDEO 108, eligiendo idea.** Enseñadas con enlace, en este orden: W2 EL MISMO CAJERO (recomendada: sin cárcel ni pintura, dibujo como el nuestro), U4 EL DORADO, U5 EL REHÉN, U2 EL DATÁFONO, U6 LA ÚLTIMA CENA. A la espera de que elija. Datos nuevos al final de `ideas_guardadas.md`.
- (Anterior, ya cumplida) **29-12-2026: MONTANDO EL 107** (llegó el MP3; «monta el vídeo entero… sigue sin esperar mi respuesta»). Estado al día en `proyectos/107_barrotes/FICHA.md`. Motor de partida para el siguiente vídeo: `107_barrotes/three` (lleva arreglada la franja de los bordes, `CORRE` en comp107.html, y `voz107.py` coloca las pausas solo).
- **29-12-2026: el usuario ELIGE «Los barrotes» = vídeo 107** («Mira el guion suyo y básate»). Guion v2 APROBADO en textos/guion_107_barrotes.txt. El usuario llevará el MP3 a un chat nuevo para montar el vídeo entero: seguir `proyectos/107_barrotes/FICHA.md`.
- 29-12-2026: RECHAZA la del Uber (Roblox, otro nicho). Quiere monigotes como los nuestros y ganchos como los de RicksClips. Recomendada W1 LOS BARROTES (tanda 95, canal Decktales1); segunda, W2 EL MISMO CAJERO. A la espera de que elija.
- 28-12-2026 (noche): el usuario preguntó si el guion del 106 era el mismo que el inglés (se le dijo la verdad: misma historia base, chistes nuestros) y pidió otra búsqueda. Recomendada V1 EL UBER (tanda 94, canal Toromation). A la espera de que elija.
- **28-12-2026 (noche): 106 «LA PUERTA PINTADA» TERMINADO CON LA VOZ Y ENVIADO.** A la espera de que el usuario lo vea entero y diga qué cambia. Todo en proyectos/106_puerta_pintada (ver FICHA.md). Corregido al revisar: pincel por la cara al principio, piernas pintadas sobre la sábana, brazo por la cara al robar la gorra, caja de herramientas de otro tamaño, preso cortado cuando entra el carro (17 s). Pendiente de su oído: tono de los diálogos y sonido. El aviso «tuctuctuc» era falso: coincidencia de voz y música.
- (Nota anterior, ya cumplida: la voz llegó) **MONTANDO EL 106** («Monta el vídeo» = guion v1 aprobado). Código completo en proyectos/106_puerta_pintada/three (escenas106.py = actuación y cámara, escenario106.js = celda y casa, audio106.py = sonido). Render: `bash sync.sh TALLER; cd TALLER; python3 video106.py frames sub > fV.json; node render106.js full 3` (≈45 min, se relanza y sigue) y `bash montar106.sh TALLER`. Portada y textos hechos. FALTA la voz del usuario (MP3 de ElevenLabs): al llegar, voz106.py, repintar y montar.
- 28-12-2026: el usuario ELIGE «La puerta pintada» = vídeo 106. Guion v1 en textos/guion_106_puerta_pintada.txt, a la espera de su «sí» y del MP3. Después, bocetos.
- **29-12-2026 (lo último): 108 entregado, «normalito», SE QUEDA COMO ESTÁ.** Norma para el próximo: planos más abiertos (final de `quejas_usuario.md`). IDEA para el 109: X1 LOS ZAPATOS no llegaba al millón («que tengan al menos 1 millón o más»); Y1 EL PERDÓN rechazada por ser de RicksClips («te dije q de ese no»); Z1 LOS CINCO DEL COLLARÍN (tanda 98 de `ideas_guardadas.md`) GUARDADA por el usuario («Esta idea guárdala»); aún no ha dicho que se haga. Pidió el vídeo 107 para subirlo, con sus textos. Después: guion, bocetos (con planos ABIERTOS) y MP3.
- **30-12-2026: «Busca 3 ideas muy potentes para hacer».** Enseñada la tanda 99 (`ideas_guardadas.md`): AA1 LOS CINCO LADRONES DEL GARAJE (recomendada), AA2 LA HERENCIA DE LA VIEJA, AA3 EL PUENTE QUE SE HUNDE. A la espera de que elija para el 109.
- **30-12-2026: tanda 99 RECHAZADA** («no tienen nada q ver con nuestro nicho. Además no encajan»). Regla nueva en `quejas_usuario.md`: el protagonista es el ladrón o el preso. Enseñada la **tanda 100**: AB1 EL HUEVO (recomendada), AB2 EL DORADO, AB3 EL UNIFORME DE ROTULADOR; y EL CARTERISTA avisando de que en español ya tiene 694 mil. A la espera de que elija para el 109.
- **30-12-2026: tanda 100 RECHAZADA** («tampoco encajan»; quiere originales de ≈1 min, o de 2 si se pueden recortar). Enseñada la **tanda 101**: AC1 LAS DUCHAS FRÍAS (recomendada), AC2 EL DEL CHALECO AMARILLO, AC3 LA GIOCONDA Y EL COCHE VIEJO, y AC4 con aviso. A la espera de que elija para el 109.
- **30-12-2026: GUARDADA AC1 LAS DUCHAS FRÍAS.** Pidió «5 ideas potentes y que seamos los primeros en español». Enseñada la **tanda 102**: AD1 EL CORTE DE PELO (recomendada), AD2 LA FURGONETA, AD3 EL CIEGO, AD4 EL CAMIÓN DE GRAVA, AD5 LA BARBERÍA EQUIVOCADA. A la espera de que elija para el 109.
- **30-12-2026: tanda 102 RECHAZADA** («no son cosas absurdas, son como historias»). Enseñada la **tanda 103** (absurdas): AE1 EL CUADRO (recomendada), AE2 LA CELDA ROSA, AE3 MEDIA CABEZA, AE4 LA GRÚA, AE5 LAS MIL MONEDAS. Solo AE2 y AE3 pasan del millón. A la espera de que elija para el 109.
- **30-12-2026: AE3 MEDIA CABEZA rechazada** (no es de nuestro nicho); dice que «alguna está bien». Añadidas AE6 LAS PAREDES GORDAS (recomendada ahora) y AE7 LA ALARMA. Falta que elija para el 109: AE1, AE2, AE4, AE5, AE6 o AE7.
- **30-12-2026: MÍNIMO 500 mil visitas en el original** (mejor 1 M); por debajo no se enseña. Tanda 104 enseñada: AF1 LA CELDA QUE ENCOGÍA (recomendada), AF2 LA PISTOLA VACÍA, AF3 LA CASA DE COLORES, AF4 LA CELDA ROSA. A la espera de que elija para el 109.
- **30-12-2026: tanda 105 enseñada** (rechazó AF1 la celda que encogía): AG1 LA SOMBRA DONDE NO TE PUEDEN DETENER (8,7 M, recomendada), AG2 EL PRESO DEL JABÓN (1 M), AG3 UN PIE EN CADA PAÍS (840 mil). A la espera de que elija para el 109.
- **30-12-2026: rechaza AG1 la sombra** («historias surrealistas que no pasarían nunca»): solo trucos que podrían pasar de verdad. Lista viva «🏆 LAS MEJORES» arriba de `ideas_guardadas.md`, se actualiza en cada búsqueda. Tanda 106 enseñada: AH1 EL POLICÍA QUE DEJÓ ESCAPAR AL CONTRABANDISTA (2 M, recomendada, con copia española de 3.500), AH2 EL AGUJERO BAJO EL CAJERO (1,5 M); AH3 los postes del banco en espera (473 mil). A la espera de que elija para el 109.
- **30-12-2026: ELEGIDA PARA EL 109 la AH1** («La primera está bien»), con garbanzos y baúl de joyas en vez de grava y relojes. AH2 rechazada (historias de «If you…»). Guion v2 en `textos/guion_109_garbanzos.txt`, ficha en `proyectos/109_garbanzos/FICHA.md`. FALTA su «sí» al guion para pasar a bocetos.
- **30-12-2026: 109 «EL CAMIÓN DE PATATAS» TERMINADO Y APROBADO («Está bien»), pendiente de que él lo publique.** 65,2 s con su MP3. Vídeo `proyectos/109_garbanzos/video/109_patatas_con_voz_SUBIR.mp4`, portada `portada/portada_109.jpg`, textos `textos/publicar_109_patatas.txt`. El 110 parte de este motor y este acabado (`proyectos/109_garbanzos/three/` y `three_acabado/`). Para el gancho: caída desde el cielo, objeto clave que brilla y algo gracioso entre el segundo 4 y el 6.
- **30-12-2026, QUÉ PUBLICAR:** él dice «Okey» a subir hoy el 109 a las 20:00 y recuerda que queda el 106. Copias miradas hoy: **106 la puerta pintada**, solo una parecida con 1.300 visitas (dMKDHXFonSc, con puerta mágica); **102 la frontera**, ninguna igual (hay «¿Y si México moviera su frontera cada noche?», 49 mil en un día, otra historia: 8Cn4hh8Ry58); **107 los barrotes: YA PUBLICADO POR ÉL (29-12, AIP8CAbuxtI, canal @Archivoraro9): 144 mil visitas en 23 h, el mejor arranque del estilo nuevo**; hay otro igual en español de Desclasificadooo (vwy79Pep3U8, 236 mil en 20 h). Propuesto: 109 hoy 20:00, 106 el viernes 1 a las 17:00, 102 el domingo 3 a las 17:00, 108 después. Preguntar qué ha subido antes de proponer más.
- 30-12-2026: él sube el 109 hoy a las 19:00 (dice que a esa hora sus estadísticas marcan mucha audiencia). Preguntar visitas y retención a los dos días.
- 30-12-2026, 109: mejor fotograma para la portada en YouTube, el del segundo 3,8 (`portada/frame_3s8.jpg`). Preguntado si se dejan 16 etiquetas como norma (las del dormilón, 86); dijo que SÍ: siempre 16. Textos del 102, 106, 108 y 109 ya con 16.
- **✅ 109 «EL CAMIÓN DE PATATAS» PUBLICADO (30-12-2026, hacia las 19:00, dicho por el usuario).** No volver a proponerlo. A las 19:13 aún no salía en la lista pública del canal (puede tardar). Pedir visitas y retención el 1-1. Siguiente: 106 el viernes 1 a las 17:00; 102 el domingo 3 a las 17:00; 108 el martes 5 a las 20:00.
- **VISITAS (lista pública de @Archivoraro9, 30-12-2026, 19:13):** 107 barrotes 146 mil (1 día) · 105 raya amarilla 72 mil (2 días) · 100 barco 32 mil · 92 lavandero 79 mil · 91 barbero 72 mil · 87 bomba 27 mil · 85 mina 24 mil · 86 dormilón 4,3 M.
- **TÍTULOS: él los cambia al publicar** a una frase corta y sencilla, sin puntos suspensivos («Pintó los barrotes de su celda», «Pintó una raya amarilla alrededor de un furgón»). Proponerlos ya así.
- **109 en YouTube:** https://www.youtube.com/shorts/38AaHZDvg1c · subido el 30-12 a las 19:12 (el 107, a las 19:26 del 29; el 105, a las 20:04 del 28). Título que puso: «Dejo escapar al mejor ladrón de joyas» (sin tilde: avisado). A los 5 min, 1 visita, y el usuario enfadado («99 menos de lo normal»): dicho que no lo borre ni lo resuba y que mire a la hora. Visitas del canal: `https://www.youtube.com/feeds/videos.xml?channel_id=...` (sale el `externalId` en la página del canal).
- **109, PRIMEROS 37 MINUTOS (captura de Studio del usuario, 30-12-2026, 19:49):** 563 visitas, 10.º de 10. Los otros a los mismos 37 min → total hasta hoy: barrotes 1,7 K → 147 mil · 25 fusiles 1,2 K → 640 mil · fusil a la espalda (91) 1,0 K → 72 mil · sábanas (92) 999 → 79 mil · fusil al dedo (86) 867 → 4,3 M · barco (100) 866 → 32 mil · raya amarilla (105) 700 → 73 mil · mina (85) 639 → 24 mil · bomba (87) 625 → 27 mil. El arranque NO ordena el resultado final. Pedidos «se quedaron viendo» y retención del 109.
- **[DESCARTADA: el 109 explotó esa misma noche] HIPÓTESIS del arranque flojo del 109 (SIN PROBAR hasta ver «se quedaron viendo»):** el 107 y el 105 empiezan en el fotograma 0 con el personaje GRANDE haciendo algo raro; el 109 empieza con una vista aérea, sin cara visible, y el sargento no se ve bien hasta el segundo 1. Si el dato sale bajo, norma para el 110: personaje grande y acción rara desde el fotograma 0, sin caída desde el cielo. Comparación: `proyectos/109_garbanzos/comparacion_arranques.jpg`.
- **30-12-2026: RADAR DE IDEAS hecho y probado** (`archivoraro_archivo/radar/`, ver `DIARIO.md`): 131 canales vigilados; primer informe en `radar/informes/2026-12-30.md`. Recomendada: el ladrón de gasolina, versión churrero (n.º 10 de «LAS MEJORES»). El 109, a las 19:58, 632 visitas; él no cree que el arranque sea el fallo.
- **RADAR, tarea diaria «Radar de ideas»: cada día a las 10:46 de Madrid** (primera, 31-12-2026), en sesión nueva con aviso al móvil. PENDIENTE del usuario: añadir el repositorio samueltorresstudio-create/claudejob en https://claude.ai/code/routines/trig_01NLxEa9Bv95f76i9eVYmJ5s ; sin eso puede que no encuentre el programa.
- **30-12-2026, tras el radar:** rechaza el churrero («tiene que ser de nuestro nicho»). Filtro de nicho puesto en `radar.py` y en `DIARIO.md`. Recomendada ahora: AH3, los postes del banco → «Les puso una alfombra roja a los ladrones». Sin respuesta.
- **30-12-2026, noche: el 109 «está explotando, triplica al primero»** (dicho por el usuario): la sospecha del arranque aéreo queda DESCARTADA; el picado desde el cielo y la maleta que brilla sirven para los próximos. Visitas exactas y retención, pendientes. El radar sigue en otro chat: `radar/PENDIENTE.md`.
- **30-12-2026, RADAR, punto 1:** ensayada la tarea diaria en una sesión nueva: funciona. Corregidas sus instrucciones para que baje solo lo del radar y vaya a la rama buena. Falta ver la primera ejecución real (31-12, 10:46) y que el usuario confirme que la tarea está en el entorno «Default». Siguiente: la clave de YouTube (punto 2 de `radar/PENDIENTE.md`), ya explicada al usuario; cuando diga que la tiene, abrirle el formulario seguro, nunca por el chat.
- **109, captura de Studio del 30-12-2026, 20:47:** 13,5 K en 95 min (×2,9 y 8,8 K más de lo habitual), +18 suscriptores, «los usuarios han saltado menos tu contenido». Plano los primeros 60 min (≈1,4 K) y subida fuerte del minuto 65 al 88; luego la línea se aplana. Retención aún sin datos (hasta 2 días).
- **109, PRIMERAS 2 h 38 min (captura de Studio, 30-12-2026, 21:50): 14,6 K, 3.º de 10** (a los 37 min iba 10.º). A la misma edad → total hoy: barrotes 18,7 K → 153 mil · fusil a la espalda (91) 16,7 K → 72 mil · fusil al dedo (86) 10,4 K → 4,3 M · sábanas (92) 9,6 K → 79 mil · 25 fusiles 7,9 K → 640 mil · raya (105) 6,8 K → 74 mil · mina (85) 4,0 K → 24 mil · barco (100) 3,5 K → 32 mil · bomba (87) 2,3 K → 27 mil. En la última hora solo +1,1 K (parón). Juzgarlo a las 24 h.
- **30-12-2026, RADAR, noche:** la clave de YouTube queda aparcada (no le carga la web de Google Cloud; no insistir). Arreglado el filtro, que escondía 3 de las 4 ideas que le gustan; prueba nueva `radar.py probar`. Sigue recomendada para el 110 la de los postes del banco. Falta ver la primera tarea real (31-12, 10:46).
- **30-12-2026, noche: «Haz un análisis a fondo y encuentra 3 minas de oro».** 196 canales vigilados y 4.075 Shorts repasados. Enseñadas MO1 EL PRISIONERO DE LA DUCHA FRÍA (recomendada), MO2 EL SOLDADO DEL PEAJE y MO3 LA ALFOMBRA ROJA (arriba de `ideas_guardadas.md`). Pista: sus 4 vídeos de más de 600 mil son de soldados con truco absurdo. El collarín, que tenía guardada, ya está en español con 995 mil. A la espera de que elija para el 110.
- **30-12-2026, noche: «Guarda la 2 y busca 20 minas de oro y guarda las mejores».** MO2 (el peaje) guardada. Revisadas 20 nuevas: 8 guardadas (G1–G8, arriba de `ideas_guardadas.md`), 6 en reserva y 6 descartadas. Recomendada G1, «Falló cien disparos seguidos». PENDIENTE: que elija la del 110. Antes del guion, ver el original entero y repetir la búsqueda de copias: hoy no se pudo (Gemini sin cupo, YouTube pidiendo «no soy un robot»). Casi 100 canales nuevos en el radar (293), con `pesca.py`.
- **109, opinión del usuario (30-12-2026, 22:50): los primeros 10 s van lentos y no enganchan.** Comparado: tiene razón (mismo encuadre del 2,5 al 12). Normas nuevas al final de `quejas_usuario.md`, obligatorias desde el 110. A las 22:44 el contador público marcaba 13.884.
- **30-12-2026, noche:** rechazó G1 como versión de su original («no tiene nada que ver»). Retirada. Se parecen de verdad G2, G4 y G5; recomendada ahora MO1, la ducha fría (6,2 M, original de un preso). PENDIENTE: que elija la del 110.
- **30-12-2026, noche: tanda G1–G8 RECHAZADA** («no tienen nada que ver con nuestro nicho»). Regla: el original ya tiene que ser del nicho. Tras repasar 79 originales del nicho quedan libres 4: AC1 ducha fría (recomendada), AD2 furgoneta, AG2 jabón y AF2 pistola vacía. PENDIENTE: que elija la del 110.
- **30-12-2026, noche:** no quiere que se le repita la ducha fría ni las otras 3 (no son su tipo de vídeo). Búsqueda nueva solo con el molde (50 mirados): ninguno nuevo llega a 500 mil. El mejor, el tanque rosa, 280 mil. El mínimo SIGUE en 500 mil: propuse bajarlo a 250 mil y le sentó mal; no volver a proponerlo. PENDIENTE: idea del 110, esperar al radar del 31-12.
- **30-12-2026, noche (sesión nueva):** pidió del informe del radar solo ideas nuevas, del nicho y del molde, con 500 mil o más y que no estén en español. En el informe, ninguna; en los datos del radar, una que el filtro tiró por error: H1 EL RETRATO DEL DICTADOR, 1,64 M [GqX4Whc45r0] (en `ideas_guardadas.md`). ENSEÑADA. PENDIENTE: que diga sí o no para el 110; antes del guion, ver el original entero (Gemini daba 429).
- **30-12-2026, noche:** H1 el retrato del dictador RECHAZADA («no encajan con nuestro canal»; el modelo son las patatas, la puerta pintada y los otros). Segunda búsqueda con ese molde: ninguna nueva con 500 mil o más. Preguntado si quiere que le invente una original con ese molde o esperar al radar del 31-12. PENDIENTE: idea del 110.
- **30-12-2026, noche: «No espero. Usa el radar ya».** Pasado entero (293 canales, 4.134 vídeos; Gemini sin cupo, filtro hecho a mano por título) + 40 búsquedas en inglés + 34 en otros idiomas. ENSEÑADA J1 EL PRESO QUE PIDIÓ MÁS VIGILANCIA (ruso, 530 mil, nTSF5QiEGDM; en `ideas_guardadas.md`). PENDIENTE: que diga sí o no para el 110 y ver el original entero, que falta su final.

- **30-12-2026, noche: pide 10 en INGLÉS.** Cuatro rondas (unas 460 búsquedas, 105.000 vídeos de unos 4.500 canales). Cumplen todo 2: EN1 el policía que escondió la señal (recomendada) y EN2 el que apagó el motor; EN3 y EN4 son de guerra, sin delito (en `ideas_guardadas.md`). PENDIENTE: que elija para el 110; antes del guion, ver el original entero y repetir copias.

- **30-12-2026, noche: EN1 a EN4 no encajan** (corrige la línea anterior: ninguna cumplía todo). Hoy, cero ideas válidas en inglés. PENDIENTE: idea del 110.

- **30-12-2026, noche: «Inventa 10».** Enseñadas IV1 a IV10 (en `ideas_guardadas.md`), recomendada IV1 el banco de madera. PENDIENTE: que elija para el 110; antes del guion, repetir copias a fondo.

- **30-12-2026, noche: «Piensa 20 más y dime las mejores».** Enseñadas IW1 a IW5 (en `ideas_guardadas.md`), recomendada IW1 el banco convertido en baño. PENDIENTE: que elija para el 110; antes del guion, repetir copias a fondo.

- **30-12-2026, noche:** guardó IW1 (el banco convertido en baño), pero pide TRUCO REALISTA como el de las patatas. Enseñadas TR1 a TR5 (en `ideas_guardadas.md`), recomendada TR1 la marea. PENDIENTE: que elija para el 110; antes del guion, repetir copias y confirmar el truco con una fuente.

- **31-12-2026:** TR1 a TR5 rechazadas («No son originales»). Enseñadas TM1 a TM3 (trámites reales, en `ideas_guardadas.md`), recomendada TM1 los números de la comisaría. PENDIENTE: que elija para el 110.

- **31-12-2026:** pide el estilo de LA FRONTERA. Enseñadas FR1 el preso que movió un río (recomendada) y FR2 la cárcel en casa de su padre (en `ideas_guardadas.md`). PENDIENTE: que elija para el 110.

- **31-12-2026:** FR1 y FR2 rechazadas («No molan»; el estilo no era «mover algo»). Enseñada LN1, se fugó y se quedó debajo de la cama. PENDIENTE: que diga si es ese el estilo; si no, preguntarle qué vídeo suyo se acerca más antes de seguir inventando.

- **31-12-2026:** el usuario explica el estilo (apuntado arriba en `guion_estilo_absurdo.md`, manda sobre lo demás). Enseñadas PQ1 el ladrón del pantalón (recomendada) y PQ2 el ladrón que dejaba anillos. PENDIENTE: que elija para el 110.

- **31-12-2026:** PQ1 y PQ2 rechazadas (copiaban el ejemplo); norma corregida en `guion_estilo_absurdo.md`. Enseñadas IL1 le quedaba un día de cárcel y se fugó (recomendada) e IL2 el garabato. PENDIENTE: que elija para el 110.

- **31-12-2026:** «Piensa 10 con un gancho potentísimo». Enseñadas GP1 a GP10 (recomendada GP1, le cambió las pilas a la bomba). De IL1 e IL2 no dijo nada. PENDIENTE: que elija para el 110.

- **31-12-2026:** GP1 a GP10 rechazadas (porqué normal). Enseñadas PL1 las farolas (recomendada), PL2 el mendigo y PL3 el zapato. PENDIENTE: que elija para el 110.

- **31-12-2026:** pide atraco de banco «como la del limón pero distinto». Enseñadas LB1 el móvil (recomendada), LB2 las cebollas y LB3 a cámara lenta. PENDIENTE: que elija para el 110.

- **31-12-2026:** analizado el vídeo del wifi pintado (10 M; en español 6,2 M), apuntado al final de `ganchos_rickscasa.md`. Nueva norma: primero la imagen. Recomendada para el 110: IW1, convirtió el banco en un baño (ya guardada por él). PENDIENTE: su «sí».

- **31-12-2026:** pidió los enlaces de las copias del wifi (dados) y «el mismo vídeo pero con otro giro, que no pinte la clave del wifi». Enseñada LL1, pintó en su casa dónde estaba la llave. De la del baño (IW1) no ha contestado. PENDIENTE: que elija para el 110.

- **31-12-2026:** «Piensa otra» (tras LL1, sin decir si le gustaba). Enseñada LL2, el ladrón que pintó «POLICÍA» en su casa. PENDIENTE: que elija para el 110.

- **31-12-2026:** «5 ideas más» (sin decir nada de LL1 ni LL2). Enseñadas GV1 a GV5 con gancho visual; recomendada GV1, la playa de la cárcel. PENDIENTE: que elija para el 110.

- **31-12-2026:** pide 5 «como la del vídeo, que pinte algo en su casa». Enseñadas PC1 a PC5; recomendada PC1, «LADRÓN →». PENDIENTE: que elija para el 110.

- **31-12-2026:** PC1 a PC5 rechazadas (eran carteles). Enseñadas SC1 el PIN de la tarjeta (recomendada), SC2 el código de la alarma y SC3 el número de la lotería. PENDIENTE: que elija para el 110.

- **✅ 110 ELEGIDO, 31-12-2026:** SC1, «pintó el PIN de su tarjeta en su casa» («Vamos a hacer la 1, revisa si ya hay algún canal»). Revisado YouTube a fondo: nadie lo ha hecho, que se vea. Falta TikTok (él). SIGUIENTE PASO: guion, con los tres huecos apuntados en `ideas_guardadas.md`. No animar sin su «sí» al guion.

- **31-12-2026:** norma fija nueva en `SKILL.md`, «EL ARRANQUE MANDA EN TODOS LOS VÍDEOS». Propuesto el arranque del 110 (en `ideas_guardadas.md`, SC1); espera su «sí». Después, guion, y el primer boceto son esos 3 segundos.

- **31-12-2026:** «Mira cómo hacen los vídeos virales de las casas y el wifi. Y haz los bocetos». Hechos y enviados los BOCETOS del 110: arranque en 4 fotogramas y 3 escenas (`proyectos/110_pin/bocetos/`, todo en `110_pin/FICHA.md`). PENDIENTE: su opinión; después, guion con los tres huecos cerrados. Nada animado.

- **31-12-2026:** bocetos del 110 corregidos (sin pegotes en la cámara; rico de lujo en su trono, `E4` y `E4b`) y enviados. PENDIENTE: su opinión; después, el guion.
- **31-12-2026:** 110, segunda corrección: coche realista (`coche110.js`) y rico gordito; enviado. PENDIENTE: su opinión; después, el guion.
- **31-12-2026:** 110, segunda tanda de bocetos enviada (E7–E12; hojas `historia_1` e `historia_2`). PENDIENTE: su opinión; después, el guion.
- **31-12-2026:** 110, cajero, banco y billetes rehechos con detalle, sin cara de bebé; enviado. PENDIENTE: su opinión; después, el guion.
- **31-12-2026:** 110, cajero simplificado (se había pasado de detalles); enviado. PENDIENTE: su opinión; después, el guion.
- **31-12-2026:** 110, «Sí» a los bocetos; guion v1 enviado (`textos/guion_110_pin.txt`). PENDIENTE: su «sí» al guion, su MP3 y que mire TikTok.
- **31-12-2026:** «Compara el guion con el suyo» → comparado con el original del wifi; propuesta v2 (el rico va a más, «¡Paga el tonto!»). PENDIENTE: que elija v1 o v2.
- **31-12-2026:** «¿El principio es muy parecido?» → sí; propuesta v3 (cajero antes que el rico) y otro color de letras y mansión. PENDIENTE: su «sí».
- **31-12-2026:** 110: guion FINAL dado; trono nuevo, casa con puerta (versión sencilla) y todo en morado. PENDIENTE: su visto bueno a trono y casa, su MP3, y los bocetos nuevos del guion final (cajero, langosta, champán, fuegos).
- **31-12-2026:** pidió un WORD con todo lo necesario para subir el cajero, este (PIN), la frontera y la puerta → `textos/word_subir/Archivo_Raro_textos_para_subir.docx` (se rehace con `mk.js` + `d.json`). Títulos ya cortos, como los pone él. ORDEN CAMBIADO, propuesto: 106 el V 1 a las 17:00, 108 el D 3 a las 17:00, 102 el M 5 a las 20:00, y el 110 al terminarlo (antes iba el 102 el domingo y el 108 el martes; se cambian para que los dos vídeos con cajero no vayan seguidos). Textos del 110 en `textos/publicar_110_pin.txt`. Dice «Te voy a pasar el guion»: ESPERAR a que lo pase (guion o MP3). Sigue pendiente su visto bueno a trono y casa.
- **31-12-2026 (lo último):** 110: LLEGÓ SU MP3 (64.8 s, `proyectos/110_pin/audio/voz110_original.mp3`), sin comprobar. Pidió «Haz un mensaje para seguir en otro chat». Qué falta y en qué orden: final de `proyectos/110_pin/FICHA.md`, «PARA SEGUIR EN OTRO CHAT».

- **31-12-2026 (110, chat nuevo):** voz comprobada (206 de 206 palabras) y alineada. Él: «Haz el vídeo final. Pero mejora la estatua de oro…» y por qué cambia el color (bocetos viejos en rojo; el vídeo, todo morado). Animación en marcha con el plan de `110_pin/PLAN_ESCENAS.md`; estado al día, al final de `110_pin/FICHA.md`.

- **31-12-2026, 110 PARADO por falta de uso semanal** (él: «Se va a acabar y no va a llegar. Guarda todo lo hecho en github»). Animación escrita sin revisar, sonido a medias, sin render. Seguir por el apartado «PARADO EL 31-12-2026» del final de `proyectos/110_pin/FICHA.md`.
- **31-12-2026:** el usuario cambia de cuenta de Claude. Mensaje de traspaso en `archivoraro_archivo/MENSAJE_CUENTA_NUEVA.md`. OJO: el radar diario sigue encendido en la cuenta vieja; apagarlo antes de crearlo en la nueva.
- **01-01-2027 (cuenta nueva): 110 «EL PIN PINTADO EN LA CASA» TERMINADO Y APROBADO («El 110 está bien»), pendiente de que él lo publique.** Archivos en `proyectos/110_pin/video/`, textos en `textos/publicar_110_pin.txt`, detalle en `proyectos/110_pin/FICHA.md`. Cambios que pidió: «mejora la estructura de el edificio el banco» (hecho y aprobado: «Vale»), «quita rayitas» de la cara (hecho) y «Solo los 4 graves» de la lista del revisor (hecho).
  - Lo aprendido al pintar: con 4 navegadores se agota la memoria (usar `full 3`); para parar un pintado hay que cerrar también los procesos `parte` (`kill -9`), o siguen pintando la versión vieja; un `grupo` de vecinos corta a quien cae lejos de su punto de apoyo: a esos, cada uno en el suyo; la medida «subtítulo pisa la cara» del comprobador se queda corta: mirarlo a ojo.
  - **PENDIENTE DE ÉL, de una en una:** 1) qué ha publicado (106, 108, 102, 95, 96, 110) y visitas y retención del 109; 2) internet del entorno: está en «Default», sin ninguna web extra (faltan las 10 del entorno anterior); 3) clave de Gemini con el formulario seguro; 4) radar diario 10:46: NO crearlo hasta que diga que el de la otra cuenta está apagado.
- **⭐ 01-01-2027, 21:42: 106 «LA PUERTA PINTADA» PUBLICADO (hoy) Y EXPLOTANDO. El usuario: «está explotando muchísimo. En 4 horas lleva 500k».** Con mucho, el mejor arranque apuntado del canal (a las 2 h 38 min: 109, 14,6 K; 107 barrotes, 18,7 K; 86, 10,4 K). No volver a proponerlo. Dice que de los pendientes ha publicado SOLO ese: siguen sin publicar 108, 102, 95, 96 y 110. Falta saber: plataforma (YouTube o TikTok), «se quedaron viendo» y duración media.
  - ORDEN PROPUESTO (a la espera de su sí): 110 el D 3 a las 17:00 (misma gracia, pintar, para el público nuevo del 106), 102 el M 5 a las 20:00, 108 el J 7 a las 19:00 (108 y 110 llevan cajero: no seguidos). Cambia lo dicho antes de «no publicar el 110 justo después del 106».
  - Para ideas nuevas: pesa más el molde del 106 (alguien pinta algo y la pintura engaña a todos).
- **01-01-2027 (noche) · RADAR en inglés:** pedido «vídeos subidos hace poco, en inglés, sin vídeos hechos en español, de nuestro nicho». Informe: `radar/informes/2027-01-01.md`. Ninguna limpia; enseñada PM1 «El preso que era un cubo» avisando de sus copias pequeñas. Entorno nuevo «claudejob» con YouTube abierto. CLAVE DE GEMINI: el formulario seguro NO admite la cabecera `x-goog-api-key`; tiene que añadirla él en claude.ai (web, no el móvil), ajustes del entorno «claudejob» → Network secrets (host `generativelanguage.googleapis.com`, cabecera `x-goog-api-key`). Nunca por el chat.
- **02-01-2027 · RADAR («Usa el radar»):** informe `radar/informes/2027-01-02.md`. Enseñada **TP1 «Tiró su tanque al río»** (1,96 M en 4 días, guerra), parecida al tanque que él puso de ejemplo el 24-12. PENDIENTE: su «sí» para el 111. Visitas del canal en YouTube ese día: 106 puerta pintada 520 mil, 107 barrotes 260 mil, 109 patatas 20 mil. El entorno «Default» ya entra en YouTube; falta la clave de Gemini.
- **02-01-2027 · «Vale pues busca 5 joyas q tenga potencial»:** segunda tanda del radar. Enseñadas JY1 cama en el caza (recomendada), JY2 pelotas en el túnel, JY3 pala en el lanzacohetes, JY4 helicóptero discoteca, JY5 la carcajada (sin original igual). En `ideas_guardadas.md`. PENDIENTE: cuál elige para el 111 (también sigue sin respuesta TP1, el tanque al río).
- **02-01-2027 · «Guarda la 1 y busca 5 más con más potencial»:** JY1 (la cama en el caza) GUARDADA por él; de JY2 a JY5 no dijo nada: no volver a enseñarlas como nuevas. Aún no ha pedido el guion.
- **02-01-2027 · tercera tanda del radar:** enseñadas JZ1 espía tronco (recomendada), JZ2 vaca con soldado, JZ3 caballo del tiovivo, JZ4 botellas de cerveza, JZ5 coche de dos colores (sin original igual). PENDIENTE: cuál hace para el 111; GUARDADA por él: JY1. Comprobar copias con `radar/copias_idioma.py`: YouTube traduce títulos ingleses y antes se descartaban ideas por copias que no lo eran.
- **02-01-2027 · JZ1, JZ2, JZ3 y JZ5 no encajan; «la única q podría encajar cambiando el guion es la 4».** Leídos los guiones del 80 al 110 (regla de 5 preguntas al final de `quejas_usuario.md`). La 4 rehecha: «Las cervezas», `textos/guion_111_botellas.txt` v4, enseñada y cambiada por «Las botellas» (línea siguiente). También sigue guardada JY1 (la cama en el caza), sin guion.
- **02-01-2027 · 111 «LAS BOTELLAS», guion v6 APROBADO («Sí»).** Pidió mezclar el 110 (la casa) con el 82 (titiritero), sin «Verás» y copiando cosas del original. Historia: las botellas vacías silban como bombas; el enemigo corre al búnker con faroles y así le enseña dónde está la base. `textos/guion_111_botellas.txt`. El original no se ha visto entero (YouTube pide «no eres un robot»). EN MARCHA: 1.ª tanda de bocetos (arranque, reparto y 4 escenas) con el decorador; plan en `proyectos/111_botellas/FICHA.md`. PENDIENTE: su sí a los bocetos y su MP3.
- **02-01-2027 · CINCO GANCHOS ANIMADOS, RECHAZADOS LOS CINCO («No me gusta ninguna. Son todas muy malas») (petición 13, otra sesión distinta de la del 111).** Clips de 3,9 s en `proyectos/ganchos_2027/` (código en `three/`: `sync.sh` monta el taller sobre el del 110, `ver.sh` fotos, `clip.sh` vídeo mudo, `sonido.py` sonido). Ideas GA1–GA5 en `ideas_guardadas.md`. Los cinco HECHOS, revisados por tiras de fotogramas y enviados (`clips/gancho1…5_*.mp4`; el sonido está medido, no escuchado). Pidió «Ponle subtítulos a cada vídeo»: hechos con `three/subtitulos.py` sin repintar (`clips/*_subtitulos.mp4`; estilo del 110, abajo en el plano corto y arriba en el cielo cuando la cámara sale, para no tapar caras; el 5, siempre arriba). Frases acortadas para que se lean en 4 s. Pidió «Busca ideas nuevas»: enseñadas MB1 a MB4 en una frase (`ideas_guardadas.md`), recomendada MB1. Luego «Usa el radar para buscar ideas»: enseñadas RV1 (caballos pintados de vaca, 6,3 M, recomendada) y RV2 (río rojo, 5,3 M). PENDIENTE: su elección; el clip o el guion, solo con su sí. Los decorados sirven para otros vídeos.
- **02-01-2027 · 111, «Quiero q lo hagas rápido todo».** Las dos tandas de bocetos se hacen a la vez (dos decoradores, talleres `w111` y `w111b`) y el sonidista adelanta el banco de efectos (`111_botellas/audio/`). Se enseñan juntas, en un solo mensaje. Le pido que grabe ya su MP3. Sigue haciendo falta su sí a los bocetos antes de animar.
- **02-01-2027 · NORMA DE DURACIÓN NUEVA: 55–65 s (50 también vale), 150–170 palabras.** La v6 del 111 le salía de 1:17 en ElevenLabs. Guion v7 (168 palabras) enseñado; mismas escenas. Cambiado en SKILL, `video_absurdo.md`, agentes y comprobador. PENDIENTE: su MP3 con la v7 y su sí a los bocetos.
- **02-01-2027 · 111: LLEGÓ SU MP3 (63,6 s, guion v7),** en `proyectos/111_botellas/audio/voz111_original.mp3`. COMPROBADA de verdad (transcrita con `scripts/transcribir.py`: las 15 frases, sin acotaciones) y alineada (`audio/tiempos111.txt`). Plan de animación con sus tiempos: `111_botellas/PLAN_ESCENAS.md` (tres silencios añadidos, 64,8 s en total). BOCETOS HECHOS, pasados por el crítico y ENSEÑADOS (`111_botellas/bocetos/hoja_1…4.jpg` en el orden de la historia, y `reparto.jpg`). Se corrigieron antes: E1, E3, E5, E6 y M1. PENDIENTE: su SÍ (o sus cambios). Después, ANIMAR en sesión nueva: leer `PLAN_ESCENAS.md` (con los arreglos del final), `CLAVES_ESCENARIO.md`, `three/PEDIDOS_B.md` (cómo juntar `extra111_b.js`) y `audio/BANCO.md`.
- **02-01-2027 · 111, su primera reacción a los bocetos: «Porq no hay soldados».** Los 18 soldados iban en pijama. CAMBIADO: todos con casco (cinta roja y estrella, como el general), guerrera verde, cinturón y algunas cananas; se quedan el antifaz, el gorro de dormir asomando, la almohada y los calzoncillos. También el ayudante (camisa caqui) y el gentío del fondo. Repintadas E1, E2, E3, E5, E6, E7 y el reparto. Enseñados otra vez; PENDIENTE: su sí.
- **02-01-2027 · BÚSQUEDA PROFUNDA (petición 18).** Nicho ampliado: estafas y trucos con dinero. Enseñadas BP1 (suplicó al casino que parara, recomendada), BP2, BP3 y BP4 (en `ideas_guardadas.md`). RV2 fuera: el original dura 19 s. Esperando su elección; nada de guion ni bocetos sin su sí.
