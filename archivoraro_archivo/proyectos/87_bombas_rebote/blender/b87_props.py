# b87_props.py — objetos de atrezo de cada plano (17-12-2026). Lo ejecuta b87_montaje.montar() con sus mismas variables
# (E, SC, PL, TT, F, NF, key_hide, sprite_seq, sombra_contacto, BPOS, bomba_reb_pos). Repetible: borra todo lo 'px_' antes.
#  · S09: el marinero en su balsa levanta un trozo de la red de acero llena de torpedos enredados «como sardinas»
#  · S10: tres bombas caen desde arriba y se hunden con su salpicadura (las redes y el blindaje de arriba las paran)
#  · S11: la taza 3D sale de la mano del capitán y cae por la borda dando vueltas
#  · S14: el capitán en el agua, con la taza boca abajo en la gorra y un aro de espuma
#  · S07: flecha amarilla de giro hacia atrás alrededor de la bomba congelada
#  · barco: más detalle en cubierta (sombrilla del desayuno, cajas, rollos de cabo, bote salvavidas, antiaéreo con sacos,
#    reflector, banderas) y botalones de la red antitorpedos
import bpy, bmesh, math
from mathutils import Vector, Euler, Matrix

for o in [o for o in bpy.data.objects if o.name.startswith('px_')]: bpy.data.objects.remove(o, do_unlink=True)
C = E

def mat(n, col, rough=.6, metal=0., emit=0.):
    m = bpy.data.materials.get('px_' + n) or bpy.data.materials.new('px_' + n); m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    return m

def obj(n, me, m=None, loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1), parent=None):
    o = bpy.data.objects.new('px_' + n, me); C.objects.link(o)
    if m: me.materials.append(m) if not me.materials else None
    o.location, o.rotation_euler, o.scale = loc, rot, sc
    if parent: o.parent = parent
    return o

def prim(kind, n, m, loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1), parent=None, **kw):
    bm = bmesh.new()
    if kind == 'cyl': bmesh.ops.create_cone(bm, cap_ends=True, segments=kw.get('seg', 20), radius1=kw.get('r', 1), radius2=kw.get('r2', kw.get('r', 1)), depth=kw.get('d', 1))
    elif kind == 'cube': bmesh.ops.create_cube(bm, size=1)
    elif kind == 'sph': bmesh.ops.create_uvsphere(bm, u_segments=kw.get('seg', 20), v_segments=kw.get('seg', 20) // 2, radius=kw.get('r', 1))
    elif kind == 'tor':
        R, r, seg, a0, a1 = kw['R'], kw['r'], kw.get('seg', 32), kw.get('a0', 0), kw.get('a1', 2 * math.pi)
        ring = []
        for i in range(seg + 1):
            a = a0 + (a1 - a0) * i / seg; c = Vector((R * math.cos(a), R * math.sin(a), 0)); rad = Vector((math.cos(a), math.sin(a), 0))
            ring.append([bm.verts.new(c + rad * r * math.cos(b) + Vector((0, 0, r * math.sin(b)))) for b in [2 * math.pi * j / 10 for j in range(10)]])
        for i in range(seg):
            for j in range(10): bm.faces.new((ring[i][j], ring[i][(j + 1) % 10], ring[i + 1][(j + 1) % 10], ring[i + 1][j]))
    for f in bm.faces: f.smooth = True
    me = bpy.data.meshes.new('px_' + n); bm.to_mesh(me); bm.free()
    o = obj(n, me, None, loc, rot, sc, parent); me.materials.append(m)
    return o

def ventana(objs, *planos, pad=3):
    w = [(PL[p]['f0'] - pad, PL[p]['f1'] + pad) for p in planos]
    for o in objs: key_hide(o, w); key_hide(o, w, 'hide_viewport')

ACERO = mat('acero', (.16, .17, .19), .45, .8); GRIS = mat('gris_torp', (.42, .46, .44), .4, .6); ROJO = mat('rojo', (.75, .1, .08), .5)
BLANCO = mat('blanco', (.95, .95, .93), .25); AMAR = mat('amarillo', (1, .78, .1), .4, 0, .5); MADERA = mat('madera', (.48, .3, .16), .8)
CABO = mat('cabo', (.78, .66, .44), .9); VERDEM = mat('verde_mil', (.24, .3, .18), .7); LONA = mat('lona', (.86, .82, .7), .9)
ESPUMA = mat('espuma', (1, 1, 1), .5, 0, .3); CAFE = mat('cafe', (.25, .12, .05), .2); AZULT = mat('azul_taza', (.23, .42, .72), .3)
GRIS_B = mat('gris_barco', (.55, .58, .62), .6, .3)
TICK = 2

def wob(o, planos, amp=(.05, .05, .05), fr=1.3, base=None, rot=(0, 0, 0)):
    """balanceo suave (agua/viento) dentro de los planos: claves cada 2 fotogramas."""
    b = Vector(base or o.location); br = Vector(o.rotation_euler)
    for p in planos:
        for f in range(PL[p]['f0'] - 3, PL[p]['f1'] + 4, TICK):
            t = (f - 1) / 24
            o.location = b + Vector((amp[0] * math.sin(t * fr * 2.1), amp[1] * math.sin(t * fr * 1.7 + 1), amp[2] * math.sin(t * fr * 2.9 + 2)))
            o.rotation_euler = br + Vector(rot) * math.sin(t * fr * 2.3)
            o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)

# ------------------------------------------------------------------ S09 · red levantada con torpedos + marinero en balsa
def torpedo(n, loc, rot, s=1.0):
    root = bpy.data.objects.new('px_' + n, None); C.objects.link(root); root.location = loc; root.rotation_euler = rot; root.scale = (s, s, s)
    body = prim('cyl', n + '_c', GRIS, (0, 0, 0), (0, math.pi / 2, 0), r=.22, d=2.3, parent=root)
    prim('sph', n + '_n', GRIS, (1.15, 0, 0), sc=(.42, .22, .22), r=1, parent=root)
    prim('cyl', n + '_band', ROJO, (.75, 0, 0), (0, math.pi / 2, 0), r=.225, d=.16, parent=root)
    prim('cyl', n + '_t', GRIS, (-1.35, 0, 0), (0, -math.pi / 2, 0), r=.22, r2=.06, d=.45, parent=root)
    for k in range(4):
        a = k * math.pi / 2
        prim('cube', n + '_f%d' % k, ACERO, (-1.45, .16 * math.cos(a), .16 * math.sin(a)), (a, 0, 0), (.22, .02, .3), parent=root)
    prim('cyl', n + '_h', ACERO, (-1.62, 0, 0), (0, math.pi / 2, 0), r=.18, d=.05, parent=root)
    return root

