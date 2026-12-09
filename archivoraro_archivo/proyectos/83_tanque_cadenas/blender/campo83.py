# 83 · Campo de minas (Normandía, verano de 1944), estilo realista de la referencia del ARK.
# Coordenadas three.js: x = hacia el enemigo (el tanque avanza en +x por z = 0), y = arriba, z = lateral. Suelo del campo y ≈ 0.
#  · Nuestro lado: colina con trinchera de sacos en x ≈ -27; el tanque espera en x ≈ -14.
#  · Alambrada con carteles de calavera en x = -10; campo de minas de x = -9 a x = 40 (|z| < 22).
#  · Línea enemiga en x ≈ 50 (trinchera, nido de ametralladora, búnker de hormigón).
import bpy, bmesh, math, random, os
from mathutils import Matrix, Vector
OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
def mat(name):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; return m
exec(open(os.path.join(OUT, 'obj_base.py')).read())
random.seed(830)
M = {k: mat(k) for k in ['terreno', 'tierra', 'saco', 'madera', 'poste', 'alambre', 'cartel', 'hormigon', 'oscuro', 'oxido', 'quemado', 'arbusto',
                         'arbusto2', 'hoja', 'tronco', 'muro', 'teja', 'paja', 'piedra', 'lejos', 'oliva', 'goma']}
def OB(n, bev=.02, smooth=False): o = Obj(n, smooth); o.bev = bev; return o
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0., min(1., (x - a) / (b - a))))
def nz(x, z): return math.sin(x * .13 + 1.3) * math.sin(z * .17 - .7) + .6 * math.sin(x * .29 + z * .21) + .35 * math.sin(x * .61 - z * .47)
def hgt(x, z):
    y = 2.6 * ss(-14, -36, x) + 1.5 * ss(42, 62, x)                       # colina nuestra y loma enemiga
    band = ss(18, 30, abs(z)) if -16 < x < 46 else 1.                       # el campo de minas es casi llano
    y += (.06 + .55 * band) * nz(x, z)
    d = math.hypot(x, z); y += 14 * ss(110, 260, d) * (.6 + .4 * math.sin(math.atan2(z, x) * 3 + 1))   # colinas lejanas
    return y
# ---------- terreno (malla con más detalle cerca) ----------
t = Obj('terreno'); vs = {}
xs = sorted(set([round(v, 3) for v in [-300 + i * 12 for i in range(51)] + [-60 + i * .8 for i in range(151)]]))
zs = sorted(set([round(v, 3) for v in [-300 + i * 12 for i in range(51)] + [-45 + i * .8 for i in range(113)]]))
grid = [[t.bm.verts.new((x, hgt(x, z), z)) for z in zs] for x in xs]
k = t.mi(M['terreno'])
for i in range(len(xs) - 1):
    for j in range(len(zs) - 1):
        f = t.bm.faces.new((grid[i][j], grid[i][j + 1], grid[i + 1][j + 1], grid[i + 1][j])); f.material_index = k
t.smooth = True; t.bev = 0
ob = t.finish();
# ---------- nuestra trinchera de sacos en la colina ----------
tr = OB('trinchera', .03)
def ell(o, c, sc, ry, m, seg=12, rings=8):
    res = bmesh.ops.create_uvsphere(o.bm, u_segments=seg, v_segments=rings, radius=1)
    o._fin(res['verts'], m, Matrix.Translation(Vector(c)) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Diagonal((*sc, 1)))
for row in range(3):
    for k in range(46):
        z = -16 + k * .7 + (.35 if row % 2 else 0); x = -26.4 + random.uniform(-.05, .05)
        ell(tr, (x, hgt(x, z) + .14 + row * .24, z), (.24, .14, .36), random.uniform(-.1, .1), M['saco' if (k + row) % 3 else 'tierra'])
for k in range(14):
    z = -15 + k * 2.2; x = -27.6; tr.box((x, hgt(x, z) + .6, z), (.12, 1.3, .12), M['poste'])
tr.finish()
# ---------- alambrada con carteles de calavera ----------
wr = OB('alambrada', .006)
def fence(x0, z0, x1, z1, n):
    pts = []
    for i in range(n + 1):
        u = i / n; x = x0 + (x1 - x0) * u; z = z0 + (z1 - z0) * u; y = hgt(x, z)
        lean = random.uniform(-.12, .12); wr.box((x, y + .55, z), (.08, 1.15, .08), M['poste'], rz=lean); pts.append((x, y, z))
    for a, b in zip(pts[:-1], pts[1:]):
        for dy in (.3, .62, .95):
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + dy - .08, (a[2] + b[2]) / 2)
            wr.cyl((a[0], a[1] + dy, a[2]), mid, .01, M['alambre'], seg=4); wr.cyl(mid, (b[0], b[1] + dy, b[2]), .01, M['alambre'], seg=4)
            for q in range(5):
                u = (q + .5) / 5; p = (a[0] + (b[0] - a[0]) * u, a[1] + dy - .08 * math.sin(u * math.pi), a[2] + (b[2] - a[2]) * u)
                wr.cyl((p[0] - .05, p[1] - .05, p[2]), (p[0] + .05, p[1] + .05, p[2]), .006, M['alambre'], seg=3)   # púas
