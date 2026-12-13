# Planos de los bocetos del 86 · EL DORMILÓN · v2 (el usuario: «revisa todo y mejora todo: más fluido, más detalles, mejores animaciones y movimientos»).
# Genera planos86.json para boc86.js. Escenario: trinchera86.py (otoño) + scene86.js. Reparto: chars86_2d.js.
# Cambios v2: cámaras más lejos y con teleobjetivo (nada de planos demasiado cerca ni gente amontonada), el dormilón SENTADO de verdad en su caja,
# cada momento clave en una TIRA de 2–3 fotos (anticipación → acción → reacción) para ver el movimiento, todos miran a lo que pasa,
# risa realista (de pie, manos en las rodillas), extras haciendo cosas en cada plano, carteles en español, humo de la estufa, calcetines tendidos.
# Coordenadas: x a lo largo de la trinchera, enemigo hacia -z. Bahía principal x -20..13, suelo y≈0.15, escalón de tiro z≈-0.74 (y≈0.55).
# POSTE con el fusil en (2.0, -0.78). v2: BAHÍA ancha detrás (x -3.4..5.4, pared de atrás z 2.4); caja del dormilón en (0.8, 2.12).
# Para que nadie se tape, los personajes se reparten en PROFUNDIDAD z (escalón -0.6 · medio 0.5–1.0 · bahía 1.3–2.0): con la cámara desde -x se ven lado a lado. PLANCHA enemiga (3, ~9.8, -61.4), AGUJERO (3, 10.59, -62). RECIBIDOR en x≈-220.
# Reparto: dm/dmT/dmP = EL DORMILÓN (normal / gorro tapando los ojos / pijama) · sg sargento · pc pecoso · fg flaco gafas · gr grandullón
#          fondo: tl telefonista, vd el de la venda, ps el del periscopio · en francotirador enemigo
import json, math
from encuadre86 import encuadre_pies as EP
H = {'dm': 1.92, 'dmT': 1.92, 'dmP': 1.92, 'sg': 1.88, 'pc': 1.80, 'fg': 1.86, 'gr': 1.86, 'tl': 1.80, 'vd': 1.82, 'ps': 1.84, 'en': 1.84}
I = json.load(open('../blender/trinchera86_info.json'))
AG = I['agujero']; PL = I['plancha']; MI = I['mirilla']
# ---------- poses (d:[dx,dy] desde el hombro, dx>0 = hacia FUERA en los dos brazos) ----------
QUIETO = {"L": {"d": [-10, 470]}, "R": {"d": [-10, 470]}}
UP = {"L": {"d": [300, -470], "hand": "fist"}, "R": {"d": [300, -470], "hand": "fist"}}
NUDO = {"L": {"d": [60, -430], "hand": "fist", "front": 1}, "R": {"d": [140, -470], "hand": "fist", "front": 1}}
GORRO = {"L": {"d": [120, -380], "hand": "fist", "front": 1}, "R": {"d": [120, -380], "hand": "fist", "front": 1}}     # se baja el gorro con las dos manos
SENALA = {"L": {"d": [-10, 470]}, "R": {"d": [470, -180], "hand": "fist"}}
SENALA_ABAJO = {"L": {"d": [200, 300], "hand": "fist"}, "R": {"d": [450, 160], "hand": "fist"}}
PUNOS = {"L": {"d": [260, 120], "hand": "fist"}, "R": {"d": [260, 120], "hand": "fist"}}                              # puños apretados de rabia
DEDO = {"L": {"d": [-60, 470]}, "R": {"d": [140, -470], "hand": "fist"}}
RISA = {"L": {"d": [-200, 290], "front": 1, "out": "down"}, "R": {"d": [470, -160], "hand": "fist"}}
RODILLAS = {"L": {"d": [70, 340], "hand": "fist", "front": 1}, "R": {"d": [70, 340], "hand": "fist", "front": 1}}       # risa de pie: manos en las rodillas
LEG_RODILLAS = {"hip": [0, 90], "L": [-30, 0], "R": [30, 0], "kneeOut": .6}
PRIS = {"L": {"d": [-90, -560], "hand": "fist", "front": 1}, "R": {"d": [-90, -560], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}}
CASCOPALO = {"L": {"d": [100, -420], "hand": "fist", "front": 1}, "R": {"d": [120, -560], "hand": "fist", "prop": "cascoPaloAgujero", "ps": .9}}
ALMOHADA = {"L": {"d": [200, -120], "hand": "fist", "front": 1}, "R": {"d": [380, -220], "hand": "fist", "prop": "almohada", "ps": .8, "front": 1}}
ALMOHADA_PON = {"L": {"d": [300, 60], "hand": "fist", "front": 1}, "R": {"d": [420, 40], "hand": "fist", "prop": "almohada", "ps": .8, "front": 1}}
MANTA = {"L": {"d": [200, -60], "hand": "fist", "front": 1}, "R": {"d": [330, -200], "hand": "fist", "prop": "manta", "ps": .8}}
TAZA = {"L": {"d": [-10, 470]}, "R": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}}
RETUERCE = {"L": {"d": [-120, -300], "hand": "fist", "front": 1}, "R": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}}
SALUDA = {"L": {"d": [-60, -300], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}, "R": {"d": [330, -430], "hand": "fist"}}
EQUILIBRIO = {"L": {"d": [380, -60], "hand": "fist"}, "R": {"d": [380, -60], "hand": "fist"}}
TELEF = {"L": {"d": [-10, 470]}, "R": {"d": [40, -440], "hand": "fist", "out": "out"}}
REMUEVE = {"L": {"d": [-10, 470]}, "R": {"d": [380, 80], "hand": "fist", "prop": "cucharon", "ps": .8, "front": 1}}
PALA = {"L": {"d": [120, 330], "front": 1}, "R": {"d": [260, 260], "hand": "fist", "prop": "pala", "ps": .75, "front": 1}}
TIRA_PREP = {"L": {"d": [200, 160], "hand": "fist", "front": 1}, "R": {"d": [260, 180], "hand": "fist", "front": 1}}   # agarra la cuerda
TIRA = {"L": {"d": [-120, 260], "hand": "fist", "front": 1}, "R": {"d": [-260, 200], "hand": "fist", "front": 1}}       # tira hacia atrás
APUNTA = {"L": {"d": [330, -40], "hand": "fist", "front": 1}, "R": {"d": [120, 40], "hand": "fist", "prop": "fusil", "ps": .55, "front": 1}}   # el enemigo apunta por el agujerito
MIRA = {"L": {"d": [120, -300], "hand": "fist", "front": 1}, "R": {"d": [160, -260], "hand": "fist", "front": 1}}
CUBRE = {"L": {"d": [120, -380], "hand": "fist", "front": 1}, "R": {"d": [120, -380], "hand": "fist", "front": 1}}     # se tapa la cabeza (agachado)
DORMIDO = {"L": {"d": [-60, 470]}, "R": {"d": [-60, 470]}}
DORMIDO_CUERDA = {"L": {"d": [-60, 470]}, "R": {"d": [260, 120], "hand": "fist", "front": 1}}                          # la mano con la cuerda en el regazo
VUELA = {"L": {"d": [330, -420], "hand": "fist"}, "R": {"d": [330, -420], "hand": "fist"}}
# piernas
SIENTA = {"hip": [0, 600], "L": [-200, 0], "R": [200, 0], "kneeOut": .5}                                                # sentado en la caja
PATADA_PREP = {"hip": [0, 20], "L": [0, 0], "R": [-90, -150], "knee": "R"}                                              # pierna atrás (anticipación)
PATADA = {"hip": [0, 0], "L": [0, 0], "R": [140, -200], "knee": "R"}                                                    # golpe
TROPIEZO = {"hip": [0, 40], "L": [0, 0], "R": [-70, -230], "knee": "R"}
ANDA = {"hip": [0, 20], "L": [-60, -40], "R": [70, 0], "knee": "L"}
AGACHA = {"hip": [0, 80], "L": [-60, 0], "R": [60, 0], "kneeOut": .7}
SENTADO = {"hip": [0, 520], "L": [-120, 0], "R": [120, 0], "kneeOut": .9}
P = []
def shot(name, c, chars=(), t=2, **k):
    c = dict(c); d = dict(name=name, t=t, chars=list(chars)); d.update(c); d.update(k); P.append(d)
