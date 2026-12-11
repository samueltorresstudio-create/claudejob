# 84 · El helado — la trinchera del 82 (plantilla) convertida a INVIERNO: nieve en sacos y suelo, carámbanos, pinos nevados,
# bidón con fuego, carteles en español y la ROCA NEVADA del francotirador enemigo en (5, G, -46) (sustituye al árbol roto).
# (Comentarios originales del 82:)
# Referencias del usuario (06-12-2026): trinchera en zigzag con madera naranja y postes, sacos redondos, tarimas, farolillos,
# tierra marrón con manchas de hierba, amapolas, globos cautivos, pueblo con campanario, humo; contorno de tinta y luz de atardecer.
# Coordenadas three.js: x a lo largo de la trinchera, y arriba, z hacia la cámara. Suelo y=0, terreno G=2.2.
# BAHÍA PRINCIPAL: x de -16 a 9, centro z=0, parapeto (enemigo) en z=-1, pared de atrás z=+1. Enemigo hacia -z.
# ÁRBOL ROTO del francotirador en (5, G, -46). Línea enemiga z≈-78.
import bpy, bmesh, math, random, os
from mathutils import Matrix, Vector
OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
def mat(name):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; return m
exec(open(os.path.join(OUT, 'obj_base.py')).read())
random.seed(84)
G = 2.2; HW = 1.0   # semiancho de la trinchera
def OB(n, bev=.02, smooth=False): o = Obj(n, smooth); o.bev = bev; return o
M = {k: mat(k) for k in ['grass', 'dirt', 'mudwall', 'plank', 'post', 'sandbag', 'sandbag2', 'duck', 'crate', 'metal', 'tin', 'tree', 'water', 'canvas',
                         'dark', 'wire', 'candle', 'flame', 'rust', 'tuft', 'leaf', 'leaf2', 'poppy', 'hill', 'hill2', 'wall', 'roof', 'balloon', 'flagb', 'flagw', 'flagr', 'snow', 'snowcap', 'rock', 'pine', 'ice', 'sign', 'thermo', 'fire', 'chim', 'kettle', 'rope', 'cloth1', 'cloth2', 'stone', 'brick', 'sheet', 'hay', 'stone2', 'stone3', 'mortar', 'ventana', 'contra', 'pine2', 'pine3', 'bark', 'logend', 'lantern', 'bush', 'log', 'shingle', 'gable']}
def ell(o, c, sc, ry, m, seg=14, rings=8):   # elipsoide girado (sacos)
    res = bmesh.ops.create_uvsphere(o.bm, u_segments=seg, v_segments=rings, radius=1)
    o._fin(res['verts'], m, Matrix.Translation(Vector(c)) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Diagonal((*sc, 1)))
PATH = [(-40, -4), (-27, -4), (-21, 0), (9, 0), (14, 4), (26, 4), (31, 0), (46, 0)]
SEGS = list(zip(PATH[:-1], PATH[1:]))
def dseg(x, z):
    best = 1e9
    for (a, b) in SEGS:
        ax, az = a; bx, bz = b; dx, dz = bx - ax, bz - az; L2 = dx * dx + dz * dz
        t = max(0, min(1, ((x - ax) * dx + (z - az) * dz) / L2)); best = min(best, math.hypot(x - ax - t * dx, z - az - t * dz))
    return best
CR = [(1.2, -70.5, 1.6, .5), (10.5, -71.5, 1.9, .6), (-3.5, -76, 2.2, .6), (-9, -14, 2.6, .8), (12, -20, 3.2, .9), (-3, -27, 2.2, .6), (20, -10, 2.0, .5), (-18, -33, 3.5, 1.0), (9, -36, 2.4, .7), (-26, -13, 2.4, .6), (26, -30, 3, .8), (-12, 9, 2, .5), (6, 11, 1.8, .45)]
def noise(x, z): return math.sin(x * .41 + 1.3) * math.sin(z * .53 - .7) + .6 * math.sin(x * .97 + z * .61) + .4 * math.sin(x * 1.9 - z * 1.3)
def hgt(x, z, carve=True):
    if x < -150: x += 220                                       # (11-12) el bosque del cazador está en OTRO sitio (x-220): mismo suelo que tenía
    y = G + .16 * math.sin(x * .35 + z * .21) * math.sin(z * .4) + .05 * math.sin(x * 1.3 + z * .9)
    for (cx, cz, r, d) in CR:
        q = math.hypot(x - cx, z - cz) / r
        if q < 1.4: y += -d * max(0, 1 - q * q) ** 1.5 + .3 * d * math.exp(-((q - 1.05) / .18) ** 2)
    d = dseg(x, z)
    if d < 2.6: y = G + (y - G) * max(0, (d - 1.25) / 1.35)      # borde llano junto a la trinchera
    if carve and d < HW + .12: y = 0 if d < HW else G * (d - HW) / .12
    return y
def grid(name, x0, x1, z0, z1, n, m, carve):
    bm = bmesh.new(); vs = []
    for j in range(m + 1):
        row = []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n; z = z0 + (z1 - z0) * j / m; row.append(bm.verts.new((x, hgt(x, z, carve), z)))
        vs.append(row)
    for j in range(m):
        for i in range(n):
            f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i])); c = f.calc_center_median()
            dirt = c.y < G - .25 or noise(c.x, c.z) > .35 or any(math.hypot(c.x - a, c.z - b) < r for (a, b, r, _) in CR)
            f.material_index = 1 if dirt else 0
    bmesh.ops.transform(bm, matrix=Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))), verts=bm.verts)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(M['grass']); me.materials.append(M['dirt'])
    for p in me.polygons: p.use_smooth = True
    bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
grid('campo', -46, 52, -10, 10, 520, 110, True)
grid('nomansland', -90, 90, -140, -10, 300, 220, False)
grid('bosque_suelo', -330, -230, -100, 20, 160, 190, False)
grid('behind', -90, 90, 10, 50, 120, 30, False)
w = OB('charcos', 0)
for (cx, cz, r, d) in CR[:6]: w.cyl((cx, G - d * .62, cz), (cx, G - d * .6, cz), r * .45, M['water'], seg=20)
w.finish()
# ---------------- la trinchera a lo largo del camino ----------------
rv = OB('revest', .03); pst = OB('postes', 0); sb = OB('sandbags', 0, smooth=True); db = OB('duck', .015); fs = OB('firestep', .03)
for si, ((ax, az), (bx, bz)) in enumerate(SEGS):
    dx, dz = bx - ax, bz - az; L = math.hypot(dx, dz); ux, uz = dx / L, dz / L; ry = math.atan2(-uz, ux)
    nx, nz = -uz, ux                       # normal izquierda; el lado del enemigo es el de z negativa
    if nz > 0: nx, nz = -nx, -nz           # (nx,nz) apunta al enemigo
    main = (ax, az) == (-21, 0)
    P = lambda t, off: (ax + ux * t + nx * off, az + uz * t + nz * off)
    for side in (1, -1):                   # 1 = parapeto, -1 = parados
        off = side * HW
        t = .8
        while t < L - .2:                  # postes redondos
            x, z = P(t, off - side * .09); pst.cyl((x, -.05, z), (x, G + .14, z), .09, M['post'], seg=12); pst.sph((x, G + .14, z), .09, M['post'], sc=(1, .5, 1), seg=12, rings=6); t += 1.6
        for k in range(7):                 # tablas anchas
            y = .17 + k * .3; t = 0
            while t < L - .05:
                l = min(3.2, L - t); x, z = P(t + l / 2, off - side * .025)
                rv.box((x, y + random.uniform(-.015, .015), z), (l - .03, .27, .06), M['plank'], ry=ry, rz=random.uniform(-.012, .012)); t += l
        rows = 3 if side == 1 else 2       # sacos gordos y redondos
        for row in range(rows):
            t = (.31 if row % 2 else 0)
            while t < L:
                for dd in ((.27, .62) if (side == 1 and row < 2) else (.27,)):
                    x, z = P(t, off + side * dd); ell(sb, (x, G + .11 + row * .2, z), (.33, .125, .2), ry + random.uniform(-.06, .06), M['sandbag' if random.random() < .75 else 'sandbag2'])
                t += .62
    t = .1                                  # tarimas
    while t < L - .1:
        x, z = P(t + .1, 0); db.box((x, .11, z), (.17, .045, .78), M['duck'], ry=ry + math.pi / 2 + random.uniform(-.03, .03)); t += .22
    for o2 in (-.26, .26):
        x, z = P(L / 2, o2); db.box((x, .06, z), (L, .06, .09), M['post'], ry=ry)
    if main:                                # escalón de tiro en la bahía principal
        x, z = P(L / 2, .78); fs.box((x, .23, z), (L, .46, .42), M['dirt'], ry=ry)
        t = 0
        while t < L - .1:
            x, z = P(t + 1, .78); fs.box((x, .47, z), (1.94, .06, .44), M['duck'], ry=ry); t += 2
for o in (rv, pst, sb, db, fs): o.finish()
# ---------------- INVIERNO: nieve encima de los sacos, ventisqueros en el suelo de la trinchera y carámbanos ----------------
random.seed(841)
sn = OB('nieve_sacos', 0, smooth=True); vt = OB('ventisqueros', 0, smooth=True); ic = OB('carambanos', 0)
for si, ((ax, az), (bx, bz)) in enumerate(SEGS):
    dx, dz = bx - ax, bz - az; L = math.hypot(dx, dz); ux, uz = dx / L, dz / L; ry = math.atan2(-uz, ux)
    nx, nz = -uz, ux
    if nz > 0: nx, nz = -nx, -nz
    P = lambda t, off: (ax + ux * t + nx * off, az + uz * t + nz * off)
    for side in (1, -1):
        off = side * HW; rows = 3 if side == 1 else 2; ytop = G + .11 + (rows - 1) * .2
        t = random.uniform(0, .3)
        while t < L:                       # colchón de nieve redondo encima de la fila de arriba
            for dd in ((.27, .62) if side == 1 else (.27,)):
                x, z = P(t, off + side * dd); ell(sn, (x, ytop + .1 + random.uniform(-.01, .02), z), (.36, .075, .24), ry + random.uniform(-.1, .1), M['snowcap'], seg=12, rings=6)
            t += random.uniform(.45, .6)
        t = random.uniform(0, 1)
        while t < L - .3:                  # montoncitos de nieve al pie de la pared (no tapan las tarimas del centro)
            x, z = P(t, off - side * .2); ell(vt, (x, .12, z), (random.uniform(.5, .9), random.uniform(.1, .2), .3), ry, M['snow'], seg=12, rings=6); t += random.uniform(.5, 1.2)
        t = random.uniform(0, .5)
        while t < L - .2:                  # nieve en lo alto de cada poste
            x, z = P(t, off - side * .09); t += 1.6
        if (ax, az) == (-21, 0) and side == 1:
            t = .3
            while t < L - .3:              # nieve pisada encima del escalón de tiro
                x, z = P(t, .78); ell(vt, (x, .5, z), (random.uniform(.4, .7), .05, .19), ry, M['snow'], seg=12, rings=6); t += random.uniform(.6, 1.3)
        if side == -1 or si == 2:
            t = .3
            while t < L - .2:              # carámbanos colgando del borde de las tablas de arriba
                x, z = P(t, off - side * .07); h = random.uniform(.08, .26); ic.cyl((x, 2.06, z), (x, 2.06 - h, z), .028, M['ice'], seg=6, r1=.002); t += random.uniform(.18, .5)
        t = .8
        while t < L - .2:                  # gorrito de nieve en cada poste
            x, z = P(t, off - side * .09); ell(sn, (x, G + .25, z), (.12, .06, .12), 0, M['snowcap'], seg=10, rings=5); t += 1.6
