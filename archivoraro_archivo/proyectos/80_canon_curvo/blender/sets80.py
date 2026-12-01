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
         glassw='#3a4a5a', winframe='#e8e0cc', shutter='#4a6a5a', shutter2='#8a4a3a', lamp='#fff2c0', rubber='#2a2630', green='#3aa04a', greend='#2a7a34',
         leaf='#3f9a3a', leafd='#2a7a2c', white='#f4f2ea', bucket='#8a8e96', canvas='#8a7a52', red='#b8342c', rope='#c8a878', stone='#a89a88', soot='#3a3430')
M = {k: mat(k, v) for k, v in P.items()}
PAINT = ['brick', 'brickhit', 'cobble', 'plaster', 'plaster2', 'plaster3', 'sandbag', 'crate', 'rooftile', 'grass', 'siding', 'dirt', 'poster', 'sky_ruin']
for n in PAINT: M[n] = mat(n, '#ffffff')

# ================================================= CALLE (x = 0) =================================================
O0 = (0, 0, 0)
F = OB('street_floor', 0); F.box((5, -.1, 0), (90, .2, 9), M['cobble']); F.box((0, -.1, 9.5), (4.2, .2, 10.2), M['cobble']); F.finish(origin=O0)
S = OB('street', .015)
# callejón: dos edificios de ladrillo y una tapia al fondo
S.box((5.5, 3.6, 9.3), (7, 7.2, 9.6), M['brick'])            # edificio de la ESQUINA (derecha del callejón)
S.box((-5.5, 3.6, 9.3), (7, 7.2, 9.6), M['brick'])           # izquierda
S.box((0, 1.6, 14.6), (4.4, 3.2, .4), M['brick'])            # tapia del fondo
S.box((0, 1.1, 14.36), (1.2, 2.2, .1), M['woodd'])           # puerta de la tapia
for x in (-5.5, 5.5): S.box((x, 7.35, 9.3), (7.3, .3, 9.9), M['stone'])   # cornisas
# canto de la esquina: piedras de sillería y la zona de ladrillo picado por las balas (textura propia)
for k in range(9): S.box((2.0, .25 + k * .78, 4.62 if k % 2 else 4.7), (.36, .38, .5 if k % 2 else .36), M['stone'])
SG('street', (2.18, 1.9, 6.2), (.04, 3.6, 3.0), 'brickhit', O0)
SG('street', (2.9, 1.9, 4.38), (1.6, 3.6, .04), 'brickhit', O0)
# ventanas tapiadas con tablas en el callejón
for sd in (-1, 1):
    for z in (7.5, 11.5):
        for y in (1.7, 4.8):
            S.box((sd * 2.02, y, z), (.06, 1.3, .9), M['woodd']); [S.box((sd * 2.06, y - .45 + j * .3, z), (.04, .18, 1.05), M['woodl'], rx=.08 * (j % 2 - .5)) for j in range(4)]
