# 83 · Sherman Crab (tanque con rodillo de 43 cadenas), modelo detallado para three.js.
# Coordenadas three.js: x = hacia delante del tanque, y = arriba, z = lateral (+z = lado derecho). Suelo y = 0.
# Piezas separadas que se animan en three.js: ruedas, rodillos, rueda motriz, rueda tensora (giran en su centro) y el rotor.
# Orugas (eslabones) y cadenas del rotor se generan en three.js con los datos de crab83_info.json.
import bpy, bmesh, math, random, os, json
from mathutils import Matrix, Vector
OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
def mat(name):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; return m
exec(open(os.path.join(OUT, 'obj_base.py')).read())
random.seed(83)
M = {k: mat(k) for k in ['oliva', 'oliva2', 'acero', 'goma', 'negro', 'lona', 'madera', 'estrella', 'cristal', 'oxido', 'cadena', 'bidon']}
def OB(n, bev=.012, smooth=False): o = Obj(n, smooth); o.bev = bev; return o
def ell(o, c, sc, m, seg=20, rings=12, rot=None):
    res = bmesh.ops.create_uvsphere(o.bm, u_segments=seg, v_segments=rings, radius=1)
    R = rot if rot is not None else Matrix.Identity(4)
    o._fin(res['verts'], m, Matrix.Translation(Vector(c)) @ R @ Matrix.Diagonal((*sc, 1)))
def prismz(o, pts, z0, z1, m):   # perfil (x, y) extruido a lo largo de z
    return o.prism(pts, z0, z1, m)

INFO = {}
TZ = 1.10          # centro de cada oruga en z (±)
TW = .42           # ancho de oruga
# ---------------- CASCO ----------------
h = OB('casco', .025)
# casco inferior entre orugas (con la carcasa redonda de la transmisión delante)
low = [(-2.85, .46), (2.30, .46), (2.62, .52), (2.84, .70), (2.88, .90), (2.50, 1.04), (-2.95, 1.04)]
prismz(h, low, -.88, .88, M['oliva'])
# casco superior (barcazas sobre las orugas) con el glacis inclinado
up = [(-2.95, 1.02), (2.42, 1.02), (.92, 1.90), (-2.88, 1.90)]
prismz(h, up, -1.31, 1.31, M['oliva'])
# placas del glacis: escotillas del conductor y ametrallador, mirillas, rótula de la ametralladora
ang = math.atan2(1.90 - 1.02, .92 - 2.42)      # inclinación del glacis
gl = lambda u, z, dh=0.: (2.42 + (0.92 - 2.42) * u + math.sin(ang) * 0 , 1.02 + (1.90 - 1.02) * u, z)
nx, ny = math.sin(-ang + math.pi), 0   # no usado
gdir = Vector((.92 - 2.42, 1.90 - 1.02, 0)).normalized(); gnor = Vector((gdir.y, -gdir.x, 0))
if gnor.x < 0: gnor = -gnor
def onglacis(u, z, off): p = Vector((2.42, 1.02, 0)) + gdir * (u * 1.739) + gnor * off; return (p.x, p.y, z)
rz_gl = math.atan2(gdir.y, gdir.x)
for zc in (-.48, .48):   # escotillas
    c = onglacis(.80, zc, .03); h.box(c, (.62, .05, .55), M['oliva2'], rz=rz_gl)
    c = onglacis(.80, zc, .065); h.box(c, (.06, .04, .4), M['acero'], rz=rz_gl)          # bisagra
    c = onglacis(.93, zc - .1, .06); h.box(c, (.12, .08, .14), M['negro'], rz=rz_gl)    # periscopio
c = onglacis(.45, .55, .08); h.ico(c, .13, M['oliva2'], sub=2); h.cyl(c, (c[0] + .45, c[1] - .05, c[2]), .022, M['negro'], seg=8)   # ametralladora de casco
# eslabones de repuesto en el glacis (clásico de los Sherman)
for k in range(7):
    c = onglacis(.30, -1.0 + k * .19 + (.12 if k > 2 else 0) - .2, .05)
    if abs(c[2]) < .2: continue
    h.box(c, (.36, .07, .16), M['goma'], rz=rz_gl)
