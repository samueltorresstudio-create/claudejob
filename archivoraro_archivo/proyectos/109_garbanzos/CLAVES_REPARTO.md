# 109 · CLAVES DEL REPARTO Y DE LOS OBJETOS DE MANO (decorador B, 30-12-2026)
**Solo hombres** (el usuario, 30-12-2026). La carga son PATATAS.
Archivos: `three/chars109_2d.js` (dibujo, ropa, pelo, medidas, caras propias) · `three/objetos109.js` · `three/reparto109_v3.js` · `three/hoja_b.js` (hojas) · `three/pjn.js` (motor: solo ganchos nuevos). `multitud109.js`, vacío: no hay multitud.
Hojas en `bocetos/`: `b_reparto`, `b_caras`, `b_espaldas`, `b_objetos`, `b_gestos` (posturas buenas para copiar), `b_ladron_pecho`, `b_cura_bici`, `b_sargento_dedo`, `b_ojos_mirando`, `b_parpadeo`; con el escenario de verdad, `b_escenario_*`. Estados listos para copiar: `bocetos/b_estados.json`.

## Personajes (`who`)
| who | quién | H | h | pierna | lx | calva (m) | con pelo o gorro (m) | altura de los ojos | cabeza ancho (m) |
|---|---|---|---|---|---|---|---|---|---|
| sa | SARGENTO | 1.55 | 700 | 620 | 112 | 1,76 | – (matas: ≈ 0,95 de ancho) | 1,44 | 0,70 |
| co | COMPAÑERO | 1.39 | 830 | 900 | 54 | 2,14 | 2,31 | 1,82 | 0,49 (orejas ≈ 0,68) |
| la | LADRÓN | 1.46 | 820 | 800 | 82 | 1,97 | 2,17 | 1,64 | 0,60 |
| pt | PASTOR | 1.48 | 800 | 730 | 92 | 1,92 | 2,27 (ala ≈ 1,0 de ancho) | 1,58 | 0,61 |
| ab | ABUELO | 1.53 | 790 | 760 | 66 | 1,91 | 2,06 | 1,58 | 0,57 |
| cu | CURA | 1.47 | 820 | 730 | 84 | 1,90 | 2,06 (ala ≈ 1,0) · en bici ≈ 2,17 | 1,58 | 0,64 |

El sargento es el 82 % del más alto, a propósito; los demás, del 89 % para arriba.

**Para `motor109.py` y `escenas109.py`** (todavía llevan las medidas del 108: hay que cambiarlas):
```python
MD0 = dict(sa=(1.55, 700, 620), co=(1.39, 830, 900), la=(1.46, 820, 800), pt=(1.48, 800, 730), ab=(1.53, 790, 760), cu=(1.47, 820, 730))
LX = dict(sa=112, co=54, la=82, pt=92, ab=66, cu=84)
TORSO = {"sa": [700, 253.0, 700, 620, 620], "co": [830, 132.3, 830, 900, 900], "la": [820, 227.3, 820, 800, 800], "pt": [800, 220.2, 800, 730, 730], "ab": [790, 150.3, 790, 760, 760], "cu": [820, 217.1, 820, 730, 730]}
CAB = dict(sa=(1.44, .70), co=(1.82, .49), la=(1.64, .60), pt=(1.58, .61), ab=(1.58, .57), cu=(1.58, .64))
VALE += ("k_tranquila", "k_pille", "k_guapo", "k_histerico", "k_admira", "k_pasmo", "k_espanto")   # caras que pueden parpadear
```

