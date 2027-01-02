# BANCO DE SONIDOS DEL 111
`python3 audio/banco111.py` lo regenera entero (sintetizado, nada descargado). Los números de frase son las líneas del guion; la v7 conserva las 15. dB = lo que le toca en la mezcla.

| sonido | dura | frase | dB | bucle | qué es |
|---|---|---|---|---|---|
| silbido_botella_1 | 2.4 s | 10 («silba una botella»): la gemela de silbido_bomba | -5 |  | silbido normal |
| silbido_botella_2 | 1.7 s | 7 («silba otra») y 1 (F1, de paso) | -5 |  | corto y más agudo |
| silbido_botella_3 | 3.4 s | 5 («oye silbar una bomba») | -5 |  | largo, desde muy alto |
| silbido_bomba | 2.4 s | entre la 10 y la 11 (M3) | -4 |  | misma curva que silbido_botella_1, 2 semitonos más grave y más llena |
| clinc_piedra_1 | 1.4 s | 5 («y clinc») | 0 |  | clinc contra piedra, con rebotes |
| clinc_piedra_2 | 1.4 s | 7 | 0 |  | clinc contra piedra, con rebotes |
| clinc_piedra_3 | 1.5 s | 10 (la botella, antes de la bomba) | 0 |  | clinc contra piedra, con rebotes |
| clinc_palmera_1 | 1.0 s | 7 y botellas sueltas por la selva | -3 |  | toc de tronco, clinc y cae a la arena |
| clinc_palmera_2 | 1.0 s | 7 y botellas sueltas por la selva | -3 |  | toc de tronco, clinc y cae a la arena |
| clinc_palmera_3 | 1.0 s | 7 y botellas sueltas por la selva | -3 |  | toc de tronco, clinc y cae a la arena |
| soplo_afinado | 1.3 s | 3 («sopla otra y escucha») | -5 |  | nota limpia, re |
| soplo_desafina | 1.5 s | 3, justo antes de «Esta desafina» | -4 |  | medio tono baja, se tuerce y suelta un gallo |
| chorro_botellas | 3.0 s | 1 (F0, arranca con la imagen) | -2 |  | la caja se vuelca y salen todas |
| motor_fuera | 8.0 s | 1, 10 y 12 (planos desde el aire) | -13 | sí | bombardero por fuera, retumbo continuo |
| motor_dentro | 8.0 s | 2, 3 y 8 | -14 | sí | bombardero por dentro, tapado |
| viento | 7.0 s | 1, 2, 3 y 8 (compuertas abiertas) | -16 | sí | aire de la bodega; no silba a propósito |
| selva_noche | 9.0 s | 4, 5, 6, 7, 9 y 13 | -17 | sí | cinco grillos, rana, búho y hojas |
| hamaca_1 | 0.9 s | 4 | -11 |  | cruje al ir |
| hamaca_2 | 0.9 s | 4 | -11 |  | cruje al volver |
| corren_300 | 4.0 s | 5, 7, 9 y 10 | -6 | sí | tropel con chanclas y ramas |
| golpe_palmera_1 | 0.7 s | 9 («se estampan») | -3 |  | seco |
| golpe_palmera_2 | 0.7 s | 9 («se estampan») | -3 |  | el tronco se queda temblando |
| golpe_palmera_3 | 0.9 s | 9 («se estampan») | -3 |  | y le cae un coco |
| golpe_palmera_4 | 0.7 s | 9 («se estampan») | -3 |  | seco, más grave |
| apretujon | 2.1 s | 5 | -5 |  | ropa, goma y «plop» del último |
| puerta_hierro | 3.1 s | 5 y 7 | -5 |  | chirría, portazo (a 0,86 s) y cerrojo (a 1,39 s) |
| farol_1 | 0.8 s | 9 (reparto) y 10 → 11 (M1) | -7 |  | clic, llama y nota cálida |
| farol_2 | 0.8 s | 9 (reparto) y 10 → 11 (M1) | -7 |  | clic, llama y nota cálida |
| farol_3 | 0.8 s | 9 (reparto) y 10 → 11 (M1) | -7 |  | clic, llama y nota cálida |
| faroles_cascada | 4.6 s | 10 → 11 (M1 y M2, MOMENTO ESPECIAL); 12 más bajo | -2 |  | uno, otro (0,72 s), otro y 297 más; de los lados al centro, lleno a 3,9 s |
| silencio_tenso | 1.2 s | entre el silbido y el ¡BUM! | -6 |  | hilo de aire y un grillo que se calla |
| bum | 5.2 s | 11 | -3 |  | explosión con eco y tierra que cae |
| tierra_cae | 4.2 s | 11, si el plano se alarga | -6 |  | terrones, arena y un coco al final (3,45 s) |
| puerta_tapada | 3.3 s | 11 (M4) y 14 | -4 |  | la tierra contra el hierro y el picaporte que no abre (2,05 s) |
| eco_bunker | 6.0 s | 14 y 15 | -9 |  | aire cerrado, gotas y tres golpes en la puerta (2,95 s) |
| musica_base | 17.1 s | todo, desde el fotograma 0 | -13 | sí | 8 compases a 112, re menor; se corta donde haga falta |
| musica_corte | 3.9 s | final de la 10, hasta el ¡BUM! | -9 |  | sube de puntillas y se para en seco a 3.86 s |

**El chiste:** `silbido_botella_1` y `silbido_bomba` siguen la misma curva; la bomba va 2.0 semitonos más grave (medido cada 50 ms, entre 2.0 y 2.0). Tras la botella suena `clinc`; tras la bomba, `silencio_tenso` y `bum`.
Comprobado el 02-01-2027: ningún sonido recortado ni mudo. Falta oírlo con la voz.
