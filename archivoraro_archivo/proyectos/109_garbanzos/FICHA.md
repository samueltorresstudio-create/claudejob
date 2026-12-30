# 109 · EL CAMIÓN DE PATATAS (idea AH1; la carpeta se sigue llamando 109_garbanzos)
**Estado (30-12-2026): guion v6 con visto bueno del usuario salvo pega nueva; escenario, camión, carga y reparto HECHOS y mirados (reparto enviado al usuario). Animación en marcha: tres animadores, `ENCARGO_ANIMACION.md`. Voz PROVISIONAL; falta su MP3.**
Original: https://www.youtube.com/shorts/u6CeN9218iQ (2 M). Copia en español de 3.500 visitas: https://www.youtube.com/shorts/uQXSYyi5kjA
Guion, planos, reparto y lógica: `archivoraro_archivo/textos/guion_109_garbanzos.txt`.
Norma del usuario para este vídeo: planos MÁS ABIERTOS (personaje, objeto y sitio enteros; ≈40 % del alto); los cortes no son el problema (máx. 2).
La parte de arriba de la carga NO se ve hasta que ella levanta el dedo.
Dijo de la idea: «La primera está bien.»

## ¿Está en español? (30-12-2026, el usuario: «No hay más en español. ¿Seguro?»)
29 búsquedas en YouTube España y Latinoamérica más varias en la web, y abiertos los 8 títulos sospechosos: SOLO UNA copia en español, uQXSYyi5kjA (3.500 visitas). Otras lenguas: francés 0E6DKN3Hfs0, ruso _y-LT4ra2gs, inglés ROE7NTds4cQ y CS62g264TA8. TikTok, Facebook e Instagram por dentro no se pueden mirar, ni si el original lleva doblaje automático. Repetir la búsqueda el día antes de publicar.
- 30-12-2026, el usuario: «Haz el guion lógico. O di algo que se pueda llevar en un camión» → PATATAS sueltas en vez de garbanzos.
- 30-12-2026: «Sí» a «que ya las saca él» y a quitar «Ha venido por la autovía vacía» → guion v5 APROBADO. Falta su MP3.
- 30-12-2026: «Hazlo de solo hombres. No hagas una mujer» → sargento hombre, abuelo en vez de abuela. Guion v6.
- 30-12-2026: acabado nuevo, dos fotos de prueba (`bocetos/look_1_dialogo.jpg`, `look_2_carga.jpg`) enviadas: ESPERA SU «SÍ» para pasarlo a todo. Código en `three_acabado/` (del taller tLook; aún no en `three/`). Fallos por arreglar en el paso 2: sombra dura en la frente del sargento (parece una gorra), capó grisáceo, tierra muy naranja, roderas poco marcadas, encina de pinceladas, pueblo pálido, y que la maleta NO asome en el diálogo de la frase 15.
- 30-12-2026: «Sí» al acabado nuevo (camión rojo, maleta turquesa, patatas, girasoles) → APROBADO para todo el vídeo. Animación A, B y C hechas. En marcha: arreglos del decorador (`three_acabado/`) y sonido. Después: copiar a `three/`, render, montaje, revisor. Falta su MP3.
- 30-12-2026: LLEGÓ SU MP3 (`audio/voz109_original.mp3`), alineado: 64,9 s, vídeo de 65,2 s, 1.956 fotogramas, cortes en 25,00 y 50,87. Pintando entero en el taller `scratchpad/tV` (`rf.sh`, ≈55 min; `node render109.js falta`). Después: `montar109.sh TALLER`, comprobador, revisor. Exige que dure ≥ 60 s.
- 30-12-2026: «Hazlo así» a 4 cambios tras analizar el gancho del original: (1) empezar desde el cielo y caer en picado; (2) la maleta brilla entre las patatas; (3) acercarse al ladrón riéndose (fr. 8); (4) acercarse al sargento en «que ya las saca él» (fr. 5).
- Portada hecha (`portada/portada_109.jpg`). Pintado con los 4 cambios en `scratchpad/tV` (rf1.sh = 0-755, rf2.sh = 756-1955). Sonido sin viento en el picado (queja del 82).
- 30-12-2026: VÍDEO MONTADO con su voz, 65,2 s (`video/109_patatas_con_voz_SUBIR.mp4`, `_VER`, momento especial). El completo (117 MB) no cabe en GitHub: se rehace con `montar109.sh`. Comprobador: 0 errores de verdad (picado rápido = pedido por él). Avisos enseñados al usuario, esperando su decisión: la caída de la pala queda fuera de plano (13,6 s), subtítulo en la cara del sargento 0,9 / 47,6 / 49,4 s.
- 30-12-2026: tras ver el vídeo pide: arreglar al ladrón en la ventanilla (22 s) y animar 4-6 s. Hecho: `corteP`, bote del camión + patata en la calva (`T_BOT_a`, `T_POC_a`), compañero entra a 5,15 s, pala visible al caer (13,8 s), salto final sin corte de pelo. Repintando 679 fotogramas en `tV`; luego `montar109.sh`.
- 30-12-2026: vídeo montado de nuevo (v2) con ventanilla, bote y pala; revisado por fotogramas y enviado. Falta su visto bueno, y las descripciones por chat.
- 30-12-2026: «Está bien.» → VÍDEO APROBADO. Copias en español vueltas a mirar (10 búsquedas): sigue solo uQXSYyi5kjA con 3.539 visitas. Textos en `textos/publicar_109_patatas.txt`. LISTO PARA PUBLICAR.
