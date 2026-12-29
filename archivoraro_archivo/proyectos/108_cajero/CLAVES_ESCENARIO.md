# 108 · CLAVES DEL ESCENARIO (decorador A, 29-12-2026)
Archivos: `three/escenario108.js` (calle fija, luces y `G.estado`), `three/salas108.js` (lo que se mueve), `three/scene108.js` (cielo, horas, sol, objetos sueltos). La cárcel del 107 está quitada.
Fotos: `bocetos/a_*.jpg`, todas juntas en `bocetos/a_hoja.jpg`. Estado y cámara exactos de cada una: `bocetos/a_estados.json`.

## Medidas (1 unidad = 1 m)
| Cosa | Sitio |
|---|---|
| Fachada del estadio | z 0, mira a +z; entrada x −9…−3 |
| Acera del estadio | z 0…4, suelo y 0 |
| Calzada | z 4…10, suelo **y −0,14** (camión y quien pise la calzada) |
| Acera de enfrente / casas | z 10…13, y 0 / fachadas en z 13 |
| Cajero | x 0, base en [0, 0, .42], alto 1,83 |
| Farola | x 2,2 · z 3,3 |
| Puestos «SOLO EFECTIVO» | x 5…13, z 1…3 |
| Cajero rojo | x 0, z 13, mira a −z |
| Bocacalle | x 17…22,6 (por ahí dobla la cola) |
| Garaje | x 23…31; puerta x 24,6…29,4; dentro z 13,2…19,6 |

## Luz y generales
- `hora`: 6.8 mañana · 10 día · **17.5 tarde dorada (la de casi todo)** · 19.2 ocaso · 21.8 o más, noche con focos.
- `solE` 0..1: 0 = el sol da en la fachada del estadio; 1 = da en la acera de enfrente. Sin ponerlo se elige según a dónde mira la cámara. **En viajes de cámara, ponerlo siempre a mano**: si no, las sombras cambian solas a mitad del viaje.
- `focos`, `lamparas` 0..1 (sin poner, según la hora) · `luzD` fuerza del sol · `somR` 22 = zona con sombras (56 en vistas aéreas) · `vin` viñeta · `hide`.
- `final` 0..1: lona «GRAN FINAL» en la fachada.
- `enf` 0|1: quita o pone las casas de enfrente. Automático: se quitan si la cámara está en z > 12,7. Entonces no hay suelo más allá de z 13: no bajar la mirada (se ve una franja vacía).
- `obj3: [{k: 'bufanda'|'adoquin'|'hoja'|'billete'|…, p, r}]`: sueltos por el aire. `bufanda` ondea sola.

## Cajero
- `cajero: 0` = no está (quedan la silueta en la pared, la marca amarilla y el cable).
- `cajero: {p, ry, rx, rz, puerta 0..1, fajos 0, sq, cincha 0, ver, en}`. `en`: `'camion'`, `'carretilla'` o `'garaje'` (lo monta solo en su sitio).
- `ladrillos` 0..1: vuelan y se apilan; el remate de piedra cae a partir de .97.
- `palotes` 0..19, con decimales (16.5 = el 17 a medio pintar).

## Farola y cadena
- `farola: {p, rx, ry, rz, cuajo 0..1, luz, hoyo 0|1, trozo, ver, en: 'camion'}`. `cuajo` la sube (.80 m a tope) con su trozo de acera y deja el hoyo. `luz: 2` = bombilla nueva.
- `cadena: {caj: 1, far: 1, candado: 0, tramos: [[a, b, comba], …]}`. Puntas: `'cajero'`, `'cajeroD'`, `'farola'`, `'farolaA'`, `'camion'` o `[x, y, z]`. Comba .3 floja, .01 tirante.
- El tirón: `farola: {rz: -.42, cuajo: .8}`, `camion: {p: [6, -.14, 6.7], cola: 12}`, tramos cajeroD→farola .3 y farola→camion .01.

## Camión
`camion: {p, ry, cola, morro, bota, rx, rz, giro, rueda, ruedaA, porton 0..1, tapa 0..1, faros, ver}`. Sin la clave, no hay camión.
- `ry: 0` = mira a +x; `p` con y −.14. `cola` / `morro` = grados que se levanta de atrás / de delante.
- `tapa`: barro sobre el «10 €» de la puerta (0 = entero, para el final; .5 al principio).
- `rueda` = giro de todas, `ruedaA` = extra de las de atrás (patinan), `giro` = dirección.

## Carretilla (3D)
`carretilla: {p, ry, incl, rueda, ver}`, `incl` en grados. Con `cajero: {en: 'carretilla', ry: -1.57}` se ve la pantalla de lado.
Hay otra en 2D del decorador B (`carretilla108`). De lado, la suya; si la cámara gira o va en el camión, esta. Nunca las dos en el mismo plano.

## Los ocho baños
- `lluvia`: reloj en baños. El baño i (0…7) toca suelo en i+1; su sombra sale desde i−1,6; polvo y adoquines hasta i+2,1. De 0 a 9,2 = toda la caída.
- `banos: 8` = los ocho puestos. O uno a uno: `banos: [{x, y, z, rx, ry, rz, s, p, sombra, polvo, ver}, …]` (`p` = puerta 0..1, `s` = aplastarse).
- `puertaB` 0..1: puerta del último. `ultimo` (7), `banosO` (orden de caída), `banosX` (mueve toda la fila; **por defecto −3,675**, decidido por el director: el octavo cae sobre el cajero).
- Sitios con esa fila: x = −7,35 + i·1,05, z 1,6 (el primero en −7,35, el octavo en 0). **Vigilante sentado en el octavo:** `foot` [−.03, .10, 1.72], `legIK` = `sent('vi', .50, 10)`, `noContacto: 1`; asiento a y .62. Así se le ven las piernas por delante del asiento (con z 1,42 quedaban tapadas).
- Con baños se esconde sola la lona vertical de x 2,85, porque el baño que cae la atravesaba.

