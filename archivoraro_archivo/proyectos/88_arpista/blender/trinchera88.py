# 86 · El dormilón — trinchera 1.ª GM en OTOÑO (escenario NUEVO, no reciclado: tierra de tiza blanca, revestimiento de mimbre trenzado,
# chapas onduladas, abedules amarillos, hojas caídas, refugio con estufa) + COLINA enemiga con la PLANCHA DE ACERO agujereada en la cresta
# (con el cielo detrás) + RECIBIDOR de una casa con la PUERTA y su MIRILLA (lejos, en x = -220, para la comparación de «Verás:»).
# Coordenadas three.js: x a lo largo de la trinchera, y arriba, z hacia la cámara. Suelo de la trinchera y=0, terreno G=2.2. Enemigo hacia -z.
# BAHÍA PRINCIPAL: x de -18 a 12, centro z=0, parapeto en z=-1. POSTE con el fusil atado en (POSTE_X, -0.78). La cuerda baja al dedo del dormilón.
# PLANCHA en la cresta (PX, PZ) mirando a la trinchera; el agujero (AG) queda contra el cielo visto desde el poste.
import bpy, bmesh, math, random, os, json
from mathutils import Matrix, Vector
OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
def mat(name):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; return m
exec(open(os.path.join(OUT, 'obj_base.py')).read())
random.seed(88)
G = 2.2; HW = 1.0
def OB(n, bev=.02, smooth=False): o = Obj(n, smooth); o.bev = bev; return o
M = {k: mat(k) for k in ['grass', 'dirt', 'chalk', 'wicker', 'stake', 'plank', 'post', 'sandbag', 'sandbag2', 'duck', 'crate', 'metal', 'tin', 'iron', 'tree',
                         'birch', 'water', 'canvas', 'blanket', 'dark', 'wire', 'flame', 'rust', 'tuft', 'leafy', 'leafo', 'leafr', 'leafg', 'hill', 'hill2', 'wall', 'roof',
                         'steel', 'steel2', 'rifle', 'riflew', 'rope', 'cord', 'stove', 'phone', 'eye', 'wallp', 'floor', 'door', 'doorf', 'brass', 'peep', 'rug', 'frame',
                         'comb', 'paint', 'lamp', 'shade', 'curtain', 'glass', 'pillow', 'mug', 'coat', 'jar', 'sign1', 'sign2', 'sign3', 'sign4', 'sock', 'sock2', 'sackm', 'flagE', 'plate', 'camo1', 'camo2', 'camo3', 'lead', 'net', 'stone', 'balloon', 'flagr', 'flagw', 'barb', 'leafd', 'leafb', 'ceil', 'wains', 'clockf', 'vase', 'shoe', 'dmat', 'photo', 'mirror', 'cat', 'book1', 'book2', 'book3']}
def ell(o, c, sc, ry, m, seg=14, rings=8):
    res = bmesh.ops.create_uvsphere(o.bm, u_segments=seg, v_segments=rings, radius=1)
    o._fin(res['verts'], m, Matrix.Translation(Vector(c)) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Diagonal((*sc, 1)))
PATH = [(-44, -3), (-26, -3), (-20, 0), (13, 0), (18, -4), (31, -4), (37, 0), (52, 0)]
SEGS = list(zip(PATH[:-1], PATH[1:]))
def dseg(x, z):
    best = 1e9
    for (a, b) in SEGS:
        ax, az = a; bx, bz = b; dx, dz = bx - ax, bz - az; L2 = dx * dx + dz * dz
        t = max(0, min(1, ((x - ax) * dx + (z - az) * dz) / L2)); best = min(best, math.hypot(x - ax - t * dx, z - az - t * dz))
    return best
# cráteres (cerca de la trinchera pocos: es un frente tranquilo de francotiradores)
CR = [(-8, -16, 2.4, .7), (14, -22, 3.0, .8), (-2, -31, 2.0, .5), (24, -12, 2.0, .5), (-20, -36, 3.2, .9), (9, -40, 2.2, .6), (-28, -14, 2.2, .6), (30, -33, 2.8, .7)]
CR += [(-14, -12, 1.6, .5), (19, -17, 1.8, .5), (-24, -24, 2.6, .7), (12, -30, 1.7, .5), (-11, -40, 2.3, .6), (26, -44, 2.4, .6), (-34, -30, 2.0, .5),
       (36, -20, 2.2, .6), (-6, -24, 1.4, .4), (16, -48, 1.8, .5), (-18, -50, 2.2, .6), (40, -40, 2.6, .7), (-40, -44, 2.4, .6), (9, -15, 1.3, .4),
       (-3, -50, 1.5, .4), (22, -28, 1.5, .45), (0.5, -20, 1.4, .35), (5.6, -33, 1.6, .4), (-0.5, -42, 1.3, .35), (-30, -58, 2.0, .5), (32, -55, 1.8, .5)]   # v3: tierra de nadie llena de cráteres (ninguno en la línea poste→plancha)
PX, PZ = 3.0, -62.0       # plancha del francotirador enemigo
def ridge(x, z):          # la colina enemiga: loma alargada con la cresta en z≈-62 (más alta en el centro)
    return 7.6 * math.exp(-((z - PZ) / 13.0) ** 2) * (0.75 + 0.25 * math.cos((x - PX) / 38.0)) + .5 * math.sin(x * .13) * math.exp(-((z - PZ) / 10.0) ** 2)
def noise(x, z): return math.sin(x * .41 + 1.3) * math.sin(z * .53 - .7) + .6 * math.sin(x * .97 + z * .61) + .4 * math.sin(x * 1.9 - z * 1.3)
BX0, BX1, BZ = -3.4, 5.4, 2.4   # v2: BAHÍA ancha detrás del poste (como las trincheras de verdad): caben lado a lado
def inbay(x, z, m=0): return BX0 - m < x < BX1 + m and 0 < z < BZ + m
def hgt(x, z, carve=True):
    y = G + .14 * math.sin(x * .35 + z * .21) * math.sin(z * .4) + .05 * math.sin(x * 1.3 + z * .9) + ridge(x, z)
    for (cx, cz, r, d) in CR:
        q = math.hypot(x - cx, z - cz) / r
        if q < 1.4: y += -d * max(0, 1 - q * q) ** 1.5 + .3 * d * math.exp(-((q - 1.05) / .18) ** 2)
    d = dseg(x, z)
    if d < 2.6: y = G + (y - G) * max(0, (d - 1.25) / 1.35)
    if carve and d < HW + .12: y = 0 if d < HW else G * (d - HW) / .12
    if carve and inbay(x, z, .12):
        o = max(BX0 - x, x - BX1, z - BZ, 0); y = min(y, 0 if o == 0 else G * o / .12)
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
            f = bm.faces.new((vs[j + 1][i], vs[j + 1][i + 1], vs[j][i + 1], vs[j][i])); c = f.calc_center_median()   # normal hacia arriba (sin recalc)
            wall = c.y < G - .2 and (dseg(c.x, c.z) < HW + .3 or inbay(c.x, c.z, .3))
            dirt = noise(c.x, c.z) > .5 or any(math.hypot(c.x - a, c.z - b) < r for (a, b, r, _) in CR)
            f.material_index = 2 if wall else (1 if dirt else 0)
    bmesh.ops.transform(bm, matrix=Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))), verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for k in ('grass', 'dirt', 'chalk'): me.materials.append(M[k])
    for p in me.polygons: p.use_smooth = True
    bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
