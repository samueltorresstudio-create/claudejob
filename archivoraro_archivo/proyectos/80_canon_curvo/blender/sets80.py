# 80 · El cañón curvo. Decorados a escala real (coordenadas de three.js: x este, y arriba, z hacia la cámara).
# street (x=0): calle de un pueblo europeo en ruinas. La escuadra se esconde en un CALLEJÓN (x −2..2, z 4.5..14) que da a la calle mayor (eje x).
#   La ESQUINA es el canto del edificio de ladrillo de la derecha (x=2, z=4.5). Al fondo de la calle, en x=32, el NIDO de sacos con la ametralladora.
# garden (x=1000): jardín con valla blanca y manguera (la comparación «un cañón es solo un tubo, como una manguera»).
import bpy, bmesh, math, random, json, os
from mathutils import Matrix, Vector
OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
def mat(name, col):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    c = tuple(int(col[i:i + 2], 16) / 255 for i in (1, 3, 5))
    b.inputs['Base Color'].default_value = (*[x ** 2.2 for x in c], 1); b.inputs['Roughness'].default_value = 1.
    MATS[name] = m; return m
exec(open(os.path.join(OUT, 'obj_base.py')).read())
def OB(name, bev=.02): o = Obj(name); o.bev = bev; return o
SG_N = [0]
def SG(site, c, size, m, origin):
    SG_N[0] += 1; o = OB(f'{site}_sg{SG_N[0]}', .004); o.box(c, size, M[m]); o.finish(origin=origin); return o
random.seed(80)
P = dict(black='#26222c', iron='#3a3644', steel='#7a7e88', steeld='#4a4e58', wood='#8a5a34', woodd='#5a3a22', woodl='#b88a58', beam='#6a4426',
         glassw='#38444f', glassh='#6c7c8a', fencew='#c8b8a0', fencew2='#a89880', shutterb='#5e6e80', redl='#a8443a', winframe='#d8c8a8', shutter='#4a6a5a', shutter2='#8a4a3a', lamp='#fff2c0', rubber='#2a2630', green='#3aa04a', greend='#2a7a34',
         leaf='#3f9a3a', leafd='#2a7a2c', white='#f4f2ea', bucket='#8a8e96', canvas='#8a7a52', red='#8a3026', rope='#c8a878', stone='#a89a88', soot='#3a3430')
M = {k: mat(k, v) for k, v in P.items()}
PAINT = ['shutter', 'sign', 'brick', 'brickhit', 'cobble', 'plaster', 'plaster2', 'plaster3', 'sandbag', 'crate', 'rooftile', 'grass', 'siding', 'dirt', 'poster', 'sky_ruin']
for n in PAINT: M[n] = mat(n, '#ffffff')

# ================================================= CALLE (x = 0) — copia de la referencia =================================================
# MURO largo de ladrillo a lo largo de x (−16..0) en z = 0, 4,6 m de alto y con el borde roto: la ESQUINA es su final (x = 0).
# Lado de los soldados: z > 0, suelo de TIERRA. Al otro lado (z < 0 y x > 0): PLAZA de adoquines; al fondo (z ≈ −46) fachadas beis con persianas azules.
# NIDO en (6, −36): media luna de sacos mirando a la esquina, sillón rojo, ametralladora en trípode, mesita con taza.
O0 = (0, 0, 0)
F = OB('street_floor', 0); F.box((5, -.12, -20), (70, .2, 70), M['cobble']); F.finish(origin=O0)
FD = OB('street_dirt', 0); FD.box((-10.5, -.05, 5.5), (21, .1, 10.4), M['dirt']); FD.finish(origin=O0)
S = OB('street', .02)
S.box((-8, 2.3, 0), (16, 4.6, .6), M['brick'])                                   # el muro
for k, (x, h) in enumerate(((-.35, 3.6), (-.15, 2.9), (-.6, 4.1))):              # final roto: ladrillos escalonados
    S.box((x, h + .2, 0), (.5, .4, .62), M['brick'], rz=.1 * (k - 1))
