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
CRANK2 = {"L": {"d": [260, -300], "hand": "fist", "front": 1}, "R": {"d": [330, -380], "hand": "fist", "front": 1}}   # v3: las dos manos en la manivela (11a)
CLAVA = {"L": {"d": [120, -300], "hand": "fist", "front": 1}, "R": {"d": [260, -380], "hand": "fist", "front": 1}}
MARTILLO = {"L": {"d": [160, -120], "hand": "fist", "front": 1}, "R": {"d": [300, -460], "hand": "fist", "front": 1}}
CAFE = {"L": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}, "R": {"d": [-90, -560], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}}
SALTA = {"L": {"d": [330, -420], "hand": "fist"}, "R": {"d": [330, -420], "hand": "fist"}}
CORRE = {"hip": [0, 20], "L": [-90, -40], "R": [100, 0], "knee": "L"}
# v5 (usuario 17-12: «ponles fusiles o armas a los enemigos cuando van»): cargan con el fusil por delante o en alto
ASALTO = {"L": {"d": [-80, -60], "hand": "fist", "front": 1}, "R": {"d": [-120, 160], "hand": "fist", "prop": "fusil", "ps": 1.3, "pr": 140, "front": 1}}   # fusil cruzado, cañón arriba
BAYONETA = {"L": {"d": [-80, -60], "hand": "fist", "front": 1}, "R": {"d": [-120, 160], "hand": "fist", "prop": "fusil", "ps": 1.3, "pr": 180, "front": 1}}  # fusil por delante, apuntando
ALTO = {"L": {"d": [300, -470], "hand": "fist"}, "R": {"d": [260, -300], "hand": "fist", "prop": "fusil", "ps": 1.3, "front": 1}}                       # fusil en alto, gritando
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
    d = dict(who="ar", foot=foot or FA, face=cara, pose=pose, lean=-4, look=[-8, -6]); d.update(k); return d
# v4 (revisión del usuario: nadie flotando, que interactúen): la trinchera mide 2,2 m y la tabla está sobre el parapeto; el escalón (z -0,9..-0,5,
# y 0,56) queda DEBAJO de la tabla. Por eso el arpista trabaja subido a DOS cajas de munición apiladas detrás de la tabla (pies a 0,91 m: la
# manivela le queda a la altura del hombro) y el sargento a UNA caja (pies a 0,455). Las cajas tocan el suelo (y=0, z=0,35).
CJ = .455
def cajas(x, n, z=.35, giro=0.):
    return [dict(k="caja3", p=[x, CJ * j, z], r=[0, giro + .12 * j, 0]) for j in range(n)]
XA, XS, XC = AX + 1.75, AX + .2, AX - .1             # arpista (manivela) · sargento · arpista en el centro de la tabla (gancho, martillo)
PL_AR, PL_SG, PL_C = cajas(XA, 2), cajas(XS, 1, giro=-.2), cajas(XC, 2, giro=.1)
FA, FS, FCc = [XA, 2 * CJ, .35], [XS, CJ, .35], [XC, 2 * CJ, .35]
def C(cam, *pl):
    cam = dict(cam); cam['obj3'] = cam.get('obj3', []) + [o for p in pl for o in p]; return cam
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
# 08 VERÁS: el peine (comparación de casa). v3 (usuario 17-12: «el peine mucho más realista y que pase un dedo bien hecho por cada diente»):
# peine de carey de verdad (obj3 'peine3', 25 púas que se doblan y vibran) sobre una caja de munición en la trinchera, y el dedo del arpista
# (obj3 'dedo3', con uña, nudillos y la manga oliva) pasando púa a púa de izquierda a derecha.
CX, CZ = -2.6, 1.25                                 # caja de munición en el suelo de la trinchera (tramo recto, entre el sargento y el refugio)
CTOP = .455                                         # tapa de la caja (caja3: H .42 + tapa)
PEI = [CX, CTOP, CZ]
def tooth_tip(i, L=.30):
    W0 = L - .024; return [CX - W0 / 2 + W0 * i / 24, CTOP + .034 + .07, CZ]
