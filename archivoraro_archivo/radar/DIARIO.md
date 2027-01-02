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

## Búsqueda a fondo (cuando pida «minas de oro» o el día salga flojo)
Lo que mejor encuentra (30-12-2026): WebSearch con `allowed_domains: youtube.com` y frases como «why did this prisoner every day guards laughed animation». Saca canales pequeños con nuestro molde que la búsqueda de YouTube no enseña. Después:
1. `python3 mirar_id.py ID…` visitas, fecha y duración de esos vídeos. 2. `python3 sembrar.py ID…` y `radar.py canales`. 3. `python3 hondo.py` lee unos 48 Shorts por canal y guarda en `hondo.json`. 4. `python3 ver.py ID…` Gemini los ve y pasa el filtro (tras unos 12 vídeos seguidos contesta 429 y no vuelve en un buen rato). 5. Copias en español con `radar.busca(frase,'','es','ES')` y WebSearch.
Buscar en YouTube ordenando por visitas (parámetro sp) devolvió 0: no usarlo.
**⛔ OBLIGATORIO antes de enseñar nada (01-01-2027): `python3 yavistas.py ID ID…`. Si dice «YA VISTA», no se enseña. Y `python3 hoja.py SALIDA.jpg ID…` para mirar los fotogramas.** Además, `grep` del objeto clave en CONTEXTO.md, `quejas_usuario.md` y `textos/ideas*`: el 30-12 cuatro de las mejores ya estaban hechas, vistas o rechazadas.

**⛔ REGLA (30-12-2026):** solo se enseñan originales que YA son del nicho (cárcel, robo, atraco, policía, contrabando, secuestro, bomba, guerra o espías). No trasladar virales de otros temas. Si no hay, se dice que hoy no hay.

**Dos avisos (30-12-2026):**
- Con Gemini sin cupo, `mirar` dice «0 encajan por título» y vacía `candidatos.json`: NO significa que no haya nada. Repasar los títulos de `datos.json` a mano.
- Buscar también en ruso, hindi, portugués, alemán, francés, polaco e italiano: él solo pide que no esté en ESPAÑOL. Así salió J1. Comprobar siempre el idioma del canal: YouTube traduce los títulos.

**Mina de canales (30-12-2026), lo que más encuentra:** búsquedas con títulos del estilo («why he…», «the prisoner who…») → oembed para sacar el canal de cada corto → página /shorts de cada canal → quedarse con lo de 500 mil o más. Rinde muy poco: de unos 105.000 vídeos, 2 que cumplen todo. Lo que más tira ideas es que ya haya copia en español a los pocos días: buscar copias ANTES de mirar nada más.

**02-01-2027, lo más rápido:** WebSearch «extended» con `allowed_domains: youtube.com` → IDs → `MIN=250e3 python3 mina.py salida.json ID…` (canal de cada ID y sus ~48 Shorts en unos 3 s; `*YA` = ya vista). La duración no se puede leer hoy (YouTube pide iniciar sesión): `s` de `busca` marca 60 en los Shorts y NO es la duración real.
