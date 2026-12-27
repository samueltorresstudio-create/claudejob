# Vídeo 102 · FASE 2: animación y sonido (del director). NO EMPEZAR sin el «sí» del usuario a los bocetos v2
Lee `FICHA.md` (gancho, planos, cámara), `.claude/agents/animador.md` y `sonidista.md`, `references/camara_rickscasa.md`, `proyectos/personajes_v2/LEEME.md` y el `ENCARGO_FASE2.md` del 100 (retención y caras valen igual). Plantilla: `proyectos/100_barco_torcido/three/`.
Taller: `/tmp/claude-0/s/713239681813/scratchpad/t102` (si no existe, `bash three/sync.sh TALLER`). Pintar fotos: `TO=115 bash boc.sh $W`, `bash ver.sh $W g1 17`.
Claves de `estado` (explicadas en `escenario102.js`): raya `raya desde ola olaH olaX olaW olaR olaZ ini tenso suelta tumbada lat`; desde el aire `gorda gordaP brilloR marca`; objetos `suelto agujeros regla farol silla focos barrera`; puertas `wc puertaC puertaH`; luz `luna hemiI solI luces hora`.
Personajes: `hm br gd gf(dormido) ge pz al(sinhat) pa ma ni vaca102 perro102`; opciones `cruz:1`, `contra:0..1`.
## Corregir al animar
- F0: el subtítulo no puede tapar la punta del poste; la cara del hombre, oscura pero legible. 18: el subtítulo tapa la base del poste, súbelo o baja la cámara.
- g4: postes más separados (parece una valla) y la raya entera en cuadro.
- 05: guardia entero, y la madre y el niño sin tapar por el padre. 15: hojas de la puerta enteras. 03: el toldo no roza el borde.
- 12: el hermano muy pequeño y el trigo parece hojas redondas: espigas de verdad; llegar a la ventana en 1,5 s.
- Sin probar en movimiento: la ola de postes y pasar de `cruz` a otra pose.
- Pasar las hojas de ojos y parpadeo antes de pintar.
## Orden
1. CLIP DEL GANCHO (0–4,6 s y la frase 2, con sonido y subtítulos) → se le enseña al usuario. 2. El resto del vídeo, sin voz o con su MP3 si ya ha llegado.
Duración 61–70 s; máximo 2 cortes. SIN git, SIN render entero (lo lanza el director).

# AÑADIDO DEL DIRECTOR, 26-12-2026 (noche). MANDA sobre lo anterior
**El usuario ha dicho «Monta el vídeo de la frontera»: es el «sí».** Vídeo ENTERO, sin voz (falta su MP3), con subtítulos, efectos y música. Tiempos calculados sobre el guion, 61–70 s. Todo en variables para reajustar cuando llegue su voz.
Lee entero `.claude/skills/archivoraro/references/revision_rickscasa_fondo.md` (sobre todo 1–4, 8, 10 y 11).

## Lo que no se discute
- Siempre `PJN=1 TRAZO=1` (en bocetos, fotos Y en el render). Personajes de `pjn.js`; no se tocan las caras ni se encogen. Cabeza RECTA en calma, ladeada solo en acción o cara fuerte.
- Nada de copiar personajes de RicksClips: solo la manera de hacerlo.
- Máximo 2 cortes. Bocetos aprobados: `bocetos/v5_sueltos/` (v5). Se respeta qué pasa y quién está en cada plano; la cámara puede moverse alrededor.
- SIN «Verás», sin rótulos ni iconos nuevos. Subtítulo blanco, nunca sobre caras ni sobre la prueba.
- Actuación como en `three/mov102.js` (gesto que salta en 0,13 s, se pasa y se asienta; cabeza antes que cuerpo; gorro el último). Nadie quieto más de 0,7 s. La cara cambia con la palabra.

