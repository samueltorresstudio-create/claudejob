# 107 · CLAVES DEL ESCENARIO (lo escribe el decorador; el animador lo lee)
Ejes del mundo: el pasillo corre en x. Mirando la reja de frente, la derecha es +x. z=0 = plano de la reja y de las puertas; z>0 pasillo; z<0 celdas y salas. Suelo y=0, techo y=3,3.
Estado: **todo lo de aquí está hecho, pintado y mirado en fotos fijas** (`bocetos/f2_*.jpg`). No se ha probado en movimiento: caída, huevo, llaves y cambios de luz se han mirado en unos pocos instantes sueltos. Geometría de la izquierda: `three/salas107.js`.

## 1. Plano
| sitio | x | z | hueco para la cámara |
|---|---|---|---|
| Pasillo | −14 … 15 | 0 … 2,6 | ir por z 1,2–1,9, y 1,3–1,9 |
| Puerta de la CALLE (hierro) | −14 | 0,55 … 2,05 (centro 1,3) | alto 2,45. Detrás, la calle |
| Puerta del DESPACHO | −9,2 … −7,8 (centro **−8,5**) | 0 | alto 2,40 |
| Puerta del JUICIO | −4,5 … −3,1 (centro **−3,8**) | 0 | alto 2,40 |
| Paso juicio ↔ despacho (arco sin hoja) | −6,6 | −2,2 … −0,8 (centro **−1,5**) | alto 2,40 |
| Sala de juicio | −6,5 … −1,7 | −4,8 … −0,15 | |
| Despacho | −11,5 … −6,7 | −4,8 … −0,15 | |
| Celda del preso | −1,5 … 1,5 | −2,5 … 0 | reja en z=0 |
| Celdas 13, 15, 17 | centros 3,2 · 6,4 · 9,6 | −2,5 … 0 | reja en z=0 |

Las hojas de las puertas del juicio y del despacho **se abren solas** cuando la cámara se acerca a menos de 3 m (hacia dentro, pegadas a la pared). Se mandan a mano con `puertaJ` y `puertaD` (0 cerrada … 1 abierta).

## 2. Camino de cámara sin rozar nada (frases 4 → 5 → 6)
`p` / `l` / fov, con curvas entre ellos:
1. pasillo, saliendo de los guardias: p(−1.6, 1.5, 1.7) l(−3.6, 1.4, 0) 56
2. umbral del juicio: p(−3.8, 1.5, .35) l(−3.8, 1.42, −3) 56
3. **plano del juicio con personajes: p(−3.8, 1.5, .75) l(−3.75, 1.40, −3) 56.** Más adentro (z −.15) el preso sale cortado por la izquierda; ese punto vale solo de paso
4. giro hacia el arco: p(−5.2, 1.5, −1.25) l(−7.4, 1.4, −2.0) 58
5. arco: p(−6.6, 1.5, −1.5) l(−8.6, 1.35, −3.0) 58
6. **plano del despacho con personajes: p(−8.5, 1.5, .55) l(−8.5, 1.32, −3.4) 56.** En z −.55 se cortan el alcaide y la gallina; vale solo de paso
7. sale de espaldas por la puerta: p(−8.5, 1.5, 1.0) l(−8.4, 1.4, −1.5) 56
8. pasillo, giro a la derecha: p(−6.5, 1.5, 1.75) l(−2, 1.45, .9) 54 → y hasta la celda.

## 3. Dónde pisa cada uno
- **Juicio**: preso con la gallina en el banquillo (−4.25, 0, −2.35). Juez (`ju`) tras el estrado (−3.20, .35, −4.05). Tapa del estrado y=1,42; taco del mazo en (−2.80, 1.45, −3.62).
- **Despacho**: alcaide sentado a la mesa (−9.05, 0, −3.55); tapa de la mesa y=.82, borde delantero z=−2.75. Hornillo con sartén (−7.75, .95, −3.35). Gallina en el cojín, encima de la sartén (−7.75, 1.62, −3.45).
- Quien esté **detrás de un mueble** (preso en el banquillo, juez, alcaide a la mesa) lleva `noContacto:1`: si no, la sombra de sus pies se pinta encima de la madera. Gallina en brazos o tras el banquillo: `sinpatas:1`.
- **Celdas 13, 15 y 17** (c = 3.2, 6.4, 9.6): preso en (c+.19, 0, −.42), con la cara entre barrotes; mano con el bote en (c+.53, 1.12, .32). El de la 17 va subido a su cajón: y=**.20**. Cámara de cada una: p(c+.22, 1.45, 2.3) l(c+.27, 1.3, 0) 56. No pasar de z 2.45 o se cruza la reja de enfrente.
- **Calle**: el preso se estampa en (−13.55, 0, 1.3). El viejo sale de la sombra en (−12.6, 0, 2.1). Cerradura en (−13.90, 1.15, .72).
- **Reja**: barrotes 0–4 en x −1.08 −.74 −.40 −.06 .28; puerta 5 y 6 en .84 y 1.13. El hueco es el de los barrotes 1, 2 y 3: x −1.05 … .25, se pasa por x −.40.

