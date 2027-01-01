# 110 · EL PIN EN LA FACHADA (idea SC1)
**Estado (31-12-2026): SU MP3 (`audio/voz110_original.mp3`, 64.8 s) COMPROBADO Y ALINEADO: dice el guion final entero, 206 palabras de 206. Guion final en `archivoraro_archivo/textos/guion_110_pin.txt`. NADA animado. Pasa a otro chat: ver «PARA SEGUIR» al final.**
Modelo de ARRANQUE (no de historia): el viral de la clave del wifi pintada en la casa.

## Cómo están hechos los virales de la casa y el wifi (mirados fotograma a fotograma)
- 0–1,6 s: pintor entero a ⅔ del alto, pegado a la derecha, y media letra gigante que se sale del cuadro. La cámara casi quieta; él no para.
- 1,6–2 s: SIN CORTE, la cámara sale hacia atrás de golpe y se lee la casa entera, con él diminuto.
- Después, plano nuevo cada 2–4 s; en cada uno, un objeto que se entiende solo. Sol duro, césped, casas de colores, letras chorreando.
- Aquí se copia el RITMO, no el dibujo: casa blanca con tejas (la suya no), gorro de papel, bigote-brocha, colgado de una cuerda.

## Bocetos (`bocetos/`)
`F0` 0 s brochazo gigante · `F1` 1 s la cámara sale atrás · `F2` 2 s «PIN 2580» entero (la mansión roja asoma: PISTA) · `F3` 3 s la tarjeta en el cordel y 20 vecinos mirándola · `E4` el rico, en su trono de oro en el jardín, se parte de risa con la casa pintada detrás · `E4b` lo mismo de frente: mansión, berlina negra de lujo, fuente con su estatua y mayordomo · `E5` jardín lleno de noche · `E6` cajero, saldo 0,00 €. Hojas: `arranque.jpg`, `escenas.jpg`.

## Código (`three/`)
Motor y acabado del 109. Nuevo: `escenario110.js` (calle, casa, pintada a trazos con `cero` y `pintado`, mansión, banco, fiesta), `chars110_2d.js` (pi pintor, ri rico, rp rico de noche), `multitud110.js` (24 vecinos v01–v24, todos hombres), `objetos110.js` (brocha gigante, efectos `lente110`, `vuela110`, `tiron110`), `boc110.py`.
`bash sync.sh TALLER`; `python3 boc110.py b.json [nombres]`; `PJN=1 TRAZO=1 node stills.js b.json o` (≈15 s de carga y 4–16 s por foto).

## Por cerrar en el guion
Cómo consigue el pintor la tarjeta · el límite diario del cajero · por qué el rico no reconoce su tarjeta · MOMENTO ESPECIAL · TikTok sin mirar (copias).

## Lo que ha dicho el usuario de los bocetos
- 31-12-2026: «He visto como pegotes de pintura en las esquinas de la pantalla. Eso quítalo» → fuera el efecto `lente110` (no volver a manchar el objetivo).
- 31-12-2026: «Al rico lo tienes que hacer realmente rico. Con cosas lujosas. Y que se ría del vecino en el jardín sentado en algo lujoso» → rico nuevo (traje blanco con botones de oro, armiño, cadena con €, zapatos de oro, copa con joyas), trono de oro, coche de oro, fuente con su estatua, mayordomo.
- 31-12-2026: «Haz un coche realista al rico. Y hazlo un poco gordito al rico» → fuera el coche de oro de juguete: berlina negra de proporciones reales (`three/coche110.js`, sin marca, matrícula «SOY RICO»); el rico, de día y en pijama, con barriga y papada. Plano `COCHE` = solo para verlo de cerca, no va en el vídeo.

