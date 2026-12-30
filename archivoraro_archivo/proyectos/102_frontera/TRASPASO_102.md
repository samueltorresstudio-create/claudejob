# TRASPASO del 102 «La frontera» (27-12-2026, 01:50 UTC). Lo termina otro chat
El usuario ya aprobó el guion v2, los personajes y los bocetos, y ha dicho «Monta el vídeo de la frontera». No hay que pedirle nada más para acabarlo. Sin voz: su MP3 no ha llegado; se entrega con subtítulos, efectos y música.

## Hecho y guardado
- **Animación entera:** 68,97 s, 2.069 fotogramas, 2 cortes (50,9 y 58,97). `three/video102.py`, `escenas102.py`, `motor102.py`; tiempos en `three/SUCESOS102.md`.
- **Decorados y carteles nuevos** (queja «pocos detalles» y «carteles muy feos, el de cárcel»): `escenario102.js`, `scene102.js`; hojas `bocetos/102_v10_detalle.jpg` y `102_v10_carteles.jpg`. El usuario TODAVÍA NO las ha visto.
- **Sombras de la cara** corregidas (cara blanca, gris suave): `pjn.js`, `comp102.html`. **Vaca y perros** rehechos: `chars102_2d.js`.
- **Sonido:** `three/audio102.py` escrito y ya da un WAV completo; se cortó mientras lo afinaba con `three/estudio/mide_audio.py`. Falta: pasar el medidor (`python3 mide_audio.py RUTA/V`, sin extensión), corregir lo dudoso y ampliar `montar102.sh` (ahora solo hace el mudo; modelo: `../100_barco_torcido/three/montar100.sh`). El WAV sale con su volumen final: sin loudnorm.

## Falta, en orden
1. Taller nuevo en el scratchpad: `bash three/sync.sh TALLER` (ruta absoluta), `cd TALLER`, `python3 video102.py frames sub > fV.json`, `node render102.js prueba`. Mirar las fotos: personajes nuevos (cara blanca, brazos negros), decorados v10 y ningún «VUELVA PRONTO» ni «ZONA VIGILADA». Si salen personajes color carne, falta `pjn.js` en `comp102.html` o `PJN=1 TRAZO=1`.
2. Antes del render, mirar una foto por segundo del vídeo con los decorados nuevos: que ningún objeto nuevo tape una cara, una mano o la raya cuando la cámara se mueve (los decorados solo se han visto en fotos fijas).
3. Terminar el sonido (puede ir a la vez que el render).
4. Render entero: `node render102.js full 2`, en segundo plano. Se calculó 1 h con los decorados viejos; medir con `prueba`. Si se corta, se relanza igual y sigue.
5. Montaje con sonido → COMPROBADOR (`.claude/skills/archivoraro/scripts/comprobador.py`, SKILL.md 4b) → agente `revisor`. Con un ERROR no se entrega.
6. Entregar: `_VER.mp4` (ligero), `_SUBIR.mp4` (≈35 MB), el completo (fuera de git) y un clip suelto del momento especial (la raya se traga la cárcel, 44,05–46,2 s). Después, agente `publicista`: portada y textos.
7. Cuando llegue el MP3 de la voz: `voz102.json` recoloca los tiempos solo.

## Puntos flojos por mirar
- 27,9–28,8: el guardia flaco se ve pequeño; a los 31 s lo tapa el hombre.
- 58,9–59,1: cielo azul vacío. 59,3–60,9: los hermanos empiezan muy pequeños.
- 20,87: una ventana cambia de color de golpe en el barrido.
- 34,7, 53,4, 54,2 y 63,4: manos muy rápidas; mirarlas en movimiento.
- 65–66: se quitó la sombra de media cara (queja de las sombras); comprobar que el gesto se entiende sin ella.
- Celda: el cartel de la gallina lleva un sello con una X y la norma dice «sin X ni sellos»: cambiarlo por una mancha o quitarlo.
- La máquina tiene 4 núcleos: 2 navegadores para el render y nada más pesado a la vez.
