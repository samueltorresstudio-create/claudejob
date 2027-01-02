# ⛔ ESTADO AL 02-01-2027, 12:15 (Madrid): ANIMACIÓN CERRADA, PINTANDO A CALIDAD COMPLETA
- Las cuatro partes están acabadas y revisadas (crítico: el gancho PASA; revisor: todos sus puntos hechos). Nuevo en el gancho: se ven hundirse los barcos en «nos hunden los barcos» (`three/barco111.js`, `marineros111.js`). Hamaca con suceso (coco en la visera). Faroles = gente corriendo. Sin dedos en ninguna mano.
- Sonido entero casado (`three/audio111.py`): −15 LUFS; la voz entra TAL CUAL, solo volumen. Medido, no oído.
- Portada hecha: `video/portada_111.jpg` (estado para repetirla: `three/portada111_estado.json`). Textos: `textos/publicar_111_botellas.txt`.
- Si la sesión se corta: los fotogramas pintados se pierden; repintar todo con `bash three/reanudar.sh /tmp/taller111` (pinta, monta y sube solo).
- 02-01, 16:55: TODO pintado a calidad completa y montado (`video/`). Comprobador pasado: los dos fallos reales (capitán que aparecía de golpe en 55,6 y luz seca en 64,7) están arreglados; el resto son cosas buscadas. Falta: 4 detalles de la base que vio el revisor (botella al cogerla f779, botella que flota f750–779, botella clavada f1004–1028, puño bajo la hamaca f578–581) → repintar esos fotogramas → montar → comprobador → entregar.
- Único ERROR de las pruebas de escena: PRISAS 0–3,2 s (cámara a 70 m/s): es la caída desde el avión; contárselo al usuario al entregar.

# 111 «LAS BOTELLAS» · PARA LA OTRA CUENTA (02-01-2027). SIN PRISA, SIN HORA LÍMITE
**Palabras del usuario:** «no tengo prisa ahí ni hora ni nada. Q haga el vídeo entero revisando varias veces fallos y cosas q se puedan mejorar y q lo haga sin preguntar nada. Q el vídeo quede perfecto. Sobretodo revisar un par de veces el gancho (los primeros segundos del vídeo q enganchen, sean muy visuales y esté perfecto)».
- **NO preguntarle nada hasta entregar el vídeo terminado.** En este vídeo los errores del comprobador se arreglan sin consultarle, y luego se le cuentan en palabras sencillas. Las horas límite de antes (04:25 / 04:40) ya no valen. Esa cuenta tiene el uso entero: usar el equipo de agentes.
- Guion v7, su voz y los bocetos (`bocetos/`) están APROBADOS: no se cambian la historia, las palabras ni el reparto. Movimiento, cámara, efectos y planos nuevos del gancho se pueden mejorar. Máximo 2 cortes.

## Qué hay hecho
Voz con tres silencios (`audio/voz111.wav`, 65,23 s), animación de las 15 frases en primera versión (`three/escenas111_a/b/c.py`), sonido y música (`three/audio111.py`), subtítulos, render y montaje. Se animó con prisa (20 minutos): tratarlo como borrador. No hay ningún fotograma guardado: se pinta todo a tamaño completo.

## Pasos
1. **Preparar:** `SOLO_PREPARAR=1 bash three/reanudar.sh TALLER` (repone los archivos del motor que la copia parcial esconde). Guardar en GitHub siempre con `bash three/subir.sh "mensaje"` (no hace falta fusionar a mano).
2. **Gancho, ronda 1 (0–4,7 s, y hasta 14 s):** animador → crítico → arreglar. Ver abajo los fallos ya vistos.
3. **Resto del vídeo, ronda 1:** tiras de las 15 frases (`ESC=.5 NAV=2 bash three/tira.sh TALLER hoja.jpg 8 232 "f0-f1/paso"`), `pistas111.py` (saltos, quietos, caras tapadas) y `traspasos.js`. Crítico y arreglos.
4. **Pase entero en movimiento, a baja resolución** (`ESC=.5`, con sonido) → revisor → lista de mejoras → arreglar.
5. **Gancho, ronda 2:** mirar los primeros 5 s FOTOGRAMA A FOTOGRAMA y otra vez en movimiento. Preguntas: ¿el fotograma 0 se entiende solo y sin sonido? ¿pasa algo nuevo cada segundo? ¿hay algo enorme viniendo a cámara? ¿«vacías» tiene su remate visual? Si algo es flojo, tercera ronda.
6. **Ronda 2 del resto**, sonido ajustado a los golpes reales (falta `SUCESOS111_C.md`: sacarlo de `escenas111_c.py`).
7. **Render final a tamaño completo:** `bash three/reanudar.sh TALLER` (ESC=1; ≈1–1,5 h con 4 navegadores, no abrir más a la vez: la memoria va justa). Pinta, monta y sube solo.
8. COMPROBADOR + revisor fotograma a fotograma sobre el vídeo final; arreglar y repintar lo que falle; volver a pasarlo.
9. **Entregar:** `_VER`, `_SUBIR` (≈35 MB), el completo y el clip del momento especial (41,5–49,8 s), con el enlace del original https://www.youtube.com/shorts/otHCGk2tjG8 , más portada, título, descripciones, etiquetas y comentario fijado.

## Fallos ya vistos en el gancho (hoja: `revision/gancho_v1_0-13s.jpg`)
- **1,2–2,5 s:** las botellas caen en hileras rectas, como collares de cuentas, y el plano casi no cambia en 1,3 s. Tiene que ser una lluvia desordenada, cada una girando a su aire, de tamaños distintos, con varias ENORMES que pasan rozando la cámara.
- **3,0–4,1 s:** la botella se ve marrón, parece llena. En «vacías» hay que ver que está VACÍA (cristal claro, se ve a través, cae la última gota, mejor hacia la cámara) y que tenga remate.
- **4,7 s («Su capitán»):** plano azul vacío con el avión pequeño: medio segundo muerto y sin capitán. Entrar más rápido y con fuerza.
- **9,5 s («Pero él»):** la cámara pasa por una pared de chapa sin nada. Que siempre haya algo que mirar (botellas, cajas, su gorro asomando).
- Lo que SÍ funciona: el fotograma 0 (el basurero a caballo de la bomba volcando la caja, con botellas encima de la cámara), el avión con la luna detrás, el capitán soltando el volante y el primer plano del «Esta desafina».

## Otros fallos por mirar
- Control de movimiento: salto de ge, s05, s16 y s03 en 47,3 s; caras bajo el subtítulo en 21,8 (s03), 22,0 (s08), 34,5 y 43,7 s (s18); manos con tirones del capitán en 5,4–9,2 s; 13 s sin nadie grande en pantalla (sobre todo 43,7–49,8).
- La base (frases 4-7) se ha visto bien hasta el segundo 18. Lo de a oscuras y el búnker (frases 9-11 y 14-15) no lo ha revisado nadie más que su animador.
- Los estados salen con `somP=0` (sin la sombra del decorado sobre los personajes) solo por ir rápido: probar a quitarlo en `escenas111.py` y dejarlo si mejora.
- Cada arreglo del usuario y cada decisión, apuntados en `CONTEXTO.md`.
