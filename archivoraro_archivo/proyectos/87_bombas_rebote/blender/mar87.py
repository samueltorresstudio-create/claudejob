# 87 · Bombas de rebote — ESCENARIO NUEVO: fiordo de montaña con el ACORAZADO enemigo fondeado tras sus REDES antitorpedo,
# el AVIÓN bimotor (estilo de los cazabombarderos de madera de la 2.ª GM, sin copiar ninguno: nada de bolas, fuselaje con secciones de verdad,
# alas con perfil, góndolas, hélices de 3 palas como piezas aparte para girarlas) y la BOMBA-BARRIL giratoria colgada bajo la panza.
# Coordenadas three.js: y arriba; el agua en y = 0. El barco a lo largo de x en z = 0 (proa hacia +x); el avión llega desde +z volando hacia -z.
# El avión y la bomba se construyen en el origen (morro hacia -z) y scene87.js los mueve; las hélices llevan su origen en el buje.
import bpy, bmesh, math, random, os, json
from mathutils import Matrix, Vector
OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
def mat(name):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; return m
exec(open(os.path.join(OUT, 'obj_base.py')).read())
random.seed(87)
NAMES = ['av_camo', 'av_bajo', 'av_vidrio', 'av_marco', 'av_metal', 'av_negro', 'av_helice', 'av_punta', 'av_spinner', 'av_escape', 'av_interior', 'av_asiento',
         'av_panel', 'av_rueda', 'bomba', 'bomba_aro', 'bq_casco', 'bq_rojo', 'bq_negro', 'bq_cubierta', 'bq_gris', 'bq_gris2', 'bq_oscuro', 'bq_canon', 'bq_ventana',
         'bq_bote', 'bq_lona', 'bq_madera', 'bq_mantel', 'bq_blanco', 'bq_bandera', 'bq_cadena', 'bq_luz', 'red_boya', 'red_boya2', 'red_cable', 'roca', 'roca2',
         'pino', 'pino2', 'tronco', 'hierba', 'nieve', 'casa1', 'casa2', 'casa3', 'tejado', 'tejado2', 'muelle', 'faro', 'faro2', 'bat_saco', 'bat_canon', 'vela']
M = {k: mat(k) for k in NAMES}
def OB(n, bev=.0, smooth=False): o = Obj(n, smooth); o.bev = bev; return o

def loft(o, rings, m, cap0=True, cap1=True, mat_fn=None):
    """rings: lista de anillos (mismo nº de puntos, en orden). Cierra en anillo y tapa los extremos con un abanico."""
    V = [[o.bm.verts.new(p) for p in r] for r in rings]; n = len(rings[0]); fs = []
    for a, b in zip(V[:-1], V[1:]):
        for i in range(n): fs.append(o.bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])))
    for cap, ring, rev in ((cap0, V[0], True), (cap1, V[-1], False)):
        if not cap: continue
        c = o.bm.verts.new(tuple(sum(v.co[k] for v in ring) / n for k in range(3)))
        for i in range(n):
            q = (ring[i], ring[(i + 1) % n], c) if not rev else (ring[(i + 1) % n], ring[i], c)
            fs.append(o.bm.faces.new(q))
    k = o.mi(m)
    for f in fs: f.material_index = k
    if mat_fn:
        o.bm.normal_update()
        for f in fs: f.material_index = o.mi(mat_fn(f))
    return fs

def supere(cx, cy, cz, w, h, n=20, e=2.4, axis='z'):
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi; c, s = math.cos(a), math.sin(a)
        x = w / 2 * math.copysign(abs(c) ** (2 / e), c); y = h / 2 * math.copysign(abs(s) ** (2 / e), s)
        pts.append((cx + x, cy + y, cz) if axis == 'z' else (cx, cy + y, cz + x))
    return pts

# =========================================================== AVIÓN (morro hacia -z, origen en el centro de masas, a escala ×1.35)
def camo_or_belly(f):
    return M['av_bajo'] if f.normal.y < -.35 else M['av_camo']
av = OB('av_fuselaje', smooth=True)
ST = [(-8.55, .14, .14, .05), (-8.35, .78, .74, .05), (-7.9, 1.32, 1.34, .08), (-7.2, 1.78, 1.86, .12), (-6.3, 2.12, 2.26, .16), (-5.2, 2.32, 2.48, .18),
      (-3.6, 2.34, 2.5, .18), (-2.0, 2.24, 2.36, .15), (-.4, 2.04, 2.12, .12), (1.4, 1.74, 1.84, .14), (3.2, 1.38, 1.5, .2), (5.0, 1.02, 1.18, .3),
      (6.6, .72, .9, .42), (7.9, .44, .66, .52), (8.6, .18, .4, .58)]
