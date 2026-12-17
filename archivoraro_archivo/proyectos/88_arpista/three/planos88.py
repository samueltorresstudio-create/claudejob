# Planos de los bocetos del 88 · EL ARPISTA (órgano de 25 fusiles). Genera planos88.json para boc88.js. Escenario: trinchera88.py (otoño) + scene88.js. Reparto: chars88_2d.js.
# Coordenadas: x a lo largo de la trinchera, enemigo hacia -z. TABLA-ARPA en (2.0, 2.62, -0.78) sobre el parapeto (cañones en abanico hacia -z). Colina enemiga en z≈-62.
# Reparto: ar = EL ARPISTA · sg sargento · bo/gr/fg nuestros de fondo · ca capitán enemigo (pincho, monóculo, café y prismáticos) · e1/e2/e3 atacantes
import json, math
from encuadre88 import encuadre_pies as EP
H = {'ar': 1.82, 'sg': 1.88, 'bo': 1.78, 'gr': 1.86, 'fg': 1.86, 'ca': 1.90, 'e1': 1.80, 'e2': 1.84, 'e3': 1.86}
I = json.load(open('../blender/trinchera88_info.json'))
AX, AY, AZ = I['arpa']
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
CRANK = {"L": {"d": [-10, 470]}, "R": {"d": [230, -420], "hand": "fist", "front": 1}}
CLAVA = {"L": {"d": [120, -300], "hand": "fist", "front": 1}, "R": {"d": [260, -380], "hand": "fist", "front": 1}}
MARTILLO = {"L": {"d": [160, -120], "hand": "fist", "front": 1}, "R": {"d": [300, -460], "hand": "fist", "front": 1}}
CAFE = {"L": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}, "R": {"d": [-90, -560], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}}
SALTA = {"L": {"d": [330, -420], "hand": "fist"}, "R": {"d": [330, -420], "hand": "fist"}}
CORRE = {"hip": [0, 20], "L": [-90, -40], "R": [100, 0], "knee": "L"}
CAE = {"hip": [0, 0], "L": [0, 0], "R": [0, 0]}
STEP = .55
def muzzle(i):
    a = -.55 + 1.1 * i / 24; d = (math.sin(a), 0, -math.cos(a))
    p0 = (AX + (i - 12) * .105, AY, AZ + .62)
    return [round(p0[k] + d[k] * 1.5, 3) for k in range(3)]
MUZ = [muzzle(i) for i in range(25)]
HIDE = ["fusil", "cuerdas_poste", "poste", "cuerda", "plancha", "nido", "ojo_", "puesto_enemigo"]
def S(name, cam, chars=(), **k):
    cam = dict(cam); cam['hide'] = HIDE + cam.get('hide', []); shot(name, cam, chars, **k)
ARP = lambda x=AX + 2.1: [x, STEP, -0.1, H['ar']]
def ar(cara="k_chulo", pose=CRANK, foot=None, **k):
    d = dict(who="ar", foot=foot or [AX + 2.1, 0.25], face=cara, pose=pose, lean=-4, look=[-8, -6]); d.update(k); return d
FOND = [dict(who="bo", foot=[-5.5, 0.4], face="k_contento", pose=TAZA, look=[10, 0], lean=-4), dict(who="gr", foot=[-9.0, -0.5], face="k_chulo", pose=QUIETO, look=[8, 0])]
# ================= ESCENARIO Y REPARTO =================
S("00a_escenario", dict(p=[-8.5, 5.4, 7.5], l=[2.2, 1.8, -1.5], fov=44), FOND + [ar(foot=[AX + 2.1, 0.25]), dict(who="sg", foot=[-1.0, 0.3], face="k_rabia", pose=PUNOS, look=[12, 0])])
S("00b_la_tabla", dict(p=[AX + 1.2, AY + 2.0, AZ + 3.6], l=[AX, AY + .1, AZ - .6], fov=44))
S("00c_la_tabla_lado", dict(p=[AX + 4.5, AY + 1.3, AZ + 1.0], l=[AX, AY, AZ - .4], fov=40))
S("00d_colina_capitan", dict(p=[-3.0, 4.0, -40], l=[1.5, 8.4, -62], fov=26),
  [dict(who="ca", foot=[1.0, -61.2], face="k_chulo", pose=CAFE, look=[-8, 8], H=1.9)])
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
S("02a_sargento_golpe", ep([(AX + 2.1, 0, 0.25, H['ar']), (AX - .6, STEP, -0.35, H['sg'])], yaw=-35, m=1.9, elev=8),
  [ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.1, 0.25], look=[-8, -4]), dict(who="sg", foot=[AX - .6, -0.35], face="k_rabia", pose=SENALA_ABAJO, lean=8, head=[0, 14, 6], look=[12, 8])],
  fx=[dict(t="vapor", p=[AX - .6, 2.5, -0.35], r=36), dict(t="polvo", p=[AX - .3, AY - .1, AZ + .4], r=34, col="200,185,150")])