for i in range(14): S.box((-15.5 + i * 1.12 + random.uniform(-.2, .2), 4.6 + random.uniform(-.25, .05), 0), (random.uniform(.6, 1.1), random.uniform(.15, .45), .62), M['brick'])
SG('street', (-6, 2.2, .32), (9, 4.0, .02), 'brickhit', O0)                     # cara de los soldados picada por las balas
SG('street', (-2, 2.0, -.32), (4, 3.6, .02), 'brickhit', O0)                     # cara de la plaza junto a la esquina
# lado de los soldados: pila de cajas «FUSILES», archivador de madera, sartén, pala y cartel colgados
for i, (x, y, z, w, h, d) in enumerate(((-7.0, .35, .9, 1.1, .7, .8), (-7.0, 1.05, .9, 1.1, .7, .8), (-7.05, 1.75, .9, 1.0, .7, .78), (-5.9, .35, .95, .9, .7, .8), (-5.9, 1.05, .95, .9, .7, .8))):
    C = OB(f'street_crate{i}', .02); C.box((x, y, z), (w, h, d), M['crate']); C.finish(origin=O0)
A = OB('street_cabinet', .015); A.box((-4.8, .85, .75), (.75, 1.7, .7), M['wood'])
for k in range(4): A.box((-4.8, .3 + k * .42, 1.1), (.62, .34, .04), M['woodl']); A.box((-4.8, .38 + k * .42, 1.13), (.22, .05, .05), M['iron'])
A.finish(origin=O0)
SG('street', (-6.4, 3.0, .34), (1.1, .75, .03), 'sign', O0)
S.cyl((-3.9, 3.3, .36), (-3.9, 3.0, .36), .015, M['iron'], 6); S.cyl((-3.9, 2.75, .38), (-3.9, 2.73, .38), .26, M['black'], 18); S.box((-3.9, 2.42, .38), (.06, .4, .04), M['black'])
S.box((-8.6, 2.4, .36), (.08, 1.3, .05), M['wood']); S.box((-8.6, 1.65, .37), (.32, .42, .03), M['steel'])
# plaza: fachadas al fondo y a los lados (beis, persianas azules), muros en ruinas y cascotes
# VENTANA como la referencia (04-12): marco crema con cruz (6 cristales), cristal oscuro, alféizar y dintel de piedra,
# dos contraventanas de lamas gris azulado abiertas a ángulos distintos; alguna entornada, alguna colgando de una bisagra o caída.
WN = OB('street_win', 0)
def ventana(u, y, zf, side, axis):
    n = -side; W_, H_ = 1.0, 1.5
    def bx(a, yy, b, sa, sy, sb, m, ry=0., rz=0.):
        if axis == 'z': WN.box((u + a, yy, zf + n * b), (sa, sy, sb), m, ry=ry, rz=rz)
        else: WN.box((zf + n * b, yy, u + a), (sb, sy, sa), m, ry=ry, rz=rz)
    bx(0, y, .01, W_, H_, .04, M['glassw'])
    for sa in (-1, 1): bx(sa * (W_ / 2 + .03), y, .05, .08, H_ + .14, .08, M['winframe'])
    for sy in (-1, 1): bx(0, y + sy * (H_ / 2 + .03), .05, W_ + .14, .08, .08, M['winframe'])
    bx(0, y, .045, .05, H_, .05, M['winframe']); bx(0, y + H_ / 6, .045, W_, .05, .05, M['winframe']); bx(0, y - H_ / 6, .045, W_, .05, .05, M['winframe'])
    bx(.18, y + .3, .035, .06, .5, .01, M['glassh'], rz=.5); bx(-.25, y - .35, .035, .04, .35, .01, M['glassh'], rz=.5)
    bx(0, y - H_ / 2 - .12, .1, W_ + .4, .1, .22, M['stone']); bx(0, y + H_ / 2 + .14, .05, W_ + .3, .14, .1, M['stone'])
    sw = W_ / 2 + .04
    for sx in (-1, 1):
        r = random.random()
        if r < .06: continue                                    # contraventana arrancada
        th = random.uniform(.02, .12) if r < .7 else random.uniform(.6, 1.3)
        tilt = random.uniform(.25, .45) * sx if r > .93 else 0.  # colgando de una bisagra
        hx = sx * (W_ / 2 + .1)
        # dirección de la contraventana (a lo largo, fuera) y ry en coordenadas de three
        da, db = math.cos(th) * sx, math.sin(th)
        dx, dz = (da, db * n) if axis == 'z' else (db * n, da)
        ry = math.atan2(-dz, dx)
        lz = (math.sin(ry), math.cos(ry)); lx = (math.cos(ry), -math.sin(ry))
        hx0, hz0 = (u + hx, zf + n * .08) if axis == 'z' else (zf + n * .08, u + hx)
        dy = -abs(tilt) * .25
        def sb(l, yy, sz_, m, off=0.):
            WN.box((hx0 + lx[0] * l + lz[0] * off, y + yy + dy, hz0 + lx[1] * l + lz[1] * off), sz_, m, ry=ry, rz=tilt)
        sb(sw / 2, 0, (sw, H_ + .1, .04), M['shutter'])
        for yy in (-(H_ + .1) / 2 + .05, 0, (H_ + .1) / 2 - .05): sb(sw / 2, yy, (sw, .08, .06), M['shutterb'])
        for l in (.04, sw - .04): sb(l, 0, (.08, H_ + .1, .06), M['shutterb'])
