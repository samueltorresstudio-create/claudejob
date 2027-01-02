# 111 · 2.ª tanda (decorador B) — claves nuevas y pedidos
Pintar: `bash three/r_b.sh E3,M1 2` (taller w111b). Planos en `boc111_b.py`, piezas en `extra111_b.js`; `r_b.sh` lo mete en el taller. Para animar hay que cargarlo también en `escenario111.js` (import + `EXTRA111B.tres(...)`) y al final de `comp111.html`.
## Claves
- `bunker:1` (con `selva:0, base:0`): sala del búnker en el origen, puerta tapada en z −3. `lampB` = fuerza de sus dos faroles colgados.
- `carro:{p,ry,s,luz}` · `cocos:[[x,y,z,s]]` · `palB:[[x,z,forma 0-2,ry,escala,inclina,altoY,doblez]]` (doblez + = se comba hacia −x; animarlo crea una malla por valor: usar pocos).
- Sueltos 2D (`suelto`): `golpe`, `estrella`, `antifaz`, `notas`, `rayas`, `farolL` (encendido, con `sinLuz:1`), `brillo` (`a`), `velo` (`a`, oscurece lo que hay detrás).
- `s02` con `id` acabado en `sinA` = sin el antifaz puesto. Todos los soldados llevan ojeras (`window.OJERAS111 = 0` las quita).
- En `boc111_b.py`: `pie(C,x,z,y)` pone los pies en una columna de pantalla; `manoP` da el punto de una mano libre.
## Fallos vistos en archivos de otros
- `selva111.js` línea 76: el núcleo de los faroles lleva `depthTest:false` y se pinta encima de la bomba. En M3 lo esquivo quitando los que caen debajo; en movimiento habrá que recalcular o poner `depthTest:true`.
- `k_dolor` no existe en `pjn.js`: sale cara de `k_deadpan`. Para el golpe se usa `k_esfuerzo`.
- Un farol en `oL`/`oR` sale apagado de noche (se le multiplica el azul): usar el suelto `farolL`.
## Pendiente de E6
- La bola roja de la barra del carro cae en la nariz de `s12` y los faroles colgados pisan el salacot: bajar `s` del carro no, subir la barra (3,0 → 3,4) y mover `s12` de 560 a 600.
