# 108 · CLAVES DEL REPARTO Y DE LOS OBJETOS DE MANO (decorador B, 29-12-2026)
Archivos: `three/chars108_2d.js` (dibujo, ropa, pelo, medidas) · `three/reparto108_v3.js` · `three/objetos108.js` · `three/pjn.js` (solo el motor: ya no guarda ningún reparto) · `three/hoja_b.js` (hojas).
Hojas: `bocetos/b_reparto.jpg`, `b_caras.jpg`, `b_objetos.jpg`, `b_espaldas.jpg`, `b_carretilla.jpg`.

## Personajes (`who`)
| who | quién | H | h | pierna | lx | calva (m) | con pelo (m) | cabeza ancho (m) |
|---|---|---|---|---|---|---|---|---|
| la | LADRONA | 1.46 | 800 | 890 | 60 | 2,03 | 2,12 | 0,57 |
| je | JEFE DEL ESTADIO | 1.52 | 800 | 650 | 128 | 1,87 | 1,89 | 0,71 (con las matas ≈ 1,1) |
| vi | VIGILANTE | 1.52 | 800 | 760 | 88 | 1,96 | 2,18 | 0,66 |
| af | HINCHA del pelo afro | 1.42 | 820 | 880 | 60 | 1,99 | 2,38 | 0,54 (el pelo ≈ 0,95) |
| ab | ABUELA del chándal | 1.46 | 790 | 700 | 84 | 1,83 | 2,16 | 0,62 |
| pa | PADRE con la hija a hombros | 1.48 | 800 | 760 | 90 | 1,93 | 2,03 · con la niña 2,67 | 0,61 |
| tr | TRAJEADO de cara pintada | 1.46 | 860 | 860 | 66 | 2,06 | 2,27 | 0,59 |
| hj | la hija (va DENTRO de `pa`; no se pone suelta) | 1.0 | 560 | 620 | 70 | – | – | – |

Son altos de propósito (como en el 107): puertas y cajero, a su medida. El más bajo es el 88,8 % del más alto.

**Para `motor108.py`** (todavía lleva las medidas del 107, hay que cambiarlas):
```python
MD0 = dict(la=(1.46, 800, 890), je=(1.52, 800, 650), vi=(1.52, 800, 760), af=(1.42, 820, 880), ab=(1.46, 790, 700), pa=(1.48, 800, 760), tr=(1.46, 860, 860), hj=(1.0, 560, 620))
LX = dict(la=60, je=128, vi=88, af=60, ab=84, pa=90, tr=66, hj=70)
```

### Claves de cada uno
- Todos: `nuca: 1` = de espaldas (para la multitud que se gira). Entero de frente o entero de espaldas, nunca a medias.
- `la`: `cad` = balanceo de la cadenita (unidades, ±40). Guantes: siguen solos el antebrazo; manopla con pulgar si la mano va vacía y puño si lleva algo. Para cerrar el puño sin objeto (empujar la carretilla, segunda mano del punto): `oR: {k: 'nada'}`. No usar con ella `k_llanto`, `k_panico` ni gotas de sudor: nunca suda.
- `je`: el abrigo baja 180 unidades por debajo de la cadera y tapa el muslo: en el baile, levantar el pie ≤ 160 o se ve la pierna salir del bajo.
- `vi`: gorra suelta por el aire con `{hatOf: 'gorraVi'}` (sale con los rizos). Casi siempre con `oR: {k: 'bocadillo108', s: .8, r: 8}`.
- `af`: `buf` −1..1 = hacia dónde se va la bufanda (viento o paso; ±.4 andando).
- `pa`: `hija: { face, look, talk, blink, faceFrom, faceU, tilt, bote 0..1, R: [dx, dy], oR }`. `R` = su mano derecha desde su cadera (por defecto [500, −520], con el banderín); `oR: 0` se lo quita. Manos del padre en los tobillos de la niña: L (−.17, .98) y R (.17, .98).
- `ab`: radio a la oreja con R (.43, 1.36) y `oR: {k: 'radio108', s: .8, r: -12}` (sin `suena`: las ondas le caen encima de la cara).
- `tr`: el verde es la mitad izquierda de la pantalla.
- Caras: las de `PJNEX` de pjn.js (k_contento, k_rabia, k_susto, k_duda, k_deadpan…). `k_malvado`, `k_dolor` y `k_guino` NO existen con PJN=1 (salen inexpresivas): usar `k_maldad`, `k_esfuerzo`, `k_guinio`.

### Manos
`MANO108(who, 'L'|'R', dx, dy, delante)` da la mano en metros desde los pies (dx a la derecha de la pantalla). Lista para `pose: {L, R}`.

