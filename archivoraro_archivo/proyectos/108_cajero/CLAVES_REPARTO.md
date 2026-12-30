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

## LA MULTITUD (`three/multitud108.js`, 29-12-2026)
48 hinchas, `h01`…`h48`, cada uno con su cuerpo, pelo o gorro, prenda, cara y lo que lleva en la mano. De frente y de espaldas (`nuca: 1`). Hojas: `b_multitud.jpg` y `b_multitud_espaldas.jpg` (h01–h24), `b_multitud2.jpg` y `b_multitud2_espaldas.jpg` (h25–h48), `b_cola.jpg`; en la calle de verdad: `b_cola_calle.jpg` (44) y `b_entrada_calle.jpg` (50).

**Uno suelto:** `{who: 'h07', id: 'x1', foot: [x, 0, z], modo: 'cola', t}`. Sin poner `pose` ni cara: ya trae las suyas (si se ponen `pose`, `face`, `look`, `oR`, `legIK`…, mandan esas).
- `modo`: `'cola'` (cambia el peso, mira a los lados) · `'anda'` · `'anima'` (salta con los brazos arriba) · sin `modo`, quieto. `t` = segundos. Cada `id` va a su ritmo: que el `id` no cambie de un fotograma a otro.
- `af`, `ab`, `pa` y `tr` también aceptan `modo`; sin él siguen como siempre.

**Muchos a la vez: `grupo`.** Varios en una sola pasada, cada uno en su sitio según la cámara, con su sombra de contacto:
```
{who: 'grupo', id: 'g0', foot: [x, 0, z], modo: 'cola', t, gente: [{who: 'h08', p: [dx, 0, dz]}, {who: 'h01', p: [dx, 0, dz], nuca: 1, face: 'k_rabia'}, …]}
```
- `p` = metros desde el `foot` del grupo. Poner el `foot` en el centro de los suyos. `modo`, `t` y `nuca` del grupo valen para todos salvo que uno lleve el suyo.
- De 3 a 5 por grupo, y que no ocupe más de 3,5 m de ancho (la sombra que echan en el suelo se recorta ahí) ni más de 1 m de fondo (se ordenan y se tapan con el 3D como si fueran uno). En la cola, de 4 en 4 seguidos; en la entrada, por filas.
- `eje: [ax, az]` = hacia dónde queda la derecha de la cámara; solo hace falta en una foto suelta, para la sombra del suelo. En vídeo lo saca del fotograma anterior.
- Quien tenga que hacer algo concreto o salir en primer plano, suelto; el resto, en grupos.
- Tiempo medido por foto (con el escenario y sin la carga): 12 sueltos 10,4 s · 44 en grupos de 4, 10,4 s · 50 en 15 grupos de 3-4, 11,8 s. Por eso no hay versión sencilla aparte.

**Orden de la cola:** `COLA108(i)` (en el navegador) = quién va en el puesto i; no se repite nadie en 52 puestos (del 53 en adelante vuelve a empezar). La misma lista para `escenas108.py`:
```python
COLA = 'h17 h29 h08 h01 h46 h37 af h31 h14 h30 h23 h35 h20 h26 h11 h47 h40 h22 h02 h27 h12 h33 h16 h44 ab h07 h34 h21 h28 h13 h41 h10 h25 h24 h39 h15 tr h36 h03 h38 h06 h43 h18 h45 h04 h32 h05 pa h42 h19 h48 h09'.split()
```
Separación buena: 0,62 m a lo largo y ±0,28 m a los lados.