loft(av, [supere(0, cy, z, w, h, n=24, e=2.3) for (z, w, h, cy) in ST], M['av_camo'], mat_fn=camo_or_belly)
av.finish()
# cabina: cúpula de cristal grande (caben las dos cabezas de los personajes, que miden 0,8 m) con marcos
cab = OB('av_cabina', smooth=True)
rings = []
for k in range(11):
    z = -6.4 + k * .4; u = (z + 4.4) / 2.05; sw = max(0, 1 - u * u) ** .5
    rings.append([(1.18 * sw * math.cos(a), 1.15 + .02 + .92 * sw * math.sin(a), z) for a in [math.pi * i / 14 for i in range(15)]])
fs = []
V = [[cab.bm.verts.new(p) for p in r] for r in rings]
for a, b in zip(V[:-1], V[1:]):
    for i in range(14): fs.append(cab.bm.faces.new((a[i], b[i], b[i + 1], a[i + 1])))
for f in fs: f.material_index = cab.mi(M['av_vidrio'])
cab.finish()
fr = OB('av_marcos')
for z in [-5.9, -4.75, -3.0]:   # pocos marcos (no tapan las caras)
    u = (z + 4.4) / 2.05; sw = max(0, 1 - u * u) ** .5
    pts = [(1.2 * sw * math.cos(a), 1.17 + .93 * sw * math.sin(a), z) for a in [math.pi * i / 10 for i in range(11)]]
    for p, q in zip(pts[:-1], pts[1:]): fr.cyl(p, q, .035, M['av_marco'], seg=6)
for a in [math.pi * .5]:
    pts = []
    for k in range(13):
        z = -6.35 + k * .32; u = (z + 4.4) / 2.05; sw = max(0, 1 - u * u) ** .5
        pts.append((1.2 * sw * math.cos(a), 1.17 + .93 * sw * math.sin(a), z))
    for p, q in zip(pts[:-1], pts[1:]): fr.cyl(p, q, .03, M['av_marco'], seg=6)
fr.finish()
# interior de la cabina: suelo, dos asientos, tablero de instrumentos, palanca (se ve a través del cristal)
inn = OB('av_interior')
inn.box((0, .62, -4.3), (2.0, .06, 3.4), M['av_interior'])
for sx in (-.58, .58):
    inn.box((sx, .95, -3.6), (.7, .14, .66), M['av_asiento']); inn.box((sx, 1.22, -3.28), (.66, .56, .12), M['av_asiento'])  # respaldo bajo: no asoma por la cúpula
inn.box((0, 1.25, -5.55), (2.0, .55, .12), M['av_panel'], rx=-.35)
for i in range(7):
    inn.cyl((-.8 + i * .27, 1.28, -5.6), (-.8 + i * .27, 1.28, -5.66), .08, M['av_metal'], seg=10)
inn.cyl((-.58, .7, -4.6), (-.58, 1.25, -4.75), .03, M['av_negro'], seg=6); inn.cyl((-.78, 1.25, -4.75), (-.38, 1.25, -4.75), .03, M['av_negro'], seg=6)
inn.finish()
# alas con perfil (12 % de grosor), estrechándose hacia la punta redondeada, con diedro
def airfoil(span_x, le_z, chord, y0, t=.12, n=10):
    top, bot = [], []
    for i in range(n + 1):
        u = i / n; xx = (1 - math.cos(u * math.pi)) / 2
        th = 5 * t * (.2969 * math.sqrt(xx) - .126 * xx - .3516 * xx ** 2 + .2843 * xx ** 3 - .1036 * xx ** 4) * chord
        top.append((span_x, y0 + th, le_z + xx * chord)); bot.append((span_x, y0 - th * .7, le_z + xx * chord))
    return top + list(reversed(bot[1:-1]))