# carcasa de la transmisión: remaches/tornillos y ganchos de remolque
for k in range(13): z = -.8 + k * (1.6 / 12); h.cyl((2.88, .92, z), (2.93, .92, z), .022, M['oliva2'], seg=6)
for z in (-.55, .55): h.torus((2.9, .62, z), .09, .025, M['acero'], seg=10, axis='Z')
# guardabarros delanteros y faros con rejilla
for s in (-1, 1):
    h.box((2.35, 1.03, s * 1.1), (.5, .04, .44), M['oliva'], rz=-.25)
    h.cyl((2.20, 1.32, s * .95), (2.32, 1.32, s * .95), .07, M['acero'], seg=12); h.cyl((2.32, 1.32, s * .95), (2.335, 1.32, s * .95), .06, M['cristal'], seg=12)
    for d in (-.05, 0, .05): h.cyl((2.18, 1.25, s * .95 + d), (2.36, 1.42, s * .95 + d), .008, M['acero'], seg=4)
# cubierta del motor: rejillas, tapones, herramientas, lona enrollada, bidones
for k in range(9): h.box((-2.0 + k * .07, 1.905, 0), (.03, .02, 1.2), M['negro'])
for z in (-.75, .75): h.cyl((-1.25, 1.9, z), (-1.25, 1.95, z), .1, M['acero'], seg=12)
h.box((-1.15, 1.93, -1.0), (1.3, .03, .08), M['madera']); h.box((-.52, 1.95, -1.0), (.22, .05, .16), M['acero'])          # pala
h.box((-1.6, 1.93, 1.02), (1.1, .03, .06), M['madera']); h.box((-2.15, 1.95, 1.02), (.06, .05, .36), M['acero'])          # pico
h.box((-2.0, 1.94, -.95), (1.1, .035, .035), M['acero'])                                                                       # palanca
h.cyl((-2.45, 2.05, -1.1), (-2.45, 2.05, 1.1), .2, M['lona'], seg=14)                                                         # lona enrollada
for z in (-.36, .36): h.box((-2.45, 1.85 + .23, z), (.06, .5, .05), M['negro'])                                               # correas (por encima)
for z in (-1.15, -.75):
    h.box((-3.06, 1.55, z), (.16, .46, .34), M['bidon']); h.box((-3.15, 1.8, z), (.04, .06, .12), M['acero'])                 # bidones atrás
# trasera: deflector de escape, luces, gancho
h.box((-3.0, .95, 0), (.12, .42, 1.6), M['oliva2']); h.box((-3.07, .78, 0), (.04, .1, 1.55), M['negro'])
for z in (-.9, .9): h.box((-3.0, 1.45, z), (.06, .1, .14), M['oxido'])
h.torus((-3.02, .55, 0), .1, .03, M['acero'], seg=10, axis='Z')
# soldaduras y tornillos a lo largo de los bordes de las barcazas
for k in range(30):
    x = -2.8 + k * .18
    for s in (-1, 1): h.cyl((x, 1.86, s * 1.32), (x, 1.86, s * 1.335), .015, M['oliva2'], seg=6)
# estrella blanca aliada en los costados (calcomanía en relieve mínimo)
def star(o, cx, cy, s_, zz, r=.32):
    pts = []
    for i in range(10): a = math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * .382; pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    z0, z1 = (zz, zz + .006) if s_ > 0 else (zz - .006, zz)
    o.prism(pts, z0, z1, M['estrella'])
    ring = []
for s in (-1, 1): star(h, -.55, 1.45, s, s * 1.312)
h.finish()

