# 85 · Tanque enemigo del desierto (13-12-2026). El usuario: «tanques mucho mejor».
# Tanque medio genérico de 1942 (tipo Panzer III de la campaña de África, sin insignias), color arena con desgaste,
# MUY cargado de detalle: casco con planchas atornilladas, eslabones de repuesto y sacos terreros en el frontal, faros con visera,
# guardabarros con cajas, herramientas con sus abrazaderas, cable de remolque, bidones en soportes, silenciador con rejilla,
# rejillas del motor, torreta con escotillas laterales de dos hojas, mantelete con cañón largo y ametralladora coaxial,
# cúpula del jefe con mirillas, caja trasera («cofre») con lona y red, lanzafumígenos, antena aparte, rueda de repuesto.
# Mismo formato que crab83 (scene83/scene85): piezas rueda_/rodillo_/motriz_/tensora_ giran en su centro; orugas en three.js con INFO.track.
# Coordenadas three.js: x = adelante, y = arriba, z = lateral (+z derecha). Suelo y = 0.
#   python3 tanque85.py   → tanque85.glb + tanque85_info.json
import bpy, bmesh, math, random, os, json, sys
from mathutils import Matrix, Vector
OUT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(OUT, '..', '..', '83_tanque_cadenas', 'blender', 'obj_base.py')
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
def mat(name):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; return m
exec(open(BASE).read())
random.seed(85)
M = {k: mat(k) for k in ['oliva', 'oliva2', 'acero', 'goma', 'negro', 'lona', 'madera', 'cristal', 'oxido', 'bidon', 'saco']}
def OB(n, bev=.012, smooth=False): o = Obj(n, smooth); o.bev = bev; return o
def ell(o, c, sc, m, seg=20, rings=12):
    res = bmesh.ops.create_uvsphere(o.bm, u_segments=seg, v_segments=rings, radius=1)
    o._fin(res['verts'], m, Matrix.Translation(Vector(c)) @ Matrix.Diagonal((*sc, 1)))
def hullp(o, pts, m):   # sólido convexo a partir de puntos 3D (planchas inclinadas, torreta)
    vs = [o.bm.verts.new(p) for p in pts]
    r = bmesh.ops.convex_hull(o.bm, input=vs, use_existing_faces=False)
    bad = [g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert)]
    if bad: bmesh.ops.delete(o.bm, geom=bad, context='VERTS')
    k = o.mi(m)
    for g in r['geom']:
        if isinstance(g, bmesh.types.BMFace): g.material_index = k
def bolts(o, p0, p1, n, r=.018, axis='z', m=None):   # fila de tornillos/remaches entre p0 y p1, sobresalen en el eje dado
    m = m or M['oliva2']
    for i in range(n):
        u = i / max(1, n - 1); c = [a + (b - a) * u for a, b in zip(p0, p1)]
        d = {'x': (.012, 0, 0), 'y': (0, .012, 0), 'z': (0, 0, .012), '-z': (0, 0, -.012), '-x': (-.012, 0, 0)}[axis]
        o.cyl(tuple(c), tuple(a + b for a, b in zip(c, d)), r, m, seg=6)
INFO = {'gun': [.1 + 1.2, 1.98, -.02], 'turret': [.1, 0, 0]}
TZ, TW = 1.18, .40          # centro de cada oruga y ancho
HW = .92                    # mitad del ancho del casco entre orugas
SW = 1.44                   # mitad del ancho de la superestructura (sobre las orugas)