for sd in (-1, 1):
    w = OB('av_ala' + ('L' if sd < 0 else 'R'), smooth=True)
    secs = []
    for k in range(12):
        s = k / 11; x = sd * (1.0 + s * 10.2); chord = 4.1 - 2.2 * s; le = -2.9 + 1.25 * s
        if s > .82: q = (s - .82) / .18; chord *= (1 - .55 * q * q); le += .45 * q * q
        secs.append(airfoil(x, le, chord, -.35 + .07 * abs(x - sd)))
    if sd < 0: secs = [list(reversed(r)) for r in secs]
    loft(w, secs, M['av_camo'], mat_fn=camo_or_belly)
    w.finish()
    # alerón (línea) y luz de posición en la punta
    det = OB('av_aladet' + ('L' if sd < 0 else 'R'))
    det.sph((sd * 11.05, -.3 + .07 * 10.05, -.45), .09, M['av_punta'] if sd > 0 else M['bq_rojo'], seg=8, rings=5)
    det.cyl((sd * 1.4, -.33, -3.0), (sd * 2.6, -.31, -2.95), .16, M['av_negro'], seg=8)          # toma del radiador en el borde de ataque
    det.finish()
    # góndola del motor
    g = OB('av_gondola' + ('L' if sd < 0 else 'R'), smooth=True)
    NX = sd * 3.7
    GS = [(-4.6, .62, .66, -.36), (-4.3, 1.04, 1.12, -.38), (-3.6, 1.18, 1.32, -.4), (-2.2, 1.14, 1.4, -.46), (-.4, 1.02, 1.32, -.52), (1.4, .72, .98, -.56),
          (2.8, .36, .54, -.5), (3.4, .12, .2, -.46)]
    loft(g, [supere(NX, cy, z, w_, h_, n=18, e=2.2) for (z, w_, h_, cy) in GS], M['av_camo'], mat_fn=camo_or_belly)
    g.finish()
    ex = OB('av_escapes' + ('L' if sd < 0 else 'R'))
    for j in range(6):
        for ss in (-1, 1):
            z = -3.7 + j * .32; ex.cyl((NX + ss * .58, -.12, z), (NX + ss * .74, -.2, z + .14), .06, M['av_escape'], seg=6)
    ex.finish()
    sp = OB('av_spinner' + ('L' if sd < 0 else 'R'), smooth=True)
    sp.cyl((NX, -.36, -4.62), (NX, -.36, -5.5), .5, M['av_spinner'], seg=18, r1=.04)
    sp.finish(origin=(NX, -.36, -4.9))
    # hélice de 3 palas (pieza aparte, origen en el buje → se gira en three.js alrededor de z)
    h = OB('av_helice' + ('L' if sd < 0 else 'R'), smooth=True)
    for b in range(3):
        a0 = b * 2 * math.pi / 3 + .3
        secs = []
        for k in range(8):
            r = .35 + k / 7 * 1.65; ch = .34 - .12 * (k / 7) ** 2; tw = .55 - .4 * k / 7; th = .05 * (1 - .6 * k / 7)
            ca, sa = math.cos(a0), math.sin(a0)
            cx, cy = NX + ca * r, -.36 + sa * r
            tx, ty = -sa, ca   # tangente
            pts = []
            for (u, v) in [(-.5, 0), (-.2, 1), (.25, .8), (.5, 0), (.25, -.6), (-.2, -.7)]:
                du = u * ch; dv = v * th
                pts.append((cx + tx * du * math.cos(tw), cy + ty * du * math.cos(tw), -4.75 + du * math.sin(tw) + dv))
            secs.append(pts)
        loft(h, secs, M['av_helice'], mat_fn=(lambda f, k0=None: M['av_helice']))
        # punta amarilla
        h.box((NX + math.cos(a0) * 1.93, -.36 + math.sin(a0) * 1.93, -4.75), (.22, .22, .08), M['av_punta'], rz=a0)
    h.finish(origin=(NX, -.36, -4.75))
# cola: deriva con timón y estabilizadores
t = OB('av_cola', smooth=True)
secs = []
for k in range(8):
    s = k / 7; y = .45 + s * 2.6; ch = 3.0 - 1.5 * s; le = 5.9 + 1.0 * s
    if s > .7: q = (s - .7) / .3; ch *= 1 - .5 * q * q; le += .5 * q * q
    p = airfoil(0, le, ch, 0, t=.10)
    secs.append([(pp[1] * 1.0, y, pp[2]) for pp in p])
loft(t, secs, M['av_camo'])
for sd in (-1, 1):
    secs = []
    for k in range(7):
        s = k / 6; x = sd * (.3 + s * 3.4); ch = 2.3 - 1.0 * s; le = 6.2 + .7 * s
        if s > .7: q = (s - .7) / .3; ch *= 1 - .5 * q * q; le += .35 * q * q
        secs.append(airfoil(x, le, ch, .62))
    if sd < 0: secs = [list(reversed(r)) for r in secs]
    loft(t, secs, M['av_camo'], mat_fn=camo_or_belly)
t.finish()
# detalles: antena con cable, tubo pitot, rueda de cola, compuertas, soportes y motor de la bomba
d = OB('av_detalles')
d.cyl((0, 1.1, -1.2), (0, 2.1, -.9), .04, M['av_negro'], seg=5); d.cyl((0, 2.05, -.95), (0, 2.6, 7.2), .012, M['av_negro'], seg=3)
d.cyl((-9.2, -.3, -2.6), (-9.2, -.3, -3.6), .025, M['av_metal'], seg=5)
d.cyl((0, -.35, 7.6), (0, -.6, 7.6), .05, M['av_negro'], seg=5); d.cyl((-.08, -.66, 7.6), (.08, -.66, 7.6), .14, M['av_rueda'], seg=12)
# horquillas que sujetan la bomba por los dos lados (giran con ella sobre su eje x)
for sd in (-1, 1):
    d.box((sd * .92, -1.15, -1.6), (.12, 1.1, .5), M['av_metal'], rz=sd * .12)
    d.cyl((sd * .84, -1.62, -1.6), (sd * .98, -1.62, -1.6), .2, M['av_negro'], seg=12)
