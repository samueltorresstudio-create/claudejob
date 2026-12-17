# Planos de los bocetos del 88 · EL ARPISTA (órgano de 25 fusiles). Genera planos88.json para boc88.js. Escenario: trinchera88.py (otoño) + scene88.js. Reparto: chars88_2d.js.
# Coordenadas: x a lo largo de la trinchera, enemigo hacia -z. TABLA-ARPA en (2.0, 2.62, -0.78) sobre el parapeto (cañones en abanico hacia -z). Colina enemiga en z≈-62.
# Reparto: ar = EL ARPISTA · sg sargento · bo/gr/fg nuestros de fondo · ca capitán enemigo (pincho, monóculo, café y prismáticos) · e1/e2/e3 atacantes
import json, math
from encuadre88 import encuadre_pies as EP
H = {'ar': 1.82, 'sg': 1.88, 'bo': 1.78, 'gr': 1.86, 'fg': 1.86, 'ca': 1.90, 'e1': 1.80, 'e2': 1.84, 'e3': 1.86}
I = json.load(open('../blender/trinchera88_info.json'))
AX, AY, AZ = I['arpa']
PL = I['plancha']; CAPY = PL[1] + .12
import random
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
# ---------- extras 88 ----------
CRANK = {"L": {"d": [-10, 470]}, "R": {"d": [200, -540], "hand": "fist", "front": 1}}
CLAVA = {"L": {"d": [120, -300], "hand": "fist", "front": 1}, "R": {"d": [260, -380], "hand": "fist", "front": 1}}
MARTILLO = {"L": {"d": [160, -120], "hand": "fist", "front": 1}, "R": {"d": [300, -460], "hand": "fist", "front": 1}}
CAFE = {"L": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}, "R": {"d": [-90, -560], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}}
SALTA = {"L": {"d": [330, -420], "hand": "fist"}, "R": {"d": [330, -420], "hand": "fist"}}
CORRE = {"hip": [0, 20], "L": [-90, -40], "R": [100, 0], "knee": "L"}
CAE = {"hip": [0, 0], "L": [0, 0], "R": [0, 0]}
STEP = .55
def muzzle(i):
    a = -.5 + 1.0 * i / 24; d = (math.sin(a), 0, -math.cos(a))
    p0 = (AX + (i - 12) * .09, AY, AZ + .4)
    return [round(p0[k] + d[k] * 1.35, 3) for k in range(3)]
MUZ = [muzzle(i) for i in range(25)]
HIDE = ["fusil", "cuerdas_poste", "poste", "cuerda", "plancha", "nido", "ojo_", "puesto_enemigo"]
def S(name, cam, chars=(), **k):
    cam = dict(cam); cam['hide'] = HIDE + cam.get('hide', []); shot(name, cam, chars, **k)
ARP = lambda x=AX + 2.4: [x, STEP, -0.1, H['ar']]
def ar(cara="k_chulo", pose=CRANK, foot=None, **k):
    d = dict(who="ar", foot=foot or [AX + 2.4, 0.35], face=cara, pose=pose, lean=-4, look=[-8, -6]); d.update(k); return d
FOND = [dict(who="bo", foot=[-5.5, 0.4], face="k_contento", pose=TAZA, look=[10, 0], lean=-4), dict(who="gr", foot=[-9.0, -0.5], face="k_chulo", pose=QUIETO, look=[8, 0])]
# ================= ESCENARIO Y REPARTO =================
S("00a_escenario", dict(p=[-8.5, 5.4, 7.5], l=[2.2, 1.8, -1.5], fov=44), FOND + [ar(foot=[AX + 2.4, 0.35]), dict(who="sg", foot=[-1.0, 0.3], face="k_rabia", pose=PUNOS, look=[12, 0])])
S("00b_la_tabla", dict(p=[AX + 1.2, AY + 2.0, AZ + 3.6], l=[AX, AY + .1, AZ - .6], fov=44))
S("00c_la_tabla_lado", dict(p=[AX + 4.5, AY + 1.3, AZ + 1.0], l=[AX, AY, AZ - .4], fov=40))
S("00d_colina_capitan", dict(p=[-3.0, 4.0, -40], l=[1.5, 8.4, -62], fov=26),
  [dict(who="ca", foot=[1.0, CAPY, -61.4], face="k_chulo", pose=CAFE, look=[-8, 8], H=1.9)])
