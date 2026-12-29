# 108 · PLAN DE ESCENAS (el director, 29-12-2026; tiempos REALES de la voz: `three/voz108.json` manda)
Voz lista: `audio/voz108.wav`. Vídeo de 70,67 s, 2.120 fotogramas. Un corte fijo en T_C1 (34,63 s); la mitad B puede gastar UNO más. Los bocetos `bocetos/c_*` (cámara, sitios y posturas exactas en `three/boc108.py`) están aprobados: cada escena tiene que pasar por ese encuadre.

## Archivos
- `escenas108.py` = base común (la toca el director). `escenas108_a.py` = frases 1-9 (`FA`, `PLA`). `escenas108_b.py` = frases 10-21 (`FB`, `PLB`, que empieza en T_C1). Todo nombre propio de cada mitad acaba en `_a` o `_b`, para no pisarse.
- Cada función es `f(t, s)`: personajes con `pj(s, who, id, foot, dict(c=…, L=…, R=…, le=…, lk=…, ti=…, be=…, imp=…, b=[habla]), legs=…)`; el escenario, con `s.ex["cajero"] = {…}`, `s.ex["camion"]`, `s.ex["palotes"]`… (`CLAVES_ESCENARIO.md`). `s.ex["solE"]` SIEMPRE a mano y sin saltos dentro de un viaje.
- Ejemplo completo del nivel que se pide: `../107_barrotes/three/escenas107.py`.

## MITAD A (0 a 34,63 s) — una sola toma, sin cortes
| s | frase | qué se ve | cámara |
|---|---|---|---|
| 0,08-4,4 | 1 Robó el mismo cajero diecinueve veces… y siempre lo devolvió | F0 = c_01: ella ya andando, empujando el cajero en la carretilla. UNA acción tranquila y clara, paso de paseo, sonriente. En «siempre lo devolvió» llega a su marca de la pared del estadio y lo deja en su sitio (o lo está posando). El camión con el «10 €» tapado de barro (`tapa: 1`) se ve de fondo | a su lado, curva lenta; nada de cámara volando en los 3 primeros s |
| 4,6-9,9 | 2 puerta de un estadio · único sin comisión · antes de cada partido desaparece | se ve la entrada con ESTADIO; el letrero «SIN COMISIÓN» grande en su palabra (gente usándolo: 2-4 hinchas); en «desaparece» el cajero ya no está: hueco, silueta y marca, y el camión que se va con él en la caja | de la entrada al cajero, y al hueco |
| 10,07-13,5 | 3 Al acabar, vuelve… treinta mil euros dentro | sol que avanza, el camión pasa y el cajero vuelve a su marca; ella se aleja de espaldas; el jefe abre: los fajos en orden (c_02) en «treinta mil euros». Palotes de tiza hasta 16-17 | se acerca a los fajos |
| 13,76-20,8 | 4-5 desesperado / «No falta dinero, no falta cajero… ¿Dónde está el robo?» | c_03. El vigilante habla él (boca en 17,35-20,8): señala los fajos, señala el cajero, se encoge de hombros con el bocadillo. El jefe se tira de las matas de pelo. No ha visto a la señora | se cierra sobre el vigilante |
| 21,0-24,9 | 6 lo encadena a una farola… un camión se lleva las dos | «encadena»: el jefe da un tirón al candado, orgulloso. En «camión» tirón: la farola sale de cuajo y se va con el cajero; el vigilante para el tráfico con la mano de goma (c_04a → c_04b, ella al volante) | acompaña al camión |
| 25,3-27,2 | 7 La farola vuelve con la bombilla nueva | la farola cae en su sitio y encaja (`luz: 2`), brilla el doble; el jefe y el vigilante la miran deslumbrados. Palote 18 | sube a la bombilla |
| 27,4-32,7 | 8 localizador, garaje, ya ha vuelto | el jefe mete el localizador (luz roja); la cámara viaja por la calle hasta el garaje (c_05: ella haciendo punto, localizador enchufado) en «garaje…» 29,7-30,4; en «cuando llega» el jefe llega corriendo al garaje VACÍO por un lado mientras el camión sale por el otro; en «ya ha vuelto» el cajero está en su sitio | ida y vuelta por la calle sin cortar; que se entienda |
| 33,07-34,63 | 9 Con el localizador cargado | c_05b: lacito y 100 %; cara del jefe. Palote 19 | se cierra |

