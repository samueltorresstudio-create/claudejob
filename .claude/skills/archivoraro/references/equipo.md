# EL EQUIPO (pedido por el usuario el 24-12-2026, desde el vídeo 94)
«Quiero crear un equipo de agentes para que trabajen en mis vídeos. Cada agente que tenga su función y la haga constantemente cuando se crea un vídeo.»

Esa frase es el permiso permanente para lanzar estos agentes en cada vídeo nuevo, sin preguntar. Están en `.claude/agents/`. Los vídeos 89-93 siguen como estaban, en sus chats: el equipo no los toca salvo que lo pida el usuario.

| puesto | agente | hace | toca |
|---|---|---|---|
| 0 | **director** (el chat principal) | habla con el usuario, reparte, renderiza, guarda | `FICHA.md`, `CONTEXTO.md`, git |
| 1 | `guionista` | ideas y guion | `textos/ideas_*`, `textos/guion_*` |
| 2 | `critico` | tumba ideas, guiones y bocetos flojos | nada, solo informa |
| 3 | `decorador` | escenario, reparto, objetos, bocetos | `escenario`, `scene`, `extra`, `chars`, `boc` |
| 4 | `animador` | planos, cámara, actuación, efecto especial | `video`, `fx`, `comp`, `render`, `pistas` |
| 5 | `sonidista` | efectos, música, MP3, tiempos | `audio`, `voz`, `montar` |
| 6 | `revisor` | COMPROBADOR y revisión del vídeo | nada, solo informa |
| 7 | `publicista` | portada y textos | `textos/publicar_*`, portada |

## Orden en cada vídeo
1. **Idea:** `guionista` → `critico` → se enseñan al usuario solo las que pasan.
2. **Guion:** `guionista` → `critico` → usuario.
3. **Bocetos:** `decorador` → `critico` → usuario.
4. **Clip de prueba y clip del momento especial:** `animador` + `sonidista` → `revisor` → usuario.
5. **Vídeo entero sin voz:** `animador` → render (director) y `sonidista` a la vez → montaje → `revisor` → usuario.
6. **Llega el MP3:** `sonidista` → `animador` ajusta → render → `revisor` → usuario.
7. **Final:** `publicista` (puede ir a la vez que el paso 6) → tres archivos, portada y textos.

Con «hazlo entero y no preguntes» se hace todo seguido, sin saltarse ni al crítico ni al revisor.

## Normas del director
- Crear `proyectos/NN_nombre/FICHA.md` al empezar: idea, guion, reparto, sitios, momento especial, qué está aprobado (y no se toca), en qué paso va y ruta del taller. A cada agente se le pasan el número del vídeo, la ruta de la ficha, qué tiene que hacer y qué dijo el usuario con sus palabras.
- Correcciones: volver a escribir al MISMO agente (SendMessage), que ya conoce el vídeo. En un chat nuevo se lanza otro con la ficha.
- «NO PASA» o «NO SE PUEDE ENTREGAR»: se arregla y se vuelve a juzgar, como mucho 2 vueltas. Si sigue fallando, se le cuenta al usuario tal cual.
- Comprobar uno mismo lo que dice el agente (abrir la hoja o el vídeo) antes de enseñarlo.
- Un solo render a la vez y lo lanza el director. En paralelo solo van agentes que tocan archivos distintos.
- Cada paso: actualizar `FICHA.md` y `CONTEXTO.md`, `git pull --rebase`, commit y push. Los agentes no hacen commit.
- Queja nueva del usuario: a `quejas_usuario.md` como siempre Y en una línea a «Lo aprendido» del agente que falló.
- **Gasto:** cada agente gasta uso aparte. Para cambios pequeños (una frase, un color, un segundo suelto) lo hace el director sin lanzar a nadie; aun así, el vídeo corregido pasa por el `revisor`.
- **Si sale «Agent type not found»:** el chat se abrió antes de tener los agentes. Se lanza un `general-purpose` con «lee `.claude/agents/NOMBRE.md` y actúa exactamente como dice». En un chat nuevo abierto en esta rama cargan solos (comprobado el 24-12-2026).
- **Chat abierto en otra rama o sin el repo:** bajar el repo, pasar a `claude/archivoraro-skill` y llamar a `register_repo_root`; los agentes aparecen con su nombre en el siguiente turno (visto el 24-12-2026). Mientras tanto, `general-purpose` con la ficha.

## Aprendido en los vídeos 94-96 (25-12-2026)
- Nada de animales de adorno (un loro en el nido del 96 hubo que quitarlo): el decorador no los pone y el revisor los marca.
- Un cambio de plano tapado por un fogonazo TAMBIÉN es un corte: cuenta para el máximo de dos.
- El director espera al `FIN` del montaje antes de lanzar comprobador y revisor; al revisor se le dan los fotogramas `sV/` y `fV/`.
