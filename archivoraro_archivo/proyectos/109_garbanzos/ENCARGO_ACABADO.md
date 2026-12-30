# 109 · ACABADO NUEVO DEL MUNDO (el director, 30-12-2026)
El usuario, al ver `bocetos/a_hoja.jpg`: «Los escenarios son muy cutres. Las patatas igual, el camión los colores. Las patatas». A los PERSONAJES no les ha puesto pegas: no se tocan.
Comparación con el original: `/tmp/claude-0/s/660002313233/scratchpad/cmp1.jpg` (el suyo, el nuestro, el suyo, el nuestro). A eso hay que llegar.

## Qué lo hace cutre, y qué se hace
1. **Material y luz.** Ahora: MeshToon de 3 tonos, sin brillos, sin mapeo de tonos, luz gris. → MeshStandard/MeshPhysical con luz de entorno (PMREM sacado de NUESTRO cielo), sol cálido fuerte, sombras de tono AZULADO, mapeo de tonos con hombro suave (sin lavar ni agrisar), brillo en chapa, cristal, goma y metal, oclusión en rincones y contactos (GTAO/SSAO o sombreado cocido), rebote cálido del suelo.
2. **Contorno negro.** Fuera del 3D entero (también en las patatas). La tinta, solo en los personajes y sus objetos de mano. Cuidado: que no se rompa la máscara de profundidad que tapa a los personajes.
3. **Color.** Fuera el marrón-oliva apagado. Cielo azul intenso con nubes grandes y volumen crema/lavanda; hierba verde viva; tierra naranja cálida; asfalto gris azulado con grano y líneas limpias; un CAMPO DE GIRASOLES amarillos detrás (muy nuestro, y no es su trigo); olivos verde plata con luz en las copas; pueblo blanco luminoso con tejados naranjas.
4. **CAMIÓN: rojo vivo brillante** (rojo camión antiguo español) con techo y parachoques crema, tapacubos crema, cromados, cantos redondeados, reflejos en la chapa, desgaste y óxido solo en bordes, polvo abajo. Madera de la caja cálida, con veta y tablas desiguales. Letrero «PATATAS PACO» pintado con estilo de rótulo antiguo.
5. **MALETA: turquesa vivo** con correas y cantoneras de cuero miel y pegatinas (con el camión rojo, la roja se perdería; contra las patatas canta).
6. **PATATAS que se vean patatas al primer vistazo**: más grandes (14-22 cm), alargadas e irregulares, con bultos, hoyuelos («ojos»), piel dorada con manchas, tierra pegada y alguna raíz; 5-6 formas distintas; brillo suave, sombra entre ellas; sin borde. En el corte, unas 150-220 en vez de 430: hay que rehacer la simulación con las mismas claves (12 sacudidas, `u`, sin atravesarse).
7. **Suelo vivo**: hierba tupida por instancias (miles de briznas cerca de la cámara, que se mueven un poco), flores, piedrecitas con sombra, roderas con relieve, bordes irregulares entre tierra y hierba. Ningún trozo liso de un solo color.
8. **Vegetación** con hojas de verdad (tarjetas con recorte o racimos) y luz que las atraviesa; nada de matas de rayas.
9. **Fondo desenfocado** suave y algo de neblina azul en la lejanía, para que personajes y camión destaquen (desenfoque por profundidad en el fondo; nunca en los personajes).
10. Los 13 planos de `bocetos/a_estados.json` siguen valiendo de encuadre, con el tercio de abajo lleno.

## Lo que NO cambia
Coordenadas, claves de `CLAVES_ESCENARIO.md`, medidas del camión, `camino109.py`, puntos del conductor: tres animadores están trabajando encima. Los nombres y valores de las claves, iguales.
Tiempo por fotograma: 7 s como mucho (1.900 fotogramas, con 4 pintados a la vez).

## Cómo
Trabaja SOLO en el taller `/tmp/claude-0/s/660002313233/scratchpad/tLook` (cópialo con `sync.sh`). No escribas en `three/` hasta que el director lo diga: romperías a los animadores.
**Paso 1 (parar ahí y avisar): DOS planos de prueba**, con personajes puestos: (a) el diálogo, `a_09` con el sargento entero a la izquierda y el ladrón en la ventanilla; (b) la carga en corte, `a_12`. Guardados en `bocetos/look_1_dialogo.jpg` y `look_2_carga.jpg`, y `look_comparado.jpg` con el fotograma del original al lado (`/tmp/claude-0/s/660002313233/scratchpad/orig109/oardefault.jpg`). Compáralos tú con Read y repite hasta que aguanten al lado del original.
**Paso 2, solo con el visto bueno:** el resto del mundo.