d.box((.0, -1.05, -.55), (.55, .5, .7), M['av_metal'])                       # motor hidráulico que hace girar la bomba
d.cyl((.25, -1.12, -.55), (.82, -1.55, -1.45), .05, M['av_negro'], seg=5)   # correa al lado derecho
d.finish()
# BOMBA-BARRIL (pieza aparte, origen en su centro, eje de giro = x). Se coloca bajo la panza en (0, -1.62, -1.6).
b = OB('bomba', smooth=True)
BR = []
for k in range(13):
    u = k / 12; x = -.82 + 1.64 * u; r = .78 + .07 * math.sin(u * math.pi)
    if k in (0, 12): r = .62
    BR.append(supere(x, 0, 0, r * 2, r * 2, n=24, e=2.0, axis='x'))
loft(b, BR, M['bomba'])
for x in (-.82, .82):
    b.torus((x, 0, 0), .7, .06, M['bomba_aro'], seg=24, axis='X')
b.finish()
ba = OB('bomba_det')    # aros y franjas (para que el giro se lea): dos cinchas y una franja amarilla
for x in (-.42, .42):
    for i in range(24):
        a0, a1 = i / 24 * 2 * math.pi, (i + 1) / 24 * 2 * math.pi
        ba.cyl((x, .87 * math.cos(a0), .87 * math.sin(a0)), (x, .87 * math.cos(a1), .87 * math.sin(a1)), .045, M['bomba_aro'], seg=5)
ba.box((0, .86, 0), (1.5, .06, .3), M['av_punta'])
ba.box((0, -.86, 0), (1.5, .06, .3), M['av_punta'])
ba.finish()
# colocar las piezas de la bomba
for n in ('bomba', 'bomba_det'):
    bpy.data.objects[n].location = (0, 1.6, -1.62)   # blender (x, -z, y)

# =========================================================== ACORAZADO (a lo largo de x, proa en +x; eslora 150, manga 24)
L2, B2 = 75., 12.
def hb(x):   # media manga
    u = x / L2
    if u > .55: q = (u - .55) / .45; return B2 * (1 - q ** 1.6) ** .9
    if u < -.6: q = (-u - .6) / .4; return B2 * (1 - .55 * q ** 2.2)
    return B2
def dk(x):   # altura de la cubierta (arrufo: proa alta)
    u = x / L2; return 8.0 + 2.6 * max(0, u - .2) ** 2 * 4 + .6 * max(0, -u - .5) * 2
hull = OB('bq_casco', smooth=False)
rings = []
for k in range(41):
    x = -L2 + 2 * L2 * k / 40; w = max(hb(x), .25); D = dk(x)
    ring = []
    for (u, v) in [(-1, -7), (-.92, -7.6), (-.6, -8), (0, -8.1), (.6, -8), (.92, -7.6), (1, -7), (1.04, -3), (1.08, 0), (1.12, 3), (1.15, 6), (1.16, 1)]:
        pass
    prof = [(0, -8.0), (.55, -7.9), (.9, -7.1), (.98, -4), (1.0, 0), (1.04, .3), (1.08, 3), (1.12, 5.5), (1.14, 1.0)]
    side = [(u * w, (D if v == 1.0 and u > 1.13 else v)) for (u, v) in prof]
    side[-1] = (1.14 * w, D)
    pts = [(x, yy, zz) for (zz, yy) in side] + [(x, yy, -zz) for (zz, yy) in reversed(side[1:])]
    # orden en anillo
    ring = [(x, side[i][1], side[i][0]) for i in range(len(side))] + [(x, side[i][1], -side[i][0]) for i in range(len(side) - 1, 0, -1)]
    rings.append(ring)
def hullmat(f):
    c = f.calc_center_median(); y = c.y if False else c.z   # (aún en coordenadas three: y es la 2.ª)
    return M['bq_casco']
fs = loft(hull, rings, M['bq_casco'])
for f in fs:
    cy = sum(v.co.y for v in f.verts) / len(f.verts)
    if cy < .15: f.material_index = hull.mi(M['bq_rojo'])
    elif cy < .5: f.material_index = hull.mi(M['bq_negro'])