# ---------------- TORRETA ----------------
t = OB('torreta', .02, smooth=True)
ell(t, (-.12, 2.02, 0), (1.18, .58, 1.05), M['oliva'], seg=32, rings=18)
ell(t, (-.95, 2.0, 0), (.72, .40, .80), M['oliva'], seg=24, rings=14)     # contrapeso trasero
t.cyl((-.12, 1.86, 0), (-.12, 1.94, 0), 1.08, M['oliva2'], seg=36)        # anillo de la torreta
t.finish()
td = OB('torreta_det', .012)
td.box((.98, 2.16, 0), (.34, .52, .82), M['oliva'])                      # mantelete
td.box((1.18, 2.16, 0), (.12, .40, .46), M['oliva2'])
td.cyl((1.2, 2.16, -.05), (3.85, 2.16, -.05), .055, M['oliva'], seg=16)   # cañón de 75 mm
td.cyl((3.55, 2.16, -.05), (3.86, 2.16, -.05), .068, M['oliva2'], seg=16)
td.cyl((3.86, 2.16, -.05), (3.875, 2.16, -.05), .04, M['negro'], seg=16)
td.cyl((1.2, 2.24, .2), (1.55, 2.24, .2), .02, M['negro'], seg=8)        # coaxial
td.cyl((-.55, 2.56, .38), (-.55, 2.72, .38), .34, M['oliva'], seg=24)     # cúpula del jefe
td.cyl((-.55, 2.72, .38), (-.55, 2.76, .38), .30, M['oliva2'], seg=24)
for k in range(6): a = k * math.pi / 3; td.box((-.55 + .31 * math.cos(a), 2.66, .38 + .31 * math.sin(a)), (.07, .06, .07), M['cristal'])
td.box((-.35, 2.6, -.42), (.5, .05, .42), M['oliva2'])                    # escotilla del cargador
for (x, z) in [(.35, -.3), (.2, .5)]: td.box((x, 2.62, z), (.14, .12, .1), M['negro'])   # periscopios
# ametralladora del .50 en su soporte
td.cyl((-.8, 2.6, .38), (-.8, 2.95, .38), .025, M['acero'], seg=6)
td.box((-.72, 2.98, .38), (.36, .12, .1), M['negro']); td.cyl((-.55, 2.99, .38), (.45, 2.99, .38), .022, M['negro'], seg=8)
td.box((-.9, 2.92, .25), (.14, .14, .1), M['oliva2'])                    # caja de munición
td.cyl((-1.45, 2.22, -.55), (-1.45, 2.32, -.55), .045, M['negro'], seg=8)
for z in (-.75, .75): td.box((-1.35, 2.28, z), (.2, .04, .05), M['acero'])  # asas
td.finish()


# ---------------- DETALLE EXTRA (v2: «más detalles a todo lo 3D») ----------------
an = OB('antena', .0)   # antena aparte, con origen en la base: cimbrea con los baches y los frenazos
for k in range(6): an.cyl((-1.45, 2.3 + k * .38, -.55), (-1.45, 2.3 + (k + 1) * .38, -.55), .011 - k * .0012, M['negro'], seg=5)
an.ico((-1.45, 4.6, -.55), .02, M['negro'], sub=1)
an.finish(origin=(-1.45, 2.3, -.55))
cg = OB('carga', .01)
# cajas de munición y caja de herramientas en la cubierta trasera
for (x, z, w) in [(-1.75, .35, .5), (-1.75, -.25, .5), (-2.25, .05, .6)]:
    cg.box((x, 2.0, z), (w * .6, .2, w), M['oliva2']); cg.box((x, 2.105, z), (w * .62, .02, w * .2), M['acero']); cg.box((x + w * .3, 2.0, z), (.02, .06, .08), M['acero'])
# bidones en los costados (barcazas) con su soporte
for s_ in (-1, 1):
    for k in range(2):
        x = -2.55 + k * .42; z = s_ * 1.42
        cg.box((x, 1.62, z), (.34, .46, .16), M['bidon']); cg.box((x, 1.87, z), (.05, .05, .1), M['acero'])
        for dy in (-.12, .12): cg.box((x, 1.62 + dy, z + s_ * .085), (.38, .03, .015), M['negro'])
