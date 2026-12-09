# Animación fluida (obligatoria en TODOS los vídeos)

La retención depende de que los personajes entretengan. Un personaje rígido o robótico echa al espectador. Esto nace de la escena del queso (dic. 2026), que el usuario dio por mala: «todo rígido, robótico, sin fluidez; las piernas no se doblan; la cámara tosca; la cara sin boca; la sorpresa parece triste; el queso poco realista».

## Herramientas (en `engine_3d/pjT/`)

Es la copia buena del motor de personajes del boceto: `pjt.js`, `cuerpos.js`, `caras_calco.js`, `acting.js`, `models*.js` y `pirata2d.js`. Se usan **siempre los personajes aprobados** (normal, gordo, flaco, bajito, pera y fortachón), dibujados en 2D encima del 3D.

### Piernas articuladas: `o.legIK`

```js
legIK: { hip:[dx,dy], L:[dx,dy], R:[dx,dy], rotL, rotR, knee:'out'|'L'|'R' }
```

- `hip`: mueve la cadera, y con ella el cuerpo. `dy > 0` agacha.
- `kneeOut`: cuánto se abren las rodillas. **Para agacharse usa la pose B de `prueba_agachado.png`, elegida por el usuario: `hip:[0,170]`, pies a ±70, `kneeOut:.55`, `rotL:-10`, `rotR:10`, y brazos `[280,60]`.** Con la rodilla abierta del todo sale una «O» de rana que el usuario rechazó.
- `L` y `R`: mueven cada pie respecto a su sitio. `dy < 0` lo levanta.
- `rotL` y `rotR`: giran cada zapato.
- `knee`: hacia dónde dobla la rodilla.

La rodilla sale por IK y la pierna es una manguera curva. El cuerpo sigue a la cadera y al `lean`, con los pies plantados. **Nunca más piernas rectas fijas** en una escena con movimiento. Las pruebas están en `prueba_piernas_caras.png` y `prueba_salto.png`.

### `mov.js` (`window.MOV`)

- `MOV.keys([[t, valor, 'curva'], …], t)`: poses entre claves. Las curvas son `inOut`, `out`, `in`, `back` (se pasa y vuelve) y `elastic`. Interpola números, arrays y objetos (`legIK`, `pose`, …).
- `MOV.spring(t, t0, amp, f, damp)`: follow-through. La cabeza, los brazos, el pelo y la ropa llegan TARDE y rebotan tras cada golpe.
- `MOV.noise(t, seed)`: balanceo vivo y no periódico, en lugar de sumar senos que se notan repetidos.
- `MOV.jump(t, {t0, tj, tl}, {flip:-360})`: salto o mortal completo.
  - **Anticipación**: baja la cadera, los brazos van atrás y la cabeza baja.
  - **Impulso**: se estira.
  - **Aire**: hace la **bolita** con las rodillas recogidas y gira. Devuelve `u` para la trayectoria y `spin`.
  - **Aterrizaje**: amortigua con las rodillas, rebota y se recupera con exceso.
  - En el aire, gira alrededor del centro del cuerpo (pivote 595,1450). Lleva sombra en el suelo aparte, que se encoge cuanto más alto está.
- `MOV.balance(t, {amp, seed, extra})`: equilibrio sobre algo que rueda o se mueve. La cadera se desplaza y los pies dan pasitos de corrección (uno se levanta). Los brazos compensan y la cabeza va a la contra con retraso.
- `MOV.walk(ph, amp)`: andar con rodillas. Sustituye al `walk` rígido.
- `MOV.camPath({t0, t1, pos:[…], look:[…], fov:[a,b], ease})`: cámara por spline Catmull-Rom con curva de tiempo. `MOV.follow(prev, objetivo, k)` hace una cámara que persigue con retraso.

## Reglas de movimiento

1. **Cada fotograma cambia** (animación a unos). Nada quieto: hasta el que escucha respira, parpadea y mueve el peso.
2. **Las 4 fases en toda acción**: anticipación, acción, follow-through y asentamiento. Sin anticipación el salto parece teletransporte. Sin asentamiento parece un robot.
3. **Arcos**: las manos, la cabeza y el centro de masas se mueven en curva, nunca en línea recta.
4. **Solapamiento**: cadera primero, luego tronco, luego cabeza y brazos (con `spring` o la misma curva retrasada 0,08–0,15 s).
5. **Squash y stretch** con las piernas: agachado = cadera baja y rodillas fuera; impulso = todo estirado; aterrizaje = rodillas dobladas que amortiguan.
6. **Pies vivos**: cuando el personaje está de pie y se inclina, mueve la cadera con `legIK.hip` y los pies se quedan plantados. Sobre algo que se mueve, los pies corrigen.
7. **Exageración de dibujo animado**: poses claras y legibles en silueta. Si con el sonido quitado no se entiende la pose, no vale.

## Cámara

- Un plano es **un camino suave** (`MOV.camPath`): nada de órbitas que cambian de dirección a tirones. Los cambios bruscos se hacen con un vuelo o barrido rápido con desenfoque (máximo 2 cortes en todo el vídeo).
- Los **ángulos, de la referencia**: cámara baja y cerca, con contrapicado en saltos y momentos épicos. Primer plano de la cara en las reacciones. Plano general solo para situar, 1–2 s.
- En la acción rápida, la cámara persigue con retraso (`MOV.follow`) y un poco de temblor en el golpe. **Nunca cortes a un personaje en el borde** en el momento clave: compruébalo en la hoja.

## Caras

- `k_decidido` **no tiene boca**: usa **`k_decidido2`**.
- Para sorpresa usa **`k_sorpresa2`** (cejas altas y arqueadas, boca en O). La vieja `k_sorpresa` parece triste.
- Antes de usar una cara por primera vez en un personaje, mírala de cerca en una prueba.
- Cambia de cara en cada momento de la historia y parpadea cada 2–4 s (`k_paz` 0,1 s).

## Objetos y decorado 3D (el queso enseñó esto)

- **Nada de primitivas lisas**: corteza o superficie con textura y desgaste, bordes biselados y detalles (agujeros en la cara de corte, etiquetas, golpes).
- **Peso al moverse**: lo que rueda bambolea y da botecitos con los baches, y frena y acelera con inercia. Lo que cae rebota y se asienta.
- Partículas en los contactos: polvo, virutas, salpicaduras.

## Antes de entregar una escena de acción

1. Haz una **hoja de las poses clave al lado de la referencia**. Si la referencia se ve más viva, no está terminado.
2. Mira 12–16 fotogramas seguidos de la acción principal, no sueltos. Busca rigidez: miembros que no cambian, piernas rectas o cuerpo de una pieza.
3. Revisa que no haya caras sin boca ni expresiones que digan lo contrario de lo que pasa.
4. Comprueba que nadie importante quede cortado en el borde y que la cámara no dé tirones.
