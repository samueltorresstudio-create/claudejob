# b87_barco_detalle.py — MUCHO más detalle en el acorazado (petición del usuario, 15-12-2026: «bastantes más detalles al barco»).
# Se ejecuta en el Blender abierto después de mar87.py y b87_materiales.py. Coordenadas como mar87.py (three.js: y arriba; Obj.finish pasa a Blender).
import bpy, bmesh, math, random, os
from mathutils import Matrix, Vector
P = r"C:\Users\PC CASA\Documents\archivo raro\archivoraro_archivo\proyectos\87_bombas_rebote\blender"
exec(open(os.path.join(P, 'obj_base.py'), encoding='utf-8').read())
E = bpy.data.collections['E87']
for o in [o for o in E.objects if o.name.startswith('bqd_')]: bpy.data.objects.remove(o, do_unlink=True)
random.seed(870)

def MAT(name, col=None, rough=.5, metal=0., emit=None):
    m = bpy.data.materials.get(name)
    if m is None:
        m = bpy.data.materials.new(name); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']
        h = col.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        c = [((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c]
        bs.inputs['Base Color'].default_value = (*c, 1); bs.inputs['Roughness'].default_value = rough; bs.inputs['Metallic'].default_value = metal
        if emit: bs.inputs['Emission Color'].default_value = (*c, 1); bs.inputs['Emission Strength'].default_value = emit
    return m
M = {n: bpy.data.materials[n] for n in ('bq_gris', 'bq_gris2', 'bq_oscuro', 'bq_negro', 'bq_canon', 'bq_ventana', 'bq_bote', 'bq_lona', 'bq_madera', 'bq_cadena', 'bq_luz', 'bq_blanco', 'bq_casco', 'bq_rojo')}
M['bronce'] = MAT('bqd_bronce', '#a07a3a', .3, 1.)
M['salva'] = MAT('bqd_salvavidas', '#e8e2d4', .6); M['salvar'] = MAT('bqd_salvavidas_r', '#c8302a', .55)
M['balsa'] = MAT('bqd_balsa', '#c8a24a', .8)
M['camo1'] = MAT('bqd_camo_oscuro', '#4a5058', .6); M['camo2'] = MAT('bqd_camo_claro', '#a8b0b6', .6)
M['flagR'] = MAT('bqd_flag_rojo', '#c8302a', .9); M['flagY'] = MAT('bqd_flag_amar', '#f0c030', .9); M['flagB'] = MAT('bqd_flag_azul', '#2a4a8a', .9); M['flagW'] = MAT('bqd_flag_bl', '#f4f0e4', .9)
M['hidro'] = MAT('bqd_hidro', '#7c868c', .5, .2); M['lona_v'] = MAT('bqd_lona_verde', '#5a6046', .9)

L2, B2 = 75., 12.
def hb(x):
    u = x / L2
    if u > .55: q = (u - .55) / .45; return B2 * (1 - q ** 1.6) ** .9
    if u < -.6: q = (-u - .6) / .4; return B2 * (1 - .55 * q ** 2.2)
    return B2
def dk(x): u = x / L2; return 8.0 + 2.6 * max(0, u - .2) ** 2 * 4 + .6 * max(0, -u - .5) * 2
PROF = [(0, -8.0), (.55, -7.9), (.9, -7.1), (.98, -4), (1.0, 0), (1.04, .3), (1.08, 3), (1.12, 5.5)]
def side_u(v):   # factor de manga a la altura v (perfil del casco)
    for (u0, v0), (u1, v1) in zip(PROF[:-1], PROF[1:]):
        if v0 <= v <= v1: return u0 + (u1 - u0) * (v - v0) / (v1 - v0)
    return 1.14
def hull_z(x, v): return max(hb(x), .25) * side_u(v)

def OB(n, bev=0., smooth=False): o = Obj('bqd_' + n, smooth); o.bev = bev; return o
def fin(o):
    ob = o.finish(); E.objects.link(ob); bpy.context.scene.collection.objects.unlink(ob); return ob

# ---------------- CASCO: ojos de buey (2 filas), camuflaje de bandas, cinta de desmagnetización, escobenes, nombre-escudo en la proa
ojo = OB('ojos_buey')
for x in [i * 2.4 for i in range(-26, 27)]:
    if abs(x) > 62: continue
    for v in (4.4, 6.4):
        if v == 6.4 and abs(x) > 55: continue
        for sd in (-1, 1):
            z = sd * (hull_z(x, v) + .02)
            ojo.cyl((x, v, z), (x, v, z + sd * .08), .26, M['bronce'], seg=12)
            ojo.cyl((x, v, z + sd * .06), (x, v, z + sd * .1), .19, M['bq_ventana'], seg=12)
fin(ojo)
cam = OB('camuflaje')      # bandas de camuflaje partido en el costado (chapas pintadas, un poco separadas del casco)
for sd in (-1, 1):
    x = -66
    while x < 66:
        w = random.uniform(6, 14); m = M['camo1'] if random.random() < .55 else M['camo2']
        x0, x1 = x, min(66, x + w); sl = random.uniform(-.6, .6)
        pts = []
        for k in range(7):
            xx = x0 + (x1 - x0) * k / 6; pts.append(xx)
        vs_top, vs_bot = [], []
        for xx in pts:
            vt = 7.6 - (2.2 if random.random() < .3 else 0) + sl * (xx - x0) / max(w, 1)
            vb = .9
            vs_top.append((xx, min(vt, dk(xx) - .3), sd * (hull_z(xx, min(vt, dk(xx) - .3)) + .03)))
            vs_bot.append((xx, vb, sd * (hull_z(xx, vb) + .03)))
        a = [cam.bm.verts.new(p) for p in vs_bot]; b = [cam.bm.verts.new(p) for p in vs_top]
        for i in range(len(pts) - 1):
            f = cam.bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])); f.material_index = cam.mi(m)
        x = x1 + random.uniform(0, 3)
