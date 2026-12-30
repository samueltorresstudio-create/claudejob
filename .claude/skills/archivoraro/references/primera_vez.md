# Hacerlo bien A LA PRIMERA (obligatorio en todos los vídeos desde el 80)

Lo pidió el usuario el 29-11-2026, tras el 79: «El vídeo final ha quedado bien, pero lo que me molesta es que tengo que corregirte un montón de cosas. Lo que quiero es que lo hagas a la primera en cada vídeo».

En el 79 hicieron falta cinco rondas de correcciones. Todo lo que señaló el usuario se podía haber visto antes. Este documento manda sobre cualquier otra regla que lo contradiga.

**Regla de oro:** el usuario **no es el revisor**. Si un fallo puede encontrarlo él con mirar el vídeo una vez, tenía que haberlo encontrado yo antes.

## 0. Arranque
- Crea el proyecto con `bash <skill>/scripts/new_v2.sh <proyecto>`. Así se usa el **método v2 del 79**, que es el aprobado:
  - decorados de Blender;
  - personajes pjT en 2D con `acting.js`;
  - cámara calculada desde los personajes;
  - fuentes dentro del proyecto;
  - auditor incluido.
- Antes de la lista de planos, relee estos archivos:
  - `lessons.md`, entero;
  - `reglas_75.md` (su §5 de cortes queda sustituido por §6 de este documento: máximo 2 cortes);
  - el apartado del 79 de este documento.

## 1. Plan plano a plano (antes de programar nada)
Para cada plano (≈ 3,5 s, unos 28 en 70 s), una fila con:
1. **Qué ve alguien que lo mira sin sonido.** Lo que dice el guion tiene que pasar en pantalla. Nada de textos, nubes ni bocadillos para contar ideas.
2. **Qué cambia a mitad de plano.** Un gesto, un objeto que se mueve, una cara nueva o un efecto. Si en 3,5 s no cambia nada, el plano «pierde el interés» y se rehace en el plan.
3. **Sujeto y encuadre:**
   - el protagonista va en plano medio (PM);
   - los secundarios llevan al menos la cabeza dentro;
   - quién va delante y quién detrás. Nadie tapa la cara de nadie.
4. **Sitio y fondo:** qué detalles se ven detrás. Ningún plano puede ser más pobre que los demás.
5. **Objetos y efectos con su forma real:**
   - el pienso son gránulos que caen en chorro y hacen montón;
   - la leche es un chorro fino y un cubo;
   - nunca «bolas» o manchas que representen algo.

Los 4 revisores Sonnet (luces, cámara, personajes y escenarios, lógica y bugs) revisan el plan. Se corrige todo lo que marquen como BLOQUEA.

## 2. Diseño: lo que el usuario ya rechazó NO se vuelve a probar
- La vaca en 3D se rechazó: se usa **siempre `vaca2d`**.
- Las nubes y los bocadillos de pensamiento se quitaron.
- Personajes rehechos con otro cuerpo, rubor rosa y cabezas que no sean redondas: no.
- Humo hecho con esferas («bolas que flotan»): no. Se hace con partículas 2D o no se pone.
- Lengua dibujada a parte: no. Si come, que mastique con la boca.
- Animales con cara rara («la vaca es rarísima»): solo se usan las caras ya aprobadas en `hoja_poses`.
- Cualquier forma nueva (cara, animal, objeto clave) va primero a una hoja de bocetos, y la reviso con los ojos del usuario.

## 3. Bocetos (dentro del 3D) y aprobación del usuario
- Haz una tira con las 3–4 fotos clave de cada plano.
- Pásala por `node auditar.js`, que también saca la `hoja.jpg`.
- Los 4 revisores la revisan.
- Solo después se le enseña al usuario.

## 4. Auditoría automática: 0 BLOQUEA o no se sigue
`node auditar.js` (o `node auditar.js p09` para una escena) comprueba cada 0,1 s:

| fallo que el usuario encontró en el 79 | comprobación |
|---|---|
| «las vacas se cortan» (s. 37) | cuerpo de cualquier personaje cortado por un lado → BLOQUEA (AVISO si es de fondo) |
| «el vecino tapa al granjero» (s. 38) | un personaje más cerca de cámara tapa más del 30 % de la cara de otro |
| «el fondo se queda en negro» (s. 20) | foto de cada plano: más del 6 % en negro (cámara dentro de una pared) |
| «se queda la cámara en la vaca demasiado tiempo» (s. 53) | plano de más de 4 s sin cortar |
| cámara quieta | más de 1 s sin moverse |
| cabezas y manos cortadas, cara bajo el subtítulo | cabeza o mano fuera de cuadro; cara en la franja 1250–1480 |
| «añade detalles al fondo» | AVISO si la mitad de arriba es lisa en más del 45 % |
| errores JS | cualquier `PAGE ERROR` o excepción en una escena |

