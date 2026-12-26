# Vídeo 102 · FASE 2: animación y sonido (del director). NO EMPEZAR sin el «sí» del usuario a los bocetos v2
Lee `FICHA.md` (gancho, planos, cámara), `.claude/agents/animador.md` y `sonidista.md`, `references/camara_rickscasa.md`, `proyectos/personajes_v2/LEEME.md` y el `ENCARGO_FASE2.md` del 100 (retención y caras valen igual). Plantilla: `proyectos/100_barco_torcido/three/`.
Taller: `/tmp/claude-0/s/713239681813/scratchpad/t102` (si no existe, `bash three/sync.sh TALLER`). Pintar fotos: `TO=115 bash boc.sh $W`, `bash ver.sh $W g1 17`.
Claves de `estado` (explicadas en `escenario102.js`): raya `raya desde ola olaH olaX olaW olaR olaZ ini tenso suelta tumbada lat`; desde el aire `gorda gordaP brilloR marca`; objetos `suelto agujeros regla farol silla focos barrera`; puertas `wc puertaC puertaH`; luz `luna hemiI solI luces hora`.
Personajes: `hm br gd gf(dormido) ge pz al(sinhat) pa ma ni vaca102 perro102`; opciones `cruz:1`, `contra:0..1`.
## Corregir al animar
- F0: el subtítulo no puede tapar la punta del poste; la cara del hombre, oscura pero legible. 18: el subtítulo tapa la base del poste, súbelo o baja la cámara.
- g4: postes más separados (parece una valla) y la raya entera en cuadro.
- 05: guardia entero, y la madre y el niño sin tapar por el padre. 15: hojas de la puerta enteras. 03: el toldo no roza el borde.
- 12: el hermano muy pequeño y el trigo parece hojas redondas: espigas de verdad; llegar a la ventana en 1,5 s.
- Sin probar en movimiento: la ola de postes y pasar de `cruz` a otra pose.
- Pasar las hojas de ojos y parpadeo antes de pintar.
## Orden
1. CLIP DEL GANCHO (0–4,6 s y la frase 2, con sonido y subtítulos) → se le enseña al usuario. 2. El resto del vídeo, sin voz o con su MP3 si ya ha llegado.
Duración 61–70 s; máximo 2 cortes. SIN git, SIN render entero (lo lanza el director).
