# Continuidad facial: las caras del personaje de la gorra roja con la «C» (orden del usuario, 06-12-2026)
> **Para los soldados (80–83 y siguientes) manda la lista de caras aprobadas de `SKILL.md` regla de oro 4: k_chulo, k_contento, k_rabia, k_sorpresa (+ k_esfuerzo haciendo fuerza) y las 8 nuevas de `personajes_v2/caras_v4.js` (24-12-2026).** Lo de abajo es el origen de esas caras.

**Regla absoluta:** todas las caras de nuestros personajes copian EXACTAMENTE las del protagonista de la gorra roja con la «C» de las referencias de @claudeguyo («Why Pirates Carried Cheese», «Why Warships Were Painted Like Zebras»; vídeos a ×2). Fotogramas en `scratchpad/expr/` y `ref2/`. Las referencias escritas están en `ref_piratas_queso.md` §9 y `ref_cebras.md` §1 y §7.

## 1. Tamaños, proporciones y asimetría
- **Nada de simetría perfecta ni de plantillas geométricas.** Si en la referencia un ojo es más grande, está más alto o más cerrado que el otro, se copia así.
- **Cejas:** mismo grosor (de pincel, gordas en el centro), curvatura, inclinación y desfase que en la referencia, también cuando se cruzan, se fruncen o las roza o corta el flequillo o el borde de la gorra.
- **Bocas:** mismo tamaño, forma y sitio.
  - Rejilla de dientes: caja negra con dientes blancos irregulares en dos filas.
  - «O»: óvalo negro vertical.
  - Sonrisas: curva afilada, a menudo ladeada.
  - Sonrisa abierta: D negra con dientes arriba.

## 2. Ojos cerrados y detalles «raros» sin suavizar
- Los ojos cerrados se copian con su forma irregular: achatada, desplazada, de distinto largo o mezclada con sombra o pelo. **Nunca** arcos limpios y simétricos de tabla.
- Se conservan las sombras de la cara: media cara violeta en interiores, mitad baja azul claro de día, contraste. También los pequeños desajustes que hacen la cara viva.

## 3. Pegada al movimiento
- Cada expresión va unida a la acción del cuerpo en ese plano (golpe, reacción, giro, cambio rápido). Nada de cara congelada sobre un cuerpo rígido.
- El cambio de cara cae en el fotograma del golpe de voz o de la acción y va acompañado de cabeza o cuerpo (sacudida, inclinación, rebote).

## 4. Catálogo de la gorra «C» (de los fotogramas)

| Expresión | Ojos | Cejas | Boca | Fotograma |
|---|---|---|---|---|
| **Decidido** | Cuñas `> <` hechas de 2–3 trazos que convergen, el izquierdo algo más largo | Gruesas, en V fuerte, la interior casi tocando el ojo | Ninguna | piratas t≈2,5 s (f6) |
| **Contento** | Arcos `^ ^` gruesos y desiguales, el derecho algo más alto | Arcos altos y largos, separados | Sonrisa pequeña afilada, un poco ladeada | piratas f24–25 |
| **Chulo (por defecto)** | Párpado recto grueso y pupila en D colgando; el ojo derecho más tapado | Arcos largos; una más alta | Media sonrisa ladeada, corta | piratas f40, cebras f47, f89 |
| **Rabia** | Almendra negra cortada por un párpado inclinado, el de la derecha más estrecho | Gruesas y curvas, cayendo en picado hacia el centro, desiguales | Caja negra redondeada con dos filas de dientes blancos irregulares, tan ancha como la separación de los ojos | piratas f47 (t≈23 s) |
| **Paz / ojos cerrados** | Dos rayas gruesas inclinadas hacia fuera y hacia abajo, de largo distinto | Arcos relajados | Sonrisa pequeña | piratas f56 |
| **Silbar** | Párpado y pupila en D | Arcos | «O» negra vertical pequeña | piratas f45 |
| **Deadpan** | Rayas gruesas un poco curvas; las cejas casi tapadas por el flequillo | — | Raya mínima | piratas f44, cebras f139 |
| **Ahogo / presión** | `> <` con la cara en sombra y polvo | V gruesa casi junta, rozando el flequillo | Ninguna o raya | piratas f41–42, f83 |
| **Susto** | Un ojo de gafas grande (círculo blanco y punto) y el otro más pequeño o tapado por el pelo | Altas | «O» | piratas f39 |
| **Grito** | Puntos | V | Boca negra abierta grande | piratas f62 |

## 5. Cómo se hace en el motor
- `engine_3d/pj99/caras_ref.js` (v4, trazo de pincel). Ver `lessons.md`.
- **Pendiente (siguiente paso):** pasar cada expresión a una **ficha calcada del fotograma** con sus asimetrías (posición, tamaño y ángulo de cada rasgo por separado), en vez de generarla con parámetros simétricos.
- **Antes de usar una cara en un vídeo:** hoja con la referencia arriba y lo nuestro abajo, expresión por expresión.

