# 107 · LOS BARROTES
**Estado (29-12-2026, 02:45 UTC): PINTÁNDOSE ENTERO.** Voz ajustada (68,8 s), animación cerrada (69,1 s, 2.073 fotogramas, 2 cortes), sonido hecho (`audio107.py`, −15 LUFS, sin escuchar), portada sin rótulo (`portada/portada_107.jpg`) y textos (`textos/publicar_107_barrotes.txt`) terminados. Falta: revisión, comprobador, montaje y entrega. Si la sesión se corta: `cd three; bash sync.sh TALLER; bash monta_todo.sh TALLER` lo rehace todo (render ≈40 min con 4 navegadores). Reparto y cárcel enviados al usuario, sin respuesta: se siguió sin esperar, como pidió.
Guion, lo que se ve frase a frase, momento especial y lógica: `archivoraro_archivo/textos/guion_107_barrotes.txt`.

## Qué ha pedido
«Haz un mensaje para otro chat que le doy el audio y monte el vídeo.» → Se hace entero, sin parar a esperar un «sí» a los bocetos: se le manda un fotograma de los personajes y el escenario en cuanto lo haya (para que pueda corregir) y se sigue. Le molesta que se tarde: avances cortos.

## Por dónde empezar
1. Guardar el MP3 en `audio/voz107_original.mp3` y sacar los tiempos de cada palabra ANTES de animar: con la voz primero, las escenas nacen a su ritmo. Si el texto grabado no coincide con el guion, manda lo que dice la voz.
2. Copiar `../106_puerta_pintada/three` a `three/` y cambiar 106 por 107. Es el mismo motor (three.js + personajes 2D + Python) y ya trae la voz con sus pausas (`voz106.py`), el sonido (`audio106.py`), el montaje (`montar106.sh`) y `monta_todo.sh`, que repinta solo lo que cambia, monta y pasa el comprobador. Ver también la FICHA y `REVISION_CON_VOZ.txt` del 106.
3. Decorado nuevo: pasillo con varias celdas y REJA de barrotes (cada barrote, una pieza suelta que se pueda agrietar y partir), despacho del alcaide con sartén, y puerta de hierro de la calle. No reutilizar la celda de la puerta verde.
4. Personajes nuevos: preso, guardia viejo, dos guardias guasones, alcaide de traje blanco impecable y la gallina. El usuario no quiere repetir los del vídeo anterior.

## Lo que decide si se entiende
- La raya de pintura en la espalda del guardia, grande y de espaldas a cámara.
- Las tres veces que alguien va a tocar la reja: el guardia (se mancha), el alcaide (lo paran), el preso (la parte).
- Los barrotes rotos son HUECOS por dentro: solo cáscara de pintura.
- Al escapar caen tres barrotes y el resto sigue en pie, porque el alcaide agarra la reja a la mañana siguiente.
- La gallina sale en el juicio, en el despacho y al final: siempre la misma y fácil de reconocer.

## Lecciones del 106 que ahorran tiempo
- Si se toca un JS de dibujo se repinta TODO (unos 20 min); si solo cambia el Python, solo los fotogramas afectados. Dejar cerrado el dibujo antes del render entero.
- Un solo render a la vez con 4 navegadores. Comprobar con tiras (`tira.sh`) antes de pintar entero.
- Herramienta delante de la cara: el pincel no puede cruzarla (se corrige alejando al personaje del trazo).
- Mirar que nadie quede cortado por el borde cuando entra otro personaje.
- Lo que cae delante de alguien le tapa las piernas: mirar el orden al caer los barrotes.
- El objeto que se lleva en la mano, del mismo tamaño que en el suelo.
- Aviso «tuctuctuc» del comprobador: mirar si sale con la voz sola o el fondo solo; si no, es falsa alarma.

## Entrega
`_VER`, `_SUBIR` y completo, clip del momento especial, portada, título, descripción de YouTube, etiquetas, TikTok y comentario para fijar. Título: **Pintó los barrotes de su celda… y nadie volvió a tocarlos**. No publicarlo justo después del 106 (cárcel y pintura los dos).

## Diseño decidido por el director (29-12-2026; el usuario aún no lo ha visto)
- **Pintura = minio rojo anaranjado** (la imprimación de verdad para hierro). Es el color fuerte del vídeo y casi solo lo llevan la reja, los botes y las rayas. Pasillo frío: zócalo verde azulado gastado y pared clara; nada de la piedra beige del 106.
- **Preso:** uniforme crema con rayas verticales del MISMO rojo; por eso las rayas en la espalda del guardia se leen como «parece un preso». Guardias de uniforme claro caqui verdoso, para que la raya cante.
- **Guardia viejo:** capa (de ahí sale la gallina), farol, manojo de llaves. **Alcaide:** alto y ancho, traje y sombrero blancos impecables. **Gallina:** un rasgo fijo que se reconozca de lejos.
- Logo del canal en la etiqueta del bote de pintura.

Original en el que se basa: https://www.youtube.com/shorts/8S33JTpQq24 (Decktales1). Ponerlo en la entrega. 29-12: se le pasó el primer montaje antes del comprobador, a petición suya; sin opinión todavía.

## ESTADO: 107 MONTADO; enviado el vídeo de ver (29-12-2026). FALTA QUE EL USUARIO DECIDA qué se arregla, y mandarle _SUBIR, completo, clip, portada y textos
- Pidió: «pásame los errores que detecte el comprobador y yo decido si lo arreglas o no». NO tocar nada hasta que conteste.
- Error pendiente de su decisión: 21,80 s (f 653→654), el preso pasa de pie a agachado en un fotograma (`ag` en `f6_preso`; se arregla con `hunde()`).
- Comprobador del vídeo: 0 errores técnicos; aparte, solo queda la lista a mano (22 puntos sin marcar, con su motivo, en REVISION_CON_VOZ.txt). Nadie ha escuchado el sonido ni visto el vídeo en movimiento.
- Detalles que se dejaron (se le han dicho; no tocar sin que lo pida): 29,1-30,1 al viejo se le ve primero solo el brazo; 47,95 anochece deprisa; 3,2-4,9 guardia pequeño; 56,4 las llaves no apuntan a la cerradura.
- `encima(..., cod=.9)` = delante solo del codo a la mano; `hunde()` = seguir agachado al echar a andar. `pistas107.py` ya no cuenta como personajes las capas de brazos (`soloB`).
- El completo (110 MB) no cabe en GitHub: se rehace con `three/` (render + montar107.sh).
