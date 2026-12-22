# Ideas y guiones para Archivo Raro
> **Desde el 09-12-2026 el nicho es GUERRAS con la fórmula del 80/82** (ver `SKILL.md` y CONTEXTO.md «NICHO»). Lo de abajo sobre supervivencia/misterio/series es histórico; las fórmulas de gancho, «Verás:» y bucle siguen valiendo.

## Qué funciona en este canal

Historias de supervivencia, misterio y terror suave en segunda o tercera persona, contadas como **reglas o pasos** («Paso uno: si el mar se va, tú también te vas»), con un protagonista con nombre, un detalle visual que se recuerda y un final que corta a negro en el peor momento. Lo que más visitas ha dado: «Desaparecen los adultos» (serie de 5), «Tsunami: Marco y Duque» (serie de 7), «Tu doble en clase», «Mides 2 cm», «El avión vacío», «Un millón en la mochila», «El Hombre de la Estática».

## Dos formatos

| | TikTok (series) | YouTube (vídeos sueltos) |
|---|---|---|
| estructura | partes de una serie, cada una acaba en cliffhanger | historia completa con gancho, giro y final cerrado o inquietante |
| duración | (series ya no se hacen; antes 60–90 s) | **SIEMPRE 61–70 s** (180–200 palabras) (por debajo del minuto YouTube no lo cuenta como vídeo de más de un minuto) |
| portada | etiqueta «PARTE N» | sin parte |

Si el audio se queda corto, `extend_total.py` alarga la última escena sin voz (por ejemplo, la cámara de seguridad congelada con estática). Avísale de cuánto dura.

## Fórmulas de gancho (primera frase, 2–4 s)

- «Si un día… [algo imposible]… tienes X minutos para…»
- «Si en un tsunami te fías de cualquiera… lo pagas muy caro.» (regla + amenaza)
- «Hay una cámara en tu salón que no instalaste.» (dato inquietante en presente)
- «Lo peor de X no es Y… es Z.»
- Pregunta implícita que solo responde el final. El gancho tiene que mencionar el tema de la serie (si es un tsunami, que suene a tsunami).

**Lo que el usuario rechaza como «sin gancho» (12-11-2026):** una primera frase que solo plantea la situación («Un rey ata una cuerda alrededor del planeta», «Un profesor apuesta con su clase…»). El gancho es la IMAGEN MÁS FUERTE de toda la historia, dicha en la primera frase y en presente, con peligro o con algo imposible, que deje una pregunta abierta: «Alguien lleva un año viviendo en tu armario… y tú no lo sabes.» / «Un avión aterriza con el piloto colgando por fuera de la ventana.» / «Un hombre tira una pared de su sótano… y detrás hay una ciudad entera.» Nada de historias que ya circulan mucho por TikTok (la Torre Eiffel ya la había visto).

## Esqueleto de un vídeo (≈15–19 frases)

1. Gancho (1 frase) + promesa (1 frase).
2. Quién y dónde (1–2 frases, con un detalle concreto: edad, hora, objeto).
3. 3–4 **pasos/reglas** útiles o creíbles, cada uno seguido de lo que pasa al aplicarlo.
4. Un giro que cambia lo que el espectador creía.
5. Final: una imagen + una frase corta (si se puede, que enlace con el gancho para que el vídeo haga bucle). En series, cliffhanger; en vídeos sueltos, cierre que deja mal cuerpo.

Las reglas deben ser verdad o sonar a verdad (supervivencia real, psicología, física). Si una regla es dudosa, no la presentes como «truco real».

## Series

- Planifica todas las partes antes de la primera (resumen de 3–5 líneas por parte) y guarda la biblia de la serie: personajes, objetos que llevan, horas, lugares, qué se ha prometido.
- Cada parte empieza donde acabó la anterior (el espectador la acaba de ver) y retoma el tema de la serie en los primeros segundos.
- Cada parte necesita su propia amenaza; si la historia se desvía (ladrones, traiciones…), vuelve al tema central con una alerta, un reloj o una cuenta atrás.
- Cuenta atrás en el HUD (`CFG.hud`) = urgencia gratis.
- **Un solo tema, sin desviarse** (el tsunami bajó de 1,3 M a 1.000 visitas al irse a ladrones y traiciones). Cada parte = una fase del tema con sus reglas.
- **Cada parte se entiende sola**: los primeros 3 s sitúan al que llega nuevo («Día 3 sin luz…»).
- **4–5 partes**, no más, salvo que el usuario pida otra cosa.
- En la parte 1, **avance en el gancho** («El día 1… el día 3… el día 7…»).

