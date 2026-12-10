# Análisis de referencia 2: «Why Warships Were Painted Like Zebras» (@claudeguyo, 05-12-2026)

Es del mismo canal que la de los piratas (`ref_piratas_queso.md`): las dos juntas son el listón. El vídeo dura 44,4 s, 178 fotogramas analizados a 4 fps, y hay tramos a ×2.

## 0. Cifras
- Dura unos 44 s y tiene 23 frases y unos 50 planos: **un plano cada 0,9 s**.
- El subtítulo es de una palabra, blanco con borde negro, en cursiva gruesa y en el centro de la pantalla.
- La historia es una fábula con el dato real metido en medio (camuflaje *dazzle*, 1.ª Guerra Mundial). Estructura:
  - **Gancho** (el pintor loco en mitad de la guerra con 20 barcos hundidos a la semana).
  - **Burla** (el almirante: «¿vamos a la guerra o al circo?»).
  - **Él no para** y suelta una frase críptica («nos verán, pero no nos entenderán»).
  - **Escalada** («y se pone más raro»: olas falsas, popa pintada como proa, zigzags).
  - **Segunda burla** (los marineros: «¿pintamos también un payaso?»).
  - **Prueba en acción** (submarino, periscopio, el capitán duda, dispara y falla).
  - **Explicación visual** (el torpedo es lento, apuntas a donde va a estar el barco; la mosca que zigzaguea).
  - **Remate** (hasta el rey se equivoca con una maqueta).
  - **Dato final** (más de 4.000 barcos) y **cierre en bucle**: el almirante que se burlaba, ahora feliz y con corbata de cebra: «nadie lo volvió a llamar circo».

## 1. Las caras (lo que el usuario dijo que no se parecía)
Comparando con nuestro motor, fallaban **las proporciones y la luz, no el tipo de expresión**:

| | Referencia | Nuestro motor antes | Ahora (`caras_ref.js` v2) |
|---|---|---|---|
| Tamaño de los rasgos | un ojo o una ceja mide ~16–18 % del ancho de la cabeza | ~8 % | ×1,7 (`refScale`) |
| Separación de los ojos | centros a ~⅓ del ancho de la cabeza | ~⅕ | ⅓ |
| Altura | ojos en el centro de la cabeza o justo debajo; boca a ~0,6 radios por debajo; cejas pegadas a los ojos | cejas altas, debajo del ala del sombrero | bajadas |
| Trazo | grueso y negro, cejas muy gruesas | fino | grueso |
| Color de la cabeza | **crema o marfil uniforme**, sombra suave; solo se oscurece en interiores oscuros (cabina del submarino: marrón) | violeta fuerte en media cara a pleno sol | sin violeta de día |

**Lista de caras vistas** (todas encajan en las 12 de `caras_ref.js`):
- **Chulo** (el pintor casi todo el vídeo): párpado recto grueso y media pupila debajo, una ceja recta y otra algo alzada, media sonrisa ladeada o una raya corta. Lleva un **lunar en la mejilla** como seña.
- **Deadpan**: rayas, cuando el pintor dice la frase críptica y el chaval de la mosca.
- **Decidido** con ojos `> <`: el pintor al girarse por la mañana, el chaval al cazar la mosca, el rey mirando por el catalejo.
- **Contento**: ojos `^ ^` y boca abierta en D con dientes arriba (marineros riéndose del «barco de jazz»); al final el almirante con `^ ^` y sonrisa bajo el bigote.
- **Susto o gafas**: círculos blancos grandes con contorno grueso y pupila grande. Los soldados al oír «una guerra», el almirante («¿al circo?») y el capitán del submarino al fallar. Los ojos llegan al 25 % del ancho de la cabeza.
- **Rabia**: rejilla de dientes y cejas en V, el capitán («wrong»).
- **Gruñón**: boca en arco hacia abajo bajo un bigote enorme, el almirante. Es su cara por defecto.
- **Bigotes**: muchos secundarios llevan bigote negro grande (almirante, soldado, capitán con perilla). Es la forma más barata de distinguirlos.

**Reglas nuevas:**
1. Los rasgos son **grandes y gruesos** y la cara se lee desde lejos, aunque el personaje salga pequeño en el plano.
2. **De día, cabeza crema sin violeta.** El color de la luz solo tiñe la cara en sitios con una luz de color fuerte (cabina roja o marrón, noche azul).
3. Cada secundario tiene **un rasgo fijo enorme** (bigote, gafas, payaso con nariz roja, corona) y una cara por defecto.

