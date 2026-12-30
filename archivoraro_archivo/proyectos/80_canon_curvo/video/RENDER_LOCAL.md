# Render del 80 · El cañón curvo en tu ordenador (Windows)

El vídeo ya se renderiza en la nube y te llega el MP4. Este archivo solo hace falta si quieres renderizarlo tú.

## Preparación (sáltala si ya lo hiciste con el 79)
1. Instala lo que falte: `winget install Git.Git OpenJS.NodeJS.LTS Gyan.FFmpeg`.
2. En la carpeta del repo, ejecuta `git pull` en la rama `claude/archivoraro-skill`.
3. En `archivoraro_archivo/proyectos/80_canon_curvo/video` ejecuta:
   - `npm init -y`
   - `npm install playwright`
   - `npx playwright install chromium`

## Render
- Haz doble clic en `render_con_voz.bat`.
- Renderiza los 2.520 fotogramas (84 s a 30 fps) y los monta con `audio.wav`, que ya lleva tu voz, la música y los efectos.
- El resultado es `80_canon_curvo_CON_VOZ.mp4`.
- Para probar primero unos fotogramas: `node render.js preview 1,10,20,35,45,60,70,80`. Salen en `preview/`.
