# Planos de los bocetos del 86 · EL DORMILÓN (genera planos86.json para boc86.js). Escenario: trinchera86.py (otoño) + scene86.js. Reparto: chars86_2d.js.
# Coordenadas: x a lo largo de la trinchera, enemigo hacia -z. Bahía principal x -20..13, suelo de tarimas y≈0.15, escalón de tiro en z≈-0.74 (y≈0.55).
# POSTE con el fusil en (2.0, -0.78); la cuerda baja del gatillo, cruza la trinchera y llega a la mano del dormilón (manta en x≈0.7, z≈0.5).
# PLANCHA enemiga en la cresta (3, ~9.8, -61.4); AGUJERO en (3, 10.59, -62). RECIBIDOR con la puerta y la mirilla en x≈-220 (mirilla -219.7, 1.6, -2.33).
# Reparto: dm = EL DORMILÓN (dmT = con el gorro tapándole los ojos, dmP = en pijama en casa) · sg = sargento · pc = el pecoso · fg = el flaco de las gafas
#          gr = el grandullón · fondo: tl = telefonista, vd = el de la venda (cafetera), ps = el del periscopio · en = francotirador enemigo
import json
from encuadre86 import encuadre_pies as EP
H = {'dm': 1.92, 'dmT': 1.92, 'dmP': 1.92, 'sg': 1.88, 'pc': 1.80, 'fg': 1.86, 'gr': 1.86, 'tl': 1.80, 'vd': 1.82, 'ps': 1.84, 'en': 1.84}
I = json.load(open('../blender/trinchera86_info.json'))
AG = I['agujero']; PL = I['plancha']; MI = I['mirilla']; MZ = [AG[0], AG[1], I['plancha'][2] + .03]   # agujero en la cara de la plancha
UP = {"L": {"d": [300, -470], "hand": "fist"}, "R": {"d": [300, -470], "hand": "fist"}}
NUDO = {"L": {"d": [60, -430], "hand": "fist", "front": 1}, "R": {"d": [140, -470], "hand": "fist", "front": 1}}       # aprieta el nudo arriba, en el fusil
SENALA = {"L": {"d": [-10, 470]}, "R": {"d": [470, -180], "hand": "fist"}}
SENALA_ABAJO = {"L": {"d": [-10, 470]}, "R": {"d": [430, 220], "hand": "fist"}}
DEDO = {"L": {"d": [-10, 470]}, "R": {"d": [60, -480], "hand": "fist"}}                                                 # levanta un dedo (mano arriba)
RISA = {"L": {"d": [-200, 290], "front": 1, "out": "down"}, "R": {"d": [470, -160], "hand": "fist"}}
RISA2 = {"L": {"d": [380, -300], "hand": "fist"}, "R": {"d": [-150, 320], "front": 1}}
PRIS = {"L": {"d": [-90, -560], "hand": "fist", "front": 1}, "R": {"d": [-90, -560], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}}
CASCOPALO = {"L": {"d": [-10, 470]}, "R": {"d": [120, -560], "hand": "fist", "prop": "cascoPaloAgujero", "ps": .9}}
ALMOHADA = {"L": {"d": [200, -120], "hand": "fist", "front": 1}, "R": {"d": [380, -220], "hand": "fist", "prop": "almohada", "ps": .8, "front": 1}}
MANTA = {"L": {"d": [-10, 470]}, "R": {"d": [330, -200], "hand": "fist", "prop": "manta", "ps": .8}}
TAZA = {"L": {"d": [-10, 470]}, "R": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}}
RETUERCE = {"L": {"d": [-120, -300], "hand": "fist", "front": 1}, "R": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}}
SALUDA = {"L": {"d": [-10, 470]}, "R": {"d": [330, -430], "hand": "fist"}}
EQUILIBRIO = {"L": {"d": [380, -60], "hand": "fist"}, "R": {"d": [380, -60], "hand": "fist"}}
TELEF = {"L": {"d": [-10, 470]}, "R": {"d": [40, -440], "hand": "fist", "out": "out"}}
REMUEVE = {"L": {"d": [-10, 470]}, "R": {"d": [380, 80], "hand": "fist", "prop": "cucharon", "ps": .8, "front": 1}}
PERIS = {"L": {"d": [60, -460], "hand": "fist", "front": 1}, "R": {"d": [60, -460], "hand": "fist", "front": 1}}
TIRA = {"L": {"d": [-10, 470]}, "R": {"d": [-260, 200], "hand": "fist", "front": 1}}                                   # tira de la cuerda hacia atrás
MIRA = {"L": {"d": [120, -300], "hand": "fist", "front": 1}, "R": {"d": [160, -260], "hand": "fist", "front": 1}}      # agarrado al fusil, ojo en la mira
DORMIDO = {"L": {"d": [-60, 470]}, "R": {"d": [-60, 470]}}
DORMIDO_DEDO = {"L": {"d": [-60, 470]}, "R": {"d": [460, -40], "hand": "fist"}}                                        # tumbado: «brazo arriba» = hacia el cielo
PATADA = {"hip": [0, 0], "L": [0, 0], "R": [60, -170], "knee": "R"}
TROPIEZO = {"hip": [0, 40], "L": [0, 0], "R": [-70, -230], "knee": "R"}
SENTADO = {"hip": [0, 520], "L": [-120, 0], "R": [120, 0], "kneeOut": .9}
P = []
def shot(name, c, chars=(), t=2, **k):
    c = dict(c); d = dict(name=name, t=t, chars=list(chars)); d.update(c); d.update(k); P.append(d)
