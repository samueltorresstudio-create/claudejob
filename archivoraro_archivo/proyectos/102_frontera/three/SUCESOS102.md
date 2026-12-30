# 102 · LISTA DE SUCESOS (guion v2, tiempos provisionales sin voz: 68,97 s = 2.069 fotogramas)
Todo cuelga de las palabras: con `voz102.json` se recoloca solo. **S** = sorpresa que no está en el texto. **ESP** = momento especial. **CORTE** = la cámara no viaja.
| s | frase | lo nuevo |
|---|---|---|
| 0,0 | 1 | Ya colgado del poste arrancado, tierra volando, guardia dormido con el gorro en los ojos |
| 0,5 | 1 | Cae de pie con el poste a cuestas |
| 1,6 | 1 | Lo clava. **ESP 1** ola de postes hasta el horizonte |
| 2,2 | 1 | La cámara sube: la raya entera se corre por el país |
| 3,2–4,0 | 1 | Baja a la regla plegable: justo un metro, y palmada |
| 4,4–5,0 | 2 | Se va; amanece y el guardia despierta con el poste pegado a la silla |
| 7,5–8,5 | 2 | Palmaditas al poste; **S** la cuerda le da en la nariz y sigue tan tranquilo |
| 9,3–11,5 | 3 | La vaca al otro lado; foto de carné; sello en el pasaporte |
| 13,0–13,9 | 4 | La cuerda entra en la casa y parte la mesa; **S** la tarta acaba en la cara de ella |
| 15,3–16,5 | 4 | Al padre le entran ganas y corre: barrera y guardia en la puerta del baño |
| 17,7–20,4 | 5 | Sello en alto, él baila; **S** el guardia tampoco se da prisa |
| 22,9–25,4 | 6 | El general mira la rayita del mapa y se parte de risa; el flaco suda |
| 26,3–27,0 | 6→7 | **S** la rayita anda sola en el mapa; la cámara se mete y el mapa es el campo (fundido de 5 fotogramas) |
| 27,9–28,8 | 7 | Focos; **S** los perros caen del cielo ya dormidos; alambrada. El guardia se gira al lado que no es |
| 29,5–31,0 | 7 | El hombre arranca y clava el poste detrás de él; dos mañanas, dos metros más |
| 32,0–33,3 | 8 | El mejor guardia trae su silla y se sienta encima de la cuerda |
| 34,3–35,2 | 8 | **S** se duerme; el hombre le saca la cuerda de debajo como un mantel y clava el poste al otro lado |
| 36,2–36,9 | 8 | Mira la silla, mira el poste: está en el extranjero |
| 38,2–40,0 | 9 | Policía y esposas; **S** se lo lleva a tirones con silla y todo |
| 41,0–42,3 | 10 | De espaldas con el poste al hombro; se gira y nos guiña. Respiro |
| 42,3–44,0 | 11 | Sube la cámara, pasan días y noches, la raya se acerca |
| 44,05–46,2 | 11 | **ESP 2** la cuerda se abre como una boca, pasa por encima y se traga la cárcel; polvo y bote |
| 46,2–47,1 | 11 | Entramos por la ventana entre los barrotes |
| 47,6–50,4 | 11 | Se despierta con la cuerda resbalando a sus pies; cartel del motivo: una gallina |
| 50,9 | 12 | **CORTE 1** (a negro por la puerta de la celda) → portón |
| 51,1–54,2 | 12 | Alcaide y guardia le piden perdón; cinturón; **S** lo lanza al aire |
| 55,3–56,7 | 13 | El hombre espera apoyado en el poste; pucheros y abrazo |
| 58,97 | 14 | **CORTE 2** (cielo → cielo, seguido) |
| 59,3–60,9 | 14 | La cárcel entera al otro lado, rastro de agujeros, los dos saltando |
| 60,9–62,0 | 15 | Vuelo hasta casa y por la ventana al salón |
| 63,4–64,3 | 15 | **S** otro plato más por el aire; él lo pilla: torre de platos |
| 65,0–66,0 | 16 | **ESP 3** media cara a oscuras y ojos rojos: lo ha decidido |
| 67,0–68,97 | 16 | Agarra el poste, dos tirones… y enlaza con el fotograma 0 |

## Órdenes
```
bash sync.sh TALLER; cd TALLER                       # al acabar el decorador
python3 video102.py frames sub > fV.json             # «sub» = con subtítulos
node render102.js prueba                             # 3 fotogramas
node render102.js full 2                             # todo; se relanza igual y sigue
A=0 B=1034 node render102.js full 2                  # solo un tramo
bash montar102.sh TALLER                             # vídeo mudo de revisión
python3 pistas102.py fV.json > pistas102.json        # para el comprobador
```
`render102.js` repinta lo que toque si cambia el código o el estado de un fotograma.