for o in (sn, vt, ic): o.finish()
# matas de hierba y amapolas
tf = OB('matas', 0); pp = OB('amapolas', 0, smooth=True); stl = OB('tallos', 0)
def tuft(x, y, z, s=1.):
    for k in range(5):
        a = k / 5 * 6.28 + random.uniform(0, 1); L = random.uniform(.16, .3) * s
        tf.cyl((x, y - .02, z), (x + .07 * s * math.cos(a), y + L, z + .07 * s * math.sin(a)), .035 * s, M['tuft'], seg=5, r1=.002)
def poppy(x, y, z, s=1.):
    h = random.uniform(.25, .45) * s; stl.cyl((x, y - .02, z), (x, y + h, z), .012 * s, M['tuft'], seg=4)
    pp.sph((x, y + h, z), .07 * s, M['poppy'], sc=(1, .55, 1), seg=10, rings=6); pp.sph((x, y + h + .03 * s, z), .022 * s, M['dark'], seg=6, rings=4)
for i in range(1400):
    x = random.uniform(-45, 50); z = random.uniform(-45, 25); d = dseg(x, z)
    if d < 1.7 or any(math.hypot(x - c[0], z - c[1]) < c[2] for c in CR): continue
    if abs(x - 5) < 2.5 and abs(z + 46) < 2.5: continue
    pass   # sin flores ni matas: es una guerra (petición del usuario 06-12-2026)
for i in range(160):                       # matas en los bordes de la bahía
    x = random.uniform(-20, 8); z = random.choice([-1, 1]) * random.uniform(1.75, 2.3)
tf.finish(); pp.finish(); stl.finish()
# aspillera con chapa en el parapeto de la bahía principal
lp = OB('loophole', .02); lp.box((1.5, G + .4, -1.12), (.46, .3, .08), M['rust']); lp.box((1.5, G + .4, -1.08), (.14, .08, .1), M['dark']); lp.finish()
# alambrada de concertina (v5, 11-12, el usuario: «mucho más realista la alambrada»): espiral de alambre fino que avanza a lo largo,
# con púas cruzadas cada pocos centímetros, piquetes de hierro y dos hilos tensos; nada de aros perfectos.
def concertina(o, x0, x1, z, r, ground, pick=2.6, th=.008):
    L = x1 - x0; turns = max(2, int(L / .22)); n = turns * 8; prev = None
    for i in range(n + 1):
        t = i / n; a = i / 8 * 2 * math.pi; x = x0 + L * t + .07 * math.sin(a)
        rr = r * (1 + .1 * math.sin(i * .37) + .06 * math.sin(i * 1.3)); yc = ground(x, z) + r * .92
        p = (x, yc + rr * math.cos(a), z + rr * math.sin(a))
        if prev: o.cyl(prev, p, th, M['wire'], seg=3)
        if i % 2 == 0:
            for (u, v) in ((1, 1), (1, -1)):
                d = (.026 * u, .026 * v, .02 * random.uniform(-1, 1)); o.cyl((p[0] - d[0], p[1] - d[1], p[2] - d[2]), (p[0] + d[0], p[1] + d[1], p[2] + d[2]), th * .8, M['wire'], seg=3)
        prev = p
    x = x0
    while x <= x1 + .01:                                         # piquetes de hierro retorcido
        g = ground(x, z); o.cyl((x, g - .2, z - r * .7), (x + .03, g + 2 * r + .05, z - r * .7), .018, M['rust'], seg=5)
        o.cyl((x, g + 2 * r + .02, z - r * .7), (x + .06, g + 2 * r + .1, z - r * .7 - .03), .016, M['rust'], seg=4); x += pick
    for hy in (.35, 1.65):                                       # hilos tensos de lado a lado
        pts = [(xx, ground(xx, z) + r * hy, z - r * .7) for xx in [x0 + k * (L / 12) for k in range(13)]]
        for a_, b_ in zip(pts, pts[1:]): o.cyl(a_, b_, th, M['wire'], seg=4)
# alambre de espino enrollado encima del parapeto (como la referencia del atardecer)
wr = OB('alambradas', 0)
concertina(wr, -20, 9, -3.1, .38, lambda x, z: G - .02)
for x in range(-30, 31, 4):                # postes y alambre en tierra de nadie
    xx = x + random.uniform(-.3, .3); zz = -6.5; y0 = hgt(xx, zz)
    wr.cyl((xx, y0 - .2, zz), (xx + random.uniform(-.15, .15), y0 + 1.1, zz), .06, M['post'], seg=8)
    for dy in (.4, .8): wr.cyl((xx, y0 + dy, zz), (xx + 4, hgt(xx + 4, zz) + dy, zz), .012, M['wire'], seg=5)
    concertina(wr, xx + .1, xx + 3.9, zz - .45, .42, lambda x, z: hgt(x, z), pick=1.9)
wr.finish()
# ---------------- refugio, atrezo, farolillos ----------------
dg = OB('dugout', .03)
dg.box((-4, .95, 1.02), (1.1, 1.9, .2), M['dark'])
dg.cyl((-4.62, 0, .93), (-4.62, 1.95, .93), .09, M['post'], seg=12); dg.cyl((-3.38, 0, .93), (-3.38, 1.95, .93), .09, M['post'], seg=12)
dg.box((-4, 1.98, .93), (1.45, .2, .22), M['post']); dg.finish()
cv = OB('cortina', .01); cv.box((-4.2, 1.0, .9), (.55, 1.75, .03), M['canvas'], rz=.03); cv.finish()
pr = OB('props', .03)
for (x, z, r) in [(-1.6, .55, .2), (-1.0, .62, -.3), (2.8, .6, .1), (-8.5, .6, .4)]:
    pr.box((x, .3, z), (.62, .34, .34), M['crate'], ry=r); pr.box((x, .48, z), (.64, .04, .36), M['post'], ry=r)
pr.cyl((-1.6, .5, .55), (-1.6, .52, .55), .16, M['tin'], seg=16)
pr.cyl((-1.55, .52, .55), (-1.55, .7, .55), .035, M['candle'], seg=12)
pr.cyl((3.6, 0, .7), (3.6, .36, .7), .17, M['tin'], seg=16, r1=.2)
pr.cyl((-6.2, 0, .7), (-6.2, .32, .7), .16, M['rust'], seg=16)
pr.cyl((-6.2, .32, .7), (-6.2, .5, .7), .03, M['post'], seg=8)        # pala en el bidón
pr.box((-6.2, .62, .7), (.2, .26, .03), M['metal'])
for x in [5.0, 5.35, 5.7]:
    pr.cyl((x, .1, .85), (x + .1, 1.35, .95), .03, M['post'], seg=8); pr.cyl((x + .1, 1.35, .95), (x + .12, 1.55, .96), .014, M['metal'], seg=8)
pr.cyl((-7, 1.4, -1.0), (-7, 2.9, -1.0), .05, M['metal'], seg=10); pr.box((-7, 2.95, -1.0), (.12, .16, .14), M['metal'])
for x in [-11, 7.2]:
    for k in range(4): pr.torus((x + k * .14, .35, .72), .3, .018, M['wire'], seg=16, axis='X')
pr.finish()
fl = OB('llama', 0, smooth=True); fl.sph((-1.55, .77, .55), .035, M['flame'], sc=(1, 1.8, 1)); fl.finish()
LANT = [(-2.6, .86), (4.2, .86), (-9.6, .86), (-14.5, -.86)]
fa = OB('farol', .01); fg = OB('farol_luz', .01)
for (x, z) in LANT:
    fa.box((x, 1.86, z), (.18, .04, .18), M['metal']); fa.box((x, 1.6, z), (.18, .04, .18), M['metal'])
    for sx in (-1, 1):
        for sz in (-1, 1): fa.cyl((x + sx * .08, 1.6, z + sz * .08), (x + sx * .08, 1.86, z + sz * .08), .012, M['metal'], seg=5)
    fa.cyl((x, 1.88, z), (x, 1.98, z), .015, M['metal'], seg=5); fg.box((x, 1.73, z), (.13, .2, .13), M['flame'])
fa.finish(); fg.finish()
# ---------------- árbol roto del francotirador ----------------
def dead_tree(name, base, h, br, seed, big=False):
    random.seed(seed); t = OB(name, .03); x, z = base; y0 = hgt(x, z) - .3; rb = .75 if big else .32
    t.cyl((x, y0, z), (x + .25, y0 + h * .55, z + .1), rb, M['tree'], seg=14, r1=rb * .72)
    t.cyl((x + .25, y0 + h * .55, z + .1), (x + .05, y0 + h, z + .15), rb * .72, M['tree'], seg=14, r1=rb * .5)
    top = (x + .05, y0 + h, z + .15)
    for k in range(6):
        a = k / 6 * 6.28; t.cyl(top, (top[0] + rb * .45 * math.cos(a), top[1] + random.uniform(.35, .9), top[2] + rb * .45 * math.sin(a)), rb * .2, M['tree'], seg=6, r1=.02)
    for k in range(4):
        a = k / 4 * 6.28 + .4; t.cyl((x, y0 + .4, z), (x + rb * 2 * math.cos(a), y0 + .2, z + rb * 2 * math.sin(a)), rb * .35, M['tree'], seg=8, r1=.05)
    for (fy, ang, L) in br:
        p0 = (x + .1, y0 + fy, z + .05); p1 = (p0[0] + L * math.cos(ang), p0[1] + L * .55, p0[2] + L * .35 * math.sin(ang * 1.7))
        t.cyl(p0, p1, rb * .3, M['tree'], seg=10, r1=rb * .14); t.cyl(p1, (p1[0] + L * .45 * math.cos(ang + .7), p1[1] + L * .4, p1[2]), rb * .14, M['tree'], seg=8, r1=.02)
    t.finish()