| who | quién | H | calva (m) | en la mano |
|---|---|---|---|---|
| h01 | ancho, gorro de lana con pompón y barba negra | 1.5 | 1,88 | mano de goma |
| h02 | alta, coleta rubia, sudadera azul y mochila | 1.43 | 1,99 | móvil |
| h03 | mayor, cortinilla, gafas, jersey de rombos y bufanda | 1.49 | 1,87 | – |
| h04 | embarazada, melena castaña, pelota en la barriga | 1.45 | 1,94 | entrada |
| h05 | flaco, cresta verde, cazadora negra, cara pintada | 1.45 | 1,99 | bocina |
| h06 | mayor, pañuelo verde y abrigo crudo | 1.49 | 1,85 | bandera |
| h07 | forzudo rapado con bigote y bombo | 1.46 | 1,95 | maza |
| h08 | flaca, trenzas pelirrojas y peto vaquero | 1.45 | 1,97 | banderín |
| h09 | alto, rastas, perilla, camiseta blanca del 5 | 1.44 | 2,03 | bufanda |
| h10 | mayor, media melena blanca, gafas, abrigo rosa y bolso | 1.49 | 1,85 | – |
| h11 | ancho, chistera a rayas, barba pelirroja, cuadros | 1.5 | 1,88 | bocadillo |
| h12 | alta, rizos rubios, vestido de lunares | 1.43 | 1,99 | – |
| h13 | alto, chubasquero amarillo con capucha | 1.44 | 2,03 | móvil |
| h14 | mayor, sombrero de pescador, bigote blanco, prismáticos | 1.49 | 1,87 | – |
| h15 | ancha, dos moños, camiseta verde del 3 | 1.49 | 1,87 | bufanda |
| h16 | flaco, pelo de punta, perilla, chándal y mochila | 1.45 | 1,99 | entrada |
| h17 | alta, media melena azul, cazadora granate | 1.43 | 1,99 | – |
| h18 | forzudo, gorra al revés, barba castaña, sudadera | 1.46 | 1,95 | bandera |
| h19 | mayor, gorro de lana blanco, pelo blanco, chaleco | 1.49 | 1,85 | bocadillo |
| h20 | alto, raya al lado, gafas, camisa azul | 1.44 | 2,03 | periódico |
| h21 | flaca, melena negra con diadema, camiseta antigua | 1.45 | 1,97 | bocina |
| h22 | ancho, cortinilla, barba gris, peto de trabajo | 1.5 | 1,88 | – |
| h23 | ancha, coleta negra, chubasquero verde y bolso | 1.49 | 1,87 | móvil |
| h24 | flaco, gorra verde al revés, pecas, jersey | 1.45 | 1,99 | mano de goma |
| h25 | larguirucho, turbante mostaza, barba negra, gabardina | 1.42 | 2,06 | vaso |
| h26 | ancha, peluca verde de carnaval, camiseta marinera | 1.49 | 1,87 | globo blanco |
| h27 | mayor, casco blanco con el ojo, bigote gris, mono azul | 1.49 | 1,87 | tarjeta azul |
| h28 | alta, melena cobriza con flequillo, vestido mostaza, cámara | 1.43 | 1,99 | – |
| h29 | forzudo calvo, perilla, camisa hawaiana | 1.46 | 1,95 | palomitas |
| h30 | flaca, media melena negra con antenas de estrellas, plumas rojo | 1.45 | 1,97 | vaso rojo |
| h31 | redondo, corona, barba rubia, camiseta blanca del 11 | 1.49 | 1,88 | cartel del corazón |
| h32 | mayor, gorro granate de orejeras, gafas cuadradas, falda | 1.49 | 1,85 | maletín |
| h33 | alto, tupé negro, bigote fino, polo crudo | 1.44 | 2,03 | móvil |
| h34 | alta, trenza de lado, bebé en la mochila | 1.43 | 1,99 | – |
| h35 | flaco, gorro de bufón, camiseta morada con rayo | 1.45 | 1,99 | bocina |
| h36 | ancho, sombrero vaquero, bigote caído, tirantes | 1.5 | 1,88 | banderín |
| h37 | mayor, pelo blanco, gafas cuadradas, polo verde, riñonera | 1.49 | 1,87 | tarjeta roja |
| h38 | flaca, visera blanca y coleta castaña, camiseta verde del 6 | 1.45 | 1,97 | palomitas |
| h39 | ancha, pelo corto granate, rayas rojas, bolso azul | 1.49 | 1,87 | – |
| h40 | larguirucho, cascos de música, perilla, plumas azul | 1.42 | 2,06 | bufanda |
| h41 | mayor, pelo corto blanco, camisa de flores rosa, collar de flores | 1.49 | 1,85 | – |
| h42 | flaco, pelo de tazón rubio, gafas rojas, camiseta con sol | 1.45 | 1,99 | entrada |
| h43 | forzudo, gorro mostaza con pompón, barba pelirroja, chubasquero gris | 1.46 | 1,95 | – |
| h44 | ancha, boina roja, media melena castaña, gabardina azul verdosa | 1.49 | 1,87 | globo verde |
| h45 | alto, pelo de punta, cara pintada, bandera de capa | 1.44 | 2,03 | – |
| h46 | redondo, gorra roja al revés, barba gris, mono morado | 1.49 | 1,88 | bocadillo |
| h47 | alta, melena rubia con diadema roja, falda azul | 1.43 | 1,99 | cartel de la estrella |
| h48 | mayor calvo, barba blanca, gafas doradas, bandera de capa | 1.49 | 1,87 | – |