fence(-10, -22, -10, -1.8, 12); fence(-10, 1.8, -10, 22, 12)           # hueco de 3,6 m: el tanque entra por ahí… y lo corta (cuchillas)
fence(-10, -22, 40, -22, 24); fence(-10, 22, 40, 22, 24)
# alambre en concertina delante de la línea enemiga
for k in range(60):
    z = -24 + k * .8; x = 44 + math.sin(k * .7) * .3
    wr.torus((x, hgt(x, z) + .45, z), .45, .012, M['alambre'], seg=14, axis='Z')
wr.finish()
cs = OB('carteles', .01)
SIGNS = [(-10.2, -4.5), (-10.2, 6), (-10.2, -14), (-10.2, 15), (6, -22.2), (20, 22.2), (32, -22.2)]
for (x, z) in SIGNS:
    y = hgt(x, z); ry = 0 if abs(x + 10.2) < .5 else math.pi / 2
    cs.box((x, y + .6, z), (.07, 1.2, .07), M['poste'])
    cs.box((x - (.05 if ry == 0 else 0), y + 1.05, z - (0 if ry == 0 else .05 * (1 if z > 0 else -1))), (.62, .44, .025), M['cartel'], ry=math.pi / 2 if ry == 0 else 0)
cs.finish()
# ---------- tanque destrozado en el campo («los que entraron no volvieron») ----------
wk = OB('restos_tanque', .03)
ox, oz, yaw, roll = 14.0, -10.5, .55, .12
def W(p):
    x, y, z = p; c, s_ = math.cos(yaw), math.sin(yaw); return (ox + x * c - z * s_, hgt(ox, oz) - .15 + y + z * math.sin(roll), oz + x * s_ + z * c)
wk.box(W((0, .35, 1.22)), (5.0, .55, .42), M['goma'], ry=-yaw)                  # oruga caída al lado
for k in range(9): x2 = -2.2 + k * .55; wk.box(W((x2 + 3.6, .05, 2.4 + .2 * math.sin(k))), (.15, .06, .42), M['goma'], ry=-yaw + .3)
wk.finish()
for k, (cx, cz, r) in enumerate([(13, -6, 2.2), (2, 14, 1.6), (27, 9, 1.9), (-4, -16, 1.4), (34, -14, 1.7), (20, -18, 1.3)]):
    c = OB(f'crater_{k}', .05)
    for i in range(28):
        a = i / 28 * 2 * math.pi; rr = r * random.uniform(.92, 1.1); x = cx + math.cos(a) * rr; z = cz + math.sin(a) * rr
        ell(c, (x, hgt(x, z) - .04, z), (r * .32, random.uniform(.12, .2), r * .22), -a, M['tierra'], seg=10, rings=6)
    c.finish()
# ---------- línea enemiga ----------
en = OB('linea_enemiga', .03)
for row in range(3):
    for k in range(70):
        z = -26 + k * .75 + (.37 if row % 2 else 0); x = 49.5
        ell(en, (x, hgt(x, z) + .14 + row * .24, z), (.24, .14, .37), random.uniform(-.1, .1), M['saco' if (k + row) % 4 else 'tierra'])
# nido de ametralladora con techo de troncos (en el centro, frente al tanque)
for k in range(8): en.cyl((50.2, hgt(50, 0) + .95, -1.6 + k * .45), (51.8, hgt(50, 0) + 1.0, -1.6 + k * .45), .12, M['tronco'], seg=8)
en.box((51, hgt(50, 0) + .35, 0), (1.9, .7, 3.8), M['oscuro'])
en.cyl((49.6, hgt(50, 0) + .78, 0), (50.6, hgt(50, 0) + .78, 0), .035, M['oliva'], seg=8)
# búnker de hormigón a un lado
bx, bz = 52, 13; by = hgt(bx, bz)
en.box((bx, by + .9, bz), (4, 1.9, 4.2), M['hormigon']); en.box((bx - 2.02, by + 1.05, bz), (.06, .22, 1.6), M['oscuro'])
en.box((bx, by + 1.95, bz), (4.4, .22, 4.6), M['hormigon'])
en.finish()
# ---------- setos (bocage), árboles, granja, iglesia lejana, postes de teléfono ----------
bu = OB('setos', .0, smooth=True)
for side in (-1, 1):
    for k in range(70):
        x = -40 + k * 1.4; z = side * (29 + math.sin(k * .5) * .8)
        y = hgt(x, z); bu.ico((x, y + .9, z), random.uniform(1.0, 1.5), M['arbusto' if k % 3 else 'arbusto2'], sc=(1, random.uniform(.7, 1.0), 1), sub=2)
        for _ in range(2): bu.ico((x + random.uniform(-.8, .8), y + random.uniform(1.2, 2.2), z + random.uniform(-.6, .6)), random.uniform(.5, .9), M['hoja'], sub=2)