# ================= CASCO =================
h = OB('casco', .02)
# casco inferior (entre orugas): proa inclinada con dos planchas
hullp(h, [(x, y, z) for z in (-HW, HW) for (x, y) in [(-2.62, .5), (2.15, .5), (2.62, .78), (2.66, 1.02), (-2.62, 1.14), (2.4, 1.14)]], M['oliva'])
# superestructura: sobre las orugas, frontal casi vertical con visor del conductor
hullp(h, [(x, y, z) for z in (-SW, SW) for (x, y) in [(-2.55, 1.14), (1.98, 1.14), (1.98, 1.66), (-2.55, 1.66)]], M['oliva'])
# placa frontal superior (glacis corto entre proa y superestructura)
hullp(h, [(x, y, z) for z in (-HW - .02, HW + .02) for (x, y) in [(2.66, 1.0), (2.68, 1.06), (1.98, 1.2), (1.98, 1.14)]], M['oliva2'])
# cubierta del motor (algo más baja) y trasera inclinada
hullp(h, [(x, y, z) for z in (-SW + .02, SW - .02) for (x, y) in [(-2.55, 1.6), (-.62, 1.6), (-.62, 1.7), (-2.48, 1.7)]], M['oliva2'])
hullp(h, [(x, y, z) for z in (-HW, HW) for (x, y) in [(-2.62, .55), (-2.7, .62), (-2.72, 1.12), (-2.55, 1.14)]], M['oliva'])
h.finish()

d = OB('casco_det', .01)
# --- frontal: visor del conductor (bloque con rendija), ametralladora de bola, tornillos de las planchas
d.box((2.0, 1.44, -.52), (.08, .2, .5), M['oliva2']); d.box((2.045, 1.45, -.52), (.02, .035, .36), M['negro'])
for z in (-.74, -.3): d.cyl((2.0, 1.56, z), (2.06, 1.56, z), .028, M['negro'], seg=8)               # mirillas binoculares
d.cyl((1.99, 1.4, .5), (2.06, 1.4, .5), .14, M['oliva2'], seg=20)                                   # rótula de la ametralladora
d.cyl((2.06, 1.4, .5), (2.42, 1.4, .5), .018, M['negro'], seg=8); d.cyl((2.06, 1.4, .5), (2.14, 1.4, .5), .045, M['negro'], seg=10)
bolts(d, (1.995, 1.64, -1.35), (1.995, 1.64, 1.35), 16, axis='x')
bolts(d, (1.995, 1.18, -1.35), (1.995, 1.18, 1.35), 16, axis='x')
bolts(d, (2.62, .8, -.85), (2.62, .8, .85), 10, axis='x')
# --- eslabones de repuesto en la proa (dos filas) con su barra
for row, y in enumerate((.82, .97)):
    for i in range(7):
        z = -.75 + i * .25; d.box((2.645 + row * .02, y, z), (.05, .14, .22), M['oxido'], rz=-.95)
        d.box((2.67 + row * .02, y, z), (.02, .03, .16), M['acero'], rz=-.95)
d.cyl((2.69, .9, -.95), (2.69, .9, .95), .016, M['acero'], seg=6)
# --- sacos terreros sobre el glacis (blindaje extra de África)
for i, (x, z) in enumerate([(2.25, -.62), (2.25, -.18), (2.25, .26), (2.28, .68), (2.1, -.4), (2.1, .45)]):
    ell(d, (x, 1.2 + (.06 if i > 3 else 0), z), (.2, .085, .22), M['saco'], seg=14, rings=8)
# --- ganchos de remolque y argollas
for z in (-.62, .62):
    d.box((2.6, .62, z), (.16, .12, .08), M['oliva2']); d.cyl((2.7, .62, z - .06), (2.7, .62, z + .06), .045, M['acero'], seg=10)
    d.box((-2.72, .7, z), (.16, .12, .08), M['oliva2']); d.cyl((-2.8, .7, z - .06), (-2.8, .7, z + .06), .045, M['acero'], seg=10)