## Segunda tanda de bocetos (31-12-2026, «Dame más bocetos»), en orden de historia
Hojas `historia_1.jpg` (E7 · E5 · E8 · E6) y `historia_2.jpg` (E11 · E9 · E10 · E12).
`E7` cola en el cajero, los primeros salen con dinero · `E8` de noche, el rico baja en pijama y de puntillas y coge la tarjeta · `E11` PROPUESTA de MOMENTO ESPECIAL: el pintor le enseña que la tarjeta es SUYA y toda la calle se ríe con él · `E9` el pasado: mansión recién pintada, el pintor pone la mano y el rico no paga · `E10` nevera de oro: PIN apuntado y tarjeta junto a él (así consigue el pintor las dos cosas) · `E12` final y bucle: cartera vacía con polilla y primer brochazo de un cartel nuevo.
Código nuevo: estados `cocina:1` (en x 60) y `obra:1`; objetos `cartera110`, `palma110`; de noche la pintura no refleja (salían dos manchas amarillas).
Sigue abierto: límite diario del cajero, por qué el rico no reconoce su tarjeta, TikTok sin mirar.

- 31-12-2026: «Todo lo del cajero es muy básico, los billetes también básicos. Pocos detalles. Y hay una cara que no me gusta. La cara de bebé cuando el rico no le quiere pagar al pintor» → banco y cajero nuevos (`three/cajero110.js`; estados `saca`, `vuelan`), billetes, fajo, móvil y bolsa redibujados (`objetos110.js`, de mentira: «BANCO RARO»), y el pintor pasa a `k_rabia`. PROHIBIDAS en el 110 `k_pucheros` y `k_admira`. Plano `CAJ` = solo para verlo de cerca.
- 31-12-2026: «Lo del cajero te dije que estaba muy mal pero no que le pusieras tantísimos detalles» → cajero en su punto: letrero, pantalla con una sola frase, teclado, ranura con luz verde y salida de billetes. Fuera espejos, cámara, contactless, recibo, pegatina, menú, botones laterales, cartel de la caja fuerte, papelera y papeles del suelo.
- 31-12-2026: «Sí» al cajero limpio y a escribir el guion → guion v1. Cambios que pide en los bocetos: más tarjetas en la nevera (`E10`), la tarjeta en la mano del rico (`E11`), cámara pequeña en el cajero, dos planos nuevos (frases 6 y 13). Ya resueltos: límite diario, por qué no la reconoce y por qué no denuncia. TikTok sigue sin mirar.
- 31-12-2026: «Compara el guion con el suyo» → guion v2 propuesto (mismo archivo, al final). La v2 cambia bocetos: sin E8 ni E6; langosta, champán y fuegos nuevos. Espera su elección.
- 31-12-2026: «modela el trono a más detallado y pulido, mira el sillón de masajes» → `three/trono110.js` (capitoné de cuero verde, marco curvo de oro, volutas con rubí, medallón del €, garras, corona).
- 31-12-2026: «la pared que pinta es solamente la pared, en el original hay una puerta y cosas» → `three/casa110.js`: la pintada se PROYECTA sobre las piezas (materiales f…, textura pT). Primera versión con ventanas, sillares, ladrillo y flores: «No le pongas tantos detalles a la casa. Mira la original más o menos» → versión sencilla: puerta verde con marco, dos faroles, dos escalones, molduras y esquinas lisas, camino recto y buzón amarillo. Trazo de las letras más fino (GR .64) para que se vea la puerta.
- Color: letras, brocha, botes y mansión en morado `#8a2be8` (antes rojo). Sin repintar en morado: E10 (brocha) y E8. E8, E6 y la cámara de seguridad ya no salen en el guion final.
- FALTAN bocetos del guion final: vecino que prueba el cajero, langosta, camión de champán, fuegos, rico brindando. E11 cambia: la tarjeta la lleva el rico, con fuegos detrás.