## Decorador: escenarios (solo `escenario102.js`, `scene102.js`, `boc102.py`)
1. FUERA el canto del suelo que se ve como una maqueta (casa, baño, tienda, hermanos): el suelo llega hasta abajo en todos los planos.
2. FUERA la mancha amarilla vacía del techo: vigas, sombra, techo a la vista con rincones oscuros.
3. Interiores en ESQUINA: segunda pared visible, cámara girada unos 20–30°.
4. Un color por sitio y el resto neutro: casa turquesa con suelo claro neutro, celda amarilla con suelo gris, tienda roja con tierra, hermanos violeta con madera apagada.
5. Ladrillo y piedra más pequeños (la mitad o menos), con manchas, grietas y desconchones; madera con veta fina. Línea fina en el fondo, gorda en el objeto que importa.
6. 5–8 objetos de verdad por sitio, alguno con chiste.
7. Esquinas del plano más oscuras que el centro (objetivo medido con `estudio/medir_escenarios.py`: ≤ 0,90; zona oscura ≥ 20 %) SIN perder el blanco de las caras.
No cambies posiciones, nombres de claves ni medidas del mundo (el animador trabaja a la vez con ellas).
Entrega: hoja antes/ahora de los sitios y lista de lo que cambia.

## Animador
Archivos nuevos `video102.py`, `escenas102.py`, `render102.js`, `pistas102.py`, `SUCESOS102.md` y `fx102.js`/`comp102.html` si hace falta. Plantilla técnica: 100. Primero la lista de sucesos y tiempos por frase; después el gancho (0–4,6 s); después el resto.
- La sombra o la luz con forma (ventana, barrotes, foco) CRUZA a los personajes en al menos cuatro escenas.
- Pasa del personaje al objeto y del objeto a la prueba; algo gigante cerca de cámara cada pocas frases.
- Una animación especial además de la ola: media cara a oscuras cuando el hombre decide volver a salir.

## Sonidista
Cuando el animador entregue los tiempos.

## 27-12-2026: GUION v2 (manda). `textos/guion_102_frontera.txt`. No animar hasta el «sí» del usuario al guion. Planos que caen: 11, 12, 12b, 16. Nuevos: 2 («cuatro palos y una cuerda»: el guardia mira la raya tan tranquilo), 10 («¿para qué?»: el hombre se va con el poste, mirada a cámara), 11 (la raya se traga la cárcel: MOMENTO ESPECIAL 2, el muro pasa por encima de la cuerda), 13 (el hermano sale y el hombre lo espera con el poste al hombro), 14 (la cárcel entera, ya al otro lado).

# 27-12-2026 (tarde): EL USUARIO HA DICHO «SÍ» AL GUION v2 Y A LOS PERSONAJES v8. ESTO MANDA SOBRE TODO LO ANTERIOR
Bocetos vigentes: `bocetos/v8_sueltos/` (cámaras y sitio de cada uno en `three/boc102.py`: `ESQUINA`, `ACERCA`, `MIRA_X`, `PIES`, `KP`). Las cámaras viejas de frente de `escenas102.py` ya no valen. `motor102.py`: su tabla `MD` tiene que salir con la misma escala que `boc102.py` (alto × `KP` = 1,12) y con el torso nuevo de `pjn.js` (`ALTO`): comprobar que las manos siguen cayendo en su punto.
Sin MP3 todavía: tiempos calculados, 61–70 s (≈69), todo colgado de las palabras (`tw`) para que con `voz102.json` se recoloque solo.

