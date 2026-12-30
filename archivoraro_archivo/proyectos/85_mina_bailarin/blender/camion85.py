# 85 · Camión de carga del desierto (13-12-2026). El usuario: «los camiones de fondo parecen juguetes, lo haces sin esforzarte nada».
# Camión genérico de 3 t de 1942 (sin insignias): capó largo con rejillas laterales, calandra con barras y defensa, guardabarros curvos
# con faros y tapas de oscurecimiento, cabina con parabrisas partido, puertas con bisagras y manillas, retrovisores, estribos,
# depósito y bidones, caja de madera con tablas y estacas, arcos y lona con cuerdas, portón trasero con cadenas, rueda de repuesto,
# ruedas con tacos de tierra, cubo con tuercas y ruedas traseras gemelas.
# Coordenadas three.js: x = adelante, y = arriba, z = lateral. Suelo y = 0.   python3 camion85.py → camion85.glb
import bpy, bmesh, math, random, os
from mathutils import Matrix, Vector
OUT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(OUT, '..', '..', '83_tanque_cadenas', 'blender', 'obj_base.py')
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
def mat(name):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; return m
exec(open(BASE).read())
random.seed(851)
M = {k: mat(k) for k in ['oliva', 'oliva2', 'acero', 'goma', 'negro', 'lona', 'madera', 'cristal', 'oxido', 'bidon']}
def OB(n, bev=.012, smooth=False): o = Obj(n, smooth); o.bev = bev; return o
def hullp(o, pts, m):
    vs = [o.bm.verts.new(p) for p in pts]
    r = bmesh.ops.convex_hull(o.bm, input=vs, use_existing_faces=False)
    bad = [g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert)]
    if bad: bmesh.ops.delete(o.bm, geom=bad, context='VERTS')
    k = o.mi(m)
    for g in r['geom']:
        if isinstance(g, bmesh.types.BMFace): g.material_index = k
def arcbox(o, c, R, th, w, a0, a1, n, m):   # banda curva (guardabarros, arcos de la lona): segmentos de caja a lo largo de un arco en el plano x-y
    for i in range(n):
        a = a0 + (a1 - a0) * (i + .5) / n; L = R * abs(a1 - a0) / n * 1.08
        o.box((c[0] + math.cos(a) * R, c[1] + math.sin(a) * R, c[2]), (L, th, w), m, rz=a - math.pi / 2)

FX, RX = 2.15, -1.55          # ejes delantero y trasero
WR = .5                       # radio de rueda
CH_Y = .78                    # largueros

# ================= CHASIS Y EJES =================
ch = OB('chasis', .01)
for s in (-1, 1): ch.box((.1, CH_Y, s * .45), (6.1, .2, .09), M['negro'])
for x in (2.9, 1.2, -.3, -1.6, -2.8): ch.box((x, CH_Y, 0), (.1, .14, .9), M['negro'])
ch.cyl((FX, WR, -.95), (FX, WR, .95), .07, M['negro'], seg=10); ch.cyl((RX, WR, -1.0), (RX, WR, 1.0), .08, M['negro'], seg=10)
ch.sph((RX, WR, 0), .2, M['negro'], sc=(1, .9, 1.1))                                                                # diferencial
ch.cyl((RX + .2, WR, 0), (FX - .6, .62, 0), .045, M['acero'], seg=8)                                                  # cardán
for s in (-1, 1):
    for x0, x1 in ((FX - .55, FX + .55), (RX - .65, RX + .65)):                                                      # ballestas
        for k in range(4): ch.box(((x0 + x1) / 2, WR + .1 + k * .035, s * .45), (x1 - x0 - k * .18, .03, .08), M['acero'])
ch.box((3.2, .66, 0), (.14, .16, 2.1), M['negro'])                                                                    # parachoques
for s in (-1, 1):
    ch.torus((3.3, .66, s * .55), .07, .02, M['acero'], seg=10, axis='X')                                             # ganchos de remolque
    ch.box((-3.0, .72, s * .55), (.12, .12, .12), M['negro'])