def red_s09():
    # 18-12 (el usuario: «esa jaula con misiles, ¿qué es?»): una RED DE VERDAD izada por la pluma de la balsa: paño de malla
    # de cable que cuelga de un cabo con flotadores y forma una bolsa donde se han quedado enredados los torpedos.
    sp = Vector((13.6, -40.6, .55))
    W, Hh, NU, NV = 4.6, 3.3, 34, 22; top = 3.55
    bm = bmesh.new(); vs = []
    for jv in range(NV + 1):
        v = jv / NV; row = []
        for iu in range(NU + 1):
            u = iu / NU; s = math.sin(math.pi * u)
            x = sp.x + (u - .5) * W * (1 - .38 * v * v)                     # abajo se cierra: bolsa
            y = sp.y - 1.15 * s * math.sin(math.pi * min(1, v * 1.15)) - .15 * v   # la bolsa se hincha hacia la cámara con el peso
            z = top - v * Hh * (.55 + .45 * s) + .25 * (1 - s) * v             # cuelga más en el centro
            row.append(bm.verts.new((x, y, z)))
        vs.append(row)
    for jv in range(NV):
        for iu in range(NU): bm.faces.new((vs[jv][iu], vs[jv][iu + 1], vs[jv + 1][iu + 1], vs[jv + 1][iu]))
    me = bpy.data.meshes.new('px_red'); bm.to_mesh(me); bm.free()
    CABLE = mat('cable_red', (.1, .11, .12), .5, .6)
    red = obj('red', me, CABLE); wf = red.modifiers.new('wf', 'WIREFRAME'); wf.thickness = .028; wf.use_even_offset = True
    # cabo de arriba con flotadores de corcho, y los dos vientos que lo cuelgan de la punta de la pluma
    prim('cyl', 'red_cabo_sup', CABO, (sp.x, sp.y, top + .02), (0, math.pi / 2, 0), r=.035, d=W + .3)
    CORCHO = mat('corcho', (.95, .45, .08), .6)
    for k in range(7):
        prim('cyl', 'red_flot%d' % k, CORCHO, (sp.x - W / 2 + .3 + k * (W - .6) / 6, sp.y, top + .02), (0, math.pi / 2, 0), r=.12, d=.26, seg=14)
    pt = Vector((14.25, -40.85, 5.1))
    for k, dx in enumerate((-W / 2 + .1, W / 2 - .1)):
        a = Vector((sp.x + dx, sp.y, top)); d = pt - a
        prim('cyl', 'red_viento%d' % k, CABO, tuple((a + pt) / 2), Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler(), r=.025, d=d.length)
    # el paño sigue bajo el agua a los dos lados (la barrera entera), con su línea de flotadores en superficie
    for k, dx in enumerate((-8.5, 8.5)):
        bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=40, y_segments=8, size=1)
        me = bpy.data.meshes.new('px_pano%d' % k); bm.to_mesh(me); bm.free()
        pn = obj('pano%d' % k, me, CABLE, (sp.x + dx, sp.y, -1.0), (math.pi / 2, 0, 0), (6.2, 1.1, 1)); w = pn.modifiers.new('wf', 'WIREFRAME'); w.thickness = .03
        for f in range(9): prim('cyl', 'pano_flot%d_%d' % (k, f), CORCHO, (sp.x + dx - 5.6 + f * 1.4, sp.y, .06), (0, math.pi / 2, 0), r=.13, d=.3, seg=12)
    # balsa y pluma: poste, brazo hasta encima de la red, polea y cabo de izar
    balsa = prim('cube', 'balsa', MADERA, (17.2, -42.0, .12), sc=(2.6, 2.0, .26))
    for k in range(5): prim('cyl', 'balsa_t%d' % k, MADERA, (17.2 - 1.05 + k * .52, -42.0, .02), (math.pi / 2, 0, 0), r=.2, d=2.1)
    base = Vector((16.4, -41.3, .25)); prim('cyl', 'poste', MADERA, (base.x, base.y, 2.75), r=.1, d=5.0)
    d = pt - Vector((base.x, base.y, 5.1)); prim('cyl', 'brazo', MADERA, tuple((pt + Vector((base.x, base.y, 5.1))) / 2), Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler(), r=.08, d=d.length + .3)
    prim('tor', 'polea', ACERO, tuple(pt + Vector((0, 0, -.12))), (math.pi / 2, 0, .3), R=.12, r=.035, seg=16)
    d = Vector((base.x + .1, base.y - .1, 1.0)) - pt; prim('cyl', 'cabo_red', CABO, tuple((pt + Vector((base.x + .1, base.y - .1, 1.0))) / 2), Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler(), r=.025, d=d.length)
    # gotas que caen de la red al agua (en bucle durante el plano)
    GOT = mat('gota_red', (.85, .93, 1.0), .1, 0, .2); f0, f1 = PL['S09_redes']['f0'], PL['S09_redes']['f1']
    for k in range(14):
        u = .1 + .8 * ((k * .37) % 1); x = sp.x + (u - .5) * W * .7; y = sp.y - 1.0 * math.sin(math.pi * u); z0 = top - Hh * (.55 + .45 * math.sin(math.pi * u)) + .2
        g = prim('sph', 'red_gota%d' % k, GOT, (x, y, z0), r=.035, seg=6)
        per = 14 + k % 5; off = (k * 5) % per
        for f in range(f0 - 3, f1 + 4):
            ph = ((f + off) % per) / per; g.location = (x, y, z0 - (z0 + .1) * ph * ph); g.keyframe_insert('location', frame=f)
        ventana([g], 'S09_redes')
    # torpedos enredados dentro de la bolsa (cruzados, como sardinas)
    torps = [torpedo('torp%d' % i, (sp.x + dx, sp.y + dy, dz), r, .62) for i, (dx, dy, dz, r) in enumerate((
        (-.45, -.85, 1.75, (0, .3, .35)), (.4, -1.0, 1.5, (0, -.4, -.25)), (.0, -.75, 1.15, (.2, .1, 1.6)), (.55, -.8, 2.2, (0, .6, .9)), (-.6, -.7, 2.35, (0, -.2, -.6))))]
    grupo = [o for o in bpy.data.objects if o.name.startswith(('px_red', 'px_pano', 'px_balsa', 'px_poste', 'px_brazo', 'px_polea', 'px_cabo_red')) and not o.name.startswith('px_red_gota')]
    for t in torps: grupo += [t] + list(t.children)
    ventana(grupo, 'S09_redes')
    wob(red, ['S09_redes'], (.02, .02, .05), 1.6, rot=(0, .015, .01))
    for i, t in enumerate(torps):           # coletean como sardinas en la red
        wob(t, ['S09_redes'], (.03, .03, .05), 2.4 + i * .3, rot=(.08, .06, .12))
    wob(balsa, ['S09_redes'], (0, 0, .04), 1.2, rot=(.02, .03, 0))
    # marinero en la balsa
    mr = sprite_seq('mr_balsa', 'mr', 1.8, (17.6, -42.4, .25), cam=bpy.data.objects['cam87'])
    ventana([mr], 'S09_redes'); s = sombra_contacto(mr, .45); ventana([s], 'S09_redes')
    # espuma alrededor de la red
    anillo = prim('tor', 'espuma_red', ESPUMA, (sp.x, sp.y - .6, .04), sc=(1.1, .5, .2), R=2.2, r=.12, seg=40)
    ventana([anillo], 'S09_redes'); return grupo

# ------------------------------------------------------------------ S10 · bombas que caen desde arriba
def bombas_s10():
    out = []
    for i, (x, y, t) in enumerate(((33.0, -42.0, 38.85), (37.5, -46.0, 39.45), (30.0, -48.0, 40.1))):
        b = bpy.data.objects.new('px_bcae%d' % i, None); C.objects.link(b); b.scale = (2.6, 2.6, 2.6)
        prim('cyl', 'bcae%d_c' % i, VERDEM, (0, 0, 0), r=.25, d=1.2, parent=b)
        prim('sph', 'bcae%d_n' % i, VERDEM, (0, 0, -.6), sc=(.25, .25, .38), parent=b)
        for k in range(4): prim('cube', 'bcae%d_f%d' % (i, k), ACERO, (.18 * math.cos(k * math.pi / 2), .18 * math.sin(k * math.pi / 2), .75), (0, 0, k * math.pi / 2), (.03, .32, .3), parent=b)
        f1 = F(t); f0 = f1 - 16
        for f, z in ((f0, 30), (f1, 0), (f1 + 6, -6)):
            b.location = (x, y, z); b.rotation_euler = (0, .12, 0); b.scale = (2.6, 2.6, 2.6); b.keyframe_insert('location', frame=f); b.keyframe_insert('rotation_euler', frame=f)
        for fc in [fc for a in acciones(b) for fc in fcurves(a)]:
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        # salpicadura: corona blanca que crece y se cae
        # salpicadura de dibujo: columna de agua que sube y se deshace + gotas gordas que salen en corona (antes parecía una pantalla de lámpara)
        sp = prim('sph', 'bspl%d' % i, ESPUMA, (x, y, 0), sc=(.01, .01, .01), seg=16)
        for f, (sx, sz) in ((f1 - 1, (.01, .01)), (f1 + 3, (1.1, 3.2)), (f1 + 9, (1.3, 5.0)), (f1 + 16, (1.6, 2.0)), (f1 + 22, (.01, .01))):
            sp.scale = (sx, sx, sz); sp.location = (x, y, sz * .5); sp.keyframe_insert('scale', frame=f); sp.keyframe_insert('location', frame=f)
        gotas = []
        for k in range(9):
            a = k * 2 * math.pi / 9; g = prim('sph', 'bgota%d_%d' % (i, k), ESPUMA, (x, y, 0), sc=(.01, .01, .01), seg=10)
            for j in range(0, 21, 2):
                u = j / 24.0; r = 1.0 + 7.5 * u; z = 8.5 * u - 4.9 * u * u * 2.2; s = .55 if 0 < j < 20 else .01
                g.location = (x + r * math.cos(a), y + r * math.sin(a), max(0, z)); g.scale = (s, s, s * 1.3)
                g.keyframe_insert('location', frame=f1 + j); g.keyframe_insert('scale', frame=f1 + j)
            g.scale = (.01, .01, .01); g.keyframe_insert('scale', frame=f1 - 1); gotas.append(g)
        anillo = prim('tor', 'banillo%d' % i, ESPUMA, (x, y, .05), sc=(.01, .01, .3), R=1.0, r=.18, seg=30)
        for f, s in ((f1, .01), (f1 + 4, 2.0), (f1 + 24, 5.0), (f1 + 30, .01)):
            anillo.scale = (s, s, .3); anillo.keyframe_insert('scale', frame=f)
        out += [b, sp, anillo] + gotas + list(b.children)
    ventana(out, 'S10_bombas')