## 6. En cada plano de un guion o lista de planos
Para cada plano se indica:
- la expresión exacta del catálogo;
- cómo quedan ojos, cejas y boca (asimetrías incluidas);
- el movimiento de cuerpo y cabeza que la acompaña, y en qué palabra o fotograma cambia.

## 7. Fichas calcadas (06-12-2026)
- Calco directo de los fotogramas de la gorra «C» (vídeo de los piratas): `engine_3d/pj99/calco/caras_calco.json`, rasgos en coordenadas de cabeza (centro 590,775; r 375), `fill-rule="evenodd"` (los dientes y brillos son huecos).
- Script: `calco/trace.py` (black-hat + umbral dentro de 0,84 r, límites verticales por fotograma para quitar pelo, gorra y rótulos; `heads.json` = círculo de cada cabeza en el fotograma nativo 384×832).
- Comparación: `proyectos/pirata_boceto/caras_calco_vs_ref.jpg`.
- Huecos: «decidido» (p6) sin boca (tapada por el botón de play) y «presión» (p83) sin boca (tapada por el rótulo); en p41, p44 y p83 entran puntas del flequillo pegadas a las cejas, como en la referencia.

### Añadidas (06-12-2026): dientes apretados y ojos abiertos
Fotogramas nativos a 30 fps del vídeo de los piratas (n = fotograma, t = n/30 s):
- **Rabia con dientes apretados** (n338, n348; n360 = la misma de cerca gritando): cejas gruesas en V, una más alta y larga; ojos en almendra negra cortada por párpado inclinado, el de un lado más estrecho; boca = caja negra redondeada con dientes blancos en rejilla (fila arriba y abajo), ancha como la separación de los ojos, a +0,45 r. Cuerpo: carga el queso en el cañón con un golpe seco, el cuerpo echado hacia delante.
- **Esfuerzo con dientes apretados** (n340, n350): igual boca de rejilla, pero ojos cerrados como rayas rectas (una con cuña `>`), cejas en V apretadas. Cuerpo: empujando o levantando peso.
- **Ojos abiertos** (n256, n252): dos puntos negros grandes, algo ovalados y de tamaño distinto, sin cejas visibles (tapadas por el flequillo), sonrisa pequeña ladeada. Cuerpo: mira algo con interés, cabeza un poco girada.
- ~~**Ojos de susto** (n288)~~ **PROHIBIDA (el usuario, 06-12-2026): el ojo negro es un fallo del vídeo original; no se usa nunca.** Era: un ojo grande de gafas (círculo blanco con borde negro grueso y pupila pequeña) y el otro tapado a medias por el pelo; boca «O» negra alargada; cara en sombra. Cuerpo: le golpea el queso en la cara, cabeza echada hacia atrás.
- Comparación: `proyectos/pirata_boceto/caras_calco_dientes_ojos.jpg`. Ojo: en el catálogo anterior «rabia» (p47) es en realidad un chulo con cejas en V; la rabia de verdad es la de los dientes.

### En el motor (06-12-2026)
- `engine_3d/pj99/caras_calco.js` (cargar después de `caras_ref.js`): `face:'k_rabia'`, `k_rabia2`, `k_grito`, `k_esfuerzo`, `k_esfuerzo2`, `k_abiertos`, `k_abiertos2`, `k_decidido`, `k_contento`, `k_chulo`, `k_chulo2`, `k_chuloV`, `k_ahogo`, `k_sorpresa`, `k_silbar`, `k_paz`, `k_presion`, `k_deadpan`. Opciones `calcoDy`, `calcoK`, `cieloCara:false`. Sin n288.
- `k_sorpresa` va sin las puntas del flequillo (el personaje no las lleva).
- Boceto aprobado de prueba: `proyectos/pirata_boceto/boceto_5caras.html` (enfadado = k_rabia + puño adelante; sorprendido = k_sorpresa + manos abiertas y echado atrás; feliz = k_contento + saluda; esfuerzo = k_esfuerzo + empuja inclinado; chulo = k_chulo + brazos cruzados). Pose con `ACT.play(o,[[0,pose]],1)`; `lean` en grados alrededor de los pies: ±4 como mucho o la cabeza se va del plano.

## 8. Cuerpos distintos (el usuario, 06-12-2026: «los cuerpos tienen que variar, no tienen que ser de la misma forma»)
- En la referencia cada personaje tiene su silueta: protagonista rectangular estrecho, capitán en pera, cocinero bola, marineros bajitos en huevo, marinero grande en caja. Las piernas también cambian de largo.
- Motor: `engine_3d/pj99/cuerpos.js` → `cuerpo(tipo, {ropa})` con tipos `normal`, `gordo`, `flaco`, `bajito`, `pera`, `fuerte` y ropa `chaleco`, `rayas`, `delantal`, `capitan`, `cinturon`, `tirantes`. Se pasa a `soldier(o, Object.assign({id, top: PALETA, hat, bald:true}, cuerpo(...)))`.
- En cuerpos bajos, acortar los brazos que cuelgan (escalar la `d` de la pose por `sy·1,15`) o la mano llega al suelo.
- Sin sombrero hay que poner `bald:true`, si no sale una banda oscura en la frente.
- En un reparto no se repite complexión entre dos personajes de la misma escena.
- Boceto: `proyectos/pirata_boceto/boceto_cuerpos.html`.

