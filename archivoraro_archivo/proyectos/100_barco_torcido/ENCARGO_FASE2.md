# Vídeo 100 · FASE 2: animación y sonido (del director, tras mirar los bocetos)
Los bocetos valen: buen trabajo. Ahora el vídeo ENTERO SIN VOZ con subtítulos y sonido, listo para el render. Valen `BRIEF2.md` (entregas), `BRIEF_MOV.md` (movimiento con peso, `cuerpo_v1.js`) y la ficha. Lee también `.claude/agents/sonidista.md`.

## Corrige primero
1. **01 gancho:** el fogonazo tapa el acorazado: boquete más grande, barco entero reconocible con sus cañones apuntándonos, y el fogonazo en la boca de los cañones, más pequeño. El chorro tiene que SALIR de algo: una tubería con su boca abierta al lado de la rueda, a la vista. La mano derecha, agarrada al aro.
2. **03/11 la raya:** pintada por encima del zócalo y la moldura, seguida de arriba abajo. En el 11, cámara de frente y MUY cerca de lámpara y raya: el hueco entre el borde de la lámpara y la raya se lee en un móvil (un dedo → medio dedo → toca), y el dedo del capitán midiendo el hueco. Los ojos del capitán pueden ir a un lado, sin tapar.
3. **Enemigo:** fuera la estrella de la gorra (nada que recuerde a un ejército real): un ancla negra o un galón liso.
4. **05-07:** que resbalen cosas cada vez más grandes: taza, sillas, olla, cama, piano. Cada marinero que llega a la barandilla hunde el barco un poco más, y se nota.
5. **09b:** el vecino leyendo su periódico hasta que le cae el agua; el periódico se deshace.
6. **13:** camarero más adentro; mesa partida en dos y agujero más limpio y hondo; las astillas, menos.
7. **14:** el capitán cuelga de verdad del pomo con las dos manos y las piernas al aire; la gorra, lejos de la viga; rueda rota en primer plano.
8. **Bandera** entera o fuera de cuadro.

## Retención: lo que decide este vídeo
- **0-3 s:** en el fotograma 0 ya está todo en marcha (rueda girando, chorro, fogonazo). 0,5 s: el proyectil llega silbando; 1,2 s: revienta el agua al lado, el barco da un bandazo, todo salta, y él sigue girando. Nada de entradas lentas.
- **Lista de sucesos antes de programar:** algo NUEVO cada 1-1,5 s, y en cada frase una sorpresa que no esté en el texto (el pocillo que vuelve solo, la bota que flota, el cocinero que salva la sopa…). Apúntala en `three/SUCESOS100.md`.
- La inclinación solo crece, con golpes y crujidos, nunca un giro uniforme; después de cada golpe todo resbala y todos se recolocan.
- La lámpara sale en pantalla al menos 5 veces, siempre más cerca de la raya.
- Personajes GRANDES: los planos lejanos, 2 s como mucho. En los bocetos 03, 04 y 05 están algo pequeños: acércate.
- Cámara: una curva continua, atraviesa los pisos; máximo 2 cortes (el «Verás»). La ida y vuelta al acorazado, volando.
- **Momento especial, 4 s:** silencio → la lámpara toca → fogonazo que aplasta el mar → cámara montada en la bala, cruza una nube, arriba un instante sin peso y sin sonido, y picado cada vez más rápido hasta la taza. La cara del capitán enemigo dejando de masticar, bien visible 0,5 s antes. Después: agujero, un segundo de silencio, mira dentro… y ¡BUM!
## Sonido
Crujidos de madera y hierro que crecen con la inclinación, agua, notas sueltas del piano que rueda, porcelana del enemigo; silencio de verdad antes del disparo. Música por debajo, de tensión con humor. Mide el volumen.
## Comprueba tú, dos pasadas
Hojas cada 0,5 s de todo el vídeo, y tiras de fotogramas seguidos en cada acción rápida, viaje de cámara y momento especial. `efectos_ok.js`, `tirones.js`, `giros.js`, `pistas100.py`. Pies y manos pegados al barco mientras gira. Nadie tapado, cortado ni a medio aparecer. Subtítulo nunca sobre los ojos.
Hasta 3 navegadores. Comandos de menos de 2 minutos o en segundo plano. SIN render entero, SIN git.
## Informe (máximo 300 palabras)
Duración, segundos de los cortes y del momento especial, órdenes exactas de render y montaje, volumen medido y puntos flojos reales.
## AÑADIDO 26-12 (queja del usuario al ver los bocetos: «los ojos los estás haciendo mal, ¿no?»). MANDA sobre lo anterior
El director ya ha rehecho las caras: `personajes_v2/ojos_v6.js` (cejas y ojos en espejo, centrados; bocas limpias). Está puesto en `comp100.html`, en `poner.py`, y el monóculo y `ojos100.js` ajustados. NO deshagas nada de eso ni toques las caras.
- Cabeza ladeada 8° como mucho respecto a la VERTICAL del mundo (no del barco), salvo un instante en un golpe: si no, los ojos parecen torcidos.
- Capitán y vecino (bigote): no uses `k_carcajada`. Enemigo (monóculo): solo `k_contento`, `k_chulo`, `k_sorpresa`, `k_miedo`, `k_triste`, `k_orgullo`.
- Nada delante de los ojos ni de las cejas. Antes de avisar, mira ampliada la cara de cada personaje en 20 momentos repartidos del vídeo.
- 26-12 (2): el usuario: «el problema no es el bigote, son los ojos y la boca, que son como muy pequeños». El director ha AGRANDADO ojos, pupilas y bocas de todas las caras (`ojos_v6.js`, `pj_v4.js`, `ojos100.js`, `reparto100_v3.js`, `chars100_2d.js`; ya en el taller). No reduzcas nunca una cara. Si algún plano deja una cara de quien habla o reacciona por debajo de ~190 px de ancho de cabeza, acerca la cámara. Borra los `.h` y las pruebas pintadas antes del cambio.