# ---------- encuadre: cámara a lo largo de la trinchera (desde -x mirando a +x) con teleobjetivo ----------
def ep(cs, yaw=-90, elev=6, fov=32, pies=1660, extra=(), m=1.3, **k):
    return EP([(c[0], c[1], c[2], c[3] * m) for c in cs], yaw=yaw, elev=elev, fov=fov, pies=pies,   # ×1.3: aire alrededor (nada de planos demasiado cerca)
              extra=extra, lados=(70, 1010), top=150, **k)
RIFLE = [(2.0, 2.8, -0.78), (2.3, 2.6, -1.4)]
DMF = [0.8, 1.84]; DM = (0.8, 0.0, 1.84, 1.5)                # caja de encuadre del dormilón sentado
CUERDA = [I['trig'], [1.88, 1.6, -0.5], [1.7, 0.62, -0.5], [1.5, 0.36, -0.2], [1.1, 0.36, 0.9], [0.9, 0.4, 1.55], I['hand']]
# extras de fondo trabajando. FONDO_E: al fondo cuando la cámara mira hacia +x; FONDO_W: cuando mira hacia -x
FONDO_E = [dict(who="tl", foot=[6.0, 0.55], face="k_contento", pose=TAZA, look=[-10, 0], lean=-4), dict(who="vd", foot=[8.6, -0.25], face="k_esfuerzo", pose=PALA, lean=8, look=[-8, 6]),
           dict(who="ps", foot=[11.5, -0.62], face="k_chulo", pose=PRIS, look=[0, -12])]