Todos entre 1,85 y 2,06 m de calva (el más bajo, al 90 % del más alto) y con pierna ≥ 680.

Objetos nuevos (`objetos108.js`): `bandera108` (`m` −1..1 ondea, `v: 1` blanca; lleva el ojo del canal), `bocina108`, `manaza108` (mano de goma abierta, `v: 1` blanca), `entrada108`, `maza108`, `tarjeta108` (tarjeta de banco: azul; `v: 1` roja, `dorso: 1`; s .85 en la mano, 1.4 en primer plano), `vaso108` (`v: 1` rojo), `globo108` (`m` −1..1, `v: 1` blanco), `palomitas108`, `cartel108` (corazón; `v: 1` estrella).
Añadir otro hincha: una línea en `LISTA` de `multitud108.js`. Cuerpos en `CUERPO`, cabezas en `PELO`, ropa en `PRENDA`, cara en `CARA`, complementos en `COMP`.

## CARRETILLA ROJA: quién la hace
Está hecha en 2D, de lado, con la misma tinta que los guantes. **2D si la cámara va de lado (plano 1, la ladrona paseando el cajero); 3D del decorador A si la cámara gira más de ±25° o la carretilla va subida al camión.** Al escribir esto A no había dejado escrita la suya. Si se usan las dos: rojo `#cf4338`, brillo `#f58d7c`, goma `#3a3d4a`, y nunca en el mismo plano.
- Mide 1700 unidades = H; con H 1.5 hace 1,04 m de alto de pie y la pala sale 0,28 m.
- Dos capas para meter el cajero 3D en medio: `{ob2: {k: 'carretilla108', gir, capa: 'atras'}}` detrás y `{…, capa: 'alante', rue}` delante (rueda y pala). `gir` 24 = grados que se echa hacia quien empuja; el cajero 3D tiene que girar lo mismo. `rue` = giro de la rueda (avance en m ÷ .069 × 57,3).
- 0,0 = eje de la rueda, que toca el suelo 78 unidades más abajo: `pivot: [0, 78]` y el `foot` en el suelo.
- Empuñadura: `EMP108(gir)` en unidades del dibujo. Con H 1.5 y gir 24 queda 0,53 m detrás del eje y a 0,90 m del suelo. Ella, 1,0 m detrás del eje: L (.44, .90) y R (.49, .91), las dos con `{k: 'nada'}`. Comprobado sin cajero en `b_carretilla.jpg`; con el cajero 3D encima, NO probado.

## Cambios en pjn.js
Fuera el reparto, la ropa y los bigotes del 107. Ganchos nuevos, que cada personaje usa desde `chars108_2d.js`: `bajo`, `gaf: 3`, `ojx`, `cejD`, `cy`, `ck`, `piel`, `tras`, `sobre`, `encima`, `carga`, `mano`, y `ch.sinP` (sin piernas). Al empezar `PJNdibuja`, `N[who].grupo` y `N[who].auto` (la multitud). El resto del motor no cambia. `hoja_n.js` (hoja del 107) está sustituida por `hoja_b.js`.

## Repintar
```
bash three/sync.sh TALLER; cd TALLER
for m in reparto caras objetos espaldas carretilla multitud multitudN multitud2 multitud2N cola; do node hoja_b.js $m b_$m.jpg; done      # en bocetos/, las N se llaman _espaldas
node hoja_b.js gestos g.jpg h02,h11      # esperar, andar y animar, de dos en dos
node hoja_b.js ampliada x.jpg la,k_sorpresa,k_rabia,k_miedo      # caras muy ampliadas de uno
```
