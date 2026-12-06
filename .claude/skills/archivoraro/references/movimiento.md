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
- **Prohibido un plano con la cámara fija.** Mínimo empuje lento y deriva lateral con paralaje. Entre tiempos, barrido o corte con desenfoque de movimiento.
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