# cable de remolque enrollado a lo largo del costado izquierdo
for k in range(28):
    x0 = -2.6 + k * .17; cg.cyl((x0, 1.5 + .03 * math.sin(k), -1.345), (x0 + .17, 1.5 + .03 * math.sin(k + 1), -1.345), .022, M['acero'], seg=5)
for x0 in (-2.75, 2.1): cg.torus((x0, 1.5, -1.35), .06, .02, M['acero'], seg=8, axis='Z')
# rueda de repuesto y almádena en la trasera
cg.cyl((-3.1, 1.3, .55), (-3.0, 1.3, .55), .25, M['goma'], seg=22); cg.cyl((-3.12, 1.3, .55), (-3.1, 1.3, .55), .19, M['oliva'], seg=18)
cg.box((-3.06, 1.05, -.45), (.04, .7, .05), M['madera']); cg.box((-3.06, 1.42, -.45), (.08, .12, .2), M['acero'])
# petate y red de camuflaje enrollada en la parte de atrás de la torreta, cascos colgados
cg.cyl((-1.35, 2.25, -.75), (-1.35, 2.25, .75), .17, M['lona'], seg=14)
for z in (-.45, .45): cg.torus((-1.35, 2.25, z), .175, .015, M['negro'], seg=12, axis='Z')
for k in range(5): cg.ico((-1.1 + random.uniform(-.1, .1), 2.4 + random.uniform(0, .1), -.8 + k * .4), random.uniform(.16, .22), M['lona'], sub=2, sc=(1, .5, 1))
for z in (.95, -.95):
    ell(cg, (-.9, 2.05, z), (.17, .1, .17), M['oliva2'], seg=14, rings=8)
# argollas de izado en la torreta, asideros y tapones de combustible
for (x, z) in [(.4, .75), (.4, -.75), (-.9, .6), (-.9, -.6)]: cg.torus((x, 2.42, z), .05, .012, M['acero'], seg=8, axis='X')
for k in range(4): cg.torus((-.2 + k * .4, 1.95, 1.25), .04, .01, M['acero'], seg=8, axis='Z'); cg.torus((-.2 + k * .4, 1.95, -1.25), .04, .01, M['acero'], seg=8, axis='Z')
for (x, z) in [(-.8, .9), (-.8, -.9)]: cg.cyl((x, 1.9, z), (x, 1.95, z), .07, M['acero'], seg=10)
# cordones de soldadura en el casco (líneas finas en relieve)
for x in (-1.0, .2, 1.4): cg.box((x, 1.905, 0), (.015, .012, 2.6), M['oliva2'])
for s_ in (-1, 1): cg.box((-.2, 1.04, s_ * 1.312), (5.2, .015, .012), M['oliva2'])
# guardabarros traseros y protectores de los periscopios
for s_ in (-1, 1): cg.box((-2.95, 1.03, s_ * 1.1), (.4, .04, .44), M['oliva'], rz=.2)
cg.finish()

# ---------------- TREN DE RODAJE ----------------
XB = [1.42, -.05, -1.52]      # centros de los 3 bogies por lado
WR, WY = .255, .315           # radio y altura del centro de las ruedas
RR, RY = .085, .80            # rodillos de retorno
SP = (2.56, .70, .34)         # rueda motriz (x, y, r exterior)
ID = (-2.76, .43, .27)        # rueda tensora
WHEELS = []
bg = OB('bogies', .015)
for s in (-1, 1):
    zc = s * TZ
    for k, xb in enumerate(XB):
        bg.box((xb, .62, zc), (.62, .26, .16), M['oliva'])                     # carcasa del bogie
        bg.box((xb, .78, zc - s * .15), (.3, .16, .34), M['oliva2'])           # soporte al casco
        for d in (-.13, .13): bg.cyl((xb + d, .48, zc), (xb + d, .7, zc), .055, M['oxido'], seg=10)   # muelles de voluta
        bg.box((xb - .2, .82, zc), (.08, .16, .1), M['oliva'])
        for d in (-.32, .32): bg.box((xb + d * .5, .42, zc), (.36, .07, .1), M['oliva2'], rz=(-1 if d < 0 else 1) * .35)  # brazos
        WHEELS.append(('rueda', s, k * 2, xb - .32)); WHEELS.append(('rueda', s, k * 2 + 1, xb + .32))