fin(cam)
dg = OB('desmagnetizacion')
for sd in (-1, 1):
    pts = [(x, 7.2, sd * (hull_z(x, 7.2) + .1)) for x in range(-66, 67, 3)]
    for p, q in zip(pts[:-1], pts[1:]): dg.cyl(p, q, .09, M['bq_oscuro'], seg=6)
    for x in range(-63, 64, 9): dg.box((x, 7.2, sd * (hull_z(x, 7.2) + .15)), (.15, .3, .2), M['bq_oscuro'])
    dg.cyl((67, 7.4, sd * (hull_z(67, 7.4) - .2)), (67, 7.4, sd * (hull_z(67, 7.4) + .3)), .9, M['bq_negro'], seg=14)     # escobén
    # escudo en la proa: disco dorado con águila estilizada (inventada)
    zc = sd * (hull_z(64, 6.5) + .05)
    dg.cyl((64, 6.5, zc), (64, 6.5, zc + sd * .12), 1.2, M['bronce'], seg=20)
    dg.cyl((64, 6.5, zc + sd * .1), (64, 6.5, zc + sd * .16), .85, M['bq_rojo'], seg=20)
fin(dg)

# ---------------- BARBETAS: las torres B y C estaban en el aire → cilindros blindados hasta la cubierta
bar = OB('barbetas', smooth=True)
for x, y0 in ((31, 11.2), (-32, 14.2), (44, dk(44)), (-48, dk(-48))):
    base = dk(x) - .1
    if y0 - base > .3: bar.cyl((x, base, 0), (x, y0 + .1, 0), 4.3, M['bq_gris'], seg=32)
    bar.cyl((x, y0 - .05, 0), (x, y0 + .25, 0), 4.6, M['bq_oscuro'], seg=32)          # anillo de rodadura
fin(bar)