# --- guardabarros (planchas finas) con su caída delante y detrás, bordes doblados
for s in (-1, 1):
    zc = s * TZ
    d.box((.0, 1.17, zc), (5.1, .025, TW + .12), M['oliva2'])
    d.box((2.78, 1.07, zc), (.42, .025, TW + .12), M['oliva2'], rz=-.5)                            # caída delantera
    d.box((-2.72, 1.1, zc), (.3, .025, TW + .12), M['oliva2'], rz=.45)
    d.box((.0, 1.15, zc + s * (TW / 2 + .06)), (5.1, .06, .02), M['oliva'])                        # canto doblado
    bolts(d, (-2.3, 1.18, zc + s * .25), (2.3, 1.18, zc + s * .25), 18, r=.012, axis='y')
    # faro con visera y faro de marcha (lado izquierdo)
    d.cyl((2.35, 1.19, zc - s * .1), (2.35, 1.32, zc - s * .1), .02, M['acero'], seg=6)
    d.cyl((2.31, 1.38, zc - s * .1), (2.48, 1.38, zc - s * .1), .09, M['oliva2'], seg=18)
    d.cyl((2.48, 1.38, zc - s * .1), (2.49, 1.38, zc - s * .1), .075, M['cristal'], seg=18)
    d.box((2.42, 1.45, zc - s * .1), (.16, .02, .2), M['oliva'])                                    # visera
    # cajas de herramientas/estiba sobre el guardabarros (detrás)
    for k, x in enumerate((-1.25, -2.0)):
        d.box((x, 1.36, zc + s * .02), (.62, .36, .34), M['oliva2']); d.box((x, 1.545, zc + s * .02), (.66, .03, .38), M['oliva'])
        for xx in (x - .22, x + .22): d.box((xx, 1.4, zc + s * .2), (.06, .1, .02), M['acero'])      # cierres
        d.box((x, 1.47, zc + s * .195), (.4, .015, .012), M['acero'])
# --- herramientas en el guardabarros izquierdo (pala, pico, hacha, palanca, gato) con abrazaderas
zL = -TZ - .02
d.cyl((.2, 1.22, zL + .12), (1.2, 1.22, zL + .12), .022, M['madera'], seg=8); d.box((1.32, 1.22, zL + .12), (.28, .03, .18), M['acero'])   # pala
d.cyl((-.9, 1.22, zL - .1), (.1, 1.22, zL - .1), .024, M['madera'], seg=8); d.box((.12, 1.22, zL - .1), (.06, .05, .42), M['acero'])     # pico
d.cyl((.3, 1.25, zL - .12), (.95, 1.25, zL - .12), .02, M['madera'], seg=8); d.box((.97, 1.25, zL - .12), (.12, .04, .14), M['acero'])   # hacha
d.cyl((-.5, 1.21, zL + .02), (.7, 1.21, zL + .02), .015, M['acero'], seg=6)                                                            # palanca
d.box((1.6, 1.28, zL), (.3, .2, .2), M['oliva']); d.cyl((1.6, 1.38, zL), (1.6, 1.42, zL), .05, M['acero'], seg=10)                     # gato
for x in (-.6, .25, 1.0): d.box((x, 1.24, zL), (.04, .06, .36), M['acero'])                                                            # abrazaderas
# extintor y bloque del gato en el derecho
zR = TZ + .02
d.cyl((1.2, 1.2, zR), (1.2, 1.55, zR), .07, M['bidon'], seg=14); d.cyl((1.2, 1.55, zR), (1.2, 1.6, zR), .03, M['negro'], seg=8)
d.box((.4, 1.25, zR), (.4, .14, .3), M['madera'])
# cable de remolque a lo largo del costado derecho de la superestructura (dos tramos con ojales)
for y in (1.30, 1.40):
    d.cyl((-1.9, y, SW + .03), (1.6, y, SW + .03), .022, M['acero'], seg=8)