# FONDO_B: al fondo de la bahía (planos con el dormilón en su caja, cámara yaw -100)
FONDO_B = [dict(who="vd", foot=[4.5, 1.8], face="k_esfuerzo", pose=PALA, lean=8, look=[-8, 6])]   # cae en el hueco entre los dos de delante
FONDO_B1 = [dict(who="tl", foot=[5.0, 2.25], face="k_contento", pose=TAZA, look=[-10, 0], lean=-4)]   # plano del dormilón solo
FONDO_W = [dict(who="tl", foot=[-8.0, 0.45], face="k_chulo", pose=TELEF, look=[10, 0]), dict(who="vd", foot=[-3.0, 0.35], face="k_contento", pose=REMUEVE, look=[-10, 4], lean=6),
           dict(who="ps", foot=[-15.3, -0.35], face="k_chulo", pose=CUBRE, look=[0, -10])]
def dormido(cara="k_contento", pose=DORMIDO, **k):
    d = dict(who="dmT", foot=DMF, face=cara, pose=pose, legIK=SIENTA, lean=-8, head=[0, -12, -8], zBias=.5); d.update(k); return d
cam_scope = [I['poste'][0] - .05, I['poste'][1] + .13, I['poste'][2] + .35]
dv0 = [AG[k] - I['poste'][k] for k in range(3)]; L0 = math.sqrt(sum(v * v for v in dv0)); dv0 = [v / L0 for v in dv0]
dv = [AG[k] - cam_scope[k] for k in range(3)]; L = math.sqrt(sum(v * v for v in dv)); dv = [v / L for v in dv]
cam_scope = [cam_scope[k] + dv[k] * 1.8 for k in range(3)]   # delante del parapeto: nada tapa la vista estrecha
HIDE_RIFLE = ["fusil", "cuerdas_poste", "poste", "cuerda"]
# ================= ESCENARIO Y REPARTO =================
shot("00a_escenario", dict(p=[-9, 6.2, 8.5], l=[2, 0.6, -2.5], fov=46), FONDO_W + [dormido()])
shot("00b_colina", dict(p=[1.5, 3.4, 1.2], l=[3, 7.5, -62], fov=26))
shot("00c_recibidor", dict(p=[-218.4, 1.45, 3.0], l=[-219.9, 1.25, -2.3], fov=40))
rep = [("dm", -3.0), ("sg", -1.9), ("pc", -0.8), ("fg", 0.2), ("gr", 1.3)]
shot("00d_reparto", EP([(x, 2.3, 4.2, H[w]) for w, x in rep], yaw=0, elev=4), [dict(who=w, foot=[x, 4.2], face=f, look=lk) for (w, x), f, lk in zip(rep, ["k_contento", "k_rabia", "k_chulo", "k_sorpresa", "k_contento"], [[8, 0], [-10, 0], [10, 0], [-8, 0], [-10, 0]])])
rep2 = [("tl", -2.2), ("vd", -1.1), ("ps", 0.0), ("en", 1.2)]
shot("00e_fondo_y_enemigo", EP([(x, 2.3, 4.2, H[w]) for w, x in rep2], yaw=0, elev=4), [dict(who=w, foot=[x, 4.2], face=f) for (w, x), f in zip(rep2, ["k_chulo", "k_contento", "k_chulo", "k_chulo"])])
# ================= HISTORIA =================
# 01 GANCHO (fotograma 0: el protagonista haciendo lo absurdo): en el escalón aprieta el último nudo del fusil al poste (polvo del nudo)
shot("01a_gancho_nudo", ep([(1.55, .55, -0.55, H['dm'])], extra=RIFLE, m=1.7),
     [dict(who="dm", foot=[1.55, -0.55], face="k_esfuerzo", pose=NUDO, lean=-6, head=[0, -10, 4], look=[8, -12])] + FONDO_E[:1],
     fx=[dict(t="polvo", p=[2.0, 2.95, -0.78], r=26, col="230,215,180")])