# extras de fondo trabajando en la trinchera. FONDO_E: al fondo cuando la cámara mira hacia +x (yaw -90); FONDO_W: cuando mira hacia -x (yaw 90)
PALA = {"L": {"d": [120, 330], "front": 1}, "R": {"d": [260, 260], "hand": "fist", "prop": "pala", "ps": .75, "front": 1}}
FONDO_E = [dict(who="tl", foot=[6.0, 0.45], face="k_contento", pose=TAZA, look=[-10, 0]), dict(who="vd", foot=[7.8, 0.2], face="k_chulo", pose=PALA, look=[-8, 6]),
           dict(who="ps", foot=[10.0, -0.62], face="k_chulo", pose=PRIS, look=[0, -12])]
FONDO_W = [dict(who="tl", foot=[-8.0, 0.45], face="k_chulo", pose=TELEF, look=[10, 0]), dict(who="vd", foot=[-3.0, 0.35], face="k_contento", pose=REMUEVE, look=[-10, 4]),
           dict(who="ps", foot=[-15.3, -0.35], face="k_chulo", pose=PERIS, look=[0, -10])]
FONDO = FONDO_W
SENTADO_CAJA = {"hip": [0, 600], "L": [-110, 0], "R": [110, 0], "kneeOut": .9}
# EL DORMILÓN dormido SENTADO en su caja contra la pared de atrás, el gorro tapándole los ojos; la cuerda llega a su mano
def dormido(cara="k_contento", pose=DORMIDO, x=0.8, z=0.42, **k):
    d = dict(who="dmT", foot=[x, z], face=cara, pose=pose, legIK=SENTADO_CAJA, lean=-6, head=[0, -10, -6], zBias=.5); d.update(k); return d
RIFLE = [(2.0, 2.75, -0.78), (2.2, 2.6, -1.5)]
def ep(cs, yaw=-90, elev=5, fov=40, pies=1680, extra=(), **k):
    return EP([(c[0], c[1], c[2], c[3]) for c in cs], yaw=yaw, elev=elev, fov=fov, pies=pies, extra=extra, **k)