ch.cyl((-1.0, .3, .75), (-1.0, .3, .95), .05, M['oxido'], seg=8)
ch.cyl((.55, .62, -.98), (-1.3, .62, -.98), .065, M['negro'], seg=10)                                                 # escape
ch.finish()

# ================= MORRO: capó, calandra, guardabarros, faros =================
ca = OB('capo', .015)
hullp(ca, [(x, y, z) for (x, y, zz) in [(3.05, .92, .48), (3.05, 1.55, .42), (1.72, .92, .52), (1.72, 1.66, .46)] for z in (-zz, zz)], M['oliva'])
hullp(ca, [(x, y, z) for (x, y, zz) in [(3.05, 1.55, .42), (1.72, 1.66, .46), (3.05, 1.6, .2), (1.72, 1.72, .22)] for z in (-zz, zz)], M['oliva'])  # techo del capó con lomo
ca.box((2.38, 1.69, 0), (1.3, .02, .02), M['acero'])                                                                   # bisagra central
for s in (-1, 1):
    for i in range(7): ca.box((2.05 + i * .12, 1.25, s * .505), (.05, .32, .025), M['negro'])                         # rejillas laterales
    ca.box((2.85, 1.3, s * .5), (.08, .03, .03), M['acero'])                                                          # cierres
ca.box((3.09, 1.22, 0), (.06, .66, .9), M['oliva2'])                                                                   # marco de la calandra
for i in range(9): ca.box((3.12, 1.22, -.36 + i * .09), (.03, .58, .03), M['negro'])
ca.box((3.13, 1.5, 0), (.03, .04, .84), M['oliva2'])
ca.cyl((3.12, 1.58, 0), (3.2, 1.62, 0), .04, M['acero'], seg=8)                                                       # tapón del radiador
for z in (-.42, -.14, .14, .42): ca.box((3.22, 1.05, z), (.04, .6, .04), M['oliva2'])                                 # defensa
ca.box((3.22, 1.32, 0), (.04, .04, .9), M['oliva2']); ca.box((3.22, .82, 0), (.04, .04, .9), M['oliva2'])
for s in (-1, 1):
    arcbox(ca, (FX, WR, s * .83), .66, .035, .42, math.radians(-8), math.radians(170), 12, M['oliva'])             # guardabarros curvo
    ca.box((1.42, .98, s * .83), (.15, .04, .42), M['oliva'])
    ca.box((1.62, .62, s * .83), (.04, .72, .42), M['oliva'])                                                          # faldón
    hx = 2.75; ca.cyl((hx, 1.3, s * .83), (hx + .22, 1.3, s * .83), .13, M['oliva'], seg=16)                          # faro
    ca.cyl((hx + .22, 1.3, s * .83), (hx + .235, 1.3, s * .83), .115, M['cristal'], seg=16)
    ca.box((hx + .24, 1.33, s * .83), (.012, .1, .2), M['negro'])                                                      # tapa de oscurecimiento con ranura
    ca.cyl((hx + .05, 1.17, s * .83), (hx + .05, 1.0, s * .83), .025, M['negro'], seg=6)
    ca.cyl((2.95, 1.1, s * .66), (3.0, 1.1, s * .66), .045, M['oliva2'], seg=10)                                       # luz de posición
ca.finish()

