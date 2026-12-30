# Referencia: «The Strangest Tree of World War I» (vídeo favorito del usuario)

El usuario: «me encanta, es muy bueno; tómalo como referencia para vídeos de guerras y en general». Mismo estilo que el nuestro (cabezas blancas redondas, cuerpo-prenda, piernas de palo, mundo 3D). La grabación del usuario iba a velocidad 2x: duración real ≈ 70 s y los tiempos reales son el doble de los medidos (aquí ya están convertidos).

## Historia (gancho → giro → final en bucle)
- Primera frase = el giro entero y paradójico: «Taló un árbol en pleno campo de batalla y puso uno falso en su lugar». En el primer segundo ya hay acción: soldado enfadado con hacha, astillas, el árbol cae y un dirigible baja el falso.
- Contexto en 2 frases (tierra de nadie, quien asoma la cabeza muere), plan nocturno, misterio («de algún modo el otro bando siempre les esperaba»), investigación enemiga (patrulla, francotirador: 20 balas y «no pasa nada»), revelación (tubo de acero, túnel, observador con prismáticos).
- Termina en seco con el general enfadado («…antes de cada ataque») y la última palabra enlaza con la primera: **bucle**.

## Ritmo y planos
- Un plano nuevo cada 1,5–3 s reales; casi cada frase tiene 2–3 planos. Nunca un plano vacío: siempre hay un personaje o el objeto clave.
- **Cada palabra importante se ve literalmente**: «cañones» → cañones disparando; «sierra» → sierran; «copia» → la bajan con un dirigible; «cada grieta pintada» → macro de la corteza; «amanecer» → cambia la luz; «nadie nota nada» → soldado tomando té tranquilo; «6 metros bajo tierra» → la cámara baja atravesando la tierra en corte hasta el búnker; «mejor francotirador» → primerísimo plano de su ojo; «balas» → cámara que sigue la bala; «nunca fue madera» → zoom al agujero de bala y debajo se ve acero; «túnel» → vista en corte del túnel hasta la trinchera; «agujeros diminutos» → círculo de visión por el agujero.
- Cámara siempre en movimiento: acercamientos rápidos, giros alrededor, contrapicados, macros, POV de bala y de mira, **vistas en corte** (tierra, árbol abierto, despiece del tubo).
- Chistes visuales pequeños entre la información: el soldado aporrea a un enemigo con un desatascador (ojos en X), el que asoma la cabeza recibe el disparo y sale volando el casco, gota de sudor del observador.

## Personajes
- Bandos distinguibles al instante por casco y color: británicos caqui con casco plano, alemanes gris con casco de acero o Pickelhaube; el general con bigote, cuello rojo y Pickelhaube.
- Caras muy expresivas y cambiantes: ojos en O de sorpresa, dientes apretados, ojos en X, gota de sudor, sonrisa pícara.
- **Enfado = nubecitas blancas de vapor de dibujo animado sobre la cabeza** + cejas muy fruncidas (simple y claro).
- **Todo objeto va en una mano con brazo**: hacha, sierra, desatascador, taza, prismáticos, fusil, escalera, cañón.
- Tamaño: los personajes llenan bien el plano; los cortes de cabeza solo en macros intencionados (el ojo), nunca casco cortado por accidente.

## Decorado y luz
- 3D estilizado de calidad: barro con charcos que reflejan, cielo con nubes volumétricas, humo a lo lejos, alambradas, sacos, postes.
- La luz cuenta el tiempo: noche azul con luna para la operación secreta, día soleado para «nadie nota nada», atardecer dorado para la revelación final.

## Subtítulos
- 1–2 palabras, blanco con borde negro, centro de la pantalla (algo por debajo del medio), tamaño moderado.

## Sonido
- Voz casi sin pausas, ritmo alto y constante.
- Fondo (música + efectos) unos 20–25 dB por debajo de la voz; suben solo los golpes: cañonazos, disparo, impacto de bala, astillas.

## Qué aplicar siempre (y qué nos faltó en el 82)
1. Gancho = el giro paradójico dicho en la 1.ª frase + acción en el 1.er segundo.
2. Ilustrar literalmente cada palabra fuerte; si se habla de algo escondido o por dentro, **vista en corte**.
3. Plano nuevo cada 1,5–3 s, sin planos vacíos ni de solo cielo/alambre.
4. Objetos siempre sujetos por mano y brazo.
5. Enfado con nubecitas de dibujo + cejas; nada de efectos que despisten.
6. Bandos por silueta (casco) y color.
7. Un chiste visual cada ~10 s.
8. Luz según el momento de la historia.
9. Final seco que enlaza con el principio (bucle).

## Caras de la referencia (07-12-2026, redibujadas)
- `engine_3d/pj99/caras_ref9.js` (cargar después de `caras_calco.js`): `k_risa`, `k_picaro`, `k_sudor` (con gota azul), `k_hastio` (con gota), `k_satisfecho`, `k_sonrisaD`, `k_tenso`, `k_asombro`, `k_pasmado`, `k_contento_habla`, `k_gen_serio` y `k_gen_rabia` (bigote de general gris con borde negro), `k_preocupado` y `k_ojosO` (bigote rizado; `_sb` = sin bigote, con boca pequeña).
- **Se dibujan a mano con formas vectoriales** (`calco/dibujo_ref9.py`: óvalos, aros, trazos de grosor uniforme con puntas redondeadas, bocas en media luna con dientes, cajas de dientes). Las coordenadas se miden sobre la referencia ampliada con rejilla de décimas de radio.
- **NO calcar por píxeles un vídeo de baja resolución** (el usuario: «lo calcas como si tuvieras mal pulso»; `trace_ref9.py` queda solo como histórico). **El bigote es una pieza aparte, nunca una boca.**
- Hoja de comparación: `archivoraro_archivo/proyectos/ref9_caras/caras_ref9_calco.jpg` (`calco/hoja_ref9.py` + `proyectos/ref9_caras/hoja_caras_ref9.html`).