## 2. Traducción visual (una idea = un plano)
- «Pintó un barco de guerra con rayas de cebra»: plano muy general del astillero, el pintor diminuto ante el casco a rayas. Corte a primer plano con la brocha.
- «En mitad de una guerra»: dos soldados con fusil en primer plano, uno de ellos con ojos de gafas.
- «20 barcos a la semana»: **marcador mecánico de tablillas** «SHIPS LOST THIS WEEK» que pasa de 05 a 20, con dos oficiales de ojos de gafas debajo. Así un número se convierte en un objeto.
- «Los submarinos los hunden»: maqueta en una mesa de mapas; la mano mueve un submarino de juguete y vuelca un barco de juguete.
- «¿Vamos a la guerra o al circo?»: el almirante en primer plano, con tres caras seguidas: gruñón, gafas, gruñón gritando.
- «Olas falsas en el costado»: pinta olas azules con rodillo; el plano entero se vuelve el dibujo.
- «Popa como proa, zigzags»: cortes rápidos de solo pintura (brochazos blancos y negros llenando la pantalla).
- «Barco de jazz»: tres marineros riéndose, uno con trompeta. «¿Pintamos un payaso?»: el marinero con nariz de payaso en primer plano.
- «Una mañana nublada»: el pintor en cubierta con la bufanda al viento, plano frontal con cielo.
- «Un periscopio asoma»: plano a ras del agua.
- «El capitán mira y apunta»: cabina del submarino con luz cálida de bombillas, el capitán con perilla y el plano dentro del periscopio (círculo con retícula).
- «Dispara»: botón FIRE y palanca. «El torpedo pasa de largo»: estela blanca en la mira. Plano submarino de dibujos con el torpedo de cara enfadada y una tortuga mirándolo.
- «Apunta a donde estará»: **diagrama de mapa** (carta náutica azul con barco, submarino, línea de puntos roja, X y diana, y un estallido «BOOM!» de cómic).
- «Como cazar una mosca que zigzaguea»: cocina, chaval con matamoscas, la mosca de dibujos esquiva y él falla.
- «Hasta el rey…»: el rey con corona, rodeado de generales con ojos de gafas, mira por un catalejo una maqueta sobre un tablero de ajedrez y se equivoca de dirección.
- «Más de 4.000 barcos»: plano de flota infinita, cientos de barcos a rayas en formación.
- Cierre: el almirante con corbata de cebra, sonriendo `^ ^`, en el mismo sitio del principio.

## 3. Cámara y montaje
- Los primeros planos de cara están a la altura de los ojos, y la cabeza ocupa ⅓–½ de la pantalla. Los planos generales son de escala (astillero, flota).
- La cámara siempre se mueve: travelling lateral con la brocha, empuje lento hacia el almirante y zoom con caída en el periscopio.
- **Inserto de dentro del objeto** (mira de periscopio con retícula y viñeta negra). Sale tres veces y sirve de ancla visual.
- **Un cambio de técnica por bloque:** 3D de dibujos (astillero), plano 2D de dibujos (fondo marino con tortuga, mapa con diagrama) y maqueta (mesa y tablero). Romper la técnica en la parte de la explicación mantiene la atención.
- **Corte en el verbo:** «He fires» (palanca), «zooms» (estela), «catch» (matamoscas).

## 4. Luz y color
- **Exterior de día:** cielo azul saturado con nubes de algodón, cabezas crema y sombras suaves; el gris del barco contrasta con las rayas en blanco y negro puro.
- **Interior del submarino:** marrón y ámbar, bombillas desenfocadas al fondo (bokeh), cara del capitán en tono cálido y contraluz.
- **Cocina:** colores pastel (naranja y verde agua), luz plana de mañana.
- **El color manda en la historia:** el rosa de la gorra es el único color fuerte del protagonista y siempre se le encuentra en el plano.

## 5. Escenarios y atrezo
- Astillero de ladrillo con grúas, casco gigante remachado, cubos de pintura, brochas con palo largo y tablones de madera.
- Objetos-rótulo: marcador de tablillas, botón FIRE, cartel de diana. Así los textos van dentro del mundo y no encima.
- Segundo plano con detalles, como la bandera del barco y las gaviotas.

## 6. Cómo aplicarlo en nuestros vídeos
1. Usar `caras_ref.js` v2 (rasgos ×1,7, ojos a ⅓, cejas pegadas) en todos los pjT nuevos.
2. Quitar la luz violeta de la cara en exteriores de día (`luzCabeza` solo para escenas de luz de color).
3. A cada secundario, un rasgo enorme fijo (bigote, gafas, nariz, corona).
4. Números con un objeto (marcador o contador físico), nunca solo un rótulo.
5. En la explicación, cambiar de técnica: diagrama de mapa o plano 2D de dibujos.
6. Insertos «desde dentro» (mira, periscopio, prismáticos) como ancla repetida.
7. Cierre en bucle: el que se burlaba, convertido.

## 7. Caras v3: por qué v1 y v2 no se parecían «ni un 1 %» (el usuario, 05-12-2026)
El fallo no era el tipo de expresión ni el tamaño, sino **el trazo**. Nuestras caras eran líneas de grosor constante con puntas redondas, tipo emoji. En la referencia:
- **Todo es pincel:** cada trazo es gordo en el centro y afilado en las puntas.
  - Cejas: hojas o judías negras, gruesas.
  - Párpados: rayas afiladas, más anchas que la pupila.
  - `> <`: cuñas gordas por fuera y en punta hacia el centro.
- **Pupilas como óvalos verticales** (más altos que anchos) que cuelgan de la raya del párpado, sin blanco.
- **Bocas rellenas:**
  - sonrisa abierta en D con una fila de dientes arriba;
  - rejilla de dientes;
  - arco grueso hacia abajo (gruñón);
  - sonrisa ladeada afilada.
- **Medidas** (en % del radio de la cabeza): ojos a ±30; párpado a −8; pupila de 13×22; cejas a −27, de largo 22 y grosor 9; boca a +30. La cara entera baja un 8 % (`faceDy`) para que el sombrero no tape las cejas.
- **Extras de la referencia:** `bigote:true` (bigote grande en W del almirante o el soldado), `lunar:true` (lunar de lágrima del pintor) y la cara `grunon`.
- **Archivo:** `engine_3d/pj99/caras_ref.js` v3, con la función `brush()`, que hace el trazo de pincel. Comparación con la referencia: `proyectos/pirata_boceto/caras_ref_vs_motor.jpg`.
