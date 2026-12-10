# Movimiento y vida en pantalla (análisis del 06-12-2026, OBLIGATORIO en todos los vídeos nuevos)

El usuario: «no quiero que los personajes sean como un PNG o un personaje quieto; que estén en constante movimiento, fluido, estético, que parezca que estás dentro, como en 3D. Es de lo que más me importa. Y los escenarios 3D muy animados y detallados, como el barco, con miles de detalles».

## 1. Medido con flujo óptico (vídeo de los piratas frente a nuestro vídeo 80)
| | Referencia (a ×2) | Nuestro 80 |
|---|---|---|
| Movimiento dentro del plano (p90 del flujo local, px a 192 de ancho) | **7,9** (≈ 4 a velocidad real) | **0,9** |
| Fotogramas casi quietos | **8 %** | **55 %** |
| Cámara quieta | 38 % | 68 % |
| Zoom o empuje de cámara activo | **81 %** | 64 % |
| Duración media de plano | 0,6 s (≈ 1,2 s real) | 3,9 s |

Conclusión: en la referencia **siempre** se mueve algo, unas 4–5 veces más que en lo nuestro, y se corta 3 veces más a menudo.

## 2. Qué hace la referencia (visto fotograma a fotograma)
1. **Los personajes son 3D de verdad.** Cuerpo, brazos, piernas y gorra son modelos con luz real (brillo, sombra propia y sombra proyectada en el suelo) y giran a 3/4. Solo la cara es un dibujo 2D pegado a la cabeza, que gira con ella. Eso es el «se nota que es 3D».
2. **Nunca están quietos (idle continuo):**
   - respiran (el pecho sube y baja);
   - cargan el peso de una pierna a otra y se balancean;
   - la cabeza se inclina y vuelve;
   - parpadean;
   - cambian de expresión cada 0,3–0,6 s cuando hablan;
   - los secundarios del fondo también se mueven.
3. **Movimiento con física de dibujos animados:**
   - aceleración y frenada suaves (nunca lineal);
   - anticipación antes del gesto y pasarse un poco antes de asentarse;
   - lo que cuelga (fajín, pelo, cintas, cuerdas) va con retraso respecto al cuerpo;
   - los golpes aplastan y estiran.
4. **Cámara que nunca para:**
   - empuje lento hacia la cara en casi todos los planos;
   - travelling lateral u órbita con paralaje (mástiles y barandillas pasan por delante y por detrás);
   - contrapicado o picado según la emoción;
   - **barridos rápidos con desenfoque de movimiento** entre tiempos;
   - objetos en primer plano (cañón, cajas) para dar profundidad.
5. **Profundidad:**
   - fondo desenfocado en los primeros planos (bokeh);
   - neblina y luz de atmósfera;
   - **desenfoque de movimiento** en todo lo rápido.
6. **Escenario vivo:**
   - velas y banderas ondeando, agua y olas;
   - partículas: polvo, gotas, humo, chispas, migas;
   - gaviotas y objetos que se mecen;
   - tripulación al fondo haciendo cosas.
7. **Densidad de detalle:**
   - cada superficie tiene textura y desgaste (tablones con vetas y clavos, cuerdas, barriles, balas de cañón apiladas, cubos, faroles, aparejos);
   - el ojo siempre encuentra algo nuevo, y eso retiene.

## 3. Reglas para nuestros vídeos (desde el 06-12-2026)
- **Prohibido un personaje congelado.** Siempre lleva idle: respiración, balanceo y cabeza, parpadeo y cambio de cara cuando habla. Encima va la acción de la frase, con anticipación, pasarse un poco y asentarse.
- **Prohibido un plano con la cámara fija.** Mínimo empuje lento y deriva lateral con paralaje. Entre planos, la cámara se mueve dentro del mismo sitio (barrido corto, giro o seguir una acción); nada de vuelos largos entre sitios (83).
- **Planos de 1–1,5 s** a velocidad real; dentro del plano, algo cambia cada 0,5 s.
- **Escenario vivo:**
  - mínimo 3 cosas animadas por plano (tela, agua, partículas, fondo con gente);
  - mínimo 10 detalles de atrezo visibles en planos generales.
- **Profundidad:** primer plano con objeto, desenfoque del fondo en primeros planos y neblina en los generales.
- **Comprobación antes de entregar:**
  - pasar `calco/flow2.py` al vídeo;
  - el p90 del movimiento local tiene que superar 3;
  - los fotogramas casi quietos tienen que ser menos del 15 %.
  - Si no, no se entrega.