### Caras
| who | propias | también valen |
|---|---|---|
| sa | `k_tranquila` (en reposo) · `k_come` (un ojo cerrado, se relame) · `k_pille` («te pillé») | `k_chulo`, `k_contento` |
| co | `k_histerico` · `k_mareado` (con `verde: 0..1`) · `k_admira` | `k_preocupado`, `k_sorpresa` |
| la | `k_guapo` (chulo, diente de oro) · `k_beso` · `k_espanto` · carcajada = `k_carcajada` | `k_contento`, `k_chulo`, `k_triste` |
| pt, ab, cu | `k_pasmo` (boca abierta de susto) | `k_deadpan` (en reposo), `k_contento` |
- NO existen (salen inexpresivas): `k_malvado`, `k_dolor`, `k_guino`. No usar `k_come` con otro que no sea `sa`, ni `k_mareado` con otro que no sea `co`.
- Hablar: `talk: 0..1` sobre una cara de boca cerrada (`k_tranquila`, `k_preocupado`), o la boca a mano con `n: {b: 'habla' | 'habla2' | 'o' | 'dientes'}`. Con `k_guapo`, `k_chulo` y demás sonrisas, `talk` solo estira la sonrisa: para que el ladrón hable, `k_triste` con `talk` o `k_espanto` alternando `n.b` 'habla', 'habla2' y 'o'. El diente de oro sale en las bocas que enseñan los dientes.
- `k_histerico` y `k_espanto` con `look` hacia arriba (y > .6): la ceja toca el flequillo o las gafas. Quedarse en .5.

### Claves de cada uno
- Todos: `nuca: 1` = de espaldas.
- `sa`: `gaf` = grados que se balancean las gafas del cordón (±12). Nunca corre ni suda. El boli va siempre en la oreja derecha de la pantalla: el helado, un poco separado (R en x ≥ .42).
- `co`: `sinhat: 1` = sin gorra, con el pelo de punta (y la gorra suelta, `gorra109`) · `nuez` −1..1 (traga saliva) · `verde` 0..1 (mareo).
- `la`: `gs` = gafas de sol: 0 en la frente (por defecto) … 1 puestas (se anima de 0 a 1) · −1 sin ellas (se le han caído: objeto `gafasol109`) · `cad` = balanceo de la cadena (±40).
- `ab`: va encorvado hacia la derecha de la pantalla: la cabeza queda ≈ 0,11 m a la derecha de los pies. Señala con el bastón, no con el dedo.
- `cu`: de pie, normal. En bici: `bici: {a: grados del pedal, r: grados de las ruedas, cae: se vence (+ clava la rueda de delante, − encabritada), t: segundos (vuelo de la sotana), man: −1..1}`. Va hacia la derecha; el `foot` es el suelo bajo el centro. Rueda: `r` = metros × 261. Para que las manos vayan solas al manillar, NO poner esa mano en `pose` (si se pone, la suelta). `cuP` y `cuS` son internos.

### Manos
`MANO109(who, 'L'|'R', dx, dy, delante)`: metros desde los pies. `delante = 0`: el brazo sale de debajo de la cabeza (en reposo o abierto); `1`: por encima de todo (con objeto).

### El ladrón en la ventanilla (probado: `b_ladron_ventanilla`)
Hueco: x 1,17–2,50, y 1,70–2,50, puerta en z +0,99 (respecto al camión). De pie no cabe, se pinta más pequeño:
- `H: 1.22, foot: [cx + 1.80, cy + .67, cz + .80], sinP: 1, zBias: 0, somP: 0, noContacto: 1`. La puerta lo tapa sola. Moverlo con el cabeceo del camión.
- Manos: metros de verdad × 1,197 (1,46 / 1,22) al llamar a `MANO109`.
- Brazo fuera (golpear la puerta, saludar): al cuerpo, `sinB: 'L'`; y una copia con otro `id`, `soloB: 'L', zBias: .6, sinSil: 1`.
- Claxon: `oR: {k: 'claxon109', s: .8, l: 170}` (`l` = cadena que se ve por encima del puño; baja y sube la mano).