def dedo(k, sp=2.2):
    t = tooth_tip(min(24, max(0, k)))
    return dict(k="dedo3", p=[t[0] + .009, t[1] + .004, t[2] + .004], d=[.55, .78, -.12], spin=sp, s=1.0)
def peine(k, amp=1): return dict(k="peine3", p=PEI, r=[0, 0, 0], dk=k, amp=amp)
CAJA = dict(k="caja3", p=[CX, 0, CZ], r=[0, 0, 0])
# atrezo encima de la caja: casquillos tumbados, una bala y el kepi... (detalles para que el primer plano no quede soso)
ATREZO = [dict(k="casq", p=[CX - .2, CTOP + .009, CZ + .12], r=[0, 0, 1.57]), dict(k="casq", p=[CX - .16, CTOP + .009, CZ + .15], r=[0, .7, 1.57]),
          dict(k="casq", p=[CX + .19, CTOP + .009, CZ + .13], r=[0, 2.1, 1.57]), dict(k="bala", p=[CX + .23, CTOP + .016, CZ + .09], r=[0, .4, 1.57])]
LUZP = dict(flash=1.6, flashP=[CX + .35, 1.5, CZ + .7])          # luz cálida de relleno (el ensanche queda en sombra)
S("08a_peine", dict(p=[CX + .3, 1.2, CZ - 2.0], l=[CX + .1, .95, CZ + .5], fov=56, obj3=[CAJA, peine(-5)] + ATREZO, **LUZP),
  [dict(who="ar", foot=[CX + .2, CZ + .95], face="k_chulo", pose=SENALA_ABAJO, lean=8, look=[-8, 10])])
# v4 (usuario 17-12: «el dedo y el peine está fatal»): los primeros planos del peine son DIBUJO (fx 'peineD' en comp88.html) sobre el
# fondo 3D de la caja desenfocado; k = púa por la que va el dedo, z = zoom. El peine 3D y el dedo 3D ya no se usan en ningún plano.
FONDO_P = dict(p=[CX + .05, CTOP + .32, CZ + .9], l=[CX, CTOP + .1, CZ - .6], fov=40, obj3=[CAJA] + ATREZO, **LUZP)
FONDO_P = dict(p=[CX + .05, 1.05, CZ + 1.0], l=[CX + .2, 2.2, CZ - 2.2], fov=50,   # vista subjetiva: las manos son «las tuyas»
  obj3=[CAJA] + ATREZO, **LUZP)
AR_P = [dict(who="ar", foot=[CX - .12, CZ - 1.3], face="k_contento", pose=QUIETO, legIK={"hip": [0, 330], "L": [-150, 0], "R": [130, 0], "kneeOut": .85}, lean=8, look=[-4, 12])]   # el arpista detrás (desenfocado): se ve de quién es la mano
S("08b_peine_dedo_1", FONDO_P, fx=[dict(t="peineD", k=1.0)])
S("08c_peine_dedo_2", FONDO_P, fx=[dict(t="peineD", k=12.0)])
S("08d_peine_ras", FONDO_P, fx=[dict(t="peineD", k=20.0, z=1.45)])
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
        res.append(dict(who=who, id=f"{pref}{k}", foot=[round(x, 2), round(z, 2)], face=cara, pose=(ALTO, ASALTO, BAYONETA)[k % 3], legIK=legs, lean=10 + k % 5, flip=bool(k % 2 and False), look=[-8, 0]))
    return res