## Revisión de lógica (antes de dar el guion)

Pregúntate en cada frase: ¿de dónde sale este objeto? ¿quién lo sabe y cómo? ¿por qué no le ven / no huye / no llama? ¿cuadra la hora con lo dicho antes? Fallos reales que hubo que arreglar:
- La radio «que escucha» estaba en la mochila robada → hubo que inventar una radio de bolsillo.
- El mapa «en la mochila» que les habían vaciado → el mapa va en el bolsillo de la chaqueta.
- «No te fíes de Lucía» sin motivo, siendo una niña → hace falta una razón concreta.
- El agua de la cisterna «limpia» después de decir que el agua de la inundación es veneno.
- Una pintada con una hora que nadie explica → si pones un enigma, que se pueda entender.

Si encuentras un fallo en partes ya publicadas, no propongas resubir: arréglalo en la siguiente parte o con un comentario fijado.

## Formato para ElevenLabs

Voz del usuario: **Eleven v3, «Edoardo – Dark Measured Natural», estabilidad «Natural»**. Él genera el MP3 y te lo pasa.

- Una frase por línea, sin título, sin numeración, dentro de un bloque de código para copiar.
- **Siempre con etiquetas `[...]`** cuando le pases el guion para grabar (el usuario lo recordó el 12-11-2026: «¿No añades []?»). Nunca le des la versión sin etiquetas como guion para ElevenLabs. Etiquetas SIEMPRE al principio de la línea (nunca en mitad), una frase por línea, **2 o 3 etiquetas en todo el guion** (22-12-2026, en el 87 le di primero ninguna y luego 14: «hay que poner los justos necesarios, no tantos»). Fórmula de los últimos (80, 84, 85, 88): `[angry]` en el grito de la 2.ª frase, `[deadpan]` en el remate y, como mucho, `[tense]` justo antes del momento especial.
- **Energía en el gancho**: si va una etiqueta, que sea en la 1.ª o 2.ª frase (`[urgent]`/`[tense]`).
- Etiquetas de emoción **muy pocas** (2–4 en todo el guion), solo en los momentos especiales, al principio de la frase: `[serious] [tense] [urgent] [ominous] [sad] [hopeful]`. **Nada de `[whispers]`** (el usuario no quiere susurros).
- **Curiosidades (voz alegre): catálogo de etiquetas v3** (pedido del usuario: variedad según la situación, no en cada frase):
  - gancho: SIN etiqueta (12-11-2026 el usuario quitó `[excited]` y luego `[curious]`: «pocos, en momentos específicos y que sean ligeros»). Pauta actual: 2–3 etiquetas ligeras en todo el guion (`[sarcastic]` en una pulla, `[deadpan]` en un remate seco, `[deadpan] [slowly]` en la última frase); nada de `[excited]`;
  - remate seco y alargado («Mala… idea»): `[deadpan] [slowly]` en una línea aparte, con puntos suspensivos dentro;
  - humor: `[laughs]`, `[sarcastic]`, `[mischievously]`, `[playful]`;
  - sorpresa: `[surprised]`, `[amazed]`;
  - tensión: `[dramatic]`; giro serio: `[serious]`; resignación: `[sighs]`.
  - Si una etiqueta exagera, quítala y regenera solo esa frase. No alargar letras («maaala»).
- Diálogos entre «comillas españolas».
- Números con letra si se leen («cinco y doce», «veintidós horas»); en los subtítulos van en cifras.
- Longitud: ≈3 palabras por segundo con «Stickmans» (medido: 2,97). **61–70 s ≈ 180–200 palabras**, siempre (regla del usuario, dic-2026; sin series nuevas).

Cuando el usuario pida ideas, da 3 opciones de 2–3 líneas cada una (gancho, giro, final). Cuando elija, escribe el guion. Si pide el resumen, da 5 líneas.

## Fórmula de guion viral (cuenta de referencia del estilo 3D, analizada en nov. 2026)