# fachadas de la calle mayor: lado cercano (z 4.5..10) y lado lejano (z −4.5..−12), casas de 2–3 plantas con ventanas, persianas y balcones
def fachada(x0, x1, zf, side, h, mat_):
    S.box(((x0 + x1) / 2, h / 2, zf + side * 3), (x1 - x0, h, 6), M[mat_])
    S.box(((x0 + x1) / 2, h + .15, zf + side * 3), (x1 - x0 + .2, .3, 6.2), M['stone'])
    S.box(((x0 + x1) / 2, h + 1.0, zf + side * 3.6), (x1 - x0 + .2, .12, 5.0), M['rooftile'], rx=side * .5)
    n = max(1, int((x1 - x0) / 2.2))
    for i in range(n):
        x = x0 + (i + .5) * (x1 - x0) / n
        for fl in range(int(h // 3)):
            y = 1.7 + fl * 3
            if fl == 0 and i % 3 == 1:
                S.box((x, 1.1, zf - side * .02), (1.1, 2.2, .1), M['woodd']); continue
            S.box((x, y, zf - side * .02), (1.0, 1.4, .08), M['glassw']); S.box((x, y, zf - side * .04), (1.16, 1.56, .04), M['winframe'])
            sh = M['shutter'] if (i + fl) % 2 else M['shutter2']
            for sx in (-1, 1): S.box((x + sx * .78, y, zf - side * .08), (.5, 1.5, .05), sh, ry=sx * side * .25)
            if fl == 1 and i % 2 == 0:
                S.box((x, y - .85, zf - side * .45), (1.5, .1, .9), M['stone']); [S.box((x - .7 + j * .2, y - .5, zf - side * .88), (.04, .7, .04), M['iron']) for j in range(8)]
fachada(9.0, 40, 4.5, 1, 9.0, 'plaster'); fachada(-30, -9.0, 4.5, 1, 9.0, 'plaster2')
fachada(-30, -6, -4.5, -1, 9.0, 'plaster3'); fachada(-6, 8, -4.5, -1, 6.0, 'plaster'); fachada(8, 24, -4.5, -1, 9.0, 'plaster2'); fachada(24, 42, -4.5, -1, 6.0, 'plaster3')
# casa en ruinas al otro lado (agujero de obús): muro roto y vigas
S.box((1, 6.6, -4.9), (5.0, 1.4, .3), M['soot']); [S.box((-.5 + k * 1.2, 6.1 + (k % 2) * .4, -6), (.2, .2, 3), M['beam'], rx=.3 * (k % 2 - .5)) for k in range(3)]
# cascotes y ladrillos por el suelo, farolas, un cartel en la pared
for i in range(70):
    x = random.uniform(-14, 30); z = random.choice([random.uniform(-4.2, -3.2), random.uniform(3.2, 4.2), random.uniform(-3, 3)]) if i % 4 else random.uniform(-4, 4)
    if abs(x - 1) < 1.6 and z > 2: continue
    S.box((x, .07, z), (.24, .12, .12), M['brick'], ry=random.uniform(0, 3))
for x, z in ((-2.5, -3.2), (6, 3.4), (14, -3.6), (22, 3.6)):
    S.box((x, .25, z), (1.4, .5, .9), M['stone'], ry=random.uniform(0, 1)); S.box((x + .3, .55, z + .1), (.7, .3, .5), M['brick'], ry=.5)
for x, z in ((-8, 3.9), (12, 3.9), (26, -3.9)):
    S.cyl((x, 0, z), (x, 4.2, z), .07, M['iron'], 10); S.cyl((x, 4.2, z), (x, 4.2, z - .6 * (1 if z > 0 else -1)), .05, M['iron'], 8); S.box((x, 4.0, z - .65 * (1 if z > 0 else -1)), (.35, .4, .35), M['iron'])
SG('street', (-11.5, 2.2, 4.42), (1.6, 2.2, .04), 'poster', O0)
# atrezo del callejón: cajas de fusiles, barril, sacos, cubo, pala colgada
for i, (x, y, z) in enumerate(((-1.45, .3, 7.0), (-1.45, .3, 7.9), (-1.45, .85, 7.45), (-1.5, .3, 11.0))):
    C = OB(f'street_crate{i}', .02); C.box((x, y, z), (.8, .55, .85), M['crate'], ry=.05 * i); C.finish(origin=O0)
S.cyl((1.5, 0, 12.2), (1.5, .95, 12.2), .32, M['woodd'], 16); S.torus((1.5, .2, 12.2), .33, .02, M['iron'], 16); S.torus((1.5, .75, 12.2), .33, .02, M['iron'], 16)
S.cyl((-1.4, 0, 9.4), (-1.4, .35, 9.4), .2, M['bucket'], 14, r1=.24)
S.box((-1.93, 1.6, 10.2), (.04, 1.1, .2), M['wood']); S.box((-1.93, 1.0, 10.2), (.04, .3, .28), M['steel'])
SB = OB('street_sbalcove', .03)
for k in range(5): SB.box((1.5, .16 + (k // 3) * .3, 8.6 + (k % 3) * .55), (.5, .3, .55), M['sandbag'])
SB.finish(origin=O0)
S.finish(origin=O0)
# ---------- nido de la ametralladora al fondo de la calle (x = 32): sacos en media luna, ametralladora en trípode, cajas de munición ----------
NX = 32.
N = OB('street_nest', .04)
for row in range(3):
    for k in range(9):
        a = -1.25 + k * (2.5 / 8) + (row % 2) * .14; r = 1.7
        N.box((NX + math.cos(a + math.pi) * r * .9, .18 + row * .3, math.sin(a) * r), (.62, .3, .4), M['sandbag'], ry=-a)
N.box((NX + .9, .2, 1.4), (.5, .3, .3), M['woodd']); N.box((NX + .9, .2, -1.4), (.5, .3, .3), M['woodd'])
N.finish(origin=O0)
G_ = OB('street_mg', .006)
G_.box((NX - .9, 1.12, 0), (.9, .2, .2), M['steeld']); G_.cyl((NX - 1.3, 1.14, 0), (NX - 2.3, 1.14, 0), .05, M['steeld'], 12); G_.cyl((NX - 1.35, 1.14, 0), (NX - 2.0, 1.14, 0), .085, M['steel'], 14)
G_.box((NX - .3, 1.08, 0), (.45, .22, .14), M['wood']); G_.box((NX - .85, 1.0, .18), (.22, .2, .14), M['canvas'])
for a in (0, 2.1, 4.2): G_.cyl((NX - .9, 1.0, 0), (NX - .9 + math.cos(a) * .55, .0, math.sin(a) * .55), .025, M['iron'], 8)
G_.finish(origin=O0)

# ================================================= JARDÍN (x = 1000): valla blanca, pared de la casa, manguera =================================================
GX = 1000.
GF = OB('garden_floor', 0); GF.box((GX, -.1, 0), (30, .2, 24), M['grass']); GF.finish(origin=(GX, 0, 0))
Gd = OB('garden', .012)
Gd.box((GX, 2.2, -6), (16, 4.4, .3), M['siding']); Gd.box((GX + 2, 2.2, -5.82), (1.4, 1.5, .06), M['glassw']); Gd.box((GX + 2, 2.2, -5.8), (1.6, 1.7, .04), M['white'])
Gd.finish(origin=(GX, 0, 0))
V_ = OB('garden_fence', .01)
for i in range(30): V_.box((GX - 7 + i * .48, .8, -2.5), (.18, 1.6, .04), M['white'])
V_.box((GX, .45, -2.46), (14.6, .12, .04), M['white']); V_.box((GX, 1.25, -2.46), (14.6, .12, .04), M['white'])
V_.finish(origin=(GX, 0, 0))
B_ = OB('garden_bush', 0)
for x, z, r in ((GX - 4, -3.4, .9), (GX + 4.5, -3.6, 1.0), (GX + 3.6, -3.2, .7)): B_.ico((x, r * .8, z), r, M['leaf'], sub=2); B_.ico((x + .4, r * .6, z + .3), r * .7, M['leafd'], sub=2)
B_.finish(origin=(GX, 0, 0))
H_ = OB('garden_hose', 0)
H_.cyl((GX - 2.5, 0, -2.0), (GX - 2.5, .5, -2.0), .25, M['green'], 16)
pts = [(GX - 2.5 + t * 3.2, .05, -2.0 + math.sin(t * 5) * .6 + t * 1.5) for t in [i / 20 for i in range(21)]]
for a, b in zip(pts, pts[1:]): H_.cyl(a, b, .045, M['greend'], 10)
H_.finish(origin=(GX, 0, 0))

lay = dict(sites=dict(street=[0, 0], garden=[GX, 0]), corner=[2.0, 4.5], nest=[NX, 0])
json.dump(lay, open(os.path.join(OUT, 'layout.json'), 'w'))
kw = dict(filepath=os.path.join(OUT, 'sets80.glb'), export_format='GLB', export_apply=True)
try: bpy.ops.export_scene.gltf(**kw, export_vertex_color='ACTIVE', export_all_vertex_colors=False)
except TypeError: bpy.ops.export_scene.gltf(**kw)
print('EXPORT_OK')