# 01a2 (v1d: «con un francotirador enemigo cazándolos» → SE VE): la cámara sigue la línea del fusil hasta la colina, sin corte:
# el cañón del enemigo asoma por el agujerito de la plancha y dispara (fogonazo y humo)
shot("01a2_francotirador", dict(p=[0.45, 3.2, -2.6], l=[AG[0], AG[1] - .1, AG[2]], fov=4.2, show=["ojo_canon"], hide=HIDE_RIFLE),
     fx=[dict(t="disparo", p=[AG[0], AG[1] - .006, AG[2] + .25], r=70), dict(t="humoD", p=[AG[0], AG[1], AG[2] + .3], ang=-1.9, r=30, n=6, sp=.6, rise=.4)])
# … una bala enemiga rebota en el saco junto a su cabeza: él ni se inmuta; los de atrás se agachan tapándose
shot("01b_gancho_bala", ep([(1.55, .55, -0.55, H['dm'])], extra=RIFLE, m=1.7),
     [dict(who="dm", foot=[1.55, -0.55], face="k_chulo", pose=NUDO, lean=-4, look=[8, -12]),
      dict(who="tl", foot=[6.0, 0.55], face="k_sorpresa", pose=CUBRE, legIK=AGACHA, lean=10, look=[-12, -6])],
     fx=[dict(t="chispa", p=[2.75, 2.5, -1.25], r=52), dict(t="polvo", p=[2.75, 2.5, -1.25], r=44)])
# … se sienta en su caja y se baja el gorro hasta los ojos, a echarse la siesta
shot("01c_gancho_gorro", dict(p=[-6.8, 1.75, -0.45], l=[0.8, 1.0, 1.84], fov=32),
     [dormido(cara="k_contento", pose=GORRO, lean=-4)])
# 02 PATADA: el sargento llega rojo de rabia (vapor), echa la pierna atrás… y le da en la bota (polvo, arco)
shot("02a_patada_prep", ep([DM, (1.35, 0, 0.25, H['sg'])], yaw=-100, m=2.1, elev=14),
     [dormido(), dict(who="sg", foot=[1.35, 0.25], face="k_rabia", pose=PUNOS, legIK=PATADA_PREP, lean=-8, head=[0, -10, -6], look=[12, 10])] + FONDO_B,
     fx=[dict(t="vapor", p=[1.35, 2.65, 0.25], r=34)])
