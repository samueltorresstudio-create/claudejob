# Instrucciones para Claude en este repositorio

Este repo es el taller del canal **«Archivo Raro»** (TikTok @archivoraro9 y YouTube). **Nicho desde el 09-12-2026: GUERRAS** (soldados, trucos militares, espías, prisioneros) con la fórmula del 80/82; ver CONTEXTO.md.

**⛔ PRIMER MENSAJE DE CADA SESIÓN NUEVA: empieza tu respuesta recordándole al usuario que active el autocompact (resumen automático de la sesión, para que no gaste tanto uso), y después responde a lo que pida.** (Desde el 22-12-2026 el límite está puesto a 400.000 tokens en `.claude/settings.json`, a petición suya; si ese archivo sigue así, basta con decirle que ya está puesto.)

**Antes de responder al usuario en una sesión nueva, lee `archivoraro_archivo/CONTEXTO.md`:** recoge toda la historia, las preferencias y el estado de los proyectos (traspaso desde otra cuenta). Continúa como si nada hubiera cambiado.

- Responde siempre en **español de España, directo y breve**. NUNCA en inglés, ni siquiera en mensajes cortos de estado («todo bien», «subiendo…»): el usuario lo pidió expresamente.
- Para cualquier vídeo, idea, guion, portada o descripción usa la skill **`archivoraro`** (`.claude/skills/archivoraro/`). El estilo por defecto es el **ESTILO 3D** (`references/estilo3d.md`).
- **Equipo de agentes (el usuario, 24-12-2026):** en cada vídeo nuevo (desde el 94) lanza SIEMPRE a los agentes de `.claude/agents/`, cada uno en su paso, sin que lo pida. Tú eres el director. Reparto y normas en `.claude/skills/archivoraro/references/equipo.md`.
- **Estilo absurdo (robos, cárceles, secuestros, bombas; «La frontera», «La raya amarilla»):** lee `.claude/skills/archivoraro/references/video_absurdo.md`. Si el usuario dice solo «empieza el vídeo de X», con eso basta.
- Rama de trabajo: `claude/archivoraro-skill`. Guarda allí todo lo que aprendas (commit y push).
- **Cámara: máximo 2 cortes por vídeo; el resto, la cámara viaja de un plano a otro sin cortar.**
- **Nada normal: cada vídeo lleva un EFECTO ESPECIAL espectacular (2–4 s) y todo entra de forma extravagante** (semilla → árbol al instante). Cuando el efecto esté hecho, se le pasa al usuario un clip solo de ese momento. Ver SKILL.md y `referencias/ref_efectos_ricksclips/ANALISIS.md`.
- Bocetos o fotos antes de hacer vídeo; revisión fotograma a fotograma antes de entregar; las historias se pueden inventar (no hace falta comprobar datos en la web).
- **Antes de entregar cualquier vídeo: COMPROBADOR** (`.claude/skills/archivoraro/scripts/comprobador.py`, ver SKILL.md 4b). Con un ERROR no se entrega. No cambiar planos que el usuario ya vio sin preguntar. Entregar siempre tres archivos: `_VER.mp4` (ligero), `_SUBIR.mp4` (≈35 MB) y el completo.
- **⛔ ERRORES DEL COMPROBADOR (el usuario, 29-12-2026: «pásame los errores que detecte el comprobador y yo decido si lo arreglas o no»):** al pasarlo, darle la lista en palabras sencillas (segundo, qué se ve, si es falsa alarma, cuánto se tarda) y esperar su decisión antes de arreglar.
- **⛔ ENLACE DEL ORIGINAL (el usuario, 29-12-2026: «siempre que hagamos este tipo de vídeos, cuando me des el vídeo nuestro pon el enlace del original»):** en cada mensaje en que se le pase un vídeo nuestro basado en otro (también montajes a medias), poner el enlace completo del original: `https://www.youtube.com/shorts/ID`. El ID está en la línea ORIGEN del guion y en `ideas_guardadas.md`; al elegir una idea, apuntar siempre ahí su enlace.
- **RADAR DE IDEAS (el usuario, 30-12-2026):** programa que busca cada día historias en inglés que explotan. Está en `archivoraro_archivo/radar/`; pasos y normas en `radar/DIARIO.md`. Cuando pida ideas, mirar antes el último `radar/informes/`.
- **Guarda TODO en GitHub a medida que lo hagas** (commit + push en `claude/archivoraro-skill` tras cada paso, también scripts de apoyo y el estado en `archivoraro_archivo/CONTEXTO.md`): el usuario cambiará de cuenta y quiere seguir EXACTAMENTE igual. Nada importante solo en el scratchpad.

## Sesiones y memoria (el usuario, 10-12-2026)
- La sesión nueva NO recuerda la conversación: solo sabe lo que está escrito en GitHub. Por eso **todo lo que se hable (reglas, quejas, gustos, decisiones, detalles pequeños, estado del vídeo) se apunta en el momento** en `CONTEXTO.md` o en la skill, y commit + push.
- **Una sesión por vídeo** (de la idea a la entrega). Antes de cerrar o si el usuario dice «guarda todo en GitHub»: apuntar en `CONTEXTO.md` en qué paso va el vídeo, qué le gustó y qué no, qué falta y dónde están los archivos, y subirlo.
- **Sesión larga (≈400.000 tokens o muchas vueltas de cambios):** guardar el estado completo en `CONTEXTO.md`, subirlo y avisar al usuario de que conviene abrir una sesión nueva (cada mensaje de una sesión larga gasta mucho más uso).
- **⛔ AVISO DE SESIÓN LARGA, EN CUALQUIER TIPO DE CHAT (el usuario, 13-12-2026: «que me avise cada vez que la sesión se alargue mucho, en cualquier tipo de chat»):** vale para vídeos, ideas, guiones, preguntas sueltas, todo.
  - Avisar CADA VEZ que la sesión ya sea larga, no solo una vez.
  - Es larga si pasa una de estas tres cosas: ≈400.000 tokens, la conversación ya se ha resumido (autocompact) alguna vez, o van más de 10–15 vueltas de cambios.
  - El aviso va al final de la respuesta, en una línea clara: «Esta sesión ya es muy larga y cada mensaje gasta mucho uso: conviene abrir una nueva».
  - Antes de avisar, dejar el estado guardado en `CONTEXTO.md` y subido, y ofrecer el mensaje para pegar en la sesión nueva.
- Los fotogramas renderizados en la nube se pierden al cerrar la sesión: avisar antes de cerrar a mitad de un render. Lo del PC se conserva.
- Al empezar una sesión nueva: leer `CONTEXTO.md`, la skill y `references/quejas_usuario.md`; si el usuario lo pide, resumirle sus reglas para que compruebe que no falta nada.
- **⛔ IDEAS GUARDADAS (el usuario, 26-12-2026: «guárdatelas y acuérdate de ellas para cuando te pregunte cuál es la mejor»):** cuando pregunte cuál es la mejor idea, qué vídeo hacer o pida ideas, leer antes `.claude/skills/archivoraro/references/ideas_guardadas.md` y meterlas en la comparación. Las ideas nuevas: originales, no casos reales que ya cuenta todo el mundo. En este estilo (atracos, bombas, secuestros, absurdas) **NO va «Verás»** ni explicación: historias absurdas que van a más (el usuario, 26-12-2026).
