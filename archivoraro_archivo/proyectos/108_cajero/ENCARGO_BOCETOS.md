# 108 · ENCARGO DE BOCETOS (el director, 29-12-2026)
Guion aprobado: `archivoraro_archivo/textos/guion_108_cajero.txt` («LO QUE SE VE» y «PERSONAJES NUEVOS» mandan). El original, plano a plano: `ORIGINAL.md`.
Lo que ha dicho el usuario: «No reutilices mucho a los personajes de los otros vídeos, crea nuevos» · «Haz lo que sea como parecido al del vídeo en los escenarios, pero cambiándolo: en vez de un mercado, un estadio» · el cajero está en la calle, en una PARED, no dentro de ningún sitio · «ponle el localizador; pon también baños» · «Ve haciendo bocetos».

## UN solo mundo (1 unidad = 1 m), ejes fijos para todos
Calle a lo largo de x. Fachada del ESTADIO en z=0, mirando a +z. Acera del estadio z 0…4 (y=0). Calzada z 4…10. Acera de enfrente z 10…13. Edificios de enfrente en z=13, mirando a −z.
- **Entrada del estadio**: x −9…−3 (arco grande, tornos, cartel del estadio, hormigón y rampas de grada por encima; la grada y los focos asoman detrás). Equipo inventado, verde y blanco, sin escudo real.
- **CAJERO**: x=0, pegado a la pared del estadio, sobre una marca pintada en el suelo. Azul verdoso claro, letrero «SIN COMISIÓN». Tres formas: suelto de pie (sirve para carretilla y camión), hueco vacío, y empotrado en un marco de LADRILLO (`ladrillos` 0..1: se apilan solos). En la pared, a su derecha, los palotes de tiza (`palotes` 0..19).
- **Farola**: x=2,2, z=3,3. Se puede arrancar con un trozo de acera (`farola`: sitio, giro, `cuajo`) y volver con la bombilla más brillante.
- **Puestos** de bufandas y bocadillos: x 5…13, z 1…3, carteles «SOLO EFECTIVO» escritos a mano.
- **OCHO BAÑOS portátiles** azul fuerte: en fila de x −4,2 a +4,2 en z≈1,6, tapando el cajero. Cada uno se mueve solo (altura, giro, aplastarse al caer, puerta 0..1). Dentro del último se ve al vigilante sentado.
- **CAJERO ROJO**: x=0, en la pared de z=13, con un letrero redondo de bombillas «10 €».
- **CAMIÓN** pequeño de caja abierta, color crema con franja granate; en la puerta, el mismo redondel «10 €» (`tapa` 0..1: medio tapado por barro o una lona). Puede levantar la parte de atrás al tirar de la cadena.
- **GARAJE**: x 24…30, en la acera de enfrente, puerta metálica enrollable (`puertaG` 0..1); dentro, enchufe, silla, herramientas.
- Público en 3D sencillo NO: la multitud son personajes 2D. El escenario deja sitio para la cola: acera z 10…13, de x=0 hacia +x y doblando la esquina.
- Luz: tarde dorada con sombras largas; de noche, focos del estadio encendidos. Se cambia con `hora`.
Nada de calle vacía ni fondo liso: banderines, vallas, papeleras, charcos, carteles pegados, adoquines, autobús al fondo. Logo del canal en una bandera.

## Quién toca qué
- **Decorador A (calle)**: `three/escenario108.js`, `three/scene108.js`, `three/salas108.js`, `CLAVES_ESCENARIO.md`, `bocetos/a_*`. Taller: `/tmp/claude-0/s/757543227416/scratchpad/tA`.
- **Decorador B (personajes)**: `three/chars108_2d.js`, `three/reparto108_v3.js`, `three/objetos108.js`, `CLAVES_REPARTO.md`, `bocetos/b_*`. Taller: `/tmp/claude-0/s/757543227416/scratchpad/tB`.
- Los demás archivos (`pjn.js`, `comp108.html`, `motor108.py`…) solo si no hay otra forma, y se dice en el informe.
La carpeta `three/` es una copia del 107 con el nombre cambiado: el motor ya pinta. Hay que QUITAR la cárcel y sus personajes. El 105 (`../105_raya_amarilla/three/escenario105.js`) es una calle de día con vehículos: sirve de modelo técnico, no para copiar el sitio.
Pintar: `bash sync.sh TALLER; cd TALLER; PJN=1 TRAZO=1 node stills.js estados.json carpeta` (≈16 s de carga y ≈6 s por foto). Órdenes de menos de un minuto; partir las largas.