# LA ROCA del francotirador — (11-12 v7, el usuario: «rehaz las piedras… algo más currado»): rocas con bultos de verdad (icosfera deformada con
# ruido suave), nieve que cae por encima con borde ondulado (la misma forma inflada; lo de abajo se mete dentro de la roca) y piedras sueltas.
def _rn(d, sd): return (math.sin(3.1 * d.x + sd) * math.sin(2.7 * d.z - sd * .7) + .6 * math.sin(5.3 * d.y + 1.7 * d.x + sd * 1.3) + .35 * math.sin(7.9 * d.z - 4.1 * d.y + sd))
def boulder(o, oc, c, R, sc, sd, ry=0):
    M_ = Matrix.Translation(Vector(c)) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Diagonal((sc[0] * R, sc[1] * R, sc[2] * R, 1))
    res = bmesh.ops.create_icosphere(o.bm, subdivisions=3, radius=1)
    for v in [g for g in res['verts'] if isinstance(g, bmesh.types.BMVert)]:
        d = v.co.normalized(); r = 1 + .14 * _rn(d, sd); v.co = d * r
        if d.y < -.35: v.co.y = -.35 * r                                   # base plana (asienta en el suelo)
    o._fin(res['verts'], M['rock'], M_)
    res = bmesh.ops.create_icosphere(oc.bm, subdivisions=4, radius=1)
    for v in [g for g in res['verts'] if isinstance(g, bmesh.types.BMVert)]:
        d = v.co.normalized(); r = 1 + .14 * _rn(d, sd); edge = .22 + .1 * math.sin(6 * math.atan2(d.z, d.x) + sd) + .05 * math.sin(13 * math.atan2(d.z, d.x))
        k = min(1, max(0, (d.y - edge + .06) / .12)); k = k * k * (3 - 2 * k); v.co = d * r * (.9 + .15 * k)   # capa de nieve: borde ondulado SUAVE (sin dientes)
        if d.y > .55: v.co.y *= 1.04
    oc._fin(res['verts'], M['snowcap'], M_)
rk = OB('roca', .0, smooth=True); rc = OB('roca_nieve', 0, smooth=True); y0 = hgt(5, -74)
boulder(rk, rc, (4.85, y0 + .42, -74.3), 1, (1.55, 1.12, 1.25), 1.3, .3)
boulder(rk, rc, (3.75, y0 + .22, -73.55), 1, (.82, .62, .72), 4.1, -.5)
boulder(rk, rc, (5.9, y0 + .12, -75.25), 1, (.62, .42, .55), 2.2, .9)
boulder(rk, rc, (3.2, y0 + .05, -72.8), 1, (.32, .22, .28), 5.5, .2)
rk.finish(); rc.finish()
# NIDO DEL FRANCOTIRADOR: media luna de sacos terreros nevados delante de él (pies en 6.6, -73.6; mira hacia +z) y a los lados; tapa su cuerpo
# tumbado (ya no se dibuja nieve 2D delante) y el fusil apoya encima. Los objetos 'nido*' se pintan también en la capa delantera de scene84.
_rs = random.getstate(); random.seed(847)
ns = OB('nido_sacos', 0, smooth=True); nn = OB('nido_nieve', 0, smooth=True); EX, EZ0 = 6.6, -73.6
for ang in [8, 30, 52, 74, 96, 118, 140, 162, 184]:                 # UNA fila de sacos redondos (no tapa la cara)
    th = math.radians(ang); x, z = EX + 1.0 * math.cos(th), EZ0 + .62 * math.sin(th) + .05; g = hgt(x, z); ry = -th + math.pi / 2 + random.uniform(-.08, .08)
    ell(ns, (x, g + .07, z), (.27, .15, .19), ry, M['sandbag' if random.random() < .7 else 'sandbag2'], seg=16, rings=10)
    ell(nn, (x + random.uniform(-.02, .02), g + .17, z), (.22, .055, .15), ry + random.uniform(-.15, .15), M['snowcap'], seg=14, rings=8)
ns.finish(); nn.finish(); random.setstate(_rs)   # no cambia lo aleatorio de lo que viene después
for i, (x, z, h) in enumerate([(-14, -30, 3.5), (22, -38, 4), (-30, -55, 5), (32, -60, 5.5), (-36, -20, 3), (18, 14, 3.2)]):
    dead_tree(f'arbol{i}', (x, z), h, [(h * .6, random.uniform(0, 6), 1.2), (h * .75, random.uniform(0, 6), .9)], 20 + i)
# ---------------- fondo de cuento: colinas, árboles de copa redonda, pueblo con campanario ----------------
hl = OB('colinas', 0, smooth=True)
for i in range(14):
    x = -130 + i * 20 + random.uniform(-5, 5); hl.sph((x, G - 5, -125 - random.uniform(0, 30)), 1, M['hill' if i % 2 else 'hill2'], sc=(random.uniform(18, 28), random.uniform(9, 15), 14), seg=24, rings=12)
for i in range(9):
    x = -110 + i * 28 + random.uniform(-6, 6); hl.sph((x, G - 3, 70 + random.uniform(0, 20)), 1, M['hill2'], sc=(24, random.uniform(8, 12), 14), seg=24, rings=12)
hl.finish()
lv = OB('copas', 0, smooth=True); tk = OB('troncos', .02)
def pine_tree(x, z, s):
    y = hgt(x, z, False); tk.cyl((x, y - .3, z), (x, y + 1.0 * s, z), .2 * s, M['tree'], seg=8, r1=.15 * s)
    for k, (yy, r) in enumerate([(.6, 1.5), (1.6, 1.2), (2.5, .9), (3.3, .6)]):
        lv.cyl((x, y + yy * s, z), (x, y + (yy + 1.3) * s, z), r * s, M['pine'], seg=10, r1=.05 * s)
        lv.cyl((x, y + (yy + .45) * s, z), (x, y + (yy + 1.32) * s, z), r * .66 * s, M['snowcap'], seg=10, r1=.04 * s)
def puffy_tree(x, z, s):
    y = hgt(x, z, False); tk.cyl((x, y - .3, z), (x, y + 2.2 * s, z), .22 * s, M['tree'], seg=8, r1=.16 * s)
    for (dx, dy, dz, r) in [(0, 3.0, 0, 1.3), (-.9, 2.5, .2, .95), (.9, 2.6, -.2, 1.0), (.2, 3.7, .3, .9), (-.3, 2.4, .8, .8)]:
        lv.sph((x + dx * s, y + dy * s, z + dz * s), r * s, M['leaf' if dy > 2.55 else 'leaf2'], seg=14, rings=9)
for (x, z, s) in [(-46, -98, 1.6), (-34, -94, 1.3), (38, -102, 1.5), (52, -92, 1.2), (-52, -40, 1.4), (-40, -120, 2.2), (-22, -123, 1.8), (30, -120, 2.4), (48, -116, 1.9), (-58, -112, 2.0), (66, -123, 2.2), (-10, 30, 1.6), (22, 34, 1.9), (-30, 26, 1.5), (40, 28, 1.7)]:
    pine_tree(x, z, s)
lv.finish(); tk.finish()
vil = OB('pueblo', .05)
def house(x, z, w, d, h, ry=0):
    y = hgt(x, z, False) - .2; vil.box((x, y + h / 2, z), (w, h, d), M['wall'], ry=ry)
    vs = vil.prism([(-w / 2 - .25, 0), (w / 2 + .25, 0), (0, h * .6)], -d / 2 - .25, d / 2 + .25, M['roof'])
    bmesh.ops.transform(vil.bm, matrix=Matrix.Translation(Vector((x, y + h, z))) @ Matrix.Rotation(ry, 4, 'Y'), verts=vs)
    vs = vil.prism([(-w / 2 - .32, -.02), (w / 2 + .32, -.02), (0, h * .6 + .12)], -d / 2 - .3, d / 2 + .3, M['snowcap'])   # nieve en el tejado
    bmesh.ops.transform(vil.bm, matrix=Matrix.Translation(Vector((x, y + h + .1, z))) @ Matrix.Rotation(ry, 4, 'Y'), verts=vs)
    def L(lx, ly, lz, sz, m): vil.box((x + lx * math.cos(ry) + lz * math.sin(ry), y + ly, z - lx * math.sin(ry) + lz * math.cos(ry)), sz, M[m], ry=ry)
    L(0, .2, 0, (w + .08, .4, d + .08), 'stone2')                                   # zócalo de piedra
    for sg in (-1, 1):
        for lx in ((-w * .27, w * .27) if sg < 0 else (-w * .3, w * .3)):
            L(lx, h * .58, sg * (d / 2 + .02), (.5, .55, .05), 'ventana')               # ventana con luz cálida
            L(lx, h * .58, sg * (d / 2 + .05), (.06, .6, .04), 'post'); L(lx, h * .58, sg * (d / 2 + .05), (.56, .06, .04), 'post')
            L(lx, h * .58 - .32, sg * (d / 2 + .07), (.66, .07, .12), 'post')             # alféizar
            L(lx, h * .58 + .36, sg * (d / 2 + .08), (.62, .05, .1), 'snowcap')           # nieve en el alféizar de arriba
            for dx in (-.38, .38): L(lx + dx, h * .58, sg * (d / 2 + .04), (.2, .6, .04), 'contra')   # contraventanas
        if sg > 0: L(0, .65, sg * (d / 2 + .03), (.62, 1.2, .06), 'plank'); L(0, 1.3, sg * (d / 2 + .06), (.74, .08, .1), 'post')   # puerta
    cx_, cz_ = x + w * .25 * math.cos(ry), z - w * .25 * math.sin(ry); ch_y = y + h + h * .45     # chimenea (el humo lo pone three)
    vil.box((cx_, ch_y, cz_), (.45, h * .5, .45), M['chim']); vil.box((cx_, ch_y + h * .25 + .05, cz_), (.55, .1, .55), M['chim'])
    CHIM.append((round(cx_, 2), round(ch_y + h * .25 + .1, 2), round(cz_, 2)))
CHIM = []
for (x, z, w, d, h, ry) in [(-14, 22, 4.2, 3.4, 2.8, .1), (-6, 25, 3.6, 3, 2.4, -.2), (3, 23, 4, 3.2, 2.6, .25), (11, 27, 3.8, 3, 2.5, -.1), (-20, 28, 3.4, 3, 2.3, .3), (-36, 34, 4, 3, 2.6, .2), (-30, 38, 3.4, 3, 2.2, -.1), (-42, 40, 3.6, 3.2, 2.4, .4), (30, -100, 5, 4, 3.5, .1), (37, -104, 4, 4, 3, -.2), (24, -106, 4.5, 4, 3.2, .3)]:
    house(x, z, w, d, h, ry)