Son **vídeos sueltos de una parte, de 40–60 s**, cada uno sobre **una curiosidad real**: historia, ciencia, trucos legales o psicología. Encaja con los datos de Metricool: las series pierden apoyo en cada parte. Ejemplos transcritos: la cárcel pintada de rosa, los huecos en las vías del tren, el aceite en el mar para escapar de un pirata, el caballo más lento, el pachinko de Japón, la lanza y el escudo, el sismógrafo de los dragones, el hombre que movía los muebles un centímetro, la sala de destierro de Japón, los ataúdes con campana, el pistolero que nunca desenfundaba primero.

1. **Línea 1 = gancho: un hecho raro contado como acción concreta**, que obliga a preguntarse «¿por qué?». No hay presentación.
   - Acción absurda: «Pintaron una cárcel de rosa.» / «Apostó los ahorros de su vida al caballo más lento.»
   - Contradicción: «El juego es ilegal en Japón. Aun así, hay un salón de juego en casi cada calle.»
   - Pregunta de cada día: «¿Cómo sabe una pastilla dónde te duele?»
   - Paradoja: la lanza que lo atraviesa todo y el escudo que nada atraviesa.
2. **Línea 2: la reacción de los demás.** «Los guardias están encantados.» / «Toda la sala se ríe de él.» / «Toda la corte se echó a reír.» Así nace la tensión del «loco contra todos».
3. **Un número exacto y visual:** 15 minutos, cada 12 metros, un centímetro, 8 dragones, 100 años.
4. **La bisagra «Verás,…» / «Y es que…»**: la explicación real, en una o dos frases.
5. **Meter al espectador:** «Imagina que…», «Ganas un cubo… intentas cambiarlo… el mostrador no te da ni un yen». En segunda persona.
6. **Escalada por pasos:** «La primera noche nadie lo nota… al final de la semana la nevera tapa la puerta…».
7. **Pago final que da la razón al «loco»** y corte justo ahí. Ejemplo: la bola cae, nadie siente nada, se ríen… y días después llega un mensajero: terremoto a 600 km.

**Variante «¿por qué…?» con hipótesis falsas (ref. akiya, @JapanimationCLIPS, 13-11-2026; análisis en `archivoraro_archivo/referencias/ref_akiya_analisis.md`)**
- Gancho de contradicción en 4 palabras («En Japón las casas son gratis»), con la prueba visual en el primer segundo.
- El espectador es el protagonista (stickman azul) en segunda persona, con detalles inquietantes concretos: zapatos en la entrada, calendario de 1998, platos en el fregadero.
- «Pero lo raro es…» + escala.
- Se descartan una a una las explicaciones obvias (¿encantadas? algunas sí, la mayoría no; ¿en mitad de la nada? Tokio tiene cientos de miles).
- «Investigas y das con la historia real»: cadena de causas, una por frase y plano.
- Revelación final.
- **Bucle**: la última frase desemboca en la primera.

**Ritmo**
- 110–150 palabras.
- Frases de 4–10 palabras, una idea por frase. **Cada frase es un plano** (cambio cada 1–2 s) y lo que se dice se ve de forma literal.
- Tono de anécdota contada a un amigo, no de documental. Sin «hoy te voy a contar» y sin despedida.


## Qué TIPO de idea eligen (re-análisis de los vídeos de referencia, 12-11-2026)

**Clave: no cuentan sucesos famosos; explican un MECANISMO** (un sistema oculto, una trampa legal, un truco antiguo, una ley física) usando una mini-historia con un personaje y «tú». Por eso nunca suenan a «ya lo he visto»: el dato puede ser conocido, pero el enfoque no.

Catálogo completo visto en las grabaciones (cada uno en un mundo distinto):
- Sistemas y trampas legales: el pachinko (ilegal pero en cada calle), los rascas/la lotería (premios que acaban en manos de un desconocido tras un mostrador), la «sala de destierro» de las empresas japonesas (no te echan: te aburren hasta que te vas), el cura que te perdona un crimen que aún no has cometido (bulas de la Edad Media).
- Ciencia de cada día: cómo sabe una pastilla dónde te duele; por qué el pistolero que nunca desenfunda primero gana; por qué si te daba una bala de cañón tenías suerte (lo que mataba eran las astillas).
- Inventos antiguos e ingeniosos: el sismógrafo de los dragones, los ataúdes con campana (miedo a que te entierren vivo), el aceite en el mar para escapar de un pirata.
- Psicología: el hombre que entraba cada noche y movía todos los muebles un centímetro.
- Lógica: la lanza que lo atraviesa todo contra el escudo que nada atraviesa.
- Ficción con misterio: el botón que nadie puede pulsar.