# ------------------------------------------------------------------ taza 3D (S11 cae por la borda · S14 en la gorra)
def taza(n):
    root = bpy.data.objects.new('px_' + n, None); C.objects.link(root)
    prim('cyl', n + '_c', BLANCO, (0, 0, .055), r=.055, r2=.045, d=.11, parent=root)
    prim('cyl', n + '_f', AZULT, (0, 0, .075), r=.0565, d=.018, parent=root)
    prim('cyl', n + '_cafe', CAFE, (0, 0, .106), r=.05, d=.004, parent=root)
    prim('tor', n + '_asa', BLANCO, (.068, 0, .058), (math.pi / 2, 0, 0), R=.028, r=.008, seg=16, a0=-1.7, a1=1.7)
    bpy.data.objects['px_' + n + '_asa'].parent = root
    prim('cyl', n + '_p', BLANCO, (0, 0, .004), r=.09, r2=.08, d=.008, parent=root)
    return root

def taza_s11():
    t = taza('taza_cae'); t.scale = (1.6, 1.6, 1.6)
    f0 = F(TT['taza']); start = Vector((43.46, -11.95, 10.42))
    for i, f in enumerate(range(f0, f0 + 41, 2)):
        u = (f - f0) / 24.0; z = start.z + 4.2 * u - 0.5 * 9.8 * u * u
        t.location = (start.x - .35 * u, start.y - 1.3 * u, max(-.3, z)); t.rotation_euler = (-7 * u, 4.5 * u, 1.5 * u)
        t.keyframe_insert('location', frame=f); t.keyframe_insert('rotation_euler', frame=f)
    key_hide(t, [(f0, PL['S11_rebotes']['f1'] + 3)]); key_hide(t, [(f0, PL['S11_rebotes']['f1'] + 3)], 'hide_viewport')
    for c in t.children: key_hide(c, [(f0, PL['S11_rebotes']['f1'] + 3)])

def agua_s14():
    t = taza('taza_gorra'); t.scale = (3.2, 3.2, 3.2); t.location = (40.08, -20.72, 1.1); t.rotation_euler = (math.pi, 0, .3)
    wob(t, ['S14_agua'], (.012, .0, .02), 2.2, base=t.location, rot=(.12, .1, 0))
    anillo = prim('tor', 'espuma_cap', ESPUMA, (40.0, -20.5, .03), sc=(1, .8, .25), R=.85, r=.12, seg=36)
    for f in range(PL['S14_agua']['f0'] - 3, PL['S14_agua']['f1'] + 4, 4):
        s = 1 + .12 * math.sin(f * .5); anillo.scale = (s, s * .8, .25); anillo.keyframe_insert('scale', frame=f)
    gotas = [prim('sph', 'gota_agua%d' % k, ESPUMA, (40 + .9 * math.cos(k * 1.3), -20.5 + .7 * math.sin(k * 1.3), .08), sc=(.09, .09, .06)) for k in range(6)]
    objs = [t, anillo] + gotas + list(t.children)
    ventana(objs, 'S14_agua')

# ------------------------------------------------------------------ S07 · flecha de giro hacia atrás alrededor de la bomba
def flecha_s07():
    root = bpy.data.objects.new('px_flecha', None); C.objects.link(root)
    arc = prim('tor', 'flecha_arco', AMAR, (0, 0, 0), (0, math.pi / 2, 0), R=1.25, r=.09, seg=40, a0=.3, a1=2 * math.pi - .6, parent=root)
    a = 2 * math.pi - .6; tip = Vector((0, 1.25 * math.sin(a), 1.25 * math.cos(a)))
    cono = prim('cyl', 'flecha_punta', AMAR, (0, 1.25 * math.sin(a), 1.25 * math.cos(a)), (a + math.pi, 0, 0), r=.22, r2=0, d=.45, parent=root)
    for f in range(PL['S07_veras']['f0'] - 3, PL['S07_veras']['f1'] + 4, 2):
        c = BPOS.get(f) or BPOS.setdefault(f, bomba_reb_pos(f))
        root.location = c; root.rotation_euler = (-(f - PL['S07_veras']['f0']) * .09, 0, 0)
        s = min(1, max(.01, (f - PL['S07_veras']['f0'] - 12) / 8)); root.scale = (s, s, s)
        root.keyframe_insert('location', frame=f); root.keyframe_insert('rotation_euler', frame=f); root.keyframe_insert('scale', frame=f)
    ventana([root, arc, cono], 'S07_veras')

# ------------------------------------------------------------------ barco · más detalle en cubierta + botalones de la red
DECK = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(('bq_', 'bqd_')) and not o.hide_render and o.name != 'bq_desayuno']
def deck_z(x, y, z0=60.0):
    """altura real de la cubierta en (x, y): rayo hacia abajo contra las piezas del barco (obj.ray_cast, nunca scene.ray_cast)."""
    best = None
    for o in DECK:
        mi = o.matrix_world.inverted(); a = mi @ Vector((x, y, z0)); d = (mi.to_3x3() @ Vector((0, 0, -1))).normalized()
        ok, p, n, i = o.ray_cast(a, d)
        if ok:
            z = (o.matrix_world @ p).z
            if best is None or z > best: best = z
    return best if best is not None else 9.58 + (x - 44) * .115