# v3 (usuario 17-12: «que no todos caigan de la misma manera tan robótica»): cada enemigo cae a su manera (hacia atrás, de bruces,
# de rodillas, de culo, girando por el aire, lanzado hacia atrás) y el orden sigue la onda de izquierda a derecha pero con desorden.
RODILLA = {"hip": [0, 330], "L": [-150, 0], "R": [130, 0], "kneeOut": .85}
CAIDAS = [
    dict(face="k_sorpresa", pose=VUELA, legIK=CAE, rot=-82, lean=-10),                                  # de espaldas
    dict(face="k_rabia", pose=ASALTO, legIK=CAE, rot=80, lean=12),                                      # de bruces
    dict(face="k_sorpresa", pose=UP, legIK=RODILLA, rot=-8, lean=-6),                                   # de rodillas, brazos arriba
    dict(face="k_sorpresa", pose=EQUILIBRIO, legIK=SENTADO, rot=-12, lean=-8),                          # de culo
    dict(face="k_sorpresa", pose=VUELA, legIK=TROPIEZO, rot=-135, lean=-10, air=.55),                   # girando por el aire
    dict(face="k_esfuerzo", pose=CUBRE, legIK=RODILLA, rot=18, lean=16),                                # encogido tapándose la cabeza
    dict(face="k_sorpresa", pose=SALTA, legIK=TROPIEZO, rot=-55, lean=-20, air=.3),                     # lanzado hacia atrás
]
def orden(grupo, seed=21):
    rnd = random.Random(seed); return sorted(grupo, key=lambda c: c["foot"][0] + rnd.uniform(-4, 4))
def cae(grupo, hasta, cada=1):
    """los primeros `hasta` de la onda (izquierda → derecha, con desorden) ya han caído, cada uno a su manera; los 3 siguientes están cayendo"""
    g = orden(grupo); res = []
    for i, c in enumerate(g):
        c = dict(c); rnd = random.Random(sum(map(ord, c["id"])) * 31 + len(c["id"])); tipo = CAIDAS[(i * 3 + rnd.randrange(7)) % 7]
        if i < hasta:
            c.update(tipo); c["rot"] = tipo["rot"] + rnd.uniform(-9, 9); c["air"] = tipo.get("air", 0) * rnd.uniform(.6, 1.2)
            if abs(c["rot"]) > 100 and hasta - i > 6: c.update(CAIDAS[0])                                 # los del aire ya han aterrizado
        elif i < hasta + 3:
            u = (hasta + 3 - i) / 4; c.update(tipo); c["rot"] = tipo["rot"] * u; c["air"] = .15 + tipo.get("air", 0) * u; c["face"] = "k_sorpresa"
        res.append(c)
    return res
def kepis(grupo, hasta):
    g = orden(grupo); hs = []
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
ARC = [AX + 1.75, STEP, 0.3]                                                   # v3: el arpista subido a una caja de munición en el escalón → llega a la manivela
CAJA_AR = dict(k="caja3", p=ARC, r=[0, .2, 0])
def arc(cara="k_esfuerzo", pose=None, **k): return ar(cara=cara, pose=pose or CRANK2, foot=[ARC[0], ARC[1] + .455, ARC[2]], look=[-10, -8], **k)
S("11a_aviso_manivela", dict(p=[AX + 4.6, AY + 1.0, AZ + 3.4], l=[AX + 1.6, AY - .2, AZ + .5], fov=40, obj3=[CAJA_AR]), [arc()],
  fx=[dict(t="temblor", p=[AX + .2, AY, AZ + .2], r=70), dict(t="polvo", p=[AX - .8, AY - .1, AZ + .2], r=30, col="220,205,170"), dict(t="polvo", p=[AX + .8, AY - .1, AZ + .2], r=30, col="220,205,170")])
S("11b_aviso_ras", dict(p=[AX + .2, AY + .16, AZ + .55], l=[AX + .2, AY + .05, AZ - 3.0], fov=50, hide=["arpa_cuerdas"]), [],
  fx=[dict(t="temblor", p=[AX, AY, AZ - .3], r=80), dict(t="polvo", p=[AX - .3, AY - .1, AZ - .6], r=34, col="220,205,170")])