# ---------------- TORRES: telémetro con «orejas», escotillas, periscopios, balsas en los techos, sacos de lona en los cañones, número pintado
tor = OB('torres_det', bev=.04)
for x, y0, rot, num in ((44, dk(44), 1, 'A'), (31, 11.2, 1, 'B'), (-32, 14.2, -1, 'C'), (-48, dk(-48), -1, 'D')):
    top = y0 + 3.5
    tor.box((x - 2.6 * rot, top + .45, 0), (1.3, .9, 11.0), M['bq_gris2'])                       # telémetro que asoma por los lados
    for sd in (-1, 1): tor.cyl((x - 2.6 * rot, top + .45, sd * 5.5), (x - 2.6 * rot, top + .45, sd * 5.9), .55, M['bq_oscuro'], seg=12)
    for sd in (-1, 1):
        tor.cyl((x + .5 * rot, top, sd * 2.3), (x + .5 * rot, top + .25, sd * 2.3), .55, M['bq_oscuro'], seg=12)            # escotillas
        tor.cyl((x + 1.8 * rot, top, sd * 1.0), (x + 1.8 * rot, top + .7, sd * 1.0), .14, M['bq_negro'], seg=8)              # periscopios
        tor.box((x + 1.8 * rot, top + .75, sd * 1.0), (.3, .22, .3), M['bq_negro'])
        tor.cyl((x + 4.0 * rot, y0 + 2.2, sd * 1.4), (x + 4.9 * rot, y0 + 2.25, sd * 1.4), .62, M['lona_v'], seg=12)         # sacos de lona
    # balsa Carley (aro amarillo con red) apoyada en el lateral
    for sd in (-1, 1):
        cx = x - .8 * rot; cz = sd * 4.75
        tor.box((cx, y0 + 2.2, cz), (3.0, 1.2, .3), M['balsa'])
        tor.box((cx, y0 + 2.2, cz + sd * .02), (2.4, .7, .32), M['bq_oscuro'])
    # pasamanos en el techo
    for sd in (-1, 1): tor.cyl((x - 3.8 * rot, top + .3, sd * 3.2), (x + 2.8 * rot, top + .3, sd * 3.2), .04, M['bq_gris2'], seg=4)
fin(tor)

# ---------------- SUPERESTRUCTURA: ventanas por pisos, puertas, escalas, barandillas en cada borde, ventiladores, aros salvavidas
SUP = [  # (x0, x1, y_suelo, y_techo, medio fondo)
    (-22, 30, 8.2, 11.4, 8.5), (-5, 25, 11.3, 14.3, 6.5), (11, 25, 14.2, 17.6, 5.0), (14.5, 23.5, 17.5, 20.1, 4.0), (-20, -8, 11.3, 14.3, 5.5)]
win = OB('ventanas')
for (x0, x1, ya, yb, hz) in SUP:
    yw = ya + (yb - ya) * .58
    n = int((x1 - x0) / 1.6)
    for i in range(n):
        x = x0 + .9 + i * (x1 - x0 - 1.8) / max(1, n - 1)
        for sd in (-1, 1):
            if (i % 7) == 3 and yb - ya > 3:   # puerta estanca con volante
                win.box((x, ya + 1.05, sd * (hz + .08)), (.95, 2.0, .1), M['bq_oscuro'])
                win.cyl((x, ya + 1.1, sd * (hz + .13)), (x, ya + 1.1, sd * (hz + .2)), .18, M['bq_gris2'], seg=8)
            else:
                win.cyl((x, yw, sd * (hz + .02)), (x, yw, sd * (hz + .1)), .27, M['bronce'], seg=10)
                win.cyl((x, yw, sd * (hz + .07)), (x, yw, sd * (hz + .12)), .2, M['bq_ventana'], seg=10)
fin(win)
rails = OB('barandillas')
def rail_rect(x0, x1, y, hz, step=1.4):
    pts = [(x0, y, -hz), (x1, y, -hz), (x1, y, hz), (x0, y, hz), (x0, y, -hz)]
    for p, q in zip(pts[:-1], pts[1:]):
        L = math.dist(p, q); n = max(1, int(L / step))
        rails.cyl((p[0], y + 1.0, p[2]), (q[0], y + 1.0, q[2]), .04, M['bq_gris2'], seg=4)
        rails.cyl((p[0], y + .5, p[2]), (q[0], y + .5, q[2]), .025, M['bq_gris2'], seg=4)
        for k in range(n + 1):
            u = k / n; c = (p[0] + (q[0] - p[0]) * u, y, p[2] + (q[2] - p[2]) * u)
            rails.cyl(c, (c[0], y + 1.0, c[2]), .03, M['bq_gris2'], seg=4)
