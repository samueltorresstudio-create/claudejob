# CLAVES DEL 110 (para los animadores)

1 unidad = 1 m. La cámara casi siempre en +z mirando a −z. Ejemplos de todo, con números que funcionan: `three/boc110.py`.

## Sitios
- Casa blanca: fachada z 0, x −5…5 (porche 5…8,4). Jardín z 0…10. Valla z 10 (puerta en x 0). Acera z 10,5…14. Calzada z 14…21 (y −0,13). Acera de enfrente z 21…24,5.
- Mansión: x 9…22, fachada z −3,2. Trono (13,2 · 0 · 8). Fuente y estatua (16,4 · 4). Alfombra roja x ≈ 13. Coche (11 · 3,9).
- Banco: fachada z 7; cajero en x ≈ −17; los billetes salen de (−17 · 0,78 · 7,46). La cola: (−16,9 · 8,5) → (−12,1 · 8,5) → (−12,1 · −4,6) → (−20 · −4,6), uno cada 0,98 m.
- Tarjeta colgada del cordel: (0,5 · 1,50 · 13,47). Cocina de siempre: x 60, z 0. Hueco de la tarjeta en la nevera: (60,22 · 1,27 · −0,27).

## Claves del estado
| Clave | Valores |
|---|---|
| `hora` | 0…24. 12,5 día (si no se pone) · 19,2 atardecer · 22 noche |
| `cero` | 0…1, lo que lleva pintado del último 0 (lo demás ya está). Con `cero`, `pintado` no cuenta |
| `pintado` | 0…1, todo «PIN 2580». Sin poner, 1 |
| `tarjeta` | sin poner = colgada · `null` = no está · `{p,r,s}`; `s` puede bajar hasta 0 (con menos de .01 no se ve) · `vuela:1` quita la pinza |
| `sinCordel` | 1 = sin cordel |
| `fiesta` | 1 = toda · o `{pisc,barb,sofa,luces}`, cada una 0…1; la que no se ponga, 0 |
| `munecas` | 0…1, la mansión se abre. 0 = la de siempre. Trae sola la cocina: NO poner `cocina` |
| `cocina` | 1 = cocina en x 60 (plano E10) |
| `tarjetas` | 1 = nevera con cuatro tarjetas y el hueco de la azul |
| `obra` | 1 = escalera y botes en la mansión |
| `camion` | `{p:[x,y,z], ry, rueda}`; ruedas en radianes, + hacia delante. Boceto: p (−.10 · −.13 · 17.2), ry π+.86 |
| `coche`, `trono` | `{p,ry}` |
| `fuegos` | `[{p,r,u,c,c2,k,s,d}]`; `u` 0–.18 sube, .18 estalla, –.6 se abre, –1 se apaga; `k` bola, palma, sauce, aro |
| `cajeroTxt` | `[[texto, tamaño, color]]`. Boceto: `[['50 €',190,'#ffd23c']]` |
| `saca`, `vuelan` | 1 = billetes asomando · `[[x,y,z,rx,ry,rz,escala]]` billetes en el aire |
| `luces` | `[{p,c,i,d}]`, luces de más (caben 7 en total) |
| `luna`, `nubes`, `dof` | noche de fuegos: `[.9,.4,.9,1]`, `.4`, `0` |
| `hide` | nombres por el principio: reja, trono, coche, estatua, porche, valla, farolas, enf, camion, obra, cordel… Con `hideS:1`, lo escondido tampoco da sombra |
| `pos`, `rot`, `sc` | `{grupo:[x,y,z]}` para mover un grupo de G a mano |

**Fiesta por piezas**
- `barb` y `sofa`: caen del cielo de 0 a .7, golpean en **.7** (ahí el sonido) y dan dos botes hasta 1.
- `pisc`: se infla hasta .72 y el agua sube de .45 a 1.
- `luces`: el cable sube hasta .35 y las bombillas se encienden desde .35, con fogonazo.
- Origen de cada una: piscina (−2,75 · 6,9), sofá (0 · 3,2), barbacoa (2,9 · 7,2). Nadie debajo antes de que caigan.

**Viaje a la mansión, sin corte** (todos con `tarjetas:1`, `sinCordel:1`, `tarjeta:null`)
| Punto | `munecas` | p | l | fov |
|---|---|---|---|---|
| E9, cerrada | 0 | 13.42, 1.9, 15.8 | 13.42, 2.55, 5 | 56 |
| M1, a medio abrir | .5 | 14.15, 3.1, 17.6 | 14.5, 3.75, −3.2 | 60 |
| M3, cruzando el jardín | .85 | 14.75, 2.7, 6.6 | 15.05, 2.6, −6 | 56 |
| M4, en la puerta | 1 | 15.1, 2.3, .8 | 15.28, 2.3, −9.75 | 53 |
| M2, igual que E10 | 1 | 15.32, 2.01, −2.85 | 15.32, 2.21, −9.75 | 51 |

- Un punto de la cocina de E10 (x · y · z) pasa a (x−44,5 · y+.26 · z−9,75). Pies del pintor: (14,48 · .32 · −9). Hueco de la tarjeta: (15,72 · 1,53 · −10,02).
- Las hojas giran 112° y barren el jardín hasta z ≈ 4: nadie ahí mientras se abren. La izquierda empuja la copa de la bola verde y se lleva la escalera.
- `hide` reja, trono, coche y porche en todo el viaje. No pasar la cámara por la bola verde (14,5 · 0,9), siempre por encima de y 2.

## Objetos de mano (`oL` y `oR`: `{k,s,r}`, s tamaño, r giro)
- `tarjeta110` (`rev` 0…1: se da la vuelta; 1 = corona y SR. RICO). Para girarla por grados, `tarjC110` con `g` 0…180.
- `datafono110` (`sinT:1` sin tarjeta · `te` 0…11 tecla hundida · `pu` 0…4 puntos del PIN · `ok:1` pantalla verde).
- `brocha110` (`cha:0` sin chorretones), `cubo110`, `vasoP110` (zumo), `helado110`, `taza110`, `copa110`, `botella110` (`esp` 0…1 espuma), `langosta110`, `bandeja110`, `brocheta110`, `espumadera110`, `billetes110` (`n`), `fajo110`, `bolsa110`, `cartera110`, `movilV110`.
- `dedo110` señala, `palma110` mano abierta, `nada` mano vacía. Niños: solo zumo o helado.

## Personajes
- `ri` rico (siempre este) · `pi` pintor · `v01`…`v25` vecinos · mujeres: v04, v06, v12, v18, v20 · niños: `n01`, `n02`.
- `modo`: quieto, cola, anda, anima (salta). `nuca:1` de espaldas. `agua`: altura del agua en el mundo (piscina, −.36…−.34 de pies y .50 de agua).
- Medidas en `motor110.py` (MD0, LX, TORSO).

## Caras
- Sí: k_carcajada, k_contento, k_orgullo, k_chulo, k_pillo, k_guinio, k_burla, k_maldad, k_deadpan, k_tranquila, k_aburrido, k_duda, k_sospecha, k_sorpresa, k_pasmo, k_susto, k_espanto, k_panico, k_miedo, k_preocupado, k_rabia, k_hierve, k_hundido, k_triste, k_alivio, k_esfuerzo, k_lleno (boca llena), k_come, k_asco.
- **Prohibidas: k_pucheros y k_admira.** Prohibido también `lente110` (manchas en la pantalla).
- Toda la pintura es morada, `#8a2be8`. Nunca roja.