# 2 GOLPE (v3, usuario: «la animación de disparo tiene que ser mucho mejor, no tan básica»): cada cañón, según cuánto hace que disparó:
#   0 → fogonazo 3D (núcleo blanco, cono, pétalos), destello, onda de choque y chispas; 1–3 → la llama se apaga y nace un ANILLO de humo 3D
#   que avanza y crece; 4+ → humo que sube; casquillos saltando de la recámara; trazadoras; polvo del parapeto; la tabla retrocede.
def fogon(hasta, desde=0):
    o3 = []; fx = []; rnd = random.Random(hasta)
    for i in range(desde, min(hasta, 24) + 1):
        a = hasta - i; an = -.5 + 1.0 * i / 24; d = [math.sin(an), 0, -math.cos(an)]; m = MUZ[i]
        at = lambda k: [m[0] + d[0] * k, m[1] + d[1] * k + (.03 * k * k if k > .5 else 0), m[2] + d[2] * k]
        br = [AX + (i - 12) * .09 - d[0] * .21, AY, AZ + .4 - d[2] * .21]
        if a <= 3:
            o3.append(dict(k="fogon3", p=at(.02), d=d, spin=i * 1.3, s=[1.3, .7, .38, .18][a]))
        if a == 0:
            fx += [dict(t="brillo", p=at(.15), r=58), dict(t="aro3", p=at(.32), n=d, r=.16, w=6), dict(t="aro3", p=at(.55), n=d, r=.26, w=4)]
            o3 += [dict(k="chispa3", p=at(.25 + .12 * j), s=.07 + .03 * (j % 2), o=.9) for j in range(4)]
            fx.append(dict(t="rastro", pts=[at(.3), at(2.0), at(5.0)], w=6, a=.9))
        if 1 <= a <= 6:
            o3.append(dict(k="anillo3", p=at(.25 + .2 * a), d=d, s=.5 + .22 * a, o=max(.2, .85 - .11 * a)))
        if a >= 2:
            for j in range(2):
                o3.append(dict(k="humo3", p=[at(.3)[0] + rnd.uniform(-.1, .1), AY + .1 + .06 * a + .1 * j, at(.3)[2] + rnd.uniform(-.1, .1)], s=.25 + .05 * min(a, 10), o=max(.2, .75 - .04 * a)))
        if 1 <= a <= 7:
            t = a * .09; o3.append(dict(k="casq", p=[br[0] + .05 * a, br[1] + .1 + 1.6 * t - 4.9 * t * t, br[2] + .25 * a], r=[a * 1.1, i, a * .7]))
        if a <= 2:
            o3.append(dict(k="polvo3", p=[m[0] - d[0] * 1.2, AY - .25, m[2] - d[2] * 1.2 - .1], s=.3 + .1 * a, o=.6))
    nm = MUZ[min(hasta, 24)]
    return o3, fx, nm
def golpe(name, cam, hasta, chars=(), extra=()):
    o3, fx, nm = fogon(hasta); cam = dict(cam, obj3=o3, flash=4.0, flashP=nm, offs={"arpa": [0, 0, .035]}); S(name, cam, chars, fx=fx + list(extra))
CAMG = dict(p=[AX - .6, AY + 1.5, AZ + 3.0], l=[AX + .2, AY + .1, AZ - 2.0], fov=52)
CAML = dict(p=[AX + 2.4, AY + 1.25, AZ - 3.3], l=[AX - .7, AY + .05, AZ - .8], fov=50)      # de lado, por delante del parapeto: la onda viene hacia la cámara
golpe("11c_golpe_1", CAML, 6)
golpe("11d_golpe_2", CAML, 14)
golpe("11e_golpe_3", dict(p=[AX + 1.5, AY + .6, AZ - 3.9], l=[AX + .9, AY + .3, AZ - .8], fov=64), 20)          # lo que ve el enemigo: 25 bocas escupiendo fuego
o3f, fxf, _ = fogon(27)
S("11f_golpe_anillos", dict(p=[AX + 4.4, AY + 1.3, AZ + 3.6], l=[AX + .3, AY + .2, AZ - 2.2], fov=52, obj3=o3f + [CAJA_AR]), [arc(cara="k_chulo")], fx=fxf)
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
# ================= v4 · PLANOS DE LA TRINCHERA REHECHOS (nadie escondido ni flotando; tocan la tabla) =================
def redo(name, cam, chars=(), **k):
    i = [j for j, d in enumerate(P) if d['name'] == name][0]; old = P.pop(i); n0 = len(P)
    S(name, cam, chars, **k); P.insert(i, P.pop())