cam_scope = [I['poste'][0] - .05, I['poste'][1] + .13, I['poste'][2] + .35]
HIDE_RIFLE = ["fusil", "cuerdas_poste", "poste", "cuerda"]
import math
dv = [AG[k] - cam_scope[k] for k in range(3)]; L = math.sqrt(sum(v * v for v in dv)); dv = [v / L for v in dv]
cam_scope = [cam_scope[k] + dv[k] * 1.8 for k in range(3)]   # delante del parapeto: nada tapa la vista estrecha
CUERDA = [I['trig'], [1.88, 1.6, -0.5], [1.7, 0.62, -0.5], [1.4, 0.36, -0.2], [0.95, 0.36, 0.15], I['hand']]
# ---------- escenario y reparto ----------
shot("e1_escenario", dict(p=[-9, 6.2, 8.5], l=[2, 0.6, -2.5], fov=46), FONDO_W)
shot("e1b_colina", dict(p=[1.5, 3.4, 1.2], l=[3, 7.5, -62], fov=26))
shot("e1c_recibidor", dict(p=[-218.2, 1.5, 1.2], l=[-219.8, 1.3, -2.4], fov=48))
rep = [("dm", -3.0), ("sg", -1.9), ("pc", -0.8), ("fg", 0.2), ("gr", 1.3)]
shot("e2_reparto", EP([(x, 2.3, 4.2, H[w]) for w, x in rep], yaw=0, elev=4), [dict(who=w, foot=[x, 4.2], face=f) for (w, x), f in zip(rep, ["k_contento", "k_rabia", "k_chulo", "k_sorpresa", "k_contento"])])
rep2 = [("tl", -2.2), ("vd", -1.1), ("ps", 0.0), ("en", 1.2)]
shot("e3_fondo_enemigo", EP([(x, 2.3, 4.2, H[w]) for w, x in rep2], yaw=0, elev=4), [dict(who=w, foot=[x, 4.2], face=f) for (w, x), f in zip(rep2, ["k_chulo", "k_contento", "k_chulo", "k_chulo"])])
# ---------- historia ----------
# b1 GANCHO: subido al escalón, aprieta el último nudo del fusil al poste; una bala enemiga rebota en el saco de al lado
shot("b1_gancho", ep([(1.55, .55, -0.55, H['dm'])], extra=RIFLE),
     [dict(who="dm", foot=[1.55, -0.55], face="k_contento", pose=NUDO, lean=-4, head=[0, -8, 4], look=[8, -10])] + FONDO_E,
     fx=[dict(t="chispa", p=[2.9, 2.45, -1.25], r=46), dict(t="polvo", p=[2.9, 2.45, -1.25], r=40)])
# b2 PATADA: dormido en su caja; el sargento le da una patada en la bota (rabia, vapor); al fondo uno asoma un casco en un palo: agujero
shot("b2_patada", ep([(0.8, 0, 0.42, 1.75), (2.2, 0, -0.3, H['sg'])], extra=RIFLE),
     [dormido(), dict(who="sg", foot=[2.2, -0.3], face="k_rabia", pose=SENALA_ABAJO, legIK=PATADA, lean=8, head=[0, 14, 8], look=[10, 10]),
      dict(who="gr", foot=[4.6, -0.55], face="k_sorpresa", pose=CASCOPALO, look=[0, -12])] + FONDO_E[1:],
     fx=[dict(t="vapor", p=[2.2, 2.6, -0.3], r=34), dict(t="chispa", p=[4.75, 3.35, -0.55], r=30)])
# b3 DEDO: ni se levanta el gorro: solo levanta un dedo; el sargento se queda con la boca abierta
shot("b3_dedo", dict(p=[-4.6, 2.0, 0.1], l=[1.2, 1.15, 0.0], fov=40),
     [dormido(pose=DEDO), dict(who="sg", foot=[1.5, -0.3], face="k_sorpresa", lean=-6, head=[0, -10, -6], look=[12, 12])] + FONDO_E[:1])
# b4 MILÍMETRO: el sol baja; mueve el fusil un milímetro; vista por la mira saltando hacia la colina
shot("b4_ajusta", ep([(1.55, .55, -0.55, H['dm'])], extra=RIFLE) | dict(mood=["mediodia", "otono", .6]),
     [dict(who="dm", foot=[1.55, -0.55], face="k_chulo", pose=NUDO, lean=-3, look=[6, -12])] + FONDO_E[:2])
