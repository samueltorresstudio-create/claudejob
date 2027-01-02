# 111 · LAS BOTELLAS — claves del escenario

Los nombres y sitios de aquí ya no cambian. Ejemplos de uso: `three/boc111.py`.

**Pintar:** `TALLER=carpeta bash three/r.sh F0,E1 2` → fotos en `TALLER/o` (errores y medidas en `TALLER/boc.log`). Los planos se escriben en `boc111.py`; para otra tanda, copiar `boc111.py` con otro nombre hasta la línea `# ---- AVION` y añadir los planos detrás.

## Sitios (1 unidad = 1 m)
**Base en la selva** (cámara en +z mirando a −z):
- Claro: elipse de 15 × 12 m centrada en (0, 2). Suelo en y 0. Palmeras y matas alrededor; pasillo sin árboles hacia la cámara en |x| < 7, z > 11.
- Búnker: fachada en z −6, x −5…5, alto 3,8. Puerta centrada en x 0, de 2,7 × 2,75 m. Visera encima hasta z −5,1. Lámpara (0, 2,66, −5,42). Escudo del coco con bigote a la izquierda de la puerta.
- Hamaca del general: de (−3,2, 3,1) a (3,2, 2,7), asiento a y ≈ 0,80 en x 0. Mesa de cajas con gramófono (2,3, 0…1,1, 1,5) y cocos en el suelo.
- Antorchas: (±2,15, −4,35), (−4,9, 0,4), (4,9, 0,1), (−1,75, −1,2), (5,6, −4). Sacos a los lados de la puerta, bidones (−3,5/−4,25, −3) y (3,9, −3), tendedero a la izquierda (x −6,3…−2,2), cañón (6,6, −1,9).
- Costa en z ≈ −150, mar detrás, islote en (78, −252). `costa(x)` en `selva111.js`.

**Bombardero** (planos escritos en SUS medidas; `av(x,y,z)` las pasa al mundo; está en `AV = [0, 320, 0]`). Morro −z, cola +z, 20 m de largo y 31 de ala:
- Bodega: z −2,2…2,2, |x| < 1,07, abierta por abajo en y ≈ −1,2; compuertas colgando a los lados. Suelo de tablas delante (z −4,6…−2,26, y −1,10) y detrás (z 2,26…6,4, y −1,02).
- Cabina: z −7,4…−4,6, suelo y −0,86; asientos (±0,58, −5,55), mandos z −6,06, tablero encendido z −6,5, cristales z −7,4…−5.
- El vidrio de la botella es transparente: se tiñe de lo que tenga detrás. Para que se vea VACÍA, detrás tiene que haber algo claro (orilla, cielo, luna) y no el camino de brillos del mar, que parece burbujas.
- Lámparas de jaula en (0, 1,12, ±1,35) y (0, 1,10, −3,55).

## Claves del estado (todas opcionales)
| clave | qué hace |
|---|---|
| `avion:{p,r}` | pone el bombardero y esconde la selva (`selva:1` para verla también) |
| `compuertas` 0…1 | 0 cerradas, 1 abiertas (por defecto 1) |
| `bomba:{p,r,cuelga,mundo}` | la bomba; morro +z. Con avión, `p` va en medidas del avión; `cuelga` = altura de donde salen los cables (1,3); `mundo:1` = suelta, en el mundo |
| `cajas:[{p,r,s,v}]` | cajas de cervezas (con avión, en sus medidas). `v:1` vacía. Miden 0,78 × 0,36 × 0,50 |
| `botellas:[[x,y,z,rx,ry,rz,s]…]` | hasta 700, en el mundo. Miden 0,42 m. En Python: `bot(C, px, py, metros, ángulo, inclinación, escala)` la coloca por píxel |
| `botella:{p,r,s,liq}` (vidrio limpio, se ve a través; `liq:[nx,ny,nz,d]` = culito de cerveza donde n·p < d, en medidas de la botella) · `gotas:[[x,y,z,tam,[r]]…]` | la botella protagonista · gotas |
| `faroles:[[x,z,fuerza,radio]…]` | hasta 420 faroles vistos de lejos: punto, halo y mancha cálida en las copas (M1, M2, M3) |
| `faroles3:[{p,r,s}]` | faroles de verdad, de cerca, con luz |
| `antorchas` 0…1 · `lamp` · `azul` | fuego de la base · luz cálida de la bodega · luz fría de la luna en cabina y compuerta |
| `puerta` 0…1,4 | abre las dos hojas del búnker (radianes) |
| `tapada:1` | montón de tierra que tapa la puerta |
| `boom:{p,u,luz}` | explosión en capas (humo, fuego rojo, fuego, corazón, humo oscuro, chorros de tierra, polvo del suelo, chispas); `u` 0…1 es el tiempo; `luz` 0,4 va bien (más quema el suelo). Con ella, `antorchas:0` |
| `obj3:[{k,p,s,r}]` | `terron` (tierra) y `terronC` (piedra): cada uno con su forma irregular (`three/roca111.js`) |
| `nubesP:[[x,y,z,ancho,opac,cuál,color]…]` | nubes sueltas |
| `luna:[x,y,z,tam]` · `luzD` · `hemiI` `solI` `entI` · `marI` | luna (dirección; `lunaEn(C,px,py,tam)` la pone en un píxel) · de dónde viene su luz · fuerzas · brillo del mar |
| `gramo:[x,y,z,escala]` · `matas:[[x,y,z,s,rx,ry,rz,tipo]…]` | mueve el gramófono (sin la clave, está junto a la hamaca) · plantas u hojas sueltas: 0 helecho, 1 mata ancha, 2 hoja de palmera, 3 hoja ancha |
| `focos:[[p,color,fuerza,alcance]…]` | luces sueltas (solo lucen las 7 más cercanas a donde mira la cámara) |
| `far:5000`, `niebla` | obligatorios en planos altos (`**AIRE`) |
| `roll`, `dof:0`, `foco:[a,b,c]`, `hide:[nombres]` | cámara torcida, desenfoque, esconder (`hamaca`, `palH`, `palC`, `mata`, `base`, `tapada`) |