hull.finish()
# cubierta de tablones (encima del casco, siguiendo el arrufo)
deck = OB('bq_cubierta')
DR = []
for k in range(41):
    x = -L2 + 2 * L2 * k / 40; w = max(hb(x), .25) * 1.12; D = dk(x) + .02
    DR.append([(x, D, -w), (x, D, w)])
vs = [[deck.bm.verts.new(p) for p in r] for r in DR]
for a, c in zip(vs[:-1], vs[1:]): deck.bm.faces.new((a[0], c[0], c[1], a[1])).material_index = deck.mi(M['bq_cubierta'])
deck.finish()
# borda (regala) baja y candeleros con cadena a lo largo de la cubierta
rail = OB('bq_borda')
for sd in (-1, 1):
    pts = [(-L2 + 2 * L2 * k / 40, dk(-L2 + 2 * L2 * k / 40), sd * max(hb(-L2 + 2 * L2 * k / 40), .25) * 1.12) for k in range(41)]
    for p, q in zip(pts[:-1], pts[1:]):
        rail.cyl((p[0], p[1] + 1.0, p[2]), (q[0], q[1] + 1.0, q[2]), .05, M['bq_gris2'], seg=5)
        rail.cyl((p[0], p[1] + .55, p[2]), (q[0], q[1] + .55, q[2]), .035, M['bq_gris2'], seg=4)
        rail.cyl(p, (p[0], p[1] + 1.0, p[2]), .05, M['bq_gris2'], seg=5)
rail.finish()
# superestructura escalonada con puente, chimenea, mástil trípode, torres y cañones
sup = OB('bq_super', bev=.12)
def deckbox(x, y0, w, h, d, m='bq_gris'): sup.box((x, y0 + h / 2, 0), (w, h, d), M[m])
deckbox(4, 8.2, 52, 3.2, 17)                 # 1.º piso
deckbox(10, 11.3, 30, 3.0, 13)               # 2.º piso
deckbox(18, 14.2, 14, 3.4, 10)               # puente
deckbox(19, 17.5, 9, 2.6, 8, 'bq_gris2')     # puente alto
sup.box((24.1, 15.9, 0), (.4, 1.4, 9.2), M['bq_ventana'])          # ventanas del puente (cara de proa)
sup.box((18, 15.9, 5.05), (13, 1.2, .3), M['bq_ventana']); sup.box((18, 15.9, -5.05), (13, 1.2, .3), M['bq_ventana'])
sup.box((-14, 12.8, 0), (12, 3, 11), M['bq_gris'])          # piso de popa
sup.finish()
fun = OB('bq_chimenea', smooth=True)
rings = [supere(0, y, 0, 7.0 if y < 22 else 7.6, 1, n=20, e=2.2) for y in []]
FR = []
for k in range(7):
    y = 14 + k * 2.2; w = 8.4 - k * .25; dd = 5.2 - k * .1
    FR.append([(2 + w / 2 * math.cos(a) - .45 * k, y, dd / 2 * math.sin(a)) for a in [i / 20 * 2 * math.pi for i in range(20)]])
loft(fun, FR, M['bq_gris2'], cap1=False)
fun.finish()
fc = OB('bq_chimenea_tapa')
fc.box((2 - 2.7, 27.3, 0), (7.4, .35, 4.6), M['bq_negro'])
for k in range(5): fc.box((2 - 2.7, 27.0, -1.8 + k * .9), (7.2, .12, .12), M['bq_oscuro'])
fc.box((2 - 2.7, 26.0, 0), (8.2, .9, 5.6), M['bq_negro'])
fc.finish()
mast = OB('bq_mastil')
for (dx, dz) in [(0, 0), (-3.2, 2.2), (-3.2, -2.2)]:
    mast.cyl((22 + dx, 20, dz), (21, 40, 0), .32, M['bq_gris2'], seg=8)
mast.cyl((21, 40, 0), (21, 48, 0), .2, M['bq_gris2'], seg=6)
mast.cyl((21, 31, 0), (21, 32.2, 0), 2.8, M['bq_gris'], seg=16)          # cofa
mast.box((21, 42, 0), (.2, .2, 9), M['bq_gris2'])                           # verga
mast.cyl((21, 33, 0), (21, 34.2, 0), 1.8, M['bq_oscuro'], seg=14)
mast.box((21, 35.2, 0), (1.2, 1.0, 6.5), M['bq_gris'])                      # telémetro
for sd in (-1, 1):
    mast.cyl((21, 42, sd * 4.4), (-30, 18, 0), .03, M['bq_cadena'], seg=3)   # drizas
    mast.cyl((21, 42, sd * 4.4), (70, 12, 0), .03, M['bq_cadena'], seg=3)