bu.finish()
trees = OB('arboles', .0, smooth=True); trunks = OB('troncos', .01)
TPOS = []
for k in range(26): TPOS.append((-30 + k * 3.6 + random.uniform(-1, 1), (-31 if k % 2 else 31) + random.uniform(-1, 1), 'roble'))
for k in range(16): TPOS.append((-60 + k * 7.5, -48, 'alamo'))
for k in range(10): TPOS.append((60 + random.uniform(0, 30), random.uniform(-40, 40), 'roble'))
for (x, z, kind) in TPOS:
    y = hgt(x, z)
    if kind == 'alamo':
        trunks.cyl((x, y, z), (x, y + 9, z), .2, M['tronco'], seg=7, r1=.06)
        for q in range(9):   # álamo: copa estrecha hecha de racimos
            hy = 2.5 + q * .85; rr = 1.25 * math.sin(math.pi * (q + .6) / 10) + .25
            for _ in range(2): trees.ico((x + random.uniform(-.35, .35), y + hy + random.uniform(-.2, .2), z + random.uniform(-.35, .35)), rr * random.uniform(.75, 1.05), M['hoja' if (q + _) % 2 else 'arbusto'], sub=2)
    else:
        hh = random.uniform(4, 6.5); trunks.cyl((x, y, z), (x, y + hh * .55, z), .3, M['tronco'], seg=7, r1=.2)
        for q in range(4): trunks.cyl((x, y + hh * .45, z), (x + random.uniform(-1.6, 1.6), y + hh * .75, z + random.uniform(-1.6, 1.6)), .12, M['tronco'], seg=6, r1=.06)
        for q in range(14): trees.ico((x + random.uniform(-2.0, 2.0), y + hh * .62 + random.uniform(-.4, 2.4), z + random.uniform(-2.0, 2.0)), random.uniform(.9, 1.5), M['hoja' if q % 3 else 'arbusto'], sub=2)
trees.finish(); trunks.finish()
fm = OB('granja', .04)
for (x, z, w, d, h_, ry) in [(-18, 46, 9, 5, 3.4, .1), (-8, 52, 6, 4, 2.6, 1.6)]:
    y = hgt(x, z); fm.box((x, y + h_ / 2, z), (w, h_, d), M['muro'], ry=ry)
    sl = math.atan2(1.8, d / 2); ln = math.hypot(1.8, d / 2) + .3
    for sd in (-1, 1):   # faldones: caen hacia ±z local
        cx, cz = 0, sd * d / 4; c, s_ = math.cos(ry), math.sin(ry)
        fm.box((x + cx * c + cz * s_, y + h_ + .9, z - cx * s_ + cz * c), (w + .5, .14, ln), M['teja'], ry=ry, rx=sd * sl)
fm.finish()
ch = OB('iglesia', .04)
x, z = 120, -70; y = hgt(x, z)
ch.box((x, y + 4, z), (14, 8, 7), M['muro']); ch.box((x - 8, y + 9, z), (4, 18, 4), M['muro']); ch.cyl((x - 8, y + 18, z), (x - 8, y + 24, z), 2.6, M['teja'], seg=4, r1=.05)
for k in range(9): xx = 100 + k * 5; ch.box((xx, hgt(xx, -64) + 2, -64 + (k % 3) * 3), (4, 4, 5), M['muro'])
ch.finish()
pl = OB('postes', .01)
for k in range(12):
    x = -50 + k * 12; z = -40; y = hgt(x, z); pl.cyl((x, y, z), (x, y + 7, z), .11, M['poste'], seg=7); pl.box((x, y + 6.6, z), (.08, .08, 1.4), M['poste'])
pl.finish()
fa = OB('fardos', .05)
for k in range(9):
    x = 55 + random.uniform(-6, 20); z = random.uniform(-35, -24); fa.cyl((x, hgt(x, z) + .7, z - .7), (x, hgt(x, z) + .7, z + .7), .72, M['paja'], seg=16)
fa.finish()
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'campo83.glb'), export_format='GLB', export_apply=True)
open(os.path.join(OUT, 'campo83_signs.json'), 'w').write(str(SIGNS).replace('(', '[').replace(')', ']'))
print('OK')