for (x0, x1, ya, yb, hz) in SUP: rail_rect(x0 + .2, x1 - .2, yb, hz - .2)
fin(rails)
lad = OB('escalas')    # escalas inclinadas entre pisos (larguero + peldaños)
for (xa, ya, yb, z) in ((-21, 8.2, 11.4, 7.6), (-4, 11.3, 14.3, 5.6), (12, 14.2, 17.6, 4.2), (15, 17.5, 20.1, 3.4), (-21, 8.2, 11.4, -7.6), (-4, 11.3, 14.3, -5.6)):
    for dz in (-.4, .4):
        lad.cyl((xa - 2.2, ya, z + dz), (xa, yb, z + dz), .05, M['bq_gris2'], seg=4)
    for k in range(9):
        u = (k + .5) / 9; lad.cyl((xa - 2.2 + 2.2 * u, ya + (yb - ya) * u, z - .4), (xa - 2.2 + 2.2 * u, ya + (yb - ya) * u, z + .4), .03, M['bq_gris2'], seg=4)
fin(lad)
ven = OB('ventiladores', smooth=True)   # ventiladores de bocina, setas de ventilación y bitas
for (x, z) in ((-18, 9), (-18, -9), (-10, 9.5), (-10, -9.5), (34, 7), (34, -7), (52, 5.5), (52, -5.5), (-40, 7), (-40, -7), (-58, 6), (-58, -6)):
    y = dk(x)
    ven.cyl((x, y, z), (x, y + 1.6, z), .35, M['bq_gris2'], seg=12)
    ven.cyl((x, y + 1.6, z), (x + .45, y + 2.1, z), .35, M['bq_gris2'], seg=12, r1=.55)
    ven.cyl((x + .5, y + 2.1, z), (x + .6, y + 2.15, z), .5, M['bq_negro'], seg=12)
for x in range(-60, 61, 12):
    for sd in (-1, 1):
        z = sd * (hb(x) * 1.12 - 1.4); y = dk(x)
        if -24 < x < 32: continue
        ven.cyl((x, y, z), (x, y + .5, z), .22, M['bq_negro'], seg=10); ven.cyl((x + .7, y, z), (x + .7, y + .5, z), .22, M['bq_negro'], seg=10)   # bitas dobles
        ven.cyl((x + 3, y, z * .6), (x + 3, y + .35, z * .6), .45, M['bq_gris2'], seg=12, r1=.6)                                                # seta de ventilación