mast.finish()
# torres de 2 cañones (2 a proa, 2 a popa)
def turret(name, x, y0, rot):
    tt = OB(name, bev=.15)
    tt.box((x, y0 + .6, 0), (7.6, 1.2, 7.6), M['bq_gris2'])
    tt.box((x - .6 * rot, y0 + 2.2, 0), (9.0, 2.6, 7.4), M['bq_gris'])
    tt.box((x + 3.2 * rot, y0 + 2.0, 0), (2.6, 2.2, 6.8), M['bq_gris'], ry=0)
    for sd in (-1, 1):
        tt.cyl((x + 4.3 * rot, y0 + 2.2, sd * 1.4), (x + 15.5 * rot, y0 + 2.6, sd * 1.4), .38, M['bq_canon'], seg=12, r1=.3)
        tt.cyl((x + 4.0 * rot, y0 + 2.2, sd * 1.4), (x + 5.2 * rot, y0 + 2.2, sd * 1.4), .7, M['bq_oscuro'], seg=12)
    tt.box((x - 3.5 * rot, y0 + 3.7, 2.5), (1.0, .7, 1.2), M['bq_oscuro'])
    tt.finish()
turret('bq_torreA', 44, dk(44), 1); turret('bq_torreB', 31, 11.2, 1)
turret('bq_torreC', -32, 11.2 + 3, -1); turret('bq_torreD', -48, dk(-48), -1)
# torretas secundarias y antiaéreos a los costados
sec = OB('bq_secundarios', bev=.08)
for x in (-6, 6, 16):
    for sd in (-1, 1):
        sec.box((x, 12.1, sd * 7.6), (3.4, 1.6, 3.0), M['bq_gris'])
        sec.cyl((x + 1.2, 12.3, sd * 8.3), (x + 1.2, 12.5, sd * 13.0), .14, M['bq_canon'], seg=8)
        sec.cyl((x - .6, 12.3, sd * 8.3), (x - .6, 12.5, sd * 13.0), .14, M['bq_canon'], seg=8)
for x in (-22, -2, 26):
    for sd in (-1, 1):
        sec.cyl((x, 14.4, sd * 5.8), (x, 15.2, sd * 5.8), .9, M['bq_gris2'], seg=10)
        for j in (-.25, .25): sec.cyl((x + j, 15.0, sd * 5.8), (x + j + .3, 17.4, sd * 6.6), .07, M['bq_canon'], seg=6)
sec.finish()
# botes salvavidas en sus pescantes, reflectores, ancla, cabrestantes, bandera enemiga inventada
deco = OB('bq_deco', smooth=False)
for i, x in enumerate((-10, -4, 2)):
    for sd in (-1, 1):
        deco.box((x, 15.0, sd * 6.4), (5.0, .9, 1.6), M['bq_bote'])
        deco.box((x, 15.5, sd * 6.4), (4.6, .15, 1.4), M['bq_lona'])
        for dx in (-2, 2):
            deco.cyl((x + dx, 14.3, sd * 5.6), (x + dx, 16.6, sd * 6.0), .1, M['bq_gris2'], seg=5); deco.cyl((x + dx, 16.6, sd * 6.0), (x + dx, 16.3, sd * 6.5), .08, M['bq_gris2'], seg=5)
for (x, y, z) in [(14, 18.0, 4.2), (14, 18.0, -4.2), (-4, 29.0, 0)]:
    deco.cyl((x, y, z), (x, y + .9, z), .7, M['bq_oscuro'], seg=12); deco.cyl((x + .6, y + .45, z), (x + .75, y + .45, z), .6, M['bq_luz'], seg=12)
for sd in (-1, 1):
    deco.box((66, 6.8, sd * 6.0), (1.6, 2.2, .3), M['bq_negro'])   # anclas en sus escobenes
    deco.cyl((60, dk(60) + .4, sd * 2.2), (60, dk(60) + 1.3, sd * 2.2), .9, M['bq_oscuro'], seg=12)
    for k in range(10): deco.torus((61 + k * .5, dk(61) + .12, sd * 3.2), .2, .05, M['bq_cadena'], seg=8)