shot("02b_patada_golpe", ep([DM, (1.2, 0, 0.55, H['sg'])], yaw=-100, m=2.1, elev=14),
     [dormido(lean=-2), dict(who="sg", foot=[1.2, 0.55], face="k_rabia", pose=SENALA_ABAJO, legIK=PATADA, lean=10, head=[0, 16, 8], look=[12, 12])],
     fx=[dict(t="vapor", p=[1.2, 2.65, 0.55], r=38), dict(t="polvo", p=[0.95, 0.3, 1.6], r=30), dict(t="arco", p=[1.2, 0.9, 0.55], r=120, a0=-.6, a1=.9)])
# … al fondo el grandullón asoma un casco en un palo: ¡ping!, agujero y vuelta; todos miran arriba
shot("02c_casco_palo", ep([DM, (1.3, 0, 0.3, H['sg']), (3.9, .55, -0.6, H['gr'])], yaw=-100, m=1.6, elev=14),
     [dormido(), dict(who="sg", foot=[1.3, 0.3], face="k_sorpresa", pose=QUIETO, lean=-10, head=[0, -16, -10], look=[10, -14]),
      dict(who="gr", foot=[3.9, -0.6], face="k_sorpresa", pose=CASCOPALO, lean=8, head=[0, 12, 6], look=[4, -16])],
     fx=[dict(t="chispa", p=[4.05, 3.8, -0.6], r=40)])
# 03 DEDO: sin levantarse el gorro, solo levanta un dedo; el sargento se queda de piedra (acercamiento lento)
shot("03_dedo", ep([DM, (1.25, 0, 0.35, H['sg'])], yaw=-100, fov=26, pies=1760, m=1.8),
     [dormido(pose=DEDO, lean=-6), dict(who="sg", foot=[1.25, 0.35], face="k_sorpresa", pose=QUIETO, lean=-12, head=[0, -18, -10], look=[12, 12])])
# 04 MILÍMETRO: pasa la tarde (la luz de mediodía se vuelve naranja); mueve el fusil un milímetro, mirando un solo punto
shot("04a_ajusta", ep([(1.55, .55, -0.55, H['dm'])], extra=RIFLE, m=1.7) | dict(mood=["mediodia", "otono", .5]),
     [dict(who="dm", foot=[1.55, -0.55], face="k_chulo", pose=NUDO, lean=-3, head=[0, -6, 4], look=[6, -12])] + FONDO_E[:1])
shot("04b_mira_salta", dict(p=cam_scope, l=[AG[0] + .9, AG[1] + .3, AG[2]], fov=2.6, hide=HIDE_RIFLE), fx=[dict(t="mira")])
# 05 CUERDA: se enrolla la cuerda en el dedo; el flaco pasa leyendo una carta, se engancha… y se queda a la pata coja; el fusil ni se mueve
shot("05a_cuerda_pasa", ep([DM, (0.7, 0, 0.45, H['fg'])], yaw=-100, m=2.1, elev=14),
     [dormido(pose=DORMIDO_CUERDA), dict(who="fg", foot=[0.7, 0.45], face="k_contento", pose=TAZA, legIK=ANDA, lean=4, look=[0, -6])], fx=[dict(t="cuerda", pts=CUERDA)])
shot("05b_cuerda_tropieza", ep([DM, (1.1, 0, 0.45, H['fg'])], yaw=-100, m=2.1, elev=14),
     [dormido(pose=DORMIDO_CUERDA), dict(who="fg", foot=[1.1, 0.45], face="k_sorpresa", pose=EQUILIBRIO, legIK=TROPIEZO, lean=-12, head=[0, -16, 4], look=[0, 14])],
     fx=[dict(t="cuerda", pts=CUERDA), dict(t="temblor", p=[1.1, 1.4, 0.45], r=70)])
# 06 BURLA: «Dormilón, ¿te traemos la almohada?»: el pecoso con la almohada, el grandullón con la manta…
shot("06a_burla_almohada", ep([DM, (0.2, 0, 0.35, H['pc']), (2.8, .55, -0.6, H['gr'])], yaw=-98, m=1.7, elev=14),
     [dormido(), dict(who="pc", foot=[0.2, 0.35], face="k_contento", pose=ALMOHADA, lean=8, head=[0, 18, 8], look=[12, 12]),
      dict(who="gr", foot=[2.8, -0.6], face="k_contento", pose=MANTA, lean=-8, head=[0, -16, -8], look=[-12, 12])],
     fx=[dict(t="cuerda", pts=CUERDA)])