## Objetos (`oL` / `oR: {k, s, r, …}`; la mano, en 0,0)
| k | claves | s recomendada |
|---|---|---|
| bocadillo108 | `mord` 0..3 bocados · `papel: 0` | .8 |
| movil108 | mapa con punto rojo: `px`, `py` −1..1 (dónde está), `on` 0..1 (latido), `ruta: 1` · `modo: 'bat'` = 100 % · `dorso: 1` | .85 · en primer plano 1.4 |
| localizador108 | `luz` 0..1 · `lazo: 1` · `bat: 1` (100 %; sin ella, casi vacía) · `cable: 1` (enchufado) | .7 |
| cadena108 | `l` largo, `cur` comba, `x1` (el final se va a un lado), `cand: 0` sin candado, `abierto: 1` | .62 |
| vueltas108 | la cadena dando vueltas a algo, de frente: `w` ancho, `v` vueltas, `cand`, `abierto` | suelto |
| candado108 | `abierto: 1` | suelto |
| punto108 | agujas y bufanda a medio tejer: `a` 0..1 (puntada), `l` largo, `ovillo: 0` | ver abajo |
| ovillo108 | – | suelto |
| bufanda108 | abierta: `w`, `comba`, `onda`, `fase` · `cuelga: 1` = doblada en una mano | .7 |
| fajo108 / billete108 | `abre` 0..1 (abanico) / `v` giro | .7 |
| llave108 | `m` balanceo; lleva de llavero el mismo redondel «10 €» | .8 · en primer plano 1.4 |
| redondel108 | el redondel «10 €» solo, `radio`. También `REDONDEL108(r)` | suelto |
| panuelo108 | `m` −1..1 (frota) | 1.15 |
| radio108, banderin108, maletin108, periodico108 | `suena: 1` / `m` / – / – | .8 |
- Móvil, localizador y radio van subidos para que el puño no tape la pantalla. Sueltos en el mundo: `c: 1` (centrados).
- Suelto en el mundo: `{ob2: {k: 'localizador108', c: 1, cable: 1}, foot: [x, y, z], H: .7, pivot: [0, 118], somP: 0}` (1700 unidades = H metros).
- **Hacer punto:** `oL: {k: 'punto108', s: 1.15, x: 150, y: -40, l: 260}` con L (−.15, 1.0), R (.15, 1.0) y `oR: {k: 'nada'}`. Va en `oL`, nunca en `oR`: así quedan los dos guantes por encima de las agujas.
- **Bufanda en alto con las dos manos:** `oL: {k: 'bufanda108', s, x: w/2, y: 0}` y la otra mano a `w·s·H/1700` metros.
- Números dibujados a mano: `NUM108(texto, x, y, escala, color, grosor)` (0-9, € y %). Vale para el contador de 3.000 y los carteles.

## CARRETILLA ROJA: quién la hace
Está hecha en 2D, de lado, con la misma tinta que los guantes. **2D si la cámara va de lado (plano 1, la ladrona paseando el cajero); 3D del decorador A si la cámara gira más de ±25° o la carretilla va subida al camión.** Al escribir esto A no había dejado escrita la suya. Si se usan las dos: rojo `#cf4338`, brillo `#f58d7c`, goma `#3a3d4a`, y nunca en el mismo plano.
- Mide 1700 unidades = H; con H 1.5 hace 1,04 m de alto de pie y la pala sale 0,28 m.
- Dos capas para meter el cajero 3D en medio: `{ob2: {k: 'carretilla108', gir, capa: 'atras'}}` detrás y `{…, capa: 'alante', rue}` delante (rueda y pala). `gir` 24 = grados que se echa hacia quien empuja; el cajero 3D tiene que girar lo mismo. `rue` = giro de la rueda (avance en m ÷ .069 × 57,3).
- 0,0 = eje de la rueda, que toca el suelo 78 unidades más abajo: `pivot: [0, 78]` y el `foot` en el suelo.
- Empuñadura: `EMP108(gir)` en unidades del dibujo. Con H 1.5 y gir 24 queda 0,53 m detrás del eje y a 0,90 m del suelo. Ella, 1,0 m detrás del eje: L (.44, .90) y R (.49, .91), las dos con `{k: 'nada'}`. Comprobado sin cajero en `b_carretilla.jpg`; con el cajero 3D encima, NO probado.

## Cambios en pjn.js
Fuera el reparto, la ropa y los bigotes del 107. Ganchos nuevos, que cada personaje usa desde `chars108_2d.js`: `bajo`, `gaf: 3`, `ojx`, `cejD`, `cy`, `ck`, `piel`, `tras`, `sobre`, `encima`, `carga`, `mano`, y `ch.sinP` (sin piernas). El resto del motor no cambia. `hoja_n.js` (hoja del 107) está sustituida por `hoja_b.js`.

## Repintar
```
bash three/sync.sh TALLER; cd TALLER
for m in reparto caras objetos espaldas carretilla; do node hoja_b.js $m b_$m.jpg; done
node hoja_b.js ampliada x.jpg la,k_sorpresa,k_rabia,k_miedo      # caras muy ampliadas de uno
```