## Personajes (alto, cuerpo, pierna en `MD`)
- `bo` soldado basurero · `ca` capitán (`buf` −1…1: hacia dónde vuela la bufanda) · `ge` general · `ay` ayudante.
- `s01` gorro azul · `s02` antifaz lila y barba · `s03` calvo con almohada · `s04` rulos · `s05` cepillo de dientes · `s06` gorro naranja y barba · `s07` casco · `s08` antifaz rojo y osito · `s09` gorro de ducha · `s10` gorro de punta y despertador · `s11` manta · `s12` gafas y barba. `nuca:1` = de espaldas.
- De relleno, para el montón (salen en E2, no en la hoja del reparto): `s13` gorro rojo y bigote · `s14` casco marrón y barba · `s15` antifaz turquesa · `s16` gorro verde de punta y pecas · `s17` rulos negros y bata morada · `s18` tupé negro y gafas.
- `corteP:[[x,y,z],[x,y,z]]` corta al personaje por esa línea (en el montón de E2, por encima de las piernas). `suelto('coco', …, o=dict(so=1, gi=-78))` = coco en el suelo con su sombra, tumbado. `fx clinc111` admite `r` (tamaño).
- `suelto(C, objeto, punto, giro, escala)` pone un objeto 2D suelto · `suelo(C, px, py)` da el punto del suelo de ese píxel.
- `plano=1` en un personaje: mira a la cámara sin achatarse (planos muy picados o contrapicados).
- Objetos de mano (`oL`/`oR = O(nombre, escala, giro)`): `botella` (`ag:'cuello'`), `caja` (`n` botellas, `inv:1` boca abajo), `coco`, `libreta`, `farol` (`a` encendido), `almohada`, `cepillo`, `oso`, `reloj`.
- Caras ya probadas: `k_burla`, `k_histerico`, `k_carcajada`, `k_deadpan`, `k_susto`, `k_panico`, `k_miedo`, `k_sorpresa`, `k_rabia`.
- `gotas: [[x,y,z, tamaño, [giro], estirón]…]` — estirón 1 = gota normal, 1,7 = larga y fina (A, ronda 2). `selvaO`, `cielo`, `nubes` y `marI` juntas dan la selva negra de noche (ver `mundo1_a`). En un personaje, `sinParp=1` = no parpadea.
- `lampC: [dx,dy,dz]` (A): aparta la lámpara de la cabina (sin la clave, en su sitio). En el personaje `ca`, `n.gor` 0…1 (con `n2`): la gorra se aplasta.
- BARCOS (A, `barco111.js` y `marineros111.js`; sin estas claves no cambia nada): `barcos: [{p,r:[cabeceo + = proa abajo, rumbo, escora],h}]` destructor de 24 m, proa en +z · `bote: {p,r,s}` · `flota: [[x,y,z,a,b,tam]…]` salvavidas · `fxB` humo/fuego/espuma/chorro · `espuma` tumbada en el agua · `marA: 1` mar abierto debajo del avión, sin costa ni selva (con `selva: 1`, `base: 0`). Marineros `mr1`, `mr2`, `mr3` y objeto de mano `cubo111` (`O('cubo', …, agua=1)`). Ver `mar_a`.
