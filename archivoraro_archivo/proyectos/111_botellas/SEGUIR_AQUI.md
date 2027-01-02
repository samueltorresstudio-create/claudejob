# 111 «LAS BOTELLAS» · PARA EL CHAT QUE SIGUE (escrito el 02-01-2027 a las 03:23 de Madrid)
**Lo que pidió el usuario:** «Haz el vídeo completo tiene q estar terminado antes de las 04:25»; después: «Si terminas a y 40 tampoco pasaría nada, pero más tarde de eso no». Le queda poco uso: pocas vueltas, nada de agentes si se puede evitar y todo guardado en GitHub a cada paso. Bocetos, guion v7 y voz: APROBADOS, no se tocan.

## Dónde está
- Hecho y guardado: voz con silencios, animación de las 15 frases (`three/escenas111_a/b/c.py`), sonido y música (`three/audio111.py`, 65,23 s, voz por encima en todas las frases), subtítulos, render y montaje.
- **El chat anterior ha dejado la nube pintando sola** (`three/auto111.sh`, empezó a las 03:22). No gasta uso. Cada 8 minutos sube cómo va a `video/ESTADO_RENDER.txt`, y al acabar sube los vídeos a `video/` con el mensaje «111 «Las botellas»: vídeo montado (automático)». Ese chat no se puede archivar ni borrar mientras pinta.

## Qué hacer, en orden
1. `git fetch` de la rama y mirar `video/ESTADO_RENDER.txt`. Si la hora de dentro tiene menos de 12 minutos, está vivo: esperar (nada de pintar lo mismo otra vez).
2. **Si está parado (más de 12 minutos sin cambiar y sin vídeo en `video/`):** pintarlo aquí. Taller: crear una carpeta en el scratchpad, `bash three/sync.sh TALLER`, y `bash three/auto111.sh TALLER 04:25` en segundo plano. Tarda unos 40–60 min con 4 procesadores. Si falta algún archivo del motor: `git show HEAD:RUTA > RUTA` (la copia parcial los esconde).
3. Cuando estén los vídeos: mirar una hoja de fotogramas (sobre todo lo de abajo), pasar el COMPROBADOR (`.claude/skills/archivoraro/scripts/comprobador.py`) y entregar `_VER`, `_SUBIR`, el completo y el clip del momento especial, con el enlace del original: https://www.youtube.com/shorts/otHCGk2tjG8 . Los errores del comprobador se le dicen en palabras sencillas y decide él.
4. Después: portada, título, descripciones, etiquetas y comentario fijado (publicista). Apuntarlo en CONTEXTO.md.

## Sin revisar todavía (ser sinceros con él)
- Nadie ha visto el vídeo entero en movimiento. De la base (frases 4-7) se han visto fotogramas buenos hasta el segundo 18; el avión (A) y lo de a oscuras (C) solo los miraron sus animadores, a los que se paró antes de acabar los últimos retoques.
- Control automático de movimiento: salto de ge, s05, s16 y s03 en 47,3 s (justo antes del ¡BUM!); caras bajo el subtítulo en 21,8 s (s03), 22,0 s (s08), 34,5 s (un fotograma) y 43,7 s (s18); manos con tirones del capitán en 5,4–9,2 s. El resto, limpio.
- Golpes de sonido del tramo C: puestos por las palabras, sin ajustar a la animación (no hay `SUCESOS111_C.md`).
- Repintar solo un trozo: cambiar `escenas111_X.py`, y en el taller volver a lanzar `auto111.sh` (repinta solo los fotogramas que han cambiado, por su huella; si el cambio es en un .js del decorado, borrar antes esos `frames/f_*.h`).