grid('campo', -50, 56, -10, 10, 530, 110, True)
grid('nomansland', -110, 110, -130, -10, 330, 220, False)
grid('behind', -110, 110, 10, 60, 120, 30, False)
w = OB('charcos', 0)
for (cx, cz, r, d) in CR[:5]: w.cyl((cx, hgt(cx, cz) + .05, cz), (cx, hgt(cx, cz) + .07, cz), r * .4, M['water'], seg=20)
w.finish()
# ---------------- la trinchera: mimbre trenzado entre estacas, chapas onduladas a trozos, sacos solo arriba ----------------
wk = OB('mimbre', 0, smooth=True); stk = OB('estacas', 0); sb = OB('sandbags', 0, smooth=True); db = OB('duck', .015); fs = OB('firestep', .03); ch = OB('chapas', .01)
for si, ((ax, az), (bx, bz)) in enumerate(SEGS):
    dx, dz = bx - ax, bz - az; L = math.hypot(dx, dz); ux, uz = dx / L, dz / L; ry = math.atan2(-uz, ux)
    nx, nz = -uz, ux
    if nz > 0: nx, nz = -nx, -nz
    main = (ax, az) == (-20, 0)
    P = lambda t, off: (ax + ux * t + nx * off, az + uz * t + nz * off)
    for side in (1, -1):
        off = side * HW
        cut = main and side == -1          # la pared de atrás se abre en la bahía
        inb = lambda x: cut and BX0 - .05 < x < BX1 + .05
        t = .5
        while t < L - .2:               # estacas finas y torcidas
            x, z = P(t, off - side * .07)
            if not inb(x): stk.cyl((x, -.05, z), (x + random.uniform(-.04, .04), G + .22 + random.uniform(-.05, .08), z), .045, M['stake'], seg=7, r1=.035)
            t += .75
        # tramos de chapa ondulada (unos sí, otros no: así la pared no es igual en todas partes)
        t = 0
        while t < L - .4:
            l = random.uniform(2.5, 4.5)
            if random.random() < .38 and t + l < L:
                for k in range(int(l / .14)):
                    x, z = P(t + .07 + k * .14, off - side * (.05 + .02 * (k % 2)))
                    if not inb(x): ch.box((x, .95, z), (.08, 1.7, .02), M['tin' if (k // 9) % 3 else 'rust'], ry=ry)
            else:
                for row in range(19):       # mimbre: varas horizontales que entran y salen entre las estacas
                    y = .08 + row * .113; s = 0
                    while s < l - .05:
                        e = min(.75, l - s); x0, z0 = P(t + s, off - side * (.02 + .03 * ((row + int(s / .75)) % 2))); x1, z1 = P(t + s + e, off - side * (.02 + .03 * ((row + int(s / .75) + 1) % 2)))
                        if inb(x0) and inb(x1): s += e; continue
                        if cut and x0 < BX0 < x1: x1 = BX0
                        if cut and x0 < BX1 < x1: x0 = BX1
                        wk.cyl((x0, y + random.uniform(-.01, .01), z0), (x1, y + random.uniform(-.01, .01), z1), .052, M['wicker'], seg=6); s += e
            t += l
        rows = 2 if side == 1 else 1
        for row in range(rows):
            t = (.3 if row % 2 else 0)
            while t < L:
                x, z = P(t, off + side * .3)
                if not inb(x): ell(sb, (x, G + .1 + row * .19, z), (.31, .12, .2), ry + random.uniform(-.08, .08), M['sandbag' if random.random() < .7 else 'sandbag2'])
                t += .6
    t = .1
    while t < L - .1:                    # tarimas en A (rejilla de listones)
        x, z = P(t + .1, 0); db.box((x, .12, z), (.11, .04, .74), M['duck'], ry=ry + math.pi / 2 + random.uniform(-.03, .03)); t += .2
    for o2 in (-.3, .3):
        x, z = P(L / 2, o2); db.box((x, .07, z), (L, .07, .07), M['post'], ry=ry)
    if main:
        x, z = P(L / 2, .74); fs.box((x, .25, z), (L, .5, .5), M['chalk'], ry=ry)
        t = 0
        while t < L - .1:
            x, z = P(t + .9, .74); fs.box((x, .52, z), (1.76, .06, .5), M['plank'], ry=ry); t += 1.8
# la bahía: pared de atrás y paredes de los lados de mimbre, estacas, sacos arriba y tarima
def wall_wk(a, b):
    (ax, az), (bx, bz) = a, b; L = math.hypot(bx - ax, bz - az); n = max(1, int(L / .75 + .5))
    for row in range(19):
        y = .08 + row * .113
        for k in range(n):
            t0, t1 = k / n, (k + 1) / n; w0 = .03 * ((row + k) % 2); w1 = .03 * ((row + k + 1) % 2)
            nxx, nzz = (bz - az) / L, -(bx - ax) / L
            wk.cyl((ax + (bx - ax) * t0 + nxx * w0, y + random.uniform(-.01, .01), az + (bz - az) * t0 + nzz * w0), (ax + (bx - ax) * t1 + nxx * w1, y + random.uniform(-.01, .01), az + (bz - az) * t1 + nzz * w1), .052, M['wicker'], seg=6)
    for k in range(n + 1):
        x = ax + (bx - ax) * k / n; z = az + (bz - az) * k / n; stk.cyl((x, -.05, z), (x + random.uniform(-.04, .04), G + .22 + random.uniform(-.05, .08), z), .045, M['stake'], seg=7, r1=.035)
wall_wk((BX0, BZ - .03), (BX1, BZ - .03)); wall_wk((BX0 + .03, HW), (BX0 + .03, BZ)); wall_wk((BX1 - .03, BZ), (BX1 - .03, HW))
x = BX0 - .3
while x < BX1 + .4:
    ell(sb, (x, G + .1, BZ + .3), (.31, .12, .2), random.uniform(-.08, .08), M['sandbag' if random.random() < .7 else 'sandbag2']); x += .6
for bx_ in (BX0 - .3, BX1 + .3):
    z = HW + .3
    while z < BZ + .2: ell(sb, (bx_, G + .1, z), (.31, .12, .2), math.pi / 2, M['sandbag2']); z += .6
x = BX0 + .2
while x < BX1 - .2:
    db.box((x, .12, 1.75), (.11, .04, .74), M['duck'], ry=math.pi / 2 + random.uniform(-.03, .03)); x += .2
for o2 in (1.45, 2.05): db.box(((BX0 + BX1) / 2, .07, o2), (BX1 - BX0 - .4, .07, .07), M['post'])
for o in (wk, stk, sb, db, fs, ch): o.finish()
# ---------------- EL POSTE con el fusil atado (lo importante del vídeo) ----------------
POSTE_X, POSTE_Z = 2.0, -.78
po = OB('poste', .02)
po.cyl((POSTE_X, .5, POSTE_Z), (POSTE_X, G + .26, POSTE_Z), .11, M['post'], seg=12)
po.box((POSTE_X, G + .29, POSTE_Z), (.34, .07, .3), M['post'])               # tabla de apoyo arriba
po.cyl((POSTE_X - .2, .5, POSTE_Z + .25), (POSTE_X - .05, G + .1, POSTE_Z + .02), .05, M['post'], seg=8)   # tornapuntas
po.cyl((POSTE_X + .2, .5, POSTE_Z + .25), (POSTE_X + .05, G + .1, POSTE_Z + .02), .05, M['post'], seg=8)
po.finish()
# dirección del fusil: del poste a la plancha
cy = hgt(PX, PZ, False); AG = (PX, cy + .9, PZ + .6)   # v4: el agujero está en la cara de la plancha · v8: a la altura del ojo del tirador SENTADO detrás (antes .62)
R0 = Vector((POSTE_X, G + .42, POSTE_Z)); dv = (Vector(AG) - R0).normalized()
fu = OB('fusil', .008)
def along(a): return R0 + dv * a
up = Vector((0, 1, 0)); side = dv.cross(up).normalized(); upv = side.cross(dv).normalized()
fu.cyl(along(-.55) - upv * .05, along(.35), .045, M['riflew'], seg=8, r1=.035)          # culata y caja de madera
fu.cyl(along(-.95) - upv * .1, along(-.55) - upv * .05, .07, M['riflew'], seg=8, r1=.05)
fu.cyl(along(.3), along(.95), .014, M['rifle'], seg=8)                                  # cañón
fu.cyl(along(-.25) + upv * .1, along(.15) + upv * .1, .028, M['rifle'], seg=10)         # mira telescópica
fu.cyl(along(-.3) + upv * .1, along(-.25) + upv * .1, .036, M['rifle'], seg=10)
fu.cyl(along(.15) + upv * .1, along(.2) + upv * .1, .036, M['rifle'], seg=10)
for a in (-.15, .05): fu.box(tuple(along(a) + upv * .055), (.03, .06, .03), M['rifle'])
fu.cyl(along(-.35) + side * .05, along(-.35) + side * .12 + upv * .02, .012, M['rifle'], seg=6)   # cerrojo
fu.finish()
TRIG = along(-.42) - upv * .07
ro = OB('cuerdas_poste', 0, smooth=True)                 # cuerda atándolo al poste (vueltas)
for k in range(5): ro.torus(tuple(Vector((POSTE_X, G + .3 + k * .035, POSTE_Z)) ), .13, .012, M['rope'], seg=14)
for a in (-.1, .12):
    c = along(a); ro.cyl(tuple(c + upv * .07), (POSTE_X + a * .3, G + .25, POSTE_Z), .01, M['rope'], seg=5)
ro.finish()
# cuerda del gatillo: baja por la pared y cruza la trinchera hasta la mano del dormilón (en el escalón de tiro, a la izquierda del poste)
HAND = (POSTE_X - 1.2, .72, 1.75)   # duerme SENTADO en una caja contra la pared de atrás (en 2D se lee mejor que tumbado)
cd = OB('cuerda', 0)
pts = [tuple(TRIG), (POSTE_X - .12, 1.6, -.5), (POSTE_X - .3, .62, -.5), (POSTE_X - .5, .36, -.2), (POSTE_X - .9, .36, .9), (POSTE_X - 1.1, .4, 1.55), HAND]   # cruza la trinchera a la altura del tobillo
for a, b in zip(pts[:-1], pts[1:]): cd.cyl(a, b, .008, M['cord'], seg=5)
cd.finish()
# el sitio del dormilón: manta en el suelo junto a la pared de atrás, mochila de almohada, termo y la lata con la vela
dm = OB('sitio_dormilon', .02)
dm.box((POSTE_X - 1.3, .17, 1.75), (2.0, .04, .62), M['blanket'], ry=.02)
ell(dm, (POSTE_X - 2.2, .28, 1.95), (.26, .13, .2), .1, M['canvas'])
dm.box((POSTE_X - 1.2, .3, 2.12), (.62, .4, .38), M['crate'], ry=.05); dm.box((POSTE_X - 1.2, .51, 2.12), (.64, .04, .4), M['post'], ry=.05)
dm.cyl((POSTE_X - .2, .15, 2.15), (POSTE_X - .2, .38, 2.15), .05, M['metal'], seg=10)
dm.finish()

# ---------------- 88 · LA TABLA-ARPA (v2: más pequeña, menos fondo para no tapar a la gente) ----------------
AX, AZ, AY = 2.0, -.78, G + .42
NB = 25; AMAX = .5; SP = .09; BL = 1.35
ar = OB('arpa_tabla', .012)
ar.box((AX, AY - .2, AZ + .35), (2.6, .09, .9), M['plank'])                                       # tabla base
ar.box((AX, AY - .12, AZ + .78), (2.6, .08, .12), M['post'])                                      # travesaño trasero
for sx in (-1.2, 1.2):
    ar.cyl((AX + sx, AY - .2, AZ + .55), (AX + sx * 1.04, G - .15, AZ + .8), .055, M['post'], seg=8)  # patas
    ar.box((AX + sx, AY + .22, AZ + .7), (.11, .78, .11), M['post'])                              # montantes del marco de arpa
ar.box((AX, AY + .6, AZ + .7), (2.5, .1, .11), M['post'])                                         # travesaño alto
ar.finish()
ca = OB('arpa_canones', 0)
st = OB('arpa_cuerdas', 0)
for i in range(NB):
    a = -AMAX + 2 * AMAX * i / (NB - 1)
    d = Vector((math.sin(a), 0, -math.cos(a)))
    p0 = Vector((AX + (i - 12) * SP, AY, AZ + .4))
    p1 = p0 + d * BL
    # v3: ninguna tapa coincide con otra (antes cañón y culata acababan en el mismo plano → manchas grises «buggeadas»)
    ca.cyl(tuple(p0 - d * .12), tuple(p1 - d * .02), .03, M['steel'], seg=14)                      # cañón (empieza DENTRO de la culata)
    ca.cyl(tuple(p1 - d * .075), tuple(p1 + d * .006), .041, M['steel2'], seg=14)                  # brocal de la boca (sobresale 6 mm)
    ca.cyl(tuple(p1 - d * .03), tuple(p1 + d * .009), .019, M['dark'], seg=12)                     # ánima negra (se ve el agujero)
    ca.cyl(tuple(p0 + d * .3), tuple(p0 + d * .37), .038, M['brass'], seg=14)                      # abrazadera
    ca.cyl(tuple(p0 + d * .62), tuple(p0 + d * .66), .035, M['brass'], seg=14)                     # segunda abrazadera
    ca.cyl(tuple(p0 - d * .21), tuple(p0 - d * .09), .042, M['brass'], seg=14)                     # recámara de latón
    ca.sph(tuple(p0 - d * .215), .03, M['brass'], seg=12, rings=6)                                 # botón redondo de la culata
    st.cyl(tuple(p0 - d * .15 + Vector((0, .05, 0))), (AX + (i - 12) * SP, AY + .56, AZ + .7), .006, M['wire'], seg=3)
ca.finish(); st.finish()
cr_ = OB('arpa_manivela', .012)
cr_.cyl((AX + 1.2, AY + .1, AZ + .6), (AX + 1.6, AY + .1, AZ + .6), .05, M['brass'], seg=8)
cr_.cyl((AX + 1.6, AY + .1, AZ + .6), (AX + 1.6, AY - .3, AZ + .75), .05, M['brass'], seg=8)
cr_.sph((AX + 1.6, AY - .4, AZ + .78), .14, M['brass'], seg=12, rings=8)
cr_.sph((AX + 1.6, AY + .1, AZ + .6), .08, M['brass'], seg=10, rings=6)
cr_.finish()
ARPA = [AX, AY, AZ]
CRANKP = [AX + 1.6, AY - .4, AZ + .78]

# ---------------- 88 · EL PEINE (comparación de casa del «Verás»): peine gigante de pie sobre una mesa, en x = -231 ----------------
pe = OB('peine', .01)
pe.box((-231, .5, 0), (2.4, .08, 1.2), M['plank'])
for sx in (-1.0, 1.0): pe.box((-231 + sx, .22, 0), (.1, .46, .1), M['post'])
# v3: el peine de cajas se quita; el peine realista y el dedo van en three.js (scene88.js, obj3 'peine3' y 'dedo3')
pe.finish()
# ---------------- atrezo de la trinchera: refugio con estufa, teléfono, letrero, farolillos, abrigos, ollas ----------------
rf = OB('refugio', .03)
rf.box((-6, .95, 1.05), (1.2, 1.9, .2), M['dark'])
rf.cyl((-6.65, 0, .95), (-6.65, 1.95, .95), .1, M['post'], seg=12); rf.cyl((-5.35, 0, .95), (-5.35, 1.95, .95), .1, M['post'], seg=12)
rf.box((-6, 1.99, .95), (1.55, .22, .24), M['post'])
rf.cyl((-5.5, 1.7, 1.2), (-5.5, G + 1.3, 1.8), .07, M['iron'], seg=10)      # tubo de la estufa saliendo por arriba
rf.cyl((-5.5, G + 1.3, 1.8), (-5.5, G + 1.42, 1.8), .11, M['iron'], seg=10)
rf.finish()
cv = OB('cortina', .01); cv.box((-6.2, 1.0, .92), (.6, 1.8, .03), M['blanket'], rz=.03); cv.finish()
pr = OB('props', .03)
pr.cyl((7.0, 0, .66), (7.0, .55, .66), .2, M['stove'], seg=14)                # estufa de hierro con cafetera
pr.cyl((7.0, .55, .66), (7.0, .6, .66), .23, M['iron'], seg=14)
pr.cyl((7.0, .6, .66), (7.0, .82, .66), .09, M["tin"], seg=12, r1=.07); pr.cyl((7.08, .74, .66), (7.2, .8, .66), .015, M['tin'], seg=5)
pr.cyl((7.0, .55, .66), (7.0, 1.9, .9), .035, M['iron'], seg=8)
pr.box((-8.2, 1.35, .92), (.32, .4, .2), M['phone']); pr.box((-8.2, 1.42, .82), (.12, .06, .06), M['dark'])   # teléfono de campaña
pr.cyl((-8.2, 1.35, .82), (-8.6, 1.9, .92), .008, M['wire'], seg=4)
for (x, z, r) in [(-1.0, BZ - .3, .2), (6.5, .6, -.2), (-11, .62, .3), (-12.6, .6, .5)]:
    pr.box((x, .32, z), (.6, .34, .34), M['crate'], ry=r)
pr.cyl((5.2, 0, .7), (5.2, .4, .7), .17, M['jar'], seg=14, r1=.12)        # tinaja del ron
pr.cyl((5.2, .4, .7), (5.2, .48, .7), .06, M['dark'], seg=8)
for x in [8.0, 8.3, 8.6]:                                                   # fusiles apoyados en la pared de atrás
    pr.cyl((x, .1, .85), (x + .08, 1.35, .93), .03, M['riflew'], seg=8); pr.cyl((x + .08, 1.35, .93), (x + .1, 1.6, .94), .013, M['rifle'], seg=6)
pr.box((-1.6, 1.8, BZ - .02), (1.0, .34, .04), M['plank']); pr.box((-1.6, 1.8, BZ - .05), (.82, .05, .02), M['dark'])   # letrero
for (x, z) in [(-9.0, .86), (-9.4, .86), (10.0, .86)]:                     # abrigos colgados
    pr.box((x, 1.45, z), (.34, .74, .08), M['coat']); pr.cyl((x, 1.84, z + .02), (x, 1.88, z + .1), .02, M['metal'], seg=5)
for (x, z) in [(-4.4, .62), (9.2, .6), (-14, .6)]:
    pr.cyl((x, 0, z), (x, .3, z), .14, M['metal'], seg=14, r1=.17)
for (x, z) in [(3.9, BZ - .3), (-10.2, .7)]:
    ell(pr, (x, .3, z), (.26, .2, .17), .3, M['canvas'])
pr.cyl((-15.5, 1.4, -1.0), (-15.5, 3.0, -1.0), .05, M['metal'], seg=10); pr.box((-15.5, 3.05, -1.0), (.12, .16, .14), M['metal'])   # periscopio
for k in range(10): x = random.uniform(-16, 10); pr.cyl((x, .12, random.uniform(-.3, .3)), (x, .2, random.uniform(-.3, .3)), .05, M['tin'], seg=8)
pr.finish()
LANT = [(-2.4, BZ - .14), (4.4, BZ - .14), (-10.4, .86), (-16, -.86)]
fa = OB('farol', .01); fg = OB('farol_luz', .01)
for (x, z) in LANT:
    fa.box((x, 1.86, z), (.18, .04, .18), M['metal']); fa.box((x, 1.6, z), (.18, .04, .18), M['metal'])
    for sx in (-1, 1):
        for sz in (-1, 1): fa.cyl((x + sx * .08, 1.6, z + sz * .08), (x + sx * .08, 1.86, z + sz * .08), .012, M['metal'], seg=5)
    fa.cyl((x, 1.88, z), (x, 1.98, z), .015, M['metal'], seg=5); fg.box((x, 1.73, z), (.13, .2, .13), M['flame'])
fa.finish(); fg.finish()
# alambrada (v6, el usuario: «la alambrada mejórala»): ya NO son aros negros sueltos. Concertina = espiral CONTINUA de alambre fino
# con púas, piquetes de hierro con el rabo en espiral arriba, hilos de espino tensos (con comba) y púas cada 25 cm. Color acero oxidado.
def pua(o, p, d, L=.035):                             # una púa: dos alambritos cruzados alrededor del hilo
    d = Vector(d).normalized(); n1 = d.orthogonal().normalized(); n2 = d.cross(n1)
    for n in (n1 + n2 * .6, n1 * -.6 + n2):
        n = n.normalized(); o.cyl(tuple(Vector(p) - n * L), tuple(Vector(p) + n * L), .005, M['barb'], seg=3, caps=False)
def espino(o, a, b, comba=.05, r=.0065, paso=.25):     # hilo de espino de a a b con comba y púas
    a, b = Vector(a), Vector(b); L = (b - a).length; n = max(2, int(L / paso)); prev = a
    for k in range(1, n + 1):
        t = k / n; q = a + (b - a) * t; q.y -= comba * 4 * t * (1 - t)
        o.cyl(tuple(prev), tuple(q), r, M['barb'], seg=3, caps=False)
        if k < n: pua(o, q, q - prev)
        prev = q
def concertina(o, a, b, R=.42, paso=.32, suelo=True, r=.0075):   # espiral continua a lo largo de a→b (apoyada en el suelo)
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; d.normalize(); up = Vector((0, 1, 0)); side = d.cross(up).normalized(); up2 = side.cross(d).normalized()
    nseg = 10; vueltas = L / paso; N = max(4, int(vueltas * nseg)); prev = None
    for k in range(N + 1):
        t = k / N; ang = t * vueltas * 2 * math.pi; rr = R * (1 + .06 * math.sin(k * .7))   # vueltas algo irregulares (se ve hecha a mano)
        c = a + d * (L * t); q = c + up2 * (rr * math.sin(ang)) + side * (rr * math.cos(ang))
        if suelo: q.y = max(q.y, hgt(q.x, q.z, False) + .02)
        if prev is not None:
            o.cyl(tuple(prev), tuple(q), r, M['barb'], seg=3, caps=False)
            if k % 2 == 0: pua(o, q, q - prev, .04)
        prev = q
def piquete(o, x, z, h=1.05, inc=0.):                  # piquete de hierro en T con el rabo en espiral arriba (por donde pasa el hilo)
    y = hgt(x, z, False); top = (x + inc, y + h, z)
    o.cyl((x, y - .25, z), top, .022, M['iron'], seg=6); o.box((x + inc * .5, y + h * .5, z), (.012, h, .07), M['iron'])
    for k in range(6):
        a0, a1 = k * 1.2, (k + 1) * 1.2; o.cyl((top[0] + .045 * math.cos(a0), top[1] + k * .012, z + .045 * math.sin(a0)), (top[0] + .045 * math.cos(a1), top[1] + (k + 1) * .012, z + .045 * math.sin(a1)), .006, M['iron'], seg=3, caps=False)
    return y
wr = OB('alambradas', .002)
zz = -7.5; xs = []; x = -36.0
while x < 40:
    xs.append(x + random.uniform(-.25, .25)); x += 3.0
ys = [piquete(wr, x, zz, 1.05, random.uniform(-.08, .08)) for x in xs]
for (x0, y0), (x1, y1) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
    for dy in (.25, .55, .85): espino(wr, (x0, y0 + dy, zz), (x1, y1 + dy, zz), comba=.03 + random.uniform(0, .05))
    espino(wr, (x0, y0 + .9, zz), (x1, y1 + .2, zz), comba=.02)                                       # diagonal en cruz
for (x0, x1) in [(-36, 1.0), (5.0, 40)]:                                                              # concertina delante (hueco bajo la línea de tiro)
    concertina(wr, (x0, hgt(x0, zz - .75, False) + .4, zz - .75), (x1, hgt(x1, zz - .75, False) + .4, zz - .75))
for k in range(0, len(xs), 2):                                                                       # vientos: alambre del piquete a una estaquilla
    x = xs[k]; y = ys[k]; xg, zg = x + .3, zz - 1.4; yg = hgt(xg, zg, False)
    espino(wr, (x, y + .95, zz), (xg, yg + .05, zg), comba=.0); wr.cyl((xg, yg - .1, zg), (xg, yg + .12, zg), .015, M['stake'], seg=4)
wr.finish()
# ---------------- otoño: hojas caídas por todas partes y matas secas ----------------
lf = OB('hojas', 0)
LEAF = [(0, -.5), (.22, -.28), (.3, 0), (.2, .25), (0, .5), (-.2, .25), (-.3, 0), (-.22, -.28)]   # silueta de hoja (no cajitas: parecían piezas de Lego)
def hoja(x, y, z, sz, ry, m):
    vs = lf.prism([(u * sz, v * sz) for u, v in LEAF], 0, .003, m)
    bmesh.ops.transform(lf.bm, matrix=Matrix.Translation(Vector((x, y, z))) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(-math.pi / 2 + random.uniform(-.25, .25), 4, 'X'), verts=vs)
for i in range(1700):
    x = random.uniform(-40, 46); z = random.uniform(-14, 26); d = dseg(x, z)
    if HW + .1 < d < 1.4: continue
    if d < HW and random.random() < .5: continue
    y = (.17 if d < HW else hgt(x, z) + .015)
    hoja(x, y, z, random.uniform(.09, .14), random.uniform(0, 6.28), M[random.choice(['leafd', 'leafd', 'leafb', 'leafy', 'leafo'])])
lf.finish()
tf = OB('matas', 0)
for i in range(500):
    x = random.uniform(-40, 46); z = random.uniform(-40, 20)
    if dseg(x, z) < 1.7: continue
    y = hgt(x, z)
    for k in range(5):
        a = k / 5 * 6.28 + random.uniform(0, 1); L = random.uniform(.18, .34)
        tf.cyl((x, y - .02, z), (x + .07 * math.cos(a), y + L, z + .07 * math.sin(a)), .03, M['tuft'], seg=5, r1=.002)
tf.finish()
# ---------------- abedules y árboles de otoño (copas amarillas y naranjas) ----------------
lv = OB('copas', 0, smooth=True); tk = OB('troncos', .02)
def autumn_tree(x, z, s, birch):
    y = hgt(x, z, False); tk.cyl((x, y - .3, z), (x + .1 * s, y + 3.2 * s, z), .18 * s, M['birch' if birch else 'tree'], seg=8, r1=.1 * s)
    for (dx, dy, dz, r) in [(0, 3.6, 0, 1.1), (-.8, 3.0, .2, .85), (.8, 3.1, -.2, .9), (.2, 4.3, .3, .8), (-.3, 2.8, .8, .7)]:
        lv.sph((x + dx * s, y + dy * s, z + dz * s), r * s, M[random.choice(['leafy', 'leafo', 'leafy'] if birch else ['leafo', 'leafr', 'leafg'])], seg=14, rings=9)
for (x, z, s, b) in [(-30, 16, 1.3, 1), (-24, 19, 1.1, 1), (-34, 22, 1.5, 0), (16, 15, 1.2, 1), (22, 18, 1.4, 0), (30, 14, 1.0, 1), (-12, 24, 1.6, 0), (6, 26, 1.3, 1),
                     (20, 7.5, 1.3, 1), (28, 10, 1.5, 0), (37, 5.5, 1.2, 1), (45, 11, 1.6, 0), (24, 4, 1.0, 1), (54, 6, 1.4, 1), (60, 12, 1.8, 0), (-42, -90, 2.2, 0), (-20, -98, 1.8, 1), (34, -95, 2.4, 0), (52, -88, 1.9, 1), (-60, -84, 2.0, 0), (70, -95, 2.2, 1)]:
    autumn_tree(x, z, s, b)
lv.finish(); tk.finish()
dt = OB('tocones', .03)                     # árboles rotos en tierra de nadie (troncos pelados)
for (x, z, h, r) in [(-14, -24, 3.2, .3), (20, -28, 2.6, .28), (-30, -46, 4.0, .34), (34, -50, 3.6, .3), (-4, -44, 1.6, .3), (12, -47, 2.2, .26)]:
    y = hgt(x, z) - .2; dt.cyl((x, y, z), (x + .2, y + h, z + .1), r, M['tree'], seg=10, r1=r * .5)
    for k in range(3): a = k * 2.1 + .4; dt.cyl((x + .1, y + h * .7, z), (x + .1 + .9 * math.cos(a), y + h * .7 + .7, z + .5 * math.sin(a)), r * .3, M['tree'], seg=6, r1=.02)
dt.finish()
# ---------------- LA COLINA ENEMIGA: trinchera en la cresta y la PLANCHA DE ACERO con su agujerito ----------------
cr = OB('cresta', 0, smooth=True)
for i in range(120):                         # sacos a lo largo de la cresta (su trinchera), dejando hueco en la plancha
    x = PX - 36 + i * .6
    if abs(x - PX) < 2.4: continue
    z = PZ + .9 + .5 * math.sin(i * .2); ell(cr, (x, hgt(x, z, False) + .12 + (i % 2) * .16, z), (.34, .13, .21), 0, M['sandbag2'], seg=10, rings=6)
cr.finish()
# v4 · LA PLANCHA rehecha (el usuario: «la plancha metálica es rarísima»): chapa gruesa de acero metida entre sacos,
# agujero OVALADO con canto visible, camuflaje pintado, impactos de plomo con chorretones de óxido, tornillos,
# tapa abisagrada abierta encima del agujero y puntales por detrás. Mira a nuestra trinchera (+z).
PZF = PZ + .6; cy0 = AG[1]; base = hgt(PX, PZF, False)
# v8 (el usuario: «está detrás de la plancha pero no le cubre nada»): chapa de 1,4 × 1,6 m que tapa ENTERO al tirador sentado (cabeza y gorra incluidas)
PW, T = 1.4, .05; yb = base - .12; yt = base + 1.88; HW_, HH_ = .062, .042          # medio ancho / medio alto del agujero
SXP, SYP = PW / .96, 1.35                              # escala de los adornos pensados para la chapa vieja
pl = OB('plancha', .006)
def frame_plate(o, x0, x1, y0, y1, cx, cy, hw, hh, z0, z1, m_face, m_rim, n=40):
    ins, out = [], []
    for k in range(n):
        a = k / n * 2 * math.pi; c, sn = math.cos(a), math.sin(a)
        ins.append((cx + hw * c, cy + hh * sn))
        tx = ((x1 if c > 0 else x0) - cx) / c if abs(c) > 1e-6 else 1e9; ty = ((y1 if sn > 0 else y0) - cy) / sn if abs(sn) > 1e-6 else 1e9
        t = min(tx, ty); out.append((cx + t * c, cy + t * sn))
    F = {}
    for z, tag in ((z0, 'b'), (z1, 'f')):
        F[tag + 'i'] = [o.bm.verts.new((x, y, z)) for x, y in ins]; F[tag + 'o'] = [o.bm.verts.new((x, y, z)) for x, y in out]
    kf, kr = o.mi(m_face), o.mi(m_rim)
    for k in range(n):
        q = (k + 1) % n
        for tag in ('f', 'b'): o.bm.faces.new((F[tag + 'o'][k], F[tag + 'o'][q], F[tag + 'i'][q], F[tag + 'i'][k])).material_index = kf
        o.bm.faces.new((F['fi'][k], F['fi'][q], F['bi'][q], F['bi'][k])).material_index = kr      # canto del agujero (brillante)
        o.bm.faces.new((F['fo'][k], F['fo'][q], F['bo'][q], F['bo'][k])).material_index = kf
zf = PZF + T / 2
frame_plate(pl, PX - PW / 2, PX + PW / 2, yb, yt, PX, cy0, HW_, HH_, PZF - T / 2, zf, M['plate'], M['steel2'])
# camuflaje pintado: manchas irregulares (sin tocar el agujero)
random.seed(1986)
for k in range(6):                                      # camuflaje: pocas manchas grandes y SUAVES (curvas, sin picos), en tonos tierra
    while True:
        mx, my = PX + random.uniform(-PW / 2 + .1, PW / 2 - .1), random.uniform(yb + .18, yt - .1)
        if math.hypot((mx - PX) / 1.3, my - cy0) > .19: break
    r = random.uniform(.09, .14); f1, f2 = random.uniform(0, 6), random.uniform(0, 6); pts = []
    for a in range(24):
        aa = a / 24 * 2 * math.pi; rr = r * (1 + .22 * math.sin(2 * aa + f1) + .1 * math.sin(3 * aa + f2))
        pts.append((max(PX - PW / 2 + .02, min(PX + PW / 2 - .02, mx + rr * 1.5 * math.cos(aa))), max(yb + .02, min(yt - .02, my + rr * math.sin(aa)))))
    pl.prism(pts, zf + .001 + k * .0004, zf + .003 + k * .0004, M[('camo1', 'camo3')[k % 2]])
for k in range(40):                                     # remaches por todo el borde (se lee como chapa de acero de verdad)
    t = k / 40; per = 2 * (PW + (yt - yb)); d = t * per
    if d < PW: x, y = PX - PW / 2 + d, yb + .17
    elif d < PW + (yt - yb): x, y = PX + PW / 2 - .035, yb + (d - PW)
    elif d < 2 * PW + (yt - yb): x, y = PX + PW / 2 - (d - PW - (yt - yb)), yt - .035
    else: x, y = PX - PW / 2 + .035, yt - (d - 2 * PW - (yt - yb))
    x = max(PX - PW / 2 + .035, min(PX + PW / 2 - .035, x)); y = max(yb + .17, min(yt - .035, y))
    pl.cyl((x, y, zf), (x, y, zf + .012), .01, M['steel'], seg=6)
# impactos de plomo: salpicadura plana irregular (polígono en estrella), cráter oscuro y chorretón de óxido (prismas: sin engordar)
for n_, (dx, dy, r) in enumerate([(-.3, -.12, .03), (.27, .1, .034), (-.18, .2, .026), (.36, -.2, .028), (-.38, .08, .024), (.12, -.24, .03), (.2, .24, .022), (-.08, -.3, .02)]):
    x, y = PX + dx * SXP, cy0 + dy * SYP + .08; z = zf + .006 + n_ * .0003
    L = random.uniform(.05, .13); pl.prism([(x - .007, y - r * .5), (x + .007, y - r * .5), (x + .003, y - r - L), (x - .002, y - r - L * .9)], z - .002, z - .001, M['rust'])
    pts = [(x + (r if k % 2 == 0 else r * .5) * random.uniform(.8, 1.2) * math.cos(k * math.pi / 7), y + (r if k % 2 == 0 else r * .5) * random.uniform(.8, 1.2) * math.sin(k * math.pi / 7)) for k in range(14)]
    pl.prism(pts, z, z + .002, M['lead'])
    pl.prism([(x + r * .38 * math.cos(k * .785), y + r * .38 * math.sin(k * .785)) for k in range(8)], z + .002, z + .004, M['steel'])
for k in range(28):                                     # aro de hierro remachado alrededor del agujero (se lee bien de lejos)
    a0, a1 = k / 28 * 2 * math.pi, (k + 1) / 28 * 2 * math.pi
    p0 = (PX + (HW_ + .022) * math.cos(a0), cy0 + (HH_ + .022) * math.sin(a0), zf + .004); p1 = (PX + (HW_ + .022) * math.cos(a1), cy0 + (HH_ + .022) * math.sin(a1), zf + .004)
    pl.cyl(p0, p1, .013, M['iron'], seg=6)
    if k % 4 == 0: pl.cyl((p0[0] + (p0[0] - PX) * .25, p0[1] + (p0[1] - cy0) * .3, zf), (p0[0] + (p0[0] - PX) * .25, p0[1] + (p0[1] - cy0) * .3, zf + .016), .008, M['steel2'], seg=6)
# tornillos en el borde
for (dx, dy) in [(-PW / 2 + .06, yb + .2), (PW / 2 - .06, yb + .2), (-PW / 2 + .06, yt - .06), (PW / 2 - .06, yt - .06), (0, yt - .05), (-PW / 2 + .06, (yb + yt) / 2), (PW / 2 - .06, (yb + yt) / 2)]:
    pl.cyl((PX + dx, dy, zf), (PX + dx, dy, zf + .018), .016, M['steel2'], seg=10)
# canto superior un poco doblado por los impactos y puntales por detrás
pl.box((PX + .45, yt + .01, PZF), (.22, .02, T), M['plate'], rz=.12)
for dx in ():                                          # v8: sin puntales (de lado cruzaban el cuerpo del tirador); la chapa la aguantan los sacos
    pl.cyl((PX + dx, yt - .1, PZF - T / 2 - .01), (PX + dx - .06, base - .05, PZF - .9), .03, M['iron'], seg=8)
pl.box((PX, yb + .02, PZF - .3), (.9, .06, .5), M['plank'])
for yy in (yb + .45, yt - .35):                          # v8: por detrás, dos pletinas de hierro remachadas (que de espaldas se lea ACERO, no tabla)
    pl.box((PX, yy, PZF - T / 2 - .012), (PW - .08, .09, .02), M['iron'])
    for k in range(7): pl.cyl((PX - PW / 2 + .1 + k * (PW - .2) / 6, yy, PZF - T / 2 - .02), (PX - PW / 2 + .1 + k * (PW - .2) / 6, yy, PZF - T / 2 - .034), .018, M['steel2'], seg=6)                                      # tablón de apoyo
pl.finish()
# sacos: la plancha queda EMBUTIDA en el parapeto (a los lados hasta arriba y una fila por delante, abajo)
ns = OB('nido_plancha', 0, smooth=True)
for row in range(11):
    y = base + .1 + row * .18
    if y > yt + .05: break
    for sd in (-1, 1):
        for k in range(3):
            x = PX + sd * (PW / 2 + .26 + k * .56 + (.28 if row % 2 else 0) - .1)
            ell(ns, (x, y, PZF + .02), (.3, .12, .21), random.uniform(-.06, .06), M['sandbag2' if (row + k) % 3 else 'sandbag'])
for row in range(12):                                  # sacos pegados al canto de la plancha: sin rendijas de cielo a los lados
    y = base + .06 + row * .16
    if y > yt + .02: break
    for sd in (-1, 1): ell(ns, (PX + sd * (PW / 2 + .1), y, PZF + .06), (.2, .11, .2), sd * .1, M['sandbag2' if row % 2 else 'sandbag'])
for sd in (-1, 1): ns.box((PX + sd * (PW / 2 + .35), (base + yt) / 2, PZF - .14), (.8, yt - base + .3, .06), M['dirt'])   # v8: pegada a los sacos (de lado no tapa al tirador)   # tierra detrás de los sacos de los lados (el agujero sigue con cielo)
for k in range(3):
    ell(ns, (PX - .45 + k * .45, base + .08, PZF + .3), (.27, .12, .2), random.uniform(-.1, .1), M['sandbag2'])   # fila de delante, abajo (no tapa el agujero)
for sd in (-1, 1): ell(ns, (PX + sd * (PW / 2 + .02), yt + .07, PZF), (.26, .11, .2), sd * .2, M['sandbag2'])    # un saco en cada esquina de arriba
ns.finish()
ojo = OB('ojo_plancha', 0)                   # el ojo del tirador tapando el agujero (oculto salvo cuando hace falta)
ojo.box((PX, cy0, PZF - T / 2 - .03), (HW_ * 2.6, HH_ * 2.6, .01), M['eye']); ojo.finish()
oc = OB('ojo_canon', .004)                  # el fusil del francotirador asomando POR el agujerito (solo en los planos que lo piden con show)
oc.cyl((PX + .004, cy0 - .006, PZF - .9), (PX + .004, cy0 - .006, PZF + .22), .013, M['rifle'], seg=10)
oc.cyl((PX + .004, cy0 - .006, PZF + .18), (PX + .004, cy0 - .006, PZF + .23), .017, M['rifle'], seg=10)
oc.box((PX + .004, cy0 - .03, PZF - .75), (.05, .07, .5), M['riflew'])
oc.cyl((PX + .004, cy0 + .045, PZF - .95), (PX + .004, cy0 + .045, PZF - .55), .022, M['rifle'], seg=10)    # mira telescópica (detrás de la chapa)
oc.finish()
# fondo: lomas suaves y un pueblo en ruinas a la derecha
hl = OB('colinas', 0, smooth=True)
for i in range(14):
    x = -140 + i * 22 + random.uniform(-5, 5); hl.sph((x, G - 6, -150 - random.uniform(0, 30)), 1, M['hill' if i % 2 else 'hill2'], sc=(random.uniform(18, 28), random.uniform(8, 12), 14), seg=24, rings=12)
for i in range(9):
    x = -110 + i * 28 + random.uniform(-6, 6); hl.sph((x, G - 3, 75 + random.uniform(0, 20)), 1, M['hill2'], sc=(24, random.uniform(8, 12), 14), seg=24, rings=12)
hl.finish()
vil = OB('pueblo', .05)
def house(x, z, w, d, h, ry=0):
    y = hgt(x, z, False) - .2; vil.box((x, y + h / 2, z), (w, h, d), M['wall'], ry=ry)
    vs = vil.prism([(-w / 2 - .25, 0), (w / 2 + .25, 0), (0, h * .6)], -d / 2 - .25, d / 2 + .25, M['roof'])
    bmesh.ops.transform(vil.bm, matrix=Matrix.Translation(Vector((x, y + h, z))) @ Matrix.Rotation(ry, 4, 'Y'), verts=vs)
for (x, z, w, d, h, ry) in [(-40, 36, 4, 3, 2.6, .2), (-34, 40, 3.4, 3, 2.2, -.1), (-46, 42, 3.6, 3.2, 2.4, .4)]:
    house(x, z, w, d, h, ry)
cx_, cz_ = -28, 44; y = hgt(cx_, cz_, False) - .2
vil.box((cx_, y + 4, cz_), (2.4, 8, 2.4), M['wall']); vil.cyl((cx_, y + 8, cz_), (cx_, y + 11.5, cz_), 1.9, M['roof'], seg=4, r1=.02)
vil.finish()
# ---------------- EL RECIBIDOR (comparación de la mirilla) en x = -220 ----------------
HX, HZ = -220.0, 0.0
rc = OB('recibidor', .02)
rc.box((HX, -.05, HZ), (6, .1, 5), M['floor'])
rc.box((HX, 1.5, HZ - 2.5), (6, 3, .12), M['wallp']); rc.box((HX - 3, 1.5, HZ), (.12, 3, 5), M['wallp']); rc.box((HX + 3, 1.5, HZ), (.12, 3, 5), M['wallp'])
rc.box((HX, .06, HZ - 2.42), (6, .12, .05), M['frame']); rc.box((HX - 2.94, .06, HZ), (.05, .12, 5), M['frame']); rc.box((HX + 2.94, .06, HZ), (.05, .12, 5), M['frame'])
rc.box((HX, 2.9, HZ - 2.42), (6, .08, .05), M['frame'])
rc.finish()
dr = OB('puerta', .015)                       # puerta de madera con cuarterones, pomo de latón y la MIRILLA a 1,6 m
DX, DZ, DH = HX + .3, HZ - 2.4, 2.1
dr.box((DX, DH / 2, DZ), (1.0, DH, .07), M['door'])
for (dx, dy, w_, h_) in [(-.22, .55, .38, .7), (.22, .55, .38, .7), (-.22, 1.4, .38, .7), (.22, 1.4, .38, .7)]:
    dr.box((DX + dx, dy, DZ + .04), (w_, h_, .02), M['doorf'])
dr.box((DX, DH + .06, DZ), (1.22, .12, .1), M['frame']); dr.box((DX - .56, DH / 2, DZ), (.1, DH, .1), M['frame']); dr.box((DX + .56, DH / 2, DZ), (.1, DH, .1), M['frame'])
dr.sph((DX + .38, 1.0, DZ + .08), .045, M['brass'], seg=12, rings=8); dr.box((DX + .38, 1.0, DZ + .045), (.07, .2, .02), M['brass'])
MY = 1.86                                     # v10: a la altura del ojo del personaje (dibujado con cabeza grande); antes 1,6 y quedaba en su pecho
dr.cyl((DX, MY, DZ + .035), (DX, MY, DZ + .065), .035, M['brass'], seg=16)
dr.finish()
pe = OB('mirilla_luz', 0); pe.cyl((DX, MY, DZ + .066), (DX, MY, DZ + .07), .02, M['peep'], seg=16); pe.finish()
po2 = OB('ojo_mirilla', 0); po2.cyl((DX, MY, DZ + .071), (DX, MY, DZ + .075), .021, M['eye'], seg=16); po2.finish()
fu2 = OB('muebles', .02)
fu2.box((HX - 2.0, .4, HZ - 2.1), (.9, .8, .4), M['door']); fu2.box((HX - 2.0, .82, HZ - 2.1), (.96, .04, .44), M['frame'])     # cómoda
fu2.cyl((HX - 2.2, .84, HZ - 2.1), (HX - 2.2, 1.2, HZ - 2.1), .025, M['brass'], seg=8); fu2.cyl((HX - 2.2, 1.2, HZ - 2.1), (HX - 2.2, 1.42, HZ - 2.1), .18, M['shade'], seg=14, r1=.1)   # lámpara
fu2.box((HX - 2.0, 1.9, HZ - 2.4), (.7, .5, .03), M['frame']); fu2.box((HX - 2.0, 1.9, HZ - 2.38), (.6, .4, .02), M['paint'])   # cuadro
fu2.cyl((HX + 1.6, 0, HZ - 2.1), (HX + 1.6, 1.8, HZ - 2.1), .03, M['frame'], seg=8)   # perchero con abrigo y sombrero
for a in range(4): fu2.cyl((HX + 1.6, 1.7, HZ - 2.1), (HX + 1.6 + .2 * math.cos(a * 1.57), 1.8, HZ - 2.1 + .2 * math.sin(a * 1.57)), .015, M['frame'], seg=5)
fu2.box((HX + 1.75, 1.3, HZ - 2.0), (.3, .8, .12), M['coat'])
fu2.cyl((HX + 1.4, 0, HZ - 1.9), (HX + 1.4, .55, HZ - 1.9), .12, M['jar'], seg=12)    # paragüero
fu2.box((HX, .01, HZ - 1.2), (1.8, .02, 1.2), M['rug'])
fu2.box((HX + 2.94, 1.6, HZ - .6), (.05, 1.0, .8), M['glass']); fu2.box((HX + 2.9, 1.6, HZ - .9), (.04, 1.1, .3), M['curtain']); fu2.box((HX + 2.9, 1.6, HZ - .3), (.04, 1.1, .3), M['curtain'])
fu2.finish()

# ---------------- v10 · el recibidor con TECHO y muchos detalles (el usuario: «tiene poquísimos detalles, no tiene ni techo») ----------------
tc = OB('techo_casa', .02)                    # techo (se ve desde la cámara, que está en el lado abierto) + vigas + cornisas
tc.box((HX, 3.06, HZ + .6), (6.3, .12, 6.4), M['ceil'])
for z in (-1.6, -.2, 1.2, 2.6): tc.box((HX, 2.94, z), (6.0, .14, .18), M['frame'])
tc.box((HX - 2.9, 2.93, HZ), (.1, .1, 5), M['frame']); tc.box((HX + 2.9, 2.93, HZ), (.1, .1, 5), M['frame'])
tc.finish()
tl_ = OB('techo_lampara', .01)                # lámpara colgante encendida
LX, LZ = HX - .7, HZ - .3                       # v10: lámpara corta y apartada: no tapa la cara en los primeros planos
tl_.cyl((LX, 3.0, LZ), (LX, 2.8, LZ), .008, M['eye'], seg=5); tl_.cyl((LX, 2.82, LZ), (LX, 2.6, LZ), .05, M['shade'], seg=16, r1=.28)
tl_.sph((LX, 2.62, LZ), .07, M['peep'], seg=10, rings=6); tl_.cyl((LX, 3.0, LZ), (LX, 2.97, LZ), .08, M['brass'], seg=12)
tl_.finish()
dc = OB('detalles_casa', .01)
# zócalo de madera hasta 1 m (sin tapar la puerta) y moldura
for (x0, x1) in ((HX - 3.0, DX - .62), (DX + .62, HX + 3.0)):
    dc.box(((x0 + x1) / 2, .5, HZ - 2.425), (x1 - x0, 1.0, .03), M['wains']); dc.box(((x0 + x1) / 2, 1.0, HZ - 2.41), (x1 - x0, .05, .05), M['frame'])
for xw in (HX - 2.925, HX + 2.925):
    dc.box((xw, .5, HZ), (.03, 1.0, 5.0), M['wains']); dc.box((xw + (.015 if xw < HX else -.015), 1.0, HZ), (.05, .05, 5.0), M['frame'])
# reloj de pared con péndulo
CX_, CY_ = HX - 1.15, 2.2
dc.cyl((CX_, CY_, HZ - 2.44), (CX_, CY_, HZ - 2.39), .24, M['brass'], seg=24); dc.cyl((CX_, CY_, HZ - 2.39), (CX_, CY_, HZ - 2.375), .2, M['clockf'], seg=24)
dc.box((CX_, CY_ + .06, HZ - 2.37), (.02, .14, .01), M['eye']); dc.box((CX_ + .05, CY_, HZ - 2.37), (.11, .02, .01), M['eye'])
dc.box((CX_, CY_ - .5, HZ - 2.42), (.18, .55, .05), M['door']); dc.cyl((CX_, CY_ - .3, HZ - 2.39), (CX_, CY_ - .62, HZ - 2.39), .008, M['brass'], seg=5); dc.cyl((CX_, CY_ - .64, HZ - 2.4), (CX_, CY_ - .64, HZ - 2.38), .05, M['brass'], seg=12)
# interruptor y ganchos con llaves junto a la puerta
dc.box((DX - .8, 1.25, HZ - 2.43), (.09, .13, .02), M['lamp']); dc.box((DX - .8, 1.27, HZ - 2.415), (.02, .04, .02), M['brass'])
for k in range(3): dc.cyl((DX + .75 + k * .1, 1.45, HZ - 2.43), (DX + .75 + k * .1, 1.45, HZ - 2.38), .008, M['brass'], seg=5)
dc.box((DX + .75, 1.38, HZ - 2.385), (.025, .1, .01), M['brass']); dc.box((DX + .85, 1.37, HZ - 2.385), (.025, .12, .01), M['iron'])
# mesita con jarrón de flores (a la izquierda de la puerta)
MX = DX - 1.15
dc.box((MX, .78, HZ - 2.2), (.55, .04, .32), M['door'])
for (dx, dz) in ((-.24, -.12), (.24, -.12), (-.24, .12), (.24, .12)): dc.cyl((MX + dx, 0, HZ - 2.2 + dz), (MX + dx, .78, HZ - 2.2 + dz), .02, M['frame'], seg=6)
dc.cyl((MX, .8, HZ - 2.2), (MX, 1.05, HZ - 2.2), .07, M['vase'], seg=12, r1=.045)
for k, (dx, dy, mm) in enumerate(((-.07, 1.2, 'leafr'), (.06, 1.24, 'leafy'), (0, 1.3, 'leafr'), (.09, 1.14, 'leafo'), (-.1, 1.12, 'leafy'))):
    dc.cyl((MX, 1.0, HZ - 2.2), (MX + dx, dy - .03, HZ - 2.2 + (k % 2) * .04), .006, M['leafg'], seg=4); dc.sph((MX + dx, dy, HZ - 2.2 + (k % 2) * .04), .045, M[mm], seg=8, rings=5)
dc.box((MX + .16, .84, HZ - 2.15), (.14, .08, .1), M['book2'])
# felpudo, zapatos y zapatillas
dc.box((DX, .012, DZ + .45), (.85, .02, .5), M['dmat'])
for (x, z, r) in ((DX + .8, DZ + .35, .1), (DX + .95, DZ + .38, -.1), (DX - .75, DZ + .5, .3), (DX - .62, DZ + .52, .2)):
    dc.sph((x, .045, z), .1, M['shoe'], sc=(.5, .45, 1.0), seg=10, rings=6)
# paraguas en el paragüero y sombrero en el perchero
for (dx, dz, mm) in ((-.04, .02, 'flagr'), (.05, -.03, 'curtain')):
    dc.cyl((HX + 1.4 + dx, .1, HZ - 1.9 + dz), (HX + 1.4 + dx * 2.5, .95, HZ - 1.9 + dz * 2), .035, M[mm], seg=8, r1=.02)
    dc.torus((HX + 1.4 + dx * 2.5, 1.0, HZ - 1.9 + dz * 2), .04, .012, M['door'], seg=10, axis='Z')
dc.sph((HX + 1.78, 1.86, HZ - 2.1), .13, M['coat'], sc=(1, .55, 1), seg=12, rings=6); dc.cyl((HX + 1.78, 1.82, HZ - 2.1), (HX + 1.78, 1.84, HZ - 2.1), .22, M['coat'], seg=16)
dc.box((HX + 1.45, 1.25, HZ - 2.0), (.06, .55, .08), M['flagr'])   # bufanda colgando
# cuadros y espejo en la pared izquierda
for (z, h_, w_, mm) in ((-1.4, .5, .4, 'photo'), (-.6, .35, .5, 'paint'), (.6, .95, .6, 'mirror')):
    dc.box((HX - 2.9, 1.75, z), (.04, h_ + .1, w_ + .1), M['frame']); dc.box((HX - 2.875, 1.75, z), (.02, h_, w_), M[mm])
# estantería con libros en la pared derecha, y radiador bajo la ventana
dc.box((HX + 2.8, 1.5, HZ + 1.0), (.25, .03, 1.1), M['frame']); dc.box((HX + 2.8, 2.0, HZ + 1.0), (.25, .03, 1.1), M['frame'])
z = HZ + .5; k = 0
for sh in (1.5, 2.0):
    z = HZ + .5
    while z < HZ + 1.5:
        w_ = .05 + (k * 7 % 5) * .012; h_ = .2 + (k * 3 % 4) * .03
        dc.box((HX + 2.8, sh + .015 + h_ / 2, z + w_ / 2), (.2, h_, w_), M[('book1', 'book2', 'book3')[k % 3]]); z += w_ + .005; k += 1
for k in range(9): dc.box((HX + 2.88, .45, HZ - 1.0 + k * .1), (.08, .6, .06), M['iron'])
dc.box((HX + 2.88, .78, HZ - .6), (.12, .05, .95), M['iron'])
dc.finish()
# el gato durmiendo en la alfombra (como el dormilón)
gt = OB('gato_casa', .01, smooth=True)
GX, GZ = HX + .85, HZ - .7
gt.sph((GX, .13, GZ), .2, M['cat'], sc=(1.35, .6, 1.0), seg=14, rings=8); gt.sph((GX - .26, .14, GZ + .08), .11, M['cat'], seg=12, rings=8)
for dz in (-.05, .05): gt.cyl((GX - .29, .22, GZ + .08 + dz), (GX - .3, .3, GZ + .08 + dz * 1.4), .035, M['cat'], seg=6, r1=.003)
gt.cyl((GX + .24, .08, GZ), (GX + .25, .06, GZ + .25), .035, M['cat'], seg=6); gt.cyl((GX + .25, .06, GZ + .25), (GX + .05, .05, GZ + .34), .03, M['cat'], seg=6, r1=.02)
gt.finish()

# ---------------- v2 · MÁS DETALLE (el usuario: «más detalles, todo mejor») ----------------
# CARTELES con texto en español (la textura con el texto se pinta en scene86.js por el nombre del material)
cs = OB('carteles', .01)
for (x, z, w, h, m, ry, y) in [(-1.6, BZ - .065, 1.0, .34, 'sign1', 0, 1.8), (4.0, -.93, .9, .42, 'sign2', math.pi, 1.75), (-7.4, .935, .8, .3, 'sign3', 0, 1.95), (0.15, BZ - .065, .62, .3, 'sign4', 0, 1.25)]:
    cs.box((x, y, z), (w, h, .03), M[m], ry=ry)
    for sx in (-1, 1): cs.cyl((x + sx * w * .4, y + h / 2 - .02, z), (x + sx * w * .4, y + h / 2 + .03, z), .012, M['metal'], seg=5)
cs.finish()
# cuerda de tender con calcetines y una camiseta cruzando la trinchera (detalle de vida)
cl = OB('tendedero', 0)
cl.cyl((5.0, 2.15, -.95), (6.4, 2.05, .95), .006, M['cord'], seg=4)   # al fondo, detrás de la acción (antes tapaba la cámara)
for k, (t, m) in enumerate([(.15, 'sock'), (.3, 'sock2'), (.45, 'sock'), (.65, 'canvas'), (.82, 'sock2')]):
    x = 5.0 + 1.4 * t; z = -.95 + 1.9 * t; y = 2.15 - .1 * t - .03
    if m == 'canvas': cl.box((x, y - .2, z), (.3, .36, .02), M['blanket'], ry=-.93)
    else: cl.box((x, y - .13, z), (.07, .24, .02), M[m], ry=-.93); cl.box((x + .03, y - .26, z + .03), (.12, .06, .02), M[m], ry=-.93)
cl.finish()
# sacos de correo, cajas de munición abiertas, casco en una estaca, cantimploras colgadas, una rata no (el usuario no quiere animales raros)
dz = OB('detalles2', .02)
for (x, z) in [(-12.0, .66), (-12.5, .7)]: ell(dz, (x, .3, z), (.28, .25, .2), .4, M['sackm'])
dz.box((7.2, .3, -.62), (.5, .3, .3), M['crate'], ry=.2); dz.box((7.2, .47, -.62), (.52, .03, .32), M['post'], ry=.6)
for k in range(5): dz.cyl((7.05 + k * .07, .45, -.62), (7.05 + k * .07, .52, -.62), .012, M['brass'], seg=6)
dz.cyl((-2.6, G - .1, BZ + .45), (-2.6, G + .7, BZ + .45), .03, M['stake'], seg=6); dz.sph((-2.6, G + .76, BZ + .45), .2, M['steel'], sc=(1.4, .5, 1.4), seg=12, rings=6)
for x in (-0.6, -0.3): dz.cyl((x, 1.5, BZ - .07), (x, 1.53, BZ - .07), .02, M['metal'], seg=5); ell(dz, (x, 1.36, BZ - .1), (.09, .12, .05), 0, M['iron'])
for (x, z) in [(3.0, BZ - .35), (3.3, BZ - .33)]: dz.cyl((x, .15, z), (x, .3, z), .05, M['mug'], seg=10)
dz.box((-9.4, .45, .74), (.5, .6, .3), M['crate'], ry=-.1)   # caja con el teléfono de reserva
dz.finish()
# banderín enemigo y estacas en la cresta, junto a la plancha (para que la colina se lea desde lejos)
ef = OB('cresta_detalle', .01)
fx_, fz_ = PX - 3.4, PZ + 1.0; fy_ = hgt(fx_, fz_, False)   # v8: a la izquierda (a la derecha se cruzaba con la cámara que rodea la plancha)
ef.cyl((fx_, fy_ - .1, fz_), (fx_, fy_ + 2.4, fz_), .03, M['post'], seg=6); ef.box((fx_ + .3, fy_ + 2.15, fz_), (.6, .38, .02), M['flagE'])
for k in range(6):
    x = PX - 6 + k * 2.4; z = PZ + 2.2; y = hgt(x, z, False)
    if abs(x - PX) < 2.5: continue
    ef.cyl((x, y - .2, z), (x + .05, y + .8, z), .04, M['iron'], seg=6)
ef.finish()

# ---------------- v3 · AÚN MÁS DETALLE (el usuario: «pon más detalles al escenario») ----------------
d3 = OB('detalles3', .015)
WB = BZ - .08                                   # cara de la pared de atrás de la bahía
# balda en la pared de atrás con latas, vela, botella y taza
d3.box((2.9, 1.35, WB - .06), (1.25, .04, .2), M['plank'])
for x in (2.4, 3.4): d3.box((x, 1.27, WB - .03), (.04, .14, .1), M['post'])
for k, x in enumerate([2.4, 2.55, 2.72]): d3.cyl((x, 1.37, WB - .07), (x, 1.37 + .1 + .03 * (k % 2), WB - .07), .04, M['tin' if k != 1 else 'rust'], seg=10)
d3.cyl((2.95, 1.37, WB - .06), (2.95, 1.47, WB - .06), .025, M['pillow'], seg=8); d3.box((2.95, 1.5, WB - .06), (.02, .04, .02), M['flame'])
d3.cyl((3.15, 1.37, WB - .07), (3.15, 1.6, WB - .07), .04, M['jar'], seg=10, r1=.02); d3.cyl((3.4, 1.37, WB - .07), (3.4, 1.46, WB - .07), .04, M['mug'], seg=10)
# fiambreras y tazas colgadas de clavos
for k, x in enumerate([-2.1, -1.85, -1.6]):
    d3.cyl((x, 1.62, WB), (x, 1.62, WB - .05), .008, M['metal'], seg=4)
    if k == 1: d3.cyl((x, 1.48, WB - .05), (x, 1.58, WB - .05), .05, M['mug'], seg=10)
    else: d3.box((x, 1.48, WB - .03), (.18, .14, .05), M['metal'], rz=.1 * (k - 1))
# espejito de afeitar y brocha
d3.box((4.6, 1.55, WB - .02), (.22, .28, .03), M['frame']); d3.box((4.6, 1.55, WB - .04), (.17, .22, .02), M['glass'])
d3.cyl((4.85, 1.3, WB - .05), (4.85, 1.42, WB - .05), .018, M['riflew'], seg=6); d3.sph((4.85, 1.45, WB - .05), .035, M['pillow'], seg=8, rings=5)
# papeles clavados (órdenes, cartas, una foto)
for (x, y, r) in [(-2.9, 1.42, .08), (-2.65, 1.5, -.12), (1.62, 1.72, .05), (3.9, 1.2, -.06)]: d3.box((x, y, WB - .02), (.2, .26, .01), M['pillow'], rz=r)
d3.box((1.95, 1.7, WB - .02), (.16, .12, .01), M['paint'], rz=-.08)
# bolsas de la máscara de gas colgadas
for x in (1.3, 2.05): d3.cyl((x, 1.85, WB), (x, 1.85, WB - .06), .01, M['metal'], seg=4); ell(d3, (x, 1.6, WB - .09), (.13, .16, .07), 0, M['canvas'])
# mesa de caja con naipes, taburete y tarro de tabaco (rincón de la izquierda de la bahía)
d3.box((-2.1, .38, 1.75), (.6, .46, .45), M['crate'], ry=.15); d3.box((-2.1, .62, 1.75), (.66, .03, .5), M['plank'], ry=.15)
for k in range(6): d3.box((-2.25 + k * .06, .64, 1.7 + .03 * math.sin(k * 2)), (.06, .005, .09), M['pillow'], ry=k * .5)
d3.cyl((-1.9, .64, 1.85), (-1.9, .72, 1.85), .04, M['tin'], seg=10)
for a in range(3): d3.cyl((-2.75 + .14 * math.cos(a * 2.1), .12, 1.55 + .14 * math.sin(a * 2.1)), (-2.75, .42, 1.55), .02, M['post'], seg=5)
d3.cyl((-2.75, .42, 1.55), (-2.75, .46, 1.55), .17, M['plank'], seg=12)
# pico y pala apoyados en la pared del fondo de la bahía
d3.cyl((5.3, .15, 1.25), (5.25, 1.25, 1.35), .022, M['stake'], seg=6); d3.box((5.25, .26, 1.25), (.04, .3, .2), M['iron'])
d3.cyl((5.3, .15, 1.6), (5.24, 1.15, 1.55), .022, M['stake'], seg=6); d3.box((5.24, 1.18, 1.55), (.05, .05, .5), M['iron'])
# barril de agua con aros y cazo
d3.cyl((4.95, .12, 2.05), (4.95, .82, 2.05), .26, M['post'], seg=14)
for y in (.25, .7): d3.torus((4.95, y, 2.05), .265, .015, M['iron'], seg=16)
d3.cyl((4.85, .82, 2.0), (4.7, .95, 1.9), .012, M['metal'], seg=5)
# cajas de munición apiladas
for k, (x, y, z, r) in enumerate([(4.15, .27, 2.15, .05), (4.15, .5, 2.15, -.08), (3.75, .27, 2.18, .1)]): d3.box((x, y, z), (.42, .23, .26), M['riflew' if k % 2 else 'crate'], ry=r)
# cable del teléfono a lo largo de la pared de atrás (con comba)
pw = [(-3.3, 1.95), (-1.2, 1.82), (0.9, 1.94), (3.0, 1.8), (5.3, 1.93)]
for (x0, y0), (x1, y1) in zip(pw[:-1], pw[1:]): d3.cyl((x0, y0, WB - .02), (x1, y1, WB - .02), .007, M['wire'], seg=4)
# escalas de asalto apoyadas en la pared del frente
for lx in (-0.9, 4.7):
    for dz_ in (-.2, .2): d3.cyl((lx + dz_, .55, -.55), (lx + dz_, 2.55, -1.08), .028, M['stake'], seg=6)
    for k in range(6):
        t = (k + .5) / 6; d3.cyl((lx - .2, .55 + 2.0 * t, -.55 - .53 * t), (lx + .2, .55 + 2.0 * t, -.55 - .53 * t), .018, M['stake'], seg=5)
# casquillos de bala junto al poste
for k in range(9): x = 1.5 + random.uniform(-.4, .4); z = -.25 + random.uniform(-.25, .3); d3.cyl((x, .16, z), (x + .04, .165, z + .02), .009, M['brass'], seg=6)
# trinchera hacia el este (fondo de los planos): camilla apoyada, brasero, sacos de patatas y caja de granadas
d3.cyl((9.4, .1, .82), (9.6, 2.0, .9), .025, M['stake'], seg=6); d3.cyl((9.9, .1, .82), (10.1, 2.0, .9), .025, M['stake'], seg=6)
d3.box((9.75, 1.05, .86), (.5, 1.6, .02), M['canvas'], rx=-.05)
d3.cyl((11.2, .12, .35), (11.2, .45, .35), .2, M['iron'], seg=12, r1=.15); d3.box((11.2, .5, .35), (.22, .08, .22), M['flame'])
for (x, z) in [(12.0, .7), (12.35, .66), (12.15, .5)]: ell(d3, (x, .32, z), (.24, .22, .18), .3, M['sackm'])
d3.box((7.9, .28, -.62), (.5, .26, .3), M['riflew'], ry=-.2)
# arriba, detrás de la trinchera: bobina de alambre, piquetes, rueda de carro rota y cajas
d3.torus((1.2, G + .2, BZ + 1.3), .32, .06, M['wire'], seg=14, axis='Z')
for k in range(7): x = -3 + k * 1.4; d3.cyl((x, G - .2, BZ + 2.2), (x + .05, G + .9, BZ + 2.2), .03, M['iron'], seg=5)
for k in range(6): x0 = -3 + k * 1.4; d3.cyl((x0, G + .7, BZ + 2.2), (x0 + 1.4, G + .65, BZ + 2.2), .006, M['wire'], seg=4)
d3.torus((6.5, hgt(6.5, 5.5, False) + .45, 5.5), .55, .05, M['post'], seg=18, axis='Z')
yw = hgt(6.5, 5.5, False) + .45
for a in range(6): d3.cyl((6.5, yw, 5.5), (6.5 + .53 * math.cos(a * 1.05), yw + .53 * math.sin(a * 1.05), 5.5), .03, M['post'], seg=5)
d3.box((7.4, hgt(7.4, 5.3, False) + .05, 5.3), (1.6, .08, .9), M['plank'], ry=.3)
for (x, z) in [(-1.5, BZ + 1.6), (-1.0, BZ + 1.7)]: d3.box((x, G + .2, z), (.5, .35, .35), M['crate'], ry=random.uniform(-.4, .4))
d3.finish()

# el campo de detrás (se ve en la mitad de arriba de los planos de la bahía): granero en ruinas, carro, postes del telégrafo, tiendas, cajas
d4 = OB('campo_detalle', .02)
def gy(x, z): return hgt(x, z, False)
bx_, bz_ = 32.0, 9.0; by_ = gy(bx_, bz_)                       # granero en ruinas (paredes rotas y vigas)
d4.box((bx_, by_ + 1.4, bz_ - 2), (6, 2.8, .3), M['wall']); d4.box((bx_ - 3, by_ + 1.0, bz_), (.3, 2.0, 4), M['wall']); d4.box((bx_ + 3, by_ + .7, bz_ + .5), (.3, 1.4, 3), M['wall'])
for k in range(4): d4.cyl((bx_ - 2.5 + k * 1.6, by_ + 2.8, bz_ - 2), (bx_ - 2.2 + k * 1.6, by_ + 1.2 + k * .3, bz_ + 1.5), .1, M['post'], seg=6)
d4.box((bx_ - 1.5, by_ + 3.1, bz_ - 2), (2.5, .5, .3), M['wall'], rz=.2)
wx, wz = 21.0, 5.5; wy = gy(wx, wz)                            # carro de suministros con sacos
d4.box((wx, wy + .75, wz), (2.2, .12, 1.1), M['plank'], ry=.4)
for (dx, dz) in [(-.75, -.6), (-.75, .6), (.75, -.6), (.75, .6)]:
    c, sn = math.cos(.4), math.sin(.4); x = wx + dx * c + dz * sn; z = wz - dx * sn + dz * c
    d4.torus((x, wy + .42, z), .4, .045, M['post'], seg=16, axis='Z')
for k in range(3): ell(d4, (wx - .5 + k * .45, wy + 1.0, wz), (.28, .2, .22), .4, M['sackm'])
d4.cyl((wx + 1.0, wy + .7, wz - .45), (wx + 2.4, wy + .3, wz - 1.1), .04, M['post'], seg=6)
for k in range(9):                                             # postes del telégrafo con cables
    x = 6 + k * 6.5; z = 7.0 + .5 * math.sin(k); y = gy(x, z)
    d4.cyl((x, y - .3, z), (x, y + 4.2, z), .07, M['post'], seg=7); d4.box((x, y + 3.95, z), (.06, .06, .9), M['post'])
    if k:
        x0 = x - 6.5; z0 = 7.0 + .5 * math.sin(k - 1); y0 = gy(x0, z0)
        for o in (-.35, .35): d4.cyl((x0, y0 + 4.0, z0 + o), (x, y + 4.0, z + o), .008, M['wire'], seg=4)
for (tx, tz, r) in [(46, 8, .2), (49.5, 6.2, -.3), (52, 9.5, .1)]:   # tiendas de campaña
    ty = gy(tx, tz)
    for sd in (-1, 1): d4.box((tx, ty + .55, tz + sd * .45), (2.0, .08, 1.1), M['canvas'], ry=r, rx=sd * .9)
for (x, z) in [(16, 4.6), (16.6, 4.4), (16.3, 4.5)]:              # cajas y sacos apilados
    d4.box((x, gy(x, z) + .25, z), (.6, .45, .45), M['crate'], ry=random.uniform(-.3, .3))
d4.box((16.3, gy(16.3, 4.5) + .7, 4.5), (.55, .4, .4), M['riflew'], ry=.2)
for k in range(10): x = 13 + k * .65; ell(d4, (x, gy(x, 3.2) + .12 + .17 * (k % 2), 3.2), (.32, .13, .2), .1, M['sandbag2'])
d4.finish()

# ---------------- v3 · CAMPO DE BATALLA LLENO (el usuario: «los campos de guerra los veo muy vacíos») ----------------
nm = OB('tierra_nadie', .02); nw = OB('alambradas2', .005)
def libre(x, z): return not (1.6 < x < 4.4)          # solo el pasillo justo bajo la línea de tiro poste→plancha queda despejado
def caballo(x, z, ry):                               # caballo de frisa: dos aspas en X unidas y alambre en espiral
    y = hgt(x, z, False); c, sn = math.cos(ry), math.sin(ry)
    for e in (-.9, .9):
        ex, ez = x + e * c, z - e * sn
        for sd in (-1, 1): nw.cyl((ex - sd * .4 * sn, y, ez - sd * .4 * c), (ex + sd * .4 * sn, y + .9, ez + sd * .4 * c), .03, M['stake'], seg=5)
    nw.cyl((x - .9 * c, y + .45, z + .9 * sn), (x + .9 * c, y + .45, z - .9 * sn), .03, M['stake'], seg=5)
    concertina(nw, (x - .95 * c, y + .45, z + .95 * sn), (x + .95 * c, y + .45, z - .95 * sn), R=.36, paso=.28, suelo=False)
    for e in (-.9, .9): espino(nw, (x + e * c - .4 * sn, y + .15, z - e * sn - .4 * c), (x + e * c + .4 * sn, y + .75, z - e * sn + .4 * c), comba=.0)
for zz, x0, x1 in [(-15.5, -38, 42), (-51.0, -34, 40)]:    # dos cinturones de alambre más (el nuestro y el suyo)
    x = x0
    while x < x1:
        if libre(x, zz) or zz < -40:
            if random.random() < .3: caballo(x + 1, zz + random.uniform(-.5, .5), random.uniform(-.2, .2))
            else:
                y = piquete(nw, x, zz, random.uniform(.8, 1.1), random.uniform(-.2, .2))
                for dy in (.3, .65): espino(nw, (x, y + dy, zz), (x + 3, hgt(x + 3, zz, False) + dy + random.uniform(-.15, .1), zz), comba=random.uniform(.03, .2), paso=.35)
                if random.random() < .5: concertina(nw, (x, y + .4, zz + .6), (x + 3, hgt(x + 3, zz, False) + .4, zz + .6), R=.38, paso=.4)
        x += 3 + random.uniform(-.4, .4)
for i in range(60):                                  # piquetes sueltos y torcidos
    x = random.uniform(-40, 45); z = random.uniform(-48, -10)
    if not libre(x, z): continue
    y = hgt(x, z, False); nw.cyl((x, y - .2, z), (x + random.uniform(-.4, .4), y + random.uniform(.4, 1.2), z + random.uniform(-.3, .3)), .035, M['iron'], seg=5)
for (x, z, h) in [(-22, -18, 2.8), (17, -14, 2.0), (-35, -22, 3.4), (28, -26, 3.0), (-9, -33, 2.4), (38, -46, 3.6), (-26, -42, 2.6), (12, -54, 3.0), (-16, -56, 2.4), (24, -58, 2.8)]:
    y = hgt(x, z, False) - .2; r = .25                # más árboles rotos
    nm.cyl((x, y, z), (x + .15, y + h, z + .1), r, M['tree'], seg=9, r1=r * .45)
    for k in range(2): a = k * 2.6 + 1; nm.cyl((x + .1, y + h * .6, z), (x + .1 + .8 * math.cos(a), y + h * .6 + .6, z + .4 * math.sin(a)), r * .3, M['tree'], seg=5, r1=.02)
    nm.cyl((x + .4, y + .2, z + .3), (x + 1.8, y + .15, z + .9), r * .7, M['tree'], seg=7, r1=r * .5)   # tronco caído al lado
for i in range(45):                                  # cascos, cajas, sacos y fusiles abandonados
    x = random.uniform(-38, 44); z = random.uniform(-48, -9)
    if not libre(x, z): continue
    y = hgt(x, z, False); t = random.random()
    if t < .3: nm.sph((x, y + .07, z), .15, M['plate'], sc=(1, .6, 1), seg=12, rings=6); nm.cyl((x, y + .03, z), (x, y + .045, z), .23, M['plate'], seg=14)   # casco tirado: cúpula y ala (no un aro negro)
    elif t < .5: nm.box((x, y + .12, z), (.5, .3, .32), M['crate'], ry=random.uniform(0, 3), rz=random.uniform(-.3, .3))
    elif t < .75: ell(nm, (x, y + .08, z), (.3, .12, .2), random.uniform(0, 3), M['sandbag2'], seg=8, rings=5)
    elif t < .9: nm.cyl((x, y - .3, z), (x + random.uniform(-.3, .3), y + .9, z + random.uniform(-.2, .2)), .03, M['riflew'], seg=6)    # fusil clavado
    else: nm.box((x, y + .05, z), (1.6, .05, .5), M['duck'], ry=random.uniform(0, 3), rz=random.uniform(-.15, .15))                     # tarima rota
gx, gz = -17.0, -27.0; gy0 = hgt(gx, gz, False)      # cañón de campaña destrozado, volcado
nm.torus((gx - .6, gy0 + .6, gz), .62, .06, M['post'], seg=18, axis='X'); nm.torus((gx + .6, gy0 + .2, gz + .2), .62, .06, M['post'], seg=18, axis='Y')
for a in range(8): nm.cyl((gx - .6, gy0 + .6, gz), (gx - .6, gy0 + .6 + .6 * math.cos(a * .785), gz + .6 * math.sin(a * .785)), .03, M['post'], seg=4)
nm.cyl((gx - .5, gy0 + .55, gz), (gx + 1.6, gy0 + .25, gz - 1.2), .1, M['iron'], seg=10, r1=.07); nm.box((gx - .2, gy0 + .7, gz - .1), (.9, .7, .08), M['iron'], ry=.5, rz=.3)
nm.cyl((gx - .4, gy0 + .3, gz + .2), (gx - 2.2, gy0 + .05, gz + 1.4), .07, M['post'], seg=6)
cx_, cz_ = 26.0, -37.0; cy_ = hgt(cx_, cz_, False)    # carro de munición volcado y caballos de frisa rotos
nm.box((cx_, cy_ + .35, cz_), (2.0, .7, 1.1), M['riflew'], ry=.6, rz=.9); nm.torus((cx_ - .5, cy_ + .5, cz_ + .9), .5, .05, M['post'], seg=14, axis='Y')
for k in range(6): nm.box((cx_ + 1.4 + k * .3, cy_ + .1, cz_ - .6 + k * .2), (.5, .3, .3), M['crate'], ry=k, rz=.2 * k)
# la colina enemiga más poblada: estacas con alambre en la ladera, sacos sueltos, otra plancha más pequeña y un nido de ametralladora
for k in range(26):
    x = PX - 34 + k * 2.7
    if abs(x - PX) < 3: continue
    z = PZ + 8 + math.sin(k) * .6; y = hgt(x, z, False)
    nw.cyl((x, y - .2, z), (x, y + .9, z), .04, M['iron'], seg=5)
    if k:
        for dy in (.35, .7): espino(nw, (x - 2.7, hgt(x - 2.7, z, False) + dy, z), (x, y + dy, z), comba=.08, paso=.4)
for (x, z) in [(PX - 14, PZ + 1.4), (PX + 12, PZ + 1.2), (PX - 25, PZ + 1.6)]:
    y = hgt(x, z, False); nm.box((x, y + .45, z), (.8, .6, .05), M['steel'], rx=-.1)
    for k in range(5): ell(nm, (x - .9 + k * .45, y + .15, z + .3), (.3, .13, .2), 0, M['sandbag2'], seg=8, rings=5)
nm.finish(); nw.finish()

# el puesto del francotirador enemigo: cajas, cafetera, periscopio, fusil apoyado, sacos y restos en la ladera
ne = OB('puesto_enemigo', .015)
def ey(x, z): return hgt(x, z, False)
for (dx, dz, r, m) in [(-2.2, -1.0, .3, 'crate'), (-1.8, -2.2, -.2, 'riflew'), (-2.6, -1.6, .8, 'crate'), (-3.2, -2.6, .1, 'crate')]:
    x, z = PX + dx, PZ + dz; ne.box((x, ey(x, z) + .22, z), (.55, .44, .38), M[m], ry=r)
x, z = PX - 2.2, PZ - 1.0; y = ey(x, z) + .44
ne.cyl((x, y, z), (x, y + .2, z), .07, M['tin'], seg=10, r1=.05); ne.cyl((x + .06, y + .14, z), (x + .14, y + .2, z), .012, M['tin'], seg=5)
ne.cyl((x - .15, y, z + .08), (x - .15, y + .09, z + .08), .04, M['mug'], seg=8)
x, z = PX - .9, PZ - 1.05; y = ey(x, z); ne.cyl((x, y - .2, z), (x, y + 1.7, z), .04, M['metal'], seg=8); ne.box((x, y + 1.75, z + .03), (.1, .14, .12), M['metal'])   # periscopio
x, z = PX - 1.5, PZ - 1.3; y = ey(x, z); ne.cyl((x, y, z - .3), (x + .05, y + 1.2, z + .05), .03, M['riflew'], seg=6); ne.cyl((x + .05, y + 1.2, z + .05), (x + .06, y + 1.45, z + .1), .012, M['rifle'], seg=5)
for k in range(8):
    x = PX + 3.3 + (k % 4) * .5; z = PZ + .4 + (k // 4) * .1; ell(ne, (x, ey(x, z) + .12 + (k // 4) * .2, z), (.3, .13, .2), 0, M['sandbag2'], seg=8, rings=5)
x, z = PX - 3.4, PZ - .4; y = ey(x, z); ne.cyl((x, y - .1, z), (x, y + .9, z), .03, M['stake'], seg=5); ne.sph((x, y + .95, z), .19, M['steel2'], sc=(1.3, .7, 1.3), seg=10, rings=6)
for k in range(14): x = PX + random.uniform(-1.5, 1.5); z = PZ - random.uniform(.3, 1.4); ne.cyl((x, ey(x, z) + .02, z), (x + .04, ey(x, z) + .03, z + .02), .01, M['brass'], seg=5)
for (dx, dz) in [(-.9, .9), (.8, 1.1), (-.3, 1.5)]: x, z = PX + dx, PZ + dz; ell(ne, (x, ey(x, z) + .08, z), (.3, .12, .2), dx, M['sandbag2'], seg=8, rings=5)   # sacos caídos al pie de la plancha
for i in range(30):                                   # ladera de delante: restos, piquetes y cascos (sin tapar el agujero)
    x = PX + random.uniform(-14, 14); z = PZ + random.uniform(2.5, 12)
    if abs(x - PX) < 1.6: continue
    y = ey(x, z); t = random.random()
    if t < .35: ne.cyl((x, y - .2, z), (x + random.uniform(-.3, .3), y + random.uniform(.4, .9), z), .03, M['iron'], seg=5)
    elif t < .6: ne.sph((x, y + .07, z), .15, M['steel'], sc=(1, .7, 1), seg=12, rings=6); ne.cyl((x, y + .03, z), (x, y + .05, z), .2, M['steel'], seg=14)
    elif t < .8: ell(ne, (x, y + .08, z), (.3, .12, .2), random.uniform(0, 3), M['sandbag2'], seg=8, rings=5)
    else: ne.box((x, y + .1, z), (.45, .25, .3), M['crate'], ry=random.uniform(0, 3), rz=random.uniform(-.4, .4))
ne.finish()
# ---------------- v5 · NIDO DEL FRANCOTIRADOR (el usuario: «mejorar brutalmente la zona de la plancha, está muy mal y rara») ----------------
# red de camuflaje echada sobre los sacos a los lados (con hojas), ramas clavadas en los sacos, matas en los sacos,
# revestimiento de tablas detrás (por debajo de la línea del agujero), tarima, piedras, manta enrollada y caja de munición.
random.seed(5086)
nn = OB('nido_red', .01)
ytopS = yt + .14                                       # red echada por ENCIMA de los sacos a cada lado de la plancha (no tapa ni el agujero ni al tirador)
def red_y(x, z, sd):
    d = abs(x - PX) - (PW / 2 + .05); u = max(0, min(1, d / 1.9))
    y = ytopS + .08 - (ytopS - base - .25) * u * u - .12 * ((z - PZF) / .5) ** 2
    return y + .03 * math.sin(x * 9 + z * 7) + .05 * math.sin(x * 3.1)
kn = nn.mi(M['net'])
for sd in (-1, 1):
    NI, NJ = 12, 5; V = []
    for j in range(NJ + 1):
        z = PZF + .55 - j * (1.0 / NJ); row = []
        for i in range(NI + 1):
            x = PX + sd * (PW / 2 + .05 + i * 1.95 / NI); row.append(nn.bm.verts.new((x, red_y(x, z, sd), z)))
        V.append(row)
    for j in range(NJ):
        for i in range(NI):
            q = (V[j][i], V[j][i + 1], V[j + 1][i + 1], V[j + 1][i]) if sd > 0 else (V[j + 1][i], V[j + 1][i + 1], V[j][i + 1], V[j][i])
            nn.bm.faces.new(q).material_index = kn
    for k in range(9):                                 # hojas y ramitas enganchadas en la red
        x = PX + sd * random.uniform(PW / 2 + .15, PW / 2 + 1.8); z = PZF + random.uniform(-.35, .4)
        nn.ico((x, red_y(x, z, sd) + .05, z), random.uniform(.1, .2), M[('leafg', 'leafo', 'tuft', 'leafy', 'leafr')[k % 5]], sc=(1.3, .55, 1.0))
nn.finish()
nv = OB('nido_veg', .01)
for sd in (-1, 1):                                     # ramas de camuflaje clavadas en los sacos a los lados de la plancha
    for k in range(4):
        x = PX + sd * (PW / 2 + .15 + k * .32); y0 = yt - .38 + (k % 2) * .15; z = PZF + .05
        tip = (x + sd * random.uniform(.05, .25), y0 + random.uniform(.45, .75), z + random.uniform(-.05, .1))
        nv.cyl((x, y0, z), tip, .016, M['tree'], seg=5)
        for q in range(3):
            t = .45 + q * .25; p = (x + (tip[0] - x) * t + random.uniform(-.08, .08), y0 + (tip[1] - y0) * t, z + (tip[2] - z) * t + random.uniform(-.05, .05))
            nv.ico(p, random.uniform(.09, .14), M[('leafg', 'leafo', 'leafr', 'tuft')[(k + q) % 4]], sc=(1.2, .8, .7))
for k in range(40):                                    # matas de hierba seca sobre los sacos y al pie
    x = PX + random.choice((-1, 1)) * random.uniform(.55, 2.2); z = PZF + random.uniform(-.1, .9)
    y = max(hgt(x, z, False), base + .1 + (.36 if abs(x - PX) < 1.6 and z < PZF + .2 else 0))
    for q in range(3):
        a = q * 2.1 + k; nv.cyl((x, y, z), (x + .07 * math.cos(a), y + random.uniform(.16, .3), z + .07 * math.sin(a)), .012, M['tuft' if k % 3 else 'leafg'], seg=4, r1=.002)
for k in range(24):                                    # piedras en la ladera de delante
    x = PX + random.uniform(-3, 3); z = PZF + random.uniform(.4, 3.5)
    if abs(x - PX) < .5: continue
    nv.ico((x, hgt(x, z, False) + .02, z), random.uniform(.06, .16), M['stone'], sc=(1.3, .6, 1.0))
nv.finish()
nb = OB('nido_madera', .01)
zr = PZ - 1.15; ytop = cy0 - .28
for k in range(12):                                    # revestimiento de tablas detrás del puesto (más bajo que el agujero)
    x = PX - 2.6 + k * .45; y0 = hgt(x, zr, False) - .3
    nb.cyl((x, y0, zr), (x, ytop + .05, zr), .04, M['stake'], seg=6)
for r in range(3):
    y = ytop - .12 - r * .2; nb.box((PX, y, zr + .05), (5.2, .17, .035), M['plank'], rz=.01 * (r - 1))
for k in range(9):                                     # tarima del tirador
    z = PZF - .2 - k * .11; nb.box((PX, base + .03, z), (1.1, .03, .08), M['duck'])
nb.box((PX - .5, base + .02, PZF - .65), (.06, .05, .95), M['stake']); nb.box((PX + .5, base + .02, PZF - .65), (.06, .05, .95), M['stake'])
x, z = PX - .7, PZF - 1.25; nb.box((x, base + .12, z), (.42, .22, .26), M["crate"], ry=.3)              # caja de munición (v8: a un lado, que no tape al tirador desde la derecha)
nb.cyl((PX - .85, base + .1, PZF - .45), (PX - .85, base + .1, PZF - .95), .1, M['blanket'], seg=10)   # manta enrollada
nb.cyl((PX - .85, base + .1, PZF - .7), (PX - .85, base + .1, PZF - .71), .105, M['rope'], seg=10)
nb.finish()

# ---------------- v5 · FONDOS CON VIDA (el usuario: «los escenarios de fondo están muy sosos») ----------------
random.seed(586)
bg = OB('fondo_lejos', .03)
def globo(x, y, z, s, ry):                             # globo cautivo de observación con su cesta y el cable
    bg.sph((x, y, z), 1, M['balloon'], sc=(6 * s, 2.1 * s, 2.1 * s), seg=20, rings=12)
    for a in (0, 2.1, 4.2):
        bg.sph((x + 5 * s, y + math.sin(a) * 1.5 * s, z + math.cos(a) * 1.5 * s), 1, M['balloon'], sc=(1.6 * s, .9 * s, .9 * s), seg=10, rings=6)
    bg.box((x - .5 * s, y - 3.2 * s, z), (.9 * s, .7 * s, .9 * s), M['wicker'])
    for d in (-1, 1): bg.cyl((x - 1.5 * s * d, y - 1.6 * s, z), (x - .5 * s, y - 2.9 * s, z), .04 * s, M['rope'], seg=4)
    bg.cyl((x - .5 * s, y - 3.5 * s, z), (x - .5 * s + 4, max(0, hgt(x, z, False)), z + 3), .06, M['wire'], seg=4)
globo(-78, 36, -205, 1.4, 0); globo(120, 30, -250, 1.1, 0); globo(-150, 26, 160, .9, 0)
def avion(x, y, z, s, ry, rz=0):                       # biplano de juguete (alas de lona, fuselaje con escarapela)
    o = OB('avion', .02)
    o.cyl((-1.6 * s, 0, 0), (1.6 * s, 0, 0), .26 * s, M['camo1'], seg=10, r1=.12 * s)
    for yy in (.35, -.25): o.box((-.5 * s, yy * s, 0), (.7 * s, .06 * s, 3.8 * s), M['balloon'])
    for zz in (-1.3, 1.3):
        for xx in (-.75, -.25): o.cyl((xx * s, -.25 * s, zz * s), (xx * s, .35 * s, zz * s), .03 * s, M['stake'], seg=4)
    o.box((1.5 * s, .05 * s, 0), (.4 * s, .05 * s, 1.3 * s), M['balloon']); o.box((1.55 * s, .3 * s, 0), (.35 * s, .5 * s, .05 * s), M['camo2'])
    o.cyl((-1.75 * s, 0, 0), (-1.6 * s, 0, 0), .07 * s, M['dark'], seg=6); o.box((-1.78 * s, 0, 0), (.03 * s, 1.1 * s, .12 * s), M['plank'])
    for zz in (-1.4, 1.4): o.cyl((-.5 * s, .39 * s, zz * s), (-.5 * s, .4 * s, zz * s), .25 * s, M['flagr'], seg=12); o.cyl((-.5 * s, .4 * s, zz * s), (-.5 * s, .41 * s, zz * s), .13 * s, M['flagw'], seg=12)
    o.cyl((-1.1 * s, -.3 * s, -.4 * s), (-1.1 * s, -.65 * s, -.5 * s), .03 * s, M['iron'], seg=4); o.cyl((-1.1 * s, -.3 * s, .4 * s), (-1.1 * s, -.65 * s, .5 * s), .03 * s, M['iron'], seg=4)
    for zz in (-.5, .5): o.cyl((-1.1 * s, -.68 * s, zz * s - .06 * s), (-1.1 * s, -.68 * s, zz * s + .06 * s), .16 * s, M['dark'], seg=10)
    bmesh.ops.transform(o.bm, matrix=Matrix.Translation(Vector((x, y, z))) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'X'), verts=o.bm.verts[:])
    o.finish()
avion(48, 28, -125, 1.6, .5, .25); avion(62, 31, -138, 1.6, .45, -.15); avion(-40, 34, 120, 1.4, 2.6, .3)
def molino(x, z, s):                                   # molino de viento en una loma con aspas (una rota)
    y = hgt(x, z, False) - .3
    bg.cyl((x, y, z), (x, y + 7 * s, z), 2.2 * s, M['wall'], seg=12, r1=1.6 * s); bg.cyl((x, y + 7 * s, z), (x, y + 9.2 * s, z), 1.8 * s, M['roof'], seg=12, r1=.1)
    bg.box((x, y + 1.1 * s, z + 2.0 * s), (.9 * s, 1.8 * s, .3 * s), M['door'])
    for k, a in enumerate((.3, .3 + math.pi / 2, .3 + math.pi, .3 + 3 * math.pi / 2)):
        L = 5.5 * s if k != 2 else 2.6 * s; c = (x + math.cos(a) * L / 2, y + 7.4 * s + math.sin(a) * L / 2, z + 2.1 * s)
        bg.box(c, (L, .22 * s, .1 * s), M['stake'], rz=a)
        bg.box((x + math.cos(a) * L * .6, y + 7.4 * s + math.sin(a) * L * .6, z + 2.15 * s), (L * .7, .9 * s, .04 * s), M['canvas'], rz=a)
molino(-62, -100, 1.0); molino(80, 50, .8)
def iglesia(x, z, s, rota):                            # iglesia de pueblo (la del enemigo, medio en ruinas)
    y = hgt(x, z, False) - .3
    bg.box((x, y + 2.5 * s, z), (9 * s, 5 * s, 4.5 * s), M['wall'])
    vs = bg.prism([(-2.6 * s, 0), (2.6 * s, 0), (0, 2.6 * s)], -4.5 * s, 4.5 * s if not rota else 1.5 * s, M['roof'])
    bmesh.ops.transform(bg.bm, matrix=Matrix.Translation(Vector((x, y + 5 * s, z))) @ Matrix.Rotation(math.pi / 2, 4, 'Y'), verts=vs)
    tx = x - 5.5 * s; bg.box((tx, y + 6 * s, z), (2.6 * s, 12 * s, 2.6 * s), M['wall'])
    if rota: bg.cyl((tx, y + 12 * s, z), (tx + .6 * s, y + 14.5 * s, z), 1.7 * s, M['roof'], seg=4, r1=.4 * s)
    else: bg.cyl((tx, y + 12 * s, z), (tx, y + 17 * s, z), 1.9 * s, M['roof'], seg=4, r1=.02)
    for k in range(3): bg.box((tx, y + 9.5 * s, z + 1.31 * s), (.5 * s, 1 * s, .05 * s), M['dark'])
iglesia(46, -112, 1.0, True); iglesia(-92, 70, .9, False)
for (x, z, w, d, h, ry) in [(36, -104, 4, 3, 2.6, .2), (56, -108, 3.6, 3, 2.4, -.2), (62, -98, 4.2, 3.4, 2.2, .1), (30, -115, 3.4, 3, 2.3, .4), (70, -112, 3.8, 3.2, 2.5, 0),
                            (-30, -112, 4, 3, 2.4, .3), (-38, -106, 3.4, 3, 2.2, -.3)]:
    y = hgt(x, z, False) - .2; bg.box((x, y + h / 2, z), (w, h, d), M['wall'], ry=ry)
    vs = bg.prism([(-w / 2 - .25, 0), (w / 2 + .25, 0), (0, h * .6)], -d / 2 - .25, d / 2 + .25 if (x + z) % 3 else 0, M['roof'])
    bmesh.ops.transform(bg.bm, matrix=Matrix.Translation(Vector((x, y + h, z))) @ Matrix.Rotation(ry, 4, 'Y'), verts=vs)
    bg.box((x + w * .2, y + h * .5, z + d / 2 + .01), (.6, .7, .05), M['dark'])
for k in range(14):                                    # filas de chopos (álamos altos y estrechos) en el horizonte
    for (x0, z0, dx, dz) in [(-108, -96, 4.2, -.4), (20, -124, 4.0, .3)]:
        x, z = x0 + k * dx, z0 + k * dz; y = hgt(x, z, False)
        bg.cyl((x, y - .3, z), (x, y + 3, z), .25, M['tree'], seg=6)
        bg.sph((x, y + 6.5, z), 1, M[('leafy', 'leafo', 'leafg')[k % 3]], sc=(1.5, 5.2, 1.5), seg=10, rings=8)
for k in range(12):                                    # chopos detrás de nuestra trinchera
    x, z = -100 + k * 7.5, 56 + math.sin(k) * 1.5; y = hgt(x, z, False)
    bg.cyl((x, y - .3, z), (x, y + 3, z), .25, M['tree'], seg=6); bg.sph((x, y + 6.5, z), 1, M[('leafo', 'leafy', 'leafr')[k % 3]], sc=(1.5, 5, 1.5), seg=10, rings=8)
for k in range(16):                                    # almiares de paja en los campos de detrás
    x, z = random.uniform(-100, 100), random.uniform(28, 55)
    if -12 < x < 14: continue
    y = hgt(x, z, False); bg.sph((x, y + .6, z), 1, M['sackm'], sc=(1.4, 1.5, 1.4), seg=12, rings=8); bg.cyl((x, y + 1.9, z), (x, y + 2.5, z), .05, M['stake'], seg=4)
for k in range(10):                                    # cercas de piedra / setos entre campos
    x0 = random.uniform(-100, 80); z0 = random.uniform(24, 58)
    if -14 < x0 < 16: continue
    bg.box((x0, hgt(x0, z0, False) + .35, z0), (random.uniform(8, 16), .7, .6), M['leafg'], ry=random.uniform(-.3, .3))
for k in range(18):                                    # carretera con postes y un camión en la loma de detrás: postes de la línea
    x = -100 + k * 11; z = 46 + math.sin(k * .7) * 2; y = hgt(x, z, False)
    bg.cyl((x, y - .2, z), (x, y + 4.2, z), .1, M['post'], seg=5); bg.box((x, y + 3.9, z), (.9, .08, .08), M['post'])
    if k: bg.cyl((x - 11, hgt(x - 11, 46 + math.sin((k - 1) * .7) * 2, False) + 3.9, 46 + math.sin((k - 1) * .7) * 2), (x, y + 3.9, z), .015, M['wire'], seg=3)
x, z = -60, 40; y = hgt(x, z, False)                   # camión de suministros parado
bg.box((x, y + 1.1, z), (4.2, 1.2, 1.8), M['camo2']); bg.box((x - 2.6, y + 1.0, z), (1.4, 1.4, 1.7), M['camo1']); bg.box((x + .4, y + 2.1, z), (3.4, .9, 1.8), M['canvas'])
for (dx, dz) in [(-2.6, .9), (-2.6, -.9), (1.0, .9), (1.0, -.9)]: bg.cyl((x + dx, y + .45, z + dz - .15), (x + dx, y + .45, z + dz + .15), .45, M['dark'], seg=12)
bg.finish()
# columnas de humo de incendios lejanos (las pinta scene86.js con sprites)
HUMOS = [[x, hgt(x, z, False) + .5, z, sz] for (x, z, sz) in [(-26, -44, 1.6), (34, -58, 2.0), (-44, -70, 2.4), (18, -30, 1.0), (60, -40, 2.2), (-14, -60, 1.4), (46, -112, 2.6), (-70, -95, 1.8), (90, -80, 2.0), (-100, 40, 1.6)]]
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'trinchera88.glb'), export_format='GLB', export_apply=True)
INFO = dict(arpa=ARPA, crank=CRANKP, poste=[POSTE_X, G + .42, POSTE_Z], trig=list(TRIG), hand=list(HAND), plancha=[PX, yb, PZF], agujero=list(AG), casa=[HX, HZ], puerta=[DX, DZ], mirilla=[DX, MY, DZ + .07], humos=HUMOS)
json.dump(INFO, open(os.path.join(OUT, 'trinchera88_info.json'), 'w'))
print('OK', INFO)
