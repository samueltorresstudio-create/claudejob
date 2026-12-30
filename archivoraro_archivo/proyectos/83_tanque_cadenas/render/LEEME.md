# Render del 83 · El tanque con cadenas (60 fps, SIN VOZ)

Kit autónomo: no depende de la nube. Tiempos PROVISIONALES (91,6 s, 5.496 fotogramas) hasta tener el MP3 del guion v5.

1. `git pull` en la rama `claude/archivoraro-skill`.
2. En esta carpeta: `node prepara.js`, `npm install`, `npx playwright install chromium`.
3. `node render83.js prueba` (3 fotogramas en `prueba/`; mirar que se ven bien). Probar también `GPU=1` (en PowerShell: `$env:GPU="1"`) y quedarse con el más rápido.
4. `node render83.js full 4` (4 navegadores en paralelo; subir si hay núcleos y RAM). Si se corta, relanzar: sigue donde iba.
5. `node render83.js montar` → `83_tanque_SIN_VOZ.mp4` y `83_tanque_SIN_VOZ_VER.mp4`.