## 9. Intensidad de las sombras (06-12-2026, el usuario: «revisa la intensidad de las sombras»)
- La referencia tiene sombras **suaves**: cabeza crema casi lisa, azul de cielo solo en el tercio de abajo y flojo; cuerpo de color casi plano, sin mancha negra bajo la cabeza.
- Nuestro pjT tenía la sombra de cuerpo (viñeta negra .55 + elipse bajo la cabeza .85) y el anillo marrón de la cabeza (.35) demasiado fuertes.
- Ahora `pjt.js` acepta `sombraK` (o `window.PJ_SOMBRA`): 1 = como antes; **0,3 = estilo referencia (usar por defecto en lo nuevo)**, con piel crema `['#fdf6e8','#f8eedb','#efe0c6','#dcc8a8']`.
- El azul de cielo de `caras_calco.js` empieza al 56 % de la cabeza y llega solo a 0,8 de opacidad.
- Comparación: `proyectos/pirata_boceto/sombras_antes_ahora.jpg`.

## 10. Caras nuevas con piezas de las aprobadas (07-12-2026)
- El usuario: «según las caras que ya tenemos, crea 5 nuevas con el mismo estilo». Se hacen **combinando y transformando piezas reales** (cejas, ojos, bocas) de k_chulo, k_contento, k_rabia, k_sorpresa y k_esfuerzo: mismo trazo exacto, nada dibujado de cero. **OJO (24-12-2026): ese método falló después («raras, como mal dibujadas»). Las caras nuevas se hacen ahora con `personajes_v2/hacer_caras_v4.js`, trazo liso.**
- `engine_3d/pj99/caras_nuevas.js` (cargar después de `caras_calco.js`): `k_preocupado` (cejas de rabia volteadas + ojos de sorpresa + puchero), `k_guino`, `k_miedo` (cejas de pena + dientes apretados), `k_dudoso` (una ceja muy subida), `k_carcajada` (boca «O» de sorpresa volteada y ancha).
- Generador: `calco/caras_nuevas.js` (función `T` = escala, volteo, giro y desplazamiento de un grupo de piezas). Hoja: `archivoraro_archivo/proyectos/caras_nuevas/caras_nuevas.jpg` (arriba las 5 aprobadas, abajo las nuevas).

### §10b Caras nuevas v3 (07-12-2026) — el método que vale
El usuario rechazó las dibujadas desde cero («no se parecen nada unas con las otras»): salían pequeñas, centradas y con ojos-óvalo que las aprobadas no tienen.
Método bueno: `engine_3d/pj99/calco/caras_nuevas3.js` monta cada cara nueva con **piezas EXACTAS** de las aprobadas (`caras_calco.js`): `G(cara, índices, {at, s, sx, sy, rot, fx, fy})`.
Así conservan el trazo, el tamaño grande y la colocación en 3/4 (rasgos centrados en x≈620, no en 590). Solo la boca en D de la carcajada es pieza nueva.
- sorpresa = cejas de sorpresa2 + ojos redondos de abiertos2 + O de sorpresa2
- preocupado / miedo = cejas de rabia volteadas en horizontal (punta de dentro arriba)
- guiño = ojo ^ de contento + ojo de chulo; dudoso = ceja de chulo bajada + ceja alta de sorpresa2
- **Ojos saltones** (le gustan al usuario, como los soldados del vídeo de referencia): `saltón(cx,cy,r,px,py,pr)` en caras_nuevas3.js. Aro negro grueso (blanco = 0,76 r), pupila media (pr×1,15; ×1,45 le pareció demasiado), los dos casi pegados y muy grandes (r≈85, ×1,45). Aro LISO (120 puntos, sin temblor): con temblor el usuario lo vio como «delineado mal hecho». Van en sorpresa, miedo, guiño (ojo abierto) y k_saltones (mirada fija). En preocupado NO (el usuario lo quiere con ojos de punto). Con ojos grandes, las cejas más arriba.
- Los ojos saltones son SIEMPRE el mismo par (`OJO_I()`, `OJO_D()` = los de miedo: r 64, pupila .16): el usuario no quiere tamaños distintos entre caras.
- Preocupado: ojos de chulo girados ±12° (párpado caído hacia fuera). Guiño: las dos cejas de contento, la del ojo abierto más alta y sin tocar el ojo.
- **Gota de sudor** (como el soldado que sierra el árbol en la referencia): sale sola en k_esfuerzo y k_esfuerzo2 (`CARAS_GOTA`); `o.sudor:true/false` la pone o la quita en cualquier cara; `o.sudorT` 0→1 la hace resbalar y desaparecer. Lágrima con la punta arriba, azul claro #bfe3f2, contorno negro y brillo, en la sien de fuera (x≈418, y≈748), sin tocar la ceja. En k_presion NO (pisa el ojo).
