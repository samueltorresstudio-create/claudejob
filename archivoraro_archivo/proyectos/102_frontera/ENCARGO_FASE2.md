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