bg.finish()
def wheel(name, c, r, w, teeth=0, spokes=6, dish=True):
    o = OB(name, .008)
    x, y, z = c
    o.cyl((x, y, z - w / 2), (x, y, z + w / 2), r, M['goma'] if not teeth else M['oliva'], seg=28)   # llanta/goma
    for zz in (z - w / 2 - .005, z + w / 2 + .005):
        o.cyl((x, y, zz - .004), (x, y, zz + .004), r * .78, M['oliva'], seg=28)
        o.cyl((x, y, zz - .008), (x, y, zz + .008), r * .22, M['oliva2'], seg=14)
        for i in range(spokes):                                  # radios (se ven girar)
            a = i * 2 * math.pi / spokes
            o.box((x + math.cos(a) * r * .5, y + math.sin(a) * r * .5, zz), (r * .52, r * .14, .02), M['oliva2'], rz=a)
        for i in range(8):
            a = i * math.pi / 4 + .2; o.cyl((x + math.cos(a) * r * .15, y + math.sin(a) * r * .15, zz), (x + math.cos(a) * r * .15, y + math.sin(a) * r * .15, zz + (.02 if zz > z else -.02)), .012, M['acero'], seg=5)
    if teeth:
        for i in range(teeth):
            a = i * 2 * math.pi / teeth
            for zz in (z - w / 2 + .03, z + w / 2 - .03): o.box((x + math.cos(a) * r * 1.02, y + math.sin(a) * r * 1.02, zz), (.07, .09, .05), M['acero'], rz=a)
    return o.finish(origin=c)
for (_, s, k, x) in WHEELS: wheel(f'rueda_{"R" if s > 0 else "L"}_{k}', (x, WY, s * TZ), WR, .23)
for s in (-1, 1):
    S = 'R' if s > 0 else 'L'
    for k, xb in enumerate(XB): wheel(f'rodillo_{S}_{k}', (xb - .2, RY, s * TZ), RR, .2, spokes=4)
    wheel(f'motriz_{S}', (SP[0], SP[1], s * TZ), SP[2] * .86, .36, teeth=13)
    wheel(f'tensora_{S}', (ID[0], ID[1], s * TZ), ID[2], .3, spokes=5)
INFO['track'] = {'z': TZ, 'w': TW, 'wheelR': WR, 'wheelY': WY, 'wheelsX': sorted([w[3] for w in WHEELS if w[1] > 0]),
                 'rollR': RR, 'rollY': RY, 'rollsX': [xb - .2 for xb in XB], 'sprocket': SP, 'idler': ID}

# ---------------- MAYAL (brazos + rotor) ----------------
ROT = (4.55, 1.12)       # eje del rotor (x, y)
RW = 1.72                # semiancho del rotor en z
PIV = (.15, 1.52)        # pivote de los brazos en el casco
br = OB('brazos', .015)
for s in (-1, 1):
    zc = s * 1.56
    p0 = Vector((PIV[0], PIV[1], zc)); p1 = Vector((ROT[0] - .12, ROT[1] + .02, zc))
    d = (p1 - p0); L = d.length; rz = math.atan2(d.y, d.x); mid = (p0 + p1) / 2
    for dy in (.16, -.16):                                     # viga de celosía: 2 largueros + diagonales
        c = mid + Vector((-math.sin(rz) * dy, math.cos(rz) * dy, 0)); br.box(tuple(c), (L, .08, .1), M['oliva'], rz=rz)
    n = 9
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n; a = p0 + d * u0 + Vector((-math.sin(rz), math.cos(rz), 0)) * (.16 if i % 2 else -.16); b = p0 + d * u1 + Vector((-math.sin(rz), math.cos(rz), 0)) * (-.16 if i % 2 else .16)
        br.cyl(tuple(a), tuple(b), .025, M['oliva2'], seg=6)
    br.box((PIV[0], PIV[1], zc), (.3, .3, .16), M['oliva2']); br.cyl((PIV[0], PIV[1], zc - s * .12), (PIV[0], PIV[1], zc + s * .1), .09, M['acero'], seg=12)
    br.box((ROT[0], ROT[1], s * (RW + .05)), (.46, .46, .06), M['oliva'])    # placa del extremo
    br.cyl((ROT[0], ROT[1], s * (RW + .01)), (ROT[0], ROT[1], s * (RW + .12)), .12, M['acero'], seg=14)   # cojinete
    # gato hidráulico casco → brazo
    br.cyl((1.4, 1.18, s * 1.42), (2.6, 1.42, zc), .05, M['acero'], seg=10); br.cyl((1.4, 1.18, s * 1.42), (2.0, 1.3, s * 1.49), .075, M['oliva2'], seg=10)