deco.cyl((-73, 10.4, 0), (-73, 17, 0), .1, M['bq_gris2'], seg=6)
deco.finish()
flag = OB('bq_bandera')
flag.box((-74.6, 16.2, 0), (3.0, 1.8, .05), M['bq_bandera'])
flag.finish()
# mesa del DESAYUNO del capitán en la cubierta de proa (lado +z, de cara al avión), con mantel, cafetera, taza, tostadas y periódico
bk = OB('bq_desayuno')
TX, TZ = 54.0, 4.0; TY = dk(TX)
bk.cyl((TX, TY, TZ), (TX, TY + .74, TZ), .05, M['bq_madera'], seg=6)
bk.cyl((TX, TY + .74, TZ), (TX, TY + .78, TZ), .55, M['bq_mantel'], seg=16)
bk.cyl((TX, TY + .02, TZ), (TX, TY + .06, TZ), .3, M['bq_madera'], seg=10)
bk.cyl((TX - .2, TY + .78, TZ - .15), (TX - .2, TY + 1.02, TZ - .15), .08, M['bq_blanco'], seg=10, r1=.06)   # cafetera
bk.cyl((TX + .15, TY + .78, TZ + .2), (TX + .15, TY + .8, TZ + .2), .13, M['bq_blanco'], seg=12)            # plato
bk.box((TX + .25, TY + .82, TZ - .2), (.18, .03, .14), M['bq_madera'])                                        # tostada
bk.box((TX - .1, TY + .8, TZ + .3), (.42, .02, .3), M['bq_blanco'], ry=.4)                                    # periódico
bk.cyl((TX - 1.0, TY, TZ + .1), (TX - 1.0, TY + .5, TZ + .1), .25, M['bq_madera'], seg=10)                   # silla (asiento), a la izquierda: no tapa al capitán
bk.box((TX - 1.25, TY + .9, TZ + .1), (.06, .8, .5), M['bq_madera'])
bk.finish()

# =========================================================== REDES antitorpedo: línea de boyas a 40 m del costado (z = 40), con cables
RZ = 40.0
red = OB('red_boyas', smooth=False)
BOYAS = []
for k in range(23):
    x = -88 + k * 8; z = RZ + 2.5 * math.sin(k * .55); BOYAS.append((x, z))
    red.cyl((x, -.3, z), (x, .55, z), .55, M['red_boya'] if k % 2 else M['red_boya2'], seg=12)
    red.cyl((x, .55, z), (x, .85, z), .3, M['red_boya'] if k % 2 == 0 else M['red_boya2'], seg=10)
    red.torus((x, .2, z), .58, .06, M['red_cable'], seg=12)
for (x0, z0), (x1, z1) in zip(BOYAS[:-1], BOYAS[1:]):
    pts = [(x0 + (x1 - x0) * u, .32 - .25 * math.sin(u * math.pi), z0 + (z1 - z0) * u) for u in [i / 6 for i in range(7)]]
    for p, q in zip(pts[:-1], pts[1:]): red.cyl(p, q, .05, M['red_cable'], seg=4)
red.finish()

# =========================================================== FIORDO: montañas a los dos lados y al fondo, nieve arriba, pinos, pueblo, faro y batería
def hmount(x, z):
    # agua en el centro (canal de ~200 m de ancho a lo largo de x, que se cierra al fondo en -z)
    dz = -z - 110; side = max(0, abs(x) - 120)
    base = max(0, dz) * .5 + side * .45 - 4
    n = 18 * math.sin(x * .021 + 1.3) * math.sin(z * .017 - .4) + 9 * math.sin(x * .053 - z * .041) + 4 * math.sin(x * .13 + z * .11)
    return base + n * min(1, max(0, base + 6) / 30)
def grid(name, x0, x1, z0, z1, n, m, fn, mats):
    o = OB(name, smooth=True); vs = []
    for j in range(m + 1):
        row = []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n; z = z0 + (z1 - z0) * j / m; row.append(o.bm.verts.new((x, fn(x, z), z)))
        vs.append(row)
    for j in range(m):
        for i in range(n):
            f = o.bm.faces.new((vs[j][i], vs[j + 1][i], vs[j + 1][i + 1], vs[j][i + 1]))
            cy = sum(v.co.y for v in f.verts) / 4
            f.material_index = o.mi(mats(cy, f))
    return o
def mmat(y, f):
    if y < .5: return M['roca2']
    if y > 175 + 20 * math.sin(f.verts[0].co.x * .05): return M['nieve']
    if y > 70: return M['roca']
    return M['hierba']
fj = grid('fiordo', -700, 700, -620, 260, 110, 70, lambda x, z: max(-6, hmount(x, z) if z < -60 else max(0, abs(x) - 140) * .7 - 5 + (8 * math.sin(z * .05) if abs(x) > 140 else 0)), mmat)
fj.finish()
# pinos (conos apilados) por las laderas bajas, sin tapar el canal
pin = OB('pinos')
random.seed(7)
n = 0
while n < 1100:
    x = random.uniform(-650, 650); z = random.uniform(-600, 200)
    y = hmount(x, z) if z < -60 else (max(0, abs(x) - 140) * .7 - 5 + (8 * math.sin(z * .05) if abs(x) > 140 else 0))
    if y < 2.5 or y > 85: continue
    if abs(x) < 150 and z > -75: continue
    h = random.uniform(9, 16); r = h * .26
    pin.cyl((x, y - .5, z), (x, y + h * .25, z), r * .12, M['tronco'], seg=5)
    for k in range(3):
        y0 = y + h * (.18 + k * .26); pin.cyl((x, y0, z), (x, y0 + h * .42, z), r * (1 - k * .25), M['pino' if (n + k) % 3 else 'pino2'], seg=7, r1=.02)
    n += 1