## PARA SEGUIR EN OTRO CHAT (31-12-2026)
1. **Voz:** `audio/voz110_original.mp3`, 64.8 s; el archivo venía con el nombre «Rico_eleven_v4». ✅ HECHO (31-12-2026): dice el guion final entero (dos transcripciones, 206 de 206 palabras; no lee en voz alta ninguna acotación). Tiempos de cada frase en `audio/tiempos110.txt`; de cada palabra y de las dos risas (17,03 y 35,15 s), en `audio/tiempos110.json` (`three/voz110.py`).
2. **Trono y casa nuevos, y color morado:** enviados (`bocetos/trono_y_casa.jpg`, `arranque.jpg`, `trono.jpg`). NO ha dicho si le gustan. Lo último que pidió de la casa: menos detalles, como la original (hecho).
3. **Bocetos que faltan del guion final:** vecino que prueba y el cajero le escupe 50 €; cola que da la vuelta a la manzana; el rico brinda en el trono; vecino que pregunta y el pintor tan tranquilo; el rico coge la tarjeta y pide langosta; camión de champán; fuegos; la tarjeta en la mano del rico con toda la calle brindando (cambia E11). Repintar en morado E10 (con más tarjetas en la nevera). Ya no salen E8, E6 ni la cámara de seguridad.
4. **Después, en este orden:** clip de prueba de 8–10 s → clip del momento especial → vídeo entero. No animar sin su «sí» a los bocetos.
5. **Momento especial:** los fuegos y «¡Paga el tonto!» de toda la calle hacia él → silencio → «La tarjeta es suya». Las capas escritas en la v1 del guion (luces, silencio, golpe) son de la fiesta antigua: adaptarlas.
6. **Cómo pintar bocetos:** `three/r.sh` (cambiar la ruta S por el taller nuevo) y `three/hj.py salida.jpg ancho fotos…`; `three/boc110.py` tiene los planos. Comprobar con `traspasos.js` y mirar los `tr*.json.*`, que no avisa por pantalla.
7. **Aviso repetido por él en este vídeo:** no pasarse de detalles (cajero y casa); contar las piezas del original y poner las mismas.
8. TikTok sin mirar: no consta que él haya buscado copias.

- 31-12-2026, chat nuevo: trono, casa y morado ENVIADOS otra vez (`trono_y_casa.jpg`), sin respuesta aún. Bocetos G1–G8 (cajero, cola, brindis, pregunta, langosta, camión, fuegos, tarjeta en la mano) y E10 repintado, en marcha con el decorador.
- 31-12-2026: «Haz el vídeo final. Pero mejora la estatua de oro q está fatal. He visto q las letras están moradas y luego rojas. Porq cambia» → SÍ para animar el vídeo entero, sin esperar a los clips. Estatua de la fuente: rehacerla. TODO en morado en el vídeo (los bocetos rojos eran los viejos, sin repintar).
- 31-12-2026: bocetos G1–G8 y E10 hechos y mirados por el director. ANIMACIÓN EN MARCHA: base (`video110.py`, `motor110.py`, `escenas110.py`, `render110.js`, `montar110.sh`), `PLAN_ESCENAS.md` y `ENCARGO_ANIMACION.md`; tres animadores (A frases 1–5, B 6–10, C 11–18). Cortes: 48,90 y 56,43 s. Decorador: estatua nueva, mansión que se abre, fiesta por piezas.
- 31-12-2026: «Si, pon alguna mujer también y uno o dos niños. Algo así» → v04, v06, v12, v18 y v20 pasan a ser vecinas (mismo id); niños nuevos n01 y n02. ANULADO «solo hombres».
- 31-12-2026: decorador TERMINADO: estatua, vecinas y niños, mansión que se abre (`munecas`), fiesta por piezas, datáfono, reverso de la tarjeta, `CLAVES_ESCENARIO.md`. Enseñadas al usuario la estatua y la hoja de vecinas y niños; sin respuesta aún.
- 31-12-2026, AVISO DE USO: al usuario le queda un 3 % semanal. PARA SEGUIR SI SE CORTA: 1) mirar si existen `three/SUCESOS110_A/B/C.md` (parte acabada) y `three/audio110.py`; terminar solo lo que falte. 2) `bash three/sync.sh TALLER`, y en el taller `python3 video110.py frames sub > fV.json; node render110.js full 4` (≈1 h, se puede relanzar). 3) `montar110.sh`, comprobador, revisor, entrega con el enlace del original. No rehacer decorado, voz ni base.