# caja de la transmisión del rotor (lado derecho) y árbol de transmisión desde el motor
br.box(((PIV[0] + ROT[0]) / 2, (PIV[1] + ROT[1]) / 2 - .02, 1.72), (4.4, .26, .12), M['oliva2'], rz=math.atan2(ROT[1] - PIV[1], ROT[0] - PIV[0]))
br.cyl((-1.8, 1.25, 1.34), (PIV[0], PIV[1] - .05, 1.62), .06, M['acero'], seg=10)
# travesaño delantero y escudo antiexplosión sobre el rotor
br.cyl((ROT[0] - .4, ROT[1] + .55, -RW), (ROT[0] - .4, ROT[1] + .55, RW), .06, M['oliva'], seg=10)
br.box((ROT[0] - .18, ROT[1] + .62, 0), (.55, .03, 2 * RW - .1), M['oliva2'], rz=-.25)
for k in range(7): z = -RW + .2 + k * (2 * RW - .4) / 6; br.box((ROT[0] - .3, ROT[1] + .45, z), (.04, .3, .04), M['oliva'], rz=.6)
# marcadores de pasillo (cajas de tiza/bengalas atrás, como el Crab real)
for s in (-1, 1): br.box((-3.05, 1.25, s * 1.35), (.22, .3, .22), M['oliva2']); br.cyl((-3.05, 1.1, s * 1.35), (-3.05, .7, s * 1.35), .03, M['acero'], seg=6)
br.finish()
ro = OB('rotor', .01)
x, y = ROT
ro.cyl((x, y, -RW), (x, y, RW), .17, M['acero'], seg=24)
for k in range(9):                                             # discos cortaalambres
    z = -RW + .12 + k * (2 * RW - .24) / 8; ro.cyl((x, y, z - .015), (x, y, z + .015), .26, M['acero'], seg=24)
    for i in range(8): a = i * math.pi / 4; ro.box((x + math.cos(a) * .27, y + math.sin(a) * .27, z), (.06, .025, .03), M['acero'], rz=a)
for z in (-RW, RW): ro.cyl((x, y, z - .03), (x, y, z + .03), .24, M['oliva'], seg=24)
CH = []
for i in range(43):                                            # 43 anclajes de cadena en hélice
    z = -RW + .1 + i * (2 * RW - .2) / 42; a = (i * 2.399963) % (2 * math.pi)
    ro.box((x + math.cos(a) * .18, y + math.sin(a) * .18, z), (.07, .05, .05), M['acero'], rz=a); CH.append([z, a])
ro.finish(origin=(x, y, 0))
INFO['rotor'] = {'x': ROT[0], 'y': ROT[1], 'r': .2, 'chains': CH, 'chainLen': 1.18, 'halfW': RW}
INFO['length'] = [-3.15, ROT[0] + .4]
json.dump(INFO, open(os.path.join(OUT, 'crab83_info.json'), 'w'), indent=1)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'crab83.glb'), export_format='GLB', export_apply=True)
print('OK')