for x in (-1.95, 1.65): d.torus((x, 1.35, SW + .04), .07, .02, M['acero'], seg=14, axis='Z')
for x in (-1.2, -.2, .8): d.box((x, 1.35, SW + .03), (.05, .16, .04), M['oliva2'])
# --- costados de la superestructura: escotillas de evacuación, tornillos, soldaduras
for s in (-1, 1):
    z = s * (SW + .005)
    d.box((.25, 1.38, z), (.6, .32, .02), M['oliva2']);
    for x in (.0, .5): d.box((x, 1.38, z + s * .015), (.05, .12, .02), M['acero'])
    bolts(d, (-2.4, 1.62, z), (1.85, 1.62, z), 22, r=.014, axis='z' if s > 0 else '-z')
    bolts(d, (-2.4, 1.18, z), (1.85, 1.18, z), 22, r=.014, axis='z' if s > 0 else '-z')
# --- cubierta del motor: dos trampillas con bisagras y asas, rejillas laterales de admisión, tapones
for z in (-.45, .45):
    d.box((-1.45, 1.715, z), (1.0, .03, .72), M['oliva']); d.box((-1.45, 1.735, z), (.06, .02, .3), M['acero'])
    for x in (-1.85, -1.05): d.cyl((x, 1.73, z - .38), (x, 1.73, z - .3), .025, M['acero'], seg=8)
for s in (-1, 1):
    for i in range(7): d.box((-1.45 + (i - 3) * .12, 1.705, s * 1.2), (.06, .025, .34), M['negro'])
    d.box((-1.45, 1.70, s * 1.2), (.96, .02, .4), M['oliva2'])
for (x, z) in [(-2.3, .7), (-2.3, -.7), (-.85, .95)]: d.cyl((x, 1.7, z), (x, 1.74, z), .06, M['oliva2'], seg=12)
# bidones en soportes sobre la cubierta trasera (los de África: «jerrycan»)
for z in (-.95, -.62, .62, .95):
    d.box((-2.32, 1.95, z), (.32, .46, .14), M['bidon']); d.box((-2.32, 2.2, z - .03), (.08, .05, .04), M['negro'])
    d.box((-2.32, 1.95, z + (.075 if z > 0 else -.075)), (.24, .36, .01), M['oliva'])                # «X» estampada (relieve)
d.box((-2.32, 1.76, 0), (.4, .06, 2.1), M['acero']); d.box((-2.32, 2.0, 0), (.04, .5, 2.1), M['acero'])
# trasera: silenciador transversal con rejilla, chimeneas, luz de marcha, rueda de repuesto, lanzafumígenos
d.cyl((-2.8, .92, -.85), (-2.8, .92, .85), .14, M['oxido'], seg=18)
for i in range(9): d.cyl((-2.8, .92, -.8 + i * .2), (-2.8, .92, -.8 + i * .2 + .03), .155, M['negro'], seg=18)
for z in (-.6, .6): d.cyl((-2.8, 1.02, z), (-2.85, 1.25, z), .045, M['oxido'], seg=10)
d.box((-2.73, 1.2, .45), (.06, .1, .14), M['negro']); d.box((-2.76, 1.2, .45), (.01, .06, .1), M['cristal'])
for z in (-.25, -.12, .0, .12, .25): d.cyl((-2.75, 1.04, z), (-2.86, 1.08, z), .035, M['oliva2'], seg=10)
d.finish()

# ================= TORRETA =================
TX = .1                      # centro de la torreta en x
t = OB('torreta', .018)
# cuerpo con los costados inclinados hacia dentro (más estrecho arriba y delante)
hullp(t, [(TX + .98, 1.68, -.82), (TX + .98, 1.68, .82), (TX - 1.0, 1.68, -.96), (TX - 1.0, 1.68, .96),
          (TX + .9, 2.36, -.66), (TX + .9, 2.36, .66), (TX - .95, 2.36, -.78), (TX - .95, 2.36, .78),
          (TX + 1.02, 1.95, -.8), (TX + 1.02, 1.95, .8)], M['oliva'])