S("02b_sargento_grita", ep([(AX + 2.1, 0, 0.25, H['ar']), (AX - .6, STEP, -0.35, H['sg'])], yaw=-35, m=1.9, elev=8),
  [ar(cara="k_chulo", pose=QUIETO, foot=[AX + 2.1, 0.25], look=[-8, -4]), dict(who="sg", foot=[AX - .6, -0.35], face="k_rabia", pose=PUNOS, lean=6, head=[0, 14, 6], look=[12, 8], talk=1)])
# 03 «Que vengan corriendo»: ni levanta la vista
S("03_que_vengan", ep([(AX + 2.1, 0, 0.25, H['ar'])], yaw=-30, fov=26, pies=1760, m=1.9, elev=8),
  [ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.1, 0.25], look=[-8, 6], talk=1)])
# 04 se pone más raro: tuerce cada cañón con martillazo (clong)
S("04a_tuerce_prep", dict(p=[AX + 1.6, AY + .8, AZ + 2.2], l=[AX - .4, AY + .1, AZ - .1], fov=36),
  [ar(pose=MARTILLO, cara="k_esfuerzo", foot=[AX - 1.9, 0.3], look=[10, -10])])
S("04b_tuerce_clong", dict(p=[AX + 1.6, AY + .8, AZ + 2.2], l=[AX - .4, AY + .1, AZ - .1], fov=36),
  [ar(pose=MARTILLO, cara="k_chulo", foot=[AX - 1.9, 0.3], look=[10, -10])], fx=[dict(t="chispa", p=[AX - .5, AY + .08, AZ - .2], r=44)])
# 05 mote: «arpista, ¿nos tocas algo?»
S("05_mote", ep([(-1.0, 0, 0.35, H['bo']), (0.4, 0, 0.35, H['gr']), (AX + 2.1, 0, 0.25, H['ar'])], yaw=-60, m=1.6, elev=8, fov=36),
  [dict(who="bo", foot=[-1.0, 0.35], face="k_contento", pose=RISA, lean=8, head=[0, 16, 8], look=[12, 10]), dict(who="gr", foot=[0.4, 0.35], face="k_contento", pose=RODILLAS, legIK=LEG_RODILLAS, lean=14, look=[12, 10]),
   ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.1, 0.25], look=[-12, 6])])
# 06 el capitán enemigo con su café lo tiene calculado
S("06a_capitan_cafe", dict(p=[-2.5, 3.3, -50], l=[1.2, 8.6, -62], fov=20),
  [dict(who="ca", foot=[1.0, -61.2], face="k_chulo", pose=CAFE, look=[-8, 8])])
S("06b_capitan_prismaticos", dict(p=[-1.0, 3.2, -52], l=[1.4, 8.9, -62], fov=14),
  [dict(who="ca", foot=[1.0, -61.2], face="k_chulo", pose=CAFE, look=[-8, 8])], fx=[dict(t="prism", cy=860, r=330)])
# 07 «cada fusil tarda 20 segundos»: nuestros recargan (todos agachados)
S("07_recargan", ep([(-4.0, 0, 0.3, H['bo']), (-2.6, 0, 0.3, H['fg']), (-1.2, 0, 0.3, H['gr'])], yaw=-60, m=1.6, elev=10, fov=34),
  [dict(who="bo", foot=[-4.0, 0.3], face="k_esfuerzo", pose=TIRA_PREP, legIK=AGACHA, lean=10, look=[12, 6]), dict(who="fg", foot=[-2.6, 0.3], face="k_esfuerzo", pose=TIRA_PREP, legIK=AGACHA, lean=10, look=[12, 6]),
   dict(who="gr", foot=[-1.2, 0.3], face="k_esfuerzo", pose=TIRA_PREP, legIK=AGACHA, lean=10, look=[12, 6])])
# 08 VERÁS: el peine (comparación de casa)
S("08a_peine", dict(p=[-231.0, 1.65, 2.3], l=[-231.0, 1.2, 0], fov=36))
S("08b_peine_dedo", dict(p=[-232.2, 1.45, 1.8], l=[-231.0, 1.2, 0], fov=30), [dict(who="ar", foot=[-229.8, 0.4], face="k_chulo", pose=CRANK, look=[-10, 4])],
  fx=[dict(t="onda", p=[-231.0, 1.25, 0], r=120)])