rep = [("ar", -3.0), ("sg", -1.9), ("bo", -0.8), ("gr", 0.3), ("fg", 1.4)]
S("00e_reparto", EP([(x, 2.3, 4.2, H[w]) for w, x in rep], yaw=0, elev=4), [dict(who=w, foot=[x, 4.2], face=f, look=lk) for (w, x), f, lk in zip(rep, ["k_chulo", "k_rabia", "k_contento", "k_sorpresa", "k_contento"], [[8, 0], [-10, 0], [10, 0], [-8, 0], [-10, 0]])])
rep2 = [("ca", -2.0), ("e1", -0.9), ("e2", 0.2), ("e3", 1.3)]
S("00f_enemigos", EP([(x, 2.3, 4.2, H[w]) for w, x in rep2], yaw=0, elev=4), [dict(who=w, foot=[x, 4.2], face=f) for (w, x), f in zip(rep2, ["k_chulo", "k_rabia", "k_sorpresa", "k_chulo"])])
# ================= HISTORIA =================
# 01 GANCHO (entrada extravagante): los cañones salen volando de una caja y se clavan de uno en uno en la tabla; la manivela se atornilla sola
S("01a_gancho_canones_vuelan", dict(p=[AX + 2.6, AY + 1.0, AZ + 3.3], l=[AX, AY + .3, AZ - .2], fov=40),
  [ar(pose=CLAVA, cara="k_esfuerzo", foot=[AX - 1.7, 0.4], look=[8, -8])],
  fx=[dict(t="fusil", px=[190, 430], ang=-.9, s=.8), dict(t="fusil", px=[420, 330], ang=-.5, s=.8), dict(t="fusil", px=[690, 300], ang=.2, s=.8), dict(t="polvo", p=[AX, AY, AZ + .4], r=40, col="230,215,180")])
S("01b_gancho_clavados", dict(p=[AX + 1.2, AY + .75, AZ + 2.0], l=[AX, AY + .1, AZ - .3], fov=38),
  [ar(pose=CLAVA, cara="k_esfuerzo", foot=[AX - 1.5, 0.35], look=[8, -8])],
  fx=[dict(t="chispa", p=[AX - .3, AY + .1, AZ + .5], r=34), dict(t="polvo", p=[AX + .3, AY, AZ + .5], r=34, col="230,215,180")])
S("01c_gancho_manivela", dict(p=[AX + 3.2, AY + .9, AZ + 2.6], l=[AX + .9, AY - .1, AZ + .3], fov=30),
  [ar(pose=CRANK, cara="k_chulo")], fx=[dict(t="chispa", p=[AX + .92, AY + .08, AZ + .55], r=26)])
# 02 SARGENTO golpea la tabla
S("02a_sargento_golpe", ep([(AX + 2.4, 0, 0.35, H['ar']), (AX - .6, STEP, -0.35, H['sg'])], yaw=-35, m=1.9, elev=8),
  [ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.4, 0.35], look=[-8, -4]), dict(who="sg", foot=[AX - .6, -0.35], face="k_rabia", pose=SENALA_ABAJO, lean=8, head=[0, 14, 6], look=[12, 8])],
  fx=[dict(t="vapor", p=[AX - .6, 2.5, -0.35], r=36), dict(t="polvo", p=[AX - .3, AY - .1, AZ + .4], r=34, col="200,185,150")])
S("02b_sargento_grita", ep([(AX + 2.4, 0, 0.35, H['ar']), (AX - .6, STEP, -0.35, H['sg'])], yaw=-35, m=1.9, elev=8),
  [ar(cara="k_chulo", pose=QUIETO, foot=[AX + 2.4, 0.35], look=[-8, -4]), dict(who="sg", foot=[AX - .6, -0.35], face="k_rabia", pose=PUNOS, lean=6, head=[0, 14, 6], look=[12, 8], talk=1)])
# 03 «Que vengan corriendo»: ni levanta la vista
S("03_que_vengan", ep([(AX + 2.4, 0, 0.35, H['ar'])], yaw=-30, fov=26, pies=1760, m=1.9, elev=8),
  [ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.4, 0.35], look=[-8, 6], talk=1)])
