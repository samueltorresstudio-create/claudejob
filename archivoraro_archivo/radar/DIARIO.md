# EL RADAR: qué se hace cada día
Pedido por el usuario el 30-12-2026: «un programa que analice YouTube y me vaya sacando ideas que hayan explotado todos los días en inglés y hacerlas nosotros pero con algo distinto».

## Pasos (cada uno, menos de 1 minuto; desde `archivoraro_archivo/radar/`)
1. `python3 radar.py mirar`
   Después: `python3 sembrar.py ID ID…` con los de `por_sembrar.json` y `python3 radar.py canales`.
2. `python3 radar.py analizar`, repetir con 25 s de espera hasta que diga «quedan 0» (máximo 8 veces: Gemini gratis deja pocas por minuto).
3. `python3 radar.py copias`
4. `python3 radar.py informe` → `informes/FECHA.md`
Si YouTube contesta 429, NO insistir ese día ni buscar otra forma de entrar: seguir con lo que haya y decirlo.

## Después, el criterio lo pone Claude (Gemini se equivoca)
- Leer las normas de ideas en `ideas_guardadas.md` y el final de `quejas_usuario.md`.
- De las que CUMPLEN, mirar la miniatura (`https://i.ytimg.com/vi/ID/oar2.jpg`) y volver a pensar si encajan. Rescatar alguna descartada si el motivo es falso (al principio llamaba «videojuego» a animaciones 3D normales).
- **⛔ SOLO NUESTRO NICHO (el usuario, 30-12-2026: «te recuerdo que tiene que ser de nuestro nicho»):** cárceles y fugas, atracos a bancos o furgones, robos de joyas o museos, policía contra ladrón, contrabando, secuestros, bombas, guerra y espías. Se tiene que notar en la primera frase. Fuera: líos de vecinos, oficinas, tiendas, trabajos y curiosidades, aunque haya un robo pequeño.
- Mínimo 500 mil visitas en el original. Por debajo solo como «ojo, está subiendo», sin recomendarla.
- Máximo 3 ideas al día, y una recomendada. **Si ninguna vale, decirlo: mejor cero que rellenar.**
- Cada idea lleva: enlace del original y visitas · la historia en 2 o 3 frases · **lo nuestro distinto** (otro sitio, otros objetos, otro personaje y otro final; escrito por Claude, no el borrador de Gemini) · copias en español con enlace y visitas · título corto.
- No copiar frases ni planos del original: se coge el truco, y se cuenta otra historia.
- Apuntar las buenas en «🏆 LAS MEJORES» de `ideas_guardadas.md`. Commit y push.
- NO empezar el vídeo: elige él.

## Archivos
`ejemplos.json` ideas ya juzgadas por el usuario; `radar.py probar` comprueba que el filtro acierta con ellas (añadir cada sí o no suyo) · `canales.json` canales vigilados, con nota de 0 a 10 de parecido al nuestro (aprende solo) · `datos.json` visitas de cada día · `analisis.json` lo que vio Gemini · `vistos.json` ya enseñados o descartados · `busquedas.txt` búsquedas por turnos · `sembrar.py ID …` añade el canal de un vídeo que guste · `radar.py canales` puntúa los canales nuevos.

## Lo que no puede hacer
No ve todo YouTube: ve los 15 últimos vídeos de los canales vigilados y unas 5 búsquedas al día. No mira TikTok ni Instagram. Lo de «en español no hay» es entre los títulos mirados.