shot("b4b_mira", dict(p=cam_scope, l=[AG[0] + .9, AG[1] + .3, AG[2]], fov=2.6, hide=HIDE_RIFLE), fx=[dict(t="mira")])
# b5 CUERDA: la cuerda va del gatillo a su dedo cruzando la trinchera; el flaco casi tropieza y se queda a la pata coja
shot("b5_cuerda", ep([(0.8, 0, 0.42, 1.75), (-0.8, 0, -0.45, H['fg'])], extra=RIFLE),
     [dormido(), dict(who="fg", foot=[-0.8, -0.45], face="k_sorpresa", pose=EQUILIBRIO, legIK=TROPIEZO, lean=-10, head=[0, -14, 4], look=[0, 14])] + FONDO_E,
     fx=[dict(t="cuerda", pts=CUERDA)])
# b6 BURLA: «Dormilón, ¿te traemos la almohada?» — el pecoso con la almohada, el grandullón con la manta, el flaco se parte de risa
shot("b6_burla", ep([(0.8, 0, 0.42, 1.75), (-0.3, 0, -0.35, H['pc']), (2.0, 0, -0.1, H['gr']), (-1.2, 0, 0.45, H['fg'])]),
     [dormido(), dict(who="pc", foot=[-0.3, -0.35], face="k_contento", pose=ALMOHADA, lean=6, head=[0, 16, 8], look=[10, 12]),
      dict(who="gr", foot=[2.0, -0.1], face="k_contento", pose=MANTA, lean=-6, head=[0, -14, -8], look=[-10, 12]),
      dict(who="fg", foot=[-1.2, 0.45], face="k_contento", pose=RISA, lean=12, head=[0, 22, 8], look=[12, 8])] + FONDO_E[:1])
# b7 PRISMÁTICOS: el sargento en el escalón mira la colina con los prismáticos
shot("b7_prismaticos", ep([(0.4, .55, -0.6, H['sg'])]),
     [dict(who="sg", foot=[0.4, -0.6], face="k_chulo", pose=PRIS, lean=-4, look=[0, -14])] + FONDO_E[:2])
shot("b7b_vista_prism", dict(p=[0.45, 3.2, -2.6], l=[PL[0], PL[1] + .55, PL[2]], fov=5.5, hide=HIDE_RIFLE), fx=[dict(t="prism")])
# b8 ENEMIGO: detrás de su plancha, tan tranquilo: café en la mano, se retuerce el bigote; nuestras balas hacen chispas en la plancha
shot("b8_enemigo", dict(p=[PL[0] + 2.6, PL[1] + 1.6, PL[2] - 3.4], l=[PL[0] - .1, PL[1] + .6, PL[2] - .2], fov=50),
     [dict(who="en", foot=[PL[0] + .25, PL[2] - .75], dy=-.05, face="k_chulo", pose=RETUERCE, legIK=SENTADO, lean=-6, look=[-12, 0], zBias=.2)],
     fx=[dict(t="chispa", p=[PL[0] - .45, PL[1] + .4, PL[2] + .1], r=30), dict(t="chispa", p=[PL[0] + .5, PL[1] + .7, PL[2] + .1], r=24)])
shot("b8b_balas", dict(p=[PL[0] - 1.4, PL[1] + .9, PL[2] + 4.2], l=[PL[0], PL[1] + .5, PL[2]], fov=40),
     fx=[dict(t="chispa", p=[PL[0] - .3, PL[1] + .35, PL[2] + .06], r=60), dict(t="chispa", p=[PL[0] + .35, PL[1] + .62, PL[2] + .06], r=44)])
# b9 AGUJERITO: la cámara se acerca al agujero (del tamaño de una moneda); se para la música
shot("b9_agujero", dict(p=[AG[0] - dv[0] * 2.2, AG[1] - dv[1] * 2.2, AG[2] - dv[2] * 2.2], l=AG, fov=16))
# b10 CORTE 1 · CASA: el dormilón en pijama mira por la mirilla: se ve luz
shot("b10_mirilla_luz", dict(p=[-218.4, 1.45, 3.0], l=[-219.9, 1.25, -2.3], fov=40),
     [dict(who="dmP", foot=[-220.35, -1.95], face="k_contento", lean=10, head=[0, 14, 6], look=[14, -4])], fx=[dict(t="brillo", p=MI, r=26)])