# 04 se pone más raro: tuerce cada cañón con martillazo (clong)
S("04a_tuerce_prep", dict(p=[AX + 1.6, AY + .8, AZ + 2.2], l=[AX - .4, AY + .1, AZ - .1], fov=36),
  [ar(pose=MARTILLO, cara="k_esfuerzo", foot=[AX - 1.9, 0.3], look=[10, -10])])
S("04b_tuerce_clong", dict(p=[AX + 1.6, AY + .8, AZ + 2.2], l=[AX - .4, AY + .1, AZ - .1], fov=36),
  [ar(pose=MARTILLO, cara="k_chulo", foot=[AX - 1.9, 0.3], look=[10, -10])], fx=[dict(t="chispa", p=[AX - .5, AY + .08, AZ - .2], r=44)])
# 05 mote: «arpista, ¿nos tocas algo?»
S("05_mote", ep([(-1.0, 0, 0.35, H['bo']), (0.4, 0, 0.35, H['gr']), (AX + 2.4, 0, 0.35, H['ar'])], yaw=-60, m=1.6, elev=8, fov=36),
  [dict(who="bo", foot=[-1.0, 0.35], face="k_contento", pose=RISA, lean=8, head=[0, 16, 8], look=[12, 10]), dict(who="gr", foot=[0.4, 0.35], face="k_contento", pose=RODILLAS, legIK=LEG_RODILLAS, lean=14, look=[12, 10]),
   ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.4, 0.35], look=[-12, 6])])
# 06 el capitán enemigo con su café lo tiene calculado
S("06a_capitan_cafe", dict(p=[-2.0, CAPY + 1.2, -53], l=[1.2, CAPY + 1.1, -62], fov=24),
  [dict(who="ca", foot=[1.0, CAPY, -61.4], face="k_chulo", pose=CAFE, look=[-8, 8])])
S("06b_capitan_prismaticos", dict(p=[1.0, CAPY + 1.6, -60.5], l=[AX + .5, 2.9, -1.0], fov=9), [], fx=[dict(t="prism", cy=860, r=330)])
# 07 «cada fusil tarda 20 segundos»: nuestros recargan (todos agachados)
S("07_recargan", ep([(-4.0, 0, 0.3, H['bo']), (-2.6, 0, 0.3, H['fg']), (-1.2, 0, 0.3, H['gr'])], yaw=-60, m=1.6, elev=10, fov=34),
  [dict(who="bo", foot=[-4.0, 0.3], face="k_esfuerzo", pose=TIRA_PREP, legIK=AGACHA, lean=10, look=[12, 6]), dict(who="fg", foot=[-2.6, 0.3], face="k_esfuerzo", pose=TIRA_PREP, legIK=AGACHA, lean=10, look=[12, 6]),
   dict(who="gr", foot=[-1.2, 0.3], face="k_esfuerzo", pose=TIRA_PREP, legIK=AGACHA, lean=10, look=[12, 6])])
# 08 VERÁS: el peine (comparación de casa)
S("08a_peine", dict(p=[-231.0, 2.0, 5.2], l=[-231.0, 1.4, 0], fov=36))
S("08b_peine_dedo", dict(p=[-231.0, 2.0, 5.2], l=[-231.0, 1.4, 0], fov=36), [dict(who="ar", foot=[-230.2, -1.0], face="k_chulo", pose=SENALA, lean=-4, look=[-10, 4])],
  fx=[dict(t="onda", p=[-231.0, 1.25, 0], r=120)])
# ---------- ENJAMBRE de atacantes (muchos más corriendo) ----------
def enjambre(n, z0, z1, x0=-24, x1=28, seed=1, caidos=None, pref="s", fase=0):
    rnd = random.Random(seed); out = []
    for k in range(n):
        x = x0 + (x1 - x0) * (k + rnd.random() * .8) / n; z = z0 + (z1 - z0) * rnd.random()
        out.append((x, z))
    out.sort(key=lambda p: p[1]); res = []
    for k, (x, z) in enumerate(out):
        who = ("e1", "e2", "e3")[k % 3]; cara = ("k_rabia", "k_esfuerzo", "k_rabia", "k_sorpresa")[k % 4]
        legs = [CORRE, dict(CORRE, L=[90, -40], R=[-100, 0], knee="R")][(k + fase) % 2]
        res.append(dict(who=who, id=f"{pref}{k}", foot=[round(x, 2), round(z, 2)], face=cara, pose=SALTA if k % 3 else UP, legIK=legs, lean=10 + k % 5, flip=bool(k % 2 and False), look=[-8, 0]))
    return res