# … y el flaco y el telefonista se parten de risa (de pie, doblados, manos en las rodillas), mirando al dormilón
shot("06b_burla_risa", ep([(-1.0, 0, -0.6, H['fg']), (-1.9, 0, 0.45, H['tl'])], m=2.4),
     [dict(who="fg", foot=[-1.0, -0.6], face="k_contento", pose=RODILLAS, legIK=LEG_RODILLAS, lean=9, head=[0, 14, 8], look=[12, 10]),
      dict(who="tl", foot=[-1.9, 0.45], face="k_contento", pose=RISA, lean=10, head=[0, 18, 8], look=[12, 6])],
     fx=[dict(t="temblor", p=[-1.0, 1.5, -0.45], r=80)])
# 07 PRISMÁTICOS: el sargento sube al escalón y mira la colina; lo que ve: la plancha de acero en la cresta
shot("07a_prismaticos", ep([(0.3, .55, -0.6, H['sg'])], extra=RIFLE, m=1.7),
     [dict(who="sg", foot=[0.3, -0.6], face="k_chulo", pose=PRIS, lean=-4, look=[0, -14])] + FONDO_E[:1])
shot("07b_vista_prismaticos", dict(p=[0.45, 3.2, -2.6], l=[AG[0], AG[1] - .13, AG[2]], fov=3.0, hide=HIDE_RIFLE), fx=[dict(t="prism")])
# 08 ENEMIGO: detrás de su plancha, tan tranquilo, con su café, retorciéndose el bigote; nuestras balas solo hacen chispas
EN = [PL[0] + .8, PL[2] - .6]   # sentado de lado junto a la plancha, el hombro pegado al canto
cam_en = dict(p=[PL[0] + 4.9, PL[1] + 2.0, PL[2] - 5.8], l=[PL[0] - .05, PL[1] + 1.25, PL[2] - .3], fov=34)   # más lejos: se ve él entero, la plancha y el agujero
shot("08a_enemigo_cafe", cam_en, [dict(who="en", foot=EN, face="k_chulo", pose=RETUERCE, legIK=SENTADO, lean=-8, head=[0, -10, -6], look=[-14, 0], zBias=.2)],
     fx=[dict(t="chispa", p=[PL[0] - .5, PL[1] + .55, PL[2] + .05], r=26)])
shot("08b_balas_plancha", dict(p=[PL[0] - 1.4, PL[1] + .9, PL[2] + 4.2], l=[PL[0], PL[1] + .5, PL[2]], fov=40),
     fx=[dict(t="chispa", p=[PL[0] - .3, PL[1] + .35, PL[2] + .06], r=60), dict(t="chispa", p=[PL[0] + .35, PL[1] + .62, PL[2] + .06], r=44), dict(t="polvo", p=[PL[0] - .3, PL[1] + .35, PL[2] + .1], r=40, col="200,200,196")])
shot("08c_enemigo_saluda", cam_en, [dict(who="en", foot=EN, face="k_contento", pose=SALUDA, legIK=SENTADO, lean=6, head=[0, 14, 8], look=[-14, -4], zBias=.2)],
     fx=[dict(t="chispa", p=[PL[0] + .4, PL[1] + .7, PL[2] + .05], r=24)])
# 08d (v1d: «Mira y dispara por un agujerito» → SE VE): pegado a la chapa, apunta con el fusil metido en el agujero
shot("08d_apunta_agujero", dict(p=[PL[0] + 3.4, PL[1] + 1.55, PL[2] - 3.6], l=[PL[0] + .15, PL[1] + .85, PL[2] - .25], fov=30, show=["ojo_canon"]),
     [dict(who="en", foot=[PL[0] + .7, PL[2] - .75], face="k_chulo", pose=APUNTA, legIK=SENTADO, lean=-14, head=[0, -16, -10], look=[-18, 0], zBias=.2)])