**Moldes de gancho que usan** (siempre sobre algo que el espectador cree entender, nunca «en 1990 un hombre…»):
1. Contradicción: «El juego es ilegal en Japón. Aun así, hay un salón en cada calle.»
2. Regla absurda: «El pistolero más rápido del Oeste tenía una regla: nunca desenfundar primero.» / «Hay un botón en mitad del pueblo y nadie puede pulsarlo.»
3. Dato al revés: «Si a tu barco le daba una bala de cañón, eras de los afortunados.» / «Un cura te perdonaba un crimen que aún no habías cometido.»
4. Pregunta de cada día: «¿Cómo sabe una pastilla dónde te duele?»

**Visual:** cada vídeo en un mundo distinto y muy reconocible (Japón con neones, mercado medieval, barco pirata, corte china, casa de barrio, oficina japonesa, cementerio, Oeste). Los datos se explican con **carteles DENTRO del mundo** (marcador «AÑOS EN GUERRA 105», el documento «Perdón… por un crimen… la semana que viene», «CAREER DEVELOPMENT ROOM», «PRIZE COUNTER»), nunca con recuadros encima de la imagen.

**Error mío detectado:** proponer sucesos («el cocinero que sobrevivió 3 días», «el hombre que vendió la Torre Eiffel») o ganchos que solo plantean. Lo que funciona es «hay un sistema/regla/hecho que parece absurdo → te meto dentro → te explico el mecanismo con algo de tu vida diaria → remate».

## «Imaginación y locura» (lo que el usuario echa de menos, 12-11-2026)

Rechazó ideas correctas pero «sin el toque de imaginación y locura». No basta con contar un hecho real con gancho: hay que **inventar una situación absurda y visual** (una abuela invencible, un pirata con cofres, un plátano que se desmaya en una plaza, una cárcel sin guardias, el foso con fluido no newtoniano) cuyo **remate sea un dato real**. Personajes con mote, escalada cómica, el espectador dentro, y la ciencia/psicología como sorpresa final. Si la idea se puede contar igual en un documental, no vale. Y **variedad de mundos** (laboratorio, corte, circo, bar, boda, pueblo…): no todo castillos y batallas (el usuario: «te estás centrando solo en lo del castillo»). Lo que tenía el foso: un fenómeno real MUY VISUAL que se ve y sorprende (correr sobre un líquido), no un estudio de psicología ni un acertijo.

## Historias inventadas (pedido del usuario, 12-11-2026)
Cuando pide «historias inventadas, sin datos científicos»: ficción pura como «El botón». Regla rara del mundo («está prohibido estornudar», «una máquina que te da lo que vas a necesitar»), protagonista con nombre, escalada en pasos y un giro final que hace bucle o deja mal cuerpo. No hace falta comprobar datos (no los hay), pero sí la lógica interna.

**Registro de tandas rechazadas (12-11-2026), para no repetir el mismo tipo:** sucesos reales famosos (Okene, Mona Lisa, Torre Eiffel…), datos explicados con escenas tipo «un rey ata una cuerda» (sin gancho), mecanismos tipo documental (cola del súper, palomitas…), estudios/acertijos (piedra-papel-tijera, Monty Hall, guardias), trucos de batalla (solo castillos), fenómenos científicos visuales (rana que flota, gota de Rupert…) y fábulas inventadas (calcetines, máquina, tortuga, setas, cola, reflejo): todas rechazadas («vaya mierda»). La única que trabajó con interés fue la del impuesto del pis en Roma. Antes de otra tanda, CALIBRAR con ejemplos que le gusten al usuario.

## Cómo suenan de verdad (transcripción palabra a palabra de la cuenta de referencia, 11-11-2026)