def cae(grupo, hasta, cada=1):
    """los primeros `hasta` (ordenados de izquierda a derecha) están ya en el suelo (dominó)"""
    g = sorted(grupo, key=lambda c: c["foot"][0]); res = []
    for i, c in enumerate(g):
        c = dict(c)
        if i < hasta:
            c.update(face="k_sorpresa", pose=VUELA, legIK=CAE, rot=-84 + (i % 3) * 7, lean=-10)
        elif i < hasta + 3:
            c.update(face="k_sorpresa", pose=VUELA, legIK=TROPIEZO, rot=-30 - (hasta + 3 - i) * 14, lean=-14)
        res.append(c)
    return res
def kepis(grupo, hasta):
    g = sorted(grupo, key=lambda c: c["foot"][0]); hs = []
    for i, c in enumerate(g[:hasta]):
        if i % 2 == 0:
            hs.append(dict(hatOf=c["who"], id=f"h{i}", foot=[c["foot"][0] + .4, 2.2 + (i % 4) * .7, c["foot"][1]], rot=40 + i * 25, noCast=True))
    return hs
G1 = enjambre(34, -14, -46, seed=3)
# 09 el enemigo CORRE a atacar: muchísimos
S("09a_ataque_campo", dict(p=[AX + .3, AY + 1.3, AZ + 3.2], l=[AX - .5, 2.2, -40], fov=56), G1)
S("09b_ataque_ola", dict(p=[AX - 7, 5.0, -4], l=[AX + 1, 2.2, -36], fov=62), G1)
S("09c_ataque_de_frente", dict(p=[AX, 3.3, -9.5], l=[AX, 2.4, -40], fov=52),
  enjambre(30, -34, -14, x0=-12, x1=16, seed=5, pref="f"), fx=[dict(t="tiempo", a=.5)])
S("09d_ataque_colina", dict(p=[-3.0, 5.0, -36], l=[AX, 7.4, -64], fov=44), enjambre(30, -62, -42, x0=-20, x1=26, seed=7, pref="c"))
# 10 «hasta verles el blanco de los ojos»: el arpista quieto con la mano en la manivela, el enjambre ya cerca
S("10a_espera", ep([(AX + 2.4, 0, 0.35, H['ar'])], yaw=-30, fov=24, pies=1780, m=1.7, elev=6),
  [ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.4, 0.35], look=[-10, 6])])
S("10b_blanco_ojos", dict(p=[AX + 2.6, 3.2, -1.6], l=[AX + 1.5, 2.2, -18], fov=26), enjambre(14, -9.5, -17, x0=-2, x1=8, seed=9, pref="b"))
# ================= MOMENTO ESPECIAL (en fotos, de principio a fin) =================
# 1 AVISO: agarra la manivela; los cañones vibran; polvo en el parapeto; el sonido se corta
S("11a_aviso_manivela", dict(p=[AX + 5.6, AY + 1.7, AZ + 3.4], l=[AX + 1.5, AY - .2, AZ + .4], fov=34), [ar(cara="k_chulo", pose=CRANK)],
  fx=[dict(t="temblor", p=[AX + .2, AY, AZ + .2], r=70), dict(t="polvo", p=[AX - .8, AY - .1, AZ + .2], r=30, col="220,205,170"), dict(t="polvo", p=[AX + .8, AY - .1, AZ + .2], r=30, col="220,205,170")])
S("11b_aviso_ras", dict(p=[AX + .2, AY + .12, AZ + 1.0], l=[AX + .2, AY, AZ - 3.0], fov=50), [],
  fx=[dict(t="temblor", p=[AX, AY, AZ - .3], r=80), dict(t="polvo", p=[AX - .3, AY - .1, AZ - .6], r=34, col="220,205,170")])
