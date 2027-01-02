# 111 · ENCARGO DE ANIMACIÓN (el director, 02-01-2027). HAY PRISA DE VERDAD: el vídeo se entrega a las 04:25 (hora de Madrid)
Tu papel: `/home/user/claudejob/.claude/agents/animador.md`. Lee SOLO, por este orden: `PLAN_ESCENAS.md` (manda; los arreglos del final también), `CLAVES_ESCENARIO.md`, `three/PEDIDOS_B.md`, `three/escenas111.py` y `three/motor111.py` (ayudas), tus planos en `three/boc111.py` / `three/boc111_b.py`, y de ejemplo de nivel las primeras 120 líneas de `../110_pin/three/escenas110_a.py`. Nada más: el tiempo vale más que leerlo todo.

**Reparto (un archivo cada uno, nadie toca el de otro):**
- A `escenas111_a.py` = EL AVIÓN: tramo 1 (frases 1-3, 0 → T_2), tramo 3 (frase 8, T_3 → T_4), tramo 5 (frases 12-13, T_C1 → T_C2).
- B `escenas111_b.py` = LA BASE: tramo 2 (frases 4-7, T_2 → T_3).
- C `escenas111_c.py` = A OSCURAS: tramo 4 (frases 9-11, T_4 → T_C1, lleva el MOMENTO ESPECIAL) y tramo 6 (frases 14-15, T_C2 → final).
Todo nombre propio acaba en `_a`, `_b` o `_c`. Empalmes sin corte: `VISTA_2`, `VISTA_3`, `VISTA_4`. El que LLEGA hace el viaje entero (A: la caída del avión a la hamaca, 12,9 → 14,0, siguiendo a la botella que tira; B acaba quieto en VISTA_3; A: la subida de VISTA_3 a VISTA_4 dentro de la frase 8, en ≈0,7 s; C: el picado de VISTA_4 a las palmeras en ≈0,5 s). En los viajes: `log` en las opciones del plano, `avion`, `selva:1` y `base:1` a la vez, `**AIRE`.

**Reglas que no se negocian**
- Todo atado a la voz: `tw(frase,"palabra")`, `ini(n)`, `ult(n)`. Lo que se oye, se ve a la vez.
- Cada 1–1,5 s PASA algo. Anticipación, golpe, rebote. Nadie grande quieto más de 0,7 s; los que no hablan reaccionan. Pies que no patinan. El que habla, grande y con la boca moviéndose (`b=[(ini, fin)]`).
- La cámara viaja en curva suave, sin parones, sin atravesar nada. Ni un corte más.
- Ninguna cara ni nada importante en y 1380–1530 de 1920 (ahí va el subtítulo).
- Sin estrellitas de mareo, notas musicales, rayas ni símbolos. Sin k_pucheros ni k_admira. Soldados de UNIFORME (ya lo llevan solos).
- POCOS personajes por plano (menos de 9 si se puede; el resto lo hace el gentío pintado del fondo): cada uno cuesta tiempo de render. Nada de `mir` ni `fun`. Los estados salen ya con `somP=0`.
- Plano ya dibujado en los bocetos = plano que se respeta: el usuario los ha aprobado.

**Cómo se prueba (4 procesadores para todos):** tu taller propio, `bash three/sync.sh TALLER`; `python3 video111.py plan`; tiras con `ESC=.5 NAV=1 bash three/tira.sh TALLER hoja.jpg columnas ancho "f0-f1/paso"` (ESC=.5 = decorado a media resolución, el doble de rápido). Pide pocos fotogramas (8–12 por tira) y solo de tu tramo. UN navegador cada uno. Órdenes de menos de un minuto. Saltos y quietos: `python3 video111.py frames > fV.json && python3 pistas111.py fV.json > /dev/null` (gratis, sin pintar: úsalo mucho).

**Tiempos:** a las 03:13 (Madrid: `TZ=Europe/Madrid date`) tiene que existir una primera versión COMPLETA de tus tramos, aunque sea basta: sin huecos y sin fallar. A las 03:25, la definitiva. A esa hora se para estés como estés: el render empieza entonces. Ve guardando siempre una versión que funcione. En cuanto un tramo tuyo esté definitivo, dilo (es lo primero que se pinta).
Sin commit, sin lanzar agentes, sin tocar archivos de otros (si algo del decorado falla, arreglo mínimo y dilo).
**Al acabar:** `three/SUCESOS111_X.md` con cada golpe y su segundo (atado a la palabra), para el sonidista. Informe de 120 palabras: qué tramos están, qué has mirado y puntos flojos sinceros.