## ⛔ PARADO EL 31-12-2026 A LAS 12:03 POR FALTA DE USO: SEGUIR AQUÍ
El usuario: «Se va a acabar y no va a llegar. Guarda todo lo hecho en github». Los 4 agentes se pararon a mitad; nadie entregó informe final. NO hay ningún fotograma final pintado ni vídeo.
**Terminado:** voz y tiempos, decorado, estatua, vecinas y niños, mansión que se abre, `CLAVES_ESCENARIO.md`, plan, base de animación, textos de publicar.
**A medias (todo en `three/`):**
- `escenas110_a.py`, `_b.py`, `_c.py`: las tres tienen escenas escritas de principio a fin, compilan y `python3 video110.py frames` saca los 1.959 fotogramas. SIN REVISAR en movimiento por el director. A estaba afinando la carrera al cajero (4–6 s). B ya había hecho `SUCESOS110_B.md`. C decía que iba a aplicar correcciones del apagón («cero», ≈43,5–46,5 s) y del encuadre: no consta si entraron; mirarlo.
- Faltan `SUCESOS110_A.md` y `SUCESOS110_C.md`.
- `audio110.py`: escrito casi entero, compila, NO funciona todavía: falla en la línea 160 al llamar a `tw(1,'lado')` («'int' object is not callable» dentro de `video110.tw`; seguramente un nombre como `_n` pisado). Nunca ha sacado un WAV. Le quité la línea 84, sobrante (era el paso que iba a dar el sonidista).
- `apoyo_a_medias/`: guiones sueltos de los agentes (sonido en `son/`) y las últimas órdenes de A y C. Borrar al acabar.
**Pasos que faltan:** 1) terminar y mirar A, B y C (`pistas110.py`, `pruebas_escena.py`, tiras); 2) arreglar el sonido; 3) render (≈1 h); 4) montaje; 5) comprobador, y sus errores al usuario; 6) revisor; 7) portada; 8) entrega con el enlace https://www.youtube.com/shorts/pMP3pyO5Stc.
**Para gastar poco:** no relanzar los agentes desde cero ni rehacer nada terminado.
**Sin respuesta del usuario aún:** estatua nueva, vecinas y niños, 8 bocetos nuevos (se le enviaron, no ha dicho nada en contra).
- 01-01-2027 (cuenta nueva): sonido ARREGLADO (sale el WAV). Animación A y B miradas en tira: bien. El usuario: «Antes de terminar mejora la estructura de el edificio el banco» → rehacer el edificio (ahora, caja de ladrillo con tejado azul plano), sin tocar cajero, personajes ni cámara y sin pasarse de detalles. Foto de antes y ahora y su «sí» antes del render entero.
- 01-01-2027: BANCO NUEVO hecho en `three/cajero110.js` (zócalo, columnas redondas, cornisa con dentículos, frontón con moneda €, tejado azul a dos aguas, pilastras y 4 ventanales en arco por el lado). Cajero, letrero, personajes y cámara sin tocar. Fotos: `banco_antes_ahora.jpg` y `banco_entero.jpg`. ESPERANDO SU «SÍ» antes del render entero (≈2,5 h con 4 navegadores).
- Tira del vídeo entero (cada 0,5 s, con el banco viejo) mirada hasta el final: bien. Un fallo real: 42,5 s, las rayitas de vibración del móvil caen encima de la cara del rico. Otros avisos de pruebas_escena: arranque rápido (0 s) y subtítulo que roza la cara del rico (36,7–36,9 s). Pasados al usuario, decide él.
- PASOS QUE FALTAN: su decisión → `sync.sh` al taller → `render110.js full 4` → `montar110.sh` → comprobador y revisor → portada, textos y entrega con el enlace del original.
- 01-01-2027, el usuario: «Vale y quita rayitas» → banco APROBADO; quitar las rayitas de vibrar del móvil (42,5 s); lo demás se deja. Después, render entero.
- 01-01-2027: PINTADO Y MONTADO con el banco nuevo (`video/`: _SUBIR, _VER y momento especial en git; el completo, 112 MB, solo en la nube: pasárselo por el chat). Con 4 navegadores se agota la memoria hacia el final: usar 3. Falta: comprobador, revisor, portada y entrega.
- 01-01-2027, COMPROBADOR Y REVISOR pasados (revisión en `revision_110.txt`). Portada hecha (`video/portada_110.jpg`) y textos al día. Lista pasada al usuario; ESPERANDO QUE DECIDA qué se arregla:
  1. 59,07 s: un fotograma roto casi negro. La cámara pasa rozando a v16 en el manteo y lo dibuja gigante → no dibujar a quien tenga los pies a menos de 0,35 m de la cámara. (El revisor lo dio por falsa alarma: NO lo es, mirado a ojo.)
  2. 56,4–58,4 s: dos vecinos de los lados cortados y flotando (v09 y v06 del grupo g2_c, z 1,9 y 1,7) → sacarlos del grupo.
  3. 21,0–21,1 y 22,0–22,6 s: cabezas del fondo borradas o transparentes (grupo fon_b) → igual.
  4. 41,6–41,8 s: quedan rayitas de vibrar junto al abrigo (`zumbaC`, antes de T_SLT_c).
  5. 36,7–37,5 s: el subtítulo tapa ojos y bigote del rico 0,8 s, no 0,2 (se le dio mal el dato) → mover la cámara.
  6. 43,73 s: n01, v11 y más gente aparecen de golpe en el apagón. 7. 60,90 s: el rico salta ½ m de sitio. 8. 55,20 s tarjeta y 60,57 s taza desaparecen de la mano.
  Leves: polilla nace en la cara (62,53), mancha gris en la espalda (52,4), abrigo que parpadea a azul (56,6 · 57,6 · 58,1), carne que parece piedra (21,8–22,2).