SG = lambda **k: dict(dict(who="sg", foot=FS, face="k_rabia", pose=PUNOS, lean=6, look=[-12, 4]), **k)
CAM_LADO = dict(p=[AX - .6, 3.1, 2.5], l=[AX + 1.3, 2.25, -.3], fov=56)          # de lado, dentro de la trinchera: tabla a la izquierda, ellos de cara
CAM_C = dict(p=[AX + 2.9, 3.0, 2.3], l=[XC - .2, 2.35, -.35], fov=46)               # el arpista en el centro de la tabla
redo("00a_escenario", C(dict(p=[-8.5, 5.4, 7.5], l=[2.2, 1.8, -1.5], fov=44), PL_AR, PL_SG), FOND + [ar(), SG()])
redo("01a_gancho_canones_vuelan", C(CAM_C, PL_C), [ar(pose=CLAVA, cara="k_esfuerzo", foot=FCc, look=[-12, -6])],
     fx=[dict(t="fusil", px=[190, 430], ang=-.9, s=.8), dict(t="fusil", px=[420, 330], ang=-.5, s=.8), dict(t="fusil", px=[690, 250], ang=.2, s=.8), dict(t="polvo", p=[AX - .4, AY, AZ + .4], r=40, col="230,215,180")])
redo("01b_gancho_clavados", C(dict(p=[AX + 2.4, 3.0, 2.1], l=[XC - .35, 2.35, -.4], fov=46), PL_C), [ar(pose=CLAVA, cara="k_esfuerzo", foot=FCc, look=[-12, -8])],
     fx=[dict(t="chispa", p=[AX - .5, AY + .1, AZ + .5], r=34), dict(t="polvo", p=[AX - .2, AY, AZ + .5], r=34, col="230,215,180")])
redo("01c_gancho_manivela", C(dict(p=[AX + 4.0, 3.0, 2.4], l=[XA - .3, 2.3, -.05], fov=44), PL_AR), [ar(pose=CRANK2, cara="k_chulo", look=[-12, -6])],
     fx=[dict(t="chispa", p=[AX + 1.6, AY - .3, AZ + .6], r=26)])
redo("02a_sargento_golpe", C(CAM_LADO, PL_AR, PL_SG), [ar(cara="k_chulo", pose=CRANK2), SG(pose=SENALA_ABAJO, lean=10, head=[0, 14, 6], look=[-14, 8])],
     fx=[dict(t="vapor", p=[XS, FS[1] + 2.05, .35], r=36), dict(t="polvo", p=[XS - .3, AY - .1, AZ + .5], r=34, col="200,185,150"), dict(t="chispa", p=[XS - .25, AY - .05, AZ + .55], r=30)])
redo("02b_sargento_grita", C(CAM_LADO, PL_AR, PL_SG), [ar(cara="k_chulo", pose=CRANK2, look=[-14, -4]), SG(talk=1, head=[0, 14, 6], look=[10, 8])])
redo("03_que_vengan", C(dict(p=[AX + 4.1, 2.9, 2.3], l=[XA - .1, 2.4, .15], fov=38), PL_AR), [ar(cara="k_chulo", pose=CRANK2, look=[-12, 6], talk=1)])
redo("04a_tuerce_prep", C(CAM_C, PL_C), [ar(pose=MARTILLO, cara="k_esfuerzo", foot=FCc, look=[-12, -10])])
redo("04b_tuerce_clong", C(CAM_C, PL_C), [ar(pose=MARTILLO, cara="k_chulo", foot=FCc, look=[-12, -10])], fx=[dict(t="chispa", p=[AX - .6, AY + .08, AZ - .1], r=44)])
redo("05_mote", C(dict(p=[-2.6, 2.4, 1.75], l=[2.0, 1.7, .05], fov=48), PL_AR),
     [dict(who="bo", foot=[0.2, 0.1], face="k_contento", pose=RISA, lean=8, head=[0, 16, 8], look=[12, 10]), dict(who="gr", foot=[1.5, 0.55], face="k_contento", pose=RODILLAS, legIK=LEG_RODILLAS, lean=14, look=[12, 10]),
      ar(cara="k_chulo", pose=CRANK2, look=[-14, 6])])