# ================= CABINA =================
cb = OB('cabina', .02)
hullp(cb, [(x, y, z) for (x, y) in [(1.72, .95), (1.72, 1.7), (1.45, 2.32), (.52, 2.36), (.48, .95)] for z in (-1.0, 1.0)], M['oliva'])
cb.finish()
cd = OB('cabina_det', .008)
for s in (-1, 1):
    # parabrisas partido (inclinado, en la cara 1.72→1.45)
    cx, cy = 1.6, 2.02; a = math.atan2(2.32 - 1.7, 1.45 - 1.72)
    cd.box((cx + .012, cy, s * .46), (.03, .52, .8), M['cristal'], rz=a - math.pi / 2)
    cd.box((cx + .02, cy, s * .9), (.04, .56, .06), M['oliva2'], rz=a - math.pi / 2)
    cd.box((1.03, 1.95, s * 1.005), (.62, .4, .02), M['cristal'])                                                      # ventanilla
    cd.box((1.03, 1.95, s * 1.01), (.66, .03, .02), M['oliva2'])
    for y in (1.2, 2.12): cd.box((1.03, y, s * 1.01), (.74, .015, .015), M['negro'])                                   # contorno de la puerta
    for x in (.66, 1.4): cd.box((x, 1.62, s * 1.01), (.015, .95, .015), M['negro'])
    for y in (1.3, 1.95): cd.box((.66, y, s * 1.02), (.05, .1, .03), M['acero'])                                       # bisagras
    cd.box((1.3, 1.62, s * 1.03), (.12, .03, .04), M['acero'])                                                         # manilla
    cd.cyl((1.66, 1.75, s * 1.0), (1.72, 1.95, s * 1.35), .012, M['negro'], seg=5)                                     # brazo del retrovisor
    cd.box((1.72, 2.02, s * 1.37), (.03, .2, .14), M['negro']); cd.box((1.735, 2.02, s * 1.37), (.01, .17, .11), M['cristal'])
    cd.box((1.0, .72, s * 1.1), (.55, .03, .24), M['acero'])                                                           # estribo
    cd.cyl((.8, .78, s * 1.06), (.8, .95, s * 1.0), .015, M['negro'], seg=5)
cd.box((1.5, 2.36, 0), (.12, .03, 1.9), M['oliva2'])                                                                   # visera
cd.cyl((.8, 2.37, -.7), (.8, 2.9, -.75), .012, M['negro'], seg=5)                                                      # antena
cd.cyl((.4, .9, .88), (-.4, .9, .88), .2, M['oliva'], seg=16)                                                          # depósito
cd.cyl((-.05, 1.12, .88), (-.05, 1.16, .88), .05, M['acero'], seg=8)
for k in range(3):                                                                                                     # bidones en soporte
    z = -.55 - k * .02; x = .25 - k * .36
    cd.box((x, 1.18, -1.0), (.32, .46, .17), M['bidon']); cd.box((x, 1.42, -1.0), (.08, .04, .04), M['negro'])
cd.box((-.05, .96, -1.0), (1.1, .04, .22), M['negro'])
cd.finish()

# ================= CAJA DE CARGA =================
bx = OB('caja', .01)
X0, X1, BW = -3.05, .36, 1.12
bx.box(((X0 + X1) / 2, 1.07, 0), (X1 - X0, .1, 2.28), M['madera'])
for s in (-1, 1):
    for k in range(3): bx.box(((X0 + X1) / 2, 1.2 + k * .17, s * BW), (X1 - X0, .15, .05), M['madera'])            # tablas
    for x in [X0 + .05 + i * (X1 - X0 - .1) / 5 for i in range(6)]: bx.box((x, 1.36, s * (BW + .03)), (.07, .6, .03), M['oliva2'])  # estacas
    bx.box(((X0 + X1) / 2, 1.66, s * (BW + .03)), (X1 - X0, .04, .04), M['oliva2'])
for k in range(3): bx.box((X1, 1.2 + k * .17, 0), (.05, .15, 2.24), M['madera'])
for k in range(3): bx.box((X0, 1.2 + k * .17, 0), (.05, .15, 2.24), M['madera'])                                     # portón
for s in (-1, 1):
    for i in range(5): bx.box((X0 - .04, 1.62 - i * .08, s * 1.0), (.03, .05, .03), M['acero'])                       # cadenas
    bx.box((X0 - .04, .95, s * .85), (.05, .12, .2), M['oxido'])                                                      # pilotos
    bx.box((X0 - .02, .98, s * .85), (.02, .07, .12), M['negro'])
    arcbox(bx, (RX, WR, s * .85), .64, .03, .62, math.radians(10), math.radians(170), 10, M['oliva'])                # guardabarros traseros
bx.cyl((X1 + .05, 1.55, 0), (X1 + .05, 1.55, .01), .01, M['negro'], seg=4)
bx.finish()