pin.finish()
# pueblo de pescadores en la orilla del fondo (casas de madera roja y ocre, tejados oscuros, muelle con barcas)
vil = OB('pueblo', bev=.08)
random.seed(11)
for k in range(16):
    x = -150 + k * 19 + random.uniform(-4, 4); z = -78 - random.uniform(0, 26); y = max(1, hmount(x, z))
    w, d_, h_ = random.uniform(7, 11), random.uniform(6, 9), random.uniform(4.5, 7)
    ry = random.uniform(-.2, .2)
    vil.box((x, y + h_ / 2, z), (w, h_, d_), M[random.choice(['casa1', 'casa2', 'casa3'])], ry=ry)
    pts = [(-w / 2 - .4, 0), (w / 2 + .4, 0), (0, h_ * .55)]
    vs = vil.prism([(px, py) for (px, py) in pts], -d_ / 2 - .4, d_ / 2 + .4, M['tejado' if k % 2 else 'tejado2'])
    bmesh.ops.transform(vil.bm, matrix=Matrix.Translation(Vector((x, y + h_, z))) @ Matrix.Rotation(-ry, 4, 'Y'), verts=vs)
    for wx in (-w * .25, w * .25): vil.box((x + wx, y + h_ * .55, z + d_ / 2 + .05), (1.2, 1.4, .1), M['bq_ventana'], ry=ry)
for k in range(4):
    x = -110 + k * 70; vil.box((x, 1.0, -70), (4, .4, 22), M['muelle'])
    for j in range(6): vil.cyl((x - 1.8, -3, -80 + j * 4), (x - 1.8, 1.2, -80 + j * 4), .25, M['muelle'], seg=6)
    vil.box((x + 4, .5, -66), (2.4, .9, 6), M['bq_bote'])
vil.finish()
# faro rojo y blanco en una roca a la izquierda y batería antiaérea con sacos en la ladera de la derecha
far = OB('faro', smooth=False)
FX, FZ = -150., -10.
far.ico((FX, 1, FZ), 9, M['roca'], sc=(1.4, .5, 1.1), sub=2)
for k in range(6): far.cyl((FX, 4 + k * 2.2, FZ), (FX, 6.2 + k * 2.2, FZ), 2.4 - k * .12, M['faro' if k % 2 else 'faro2'], seg=16, r1=2.4 - (k + 1) * .12)
far.cyl((FX, 17.2, FZ), (FX, 19.2, FZ), 1.5, M['bq_luz'], seg=16); far.cyl((FX, 19.2, FZ), (FX, 20.4, FZ), 1.8, M['faro'], seg=16, r1=.2)
far.finish()
bat = OB('bateria', bev=.05)
AX, AZ = 175., -30.; AY = max(0, abs(AX) - 140) * .7 - 5 + 8 * math.sin(AZ * .05)
for k in range(14):
    a = k / 14 * 2 * math.pi; bat.box((AX + 4.5 * math.cos(a), AY + .4, AZ + 4.5 * math.sin(a)), (1.4, .7, .8), M['bat_saco'], ry=-a)
    bat.box((AX + 4.5 * math.cos(a), AY + 1.0, AZ + 4.5 * math.sin(a)), (1.3, .6, .75), M['bat_saco'], ry=-a + .2)
bat.cyl((AX, AY, AZ), (AX, AY + 1.6, AZ), .6, M['bat_canon'], seg=10)
for j in (-.3, .3): bat.cyl((AX + j, AY + 1.6, AZ), (AX + j - 2.0, AY + 5.0, AZ + 2.5), .12, M['bat_canon'], seg=6)
bat.finish()

bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'mar87.glb'), export_format='GLB', export_apply=True)
INFO = dict(desayuno=[TX, TY, TZ], red_z=RZ, boyas=BOYAS, bomba_pos=[0, -1.62, -1.6], faro=[FX, FZ], bateria=[AX, AY, AZ],
            helices=[[-3.7, -.36, -4.75], [3.7, -.36, -4.75]], dk=[[x, dk(x)] for x in range(-75, 76, 5)])
json.dump(INFO, open(os.path.join(OUT, 'mar87_info.json'), 'w'))
print('OK', len(bpy.data.objects))