cx, cz = -24, 42; y = hgt(cx, cz, False) - .2           # campanario detrás (el pueblo propio)
vil.box((cx, y + 4, cz), (2.4, 8, 2.4), M['wall']); vil.cyl((cx, y + 8, cz), (cx, y + 11.5, cz), 1.9, M['roof'], seg=4, r1=.02)
cx, cz = 33, -108; y = hgt(cx, cz, False) - .2          # campanario al fondo (el pueblo enemigo)
vil.box((cx, y + 5, cz), (3, 10, 3), M['wall']); vil.cyl((cx, y + 10, cz), (cx, y + 14, cz), 2.3, M['roof'], seg=4, r1=.02)
vil.finish()
# ---------------- globos cautivos ----------------
bl = OB('globos', 0, smooth=True); bt = OB('cables', 0)
for (x, y, z, s) in [(-30, 32, -95, 1.4), (26, 26, -110, 1.1), (-60, 22, 60, 1.0), (55, 30, 50, 1.2)]:
    ell(bl, (x, y, z), (4.2 * s, 1.5 * s, 1.5 * s), .3, M['balloon'], seg=20, rings=10)
    for a in (0, 2.1, 4.2): ell(bl, (x - 3.6 * s * math.cos(.3), y + .4 * s * math.cos(a), z + 3.6 * s * math.sin(.3) + .4 * s * math.sin(a)), (.9 * s, .7 * s, .7 * s), .3, M['balloon'], seg=10, rings=6)
    bt.cyl((x, y - 1.6 * s, z), (x + 2, hgt(x + 2, z, False), z), .04, M['wire'], seg=4)
bl.finish(); bt.finish()
# banderita en la trinchera propia (como la referencia)
fg2 = OB('bandera', .005)
fg2.cyl((-15.2, G - .1, 1.7), (-15.2, G + 1.6, 1.7), .025, M['post'], seg=6)
for k, m in enumerate(['flagb', 'flagw', 'flagr']): fg2.box((-15.2 + .12 + k * .2, G + 1.4, 1.7), (.2, .34, .02), M[m])
fg2.finish()
# ---------------- línea enemiga al fondo ----------------
en = OB('enemigo', 0, smooth=True)
for i in range(150): ell(en, (-45 + i * .6, G + .12 + (i % 3) * .18, -108 + random.uniform(-.2, .2)), (.34, .13, .21), 0, M['sandbag2'], seg=10, rings=6)
en.finish()

# ---------------- detalles alrededor del árbol del francotirador y al fondo (v4, 06-12-2026) ----------------
SX, SZ = 6.55, -74.0
print('SUELO_SNIPER', round(hgt(SX, SZ), 3), 'BASE_ARBOL', round(hgt(5, -74), 3))
random.seed(821)
tf = OB('matas2', 0); pp = OB('amapolas2', 0, smooth=True); stl = OB('tallos2', 0)
for i in range(900):                         # matas y amapolas alrededor del árbol (sin tocar el tronco ni el sitio del tirador)
    x = random.uniform(-6, 18); z = random.uniform(-54, -36)
    if math.hypot(x - 5, z + 46) < 1.3 or math.hypot(x - SX, z - SZ) < .7 or any(math.hypot(x - c[0], z - c[1]) < c[2] * .8 for c in CR): continue
    pass
tf.finish(); pp.finish(); stl.finish()
# (82: nido de sacos) — en el 84 no: el francotirador está tumbado bajo la nieve, blanco sobre blanco
dt = OB('restos', .02)
for (x, z, L, a, r) in [(2.6, -72.6, 2.0, -.8, .1), (9.3, -76.6, 1.6, 1.9, .09), (3.4, -77.5, 2.3, 2.6, .12)]:   # ramas caídas
    y = hgt(x, z) + r * .6; dt.cyl((x - L / 2 * math.cos(a), y, z - L / 2 * math.sin(a)), (x + L / 2 * math.cos(a), y + .05, z + L / 2 * math.sin(a)), r, M['tree'], seg=8, r1=r * .5)
for (x, z, h, r) in [(12.5, -68.5, .7, .28), (-1.5, -73.0, .5, .32), (14.5, -78.0, 1.1, .3), (0.5, -80.5, .8, .26), (-6, -68, .9, .3), (18, -72, .6, .34), (9.5, -47, .8, .3), (-4, -55, .6, .3), (14, -58, .9, .28)]:   # tocones astillados
    y = hgt(x, z) - .2; dt.cyl((x, y, z), (x, y + h, z), r, M['tree'], seg=10, r1=r * .8)
    for k in range(4): a = k * 1.6; dt.cyl((x + r * .6 * math.cos(a), y + h - .05, z + r * .6 * math.sin(a)), (x + r * .5 * math.cos(a), y + h + random.uniform(.15, .35), z + r * .5 * math.sin(a)), r * .25, M['tree'], seg=5, r1=.01)
for (x, z, ry) in [(9.0, -74.6, .4), (4.0, -70.0, -.3)]:   # cajas de munición
    dt.box((x, hgt(x, z) + .15, z), (.55, .3, .32), M['crate'], ry=ry)