- El usuario (01-01-2027): «Solo los 4 graves» → arreglar 59,07 · 56,4–58,4 · 21,0–22,6 · subtítulo 36,7–37,5. Lo demás se deja como está.
- ARREGLADOS los 4 graves (código en git): `fon_b` y v06/v09 de `g2_c` van cada uno en su propio grupo (un grupo grande corta a quien cae lejos de su punto de apoyo); en el manteo no se dibuja a quien pasa a menos de 0,35 m de la cámara (salvo ri y pi, por los muelles); `VISTA_BC` mira más abajo (5,45 → 3,1) y el subtítulo ya no pisa la cara del rico. Repintando 525 fotogramas y remontando.
- **01-01-2027: 110 TERMINADO Y ENTREGADO** (completo, _SUBIR, _VER, momento especial, portada y textos). Los 4 graves comprobados en el vídeo final. A propósito SIN arreglar («Solo los 4 graves»): rayitas junto al abrigo 41,6, vecinos que aparecen en el apagón 43,7, salto del rico 60,9, tarjeta y taza que desaparecen 55,2 y 60,6, y los leves. El comprobador sigue dando por eso 43,73 y 60,90, además de las falsas alarmas y la revisión a mano sin completar. Sonido sin escuchar por nadie. Falta su visto bueno y que lo publique (no justo después del 106 ni del 108). `three/apoyo_a_medias/` se puede borrar cuando lo apruebe.
- **01-01-2027: APROBADO por el usuario («El 110 está bien»).** Falta que lo publique.
