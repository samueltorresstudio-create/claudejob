# ENCARGO DEL DECORADOR · 111 · 1.ª TANDA
Lee `FICHA.md`, el guion, `.claude/agents/decorador.md` y las quejas de bocetos y escenario (110 y 109 al final de `quejas_usuario.md`).
**Nivel a igualar: `proyectos/110_pin/bocetos/arranque.jpg` y `trono.jpg`** (materiales con brillo, sombra, color vivo, profundidad). Ábrelos antes de empezar. NO el del 87 (`87_bombas_rebote/bocetos/hoja_bocetos_87_v1.jpg`): cara amarilla y agua sosa; y el avión, la bomba y los aviadores no se pueden parecer a los suyos.

## Técnica
- Base: copia la estructura de `proyectos/110_pin/three/` a `proyectos/111_botellas/three/` con nombres 111 (`escenario111.js`, `scene111.js`, `chars111_2d.js`, `objetos111.js`, `comp111.html`, `boc111.py`, `stills.js`, `pinta111.js`, `sync.sh`, `r.sh`…). Solo lo que haga falta: fuera estatua, trono, coche, cajero, fuegos. Lo común se coge del 110 con `sync.sh`, sin duplicarlo.
- Taller: `/tmp/claude-0/s/889057456044/scratchpad/w111`. El del 110 ya funciona en `…/scratchpad/w110` con `bash …/scratchpad/trabajo/r110.sh F0,E4 2` (18 s de carga y 8–11 s por foto): míralo de ejemplo.
- El repositorio está a medias: si falta un archivo de otro vídeo, `git show HEAD:RUTA > RUTA`. NO uses `git grep HEAD`, `git ls-tree -l` ni `git log -p`: se bajan gigas.
- Cada orden, menos de un minuto; las fotos, en paralelo con `r.sh nombres n` (4 procesadores).
- De noche, pero con COLOR: azul y turquesa de luna, luz naranja de la bodega y de las antorchas, bordes de luz en los personajes. Nada de negro plano ni gris. Solo M2 es oscura de verdad, y ahí brillan los faroles.
- Trescientos faroles en M2: puntos de luz con halo y una mancha cálida en las copas de las palmeras (instancias), no trescientas luces de verdad.

## Lo que mira el usuario
Avión REALISTA (proporciones, cristales, remaches, hélices borrosas), no de cajas · botella reconocible al instante, vidrio marrón con etiqueta, brillo y transparencia · personajes grandes (cabeza de quien habla ≥ 25 % del ancho), apoyados, con sombra, agarrando las cosas de verdad · nadie enano · punto medio de detalle: 4–5 piezas que hagan reconocible cada cosa, ni pelado ni recargado · nada pegado a la pantalla (ni gotas ni manchas en el objetivo) · sin cara de bebé (`k_pucheros`, `k_admira`) · un cartel legible por plano como mucho · logo del canal visible en el avión · `traspasos.js` pasado.

## Entrega
`bocetos/F0…F3.jpg`, `E1.jpg`, `E2.jpg`, `M2.jpg`, `M4.jpg`, `reparto.jpg` y dos hojas: `arranque.jpg` (F0–F3 en fila, como la del 110) y `escenas.jpg` (E1, E2, M2, M4). Más `CLAVES_ESCENARIO.md`. Abre cada foto a tamaño real y arréglala antes de darla por hecha. Informe corto: rutas, claves, puntos flojos sin maquillar. Sin commits y sin tocar `CONTEXTO.md` ni la ficha.
