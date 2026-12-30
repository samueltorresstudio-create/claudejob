# 109 · ENCARGO DE ANIMACIÓN (el director, 30-12-2026)
Lee en orden: `/home/user/claudejob/.claude/agents/animador.md` (tu papel y tus normas), `PLAN_ESCENAS.md` (qué pasa en cada frase; manda), `CLAVES_ESCENARIO.md`, `CLAVES_REPARTO.md`, `ORIGINAL.md`, los bocetos `bocetos/a_hoja.jpg`, `b_reparto.jpg`, `b_gestos.jpg`, y el guion `../../textos/guion_109_garbanzos.txt`. De ejemplo del nivel pedido: `../108_cajero/three/escenas108_a.py` y `escenas108_b.py` (mismo motor, mismas ayudas).
- La voz de ahora (`three/voz109.json`) es PROVISIONAL: llegará otra con otros tiempos. TODO se ata a `tw(frase, palabra)`, `ini(n)`, `ult(n)`; ni un segundo fijo. Si una frase dura un 20 % más o menos, tiene que seguir funcionando.
- `python3 video109.py plan` da los tiempos. `key "t1,t2"` y `rango "f0-f1/paso"` sacan fotogramas para `stills.js`. Los personajes llevan los muelles del motor.
- PLANOS ABIERTOS (el usuario): personaje de pies a cabeza ≈ 35-45 % del alto casi siempre; camión y campo a la vista; ninguna cara sola llenando la pantalla. Pero nada de un tercio de suelo vacío abajo: baja la cámara o pon gente, amapolas, muro o ruedas delante.
- Ningún corte dentro de tu parte. Cámara siempre en una curva suave, sin parones ni tirones, sin atravesar nada (mínimo 0,2 m).
- Cada 1-1,5 s PASA algo; anticipación, golpe, rebote y asentamiento; pies que no patinan; nadie quieto más de 1 s; los que no hablan reaccionan. Primeros 3 s: UNA acción clara y tranquila.
- La voz dice algo → se ve a la vez. La carga por arriba NO se ve hasta la frase 16.
- Nada importante bajo el subtítulo (y ≈ 1460). Subtítulos blancos.
- Solo hombres. Nada violento. Nada de iconos ni rótulos añadidos.
- Copia al taller con `bash three/sync.sh TALLER` y trabaja allí; tu archivo de escenas se guarda en `three/`. No toques los de los otros. Si necesitas algo del escenario, personajes o motor, cámbialo TÚ solo si es pequeño y no afecta a los demás, y dilo; si no, pídelo.
- Comprueba con `python3 /home/user/claudejob/.claude/skills/archivoraro/scripts/pruebas_escena.py fV.json` (sin ERROR en tu tramo) y MIRA tiras de fotogramas seguidos de cada acción (cada 3-5 fotogramas), no solo fotos sueltas. Imágenes de prueba, a mitad de tamaño si se puede.
- 4 procesadores para varios agentes: un solo pintado a la vez cada uno, órdenes de menos de un minuto. NO lances el render entero: lo hace el director. Sin commit.
- Al terminar escribe `three/SUCESOS109_X.md`: cada golpe con su segundo atado a la palabra (para el sonidista): pasos, motor, claxon, baches, patatas, frenazo, mordiscos, risas…
Informe final en español, máximo 250 palabras: qué se ve en cada frase, puntos flojos sinceros, y qué hay que mirar.