# 09 los fusiles disparan, el enemigo corre (campo)
S("09a_enemigo_corre", dict(p=[AX + .3, AY + 1.2, AZ + 3.0], l=[AX - .5, 2.4, -40], fov=52),
  [dict(who="e1", foot=[-4.0, -22], face="k_rabia", pose=SALTA, legIK=CORRE, lean=8), dict(who="e2", foot=[-0.5, -26], face="k_rabia", pose=SALTA, legIK=CORRE, lean=8),
   dict(who="e3", foot=[3.0, -24], face="k_rabia", pose=SALTA, legIK=CORRE, lean=8), dict(who="e1", id="p3", foot=[6.0, -32], face="k_rabia", pose=SALTA, legIK=CORRE, lean=8),
   dict(who="e2", id="p4", foot=[-8.0, -34], face="k_rabia", pose=SALTA, legIK=CORRE, lean=8)])
# 10 «hasta verles el blanco de los ojos»
S("10_espera", ep([(AX + 2.1, 0, 0.25, H['ar'])], yaw=-30, fov=24, pies=1780, m=1.7, elev=6),
  [ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.1, 0.25], look=[-10, 6])])
# ================= MOMENTO ESPECIAL (3 fotos) =================
# aviso: agarra la manivela, cañones vibran, polvo; cámara a ras de la tabla
S("11a_aviso", dict(p=[AX + .6, AY - .08, AZ + 1.7], l=[AX - .1, AY + .02, AZ - 1.5], fov=44),
  [], fx=[dict(t="temblor", p=[AX, AY, AZ - .2], r=80), dict(t="polvo", p=[AX - .6, AY - .1, AZ - .4], r=30, col="220,205,170"), dict(t="polvo", p=[AX + .6, AY - .1, AZ - .4], r=30, col="220,205,170")])
# golpe: 25 fogonazos en abanico, retroceso tumba al sargento
S("11b_golpe", dict(p=[AX + .1, AY + 1.2, AZ + 2.6], l=[AX, AY, AZ - 1.8], fov=50),
  [], fx=[dict(t="disparo", p=m, p2=[m[0], m[1], m[2] - 3], r=62 + (i % 3) * 8) for i, m in enumerate(MUZ)] + [dict(t="humoD", p=[AX, AY, AZ - 1.2], ang=-1.5, r=60, n=8, sp=.7, rise=.3)])
S("11c_retroceso_sargento", ep([(AX + 2.1, 0, 0.25, H['ar']), (AX - 1.6, .2, 0.9, H['sg'])], yaw=-30, m=1.9, elev=8),
  [ar(cara="k_chulo", pose=CRANK, foot=[AX + 2.1, 0.25], look=[-10, 6]), dict(who="sg", foot=[AX - 1.6, 0.9], face="k_sorpresa", pose=VUELA, legIK=TROPIEZO, lean=-26, head=[0, -22, -12], rot=-14, look=[0, -12])],
  fx=[dict(t="humoD", p=[AX, AY, AZ - 1.2], ang=-1.5, r=50, n=6, sp=.7, rise=.3)])
# «de punta a punta»: cámara sube y se aleja: la fila enemiga cae como dominó (rot) y kepis vuelan
fila = [dict(who=("e1", "e2", "e3")[i % 3], id=f"f{i}", foot=[-9 + i * 3.0, -22 - (i % 2) * 3], face="k_sorpresa", pose=VUELA, rot=-84 + (i % 3) * 8 if i > 1 else -(i + 1) * 14, lean=-10) for i in range(7)]
S("12a_dominó_alto", dict(p=[AX + .4, 6.2, AZ + 4.5], l=[AX, 1.6, -26], fov=56), fila)
S("12b_dominó_campo", dict(p=[AX - 6, 5.0, -8], l=[AX + 1, 1.5, -26], fov=60), fila + [dict(hatOf="e1", id="h1", foot=[-3, 2.6, -24], rot=40, noCast=True), dict(hatOf="e2", id="h2", foot=[5, 3.0, -27], rot=-30, noCast=True)])
# remate: silencio, humo, sargento con la cara negra de humo suplicando
S("13a_silencio_campo", dict(p=[AX + .2, AY + 1.6, AZ + 3.2], l=[AX, 1.6, -40], fov=50), [], fx=[dict(t="humoD", p=[AX, AY, AZ - 1.0], ang=-1.5, r=55, n=7, sp=.5, rise=.4)])
S("13b_toca_otra", ep([(AX + 2.1, 0, 0.25, H['ar']), (AX - 0.2, STEP, -0.4, H['sg'])], yaw=-30, m=1.9, elev=8),
  [ar(cara="k_contento", pose=CRANK, foot=[AX + 2.1, 0.25], look=[-10, 6]), dict(who="sg", foot=[AX - 0.2, -0.4], face="k_sorpresa", pose=GORRO, lean=6, head=[0, 10, 6], look=[12, 6], noHat=True, talk=1)],
  fx=[dict(t="humoD", p=[AX - .2, 2.4, -0.4], ang=-1.5, r=34, n=5, sp=.3, rise=.5)])
json.dump(P, open('planos88.json', 'w'), indent=0); print(len(P), 'planos')