t.cyl((TX, 1.62, 0), (TX, 1.7, 0), 1.0, M['oliva2'], seg=40)       # anillo
t.finish()
td = OB('torreta_det', .01)
# mantelete con el cañón largo (50 mm) y la coaxial, protector del mantelete
td.box((TX + 1.08, 1.98, 0), (.18, .44, 1.0), M['oliva2'])
td.box((TX + 1.2, 1.98, -.02), (.14, .3, .38), M['oliva'])
td.cyl((TX + 1.27, 2.1, -.3), (TX + 1.32, 2.1, -.3), .04, M['negro'], seg=10)                         # mira
bolts(td, (TX + 1.17, 2.17, -.45), (TX + 1.17, 2.17, .45), 8, axis='x')
# visores del frontal de la torreta
for z in (-.55, .55): td.box((TX + .99, 2.12, z), (.06, .1, .2), M['oliva2']); td.box((TX + 1.025, 2.12, z), (.01, .025, .14), M['negro'])
# escotillas laterales de dos hojas con mirilla y bisagras
for s in (-1, 1):
    z = s * .85
    for k, x in enumerate((TX + .02, TX - .36)):
        td.box((x, 2.02, z), (.36, .5, .025), M['oliva2'], rx=-s * .2)
        td.box((x, 2.08, z + s * .03), (.1, .04, .02), M['negro'], rx=-s * .2)
        td.cyl((x + (.17 if k == 0 else -.17), 1.82, z), (x + (.17 if k == 0 else -.17), 2.22, z), .022, M['acero'], seg=8)
    td.box((TX + .55, 2.0, s * .8), (.1, .14, .03), M['negro'], rx=-s * .2)                            # tronera de pistola
    # lanzafumígenos (tres tubos) a cada lado, delante
    for i in range(3): td.cyl((TX + .7, 2.3, s * (.52 + i * .09)), (TX + .86, 2.42, s * (.52 + i * .09)), .035, M['oliva2'], seg=10)
# techo: escotilla del cargador, ventilador con su caperuza, ganchos de izado, tornillos
td.box((TX + .35, 2.375, .35), (.42, .03, .36), M['oliva2']); td.box((TX + .35, 2.395, .35), (.2, .02, .03), M['acero'])
td.cyl((TX + .55, 2.36, -.3), (TX + .55, 2.44, -.3), .12, M['oliva2'], seg=18); td.cyl((TX + .55, 2.44, -.3), (TX + .55, 2.47, -.3), .14, M['oliva'], seg=18)
for (x, z) in [(TX + .75, .6), (TX + .75, -.6), (TX - .8, .7), (TX - .8, -.7)]: td.torus((x, 2.4, z), .05, .015, M['acero'], seg=10, axis='Y')
bolts(td, (TX - .9, 2.37, -.7), (TX + .85, 2.37, -.62), 12, axis='y'); bolts(td, (TX - .9, 2.37, .7), (TX + .85, 2.37, .62), 12, axis='y')
# CÚPULA DEL JEFE (atrás en el centro): anillo blindado con 5 mirillas y aro de la tapa (la tapa abierta la pone scene85)
CUP = (TX - .62, 2.36, 0.0)
cx, cy, cz = CUP
td.cyl((cx, cy, cz), (cx, cy + .26, cz), .32, M['oliva'], seg=28)
td.cyl((cx, cy + .26, cz), (cx, cy + .3, cz), .3, M['oliva2'], seg=28)
td.cyl((cx, cy + .29, cz), (cx, cy + .31, cz), .24, M['negro'], seg=24)                               # el hueco (negro) por donde asoma
for k in range(5):
    a = math.pi * .25 + k * math.pi * 2 / 5
    td.box((cx + .31 * math.cos(a), cy + .15, cz + .31 * math.sin(a)), (.05, .07, .13), M['cristal'], ry=-a)
    td.box((cx + .33 * math.cos(a), cy + .21, cz + .33 * math.sin(a)), (.05, .025, .16), M['oliva2'], ry=-a)