## Cajero rojo y garaje
- `cuenta`: número del marcador (0…3000, de diez en diez). `rojoL`: brillo del letrero.
- `puertaG` 0..1, `garLuz`. Cajero dentro: `cajero: {en: 'garaje'}` (28,25 · 17,5). Silla (26,65 · 17,05), alfombra (26,45 · 16,95), cesta (26,03 · 17,0), enchufe del localizador (27,43 · y .62 · 19,5); localizador suelto en [27.655, 1.10, 19.2], H 3.2: las clavijas caen en el enchufe.

## Cámaras recomendadas (vertical, sin personajes)
| Plano del guion | Foto | p | l | fov |
|---|---|---|---|---|
| 1-3, calle, entrada y cajero | a_1 | 4.3, 1.4, 10.2 | −3.15, 2.7, 0 | 62 |
| 2, hueco y palotes | a_11 | 0.9, 1.5, 5.2 | 0.6, 1.35, .3 | 56 |
| 2, cargado en el camión | a_10 | −3.6, 1.6, 12.6 | −5.1, 1.75, 7 | 62 |
| 4, tirón, cadena cerca | a_2 | 0.3, 1.0, 11.4 | 3.95, 2.25, 5.2 | 60 |
| 4, tirón de lado, camión y farola | a_2b | 5.3, 1.0, 16.4 | 5.75, 3.0, 5 | 60 |
| 4, noche, farola nueva | a_8 | 5.0, 1.4, 10.4 | −2.75, 2.9, 0 | 61 |
| 5, garaje | a_3 | 25.3, 1.6, 11 | 27.3, 1.15, 18 | 54 |
| 6, emparedado | a_4 | 1.25, 1.5, 5.75 | .72, 1.55, 0 | 61 |
| 7, aviso | a_5a | −3.9, 1.6, 6.9 | −6.0, 1.42, 1.9 | 56 |
| 7, pico | a_5b | 2.2, 1.0, 8.2 | −2.9, 2.6, 1.5 | 66 |
| 8, los ocho y la puerta | a_5c | 1.9, 1.0, 12.4 | −3.3, 2.6, 1.4 | 61 |
| 9, gente llegando, desde arriba | a_12 | .5, 9.5, 15.5 | −4.2, 1.3, 1.2 | 52 |
| 9, toda la calle | a_7 | −24, 28, 13 | 7, 0, 5 | 50 |
| 10, cajero rojo | a_6 | −3.2, 1.65, 5.8 | 2, 1.9, 14 | 56 |
| 10, rojo y principio de la cola | a_13 | −4.2, 3.3, 6 | 3.2, 1.6, 12.8 | 64 |
| 10, la cola dobla la esquina | a_9 | 4.2, 2.6, 8.6 | 17, 1.6, 14 | 56 |
| 9, 53 hinchas girados | c_09 | −3.2, 7.4, 14.6 | −3.55, .75, 4.9 | 44 |
| 10, el susto de los 10 € | c_10a | −3.2, 3.1, 9.2 | .84, 1.62, 11.95 | 58 |
| 10, la cola entera | c_10b | −6.4, 5.0, 5.8 | 3.85, 1.85, 11.9 | 59 |

**Multitud** (`grupos` y `cola` en `boc108.py`): un `grupo` no puede tener más de 0,9 m de fondo hacia la cámara, o su lienzo corta las botas del que va delante; los más cercanos van solos (`suelto=`, en metros). La cola sale de x .8, z 11,75, separación .62, y dobla en x 20,4.

**Con personajes: `three/boc108.py`** tiene, plano a plano, la cámara, los sitios, las posturas y los objetos de `bocetos/c_*.jpg`. Es el punto de partida del animador.

## Ojo
- Las casas (o el estadio) del lado del sol no hacen sombra: es un truco para que la calle no quede a oscuras.
- Al mirar desde la acera de enfrente hacia el estadio (cámara en z > 13), el cajero rojo queda de espaldas en medio: `hide: ['cajeroRojo']` si x está cerca de 0.
- Ella al volante: de pie en [7.15, 0, 7.0] con el camión en [6, −.14, 6.7], `sinP: 1`, `zBias: 0`; se le ve la cabeza por la ventanilla.
- Las letras pintadas (`letra`, `brocha`) no tienen las cifras 3 ni 5-9. Para números, `NUM108` del decorador B o el marcador.

## Repintar
```
bash three/sync.sh TALLER; cp bocetos/a_estados.json TALLER/; cd TALLER
PJN=1 TRAZO=1 node stills.js a_estados.json fotos                  # las 16, algo más de un minuto
PJN=1 TRAZO=1 node stills.js a_estados.json fotos a_4_emparedado   # solo una (≈20 s)
```

Con personajes (`c_*`):
```
cd TALLER; python3 boc108.py c.json; PJN=1 TRAZO=1 node stills.js c.json fotos          # todas (≈75 s)
python3 boc108.py c.json c_04,c_08; PJN=1 TRAZO=1 node stills.js c.json fotos           # solo esas
```