# ================= LONA =================
ln = OB('lona', .03, smooth=True)
prof = [(BW + .02, 1.66)] + [(math.cos(a) * (BW + .02), 2.2 + math.sin(a) * .62) for a in [math.radians(d) for d in range(0, 181, 15)]] + [(-(BW + .02), 1.66)]
hullp(ln, [(x, y, z) for x in (X0 + .02, X1 - .05) for (z, y) in prof], M['lona'])
ln.finish()
ld = OB('lona_det', .005)
for x in [X0 + .15 + i * (X1 - X0 - .3) / 4 for i in range(5)]:                                                      # arcos marcados en la lona
    for k in range(13):
        a0 = math.radians(k * 15); a1 = math.radians(k * 15 + 15)
        p0 = (x, 2.2 + math.sin(a0) * .655, math.cos(a0) * (BW + .055)); p1 = (x, 2.2 + math.sin(a1) * .655, math.cos(a1) * (BW + .055))
        ld.cyl(p0, p1, .018, M['oliva2'], seg=5)
    for s in (-1, 1): ld.cyl((x, 1.66, s * (BW + .055)), (x, 2.2, s * (BW + .055)), .018, M['oliva2'], seg=5)
for s in (-1, 1):
    for i in range(9): ld.cyl((X0 + .2 + i * .38, 1.72, s * (BW + .06)), (X0 + .2 + i * .38, 1.62, s * (BW + .07)), .01, M['negro'], seg=4)  # cuerdas
ld.cyl((X0 - .02, 2.55, -.95), (X0 - .02, 2.55, .95), .1, M['lona'], seg=12)                                          # faldón trasero enrollado
for z in (-.6, 0, .6): ld.cyl((X0 - .06, 2.68, z), (X0 - .06, 2.42, z), .012, M['negro'], seg=4)
ld.cyl((-.4, 2.2, BW + .25), (-.4, 2.2, BW + .26), .01, M['negro'], seg=4)
# rueda de repuesto detrás de la cabina
ld.cyl((.44, 1.62, -.0), (.3, 1.62, .0), .46, M['goma'], seg=22); ld.cyl((.29, 1.62, 0), (.27, 1.62, 0), .26, M['oliva'], seg=16)
ld.finish()

# ================= RUEDAS =================
def wheel(name, c, r, w, dual=False):
    o = OB(name, .008); x, y, z = c; sg = 1 if z > 0 else -1
    zs = [z, z - sg * (w + .03)] if dual else [z]
    for zc in zs:
        o.cyl((x, y, zc - w / 2), (x, y, zc + w / 2), r, M['goma'], seg=28)
        for i in range(20):                                                                                         # tacos
            a = i * 2 * math.pi / 20
            for side in (-1, 1):
                o.box((x + math.cos(a) * r, y + math.sin(a) * r, zc + side * w * .22), (.07, .04, w * .4), M['goma'], rz=a + side * .35)
    zz = zs[0] + sg * w / 2
    o.cyl((x, y, zz), (x, y, zz + sg * .02), r * .62, M['oliva'], seg=24)                                            # llanta
    o.cyl((x, y, zz + sg * .02), (x, y, zz + sg * .06), r * .3, M['oliva2'], seg=16, r1=r * .22)                     # cubo
    o.cyl((x, y, zz + sg * .06), (x, y, zz + sg * .07), r * .1, M['acero'], seg=8)
    for i in range(8):
        a = i * math.pi / 4; o.cyl((x + math.cos(a) * r * .4, y + math.sin(a) * r * .4, zz + sg * .02), (x + math.cos(a) * r * .4, y + math.sin(a) * r * .4, zz + sg * .04), .018, M['acero'], seg=6)
    for i in range(6):
        a = i * math.pi / 3 + .3; o.cyl((x + math.cos(a) * r * .52, y + math.sin(a) * r * .52, zz + sg * .021), (x + math.cos(a) * r * .52, y + math.sin(a) * r * .52, zz + sg * .026), r * .06, M['negro'], seg=8)
    return o.finish(origin=c)
for s in (-1, 1):
    S = 'R' if s > 0 else 'L'
    wheel(f'rueda_{S}_0', (FX, WR, s * .83), WR, .3)
    wheel(f'rueda_{S}_1', (RX, WR, s * .98), WR, .28, dual=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'camion85.glb'), export_format='GLB', export_apply=True)
print('OK')