# COFRE trasero (caja de estiba) con lona enrollada y red de camuflaje, casco colgado
td.box((TX - 1.32, 2.05, 0), (.62, .42, 1.3), M['oliva2']); td.box((TX - 1.32, 2.27, 0), (.66, .03, 1.34), M['oliva'])
for z in (-.4, .4): td.box((TX - 1.64, 2.12, z), (.02, .08, .14), M['acero'])
td.box((TX - 1.05, 1.98, 0), (.12, .08, .9), M['oliva']); bolts(td, (TX - 1.64, 1.88, -.58), (TX - 1.64, 1.88, .58), 7, axis='-x')
td.cyl((TX - 1.3, 2.4, -.62), (TX - 1.3, 2.4, .62), .1, M['lona'], seg=14)                               # lona enrollada
for z in (-.4, .0, .4): td.cyl((TX - 1.3, 2.39, z - .015), (TX - 1.3, 2.39, z + .015), .108, M['negro'], seg=14)
ell(td, (TX - 1.55, 2.32, .35), (.18, .1, .3), M['lona'], seg=12, rings=8)                              # red/petate
ell(td, (TX - 1.66, 2.05, -.52), (.13, .09, .13), M['oliva2'], seg=12, rings=8)                         # casco colgado
# antena: base en el casco (atrás a la derecha); la varilla es pieza aparte que cimbrea
td.cyl((-1.75, 1.7, 1.18), (-1.75, 1.82, 1.18), .05, M['negro'], seg=10)
td.finish()
# 85 v4: el cañón es pieza aparte ('canon', origen en el mantelete) para que suba, baje y retroceda
cn = OB('canon', .008)
cn.cyl((TX + 1.27, 1.98, -.02), (TX + 1.55, 1.98, -.02), .1, M['oliva'], seg=20)                      # manguito
cn.cyl((TX + 1.55, 1.98, -.02), (TX + 3.6, 1.98, -.02), .052, M['oliva'], seg=18)                   # tubo
cn.cyl((TX + 3.4, 1.98, -.02), (TX + 3.62, 1.98, -.02), .062, M['oliva2'], seg=18)
cn.cyl((TX + 3.62, 1.98, -.02), (TX + 3.63, 1.98, -.02), .035, M['negro'], seg=16)
cn.cyl((TX + 1.27, 2.0, .28), (TX + 1.6, 2.0, .28), .02, M['negro'], seg=8)                          # coaxial
cn.finish(origin=(TX + 1.2, 1.98, -.02))
an = OB('antena', .0)
an.cyl((-1.75, 1.82, 1.18), (-1.75, 3.85, 1.18), .009, M['negro'], seg=6)
an.finish(origin=(-1.75, 1.82, 1.18))

# ================= TREN DE RODAJE (6 ruedas con brazos de barra de torsión, 3 rodillos, motriz delante, tensora detrás) =================
WR, WY = .27, .30
WX = [-1.86, -1.19, -.52, .15, .82, 1.49]
RR, RY = .075, .80
RX = [1.2, .1, -1.0]
SP = (2.3, .66, .34)
ID = (-2.52, .58, .28)
sus = OB('suspension', .012)
for s in (-1, 1):
    zc = s * TZ
    for x in WX:
        sus.box((x + .16, .42, zc - s * .2), (.36, .08, .07), M['oliva2'], rz=-.3)                        # brazo
        sus.cyl((x + .3, .5, zc - s * .26), (x + .3, .5, zc - s * .5), .06, M['oliva'], seg=12)           # cubo de la barra de torsión
    for x in (WX[0], WX[-1]): sus.cyl((x + .2, .62, zc - s * .26), (x + .25, .42, zc - s * .26), .05, M['oxido'], seg=10)  # amortiguadores
    for x in RX: sus.box((x, RY, zc - s * .22), (.08, .08, .12), M['oliva'])
    sus.box((SP[0] - .12, SP[1], zc - s * .26), (.36, .3, .12), M['oliva'])                              # carcasa de la reductora
    sus.box((ID[0] + .1, ID[1], zc - s * .24), (.3, .2, .1), M['oliva'])