Frases reales, tal cual: «Gambling is illegal in Japan. Yet there's a gambling hall on almost every street. Inside, thousands of machines flashing and screaming while people carry out buckets full of steel balls. Police stroll right past the door, but nobody ever gets arrested. So you win yourself a bucket, try to cash it in. But the counter won't give you a single yen…» · «How do painkillers know where the pain is? You swallow one for a headache, and then what? Does it pull out a little map?» · «A man snuck into a family's house every night and moved every single thing one inch to the left. The first night nobody notices, because who measures their couch? By the end of the week, the fridge is blocking the back door, and dad is pretty sure he's losing his mind.» · «He put a bronze ball in a dragon's mouth and told the emperor: if this ever falls out, run. The whole court burst out laughing.» · «If your ship got hit by a cannonball, you'd actually be one of the lucky ones.»

**El usuario dijo de un guion mío: «es muy IA».** Reglas para que no lo parezca:
- Frases **normales, enteras y con detalle físico concreto** (cubos de bolas de acero, la nevera tapando la puerta), no fragmentos sueltos tipo «Raya blanca. Raya negra.».
- **Humor seco y sarcástico** dentro de la frase («¿y qué hace, saca un mapita?», «porque ¿quién mide su sofá?»). Nada de exclamaciones gritadas ni frases entre comillas tipo «¡Se ha vuelto loco!».
- **Prohibido:** tríos efectistas («Sin venenos. Solo pintura.»), moralejas finales («y ya nadie se ríe»), metáforas de redacción («viven en guerra»), «imagina» + adjetivos, puntos suspensivos en cada frase.
- Bisagra natural: «Resulta que…» / «Y es que…» (equivale a su «You see,»). La segunda persona se usa para meter al espectador en la acción («ganas un cubo, vas a cambiarlo…»).
- El dato remate va seco al final, sin explicarlo de más.
- **Palabras de todos los días, nada de vocabulario de libro de historia** (el usuario no sabía qué es una «letrina» ni una «toga»): baños públicos, ropa, cubos, bañera, lavandería. Si un término es imprescindible, explícalo con la imagen y una palabra normal.
- **Nunca empezar con una fecha** («En 1943, …»): la frase 1 empieza por el protagonista y su acción («Un científico metió tres palomas…»). La fecha, si hace falta, va en la frase 2 o más tarde (pedido del usuario, 12-11-2026).


### Dos guiones COMPLETOS de la referencia (transcritos palabra a palabra, 12-11-2026)

**El pistolero (57 s, curiosidad):** «The fastest gun in the West had one rule. Never draw first. Imagine you're standing in the street at noon, staring down a guy everyone calls Slow Eddie. His hands are at his sides. He hasn't even looked at his gun. He just nods at you and says, "After you." So you grab your gun faster than you've ever moved in your life, yet you're face down in the dirt before it clears the holster. How is that possible? Eddie isn't even fast. He'd lose a race to the saloon against a guy carrying two beers. But men ride in from three states away to duel him, and every one of them goes down the exact same way. The only weird thing anyone ever notices is that Eddie never looks at your face. He just stares at your hand. You see, think about the last time your phone slid off a table. You caught it before you even realized it was falling, because you never decided to catch it. Your body just did. But when you went for your gun, you had to decide the exact moment to draw. That tiny decision slowed your hand down. Eddie never decides anything. He just waits for your hand to twitch and lets his body react on its own.»

**El botón (66 s, ficción):** «There's a button in the middle of town and nobody's allowed to press it. […] two guards who never take their eyes off it. […] At night, a glow comes from the other side. And every year it gets a little dimmer. But Gary's always noticed two weird things. Under the glass, there are 47 tiny scratches nobody can explain. […] So when his friends bet him five bucks he won't press it, he can't say no. At three in the morning, the guards swap shifts and he's got about 30 seconds. […] Around the button, there are 48 scratches. Then his mom steps out of the crowd and says, "Nobody touches this. We'll build a town right here."»