# rueda de carro rota y casco tirado
x, z = 11.8, -75.2; y = hgt(x, z); dt.torus((x, y + .15, z), .55, .06, M['post'], seg=20, axis='X')
for k in range(5): a = k * 1.25; dt.cyl((x, y + .15, z), (x + .5 * math.cos(a), y + .15 + .05, z + .5 * math.sin(a)), .03, M['post'], seg=5)
x, z = 3.2, -73.4; dt.sph((x, hgt(x, z) + .05, z), .2, M['metal'], sc=(1, .55, 1.15), seg=12, rings=6)
dt.finish()
wr2 = OB('alambradas2', 0)               # alambrada en zigzag delante del árbol, a lo ancho
for x in range(-14, 26, 3):
    if -3 <= x <= 10: continue                # (84) sin alambrada delante de la roca: la flecha y el aliento se ven limpios
    zz = -69.0 + (1.2 if (x // 3) % 2 else 0); y0 = hgt(x, zz)
    wr2.cyl((x, y0 - .2, zz), (x + random.uniform(-.2, .2), y0 + .95, zz), .055, M['post'], seg=8)
    for dy in (.35, .75): wr2.cyl((x, y0 + dy, zz), (x + 3, hgt(x + 3, -69.0 + (0 if (x // 3) % 2 else 1.2)) + dy, -69.0 + (0 if (x // 3) % 2 else 1.2)), .012, M['wire'], seg=5)
wr2.finish()
rb = OB('granja', .04)                       # granja en ruinas a media distancia (muros rotos de ladrillo y tejado hundido)
for (x, z, w, h, ry) in [(-12, -88, 5, 2.6, .2), (-9.6, -90.3, 4, 1.8, 1.77), (-14.4, -90, 3, 1.2, 1.77), (-12.5, -92.2, 4.6, 2.1, .2)]:
    y = hgt(x, z, False); 
    for k in range(5):
        hh = h * random.uniform(.55, 1); rb.box((x + (k - 2) * w / 5 * math.cos(ry), y + hh / 2, z - (k - 2) * w / 5 * math.sin(ry)), (w / 5 - .04, hh, .35), M['wall'], ry=ry)
y = hgt(-12, -90, False); rb.box((-12, y + 1.3, -90), (4.2, .12, 3.4), M['roof'], ry=.2, rz=.35)
for k in range(30): x = -12 + random.uniform(-4, 4); z = -90 + random.uniform(-3.5, 3.5); rb.box((x, hgt(x, z, False) + .08, z), (.35, .16, .22), M['wall'], ry=random.uniform(0, 3))
x, z = 20, -94; y = hgt(x, z, False)        # molino roto
rb.cyl((x, y - .2, z), (x, y + 6, z), 1.5, M['wall'], seg=12, r1=1.1); rb.cyl((x, y + 6, z), (x, y + 7.4, z), 1.25, M['roof'], seg=12, r1=.05)
for k in range(3): a = k * 2.1 + .5; rb.box((x + 2.2 * math.cos(a), y + 5.5 + 2.2 * math.sin(a), z + 1.4), (.35, 4.2, .08), M['post'], rz=a - math.pi / 2)
rb.finish()
tp = OB('trinchera_extra', .02)              # más vida en la trinchera: abrigos colgados, cubos, letrero, latas, mochilas
for (x, z) in [(-5.2, .86), (-5.6, .86), (1.0, .86)]:
    tp.box((x, 1.45, z), (.32, .7, .08), M['canvas']); tp.cyl((x, 1.82, z + .02), (x, 1.86, z + .1), .02, M['metal'], seg=5)
for (x, z) in [(-3.0, .62), (6.2, .62), (-12.5, .6)]:
    tp.cyl((x, 0, z), (x, .3, z), .14, M['metal'], seg=14, r1=.17)
tp.box((-0.5, 1.7, .93), (1.1, .42, .04), M['sign'])                       # cartel «¡NO ASOMES LA CABEZA!»
tp.box((2.4, 1.45, .93), (.16, .62, .04), M['thermo'])                      # termómetro de −20
tp.cyl((1.75, 0, .62), (1.75, .62, .62), .24, M['rust'], seg=16)            # bidón con fuego para calentarse las manos
tp.cyl((1.75, .5, .62), (1.75, .56, .62), .22, M['fire'], seg=16)        # brasas (las llamas son sprites en three)
for (x, z, r) in [(-1.6, .55, .2), (-1.0, .62, -.3), (2.8, .6, .1), (-8.5, .6, .4)]: ell(tp, (x, .52, z), (.3, .05, .17), r, M['snowcap'], seg=10, rings=5)   # nieve encima de las cajas
for (x, z) in [(2.0, .7), (-7.4, .68), (-9.0, .66)]:
    ell(tp, (x, .28, z), (.25, .2, .17), .3, M['canvas'])
for k in range(8): x = random.uniform(-14, 8); tp.cyl((x, .12, random.uniform(-.3, .3)), (x, .2, random.uniform(-.3, .3)), .05, M['tin'], seg=8)
tp.finish()
# ---------------- (84 v2) MÁS DETALLE: bosque de abetos, postes de telégrafo, ropa tendida helada, estufa con cazo ----------------
random.seed(842)
lv = OB('abetos', 0, smooth=True); tk = OB('abetos_troncos', .02)
for i in range(260):
    x = random.uniform(-60, 60); z = random.choice([random.uniform(9, 46), random.uniform(-103, -80)])
    if 9 < z < 30 and -26 < x < 17: continue        # el pueblo se tiene que VER desde la trinchera (plano de las chimeneas)
    if any(abs(x - hx) < 4 and abs(z - hz) < 4 for (hx, hz) in [(-14, 22), (-6, 25), (3, 23), (11, 27), (-20, 28), (-24, 42)]): continue
    pine_tree(x, z, random.uniform(.9, 1.7))
for (x, z) in [(13, -75), (16, -72), (-3, -78), (9, -81), (-6, -73), (19, -79)]: pine_tree(x, z, random.uniform(1.0, 1.4))   # abetos junto a la roca
lv.finish(); tk.finish()
tg = OB('telegrafo', .01); tw = OB('telegrafo_cables', 0)
PT = []
for k in range(0):
    x = k * 9.0 + 1.5; z = 14.5; y0 = hgt(x, z, False); PT.append((x, y0 + 6.2, z))
    tg.cyl((x, y0 - .3, z), (x, y0 + 6.4, z), .13, M['post'], seg=10, r1=.1); tg.box((x, y0 + 6.0, z), (1.5, .12, .14), M['post'])
    for dx in (-.6, -.2, .2, .6): tg.cyl((x + dx, y0 + 6.06, z), (x + dx, y0 + 6.22, z), .04, M['tin'], seg=6)
for a, b in zip(PT[:-1], PT[1:]):
    for dx in (-.6, -.2, .2, .6):
        n = 8
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n; sag = lambda t: -.55 * 4 * t * (1 - t)
            tw.cyl((a[0] + (b[0] - a[0]) * t0 + dx, a[1] + (b[1] - a[1]) * t0 + sag(t0), a[2]), (a[0] + (b[0] - a[0]) * t1 + dx, a[1] + (b[1] - a[1]) * t1 + sag(t1), a[2]), .018, M['wire'], seg=4)
tw.finish(); tg.finish()
rp = OB('ropa_tendida', .01)            # cuerda entre dos postes de la pared de atrás con ropa CONGELADA (tiesa) y nieve encima
x0, x1, yr, zr = -8.0, -5.0, 1.85, .78
rp.cyl((x0, yr, zr), (x1, yr - .05, zr), .012, M['rope'], seg=5)
for (x, kind) in [(-7.6, 'cal'), (-7.0, 'cam'), (-6.2, 'cal2'), (-5.6, 'cam2')]:
    if kind.startswith('cal'):
        rp.box((x, yr - .22, zr), (.12, .4, .04), M['cloth1' if kind == 'cal' else 'cloth2'], rz=.05); rp.box((x + .07, yr - .42, zr), (.2, .1, .04), M['cloth1' if kind == 'cal' else 'cloth2'])
    else:
        rp.box((x, yr - .25, zr), (.46, .42, .04), M['cloth2' if kind == 'cam' else 'cloth1']); rp.box((x - .3, yr - .1, zr), (.18, .12, .04), M['cloth2' if kind == 'cam' else 'cloth1'], rz=-.5); rp.box((x + .3, yr - .1, zr), (.18, .12, .04), M['cloth2' if kind == 'cam' else 'cloth1'], rz=.5)
    rp.box((x, yr + .02, zr), (.14, .04, .05), M['metal'])   # pinza
    ell(rp, (x, yr - .02, zr), (.2, .03, .04), 0, M['snowcap'], seg=8, rings=4)
rp.finish()

# ---------------- (84 v3, 11-12) ESCONDITE DEL HELADO: RUINAS DE UNA GRANJA EN LA TIERRA DE NADIE ----------------
# El usuario: un francotirador no está en la trinchera, está escondido en el campo. Muro bajo delante (cara al enemigo, -z) con una
# tronera por donde asoma el fusil; paredes laterales rotas, vigas del tejado caídas, tejas, ladrillos, balas de paja, rueda de carro.
random.seed(843)
gj = OB('granja', .015); gs = OB('granja_nieve', 0, smooth=True)
GX0, GX1, GZ = -0.2, 7.2, -17.5; GY = hgt(3.5, -15, False)
def stoneb(o, c, size, m, ry=0.):                              # piedra tallada a mano: bloque con las esquinas desplazadas al azar
    r = bmesh.ops.create_cube(o.bm, size=1.); vs = r['verts']
    for v in vs: v.co = Vector((v.co.x * (1 + random.uniform(-.07, .07)), v.co.y * (1 + random.uniform(-.14, .14)), v.co.z * (1 + random.uniform(-.25, .25))))
    M = Matrix.Translation(Vector(c)) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(random.uniform(-.022, .022), 4, 'Z') @ Matrix.Rotation(random.uniform(-.05, .05), 4, 'X') @ Matrix.Diagonal((*size, 1))
    o._fin(vs, m, M)
SM = ['stone', 'stone2', 'stone3', 'stone2', 'stone']
def col(x, z, h, w=.36, d=.5, y0=0., ax='x', face=True):
    sz = (w, h - y0, d) if ax == 'x' else (d, h - y0, w)
    gj.box((x, GY - .2 + (h + y0) / 2 + .1, z), (sz[0] - .03, sz[1] + .2, sz[2] - .04), M['mortar'], ry=random.uniform(-.02, .02))
    faces = ([(0, -.25, -1), (0, .25, 1)] if ax == 'x' else [(-.25, 0, -1), (.25, 0, 1)]) if face else []   # mampostería: hiladas de piedras planas, juntas finas
    for (fx, fz, sg) in faces:
        yy = GY + y0 - .02
        while yy < GY + h - .06:
            ch = min(random.choice([.1, .12, .14, .17, .2]), GY + h - yy); xx = -w / 2
            while xx < w / 2 - .04:
                L = min(random.uniform(.2, .36), w / 2 - xx)
                if w / 2 - xx - L < .09: L = w / 2 - xx
                cx = xx + L / 2; dd = random.uniform(.12, .17); cy = yy + ch / 2
                if ax == 'x': c = (x + cx, cy, z + fz - sg * dd / 2 + sg * random.uniform(.0, .035)); size = (L - .022, ch - .022, dd)
                else: c = (x + fx - sg * dd / 2 + sg * random.uniform(.0, .035), cy, z + cx); size = (dd, ch - .022, L - .022)
                stoneb(gj, c, size, M[random.choice(SM)])
                xx += L
            yy += ch
    # remate: losas planas encima y nieve
    for j in (-1, 1):
        L = w / 2; c = (x + j * w / 4, GY + h + .03, z) if ax == 'x' else (x, GY + h + .03, z + j * w / 4)
        stoneb(gj, c, (L - .01, .07, d + .06) if ax == 'x' else (d + .06, .07, L - .01), M[random.choice(SM)])
    c = (x, GY + h + .08, z); gs.ico(c, 1, M['snowcap'], sc=((w * .62, .1, d * .62) if ax == 'x' else (d * .62, .1, w * .62)), sub=2)
FH = []
x = GX0                                                        # muro de delante, con la TRONERA en x≈3.0
while x <= GX1:
    h = 1.05 + random.uniform(-.12, .14) - (.45 if x > 6.3 else 0)
    col(x, GZ, h, face=False); FH.append((x, h))              # (sin tronera: asoman por encima del muro)
    x += .36
def hmin(a, b): return min((h for (x_, h) in FH if x_ + .18 > a and x_ - .18 < b), default=0.)
for (fz, sg) in ((-.25, -1), (.25, 1)):                         # piedras del muro de delante en hiladas SEGUIDAS (juntas trabadas)
    yy = GY - .02
    while yy < GY + max(h for _, h in FH) - .06:
        ch = random.choice([.1, .12, .14, .17, .2]); xx = GX0 - .18 + random.uniform(0, .15) * (sg < 0)
        while xx < GX1 + .14:
            L = min(random.uniform(.2, .44), GX1 + .18 - xx); top = GY + hmin(xx, xx + L)
            che = min(ch, top - yy)
            if che > .05:
                dd = random.uniform(.12, .17)
                stoneb(gj, (xx + L / 2, yy + che / 2, GZ + fz - sg * dd / 2 + sg * random.uniform(0, .035)), (L - .022, che - .022, dd), M[random.choice(SM)])
            xx += L
        yy += ch
z = GZ                                                         # pared izquierda, alta en la esquina y rota hacia atrás, con ventana
while z <= -11.6:
    f = (z - GZ) / 5.9; h = 2.7 - 1.9 * f + random.uniform(-.25, .25)
    if -15.6 < z < -14.6: col(GX0, z, .9, ax='z'); col(GX0, z, h, y0=1.75, ax='z')
    else: col(GX0, z, max(.3, h), ax='z')
    z += .36
z = GZ                                                         # esquina derecha: muñón alto que se acaba enseguida
while z <= -14.2:
    h = 3.1 - (z - GZ) * .9 + random.uniform(-.3, .2); col(GX1, z, max(.25, h), ax='z'); z += .36
x = GX0                                                        # pared de atrás casi caída (muñones)
while x <= GX1:
    if random.random() < .7: col(x, -11.5, random.uniform(.15, .65))
    x += .36
gj.box((GX0, GY + 1.3, -15.1), (.6, .08, 1.0), M['post']); gj.box((GX0, GY + 1.72, -15.1), (.6, .08, 1.0), M['post'])   # marco de la ventana rota
gj.box((GX0 + .05, GY + 1.5, -15.1), (.08, .45, .06), M['post'], rx=.3)
for (a, b, r) in [((.1, 2.65, -16.8), (3.2, .15, -13.6), .13), ((7.0, 2.9, -17.2), (4.6, .1, -14.2), .12), ((.0, 2.0, -13.0), (2.2, .1, -11.9), .11), ((5.5, .9, -12.0), (6.8, .1, -15.5), .1)]:
    p0 = (a[0], GY + a[1], a[2]); p1 = (b[0], GY + b[1], b[2]); gj.cyl(p0, p1, r, M['post'], seg=8)    # vigas del tejado caídas
    gs.cyl((p0[0], p0[1] + r * .8, p0[2]), (p1[0], p1[1] + r * .8, p1[2]), r * .75, M['snowcap'], seg=8)
for i in range(40):                                            # tejas y ladrillos por el suelo, montones de escombro
    x, z = random.uniform(.3, 6.8), random.uniform(-16.4, -11.8)
    if 2.2 < x < 4.8 and z < -15.6: continue                      # sitio de los dos tiradores, libre
    gj.box((x, GY + .05, z), (.32, .04, .2) if i % 2 else (.22, .1, .12), M['roof' if i % 2 else 'brick'], ry=random.uniform(0, 3), rx=random.uniform(-.4, .4))
for (x, z, r) in [(1.1, -12.6, .7), (6.0, -12.4, .55), (.8, -16.6, .45)]:
    gj.ico((x, GY - .1, z), 1, M['stone'], sc=(r, r * .55, r * .8), sub=1); gs.ico((x, GY + r * .3, z), 1, M['snowcap'], sc=(r * .8, r * .25, r * .7), sub=2)
for (x, z) in [(5.6, -13.3), (6.3, -13.6)]:                    # balas de paja con nieve
    gj.cyl((x - .45, GY + .3, z), (x + .45, GY + .3, z), .32, M['hay'], seg=14); gs.cyl((x - .47, GY + .58, z), (x + .47, GY + .58, z), .14, M['snowcap'], seg=10)
gj.torus((1.6, GY + .55, -12.3), .55, .06, M['post'], seg=22, axis='X')       # rueda de carro apoyada
for k in range(8): a = k / 8 * 6.283; gj.cyl((1.6, GY + .55, -12.3), (1.6, GY + .55 + .5 * math.sin(a), -12.3 + .5 * math.cos(a)), .025, M['post'], seg=5)
gj.cyl((4.9, GY, -12.8), (4.9, GY + .32, -12.8), .16, M['tin'], seg=14, r1=.19)     # cubo
gj.box((2.0, GY + .06, -13.2), (1.0, .05, 1.9), M['plank'], ry=.4)            # puerta tirada en el suelo
gj.box((5.2, GY + .15, -16.5), (.55, .3, .32), M['crate'], ry=.2)             # caja de munición junto a los tiradores
for (x, z, h) in [(8.5, -12, .9), (9.6, -12.3, 1.0), (10.7, -12.2, .7), (-1.5, -11.2, .8)]:   # restos de valla
    gj.cyl((x, GY - .3, z), (x + .05, GY + h, z), .06, M['post'], seg=6)
gj.box((9.6, GY + .55, -12.2), (2.3, .07, .05), M['post'], rz=.15)
for i in range(46):                                            # carámbanos colgando del borde del muro de delante
    x = random.uniform(GX0, 6.2)
    if 2.75 < x < 3.3: continue
    hh = random.uniform(.06, .22); gj.cyl((x, GY + .98, GZ - .31), (x, GY + .98 - hh, GZ - .31), .022, M['ice'], seg=6, r1=.002)
for i in range(16):                                            # nieve amontonada contra el pie del muro
    x = GX0 + i * .5 + random.uniform(-.1, .1); gs.ico((x, GY - .05, GZ - .45), 1, M['snowcap'], sc=(random.uniform(.45, .7), random.uniform(.2, .34), .4), sub=2)
gj.cyl((6.0, GY - .2, -18.6), (6.15, GY + .9, -18.5), .035, M['post'], seg=6); gj.box((6.15, GY + .98, -18.5), (.2, .26, .04), M['metal'])   # pala clavada en la nieve
gj.finish(); gs.finish()

# ---- (v4) MÁS CAPAS alrededor de la granja (referencia @segmentzero: 6–10 cosas que mirar en cada plano) ----
random.seed(844)
gx = OB('granja_extra', .015); gxs = OB('granja_extra_nieve', 0, smooth=True)
cx_, cz_ = 6.7, -12.2                                           # chimenea de ladrillo que sigue en pie
for k in range(22): gx.box((cx_, GY + .1 + k * .2, cz_), (.7 - (k > 17) * .1, .2, .7 - (k > 17) * .1), M['brick' if k % 3 else 'chim'], ry=(k % 2) * .02)
gxs.ico((cx_, GY + 4.55, cz_), 1, M['snowcap'], sc=(.42, .12, .42), sub=2)
for (x0, x1) in []:                                              # (esqueleto del tejado quitado: tapaba el cielo en los planos de frente)
    for z in (-13.2, -14.8):
        gx.cyl((x0, GY + 2.3, z), ((x0 + x1) / 2, GY + 3.6, z), .09, M['post'], seg=8); gx.cyl((x1 - 1.4, GY + 2.6, z), ((x0 + x1) / 2, GY + 3.6, z), .09, M['post'], seg=8)
        gxs.cyl((x0, GY + 2.4, z), ((x0 + x1) / 2, GY + 3.7, z), .06, M['snowcap'], seg=6)
    gx.cyl(((x0 + x1) / 2, GY + 3.6, -13.0), ((x0 + x1) / 2, GY + 3.6, -15.0), .08, M['post'], seg=8)
    gx.cyl((x0, GY + 2.3, -13.2), (x0, GY + .0, -13.2), .1, M['post'], seg=8)
for (x, z, h) in [(9.4, -15.0, .0)]:                             # pozo de piedra con tejadillo y cubo
    for k in range(14): a = k / 14 * 6.283; gx.box((x + math.cos(a) * .6, GY + .35, z + math.sin(a) * .6), (.3, .7, .22), M['stone2' if k % 2 else 'stone3'], ry=-a)
    gxs.torus((x, GY + .74, z), .6, .1, M['snowcap'], seg=18, axis='Y')
    for dx in (-.65, .65): gx.cyl((x + dx, GY, z), (x + dx, GY + 1.9, z), .06, M['post'], seg=8)
    gx.cyl((x - .7, GY + 1.75, z), (x + .7, GY + 1.75, z), .05, M['post'], seg=8)
    vs = gx.prism([(-.9, 0), (.9, 0), (0, .5)], -.5, .5, M['roof']); bmesh.ops.transform(gx.bm, matrix=Matrix.Translation(Vector((x, GY + 1.9, z))), verts=vs)
    vs = gxs.prism([(-.95, .02), (.95, .02), (0, .58)], -.52, .52, M['snowcap']); bmesh.ops.transform(gxs.bm, matrix=Matrix.Translation(Vector((x, GY + 1.95, z))), verts=vs)
    gx.cyl((x + .1, GY + 1.75, z), (x + .1, GY + 1.25, z), .008, M['rope'], seg=4); gx.cyl((x + .1, GY + 1.05, z), (x + .1, GY + 1.25, z), .12, M['tin'], seg=12, r1=.14)
x, z = -2.4, -15.5                                               # carro de granja volcado, una rueda rota
gx.box((x, GY + .55, z), (1.9, .12, 1.1), M['plank'], rz=.35, ry=.3); gx.box((x - .2, GY + .9, z - .5), (1.9, .4, .06), M['plank'], rz=.35, ry=.3)
gx.torus((x + .7, GY + .5, z + .7), .5, .06, M['post'], seg=20, axis='Z'); gxs.ico((x, GY + .85, z), 1, M['snowcap'], sc=(.8, .1, .5), sub=2)
gx.cyl((x - 1.0, GY + .2, z + .2), (x - 2.2, GY + .45, z + .5), .05, M['post'], seg=6)
def dtree(x, z, h, seed):                                         # árbol seco retorcido
    random.seed(seed); y0 = GY - .2; gx.cyl((x, y0, z), (x + .2, y0 + h * .6, z), .2, M['tree'], seg=10, r1=.14); gx.cyl((x + .2, y0 + h * .6, z), (x - .1, y0 + h, z), .14, M['tree'], seg=8, r1=.05)
    for k in range(7):
        fy = random.uniform(.35, .95) * h; a = random.uniform(0, 6.28); L = random.uniform(.6, 1.4); p0 = (x + .1, y0 + fy, z); p1 = (p0[0] + L * math.cos(a), p0[1] + L * .5, p0[2] + L * math.sin(a))
        gx.cyl(p0, p1, .06, M['tree'], seg=6, r1=.015); gxs.cyl((p0[0], p0[1] + .05, p0[2]), (p1[0], p1[1] + .04, p1[2]), .035, M['snowcap'], seg=5, r1=.01)
dtree(-3.6, -19.5, 4.2, 1); dtree(11.5, -18.5, 3.4, 2); dtree(-6.5, -12.5, 3.8, 3)
for i in range(9):                                               # valla de madera rota que sale de la granja
    x = 7.6 + i * 1.1; z = -18.2 + i * .25; h = random.uniform(.6, 1.0)
    if i % 4 == 3: continue
    gx.cyl((x, GY - .2, z), (x + random.uniform(-.1, .1), GY + h, z), .055, M['post'], seg=6); gxs.ico((x, GY + h + .04, z), 1, M['snowcap'], sc=(.08, .05, .08), sub=1)
    if i % 4 != 2: gx.box((x + .55, GY + .55, z + .12), (1.15, .07, .04), M['post'], ry=-.22, rz=random.uniform(-.1, .1))
for (x, z) in [(7.9, -16.6), (8.3, -16.1), (-1.0, -17.9)]:        # barriles
    gx.cyl((x, GY - .02, z), (x, GY + .85, z), .3, M['rust'], seg=16, r1=.3); gxs.ico((x, GY + .87, z), 1, M['snowcap'], sc=(.28, .06, .28), sub=2)
for i in range(240):                                             # hierba seca que asoma de la nieve (primer término y alrededores)
    x = random.uniform(-6, 14); z = random.uniform(-24, -10)
    if GX0 - .3 < x < GX1 + .3 and -17.6 < z < -11.4: continue
    for k in range(5): a = random.uniform(0, 6.28); L = random.uniform(.15, .38); gx.cyl((x, GY - .03, z), (x + L * .3 * math.cos(a), GY + L, z + L * .3 * math.sin(a)), .012, M['tuft'], seg=3, r1=.002)
for (x, z) in [(1.5, -20.5), (4.8, -21.2), (8.0, -20.0)]:           # estacas con alambre de espino delante (primer término)
    gx.cyl((x, GY - .3, z), (x + .05, GY + .9, z), .045, M['post'], seg=6)
wg = OB('alambrada_granja', 0); concertina(wg, .8, 9.4, -20.8, .4, lambda x, z: GY - .06, pick=2.15); wg.finish()
for (cx, cz, R) in [(-1.2, -25.5, 1.3), (9.5, -28.0, 1.6), (2.2, -33.5, 1.1), (12.5, -36.0, 1.4)]:   # cráteres de obús: tierra removida asomando entre la nieve
    g = hgt(cx, cz, False)
    for k in range(18):
        a = k / 18 * 6.283 + random.uniform(-.1, .1); rr = R * random.uniform(.85, 1.1)
        gx.ico((cx + math.cos(a) * rr, g + .02, cz + math.sin(a) * rr), 1, M['dirt'], sc=(random.uniform(.25, .45), random.uniform(.08, .16), random.uniform(.2, .35)), sub=1)
        if random.random() < .6: gxs.ico((cx + math.cos(a) * rr * 1.05, g + .1, cz + math.sin(a) * rr * 1.05), 1, M['snowcap'], sc=(.28, .06, .22), sub=2)
    gx.ico((cx, g - .12, cz), 1, M['dirt'], sc=(R * .8, .1, R * .8), sub=2)
    for k in range(5): gx.box((cx + random.uniform(-R, R) * .7, g + .03, cz + random.uniform(-R, R) * .7), (random.uniform(.1, .3), .03, random.uniform(.05, .12)), M['metal'], ry=random.uniform(0, 3), rx=random.uniform(-.5, .5))   # metralla
gx.finish(); gxs.finish()
sv = OB('estufa', .015)                 # estufa de hierro con tubo y cazo humeando (el vapor lo pone three)
sx, sz = -2.6, .66                     # junto a los soldados que se calientan (b1)
sv.cyl((sx, 0, sz), (sx, .5, sz), .2, M['metal'], seg=16); sv.cyl((sx, .5, sz), (sx, .54, sz), .23, M['dark'], seg=16)
sv.cyl((sx + .08, .54, sz + .05), (sx + .08, 1.95, sz + .12), .05, M['metal'], seg=10)
sv.box((sx, .18, sz - .2), (.14, .1, .02), M['fire'])
sv.cyl((sx - .06, .54, sz - .04), (sx - .06, .7, sz - .04), .11, M['kettle'], seg=14, r1=.09); sv.cyl((sx - .06, .7, sz - .04), (sx - .06, .73, sz - .04), .05, M['kettle'], seg=10)
sv.cyl((sx + .03, .6, sz - .04), (sx + .17, .72, sz - .04), .022, M['kettle'], seg=6)
sv.finish()
# ---------------- (84, 11-12) BOSQUE DEL CAZADOR: comparación de la chimenea (idea del usuario) ----------------
# Un bosque espeso de abetos tapa una CABAÑA de troncos; desde fuera solo se ve el humo de su chimenea por encima de las copas.
# El francotirador enemigo, en el borde del bosque (≈ -60.5, -19.5), señala el humo; la cámara vuela por encima de los árboles hasta la cabaña.
random.seed(845)
CBX, CBZ = -66.0, -36.0; CBY = hgt(CBX, CBZ, False) - .1
lv = OB('bosque_abetos', 0, smooth=False); lvs = OB('bosque_nieve', 0, smooth=True); tk = OB('bosque_troncos', .02); cb = OB('cabana', .03); cbs = OB('cabana_nieve', 0, smooth=True)
# (11-12 v2, el usuario: «mejora el aspecto: casa, árboles…») ABETO v2: 6 pisos de ramas en ESTRELLA (puntas que caen), nieve en cada piso,
# tres verdes distintos, leve inclinación; montículo de nieve al pie. Pasillo libre del cazador a la cabaña para el vuelo de cámara.
def star_cone(o, x, y0, z, h, r, m, seg=14, jag=.66, droop=.0, rot=0., lean=(0, 0)):
    res = bmesh.ops.create_cone(o.bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r, radius2=0, depth=h)
    vs = [v for v in res['verts']]
    for v in vs:
        if v.co.z < -h / 2 + 1e-4 and v.co.xy.length > 1e-4:
            a = math.atan2(v.co.y, v.co.x); i = round((a % (2 * math.pi)) / (2 * math.pi) * seg)
            if i % 2: v.co.x *= jag; v.co.y *= jag; v.co.z += droop * .5
            else: v.co.z -= droop
    M_ = Matrix.Translation(Vector((x, y0 + h / 2, z))) @ Matrix.Rotation(lean[0], 4, 'X') @ Matrix.Rotation(lean[1], 4, 'Z') @ Matrix.Rotation(-math.pi / 2, 4, 'X') @ Matrix.Rotation(rot, 4, 'Z')
    o._fin(vs, m, M_)
def pine2(x, z, s, snow=True):
    y = hgt(x, z, False); pm = M[random.choice(['pine', 'pine2', 'pine3'])]; ln = (random.uniform(-.04, .04), random.uniform(-.04, .04))
    tk.cyl((x, y - .3, z), (x, y + 1.6 * s, z), .2 * s, M['bark'], seg=8, r1=.12 * s)
    tiers = [(.55, 1.15, 1.75), (1.25, 1.05, 1.5), (1.9, .95, 1.25), (2.5, .85, 1.0), (3.05, .75, .75), (3.55, .8, .5)]
    for k, (yy, hh, r) in enumerate(tiers):
        rr = r * s * random.uniform(.92, 1.08); rot = random.uniform(0, 6.3)
        star_cone(lv, x, y + yy * s, z, hh * s * 1.25, rr, pm, seg=14, jag=.62, droop=.22 * s, rot=rot, lean=ln)
        if snow: star_cone(lvs, x, y + (yy + .3) * s, z, hh * s * .95, rr * .78, M['snowcap'], seg=14, jag=.6, droop=.12 * s, rot=rot, lean=ln)
    lvs.ico((x, y + .02, z), 1, M['snowcap'], sc=(1.1 * s, .22 * s, 1.1 * s), sub=2)
def seg_d(px, pz, ax, az, bx, bz):
    dx, dz = bx - ax, bz - az; t = max(0, min(1, ((px - ax) * dx + (pz - az) * dz) / (dx * dx + dz * dz))); return math.hypot(px - ax - t * dx, pz - az - t * dz)
PATHC = [(-59.0, -21.5), (-56.8, -26.5), (-58.0, -31.0), (-61.8, -32.2)]      # pasillo CURVO del vuelo de cámara (cazador → cabaña): sin línea de vista directa, los abetos tapan la cabaña
def in_path(x, z, w): return min(seg_d(x, z, *PATHC[i], *PATHC[i + 1]) for i in range(len(PATHC) - 1)) < w
n = 0; tries = 0
while n < 230 and tries < 30000:
    tries += 1; x = random.uniform(-84, -48); z = random.uniform(-54, -22.5)
    d = math.hypot(x - CBX, z - CBZ)
    if d < 7.2 or math.hypot(x + 59.5, z + 18.2) < 4.2 or in_path(x, z, 3.0): continue
    pine2(x, z, random.uniform(1.2, 2.0)); n += 1
for k in range(22):                                            # fila espesa del borde del bosque (lo que ve el cazador), con hueco en el pasillo
    x = -74 + k * 1.05 + random.uniform(-.3, .3); z = -23.5 + random.uniform(-1.2, 1.2)
    if in_path(x, z, 3.0) or math.hypot(x + 59.5, z + 18.2) < 4.2: continue
    pine2(x, z, random.uniform(1.3, 1.9))
for k in range(26):                                            # abetitos jóvenes y matorrales nevados en el borde y el pasillo (pasan junto a la cámara)
    x = random.uniform(-72, -54); z = random.uniform(-33, -20)
    if math.hypot(x - CBX, z - CBZ) < 6 or math.hypot(x + 59.5, z + 18.2) < 2.5: continue
    if in_path(x, z, 1.3): continue
    if k % 2: pine2(x, z, random.uniform(.35, .6))
    else:
        yb = hgt(x, z, False)
        for j in range(4): lv.ico((x + random.uniform(-.4, .4), yb + .25, z + random.uniform(-.4, .4)), random.uniform(.3, .45), M['bush'], sub=1)
        lvs.ico((x, yb + .5, z), .5, M['snowcap'], sc=(1, .35, 1), sub=2)
for (x, z, r) in [(-58.2, -19.4, .9), (-61.6, -18.6, .6), (-63.8, -29.5, .7), (-61.2, -25.2, .55), (-68.5, -31.0, .8), (-57.5, -24.0, .7)]:   # rocas con nieve
    yb = hgt(x, z, False); tk.ico((x, yb + r * .3, z), r, M['rock'], sc=(1.2, .75, 1), sub=2); lvs.ico((x, yb + r * .78, z), r * .9, M['snowcap'], sc=(1.15, .3, .95), sub=2)
for (x0, z0, x1, z1) in [(-60.8, -23.6, -58.4, -22.4), (-66.2, -27.8, -63.6, -29.4)]:     # troncos caídos con nieve
    yb = hgt(x0, z0, False) + .25; tk.cyl((x0, yb, z0), (x1, yb + .05, z1), .26, M['bark'], seg=10); lvs.cyl((x0, yb + .2, z0), (x1, yb + .25, z1), .2, M['snowcap'], seg=10)
    tk.cyl((x0 - .02, yb, z0), (x0 + .02, yb, z0), .24, M['logend'], seg=10)
for k in range(30):                                            # montículos de nieve (ventisqueros) por todo el suelo del bosque
    x = random.uniform(-80, -50); z = random.uniform(-50, -20)
    if math.hypot(x - CBX, z - CBZ) < 4.5: continue
    lvs.ico((x, hgt(x, z, False) - .05, z), 1, M['snowcap'], sc=(random.uniform(1.2, 2.6), random.uniform(.18, .35), random.uniform(1, 2)), sub=2)
lv.finish(); lvs.finish(); tk.finish()
# CABAÑA v2 (11-12, el usuario: «no me gusta mucho la casa»): base de piedra, troncos marrones naturales con testas, tejado EMPINADO
# de tejas de madera oscura con nieve gruesa que deja ver el borde, frontones de tablas con ventanita redonda encendida, contraventanas,
# chimenea de PIEDRAS irregulares que sobresale del tejado, porche con farol, leñero adosado, carámbanos, valla.
W_, D_, H_ = 4.4, 3.6, 2.2
Y0 = CBY + .38; WT = Y0 + H_; RH = 2.5; OV = .65                    # arranque de troncos, alto de pared, alto del tejado, vuelo del alero
cb.box((CBX, CBY + .1, CBZ), (W_ + .5, .56, D_ + .5), M['mortar'])
for (x0, x1, z0, z1) in [(-1, 1, 1, 1), (-1, 1, -1, -1), (-1, -1, -1, 1), (1, 1, -1, 1)]:              # zócalo de piedras
    L_ = abs((x1 - x0) * (W_ + .5) / 2) + abs((z1 - z0) * (D_ + .5) / 2); n_ = int(L_ / .42)
    for r_ in range(2):
        for i in range(n_):
            f = (i + .5 + (r_ % 2) * .5) / n_
            if f > 1: continue
            x = CBX + (x0 + (x1 - x0) * f) * (W_ + .5) / 2; z = CBZ + (z0 + (z1 - z0) * f) * (D_ + .5) / 2
            stoneb(cb, (x, CBY - .05 + r_ * .2 + .1, z), (.4 if z0 == z1 else .22, .19, .22 if z0 == z1 else .4), M[random.choice(SM)])
NL = int(H_ / .3)
for k in range(NL):
    y = Y0 + .15 + k * .3
    for sgn in (-1, 1):
        cb.cyl((CBX - W_ / 2 - .25, y, CBZ + sgn * D_ / 2), (CBX + W_ / 2 + .25, y, CBZ + sgn * D_ / 2), .16, M['log'], seg=10)
        cb.cyl((CBX + sgn * W_ / 2, y + .15, CBZ - D_ / 2 - .25), (CBX + sgn * W_ / 2, y + .15, CBZ + D_ / 2 + .25), .16, M['log'], seg=10)
        for e in (-1, 1):
            cb.cyl((CBX + e * (W_ / 2 + .25), y, CBZ + sgn * D_ / 2), (CBX + e * (W_ / 2 + .27), y, CBZ + sgn * D_ / 2), .15, M['logend'], seg=10)
            cb.cyl((CBX + sgn * W_ / 2, y + .15, CBZ + e * (D_ / 2 + .25)), (CBX + sgn * W_ / 2, y + .15, CBZ + e * (D_ / 2 + .27)), .15, M['logend'], seg=10)
cb.box((CBX, Y0 + H_ / 2, CBZ), (W_ - .1, H_, D_ - .1), M['plank'])
for sgn in (-1, 1):                                                     # frontones de tablas verticales
    xg = CBX + sgn * (W_ / 2 + .02)
    vs = cb.prism([(-D_ / 2, 0), (D_ / 2, 0), (0, RH - .1)], -.06, .06, M['gable'])
    bmesh.ops.transform(cb.bm, matrix=Matrix.Translation(Vector((xg, WT, CBZ))) @ Matrix.Rotation(math.pi / 2, 4, 'Y'), verts=vs)
    for j in range(-7, 8):
        zz = CBZ + j * .24; hh = (RH - .1) * (1 - abs(j * .24) / (D_ / 2))
        if hh > .1: cb.box((xg + sgn * .07, WT + hh / 2, zz), (.03, hh, .035), M['log'])
cb.cyl((CBX + W_ / 2 + .06, WT + .95, CBZ), (CBX + W_ / 2 + .1, WT + .95, CBZ), .3, M['ventana'], seg=16)                 # ojo de buey encendido
cb.cyl((CBX + W_ / 2 + .1, WT + .95, CBZ), (CBX + W_ / 2 + .14, WT + .95, CBZ), .36, M['log'], seg=16, caps=False)
# tejado de tejas: dos faldones con filas de tejas escalonadas; nieve gruesa encima dejando ver 15 cm de borde oscuro
half = D_ / 2 + OV; slope = math.atan2(RH, D_ / 2); Ls = math.hypot(half, RH * half / (D_ / 2))
for sgn in (-1, 1):
    for r_ in range(9):
        f = (r_ + .5) / 9; zc = CBZ + sgn * (half - f * half); yc = WT - RH * OV / (D_ / 2) + RH * half / (D_ / 2) * f + .04
        cb.box((CBX, yc + (r_ % 2) * .025, zc), (W_ + 2 * OV, .07 + (r_ % 2) * .04, Ls / 9 + .1), M['shingle'], rx=sgn * slope)
    f = .61; zc = CBZ + sgn * (half - f * half); yc = WT - RH * OV / (D_ / 2) + RH * half / (D_ / 2) * f
    cbs.box((CBX, yc + .19 * math.cos(slope), zc + sgn * .19 * math.sin(slope)), (W_ + 2 * OV - .16, .26, Ls * .79), M['snowcap'], rx=sgn * slope)   # deja ver una franja de tejas oscuras abajo
    xx = CBX - W_ / 2 - OV + .15; ye = WT - RH * OV / (D_ / 2) + .05
    while xx < CBX + W_ / 2 + OV - .15:
        L_ = random.uniform(.15, .7); cbs.cyl((xx, ye, CBZ + sgn * (half - .02)), (xx, ye - L_, CBZ + sgn * (half - .02)), .05, M['ice'], seg=6, r1=.004); xx += random.uniform(.12, .26)
for sgn in (-1, 1):                                                     # tablas de remate del alero (borde oscuro) en los frontones
    for s2 in (-1, 1):
        cb.box((CBX + sgn * (W_ / 2 + OV), WT + RH / 2 - RH * OV / (D_ / 2) / 2 + .05, CBZ + s2 * half / 2), (.08, .16, Ls + .1), M['log'], rx=s2 * slope)
# chimenea de piedras irregulares (atraviesa el faldón de delante y sobresale)
chx, chz = CBX + 1.25, CBZ + .55
CT_ = WT + RH - .55 * RH / (D_ / 2) + .95
cb.box((chx, (CBY + CT_) / 2, chz), (.78, CT_ - CBY, .78), M['mortar'])
y = CBY; r_ = 0
while y < CT_ - .1:
    hh = random.choice([.17, .2, .23])
    for (dx, dz, ax) in [(0, .41, 'x'), (0, -.41, 'x'), (.41, 0, 'z'), (-.41, 0, 'z')]:
        n_ = 2; off = (r_ % 2) * .2
        for i in range(n_):
            t_ = -.2 + i * .4 + off - .1
            if abs(t_) > .3: t_ = math.copysign(.3, t_)
            pos = (chx + dx + (t_ if ax == 'x' else 0), y + hh / 2, chz + dz + (t_ if ax == 'z' else 0))
            stoneb(cb, pos, (.4, hh - .02, .08) if ax == 'x' else (.08, hh - .02, .4), M[random.choice(['stone3', 'rock', 'stone3', 'rock', 'stone2'])])
    y += hh; r_ += 1
cb.box((chx, CT_ + .03, chz), (.98, .1, .98), M['stone3']); cb.box((chx, CT_ + .08, chz), (.5, .04, .5), M['dark'])
for (ox, oz, sx_, sz_) in [(-.4, 0, .18, .98), (.4, 0, .18, .98), (0, -.4, .98, .18), (0, .4, .98, .18)]: cbs.box((chx + ox, CT_ + .13, chz + oz), (sx_, .08, sz_), M['snowcap'])
CHIMB = [(round(chx, 2), round(CT_ + .1, 2), round(chz, 2))]
# fachada de delante (+z): puerta de tablas con marco, dos ventanas con contraventanas verdes y jardinera con nieve
zF = CBZ + D_ / 2
cb.box((CBX, Y0 + .85, zF + .18), (.9, 1.7, .06), M['crate']); cb.box((CBX, Y0 + 1.75, zF + .2), (1.1, .12, .1), M['log'])
for ex in (-.5, .5): cb.box((CBX + ex, Y0 + .85, zF + .2), (.1, 1.8, .1), M['log'])
for lx in (-1.35, 1.35):
    cb.box((CBX + lx, Y0 + 1.15, zF + .17), (.7, .7, .05), M['ventana'])
    cb.box((CBX + lx, Y0 + 1.15, zF + .21), (.06, .74, .04), M['log']); cb.box((CBX + lx, Y0 + 1.15, zF + .21), (.74, .06, .04), M['log'])
    for e in (-1, 1): cb.box((CBX + lx + e * .52, Y0 + 1.15, zF + .2), (.32, .76, .05), M['contra'], ry=e * .5)
    cb.box((CBX + lx, Y0 + .72, zF + .3), (.8, .14, .2), M['log']); cbs.box((CBX + lx, Y0 + .82, zF + .3), (.82, .07, .22), M['snowcap'])
    cb.box((CBX + lx, Y0 + 1.15, CBZ - D_ / 2 - .17), (.7, .7, .05), M['ventana'])
# porche con tejadillo y farol
for ex in (-.85, .85): cb.cyl((CBX + ex, CBY, zF + 1.25), (CBX + ex, Y0 + 2.0, zF + 1.25), .08, M['log'], seg=8)
cb.box((CBX, Y0 + 2.12, zF + .66), (2.1, .08, 1.45), M['shingle'], rx=-.3); cbs.box((CBX, Y0 + 2.22, zF + .66), (2.05, .12, 1.38), M['snowcap'], rx=-.3)
cb.box((CBX + .72, Y0 + 1.4, zF + .38), (.17, .26, .17), M['lantern']); cb.box((CBX + .72, Y0 + 1.55, zF + .38), (.21, .04, .21), M['metal']); cb.box((CBX + .72, Y0 + 1.56, zF + .27), (.04, .04, .2), M['metal'])
# leñero adosado en el lado -x
xs = CBX - W_ / 2 - .25
for zz in (-1.2, 1.2): cb.cyl((xs - 1.1, CBY, CBZ + zz), (xs - 1.1, Y0 + 1.3, CBZ + zz), .07, M['log'], seg=8)
cb.box((xs - .55, Y0 + 1.42, CBZ), (1.3, .07, 2.8), M['shingle'], rz=-.35); cbs.box((xs - .55, Y0 + 1.5, CBZ), (1.28, .1, 2.75), M['snowcap'], rz=-.35)
for k in range(24):
    r_, c_ = divmod(k, 8); cb.cyl((xs - .25 - r_ * .26, CBY + .14 + (k % 3) * .25, CBZ - 1.05 + c_ * .3), (xs - .9 + r_ * .0, CBY + .14 + (k % 3) * .25, CBZ - 1.05 + c_ * .3), .11, M['logend'], seg=7)
for sgn in (1, -1):                                                     # nieve amontonada contra las paredes
    for j in range(4):
        cx_, cz_ = CBX - W_ / 2 + .5 + j * (W_ - 1) / 3, CBZ + sgn * (D_ / 2 + .4)
        if sgn > 0 and abs(cx_ - CBX) < 1.0: continue
        cbs.ico((cx_, CBY + .05, cz_), 1, M['snowcap'], sc=(.8, .42, .6), sub=2)
cb.box((CBX - 2.9, CBY + .35, CBZ + 2.9), (.5, .7, .5), M['logend'], ry=.3); cb.cyl((CBX - 2.9, CBY + .72, CBZ + 2.9), (CBX - 2.75, CBY + 1.15, CBZ + 2.7), .025, M['post'], seg=5)   # tocón con hacha
xx = CBX - 4.4                                                          # valla de palos delante, con hueco en el camino
while xx <= CBX + 4.4:
    if abs(xx - CBX) > 1.0:
        yb = hgt(xx, CBZ + 4.5, False); cb.cyl((xx, yb - .2, CBZ + 4.5), (xx, yb + .95, CBZ + 4.5), .06, M['log'], seg=6); cbs.ico((xx, yb + .97, CBZ + 4.5), .09, M['snowcap'], sc=(1, .6, 1), sub=1)
    xx += .9
for sd in (-1, 1):
    for hy in (.4, .78):
        x0, x1 = CBX + sd * 1.0, CBX + sd * 4.4; yb = hgt(x0, CBZ + 4.5, False); cb.cyl((x0, yb + hy, CBZ + 4.52), (x1, yb + hy, CBZ + 4.52), .035, M['log'], seg=5)
CABL = [[round(CBX + lx, 2), round(Y0 + 1.15, 2), round(zF + .9, 2)] for lx in (-1.35, 1.35)] + [[round(CBX + .72, 2), round(Y0 + 1.4, 2), round(zF + .7, 2)], [round(CBX + W_ / 2 + .8, 2), round(WT + .95, 2), round(CBZ, 2)]]
cb.finish(); cbs.finish()
DXC = -220.0
for o_ in bpy.data.objects:
    if o_.name.split('.')[0] in ('bosque_abetos', 'bosque_nieve', 'bosque_troncos', 'cabana', 'cabana_nieve'): o_.location.x += DXC
CHIMB = [(round(x + DXC, 2), y, z) for (x, y, z) in CHIMB]; CABL = [[round(p[0] + DXC, 2), p[1], p[2]] for p in CABL]
hl2 = OB('colinas_bosque', 0, smooth=True); random.seed(846)
for i in range(16):
    a = i / 16 * 2 * math.pi; R_ = random.uniform(75, 95); x = CBX + DXC + R_ * math.cos(a); z = CBZ + R_ * math.sin(a)
    hl2.sph((x, G - 6, z), 1, M['hill' if i % 2 else 'hill2'], sc=(random.uniform(22, 32), random.uniform(14, 24), 20), seg=24, rings=12)
hl2.finish()
lv = OB('bosque_lejos', 0, smooth=False); lvs = OB('bosque_lejos_nieve', 0, smooth=True); tk = OB('bosque_lejos_troncos', .02); random.seed(847)
n = 0
while n < 140:
    x = random.uniform(-330, -230); z = random.uniform(-100, 20)
    if -312 < x < -260 and -58 < z < -14: continue                # ahí ya está el bosque espeso
    if math.hypot(x - (-59.5 + DXC), z + 18.2) < 14: continue
    pine2(x - DXC, z, random.uniform(1.2, 2.2)); n += 1
lv.finish(); lvs.finish(); tk.finish()
for o_ in bpy.data.objects:
    if o_.name.split('.')[0] in ('bosque_lejos', 'bosque_lejos_nieve', 'bosque_lejos_troncos'): o_.location.x += DXC
import json; json.dump({'granjaY': round(GY, 3), 'chimeneas': CHIM, 'chimeneaBosque': CHIMB, 'cabanaLuz': CABL, 'cazo': [round(sx + .18, 2), .74, round(sz - .04, 2)]}, open(os.path.join(OUT, 'puntos84.json'), 'w'))
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'trinchera84.glb'), export_format='GLB', export_apply=True)
print('OK')