sus.finish()
def wheel(name, c, r, w, teeth=0, spokes=0, holes=0):
    o = OB(name, .008); x, y, z = c
    o.cyl((x, y, z - w / 2), (x, y, z + w / 2), r, M['goma'] if not teeth else M['oliva'], seg=30)
    for zz in (z - w / 2 - .004, z + w / 2 + .004):
        sg = 1 if zz > z else -1
        o.cyl((x, y, zz - .004), (x, y, zz + .004), r * .8, M['oliva'], seg=30)                          # disco
        o.cyl((x, y, zz), (x, y, zz + sg * .025), r * .62, M['oliva2'], seg=26, r1=r * .5)                # abombado
        o.cyl((x, y, zz + sg * .02), (x, y, zz + sg * .05), r * .2, M['oliva2'], seg=14)                  # cubo
        o.cyl((x, y, zz + sg * .05), (x, y, zz + sg * .055), r * .1, M['acero'], seg=10)
        for i in range(8):                                                                                 # tornillos del cubo
            a = i * math.pi / 4; o.cyl((x + math.cos(a) * r * .3, y + math.sin(a) * r * .3, zz + sg * .02), (x + math.cos(a) * r * .3, y + math.sin(a) * r * .3, zz + sg * .04), .011, M['acero'], seg=5)
        for i in range(holes):                                                                             # agujeros de aligerado (se ve que gira)
            a = i * 2 * math.pi / holes; o.cyl((x + math.cos(a) * r * .5, y + math.sin(a) * r * .5, zz + sg * .02), (x + math.cos(a) * r * .5, y + math.sin(a) * r * .5, zz + sg * .028), r * .1, M['negro'], seg=10)
        for i in range(spokes):
            a = i * 2 * math.pi / spokes; o.box((x + math.cos(a) * r * .5, y + math.sin(a) * r * .5, zz), (r * .55, r * .12, .02), M['oliva2'], rz=a)
    if teeth:
        for i in range(teeth):
            a = i * 2 * math.pi / teeth
            for zz in (z - w / 2 + .03, z + w / 2 - .03): o.box((x + math.cos(a) * r * 1.03, y + math.sin(a) * r * 1.03, zz), (.08, .09, .05), M['acero'], rz=a)
    return o.finish(origin=c)
for s in (-1, 1):
    S = 'R' if s > 0 else 'L'
    for k, x in enumerate(WX): wheel(f'rueda_{S}_{k}', (x, WY, s * TZ), WR, .26, holes=6)
    for k, x in enumerate(RX): wheel(f'rodillo_{S}_{k}', (x, RY, s * TZ), RR, .14, spokes=3)
    wheel(f'motriz_{S}', (SP[0], SP[1], s * TZ), SP[2] * .86, .34, teeth=19, holes=6)
    wheel(f'tensora_{S}', (ID[0], ID[1], s * TZ), ID[2], .28, spokes=6)
INFO['track'] = {'z': TZ, 'w': TW, 'wheelR': WR, 'wheelY': WY, 'wheelsX': WX, 'rollR': RR, 'rollY': RY, 'rollsX': RX, 'sprocket': SP, 'idler': ID}
INFO['rotor'] = {'x': 2.9, 'y': 1.0, 'r': .2, 'chains': [], 'chainLen': 1.0, 'halfW': 1.0}   # sin rodillo (formato compatible)
INFO['cupola'] = [CUP[0], CUP[1] + .3, CUP[2]]
INFO['length'] = [-2.9, 2.9]
json.dump(INFO, open(os.path.join(OUT, 'tanque85_info.json'), 'w'), indent=1)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'tanque85.glb'), export_format='GLB', export_apply=True)
print('OK')