**Lo que hay que copiar de ellos:**
1. **El protagonista tiene nombre o mote** (Slow Eddie, Gary) y una manía visible (Eddie mastica una paja y nunca mira a la cara).
2. **El espectador es el rival**: «Imagina que estás en la calle… frente a Eddie». Le pasa a él lo malo.
3. **Detalle cómico concreto** para exagerar: «perdería una carrera hasta el saloon contra uno que lleva dos cervezas».
4. **El héroe habla poco y tranquilo** («After you.»). Los diálogos son una frase corta, seca; nada de gritos.
5. **Bisagra con pregunta**: «¿Cómo es posible?» y luego **«Verás, piensa en la última vez que…» + algo de la vida diaria del espectador** (el móvil que se cae de la mesa). La ciencia se explica con esa comparación, no con datos de documental.
6. **Final**: o termina justo en la explicación, con frase rotunda, o con **una frase de diálogo que da la vuelta** (la madre). Sin moraleja ni epílogo.
7. Números exactos y redondos para la imagen: 47 arañazos, 30 segundos, tres estados, cinco pavos.
8. Visual: primer plano con acción (una bala volando a cámara lenta), caídas cómicas a cámara lenta en la tierra, primerísimos planos de manos y objetos, vista aérea que se abre para mostrar el sitio entero.

## Frase de gancho estilo «fusil curvo / queso / barco cebra / cárcel rosa» (usuario, 06-12-2026)
Como la referencia: «Dobló el cañón de un fusil nuevecito… hasta que apuntó al suelo.»
- Empieza **en mitad de la acción absurda**, en pasado y en tercera persona: «Este soldado…», «Este general…», «Este capitán…» o directamente el verbo («Dobló…», «Pintó…»).
- **Sin fecha, sin país, sin nombre y sin explicar**: solo la imagen ilógica. Puntos suspensivos y un remate que la hace más absurda.
- La 2.ª frase es **la reacción**: alguien le grita o se ríe y dice por qué es una locura (con el peligro concreto). La explicación llega al final.

## Análisis de los 4 guiones de referencia (fusil curvo, barco cebra, queso-cañón, cárcel rosa) — 06-12-2026
Transcripciones en `archivoraro_archivo/referencias/guiones_ref_dic/`. Son 200–230 palabras cada uno (≈ 60–75 s a velocidad normal; los vídeos que pasó el usuario iban acelerados).
1. **Gancho = el acto absurdo en una frase**, en pasado, «Él/Ellos», sin nombre ni fecha: «He painted a warship in crazy zebra stripes», «He loaded his cannon with cheese», «They painted the jail cell pink».
2. **El peligro en la misma frase o en la siguiente**, con un dato concreto: «right in the middle of a war», «while subs sink 20 ships a week», «enemy warships coming straight for his ship».
3. **Burla con chiste de un superior**: «Are we going to war? To the circus», «Are we fighting them or making them a sandwich?», «Barbie's gonna love it in here».
4. **El protagonista no discute**: no levanta la vista y suelta una frase corta y misteriosa: «They'll see us, they just won't understand us», «I'm not gonna lean», «One drop of water gets in there and we're all dead».
5. **«Y se pone más raro»** («But it gets weirder»): 2–3 detalles absurdos más, muy concretos (el queso más viejo, la caja que nadie puede tocar, una pinta de rojo exacta, el cronómetro de 15 minutos). Cada uno tiene su explicación al final (pistola de Chéjov).
6. **Mote o burla de los compañeros**: «Zebra Boy», «Jazz Ship», el marinero al que le da un manotazo.
7. **El punto de vista del enemigo**: «the gunner is having the easiest day of his war», el capitán del submarino mirando por el periscopio.
8. **Tensión**: todos le gritan que dispare y él espera; o el detalle cotidiano de un preso enorme riéndose de las paredes.
9. **Resultado en una acción**: el disparo, el torpedo que pasa de largo, el guardia flaco que gana el pulso.
10. **«Verás:»** («You see,») + **una comparación de andar por casa**: el cañón es una manguera; atrapar una mosca que hace zigzag; el queso seco es como una piedra. Una o dos frases, no más.
11. **Remate con escala o giro**: «más de 4.000 barcos pintados… y nadie volvió a llamarlo circo»; la cárcel rosa: «solo funciona 15 minutos; si te pasas, hace lo contrario».
12. **Bucle** en las referencias (la última frase se corta y enlaza con la primera). **El usuario NO lo quiere: la frase del gancho va entera al principio y sin bucle**, como en el 80 y el 82.
13. **Estilo**: presente narrativo después del gancho, frases cortas, mucho diálogo directo, cifras exactas, cero fechas y cero lecciones de historia. Lo real se queda en el mecanismo; los personajes y las anécdotas son fábula.