## MITAD B (34,63 a 70,67 s)
| s | frase | qué se ve | cámara |
|---|---|---|---|
| 34,73-38,9 | 10 lo empotra… sigue ahí | los ladrillos vuelan y se apilan alrededor; el jefe con la paleta o dando la última palmada; lona GRAN FINAL (`final`); mira el móvil: el punto no se mueve. Palotes 19 ya hechos | frontal, abre |
| 39,2-40,4 | 11 El jefe baila | c_06, baile de verdad: pasos, caderas, brazos; sigue bailando hacia la izquierda hasta x −5,35 (c_07a). El móvil siempre en la MISMA mano (la izquierda de la pantalla, `L`, como en c_07) | va con él |
| 40,56-45,9 | 12-13 MOMENTO ESPECIAL: caen ocho baños | sombra en «empiezan a caer»; primer ¡PUM! en «baños» (41,75); los ocho en ritmo que acelera, el octavo sobre el cajero justo en «cajero» (45,5). El cajero se ve justo ANTES de que caiga el octavo. Adoquines, bufandas, temblor. El jefe corre delante de ellos | corre delante de la fila; c_07b y c_07c |
| 46,32-48,05 | 14 El vigilante ya está usando uno | silencio; la puerta chirría y se abre: sentado, bocadillo y periódico, saluda; vuelve a cerrar (c_08, que se le vea SENTADO, no en cuclillas) | quieta casi |
| 48,39-52,96 | 15 solo efectivo… el único que queda está enfrente | puestos con «SOLO EFECTIVO»; multitud delante de los baños (c_09); en «enfrente» se giran y señalan; la cámara baja con ellos al cajero rojo | grúa de arriba abajo, sin cortar |
| 53,28-54,7 | 16 Ese cobra diez euros | c_10a: el del afro, cerca (cabeza ≥ 20 % del ancho al empezar), susto y paga con tarjeta | empieza cerca y abre |
| 54,97-57,85 | 17 Trescientas personas… tres mil euros | la cola dobla la esquina; el contador corre de 10 a 3.000 y llega a 3.000 en «euros» | viaja por la cola y vuelve al contador, o al revés |
| 58,18-62,3 | 18 la dueña viene a rellenarlo… camión de siempre | sin gente ya; llega el camión, frena, se lee el «10 €» limpio en «camión de siempre»; ella baja con la llave (c_11). Sol más bajo o focos | |
| 62,74-65,3 | 19 No robaba el dinero… robaba la cola | ella abre el cajero rojo o señala los 3.000; se entiende que es la misma y que todo es suyo: el jefe la ve, mira el camión, mira el letrero y se le cae la cara | |
| 65,58-70,67 | 20-21 saluda / «¡Mire, jefe! La señora que siempre nos lo devuelve» | c_12, más cerca que en el boceto (menos grada arriba): vigilante contento saluda y HABLA (67,1-70,05); ella devuelve el saludo; el jefe, hundido. Último gesto que enlace con F0 (ella agarra la carretilla o echa a andar) | se cierra sobre los tres |

## Avisos (de la ficha y de quejas del usuario)
- Jefe: ni `k_panico` ni `k_hierve`. La ladrona nunca suda ni corre. La multitud solo anda de frente o de espaldas.
- El jefe NO ve a la señora hasta el 19. El vigilante sí, y la saluda siempre, con un gesto distinto cada vez.
- «10 €» del camión con barro (`tapa: 1`) en toda la mitad A; limpio desde 58 s.
- Un objeto que se va, se va a algún sitio: nada aparece ni desaparece en cuadro sin explicación (móvil, bocadillo, mano de goma).
- Las escenas con multitud tardan 10-19 s por fotograma: usar `grupo`, los menos posibles, y que duren lo justo.
- Nada importante a la altura del subtítulo (y ≈ 1460). Cabezas al 20 % del ancho o más en los planos de actuación.
