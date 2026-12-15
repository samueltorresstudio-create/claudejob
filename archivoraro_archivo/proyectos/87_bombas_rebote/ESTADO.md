# Vídeo 87 · Bombas de rebote («Patitos») · estado

- 15-12-2026: idea del usuario: bombas de rebote (rasante + giro hacia atrás, salta sobre el agua como una piedra plana,
  pasa las redes y explota junto a la línea de flotación).
- Guion v4 (15-12): sin mote ni frase de las piedras; rebote enseñado al ≈38 % y «Verás:» detrás; el enemigo se ríe viendo la bomba saltar; remate del copiloto «los peces están a salvo»; hongo nuclear de fuego. PENDIENTE de su «sí». (v1 piedras; v2 a ras del agua; v3 Patitos.)
- Avisado: idea muy vista (Dambusters; ya la marqué así en la lista de 30) y los aviones son punto débil («los haces bastante mal»):
  plan = avión modelado en Blender con detalle, pocos planos de fuera, casi todo personajes (orilla, hangar, cubierta, cabina).
- Reglas de este chat: español, sin emojis, estricto; 61–71 s; fórmula 80/82; estilo 3D; máx. 2 cortes; bocetos antes;
  COMPROBADOR con --pistas y --revision; entrega _VER, _SUBIR y completo; compartidos solo avisando.
- Siguiente: «sí» al guion → bocetos (reparto nuevo, base del lago, fondeadero enemigo, avión).

## Bocetos v1 (15-12-2026) — pendientes de validar
- Escenario 3D hecho: `blender/mar87.py` (avión bimotor con hélices de 3 palas, bomba-barril, acorazado con 4 torres, redes con boyas, fiordo, pueblo, faro, batería) + `three/scene87_main.js` (agua con shader, estela, salpicadura de LÁMINAS de agua —no bolas—, hongo de fuego).
- Reparto nuevo `three/chars87_2d.js`: piloto (`pi`, casco de cuero con gafas, cazadora de borrego, bufanda), copiloto (`cp`, casco de tela con auriculares, bigote de escoba pelirrojo, chaleco salvavidas amarillo), capitán enemigo (`ca7`, gorra naval, monóculo, bigote de lápiz, levita con botones dorados), camarero (`cw`) y marinero (`mr`).
- Bocetos en `bocetos/` (hoja: `hoja_bocetos_87_v1.jpg`): 01 entrada rasante con el barco al fondo · 02 bomba girando bajo la panza · 03 cabina con los dos · 04 capitán desayunando · 05 efecto bote · 06 efecto CLANG contra el casco · 07 hongo de fuego · 08–09 reparto.
- Montar el espacio de trabajo: `bash preparar_87.sh <carpeta>` y `WS=<carpeta> node boc87.js planos87.json <salida>`.
- Arreglado en esta vuelta: respaldos de asientos que asomaban por la cúpula, salpicadura de bolas (parecía jabón) → láminas, espuma del agua con forma de gusanos → vetas finas, bomba negra → oliva, montañas que tapaban el cielo, cubierta que se veía negra (cara única), marcos de la cúpula que tapaban caras, mesa del capitán bajo la barandilla.
- Pendiente: el texto «CLANG» y los destellos 2D de los efectos, el desenfoque de giro de la bomba y de las hélices, la vista submarina, el capitán cayendo al agua.