# 09 AGUJERITO: la cámara se acerca al agujero del tamaño de una moneda (se para la música)
shot("09_agujero", dict(p=[AG[0] - dv[0] * 3.2 + .4, AG[1] - dv[1] * 3.2 - .05, AG[2] - dv[2] * 3.2], l=[AG[0], AG[1] - .14, AG[2]], fov=31))   # 3/4: se ve el canto grueso del agujero y los sacos
# 10–11 CORTE 1 · CASA: en pijama mira por la mirilla: luz… alguien pone el ojo fuera: negro, se lleva un susto
cam_casa = dict(p=[-218.4, 1.45, 3.0], l=[-219.9, 1.25, -2.3], fov=40)
shot("10_mirilla_luz", cam_casa, [dict(who="dmP", foot=[-220.35, -1.95], face="k_contento", lean=10, head=[0, 14, 6], look=[14, -4])], fx=[dict(t="brillo", p=MI, r=26)])
shot("11_mirilla_oscura", cam_casa | dict(show=["ojo_mirilla"]), [dict(who="dmP", foot=[-220.35, -1.6], face="k_sorpresa", pose=UP, lean=-10, head=[0, -14, -8], look=[14, -4])],
     fx=[dict(t="temblor", p=[-220.35, 1.9, -1.6], r=90)])
# 12 CORTE 2 · vuelta a la trinchera: por la mira, el agujero de la plancha brilla como una lucecita
shot("12_lucecita", dict(p=cam_scope, l=AG, fov=2.6, hide=HIDE_RIFLE), fx=[dict(t="mira"), dict(t="brillo", px=[540, 900], r=22)])
# 13 EL SARGENTO VIGILA la lucecita: ojo en la mira, una gota de sudor, latido; el dormilón ronca en su caja … y la lucecita SE APAGA
shot("13a_vigila", ep([(1.5, .55, -0.55, H['sg'])], extra=RIFLE, m=1.7),
     [dict(who="sg", foot=[1.5, -0.55], face="k_sorpresa", pose=MIRA, lean=-8, head=[0, -10, 4], look=[8, -8])] + FONDO_E[:1],
     fx=[dict(t="cuerda", pts=CUERDA), dict(t="gota", p=[1.25, 2.95, -0.55], r=20), dict(t="latido", a=.35)])
shot("13b_se_apaga", dict(p=cam_scope, l=AG, fov=2.6, show=["ojo_plancha"], hide=HIDE_RIFLE), fx=[dict(t="mira"), dict(t="latido", a=.5)])
# 14 NO LE DESPIERTA: agarra él la cuerda… y tira: fogonazo
shot("14a_agarra_cuerda", ep([DM, (1.0, 0, 0.25, H['sg'])], yaw=-100, m=2.1, elev=14),
     [dormido(), dict(who="sg", foot=[1.0, 0.25], face="k_rabia", pose=TIRA_PREP, legIK=AGACHA, lean=10, head=[0, 12, 6], look=[12, 10])], fx=[dict(t="cuerda", pts=CUERDA)])
# DISPARO en tres tiempos (v4, el usuario: «mejorar mucho la animación de disparo»): tirón (anticipación) → disparo (fogonazo, retroceso, onda, polvo) → humo
MUZ = [round(I['poste'][k] + dv0[k] * 1.0, 3) for k in range(3)]
MUZ2 = [MUZ[k] + dv0[k] * 2.0 for k in range(3)]
CUERDA_TENSA = CUERDA[:2] + [[1.5, 1.0, -0.4], [1.0, 0.95, 0.15], [0.9, 1.05, 0.28]]
shot("14b_tira", ep([DM, (0.75, 0, 0.2, H['sg'])], yaw=-100, m=2.1, elev=14),
     [dormido(), dict(who="sg", foot=[0.75, 0.2], face="k_esfuerzo", pose=TIRA, lean=-16, head=[0, -18, -8], look=[12, -8], legIK=AGACHA)],
     fx=[dict(t="cuerda", pts=CUERDA_TENSA), dict(t="temblor", p=[1.6, 1.9, -0.45], r=60)])