fin(ven)
aro = OB('salvavidas', smooth=True)
for x in range(-60, 63, 15):
    for sd in (-1, 1):
        z = sd * (max(hb(x), .25) * 1.12 + .02); y = dk(x) + .55
        for k in range(16):
            a0, a1 = k / 16 * 2 * math.pi, (k + 1) / 16 * 2 * math.pi
            aro.cyl((x + .38 * math.cos(a0), y + .38 * math.sin(a0), z), (x + .38 * math.cos(a1), y + .38 * math.sin(a1), z), .09, M['salvar'] if (k // 4) % 2 else M['salva'], seg=6)
fin(aro)

# ---------------- ANTIAÉREOS: montajes cuádruples con escudo y cañones de 20 mm en tinas por todas partes
aa = OB('antiaereos', bev=.03)
for (x, y, z) in ((-14, 14.3, 4), (-14, 14.3, -4), (24, 17.6, 3.5), (24, 17.6, -3.5), (6, 14.3, 5.5), (6, 14.3, -5.5), (-40, dk(-40), 9.5), (-40, dk(-40), -9.5), (38, dk(38), 9.5), (38, dk(38), -9.5)):
    aa.cyl((x, y, z), (x, y + 1.0, z), 1.3, M['bq_gris'], seg=16)           # tina
    aa.box((x, y + 1.4, z), (1.2, .8, 1.4), M['bq_oscuro'])
    aa.box((x + .5, y + 1.6, z), (.1, 1.0, 1.8), M['bq_gris2'])                # escudo
    for dz in (-.45, -.15, .15, .45): aa.cyl((x + .2, y + 1.6, z + dz), (x + 2.6, y + 2.2, z + dz), .05, M['bq_canon'], seg=6)
for x in range(-56, 60, 7):
    for sd in (-1, 1):
        if abs(x) in (0,) or -24 < x < 32 or abs(abs(x) - 44) < 6 or abs(abs(x) - 48) < 6 or abs(x - 31) < 6: continue
        z = sd * (max(hb(x), .25) * 1.12 - .9); y = dk(x)
        aa.cyl((x, y, z), (x, y + .9, z), .12, M['bq_oscuro'], seg=6)
        aa.box((x, y + 1.1, z), (.5, .5, .08), M['bq_gris2'])
        aa.cyl((x - .1, y + 1.0, z), (x + 1.4, y + 1.5, z), .04, M['bq_canon'], seg=5)
fin(aa)

# ---------------- REFLECTORES con plataforma y RADAR de colchón en el mástil, gallardetes y BANDERAS DE SEÑALES en las drizas
rf = OB('reflectores', smooth=True)
for (x, y, z) in ((-2, 22.0, 3.2), (-2, 22.0, -3.2), (26, 20.1, 2.6), (26, 20.1, -2.6)):
    rf.cyl((x, y - 2.5, z), (x, y, z), .12, M['bq_gris2'], seg=6)
    rf.cyl((x, y, z), (x, y + .12, z), 1.0, M['bq_gris'], seg=14)
    rf.cyl((x, y + .1, z), (x, y + 1.1, z), .55, M['bq_oscuro'], seg=14)
    rf.cyl((x + .35, y + .6, z), (x + .9, y + .6, z), .6, M['bq_oscuro'], seg=14)
    rf.cyl((x + .9, y + .6, z), (x + .95, y + .6, z), .52, M['bq_luz'], seg=14)
fin(rf)
rad = OB('radar')
rad.box((21, 37.4, 0), (.3, 2.6, 5.0), M['bq_oscuro'])                        # colchón
for k in range(9): rad.box((21.2, 36.2 + k * .3, 0), (.08, .05, 5.0), M['bq_gris2'])
for k in range(13): rad.box((21.2, 37.4, -2.4 + k * .4), (.08, 2.6, .05), M['bq_gris2'])
rad.cyl((21, 34.2, 0), (21, 36.0, 0), .15, M['bq_gris2'], seg=6)
fin(rad)
fl = OB('banderas_senales')
cols = [M['flagR'], M['flagY'], M['flagB'], M['flagW']]
for sd in (-1, 1):
    a, b = Vector((21, 42, sd * 4.4)), Vector((70, 12, 0))
    for k in range(1, 12):
        u = k / 12; p = a + (b - a) * u; p.y -= math.sin(u * math.pi) * 1.4
        fl.box((p.x, p.y - .55, p.z), (1.1, 1.0, .04), cols[(k + (sd > 0)) % 4], rz=-.35)
        fl.box((p.x + .15, p.y - .55, p.z + .03 * sd), (.4, 1.0, .04), cols[(k + 2) % 4], rz=-.35)
    a = Vector((21, 42, sd * 4.4)); b = Vector((-30, 18, 0))
    for k in range(1, 10):
        u = k / 10; p = a + (b - a) * u; p.y -= math.sin(u * math.pi) * 1.4
        fl.box((p.x, p.y - .55, p.z), (1.1, 1.0, .04), cols[(k + 1) % 4], rz=.35)
fin(fl)

# ---------------- GRÚA Y CATAPULTA con HIDROAVIÓN de reconocimiento (a popa, entre la superestructura y la torre C)
hy = OB('hidroavion', bev=.03, smooth=True)
HX, HY = -24.5, 14.3 + .2
hy.box((HX, HY + .2, 0), (12, .35, 1.2), M['bq_oscuro'])                      # catapulta
for k in range(6): hy.box((HX - 5 + k * 2, HY + .02, 0), (.15, .5, 1.4), M['bq_gris2'])
hy.cyl((HX + 1.8, HY + 1.5, 0), (HX - 3.4, HY + 1.6, 0), .45, M['hidro'], seg=12, r1=.15)   # fuselaje
hy.cyl((HX + 1.8, HY + 1.5, 0), (HX + 2.6, HY + 1.5, 0), .45, M['hidro'], seg=12, r1=.2)
hy.box((HX + .6, HY + 2.1, 0), (1.4, .1, 9.0), M['hidro'])                    # ala superior
hy.box((HX + .6, HY + 1.2, 0), (1.3, .1, 7.0), M['hidro'])                    # ala inferior
for sd in (-1, 1):
    hy.cyl((HX + .6, HY + 1.2, sd * 2.6), (HX + .6, HY + 2.1, sd * 3.0), .04, M['bq_negro'], seg=4)
    hy.cyl((HX + .6, HY + .55, sd * 1.6), (HX + .6, HY + 1.2, sd * 1.0), .04, M['bq_negro'], seg=4)
hy.cyl((HX + 1.6, HY + .5, 0), (HX - .8, HY + .5, 0), .35, M['hidro'], seg=10, r1=.15)       # flotador
hy.box((HX - 3.2, HY + 2.1, 0), (.7, .9, .06), M['hidro']); hy.box((HX - 3.2, HY + 1.6, 0), (.6, .06, 2.4), M['hidro'])
hy.box((HX + 2.75, HY + 1.5, 0), (.05, 2.0, .18), M['bq_negro'])               # hélice
crane = OB('grua', bev=.03)
for sd in (-1, 1):
    crane.cyl((-21, 14.3, sd * 5.0), (-21, 19.5, sd * 5.0), .35, M['bq_gris'], seg=10)
    crane.cyl((-21, 19.0, sd * 5.0), (-27, 22.5, sd * 1.5), .18, M['bq_gris2'], seg=8)
    crane.cyl((-27, 22.5, sd * 1.5), (-27, 17.0, sd * .2), .02, M['bq_cadena'], seg=3)
fin(hy); fin(crane)

# ---------------- CHIMENEA: rejilla, tubo de vapor, sirenas; cubierta: escotillas, cabrestantes, carretes de cabo y botes con lona
fd = OB('chimenea_det')
for k in range(9): fd.box((-.7, 27.75, -2.0 + k * .5), (7.0, .1, .08), M['bq_negro'])
fd.cyl((4.5, 14, 2.4), (4.5, 28.5, 2.4), .3, M['bq_gris2'], seg=8)          # tubo de vapor
fd.cyl((4.5, 28.5, 2.4), (4.5, 29.2, 2.4), .45, M['bq_oscuro'], seg=8)
for sd in (-1, 1): fd.cyl((5.2, 26.5, sd * 1.5), (6.2, 26.6, sd * 1.5), .25, M['bronce'], seg=8, r1=.4)   # sirenas
for k in range(5): fd.cyl((-4 + k * 2.2, 18 + k * 2, 2.65), (-4 + k * 2.2, 18 + k * 2, 2.8), .08, M['bq_gris2'], seg=4)   # peldaños de la chimenea
fin(fd)
dd = OB('cubierta_det', bev=.03)
for (x, z, w, d) in ((40, 0, 2.4, 2.0), (-42, 3, 2.0, 2.0), (-42, -3, 2.0, 2.0), (36, 7, 1.4, 1.4), (-60, 0, 2.6, 1.8)):
    y = dk(x); dd.box((x, y + .2, z), (w, .4, d), M['bq_gris2']); dd.box((x, y + .42, z), (w - .3, .06, d - .3), M['bq_oscuro'])
for (x, z) in ((-64, 2.5), (-64, -2.5), (-50, 5), (48, 7.5), (48, -7.5)):
    y = dk(x); dd.cyl((x, y, z - .6), (x, y, z + .6), .45, M['bq_madera'], seg=14); dd.cyl((x, y + .45, z - .7), (x, y + .45, z + .7), .05, M['bq_negro'], seg=6)
    dd.box((x, y + .1, z), (1.4, .2, 1.6), M['bq_oscuro'])
fin(dd)
fum = OB('caja_municion')
for x in range(-56, 58, 5):
    for sd in (-1, 1):
        if -24 < x < 32: continue
        y = dk(x); z = sd * (max(hb(x), .25) * 1.12 - 2.6)
        if random.random() < .5: fum.box((x + 1.5, y + .35, z), (1.2, .7, .7), M['bq_oscuro'])
fin(fum)
result = {'ok': len([o for o in E.objects if o.name.startswith('bqd_')])}