RECARGA = {"L": {"d": [-80, -60], "hand": "fist", "front": 1}, "R": {"d": [-120, 160], "hand": "fist", "prop": "fusil", "ps": 1.3, "pr": 140, "front": 1}}   # v5: fusil visible (antes ps .55 no se veía)
redo("07_recargan", dict(p=[0.9, 1.75, 2.1], l=[-2.6, .95, .3], fov=50),
     [dict(who="bo", foot=[-4.0, 0.3], face="k_esfuerzo", pose=RECARGA, legIK=AGACHA, lean=10, look=[12, 6]), dict(who="fg", foot=[-2.6, 0.35], face="k_rabia", pose=RECARGA, legIK=AGACHA, lean=12, look=[12, 4]),
      dict(who="gr", foot=[-1.2, 0.3], face="k_esfuerzo", pose=RECARGA, legIK=AGACHA, lean=8, look=[12, 8])],
     fx=[dict(t="humoD", p=[-2.6, 2.4, -0.6], ang=-1.5, r=36, n=5, sp=.4, rise=.6)])
redo("10a_espera", C(dict(p=[AX + 4.1, 2.9, 2.35], l=[XA - .1, 2.4, .1], fov=36), PL_AR), [ar(cara="k_chulo", pose=CRANK2, look=[-12, 6])])
redo("11a_aviso_manivela", C(dict(p=[AX + 4.6, 3.0, 2.6], l=[XA - .4, 2.25, -.1], fov=40), PL_AR), [ar(cara="k_esfuerzo", pose=CRANK2, look=[-12, -8])],
     fx=[dict(t="temblor", p=[AX + .2, AY, AZ + .2], r=70), dict(t="polvo", p=[AX - .8, AY - .1, AZ + .2], r=30, col="220,205,170"), dict(t="polvo", p=[AX + .8, AY - .1, AZ + .2], r=30, col="220,205,170")])
o3f, fxf, _ = fogon(27)
redo("11f_golpe_anillos", C(dict(p=[AX + 4.4, 3.4, 2.6], l=[AX + .3, 2.4, -2.2], fov=52, obj3=o3f), PL_AR), [ar(cara="k_chulo", pose=CRANK2)], fx=fxf)
redo("11g_retroceso_sargento", C(CAM_LADO, PL_AR, PL_SG), [ar(cara="k_chulo", pose=CRANK2),
     dict(who="sg", foot=[XS + .08, .95, .3], face="k_sorpresa", pose=VUELA, legIK=TROPIEZO, lean=-12, head=[0, -22, -12], rot=16, look=[0, -12], air=.35)],
     fx=[dict(t="humoD", p=[AX, AY, AZ - 1.2], ang=-1.5, r=50, n=6, sp=.7, rise=.3)])
redo("13b_toca_otra", C(dict(p=[AX - .5, 3.05, 2.5], l=[AX + 1.3, 2.35, -.2], fov=54), PL_AR, PL_SG),
     [ar(cara="k_contento", pose=CRANK2), SG(face="k_sorpresa", pose=GORRO, head=[0, 10, 6], look=[12, 6], noHat=True, talk=1)],
     fx=[dict(t="humoD", p=[XS, FS[1] + 2.0, .35], ang=-1.5, r=34, n=5, sp=.3, rise=.5)])
json.dump(P, open('planos88.json', 'w'), indent=0); print(len(P), 'planos')