shot("14c_disparo", dict(p=[2.75, 3.1, 0.15], l=[1.85, 2.7, -3.2], fov=40, flash=2.0, offs={"fusil": [-0.001, -0.008, 0.07]}),
     fx=[dict(t="cuerda", pts=CUERDA_TENSA), dict(t="onda", p=MUZ, r=190), dict(t="disparo", p=MUZ, p2=MUZ2, r=120),
         dict(t="humoD", p=MUZ, p2=MUZ2, r=46, n=7, sp=.7, rise=.3), dict(t="polvo", p=[2.3, 2.45, -1.25], r=44, col="214,196,150"), dict(t="polvo", p=[1.6, 2.5, -1.2], r=34, col="214,196,150")])
shot("14d_humo", ep([DM, (0.75, 0, 0.2, H['sg'])], yaw=-100, m=2.1, elev=14),
     [dormido(), dict(who="sg", foot=[0.75, 0.2], face="k_sorpresa", pose=CUBRE, legIK=AGACHA, lean=8, head=[0, 10, 6], look=[-10, -10])],
     fx=[dict(t="cuerda", pts=CUERDA), dict(t="humoD", p=[1.75, 2.75, -0.2], ang=-.4, r=60, n=10, sp=1.1, rise=1.6), dict(t="humoD", p=[1.3, 2.5, 0.4], ang=-.2, r=32, n=6, sp=.8, col="226,220,206")])
# 15 LA BALA DORADA (como el 82): la cámara la sigue… entra por el agujerito: estrella sin letras; el gorro y el fusil del enemigo salen volando
shot("15a_bala_sigue", dict(p=[AG[0] - dv[0] * 9 + .5, AG[1] - dv[1] * 9 + .3, AG[2] - dv[2] * 9], l=AG, fov=30),
     fx=[dict(t="bala", px0=[700, 1400], px1=[555, 990], w=26, s=1.4), dict(t="velocidad", r0=420)])
shot("15b_entra_agujero", dict(p=[AG[0] - dv[0] * 1.6, AG[1] - dv[1] * 1.6 + .02, AG[2] - dv[2] * 1.6], l=AG, fov=24),
     fx=[dict(t="bala", px0=[600, 1300], px1=[548, 1000], w=20, s=.9), dict(t="estrella", px=[540, 960], r=120)])
HAT_FLY = [EN[0] + .35, PL[1] + 2.15, EN[1] - .25]
shot("15c_impacto_vuela", cam_en | dict(l=[PL[0] + .55, PL[1] + 1.25, PL[2] - .3]),
     [dict(who="en", foot=EN, face="k_sorpresa", pose=VUELA, legIK=SENTADO, lean=-22, head=[0, -24, -12], noHat=True, zBias=.2),
      dict(hatOf="en", foot=HAT_FLY, rot=38, noCast=True)],
     fx=[dict(t="estrella", p=[AG[0], AG[1], AG[2] - .05], r=90), dict(t="fusil", px=[330, 560], ang=-.7, s=.9)])
# 16 FINAL: la lucecita vuelve a brillar; el dormilón ni se entera; el sargento le pone la almohada detrás de la cabeza; los demás celebran en silencio
shot("16a_lucecita_otra_vez", dict(p=cam_scope, l=AG, fov=2.6, hide=HIDE_RIFLE), fx=[dict(t="mira"), dict(t="brillo", px=[540, 900], r=30)])
shot("16b_final", ep([DM, (0.25, 0, 0.3, H['sg']), (2.6, .55, -0.6, H['pc'])], yaw=-98, fov=34, m=1.7, elev=14),
     [dormido(), dict(who="sg", foot=[0.25, 0.3], face="k_contento", pose=ALMOHADA_PON, lean=12, head=[0, 18, 8], look=[12, 14]),
      dict(who="pc", foot=[2.6, -0.6], face="k_contento", pose=UP, lean=-6, head=[0, -12, -6], look=[-12, 8])], fx=[dict(t="cuerda", pts=CUERDA)])
json.dump(P, open('planos86.json', 'w'), indent=0); print(len(P), 'planos')