# b11 alguien pone el ojo al otro lado: la mirilla se pone negra; se lleva un susto
shot("b11_mirilla_oscura", dict(p=[-218.4, 1.45, 3.0], l=[-219.9, 1.25, -2.3], fov=40, show=["ojo_mirilla"]),
     [dict(who="dmP", foot=[-220.35, -1.6], face="k_sorpresa", pose=UP, lean=-8, head=[0, 12, 6], look=[-14, -6])])
# b12 CORTE 2 · vuelta a la trinchera: el agujero de la plancha brilla como una lucecita (por la mira)
shot("b12_lucecita", dict(p=cam_scope, l=AG, fov=1.6, hide=HIDE_RIFLE), fx=[dict(t="mira"), dict(t="brillo", px=[540, 900], r=22)])
# b13 EL SARGENTO VIGILA: ojo en la mira, sudando, latido; el dormilón ronca en su caja
shot("b13_vigila", ep([(0.8, 0, 0.42, 1.75), (1.5, .55, -0.55, H['sg'])], extra=RIFLE),
     [dormido(), dict(who="sg", foot=[1.5, -0.55], face="k_sorpresa", pose=MIRA, lean=-8, head=[0, -10, 4], look=[8, -8])] + FONDO_E[:1],
     fx=[dict(t="gota", p=[1.25, 2.95, -0.55], r=20), dict(t="latido", a=.4)])
shot("b13b_se_apaga", dict(p=cam_scope, l=AG, fov=1.6, show=["ojo_plancha"], hide=HIDE_RIFLE), fx=[dict(t="mira"), dict(t="latido", a=.5)])
# b14 TIRA DE LA CUERDA: no despierta al dormilón; fogonazo; la cámara seguirá a la bala dorada
shot("b14_disparo", ep([(0.8, 0, 0.42, 1.75), (0.0, 0, 0.0, H['sg'])], extra=RIFLE),
     [dormido(), dict(who="sg", foot=[0.0, 0.0], face="k_rabia", pose=TIRA, lean=-10, head=[0, -14, -6], look=[12, -8])] + FONDO_E[:1],
     fx=[dict(t="fogonazo", p=[2.6, 2.95, -1.75], r=150, ang=-.4)])
shot("b14b_bala", dict(p=[AG[0] - dv[0] * 9 + .5, AG[1] - dv[1] * 9 + .3, AG[2] - dv[2] * 9], l=AG, fov=30),
     fx=[dict(t="bala", px0=[700, 1400], px1=[555, 990], w=26, s=1.4), dict(t="velocidad", r0=420)])
shot("b15_impacto", dict(p=[PL[0] + 1.8, PL[1] + 1.5, PL[2] - 3.2], l=[PL[0], PL[1] + .6, PL[2] - .4], fov=50),
     [dict(who="en", foot=[PL[0] + .25, PL[2] - .95], face="k_sorpresa", pose=UP, legIK=SENTADO, lean=-14, head=[0, -20, -10], zBias=.2)],
     fx=[dict(t="estrella", p=[PL[0] + .1, PL[1] + 1.25, PL[2] - .8], r=150)])
# b16 FINAL: la lucecita vuelve a brillar; el dormilón ni se entera; el sargento le pone la almohada detrás de la cabeza
shot("b16_final", dict(p=[-5.0, 2.0, 0.1], l=[1.0, 1.15, 0.0], fov=40),
     [dormido(), dict(who="sg", foot=[0.1, -0.1], face="k_contento", pose=ALMOHADA, lean=10, head=[0, 18, 8], look=[10, 14]),
      dict(who="pc", foot=[2.2, -0.4], face="k_sorpresa", look=[-12, 8])] + FONDO_E[:2])
# la cuerda del gatillo a la mano se dibuja también en 2D encima (en 3D es tan fina que no se lee)
for s_ in P:
    if any(c.get('who') == 'dmT' for c in s_['chars']) and not any(f.get('t') == 'cuerda' for f in s_.get('fx', [])): s_['fx'] = [dict(t='cuerda', pts=CUERDA)] + s_.get('fx', [])
json.dump(P, open('planos86.json', 'w'), indent=0); print(len(P), 'planos')
