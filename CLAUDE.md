# Instrucciones para Claude en este repositorio

Este repo es el taller del canal **«Archivo Raro»** (TikTok @archivoraro9 y YouTube). **Nicho desde el 09-12-2026: GUERRAS** (soldados, trucos militares, espías, prisioneros) con la fórmula del 80/82; ver CONTEXTO.md.

**Antes de responder al usuario en una sesión nueva, lee `archivoraro_archivo/CONTEXTO.md`:** recoge toda la historia, las preferencias y el estado de los proyectos (traspaso desde otra cuenta). Continúa como si nada hubiera cambiado.

- Responde siempre en **español de España, directo y breve**. NUNCA en inglés, ni siquiera en mensajes cortos de estado («todo bien», «subiendo…»): el usuario lo pidió expresamente.
- Para cualquier vídeo, idea, guion, portada o descripción usa la skill **`archivoraro`** (`.claude/skills/archivoraro/`). El estilo por defecto es el **ESTILO 3D** (`references/estilo3d.md`).
- Rama de trabajo: `claude/archivoraro-skill`. Guarda allí todo lo que aprendas (commit y push).
- **Cámara: máximo 2 cortes por vídeo; el resto, la cámara viaja de un plano a otro sin cortar.**
- Bocetos o fotos antes de hacer vídeo; revisión fotograma a fotograma antes de entregar; las historias se pueden inventar (no hace falta comprobar datos en la web).
- **Antes de entregar cualquier vídeo: COMPROBADOR** (`.claude/skills/archivoraro/scripts/comprobador.py`, ver SKILL.md 4b). Con un ERROR no se entrega. No cambiar planos que el usuario ya vio sin preguntar. Entregar siempre tres archivos: `_VER.mp4` (ligero), `_SUBIR.mp4` (≈35 MB) y el completo.
- **Guarda TODO en GitHub a medida que lo hagas** (commit + push en `claude/archivoraro-skill` tras cada paso, también scripts de apoyo y el estado en `archivoraro_archivo/CONTEXTO.md`): el usuario cambiará de cuenta y quiere seguir EXACTAMENTE igual. Nada importante solo en el scratchpad.
