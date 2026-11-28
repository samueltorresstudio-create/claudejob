# Render del 79 v2 (las vacas con gafas, rehecho) en tu ordenador (Windows)

Esta es la versión nueva, la que sigue el PLAN_v3: 28 planos, cámara en plano medio y siempre en movimiento, poses con codo y caras nuevas, y la luz rehecha. Va **sin audio** y con tiempos estimados. Cuando tengas la voz, se vuelve a sincronizar.

## Preparación (si ya lo hiciste con el 79 anterior, sáltala)
1. Instala lo que falte: Git, Node.js LTS y ffmpeg (`winget install Git.Git OpenJS.NodeJS.LTS Gyan.FFmpeg`).
2. Ejecuta `git pull` en la carpeta del repo, en la rama `claude/archivoraro-skill`.
3. En `archivoraro_archivo/proyectos/79_vacas_puertas/video_v2` ejecuta `npm init -y`, luego `npm install playwright` y luego `npx playwright install chromium`.

## Render
1. **Prueba rápida:** `node render.js preview 2,12,31,38,43,62,69` y mira la carpeta `preview/`.
2. **Completo:** `node render.js full 6`.
   - El 6 es el número de pestañas en paralelo; ajústalo a los núcleos de tu PC.
   - Son unos 2.110 fotogramas (70,4 s a 30 fps).
   - Si se corta, vuelve a lanzarlo con `set R0=<fotograma>` y `node render.js full 6`, y seguirá desde ese fotograma.
3. **Montar sin audio:** `ffmpeg -y -framerate 30 -i frames/f%05d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart 79_vacas_v2_SIN_AUDIO.mp4`
4. **Pásame el MP4** para la revisión fotograma a fotograma, con los 4 agentes.