def desayuno87(B):
    zc = 10.81; TX, TY = 54.0, -4.0
    MAD = mat('madera_mueble', (.36, .17, .07), .45); MANTEL = mat('mantel', (.97, .96, .92), .7); AZUL = mat('azul_mantel', (.12, .3, .7), .5)
    LONA_R = mat('lona_silla', (.75, .08, .06), .8); LONA_B = mat('lona_silla_b', (.95, .93, .88), .8); PLATA = mat('plata', (.85, .85, .87), .2, 1.0)
    PORC = mat('porcelana', (.98, .98, .97), .15); ORO = mat('dorado', (.95, .7, .15), .3, 1.0); CRUA = mat('cruasan', (.85, .5, .15), .6); PAPEL = mat('papel', (.9, .88, .82), .9)
    # mesa redonda de café: pie torneado, tres patas curvas, tablero y mantel con cenefa azul
    prim('cyl', 'mesa_pie', MAD, (TX, TY, zc + .38), r=.04, d=.72, parent=B)
    for zz, rr in ((zc + .1, .07), (zc + .4, .06), (zc + .68, .055)): prim('sph', 'mesa_bola%d' % int(zz * 100), MAD, (TX, TY, zz), sc=(1, 1, .7), r=rr, parent=B)
    for k in range(3):
        a = k * 2.094 + .3
        prim('cube', 'mesa_pata%d' % k, MAD, (TX + .17 * math.cos(a), TY + .17 * math.sin(a), zc + .05), (0, .35, a), (.36, .05, .05), parent=B)
    prim('cyl', 'mesa_tablero', MAD, (TX, TY, zc + .74), r=.5, d=.04, seg=40, parent=B)
    prim('cyl', 'mantel', MANTEL, (TX, TY, zc + .67), r=.52, r2=.57, d=.16, seg=40, parent=B)          # cae por los lados
    prim('cyl', 'mantel_top', MANTEL, (TX, TY, zc + .765), r=.53, d=.01, seg=40, parent=B)
    prim('tor', 'mantel_cenefa', AZUL, (TX, TY, zc + .6), R=.565, r=.012, seg=48, parent=B)
    zt = zc + .775
    # taza con plato (azul y oro como la de la mano), cafetera de plata, cruasán, azucarero, periódico y un jarroncito
    prim('cyl', 'plato', PORC, (TX - .15, TY + .15, zt + .005), r=.1, r2=.08, d=.015, seg=24, parent=B)
    prim('cyl', 'taza', PORC, (TX - .15, TY + .15, zt + .05), r=.05, r2=.04, d=.08, seg=20, parent=B)
    prim('tor', 'taza_asa', PORC, (TX - .2, TY + .15, zt + .05), (math.pi / 2, 0, 0), R=.025, r=.007, seg=12, parent=B)
    prim('tor', 'taza_oro', ORO, (TX - .15, TY + .15, zt + .088), R=.05, r=.004, seg=20, parent=B)
    prim('cyl', 'cafetera_cuerpo', PLATA, (TX + .2, TY + .1, zt + .1), r=.07, r2=.05, d=.2, seg=20, parent=B)
    prim('sph', 'cafetera_tapa', PLATA, (TX + .2, TY + .1, zt + .21), sc=(1, 1, .5), r=.05, parent=B)
    prim('sph', 'cafetera_pomo', ORO, (TX + .2, TY + .1, zt + .245), r=.015, parent=B)
    prim('cyl', 'cafetera_pico', PLATA, (TX + .27, TY + .07, zt + .13), (0, .9, -.4), r=.018, r2=.008, d=.12, parent=B)
    prim('tor', 'cafetera_asa', PLATA, (TX + .13, TY + .13, zt + .11), (math.pi / 2, 0, -.4), R=.045, r=.009, seg=14, parent=B)
    prim('cyl', 'plato2', PORC, (TX + .12, TY - .2, zt + .005), r=.12, r2=.1, d=.015, seg=24, parent=B)
    prim('tor', 'cruasan', CRUA, (TX + .12, TY - .2, zt + .035), (0, 0, .5), sc=(1, .7, 1), R=.055, r=.028, seg=16, a0=.4, a1=2 * math.pi - .4, parent=B)
    prim('cyl', 'azucarero', PORC, (TX - .02, TY - .05, zt + .035), r=.035, d=.07, seg=16, parent=B)
    prim('sph', 'azucarero_tapa', PORC, (TX - .02, TY - .05, zt + .075), sc=(1, 1, .5), r=.035, parent=B)
    prim('cube', 'periodico', PAPEL, (TX - .22, TY - .22, zt + .01), (0, 0, .35), (.3, .22, .02), parent=B)
    prim('cube', 'periodico_tit', mat('tinta', (.1, .1, .1), .9), (TX - .22, TY - .22, zt + .021), (0, 0, .35), (.22, .04, .002), parent=B)
    prim('cyl', 'jarron', mat('jarron', (.2, .5, .75), .2), (TX + .02, TY + .3, zt + .06), r=.025, r2=.018, d=.12, seg=12, parent=B)
    for k in range(3): prim('sph', 'flor%d' % k, mat('flor_r', (.95, .2, .3), .5), (TX + .02 + .02 * math.cos(k * 2.1), TY + .3 + .02 * math.sin(k * 2.1), zt + .16 + .01 * k), r=.022, parent=B)
    # silla de cubierta (de director): armazón de madera, asiento y respaldo de lona a rayas rojas y blancas
    SX, SY = 53.05, -4.1
    for k, (dx, dy) in enumerate(((-.22, -.24), (.22, -.24), (-.22, .24), (.22, .24))):
        prim('cyl', 'silla_pata%d' % k, MAD, (SX + dx, SY + dy, zc + .25), (dy * .5, -dx * .3, 0), r=.025, d=.52, parent=B)
    for k, dy in enumerate((-.24, .24)):
        prim('cube', 'silla_brazo%d' % k, MAD, (SX, SY + dy, zc + .66), sc=(.5, .05, .04), parent=B)
        prim('cyl', 'silla_poste%d' % k, MAD, (SX - .22, SY + dy, zc + .75), (0, -.15, 0), r=.025, d=.6, parent=B)
    for k in range(5):
        prim('cube', 'silla_asiento%d' % k, LONA_R if k % 2 == 0 else LONA_B, (SX - .2 + k * .1, SY, zc + .5), sc=(.1, .48, .02), parent=B)
        prim('cube', 'silla_respaldo%d' % k, LONA_R if k % 2 == 0 else LONA_B, (SX - .25, SY, zc + .78 + (k - 2) * .05), (0, -.15, 0), sc=(.02, .48, .05), parent=B)
    # sombrilla: mástil blanco en su pie, ocho gajos rojos y blancos con caída, varillas, faldón festoneado y remate
    PX, PY, PZ = 52.3, -2.2, 13.45
    prim('cyl', 'somb_pie', mat('pie_somb', (.25, .25, .27), .4, .7), (PX, PY, zc + .06), r=.25, r2=.2, d=.12, seg=24, parent=B)
    prim('cyl', 'somb_palo', BLANCO, (PX, PY, (zc + PZ) / 2), r=.03, d=PZ - zc + .2, parent=B)
    bm = bmesh.new(); N = 8; R_ = 1.65; ap = bm.verts.new((0, 0, .5)); rim = []
    for k in range(N * 4):
        a = 2 * math.pi * k / (N * 4); ph = (k % 4) / 4.0; sag = math.sin(math.pi * ph)
        rim.append(bm.verts.new(((R_ - .08 * sag) * math.cos(a), (R_ - .08 * sag) * math.sin(a), .04 * sag)))
    mid = []
    for k in range(N * 4):
        a = 2 * math.pi * k / (N * 4); ph = (k % 4) / 4.0; sag = math.sin(math.pi * ph)
        mid.append(bm.verts.new((.55 * R_ * math.cos(a), .55 * R_ * math.sin(a), .34 - .03 * sag)))
    for k in range(N * 4):
        k2 = (k + 1) % (N * 4); pan = (k // 4) % 2
        f = bm.faces.new((ap, mid[k], mid[k2])); f.material_index = pan
        f = bm.faces.new((mid[k], rim[k], rim[k2], mid[k2])); f.material_index = pan
    val = [bm.verts.new((v.co.x * 1.0, v.co.y * 1.0, v.co.z - .14 - .05 * math.sin(math.pi * ((k % 2) / 2.0 + .5)))) for k, v in enumerate(rim)]
    for k in range(N * 4):
        k2 = (k + 1) % (N * 4); f = bm.faces.new((rim[k], val[k], val[k2], rim[k2])); f.material_index = (k // 4) % 2
    me = bpy.data.meshes.new('px_somb_lona'); bm.to_mesh(me); bm.free(); me.materials.append(ROJO); me.materials.append(BLANCO)
    for pg in me.polygons: pg.use_smooth = True
    obj('somb_lona', me, None, (PX, PY, PZ), parent=B)
    for k in range(N):
        a = 2 * math.pi * k / N; tip = Vector((PX + R_ * .98 * math.cos(a), PY + R_ * .98 * math.sin(a), PZ - .02)); top_ = Vector((PX, PY, PZ + .46)); d = tip - top_
        prim('cyl', 'somb_varilla%d' % k, BLANCO, tuple((tip + top_) / 2), Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler(), r=.012, d=d.length, parent=B)
        prim('sph', 'somb_punta%d' % k, BLANCO, tuple(tip), r=.025, parent=B)
    prim('sph', 'somb_remate', ORO, (PX, PY, PZ + .56), r=.06, parent=B)

def barco_detalle():
    B = bpy.data.objects.get('BARCO')
    # 18-12 (el usuario: «la mesa, el asiento y la sombrilla parecen formas geométricas al azar»): desayuno de verdad.
    od = bpy.data.objects.get('bq_desayuno')
    if od: od.hide_render = od.hide_viewport = True
    desayuno87(B)
    # cajas de munición, rollos de cabo y bote salvavidas a lo largo de la cubierta
    for i, (x, y) in enumerate(((47.5, -9.8), (48.2, -9.6), (47.8, -9.0), (40.5, -9.2), (41.2, -9.5))):
        z = deck_z(x, y)
        prim('cube', 'caja%d' % i, VERDEM, (x, y, z + .22), (0, 0, .2 * i), (.7, .5, .44), parent=B)
    for i, (x, y) in enumerate(((50.5, -8.6), (42.6, -10.8), (55.5, -7.2))):
        z = deck_z(x, y)
        prim('tor', 'rollo%d' % i, CABO, (x, y, z + .06), R=.32, r=.07, seg=24, parent=B)
        prim('tor', 'rollo%db' % i, CABO, (x, y, z + .17), R=.27, r=.065, seg=24, parent=B)
    zb = deck_z(36.0, -8.2) + 1.1
    bote = prim('sph', 'bote', BLANCO, (36.0, -8.2, zb), sc=(2.4, .75, .45), parent=B)
    prim('cube', 'bote_lona', LONA, (36.0, -8.2, zb + .3), sc=(4.2, 1.2, .12), parent=B)
    for dx in (-1.6, 1.6): prim('cyl', 'pescante%d' % (dx > 0), GRIS_B, (36.0 + dx, -8.9, zb - .4), (.5, 0, 0), r=.05, d=2.2, parent=B)
    # antiaéreo con sacos terreros (el «blindaje de arriba») y reflector
    za = deck_z(58.5, -6.0)
    for k in range(9):
        a = k * math.pi * 2 / 9
        prim('sph', 'saco%d' % k, LONA, (58.5 + .95 * math.cos(a), -6.0 + .95 * math.sin(a), za + .14 + .12 * (k % 2)), (0, 0, a), (.32, .2, .16), parent=B)
    prim('cyl', 'aa_base', GRIS_B, (58.5, -6.0, za + .25), r=.35, d=.5, parent=B)
    for dy in (-.1, .1): prim('cyl', 'aa_canon%d' % (dy > 0), ACERO, (58.1, -6.0 + dy, za + .95), (0, -.75, 0), r=.04, d=1.7, parent=B)
    prim('cyl', 'reflector', ACERO, (51.0, -6.2, 12.0), (math.pi / 2 - .3, 0, .4), r=.32, d=.4, parent=B)
    prim('cyl', 'reflector_luz', BLANCO, (51.06, -6.4, 12.06), (math.pi / 2 - .3, 0, .4), r=.28, d=.02, parent=B)
    # banderines en un cabo (popa)
    for k in range(9):
        prim('cube', 'banderin%d' % k, ROJO if k % 3 == 0 else (AMAR if k % 3 == 1 else BLANCO), (52.0 + k * .7, -5.0, 14.4 - .25 * math.sin(k / 8 * math.pi)), (0, 0, 0), (.02, .3, .35), parent=B)
    # botalones de la red antitorpedos: palos que salen del casco y sujetan la red (une barco y boyas)
    for i, x in enumerate((-30, -10, 10, 30)):
        prim('cyl', 'botalon%d' % i, ACERO, (x, -25.5, 3.0), (math.pi / 2 - .12, 0, 0), r=.13, d=27.0, parent=B)
        prim('cyl', 'botalon_cabo%d' % i, CABO, (x, -38.8, 1.5), r=.03, d=3.0, parent=B)

# ------------------------------------------------------------------ S11 · la bomba rebota tres veces y salta la red (vista desde la borda)
def salpicadura(n, x, y, f1, s=1.0):
    sp = prim('sph', n, ESPUMA, (x, y, 0), sc=(.01, .01, .01), seg=16); out = [sp]
    for f, (sx, sz) in ((f1 - 1, (.01, .01)), (f1 + 3, (1.1 * s, 3.2 * s)), (f1 + 9, (1.3 * s, 5.0 * s)), (f1 + 16, (1.6 * s, 2.0 * s)), (f1 + 22, (.01, .01))):
        sp.scale = (sx, sx, sz); sp.location = (x, y, sz * .5); sp.keyframe_insert('scale', frame=f); sp.keyframe_insert('location', frame=f)
    for k in range(9):
        a = k * 2 * math.pi / 9; g = prim('sph', n + '_g%d' % k, ESPUMA, (x, y, 0), sc=(.01, .01, .01), seg=10)
        g.keyframe_insert('scale', frame=f1 - 1)
        for j in range(0, 21, 2):
            u = j / 24.0; r = (1.0 + 7.5 * u) * s; z = (8.5 * u - 10.8 * u * u) * s; q = .55 * s if 0 < j < 20 else .01
            g.location = (x + r * math.cos(a), y + r * math.sin(a), max(0, z)); g.scale = (q, q, q * 1.3)
            g.keyframe_insert('location', frame=f1 + j); g.keyframe_insert('scale', frame=f1 + j)
        out.append(g)
    an = prim('tor', n + '_an', ESPUMA, (x, y, .05), sc=(.01, .01, .3), R=1.0, r=.18, seg=30)
    for f, q in ((f1, .01), (f1 + 4, 2.0 * s), (f1 + 24, 5.0 * s), (f1 + 30, .01)):
        an.scale = (q, q, .3); an.keyframe_insert('scale', frame=f)
    return out + [an]

def bomba_s11():
    piv = bpy.data.objects['bomba_rebote']; root = bpy.data.objects.new('px_b11', None); C.objects.link(root); objs = [root]
    root.scale = (1.5, 1.5, 1.5)          # de dibujo: algo más grande para que se lea desde la borda
    for src in piv.children:
        if src.type != 'MESH' or src.get('_hr87'): continue
        c = bpy.data.objects.new('px_b11_' + src.name, src.data); C.objects.link(c); c.parent = root; c.matrix_basis = src.matrix_local.copy(); objs.append(c)
    X = 37.0
    toques = [TT['rebote1'], TT['rebote2'], TT['rebote3'], 49.9]
    arcos = [(40.0, toques[0], 6.0), (toques[0], toques[1], 4.0), (toques[1], toques[2], 3.0), (toques[2], toques[3], 4.8), (toques[3], 51.2, 1.2)]
    def y_de(t):
        if t <= 47.8: return -110 + (t - 40.0) * (67.0 / 7.8)
        return -43 + (t - 47.8) * (28.0 / 3.0)
    def z_de(t):
        for a, b, h in arcos:
            if a <= t <= b: u = (t - a) / (b - a); return .55 + h * 4 * u * (1 - u)
        return .55
    f0, f1 = PL['S11_rebotes']['f0'] - 3, PL['S11_rebotes']['f1'] + 3
    for f in range(f0, f1 + 1, 1):
        t = (f - 1) / 24.0; root.location = (X, y_de(t), z_de(t)); root.rotation_euler = ((t - 40) * 2 * math.pi * 3.0, 0, math.pi / 2 * 0)
        root.keyframe_insert('location', frame=f); root.keyframe_insert('rotation_euler', frame=f)
    for fc in [fc for a in acciones(root) for fc in fcurves(a)]:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    for i, t in enumerate(toques): objs += salpicadura('px_s11spl%d' % i, X, y_de(t), F(t), .75)
    ventana(objs, 'S11_rebotes')

# ------------------------------------------------------------------ S07 · el piloto de pie sobre el agua congelada, explicando
def piloto_s07():
    p = sprite_seq('pi_veras', 'pi', 1.82, (0, 0, 0), cam=bpy.data.objects['cam87'])
    an = prim('tor', 'espuma_pies', ESPUMA, (0, 0, .03), sc=(1, .8, .25), R=.45, r=.07, seg=28)
    for f in range(PL['S07_veras']['f0'] - 3, PL['S07_veras']['f1'] + 4, 2):
        c = BPOS.get(f) or BPOS.setdefault(f, bomba_reb_pos(f))
        p.location = (c.x + 1.1, c.y - .45, 0.0); an.location = (c.x + 1.1, c.y - .45, .03)   # debajo de la bomba, hacia el lado de la cámara: centrado en toda la órbita
        p.keyframe_insert('location', frame=f); an.keyframe_insert('location', frame=f)
    ventana([p, an], 'S07_veras')

# ------------------------------------------------------------------ S07 · el lago de montaña v2 (18-12: el usuario pidió MUCHO detalle, como las cuentas de referencia)
#  terreno real (lago, playa, prado, montañas con bosque, roca y nieve por altura), cielo con nubes, ~1600 pinos de pisos,
#  rocas con musgo, y la piedra plana que rebota 4 veces SIN flechas ni indicaciones: salpicadura, gotas y ondas en el agua.
import random
from mathutils import noise
TRONCO = mat('tronco_lago', (.3, .19, .1), .9); MADERA = MADERA; ROCA = mat('roca_lago', (.42, .42, .44), .85)
def r_lago(a): return 46 + 5 * math.sin(3 * a + .4) + 3 * math.sin(5 * a + 1.3)
def s_lago(x, y):
    lx, ly = x - LAGO.x, y - LAGO.y; a = math.atan2(ly, lx / 1.25); return math.hypot(lx / 1.25, ly) - r_lago(a)
def alt_lago(x, y):
    s = s_lago(x, y); v = Vector((x * .011, y * .011, 0))
    if s < 0: return max(-2.5, s * .2)
    if s < 4: return s * .125
    hp = .5 + .12 * noise.noise(Vector((x * .15, y * .15, 0)))
    dh = (Vector((x, y, 0)) - Vector((LAGO_H.x, LAGO_H.y, 0))).length
    if dh < 14: hp = .5 + (hp - .5) * max(0.0, (dh - 8) / 6)
    if s < 30: return hp
    k = min(1.0, (s - 30) / 130.0)
    base = (k ** 1.4) * 165 * (.6 + .5 * noise.fractal(v, .8, 2.0, 5))
    ridge = (1 - abs(noise.noise(v * 2.3))) * 22 * min(1.0, (s - 30) / 50.0)
    return hp + max(0.0, base + ridge)

def _nodo(nt, tipo, **kw):
    n = nt.nodes.new(tipo)
    for k, v in kw.items(): setattr(n, k, v)
    return n
def _io(n, ident, out=False):
    for s in (n.outputs if out else n.inputs):
        if s.identifier == ident: return s
    raise KeyError(ident)
def _mat_nodos(nombre):
    m = bpy.data.materials.get(nombre) or bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = _nodo(nt, 'ShaderNodeOutputMaterial'); return m, nt, out
def _math(nt, op, a, b):
    n = _nodo(nt, 'ShaderNodeMath', operation=op)
    for k, x in enumerate((a, b)):
        if isinstance(x, (int, float)): n.inputs[k].default_value = x
        else: nt.links.new(x, n.inputs[k])
    return n.outputs[0]
def _rango(nt, x, a, b, c=0.0, d=1.0):
    n = _nodo(nt, 'ShaderNodeMapRange'); nt.links.new(x, n.inputs['Value'])
    n.inputs['From Min'].default_value, n.inputs['From Max'].default_value, n.inputs['To Min'].default_value, n.inputs['To Max'].default_value = a, b, c, d
    return n.outputs['Result']
def _rampa(nt, x, stops):
    n = _nodo(nt, 'ShaderNodeValToRGB'); nt.links.new(x, n.inputs['Fac']); el = n.color_ramp.elements
    while len(el) > 1: el.remove(el[-1])
    el[0].position = stops[0][0]; el[0].color = (*stops[0][1], 1)
    for p, c in stops[1:]:
        e = el.new(p); e.color = (*c, 1)
    return n.outputs['Color']
def _mezcla(nt, fac, a, b, modo='MIX'):
    n = _nodo(nt, 'ShaderNodeMix', data_type='RGBA', blend_type=modo)
    for s, x in ((n.inputs[0], fac), (_io(n, 'A_Color'), a), (_io(n, 'B_Color'), b)):
        if isinstance(x, (int, float)): s.default_value = x
        elif isinstance(x, tuple): s.default_value = (*x, 1)
        else: nt.links.new(x, s)
    return _io(n, 'Result_Color', True)
def _ruido(nt, vec, escala, detalle=6, rough=.55):
    n = _nodo(nt, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = escala; n.inputs['Detail'].default_value = detalle; n.inputs['Roughness'].default_value = rough
    if vec is not None: nt.links.new(vec, n.inputs['Vector'])
    return n.outputs['Fac']

def mat_terreno():
    m, nt, out = _mat_nodos('px_lago_terreno'); L = nt.links.new
    bs = _nodo(nt, 'ShaderNodeBsdfPrincipled'); L(bs.outputs[0], out.inputs[0]); bs.inputs['Roughness'].default_value = .92; bs.inputs['Specular IOR Level'].default_value = .05
    geo = _nodo(nt, 'ShaderNodeNewGeometry'); sp = _nodo(nt, 'ShaderNodeSeparateXYZ'); L(geo.outputs['Position'], sp.inputs[0])
    sn = _nodo(nt, 'ShaderNodeSeparateXYZ'); L(geo.outputs['Normal'], sn.inputs[0]); z = sp.outputs['Z']
    f1 = _ruido(nt, geo.outputs['Position'], .03, 6)
    amp = _rango(nt, z, 0, 25)                                   # el ruido de las franjas solo en la montaña
    zz = _math(nt, 'ADD', z, _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', _math(nt, 'SUBTRACT', f1, .5), amp), 34))
    t_ = _rango(nt, zz, -.5, 170)
    col = _rampa(nt, t_, [(0, (.5, .36, .18)), (.0036, (.58, .43, .22)), (.0047, (.04, .34, .01)), (.06, (.03, .3, .01)), (.13, (.03, .3, .03)),
                          (.3, (.05, .28, .04)), (.37, (.28, .23, .19)), (.52, (.4, .35, .31)), (.6, (1, 1, 1))])
    rocoso = _math(nt, 'MULTIPLY', _rango(nt, sn.outputs['Z'], .9, .66), _rango(nt, z, 6, 30))
    col = _mezcla(nt, rocoso, col, (.28, .22, .17))
    nieve = _math(nt, 'MULTIPLY', _rango(nt, sn.outputs['Z'], .6, .85), _rango(nt, zz, 95, 115))
    col = _mezcla(nt, nieve, col, (.94, .96, 1.0))
    f2 = _ruido(nt, geo.outputs['Position'], 1.8, 5)
    col = _mezcla(nt, 1.0, col, _rampa(nt, f2, [(.3, (.82, .82, .78)), (.7, (1.15, 1.18, 1.05))]), 'MULTIPLY')
    f3 = _ruido(nt, geo.outputs['Position'], .25, 4)
    col = _mezcla(nt, _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', _rango(nt, f3, .55, .7), _math(nt, 'SUBTRACT', 1, _rango(nt, z, 3, 12))), .5), col, (.12, .4, .02))   # manchas de hierba seca
    L(col, bs.inputs['Base Color'])
    bp = _nodo(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = .3; L(f2, bp.inputs['Height']); L(bp.outputs['Normal'], bs.inputs['Normal'])
    return m

def mat_cielo():
    m, nt, out = _mat_nodos('px_lago_cielo'); L = nt.links.new
    em = _nodo(nt, 'ShaderNodeEmission'); L(em.outputs[0], out.inputs[0]); em.inputs['Strength'].default_value = 1.25
    tc = _nodo(nt, 'ShaderNodeTexCoord'); nv = _nodo(nt, 'ShaderNodeVectorMath', operation='NORMALIZE'); L(tc.outputs['Object'], nv.inputs[0])
    sp = _nodo(nt, 'ShaderNodeSeparateXYZ'); L(nv.outputs[0], sp.inputs[0]); z = sp.outputs['Z']
    cie = _rampa(nt, _rango(nt, z, 0, .5), [(0, (.55, .78, 1.0)), (.3, (.22, .55, 1.0)), (1, (.05, .28, .9))])
    sc = _nodo(nt, 'ShaderNodeVectorMath', operation='MULTIPLY'); L(nv.outputs[0], sc.inputs[0]); sc.inputs[1].default_value = (1, 1, 3.2)
    nu = _rampa(nt, _ruido(nt, sc.outputs[0], 2.4, 12, .6), [(.5, (0, 0, 0)), (.66, (1, 1, 1))])
    sp2 = _nodo(nt, 'ShaderNodeSeparateRGB') if hasattr(bpy.types, 'ShaderNodeSeparateRGB') else _nodo(nt, 'ShaderNodeSeparateColor'); L(nu, sp2.inputs[0])
    fac = _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', sp2.outputs[0], _rango(nt, z, .02, .16)), .92)
    col = _mezcla(nt, fac, cie, (1, 1, 1))
    col = _mezcla(nt, _math(nt, 'MULTIPLY', fac, _rango(nt, _ruido(nt, sc.outputs[0], 6, 4), .4, .7)), col, (.82, .86, .95))   # sombra en la panza de las nubes
    L(col, em.inputs['Color'])
    return m

def mat_pino():
    m, nt, out = _mat_nodos('px_lago_pino'); L = nt.links.new
    bs = _nodo(nt, 'ShaderNodeBsdfPrincipled'); L(bs.outputs[0], out.inputs[0]); bs.inputs['Roughness'].default_value = .8; bs.inputs['Specular IOR Level'].default_value = .1
    oi = _nodo(nt, 'ShaderNodeObjectInfo'); geo = _nodo(nt, 'ShaderNodeNewGeometry')
    c = _rampa(nt, oi.outputs['Random'], [(0, (.01, .2, .03)), (.5, (.03, .32, .04)), (1, (.1, .45, .04))])
    f = _ruido(nt, geo.outputs['Position'], 6, 3)
    c = _mezcla(nt, 1.0, c, _rampa(nt, f, [(.35, (.86, .86, .86)), (.65, (1.1, 1.1, 1.08))]), 'MULTIPLY')
    L(c, bs.inputs['Base Color']); return m

def mat_roca():
    m, nt, out = _mat_nodos('px_lago_roca'); L = nt.links.new
    bs = _nodo(nt, 'ShaderNodeBsdfPrincipled'); L(bs.outputs[0], out.inputs[0]); bs.inputs['Roughness'].default_value = .85
    geo = _nodo(nt, 'ShaderNodeNewGeometry'); sn = _nodo(nt, 'ShaderNodeSeparateXYZ'); L(geo.outputs['Normal'], sn.inputs[0])
    f = _ruido(nt, geo.outputs['Position'], 3.5, 8)
    c = _rampa(nt, f, [(.3, (.25, .25, .26)), (.55, (.45, .44, .43)), (.75, (.58, .57, .55))])
    c = _mezcla(nt, _math(nt, 'MULTIPLY', _rango(nt, sn.outputs['Z'], .55, .9), _rango(nt, _ruido(nt, geo.outputs['Position'], 1.2, 4), .4, .6)), c, (.18, .32, .09))
    L(c, bs.inputs['Base Color'])
    bp = _nodo(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; L(f, bp.inputs['Height']); L(bp.outputs['Normal'], bs.inputs['Normal'])
    return m

def mat_onda():
    m = mat('onda_agua', (.88, .94, 1.0), .15, 0, .12); b = m.node_tree.nodes.get('Principled BSDF'); b.inputs['Alpha'].default_value = .6
    if hasattr(m, 'surface_render_method'): m.surface_render_method = 'BLENDED'
    return m

def malla_pino(n, pisos, R_, Ht, seed):
    bm = bmesh.new(); rnd = random.Random(seed)
    bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=R_ * .09, radius2=R_ * .04, depth=Ht * .4, matrix=Matrix.Translation((0, 0, Ht * .2)))
    nt_ = len(bm.faces); P = 9
    for i in range(pisos):
        u = i / pisos; z0 = Ht * .16 + u * Ht * .74; r = R_ * (1 - u) ** .95 + R_ * .07; th = Ht * .25 * (1 - u * .4); rot = rnd.random() * 6.28
        ring = []
        for k in range(2 * P):
            a = rot + math.pi * k / P; rr = r * (1 if k % 2 == 0 else .5) * (1 + .22 * (rnd.random() - .5))
            ring.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), z0 - (.34 * r if k % 2 == 0 else 0))))
        top = bm.verts.new((0, 0, z0 + th)); bot = bm.verts.new((0, 0, z0 + th * .06))
        for k in range(2 * P):
            a_, b_ = ring[k], ring[(k + 1) % (2 * P)]; bm.faces.new((a_, b_, top)); bm.faces.new((b_, a_, bot))
    bm.faces.ensure_lookup_table()
    for k, f in enumerate(bm.faces): f.material_index = 0 if k < nt_ else 1
    me = bpy.data.meshes.new('px_' + n); bm.to_mesh(me); bm.free(); me.materials.append(TRONCO); me.materials.append(mat_pino())
    return me

def malla_roca(n, seed):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0); off = Vector((seed * 3.1, seed * 1.7, seed * .7))
    for v in bm.verts:
        c = v.co.copy(); v.co = c * (1 + .32 * noise.noise(c * 1.3 + off) + .1 * noise.noise(c * 4.0 + off)); v.co.z *= .62
    me = bpy.data.meshes.new('px_' + n); bm.to_mesh(me); bm.free(); me.materials.append(mat_roca())
    for p in me.polygons: p.use_smooth = True
    return me

def mat_agua_lago():
    m, nt, out = _mat_nodos('px_lago_agua'); L = nt.links.new
    bs = _nodo(nt, 'ShaderNodeBsdfPrincipled'); L(bs.outputs[0], out.inputs[0])
    bs.inputs['Roughness'].default_value = .3; bs.inputs['Specular IOR Level'].default_value = .06
    geo = _nodo(nt, 'ShaderNodeNewGeometry'); lw = _nodo(nt, 'ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .35
    col = _mezcla(nt, lw.outputs['Facing'], (0.0, .26, .4), (.02, .46, .66))           # turquesa: más oscuro de frente, más claro a lo lejos
    sc = _nodo(nt, 'ShaderNodeVectorMath', operation='MULTIPLY'); L(geo.outputs['Position'], sc.inputs[0]); sc.inputs[1].default_value = (1, 2.6, 1)
    w = _ruido(nt, sc.outputs[0], .9, 3, .4)
    linea = _rampa(nt, w, [(.47, (0, 0, 0)), (.5, (1, 1, 1)), (.53, (0, 0, 0))])         # olas dibujadas: líneas blancas finas
    sp = _nodo(nt, 'ShaderNodeSeparateColor'); L(linea, sp.inputs[0])
    col = _mezcla(nt, _math(nt, 'MULTIPLY', sp.outputs[0], .55), col, (.92, .98, 1.0))
    L(col, bs.inputs['Base Color'])
    bp = _nodo(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = .12; L(_ruido(nt, geo.outputs['Position'], 2.5, 3), bp.inputs['Height']); L(bp.outputs['Normal'], bs.inputs['Normal'])
    return m

def agua_lago():
    bm = bmesh.new(); N = 160
    ring = [bm.verts.new((LAGO.x + (r_lago(2 * math.pi * i / N) + 1.5) * math.cos(2 * math.pi * i / N) * 1.25, LAGO.y + (r_lago(2 * math.pi * i / N) + 1.5) * math.sin(2 * math.pi * i / N), -.02)) for i in range(N)]
    bm.faces.new(ring); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new('px_lago_agua'); bm.to_mesh(me); bm.free()
    return obj('lago_agua', me, mat_agua_lago())

def lago_s07():
    objs = []; H = LAGO_H; rnd = random.Random(87)
    # terreno: rejilla más densa junto al montañero (0,6 m) y más abierta en las montañas (≈7 m)
    N = 300; A = 430.0; xs = [A * u * abs(u) for u in [-1 + 2 * i / (N - 1) for i in range(N)]]
    bm = bmesh.new(); vs = [[bm.verts.new((H.x + dx, H.y + dy, alt_lago(H.x + dx, H.y + dy))) for dx in xs] for dy in xs]
    for jj in range(N - 1):
        for ii in range(N - 1): bm.faces.new((vs[jj][ii], vs[jj][ii + 1], vs[jj + 1][ii + 1], vs[jj + 1][ii]))
    me = bpy.data.meshes.new('px_lago_terreno'); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    objs.append(obj('lago_terreno', me, mat_terreno())); objs.append(agua_lago())
    # cielo con nubes (cúpula; no hace sombra)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1150); me = bpy.data.meshes.new('px_lago_cielo'); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    cu = obj('lago_cielo', me, mat_cielo(), (H.x, H.y + 60, 0)); cu.visible_shadow = False; objs.append(cu)
    # pinos: 4 modelos de pisos, ~700 en la orilla y el prado, ~900 subiendo por las montañas
    VAR = [malla_pino('lago_pinoA', 7, 2.3, 9, 1), malla_pino('lago_pinoB', 8, 2.0, 10.5, 2), malla_pino('lago_pinoC', 6, 2.7, 8, 3), malla_pino('lago_pinoD', 9, 1.8, 11.5, 4)]
    n = 0; tries = 0
    while n < 1600 and tries < 30000:
        tries += 1; a = rnd.uniform(-math.pi, math.pi)
        s = 6 + 70 * rnd.random() ** 1.3 if n < 700 else 60 + 150 * rnd.random()
        x = LAGO.x + (r_lago(a) + s) * math.cos(a) * 1.25; y = LAGO.y + (r_lago(a) + s) * math.sin(a); z = alt_lago(x, y)
        if z > 92 or (Vector((x, y, 0)) - Vector((H.x, H.y, 0))).length < 10: continue
        if -7 < x - H.x < 12 and -9 < y - H.y < 14: continue           # despejado: el montañero, el embarcadero y el paso de la cámara
        sc = rnd.uniform(.7, 1.35) * (1.0 if s < 60 else rnd.uniform(1.3, 2.0))
        o = bpy.data.objects.new('px_lago_pino%d' % n, VAR[n % 4]); C.objects.link(o)
        o.location = (x, y, z - .25); o.rotation_euler = (0, 0, rnd.random() * 6.28); o.scale = (sc, sc, sc * rnd.uniform(.9, 1.2)); objs.append(o); n += 1
    # unos pinos grandes a los lados del montañero (enmarcan el plano medio)
    for k, (x, y, sc) in enumerate(((-9.5, 2.5, 1.2), (-12.5, -1.5, 1.5), (13.5, 0.5, 1.3), (16.0, -4.0, 1.6), (-15.5, 6.5, 1.1), (-7.5, -8.0, 1.4))):
        o = bpy.data.objects.new('px_lago_pinoG%d' % k, VAR[k % 4]); C.objects.link(o)
        o.location = (H.x + x, H.y + y, alt_lago(H.x + x, H.y + y) - .2); o.scale = (sc,) * 3; o.rotation_euler = (0, 0, k * 1.3); objs.append(o)
    # rocas con musgo en la orilla y el prado (algunas medio dentro del agua)
    RM = [malla_roca('lago_rocaM%d' % k, k + 1) for k in range(5)]
    for k in range(44):
        a = math.radians(-90 + rnd.uniform(-28, 28)) if k < 30 else rnd.uniform(-math.pi, math.pi)
        s = rnd.uniform(-1.5, 9) if k < 30 else rnd.uniform(-1, 25)
        x = LAGO.x + (r_lago(a) + s) * math.cos(a) * 1.25; y = LAGO.y + (r_lago(a) + s) * math.sin(a)
        if (Vector((x, y, 0)) - Vector((H.x, H.y, 0))).length < 2.2 or (-.5 < x - H.x < 6 and -6 < y - H.y < 9): continue
        sc = rnd.uniform(.25, 1.0) * (1.6 if k % 7 == 0 else 1)
        o = bpy.data.objects.new('px_lago_roca%d' % k, RM[k % 5]); C.objects.link(o)
        o.location = (x, y, alt_lago(x, y) - .15 * sc); o.scale = (sc * rnd.uniform(.9, 1.5), sc, sc); o.rotation_euler = (0, 0, rnd.random() * 6.28); objs.append(o)
    for k in range(30):                                                 # guijarros a sus pies
        a = k * 2.4; d = 1.2 + (k * 37 % 40) / 10
        objs.append(prim('sph', 'lago_guijarro%d' % k, ROCA, (H.x + d * math.cos(a) * 1.3, H.y + 1.6 + d * math.sin(a) * .6, alt_lago(H.x + d * math.cos(a) * 1.3, H.y + 1.6 + d * math.sin(a) * .6) + .03), sc=(1, .8, .4), r=.06 + (k % 4) * .03, seg=8))
    # el montañero
    cam = bpy.data.objects['cam87']
    mo = sprite_seq('mo_lago', 'mo', 1.80, (H.x, H.y, H.z), cam=cam); objs.append(mo)
    objs.append(sombra_contacto(mo, .6))
    # la piedra plana (oscura, gira sobre sí misma) — 4 rebotes, sin flechas
    st = prim('sph', 'piedra', mat('piedra_plana', (.15, .12, .1), .4), (0, 0, 0), sc=(1, 1, .3), r=.2, seg=16); objs.append(st)
    t_rel, toques, t_fin, pos = PIEDRA_T_REL, PIEDRA_TOQUES, PIEDRA_FIN, piedra_pos
    f0, f1 = PL['S07_veras']['f0'], PL['S07_veras']['f1']
    for f in range(f0 - 3, f1 + 4):
        tt = (f - 1) / 24.0; st.location = pos(tt); st.rotation_euler = (.12 * math.sin(tt * 9), 0, -tt * 30)
        st.keyframe_insert('location', frame=f); st.keyframe_insert('rotation_euler', frame=f)
    key_hide(st, [(F(t_rel), F(t_fin) + 1)]); key_hide(st, [(F(t_rel), F(t_fin) + 1)], 'hide_viewport')
    ONDA = mat_onda(); GOTA = mat('gota_lago', (.9, .95, 1.0), .1, 0, .1); GOTA.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .75
    if hasattr(GOTA, 'surface_render_method'): GOTA.surface_render_method = 'BLENDED'
    for jj, (tk, d) in enumerate(toques + [(t_fin - .05, toques[-1][1] + 1.2)]):
        p = pos(tk); c = Vector((p.x, p.y, .1)); fuerte = 1.0 - .15 * jj
        for kk, (ret, rmax) in enumerate(((0, 2.2), (5, 1.4), (10, .8))):        # tres ondas que se abren
            an = prim('tor', 'lago_onda%d_%d' % (jj, kk), ESPUMA, tuple(c), sc=(1, 1, .2), R=1.0, r=.05 - .01 * kk, seg=48); objs.append(an)
            for k2 in range(0, 40, 2):
                f = F(tk) + ret + k2; s = .05 + rmax * fuerte * (k2 / 40) ** .55; an.scale = (s, s * .9, .2); an.keyframe_insert('scale', frame=f)
            key_hide(an, [(F(tk) + ret, F(tk) + ret + 40)]); key_hide(an, [(F(tk) + ret, F(tk) + ret + 40)], 'hide_viewport')
        for g in range(24):                                                  # gotas que salen hacia delante, como la piedra
            go = prim('sph', 'lago_gota%d_%d' % (jj, g), GOTA, tuple(c), r=.012 + (g % 4) * .006, seg=6); objs.append(go)
            lado = 1 if g % 2 else -1; vx, vy, vz = lado * rnd.uniform(.5, 1.7) * fuerte, rnd.uniform(.2, 1.2), rnd.uniform(.6, 1.7) * fuerte   # dos abanicos de gotas a los lados
            nfr = int(2 * vz / 9.8 * 24) + 1
            for k2 in range(nfr + 1):
                tt = k2 / 24.0; go.location = (c.x + vx * tt, c.y + vy * tt, max(.1, .1 + vz * tt - 4.9 * tt * tt)); go.keyframe_insert('location', frame=F(tk) + k2)
            key_hide(go, [(F(tk), F(tk) + nfr)]); key_hide(go, [(F(tk), F(tk) + nfr)], 'hide_viewport')
    ORILLA_EXTRA(objs, H)
    ventana([o for o in objs if not o.name.startswith(('px_lago_onda', 'px_lago_gota')) and o is not st], 'S07_veras')

LONA_R = mat('mochila', (.62, .14, .08), .8); JUNCO = mat('junco', (.3, .48, .12), .8); FLOR_A = mat('flor_amarilla', (1, .82, .1), .5); FLOR_B = mat('flor_blanca', (1, 1, 1), .5)
PATO = mat('pato', (.95, .93, .86), .5); PICO = mat('pico', (1, .55, .05), .5); MUSGO = mat('musgo', (.2, .4, .12), .9)
def ORILLA_EXTRA(objs, H):
    a = lambda o: objs.append(o) or o
    # mochila roja y bastón de montaña a sus pies
    a(prim('cube', 'lago_mochila', LONA_R, (H.x - .9, H.y + .25, .78), (0, .12, .3), sc=(.5, .32, .6)))
    a(prim('cube', 'lago_mochila_bolsillo', LONA_R, (H.x - .9, H.y + .06, .66), (0, .12, .3), sc=(.36, .1, .25)))
    a(prim('cube', 'lago_saco', CABO, (H.x - .9, H.y + .25, 1.14), (0, 1.57, .3), sc=(.2, .2, .5)))
    a(prim('cyl', 'lago_baston', ACERO, (H.x - 1.35, H.y + .5, 1.05), (.15, -.35, 0), r=.025, d=1.25))
    # juncos en la orilla, a los lados del montañero
    for k in range(34):
        side = -1 if k % 2 else 1; x = H.x + (-(2.2 + (k * 7 % 23) / 3.0) if side < 0 else 4.4 + (k * 7 % 23) / 11.0);   # a la derecha poco: por ahí baja la cámara
        y = H.y + 4.0 + (k * 5 % 9) / 6.0
        for b in range(3):
            a(prim('cyl', 'lago_junco%d_%d' % (k, b), JUNCO, (x + b * .07, y + (b - 1) * .05, alt_lago(x, y) + .45), ((b - 1) * .18, (k % 3 - 1) * .12, 0), r=.025, r2=.005, d=1.0 + .3 * (b % 2), seg=5))
        if k % 4 == 0: a(prim('cyl', 'lago_espadana%d' % k, MADERA, (x + .07, y, alt_lago(x, y) + 1.0), r=.04, d=.22, seg=6))
    # flores por la hierba
    for k in range(40):
        ang = k * 2.39; d = 2.0 + (k * 13 % 70) / 10
        x = H.x + d * math.cos(ang) * 1.6; y = H.y - .5 + d * math.sin(ang) * .6
        if y > H.y + 3.2: continue
        a(prim('sph', 'lago_flor%d' % k, FLOR_A if k % 3 else FLOR_B, (x, y, .56), r=.06, seg=6))
    # tronco caído con musgo y una piedra grande
    a(prim('cyl', 'lago_tronco', TRONCO, (H.x + 3.6, H.y + 1.2, .7), (math.pi / 2, 0, .5), r=.25, d=2.6, seg=12))
    a(prim('sph', 'lago_musgo', MUSGO, (H.x + 3.4, H.y + 1.1, .9), sc=(1.4, .5, .3), r=.3, seg=8))
    # embarcadero de madera con una barca de remos amarrada (a la derecha, entrando en el agua)
    jx, jy = H.x + 7.5, H.y + 3.0
    for k in range(9):
        a(prim('cube', 'lago_tabla%d' % k, MADERA, (jx, jy + k * .55, .62), sc=(1.4, .48, .08)))
    for k in range(0, 9, 2):
        for s in (-1, 1): a(prim('cyl', 'lago_poste%d_%d' % (k, s), TRONCO, (jx + s * .68, jy + k * .55, .2), r=.08, d=1.2, seg=8))
    a(prim('sph', 'lago_barca', MADERA, (jx + 1.8, jy + 3.6, .05), (0, 0, .2), sc=(.75, 2.0, .45), r=1.0, seg=16))
    a(prim('sph', 'lago_barca_dentro', mat('barca_dentro', (.3, .18, .09), .9), (jx + 1.8, jy + 3.6, .22), (0, 0, .2), sc=(.62, 1.8, .3), r=1.0, seg=16))
    for s in (-1, 1): a(prim('cyl', 'lago_remo%d' % s, MADERA, (jx + 1.8 + s * .7, jy + 3.5, .4), (0, s * 1.2, .2), r=.035, d=1.9, seg=6))
    a(prim('cyl', 'lago_amarra', CABO, (jx + 1.0, jy + 3.2, .45), (0, 1.3, .4), r=.025, d=1.3, seg=5))
    # letrero de madera del sendero
    a(prim('cyl', 'lago_letrero_palo', MADERA, (H.x - 4.2, H.y + .8, 1.1), r=.05, d=1.3, seg=6))
    a(prim('cube', 'lago_letrero', MADERA, (H.x - 4.0, H.y + .8, 1.6), (0, 0, -.2), sc=(.9, .06, .28)))
    # dos patos en el agua, lejos de la trayectoria de la piedra
    for k, (x, y) in enumerate(((-6.0, 12.0), (-7.2, 13.4))):
        a(prim('sph', 'lago_pato%d' % k, PATO, (H.x + x, H.y + y, .05), sc=(1, 1.4, .7), r=.25, seg=10))
        a(prim('sph', 'lago_pato_cab%d' % k, PATO, (H.x + x, H.y + y - .3, .35), r=.14, seg=10))
        a(prim('cyl', 'lago_pato_pico%d' % k, PICO, (H.x + x, H.y + y - .46, .33), (1.57, 0, 0), r=.05, r2=.01, d=.14, seg=6))

def props():
    red_s09(); bombas_s10(); bomba_s11(); taza_s11(); agua_s14(); lago_s07(); barco_detalle()   # 17-12: fuera la flecha y el piloto de pie junto a la bomba (el «Verás» es el lago)
    return 'props ok'