def fachada(x0, x1, zf, side, h, mat_, axis='z'):
    cx = (x0 + x1) / 2
    if axis == 'z': S.box((cx, h / 2, zf + side * 3), (x1 - x0, h, 6), M[mat_]); S.box((cx, h + .2, zf + side * 3), (x1 - x0 + .3, .4, 6.3), M['stone'])
    else: S.box((zf + side * 3, h / 2, cx), (6, h, x1 - x0), M[mat_]); S.box((zf + side * 3, h + .2, cx), (6.3, .4, x1 - x0 + .3), M['stone'])
    n = max(1, int((x1 - x0) / 2.4))
    for i in range(n):
        u = x0 + (i + .5) * (x1 - x0) / n
        for fl in range(int(h // 3)):
            y = 1.8 + fl * 3
            P_ = (lambda a, b, c: (a, b, c)) if axis == 'z' else (lambda a, b, c: (c, b, a))
            sz = (lambda a, b, c: (a, b, c)) if axis == 'z' else (lambda a, b, c: (c, b, a))
            if fl == 0 and i % 3 == 1: S.box(P_(u, 1.2, zf - side * .03), sz(1.2, 2.4, .1), M['woodd']); continue
            ventana(u, y, zf, side, axis)
fachada(-30, 40, -46, -1, 12.0, 'plaster'); fachada(-34, 6, 22, 1, 12.0, 'plaster2'); fachada(6, 40, 16, 1, 9.0, 'plaster3'); fachada(-44, -8, 26, 1, 9.0, 'plaster2', axis='x'); fachada(-44, -10, -24, -1, 9.0, 'plaster3', axis='x')
WN.finish(origin=O0)
for x, z, w, h in ((12, -30, 6, 2.4), (-6, -33, 5, 1.8), (16, -20, 4, 1.4)):
    S.box((x, h / 2, z), (w, h, .5), M['brick'], ry=.2); [S.box((x - w / 2 + j * .9, h + random.uniform(-.3, .2), z), (.8, .4, .52), M['brick'], ry=.2) for j in range(int(w / .9))]
for i in range(90):
    x = random.uniform(-14, 22); z = random.uniform(-40, -1)
    S.box((x, .07, z), (.26, .12, .13), M['brick'], ry=random.uniform(0, 3))
RB = OB('street_rubble', .03)
for x, z in ((4.5, -6), (-3, -12), (10, -14), (-8, -20), (15, -9), (2, -26), (-1, -4.5)):
    for k in range(random.randint(1, 2)): RB.ico((x + k * .5, .18, z + k * .2), .42, M['sandbag'], sc=(1.1, .45, .75), sub=2)
    for k in range(random.randint(7, 12)):
        a = random.uniform(0, 6.3); r = random.uniform(0, .45)
        RB.box((x + math.cos(a) * r, .3 + random.uniform(0, .2), z + math.sin(a) * r * .7), (.26, .1, .13), M['brick'], ry=random.uniform(0, 3), rx=random.uniform(-.4, .4), rz=random.uniform(-.4, .4))
RB.finish(origin=O0)
for x, z in ((3, -8), (-4, -15), (9, -22)): S.box((x, .25, z), (1.2, .5, .8), M['stone'], ry=random.uniform(0, 1))
S.finish(origin=O0)
# ---------- nido (6, −36) ----------
NX, NZ = 6., -36.
N = OB('street_nest', .05)
for row in range(3):
    for k in range(11):
        a = -1.35 + k * (2.7 / 10) + (row % 2) * .12; r = 2.3
        N.box((NX + math.sin(a) * r, .17 + row * .3, NZ + math.cos(a) * r), (.66, .32, .42), M['sandbag'], ry=a)
N.finish(origin=O0)
CH = OB('street_chair', .06)
CH.box((NX, .3, NZ - .35), (.8, .4, .7), M['red']); CH.box((NX, .78, NZ - .68), (.8, .86, .2), M['red']); [CH.box((NX + sd * .4, .55, NZ - .38), (.16, .5, .7), M['red']) for sd in (-1, 1)]
CH.box((NX, .52, NZ - .33), (.62, .1, .55), M['redl'])
CH.finish(origin=O0)
G_ = OB('street_mg', .008)
mx, mz = NX - .9, NZ + .7; dx, dz = (0 - mx), (0 - mz); L = math.hypot(dx, dz); ux, uz = dx / L, dz / L
G_.box((mx, 1.12, mz), (.18, .2, .9), M['steeld'], ry=math.atan2(ux, uz))
G_.cyl((mx + ux * .45, 1.14, mz + uz * .45), (mx + ux * 1.35, 1.14, mz + uz * 1.35), .05, M['steeld'], 12); G_.cyl((mx + ux * .45, 1.14, mz + uz * .45), (mx + ux * 1.05, 1.14, mz + uz * 1.05), .085, M['steel'], 14)
for a in (0, 2.1, 4.2): G_.cyl((mx, 1.0, mz), (mx + math.cos(a) * .6, 0, mz + math.sin(a) * .6), .025, M['iron'], 8)
G_.box((mx + .3, .9, mz - .2), (.3, .2, .2), M['woodd'])
G_.box((NX + .9, .45, NZ + .2), (.5, .9, .5), M['woodd']); G_.cyl((NX + .9, .9, NZ + .2), (NX + .9, 1.02, NZ + .2), .06, M['white'], 12)
G_.finish(origin=O0)
# ================================================= JARDÍN (x = 1000): valla blanca, pared de la casa, manguera =================================================
GX = 1000.
GF = OB('garden_floor', 0); GF.box((GX, -.1, 0), (30, .2, 24), M['grass']); GF.finish(origin=(GX, 0, 0))
Gd = OB('garden', .012)
Gd.box((GX, 2.2, -6), (16, 4.4, .3), M['siding']); Gd.box((GX + 2, 2.2, -5.82), (1.4, 1.5, .06), M['glassw']); Gd.box((GX + 2, 2.2, -5.8), (1.6, 1.7, .04), M['white'])
Gd.finish(origin=(GX, 0, 0))
V_ = OB('garden_fence', .01)
for i in range(72): V_.box((GX - 7 + i * .2, .95, -2.5), (.19, 1.9 + (i % 3) * .04, .04), M['fencew'])
V_.box((GX, .45, -2.56), (14.6, .12, .04), M['fencew2']); V_.box((GX, 1.45, -2.56), (14.6, .12, .04), M['fencew2'])
V_.finish(origin=(GX, 0, 0))
B_ = OB('garden_bush', 0)
for x, z, r in ((GX - 4, -3.4, .9), (GX + 4.5, -3.6, 1.0), (GX + 3.6, -3.2, .7)): B_.ico((x, r * .8, z), r, M['leaf'], sub=2); B_.ico((x + .4, r * .6, z + .3), r * .7, M['leafd'], sub=2)
B_.finish(origin=(GX, 0, 0))
H_ = OB('garden_hose', 0)
H_.cyl((GX - 2.5, 0, -2.0), (GX - 2.5, .5, -2.0), .25, M['green'], 16)
pts = [(GX - 2.5 + t * 3.2, .05, -2.0 + math.sin(t * 5) * .6 + t * 1.5) for t in [i / 20 for i in range(21)]]
for a, b in zip(pts, pts[1:]): H_.cyl(a, b, .045, M['greend'], 10)
H_.finish(origin=(GX, 0, 0))

lay = dict(sites=dict(street=[0, 0], garden=[GX, 0]), corner=[0, 0], nest=[NX, NZ])
json.dump(lay, open(os.path.join(OUT, 'layout.json'), 'w'))
kw = dict(filepath=os.path.join(OUT, 'sets80.glb'), export_format='GLB', export_apply=True)
try: bpy.ops.export_scene.gltf(**kw, export_vertex_color='ACTIVE', export_all_vertex_colors=False)
except TypeError: bpy.ops.export_scene.gltf(**kw)
print('EXPORT_OK')
