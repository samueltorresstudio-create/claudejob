# 109 · CLAVES DEL ESCENARIO (mundo y camión)
Metros. El camión va siempre hacia +x; la cámara está en +z y mira a −z. Todo lo de aquí sale de `three/camino109.py` (Python) y es idéntico en el 3D: `python3 three/prueba_camino109.py` lo comprueba y rehace `camino109.json`.

## Colocar el camión (hazlo siempre así)
```python
import camino109 as c
k = c.camion(x, polvo=1)               # en el camino, YA posado: altura, cabeceo, balanceo y giro de ruedas. En la autovía: c.camion(x, 2)
k = c.camion(x, dy=.10, cab=.05)       # dy metros en el aire, cab/bal radianes DE MÁS (cab + = morro arriba)
c.conductor(k); c.punto(k, [lx, ly, lz])   # pies del conductor · cualquier punto del camión → mundo
```
En un estado suelto vale `camion:{p:[x]}` o `{p:[x,z]}`: se posa solo. Las ruedas pisan el suelo ellas solas (suben o bajan hasta 25 cm).

| clave de `camion` | valores |
|---|---|
| `p`, `ry`, `cab`, `bal`, `rueda` | los da `c.camion`. `rueda` = x / 0,50 |
| `susp` | la caja sube o baja sin mover las ruedas, −.08…+.10 |
| `giro` | ruedas de delante, −.5…+.5 (+ = hacia −z) |
| `corte` | 0 madera · 1 el costado +z es cristal. Entre medias funde: que dure 0,4–0,6 s |
| `maleta` | 0 fondo … 1 arriba. Es la misma `u` de `carga`. **0 = no asoma nada.** Vista desde arriba empieza a verse hacia 0,45: antes del descubrimiento, siempre 0 |
| `salta` | 0…1 = UN bote de las patatas de arriba (0 y 1 = quietas). Una vuelta entera de 0 a 1 por bache, 0,5–0,7 s |
| `polvo` | 0…2, sale de las ruedas de atrás con `t` |
| `collar` | 0 quita el collar (si no, sale solo con u > 0,80) · `sinMaleta` 1: caja solo con patatas |
| `pegadas` | 0 = ruedas colgando (para volar alto) |

### Puntos del camión (local: x hacia el morro, y altura, z + = ventanilla)
- **Pies del conductor** `c.COND` = [1.66, .36, .42]. Va con `sinP:1, somP:0, zBias:0` (si no, se ven zapatos y sombra bajo el camión). Por el hueco se ve la CABEZA entera y poco más. Si gira el camión, `rot` del personaje = grados de `cab`. Probado con `la`.
- Hueco de la ventanilla: x 1.17…2.50, y 1.70…2.50, z .985. Para sacar medio cuerpo: pies en [1.75, .62, 1.02], `zBias:.25`, y una mano en el borde [1.45, 1.70, 1.05].
- Volante [2.33, 1.70, .42] · tirador de la puerta [1.36, 1.55, 1.02] · escalón (sentarse) [1.44, .525, 1.0] · claxon = centro del volante.
- Caja: x −3.30…0.90, suelo y 1.12, **borde y 2.55**, costado z 1.10. Montón: cima ≈ y 2.95. Centro de la maleta arriba: [−1.1, 2.65, .80].

## La carga en corte: `carga:{u}` (o `camion.maleta`)
Simulación grabada (`carga109.js`, se rehace con `simula_carga109.py`): 430 patatas, 12 sacudidas, la maleta sube unos 10 cm en cada una.
- **Sacudida k (0…11): de u = k/12 a (k+1)/12.** Dentro: 0–25 % salta, 25–70 % cae y ruedan debajo, 70–100 % se asienta. En u = k/12 exacto todo está quieto.
- `c.carga_u(x)` da la u para que cada sacudida caiga en un BACHE GORDO al pasar la rueda delantera (x de los baches: `c.GORDOS` = 28,6 · 38 · 48,2 · 57,4 · 67,6 · 77 · 87,2 · 96,6 · 106,6 · 116,2 · 126,2 · 135,8). Úsala con x de 26 a 143.
- A velocidad real una sacudida dura ≈ 1 s. A 9,6 s el viaje entero va a 12 m/s y se cree; por debajo de 7 s parece acelerado.
- Mitad del viaje (u .5): la maleta va por media carga. En los botes asoma ya desde u ≈ .5; sale del todo del montón hacia .72 y queda encima en u = 1.
- Cámara: `p` = punto(k, [−1, 1.9, 0]) + (.3, .15, 8.6), `fov` 48. La caja llena el ancho.

## Lo demás
| clave | qué hace |
|---|---|
| `barrera` | 0 cerrada … 1 abierta (78°). Poste en [6, 0, 5.0], eje a y 1.05, el brazo cruza hacia −z. Para «subirla con la mano»: contrapeso en [6, 1.05, 5.9] |
| `conos` | 0 falta el último, 1 fila cerrada. Van EN DIAGONAL, de [11, −3.4] a [16.1, 3.3]: rectos en x = 11 chocarían con el camión al girar. El último entra desde [16.8, 4.85] |
| `patrulla` | `{p:[x,y,z], ry, luces 0..1, rueda, ver}`. Sin nada: aparcado en [−3.4, 0, −7.1]. Final cruzado: `{p:[156.6,-.03,15.4], ry:1.5708, luces:1}` |
| `puesto` | 0…1 se abren sombrilla, silla y nevera. Sombrilla en [151.7, 13.4]; asiento de la silla ≈ y .42. El camión para en **x = 146** |
| `sabana` | 0…1 sale volando la sábana del medio · `viento` 0…1,5 |
| `ovejas` | 0 pastan · 1 levantan la cabeza |
| `camion2` | `{p:[x,z]}` el sospechoso del final, con toldo verde. No enseñarlo de cerca |

Sitios: carpa [2, −7.5] · banderín del canal [−1, −5.75] · señal «CAMINO VIEJO» [12.5, 7.1] · muro del pastor x 55,4–69,5, z 19,8, alto .62 (pastor detrás o delante, x 60–63) · casa del ABUELO x 87–93, puerta azul en [89.9, 11.2], **silla de enea en [89.8, 11.85]**, asiento y .46 · tendedero x 94,6–100,2, z 12,35 · explanada del final x 140–168.
Suelo en cualquier punto: `c.suelo(x, z)`. Un personaje con `foot:[x,z]` ya cae en el suelo.

## Trampas
1. De la frase 9 a la 14 la cámara no pasa de y 2,6 cerca del camión: por encima se ve la carga.
2. En el corte, muro del pastor (x 55–70) y amapolas quedan ENTRE la cámara y el camión, igual que cualquiera que se ponga ahí: tapan un momento la parte baja. Con la cámara a y ≥ 2 no tocan la caja.
3. Postes del tendido en x ≈ 30, 56, 82, 107, 133, 158, z 7,9: siempre detrás del camino. En el control van por el lado −z.
4. Sol fijo (alto, desde la izquierda y delante). No hace falta `hora` ni `solE`; `luzD` lo cambia.
5. La cámara no puede acercarse a menos de 0,2 m de nada (`near` del estado lo baja).
6. Si se cambia `carga109.js`, hay que repintar a mano los planos del corte: `render109.js` no lo mira.
7. Los planos vacíos se evitan poniendo gente en el tercio de abajo o bajando la cámara; en los altos, el campo de patatas (x −47…−5 y x 2…21, z 12–29) llena el primer término.
Ejemplos listos de cámara: `bocetos/a_estados.json`.