## 4. Luz: basta con mover `hora`
`hora` 10 = día · 22 = noche · 28.5 = noche cerrada · 29.8 = amanecer · 34 = día. Se puede animar seguida (10 → 34) y todo va detrás: lámparas, ventanas, mancha de sol. Atajos continuos: `noche: 0..1` (día → noche) y `alba: 0..1` (noche → día; .25 ≈ amanecer rosa). Lo que se ponga a mano (`lamp`, `rayo`, `luces`…) manda sobre lo automático.
`farol: { p:[x,y,z], i:0..1 }` = luz cálida del farol; ponla donde esté la mano del viejo. Ya parpadea sola.

## 5. Claves nuevas
| clave | qué hace |
|---|---|
| `calle` 0..1 | abre la puerta de hierro hacia fuera; entra la luz sola con lo que se abra |
| `sombraV: {op:0..1, z, k, m}` | sombra del viejo con el manojo en la puerta de hierro. z = sitio (1.3), k = tamaño (1), m = grados que se balancean las llaves |
| `desp: {huevo:0..1, fuego:0..1, sarten:1, serv:1}` | huevo: 0 nada · 0–.3 cae · .3–.45 se abre · .45–1 se fríe. sarten 0 = la ha cogido él. serv 1 = servilleta doblada en la mesa |
| `grieta` 0..1 | grieta del momento especial: 0–.4 sube por el barrote 2 · .4–.6 salta por el travesaño · .6–1 baja por el 1 y el 3. Se ve por los dos lados |
| `rotura` segundos | segundos desde el crac: los barrotes 1, 2 y 3 se parten y caen con su peso. Para ir despacio, avanzarlos despacio; para **rebobinar, hacerlos bajar a 0**. 0 o sin poner = enteros. ≥1.6 = todo en el suelo |
| `derrumbe` segundos | la reja entera (marco también) se deshace. `derrX` = x donde la agarra el alcaide (.28): empieza ahí y corre hacia los lados. ≥2.2 = montón en el suelo |
| `lupa: {n:0..1, lim:0..1}` | frase 11–12: ventana cortada en el barrote 2, y 1.05–1.65. n = noches: el hierro adelgaza y la pintura engorda. lim = limaduras. Cámara: p(−.40, 1.38, .55) l(−.40, 1.36, 0) 40 |
Los de antes (`reja`, `barr`, `pila`, `charcos`, `rayo`, `lamp`, `corte`) siguen igual. `corte` automático: solo si la cámara está a la izquierda de la celda **y mira hacia ella** (l.x > −1.5); en el juicio no salta.


`rotura`: los trozos caen 9 hacia el pasillo (hasta z≈1,5) y 3 dentro de la celda. Para que se vean en el suelo hay que bajar la mirada: p(−.25, 1.55, 2.42) l(−.36, 1.0, 0) 64. Con `rotura` o `derrumbe` usar `reja:{fe:0}` (sin hierro dentro).

## 6. Personajes y objetos nuevos
Medidas para `motor107.py` (alto, h, pierna) · LX · TORSO. **Hay que añadirlas a MD0, LX y TORSO**:
| quién | MD0 | LX | TORSO |
|---|---|---|---|
| `ju` juez | (1.52, 820, 620) | 96 | [820, 215, 820, 620, 700] |
| `p1` calvo con barba (13) | (1.58, 850, 560) | 130 | [850, 310, 850, 560, 640] |
| `p2` melena y cinta (15) | (1.48, 840, 820) | 60 | [840, 133, 840, 820, 900] |
| `p3` viejecito con gorro (17) | (1.50, 740, 540) | 80 | [740, 170, 740, 540, 620] |

(TORSO de los cuatro: el segundo número es calculado, sin comprobar con el motor.)

**Brazo por delante de los barrotes** (vale para cualquiera): dos copias del mismo personaje. La primera con `sinB:'R'` y `zBias:0`. La segunda con otro `id`, `soloB:'R'`, `zBias:1.2`, `noContacto:1`, `sinSil:1`, `somP:0`. `'L'` para el otro brazo.

Objetos de mano (`oL`/`oR`): `barrote107` {boca: 1 arriba · −1 abajo · 2 las dos, l} · `sarten107` {huevo: 0 vacía · 1 frito} · `mazo107` · `bote107` {vacio:1}. En el suelo, la pista de las frases 8-9: `bote107` {suelo:1, tapa:1, tiesa:1} = cerrado, con la brocha seca y dura encima.

- `limpio:1` en el preso: sin la mancha de pintura en la mejilla (OBLIGATORIO en el juicio: todavía no ha pintado nada).
- La grieta ya no es un zigzag regular (parecía una costura): pasos desiguales. Mismas claves.

- `lupa.tapa` 0..1 (nuevo): la pintura baja desde y=1.67 hasta y=1.02 y cierra el corte. Borde de la pintura en y = 1.67 − 0.65·tapa: ahí va la brocha.