# 2 GOLPE: la onda de fogonazos recorre la tabla de izquierda a derecha (tres instantes del barrido) y los anillos de humo
CAMG = dict(p=[AX - .6, AY + 1.5, AZ + 3.0], l=[AX + .2, AY + .1, AZ - 2.0], fov=52)
def fogon(hasta, desde=0):
    f = []
    for i, m in enumerate(MUZ):
        if desde <= i <= hasta:
            f.append(dict(t="disparo", p=m, p2=[m[0], m[1], m[2] - 3], r=70 + (i % 3) * 8 + (22 if i == hasta else 0)))
    for i, m in enumerate(MUZ[::4]):
        if i * 4 <= hasta: f.append(dict(t="humoD", p=[m[0], m[1], m[2] - .4], ang=-1.5, r=36, n=5, sp=.6, rise=.3))
    return f
S("11c_golpe_1", CAMG, [], fx=fogon(7))
S("11d_golpe_2", CAMG, [], fx=fogon(15))
S("11e_golpe_3", CAMG, [], fx=fogon(24))
S("11f_golpe_anillos", dict(p=[AX + 3.5, AY + .2, AZ + .5], l=[AX - .5, AY, AZ - 2.2], fov=50), [ar(cara="k_chulo", pose=CRANK)],
  fx=fogon(24) + [dict(t="onda", p=[AX, AY, AZ - 1.2], r=170), dict(t="onda", p=[AX, AY, AZ - 2.4], r=260)])
# retroceso: el sargento sale despedido hacia atrás
S("11g_retroceso_sargento", ep([(AX + 2.4, 0, 0.35, H['ar']), (AX - 1.6, .2, 0.9, H['sg'])], yaw=-30, m=1.9, elev=8),
  [ar(cara="k_chulo", pose=CRANK), dict(who="sg", foot=[AX - 1.6, 0.9], face="k_sorpresa", pose=VUELA, legIK=TROPIEZO, lean=-26, head=[0, -22, -12], rot=-14, look=[0, -12])],
  fx=[dict(t="humoD", p=[AX, AY, AZ - 1.2], ang=-1.5, r=50, n=6, sp=.7, rise=.3)])
# 3 «DE PUNTA A PUNTA»: la cámara sube y se aleja; la fila entera cae como dominó (de izquierda a derecha) y los kepis vuelan
G2 = enjambre(36, -20, -32, seed=11, pref="d", fase=1)
S("12a_domino_1", dict(p=[AX + .4, 4.0, AZ + 3.6], l=[AX - .3, 2.0, -26], fov=56), cae(G2, 8) + kepis(cae(G2, 8), 8))
S("12b_domino_2", dict(p=[AX - 3, 7.0, AZ + 5.0], l=[AX, 1.8, -28], fov=64), cae(G2, 20) + kepis(cae(G2, 20), 20))
S("12c_domino_3", dict(p=[AX - 6, 11.0, AZ + 8.0], l=[AX, 1.0, -30], fov=70), cae(G2, 36) + kepis(cae(G2, 36), 36))
# 4 REMATE: silencio, humo, un kepi girando; el sargento sin casco con la cara negra de humo suplicando
S("13a_silencio_campo", dict(p=[AX + .2, AY + 1.6, AZ + 3.2], l=[AX, 1.6, -40], fov=50), cae(G2, 36),
  fx=[dict(t="humoD", p=[AX, AY, AZ - 1.0], ang=-1.5, r=55, n=7, sp=.5, rise=.4)])
S("13b_toca_otra", ep([(AX + 2.4, 0, 0.35, H['ar']), (AX - 0.2, STEP, -0.4, H['sg'])], yaw=-30, m=1.9, elev=8),
  [ar(cara="k_contento", pose=CRANK), dict(who="sg", foot=[AX - 0.2, -0.4], face="k_sorpresa", pose=GORRO, lean=6, head=[0, 10, 6], look=[12, 6], noHat=True, talk=1)],
  fx=[dict(t="humoD", p=[AX - .2, 2.4, -0.4], ang=-1.5, r=34, n=5, sp=.3, rise=.5)])
json.dump(P, open('planos88.json', 'w'), indent=0); print(len(P), 'planos')