## Frase a frase (número de frase = línea del guion v2)
1. «Cada noche, un hombre mueve la frontera… un metro.» GANCHO: g1 (ya colgado del poste, se mueve desde el fotograma 0) → g3 OLA de postes (momento especial 1) → g5 el metro en el suelo. Cámara cerca de él enseguida.
2. «La primera noche nadie lo nota, porque una frontera son cuatro palos y una cuerda.» 02 corregido: el guardia del cubo pasa tan tranquilo junto a la raya, la cuerda le da en la nariz y sigue. La lámina del subtítulo ya no es «¿Quién mide un país?».
3. «a la semana, una vaca necesita pasaporte.» 03.
4. «al mes, la raya parte una casa: cenan en un país… y tienen el baño en el otro.» 04 → 05.
5. «¿Motivo del viaje?» «¡Que me hago pis!» 06.
6. «Los guardias avisan al general, que mira el mapa y se parte de risa: ¿Que el país… camina?» 07.
7. «focos, perros y alambradas, pero cada mañana, un metro más.» 08.
8. «el mejor guardia se sienta encima toda la noche… y amanece en el extranjero, con silla y todo.» 09 → amanecer sin corte → 10.
9. «Lo detienen por no llevar papeles.» 10, el policía.
10. «Pero… ¿para qué?» NUEVO: el hombre se aleja de noche con el poste al hombro, se para y nos mira. 1,5–2 s de respiro.
11. «Trescientas noches después, la raya se traga una cárcel, y un preso se despierta en otro país… donde no ha hecho nada.» NUEVO, MOMENTO ESPECIAL 2 (2–3 s): los postes llegan andando, la cuerda se levanta como una boca, pasa por encima de la cárcel entera y cae detrás; la cárcel bota al tragársela. Entramos por la ventana → 13 → 14.
12. «Lo sueltan, le piden perdón y le devuelven el cinturón.» 15.
13. «Resulta que el hombre de la frontera es su hermano.» NUEVO: fuera, el hombre lo espera apoyado en el poste; el preso lo ve; se abrazan. Mismo bigote.
14. «Como no podía sacarlo de la cárcel… sacó la cárcel del país.» NUEVO: la cámara sube y se ve la cárcel entera ya al otro lado de la raya, con el rastro de agujeros hasta el horizonte y los dos hermanos pequeños delante.
15. «a la semana, su hermano no ha fregado ni un plato.» 17; la cámara enseña la torre de platos.
16. «esa noche, el hombre vuelve a salir… hacia el otro lado.» Media cara a oscuras cuando decide → 18, que enlaza con el fotograma 0.
Planos fuera: 11, 12, 12b y 16 viejos.

## Reparto de trabajo
- **Decorador**: solo `escenario102.js`, `scene102.js`, `boc102.py`. Lo que piden 10, 11, 13 y 14, sin cambiar claves ni medidas que ya existen. Claves nuevas en `estado`, explicadas en la cabecera de `escenario102.js`.
- **Animador**: `video102.py`, `escenas102.py`, `motor102.py`, `render102.js`, `pistas102.py`, `SUCESOS102.md`, `fx102.js`, `comp102.html`. Empieza por lo que ya tiene escenario (1–9, 12, 15, 16) y deja 10, 11, 13 y 14 para cuando el decorador termine.
- `pjn.js` no lo toca nadie: si hace falta algo, se pide al director.
- Máximo 2 navegadores por agente (4 núcleos). Órdenes de menos de 1 minuto o partidas. Sin git, sin render entero.

## 27-12-2026: planos nuevos 10, 11, 13 y 14 HECHOS (decorador). Bocetos `bocetos/v9_nuevos/`, cámaras y sitios en `boc102.py` (10b 10c 11b0 11b3 11b6 11b8 11b9 13b 13c 14b), claves en la cabecera de `escenario102.js` (`traga` 0..1, `tragaX` 337, `tragaH` 25, `labio`, `bote`, `rastro`).
Decisiones del director:
- Raya: tras la 11 queda en 337. En la celda (13→14) se ve la raya en 304 como en el boceto aprobado, pero SE DESLIZA por el suelo y sale por debajo del muro mientras él se despierta; así se ve que cambia de país. En la 12 (cinturón), 337.
- Subir del abrazo (z −14) al prado (z 42) de la 14: los hermanos no cambian de tamaño ni de sitio a la vista. O la cámara los pierde un momento tras el muro o es uno de los dos cortes.
- Árboles que desaparecen con `traga`/`rastro`: ese cambio, siempre fuera de cuadro o en un corte.
- 11: subtítulo corto para no pisar los postes; polvo del bote con los efectos del animador.