## Objetos (`oL` / `oR: {k, s, r, …}`; la mano, en 0,0; r en grados)
| k | claves | s | tamaño | por dónde se agarra |
|---|---|---|---|---|
| helado109 | `est` 0 tres bolas · 1 mordido · 2 dos y media · 3 cucurucho pelado · 4 último trozo · `g` 0..1 gota que baja, `gl` ±1 lado | .8 | 0,44 m | el cucurucho |
| gota109 | `sab` 0 fresa, 1 menta, 2 vainilla · `k2` tamaño | suelto | – | – |
| patata109 | `v` 0..3 | 1 | 7–9 cm | centro |
| pala109 | `pat` 0 vacía, 3 = tres patatas, hasta 9 · `ag` de la mano al asa (900) | .9–1 | 2700 unidades: 2,2 m con `co` | el palo, con las dos manos |
| gorra109 | `nu: 1` por detrás | .9 | 0,3 m | la visera |
| gafasol109 | `pat: 0` sin patillas | 1 | – | una patilla |
| garrote109 | `l` 1150 (de la mano al suelo) | .98 | mano a .98 m | bajo la curva |
| baston109 | `l` 930 | .98 | mano a .85 m | bajo la curva |
| cono109 | – (0,0 = la punta; apoyo en el suelo: `pivot: [0, 610]`) | .72 | 0,4 m | la punta |
| claxon109 | `l` | .8 | – | el asa |
| esposas109 | `w`, `comba` | 1 | – | ver abajo |
| dedo109 | la mano con el índice estirado; `r` = hacia dónde señala (0 arriba, 90 derecha) | 1 | – | – |
| bici109 | la bici sola: `a`, `r`, `man` | suelto | – | – |
| nada | cierra el puño sin objeto | – | – | – |
- Suelto en el mundo: `{ob2: {k: 'gorra109'}, foot: [x, y, z], H: 1.4, pivot: [0, 0], rot, somP: 0}` (1700 unidades = H metros).
- **Pala con dos manos:** va en `oL`; la otra mano, a `m` metros palo abajo: `[dx, dy] = PALO109(r, m)`, con `oR: {k: 'nada', r}`. Plantada: L (−.44, 1.30, 0), R (−.44, .90), `s: 1, r: 0, ag: 1110`. Palada: L (−.30, 1.10), `s: .9, r: −58, m: .52, ag: 760, pat: 3, lean: 8`. Al hombro: L (−.24, 1.02), `s: .74, r: 160, ag: 420`. Nunca el palo por delante de la cara: x ≤ −.40.
- **Morder el helado:** R (.20, .92), `r: −24`, `k_come`, `look: [.2, 0]`. Con la mano más alta le tapa el ojo.
- **Dedo de «mira arriba» (15):** L (−.62, 1.62, 0), `oL: {k: 'dedo109', r: 0}`, `k_pille`.
- **Señalar arriba:** pastor R (.62, 2.0), `dedo109`, r 24 · abuelo R (.62, 1.42), `baston109`, r 198 · cura en bici L (−.62, 1.98, 0), `dedo109`, r −18. Los tres, `k_pasmo` y `look: [.6, .5]` (el cura, −.6).
- **Esposas:** `oL: {k: 'esposas109', w: 260, x: 130}`, `oR: {k: 'nada'}`, L (−.11, .92), R (.11, .92).

## Pintar
`bash three/sync.sh TALLER; cd TALLER; node hoja_b.js reparto salida.jpg` (también `caras`, `espaldas`, `objetos`, `gestos`, `busto`, `bici`, `dedo`, `medir`; `ojos` con `la,k_guapo,k_beso`; `parpadeo` con `"sa:k_tranquila*;la:k_guapo>k_beso"`). Con el escenario: `PJN=1 TRAZO=1 node stills.js ../b_estados.json carpeta`.
Trampas: sin `PJN=1 TRAZO=1` sale el motor viejo · `boc109.py` sigue siendo el del 108 (busca una cola en `multitud109.js` y fallará) · en el paso de una cara a otra los ojos se cierran a mitad: no cambiar de cara más de una vez cada 8 fotogramas.