- Si un personaje entra o sale del plano a propósito, o es un primer plano de manos, se marca con `parcial: true`. Así solo da AVISO.
- **Los AVISO también se miran**, uno a uno, en la foto.

## 5. Revisión a ojo (la que hacía el usuario)
Abre `auditoria/hoja.jpg` (una foto por plano) y, para cada plano, responde por escrito en `revision.md`:
1. ¿Se entiende sin sonido lo que dice la voz en ese momento?
2. ¿Hay algo raro, deforme o a medias? Por ejemplo, cara rara, leche rara u objeto flotando.
3. ¿El fondo tiene tantos detalles como el plano más rico?
4. ¿El objeto de la acción se reconoce por su forma real?
5. ¿Pasa algo nuevo a mitad de plano?
6. Compárala con las referencias (naranjas, caballos): ¿está a la altura o «es muy malo comparado con esos»?

Además:
- Mira **4 fotogramas consecutivos** en cada corte y en cada efecto (chorros, partículas, transparencias).
- Pasa `spikes.py` sobre el render completo.

## 6. Cortes
- **⛔ Regla del usuario (09-12-2026, manda sobre todo lo demás): MÁXIMO 2 CORTES EN TODO EL VÍDEO.** Entre planos la cámara se mueve DENTRO DEL MISMO SITIO (giro, alejarse/acercarse, seguir una acción; nada de vuelos largos entre sitios, 83) con una cámara global encadenada (`mv`/`fly`, ver `lessons.md` «82 v2 · Sin cortes»). Los cortes solo para un cambio de lugar real.
- «Plano» = encuadre de la lista de planos, NO un corte: se llega a él moviendo la cámara.
- (Antes ponía «corte seco entre planos» porque el «glide» del motor viejo sacó un fotograma negro en el 79. Era un fallo de ese motor; con la cámara global no pasa. ANULADO.)
- El movimiento lo pone la cámara dentro de cada plano, nunca quieta.

## 7. Render
- Se hace en el PC del usuario, con `RENDER_LOCAL.md` y un `.bat` de tramos para los arreglos.
- Las fuentes van en `fonts/` dentro del proyecto.
- Antes de pasarle el comando, el auditor tiene que dar 0 BLOQUEA y la revisión a ojo tiene que estar escrita.

## 8. Entrega
- Cuando el usuario mande el MP4, haz la revisión fotograma a fotograma con los 4 agentes **antes** de que él lo mire con calma.
- Si encuentras algo, dilo y arréglalo sin esperar a que lo vea él.
- Cada fallo nuevo que encuentre el usuario se convierte en:
  1. una línea en `lessons.md`;
  2. si se puede medir, en una comprobación más de `auditar.js`, para que no vuelva a pasar.

## 9. Gastar mucho menos (lo pidió el usuario el 29-11-2026: el 79 consumió el 39 % del semanal)
Cada respuesta relee TODO el contexto de la conversación. Por eso el coste crece con el tamaño del contexto y con el número de vueltas. La calidad no baja si el control de calidad se hace con lo mismo, pero con menos ruido.

- **Una conversación por vídeo.** Al empezar uno nuevo, se arranca en limpio con `CONTEXTO.md`, el plan y `lessons.md`. No se arrastran los turnos del vídeo anterior.
- **Compactar entre fases** (después del plan, después de los bocetos, después del render), no esperar a que el contexto esté lleno.
- **Salidas cortas.** Cualquier comando que imprima más de 30 líneas se redirige a un archivo y se muestra con `tail`/`grep`. El auditor solo imprime los BLOQUEA; el informe completo queda en `auditoria/informe.txt`.
- **Nada de volcar archivos grandes.** Prohibido `cat` de `three_post.js`, `glb*.js` o `sc_*.js` completos: se usa `grep -n` y `sed -n a,bp`.
- **No releer lo que ya está en contexto.** Si el archivo lo escribí yo en esta conversación, no hace falta abrirlo.
- **Cambios con `Edit`, no con `Write`**, salvo que se reescriba más de la mitad del archivo.
- **Un comando por fase** en vez de diez pequeños. Cada turno cuesta lo mismo que el contexto entero.
- **Imágenes: solo la hoja** (`auditoria/hoja.jpg`). Los PNG de cada plano no se abren uno a uno salvo que el auditor marque un AVISO concreto.
- **Revisores Sonnet con contexto limpio y tarea acotada**: cada uno recibe solo su parte (luces, cámara, personajes, lógica), no el proyecto entero, y responde en menos de 15 líneas.
- **Render siempre en el PC del usuario**: aquí no se gasta nada en esperar frames.

Lo que no se recorta: auditoría completa antes de enseñar nada, revisión a ojo de cada plano y la lista de planos con cada fase.
