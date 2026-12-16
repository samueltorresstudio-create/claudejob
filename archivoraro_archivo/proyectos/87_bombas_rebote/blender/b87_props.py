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
    sp = Vector((13.6, -40.6, .55))
    # bolsa de red: esfera achatada con malla de alambre (modificador WIREFRAME), la parte de abajo se esconde en el agua
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=14, radius=1)
    me = bpy.data.meshes.new('px_red'); bm.to_mesh(me); bm.free()
    red = obj('red', me, None, sp, (0, 0, .12), (2.9, 1.25, 1.7)); me.materials.append(ACERO)
    wf = red.modifiers.new('wf', 'WIREFRAME'); wf.thickness = .035; wf.use_even_offset = True
    # red que sigue bajo el agua hacia los lados (dos paños colgando de las boyas)
    for i, dx in enumerate((-9.0, 9.0)):
        bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=26, y_segments=10, size=1)
        me = bpy.data.meshes.new('px_pano%d' % i); bm.to_mesh(me); bm.free()
        p = obj('pano%d' % i, me, None, (sp.x + dx, -40.4, -1.2), (math.pi / 2, 0, 0), (6.2, 1.6, 1)); me.materials.append(ACERO)
        w = p.modifiers.new('wf', 'WIREFRAME'); w.thickness = .03
    # pluma de la balsa: poste + brazo + cabo que sujeta la red
    balsa = prim('cube', 'balsa', MADERA, (17.2, -42.0, .12), sc=(2.6, 2.0, .26))
    for k in range(5): prim('cyl', 'balsa_t%d' % k, MADERA, (17.2 - 1.05 + k * .52, -42.0, .02), (math.pi / 2, 0, 0), r=.2, d=2.1)
    poste = prim('cyl', 'poste', MADERA, (16.4, -41.3, 2.2), r=.09, d=4.2)
    brazo = prim('cyl', 'brazo', MADERA, (15.1, -41.0, 4.1), (0, math.pi / 2 - .18, .3), r=.07, d=2.8)
    prim('cyl', 'cabo_red', CABO, (13.9, -40.7, 3.2), (0, 0, 0), r=.03, d=1.6)
    torps = [torpedo('torp%d' % i, (sp.x + dx, sp.y + dy, sp.z + dz), r, .82) for i, (dx, dy, dz, r) in enumerate((
        (-.9, .1, .35, (0, .25, .5)), (.6, -.2, .7, (0, -.4, -.3)), (.2, .25, -.15, (.3, .1, 2.6)), (1.4, .1, .05, (0, .7, 1.2)), (-1.6, -.15, -.1, (0, -.2, -.8))))]
    grupo = [red, balsa, poste, brazo, bpy.data.objects['px_cabo_red']] + [bpy.data.objects['px_pano0'], bpy.data.objects['px_pano1']]
    for t in torps: grupo += [t] + list(t.children)
    for k in range(5): grupo.append(bpy.data.objects['px_balsa_t%d' % k])
    ventana(grupo, 'S09_redes')
    wob(red, ['S09_redes'], (.03, .03, .08), 1.6, rot=(0, .03, .02))
    for i, t in enumerate(torps):           # coletean como sardinas en la red
        wob(t, ['S09_redes'], (.03, .03, .05), 2.4 + i * .3, rot=(.08, .06, .12))
    wob(balsa, ['S09_redes'], (0, 0, .04), 1.2, rot=(.02, .03, 0))
    # marinero en la balsa
    mr = sprite_seq('mr_balsa', 'mr', 1.8, (17.6, -42.4, .25), cam=bpy.data.objects['cam87'])
    ventana([mr], 'S09_redes'); s = sombra_contacto(mr, .45); ventana([s], 'S09_redes')
    # espuma alrededor de la red
    anillo = prim('tor', 'espuma_red', ESPUMA, (sp.x, sp.y, .04), sc=(1.25, .55, .25), R=2.6, r=.18, seg=40)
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
DECK = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(('bq_', 'bqd_')) and not o.hide_render]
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

def barco_detalle():
    B = bpy.data.objects.get('BARCO')
    # sombrilla del desayuno (S08) y bandeja con cafetera
    prim('cyl', 'somb_palo', MADERA, (52.3, -2.2, 11.9), r=.035, d=2.6, parent=B)
    for k in range(8):
        prim('cyl', 'somb_gajo%d' % k, ROJO if k % 2 else BLANCO, (52.3, -2.2, 13.05), (0, 0, k * math.pi / 4), r=1.6, r2=.02, d=.42, seg=3, parent=B)
    prim('cyl', 'cafetera', ACERO, (53.95, -3.85, 11.48), r=.07, r2=.05, d=.22, parent=B)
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

def props():
    red_s09(); bombas_s10(); bomba_s11(); taza_s11(); agua_s14(); flecha_s07(); piloto_s07(); barco_detalle()
    return 'props ok'