- **Personajes:** el objetivo es el cuerpo en 3D (three.js o Blender) con la cara calcada como textura que gira con la cabeza. Hasta tenerlo, los pjT 2D llevan siempre idle y giro falso a 3/4.

## 4. Velocidad de cámara medida (06-12-2026)
Medida sobre el fondo y sin el subtítulo, en 11 planos limpios de los piratas, en **tiempo real** (corregido el ×2). Script: `engine_3d/pj99/calco/camshots.py`.
- **deriva**: cuánto se desplaza la imagen, en % del ancho de pantalla por segundo.
- **zoom**: cuánto crece la imagen, en % por segundo (negativo = se aleja).
- **giro**: en grados por segundo.

| Tipo de plano (ejemplo) | Dura | Deriva %/s | Zoom %/s | Giro °/s |
|---|---|---|---|---|
| **Tranquilo**: diálogo, primer plano (capitán, paraguas, marinero) | 1,5–1,8 s | **0,5–2** | **+1 a +2,5** | 0–0,5 |
| **Énfasis**: empuje a la cara (protagonista «watches») | 0,9 s | 5 | **+10** | 3 |
| **Órbita o alejamiento**: grupo, bandera (marineros con el queso, bandera) | 1,3–2 s | **11** | −11 a +4 | **2–9** |
| **Acercamiento a un grupo** (tripulación enemiga) | 1 s | 4 | **+27** | 3,5 |
| **Seguimiento o barrido**: objeto que sale disparado (cañón, queso volando) | 0,7–1 s | **50–80** (picos de 95) | −11 a −20 | 9–10 |

**Nuestro 80** (mismas medidas): deriva de unos 7 %/s, zoom de unos 8 %/s, acercando en el 84 % de los planos, picos de solo 16 %/s y casi sin giro.

**Conclusión:** nuestra cámara no es lenta ni rápida. Es **siempre igual**: el mismo empuje medio en todos los planos. La referencia, en cambio, alterna:
1. Planos de diálogo casi quietos (deriva y zoom de 1–2 %/s; el movimiento lo ponen los personajes).
2. Empujes fuertes de +10 a +27 %/s en el momento clave.
3. Órbitas con giro de 2–9 °/s y alejamientos (el 40 % de los planos se aleja o gira, no solo se acerca).
4. Seguimientos rápidos de 50–95 %/s cuando algo sale disparado, con desenfoque de movimiento.

**Reglas de cámara:**
- Cada plano lleva uno de esos 4 tipos según lo que pase, nunca el mismo tipo en 3 planos seguidos.
- **Diálogo**: cámara casi quieta, 1–2 %/s, y que se muevan los personajes.
- **Momento clave**: empuje de +10 a +25 %/s durante 0,6–1 s.
- **Grupo o decorado**: órbita de 3–8 °/s o alejamiento.
- **Objeto que vuela, explosión o golpe**: seguimiento de 50–90 %/s con desenfoque de movimiento.
- Siempre con aceleración y frenada suaves al empezar y terminar.

## 5. Segunda referencia (canal grande, «celda rosa», dic 2026) — ¿3D o 2D?
**Son 3D.** Pruebas fotograma a fotograma (`pirata_boceto/ref2_preso_andando.jpg`, `ref2_guardia_placaje.jpg`):
- El preso se levanta, anda HACIA la cámara (crece con perspectiva real) y luego DE ESPALDAS: se ve la nuca y el pelo por detrás, sin cara. Imposible con recortes 2D.
- La placa «4417» del pecho se desplaza por el cuerpo al girar → el cuerpo es un volumen que rota.
- Pelo = malla 3D con bultos y sombra propia. Gorra del guardia = volumen con sombra.
- Cara = rasgos 2D pegados a la esfera (al girar se van hacia el borde, de espaldas desaparecen).
- Brazos y piernas = tubos negros finos que se doblan (curvas 3D), manos bolas blancas.
- Contorno negro de grosor constante (casco invertido / línea tipo Freestyle). Luz mate y suave, sin brillos de plástico.
**Cómo se mueven:**
- Animación a 1s: TODOS los fotogramas cambian (diferencia media 2–20 entre fotogramas seguidos, casi nunca 0). Nada de poses fijas.
- Acciones completas con el cuerpo: levantarse del banco, andar con balanceo y rebote, girar, sentarse; el placaje del guardia aplasta caras y arrastra cuerpos.
- Cabezas que se inclinan y se aplastan al chocar (squash), cuerpos que se tuercen con la acción.
- Cámara siempre en movimiento: sigue al personaje, se acerca, fondo desenfocado (profundidad de campo) y desenfoque de movimiento.
- Expresión cambia en cada acción (sorpresa → dientes → chulo) en 1–3 fotogramas.
