# b87_montaje.py — MONTAJE MAESTRO del 87 en Blender (16/17-12-2026): todo el vídeo en UNA línea de tiempo de 24 fps.
# Lee plan87.json/tracks87.json (timeline87.py) y las secuencias PNG de anim87.js. Hace:
#  · cámara única 'cam87' calculada fotograma a fotograma (planos + barridos de 6 fotogramas entre planos: ningún corte seco);
#  · avión que vuela de verdad (30 m/s rasante, suelta a 100 m, sube y pasa por encima del barco), hélices girando, espuma de las hélices;
#  · bomba girando hacia atrás desde «empieza a girar» y suelta en T.suelta;
#  · rebote, clank y hongo MOVIDOS a su segundo (rebote a cámara lenta ×3 y ×14 en el «Verás», clank ×2) y visibles solo en su plano;
#  · personajes con su SECUENCIA de dibujos (boca, parpadeo, gestos) dentro del mundo, con sombra real y sombra de contacto;
#  · el barco escora y se hunde tras la explosión.
# NO es idempotente con los efectos (mueve fotogramas clave): se ejecuta sobre escena87_pre_montaje.blend.
# Uso (Blender): g = {'SEQ': carpeta de secuencias, 'J': carpeta con plan87/tracks87}; exec(open(este).read(), g); g['montar']()
import bpy, math, json, os
from mathutils import Vector, Quaternion, Matrix, Euler

E = bpy.data.collections['E87']
SC = bpy.context.scene
PLAN = json.load(open(os.path.join(J, 'plan87.json'), encoding='utf8'))
FPS = PLAN['fps']; NF = PLAN['frames']
TT = {k: v['t'] for k, v in PLAN['T'].items()}
PL = {p['n']: p for p in PLAN['planos']}
def F(t): return int(round(t * FPS)) + 1
def tF(f): return (f - 1) / FPS
def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# ------------------------------------------------------------------------------------------------ utilidades de animación
def acciones(o):
    out = []
    for idb in (o, getattr(o, 'data', None)):
        if idb is not None and getattr(idb, 'animation_data', None) and idb.animation_data.action: out.append(idb.animation_data.action)
    return out

def fcurves(act):
    if hasattr(act, 'fcurves') and not hasattr(act, 'layers'): return list(act.fcurves)
    fc = []
    for ly in act.layers:
        for st in ly.strips:
            for cb in st.channelbags: fc += list(cb.fcurves)
    return fc

def retime(objs, g, k, flip_rot=()):
    """mueve las claves de los objetos con f' = g(f) y las partículas (k = factor de cámara lenta medio)."""
    hechas = set()
    for o in objs:
        for a in acciones(o):
            if a.name in hechas: continue
            hechas.add(a.name)
            for fc in fcurves(a):
                for kp in fc.keyframe_points:
                    f = kp.co.x; kp.co.x = g(f); kp.handle_left.x = g(kp.handle_left.x); kp.handle_right.x = g(kp.handle_right.x)
                if o.name in flip_rot and fc.data_path == 'rotation_euler' and fc.array_index == 0:
                    for kp in fc.keyframe_points:
                        kp.co.y *= -1; kp.handle_left.y *= -1; kp.handle_right.y *= -1
                fc.update()
        for ps in o.particle_systems:
            s = ps.settings
            if s.name.startswith(('Liquid', 'Spray', 'Foam', 'Bubble')): continue
            a, b = s.frame_start, s.frame_end; s.frame_end = g(b); s.frame_start = g(a)
            s.lifetime = s.lifetime * k; s.timestep = s.timestep / k
            ps.point_cache.frame_end = NF

def key_hide(o, ventanas, prop='hide_render'):
    """o visible solo dentro de las ventanas [(f0, f1)]; claves CONSTANT."""
    if o.animation_data and o.animation_data.action:
        for fc in fcurves(o.animation_data.action):
            if fc.data_path == prop: fc.keyframe_points.clear()   # SOLO la propiedad que se anima (antes borraba también la otra y todo quedaba oculto)
    def put(f, h):
        setattr(o, prop, h); o.keyframe_insert(prop, frame=f)
    vs = []                                     # juntar ventanas que se solapan (planos seguidos): si no, el final de una tapa el principio de la otra
    for a, b in sorted(ventanas):
        if vs and a <= vs[-1][1]: vs[-1][1] = max(vs[-1][1], b)
        else: vs.append([a, b])
    put(1, True)
    for a, b in vs: put(max(1, a), False); put(b, True)
    for a in acciones(o):
        for fc in fcurves(a):
            if fc.data_path == prop:
                for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

def col_hide(c, ventanas):
    # Blender 5.3 no deja animar hide_render de una colección: se anima en cada objeto (los que ya estaban fuera del render, p. ej. los
    # dominios de fluido, se quedan fuera siempre). Se apunta en '_fuera87' para que sea repetible.
    c.hide_render = False
    objs = list(c.objects) + [o for ch in c.children_recursive for o in ch.objects]   # lista ANTES de tocar nada (iterar all_objects mientras se anima tumba Blender)
    for o in objs:
        if '_fuera87' not in o:     # fuera siempre: los que estaban fuera en el original (_hr87: dominios, efectores) o los que ya animan su propia visibilidad (anillos, ojo de buey)
            propia = any(fc.data_path == 'hide_render' for ac in acciones(o) for fc in fcurves(ac))
            o['_fuera87'] = bool(o.get('_hr87', o.hide_render)) or propia
        if o['_fuera87']: continue
        key_hide(o, ventanas); key_hide(o, ventanas, 'hide_viewport')

# ------------------------------------------------------------------------------------------------ 1 · avión
A = bpy.data.objects['AVION']
NOSE_H = Euler((0.12, -0.45, 3.69)).to_matrix() @ Vector((0, 1, 0))
def avion(t):
    if t <= TT['suelta']:
        return Vector((0, -100 + 30 * (t - TT['suelta']), 3.0 + .12 * math.sin(t * 3.1))), Euler((0, .02 * math.sin(t * 1.7), 0))
    if t <= 50.0:
        u = t - TT['suelta']; pitch = min(.26, u * .45)
        return Vector((0, -100 + 30 * u, 3.0 + 5.5 * u + 1.2 * u * u)), Euler((pitch, 0, 0))
    if t <= 58.5:
        u = t - PL['S13_hongo']['t0']
        return Vector((52, -262, 30)) + NOSE_H * 12 * u, Euler((0.12, -0.45, 3.69))
    u = t - PL['S15_copiloto']['t0']
    return Vector((8, -150 - 30 * u, 26 + .3 * math.sin(u * 2))), Euler((0, .03 * math.sin(u * 1.3), math.pi))

def animar_avion():
    A.animation_data_clear()
    for f in range(1, NF + 1):
        p, r = avion(tF(f)); A.location = p; A.rotation_euler = r
        A.keyframe_insert('location', frame=f); A.keyframe_insert('rotation_euler', frame=f)
    # hélices: giro continuo alrededor de su eje (y local), con driver
    for n in ('av_heliceL', 'av_heliceR', 'av_spinnerL', 'av_spinnerR'):
        o = bpy.data.objects.get(n)
        if not o: continue
        o.driver_remove('rotation_euler', 1)
        d = o.driver_add('rotation_euler', 1).driver; d.type = 'SCRIPTED'; d.expression = ('-' if n.endswith('R') else '') + 'frame*1.15'
    # bomba bajo la panza: gira hacia atrás desde «empieza a girar» (giro POSITIVO en x = la parte de arriba va hacia atrás) y se suelta
    t0 = 9.6
    for n in ('bomba', 'bomba_det'):
        o = bpy.data.objects[n]; o.animation_data_clear(); base = Vector((0, 1.6, -1.62))
        for f in range(F(t0) - 1, F(TT['suelta'] + .6) + 1):
            t = tF(f); w = 0 if t < t0 else (t - t0) * 9 + 6 * ss((t - t0) / 1.5) * (t - t0)
            o.rotation_euler = (w, 0, 0); o.keyframe_insert('rotation_euler', frame=f)
            u = max(0.0, t - TT['suelta'])                              # caída: hacia abajo y se queda atrás respecto al avión
            o.location = base + Vector((0, -14 * u * u, -9.8 * u * u - 1.0 * u)); o.keyframe_insert('location', frame=f)
        key_hide(o, [(1, F(TT['suelta'] + .55))])

# espuma de las hélices sobre el agua (dibujo animado: bolitas blancas que se quedan atrás formando dos surcos)
def espuma_helices():
    mat = bpy.data.objects['gota_toon'].active_material if bpy.data.objects.get('gota_toon') else None
    src = bpy.data.objects.get('spray87')
    if not src:
        me = bpy.data.meshes.new('spray87'); import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.22); bm.to_mesh(me); bm.free()
        src = bpy.data.objects.new('spray87', me); E.objects.link(src); src.location = (0, -400, -60); src.hide_render = True
        if mat: me.materials.append(mat)
    for side, x in (('L', -3.7), ('R', 3.7)):
        n = 'emisor_espuma' + side; em = bpy.data.objects.get(n)
        if em: bpy.data.objects.remove(em, do_unlink=True)
        me = bpy.data.meshes.new(n); me.from_pydata([(-.6, -.3, 0), (.6, -.3, 0), (.6, .3, 0), (-.6, .3, 0)], [], [(0, 1, 2, 3)])
        em = bpy.data.objects.new(n, me); E.objects.link(em); em.parent = A; em.location = (x, 3.0, -2.95)
        ps = em.modifiers.new('esp', 'PARTICLE_SYSTEM').particle_system; st = ps.settings
        st.count = 1400; st.frame_start = 1; st.frame_end = F(TT['suelta']); st.lifetime = 16; st.lifetime_random = .5
        st.emit_from = 'FACE'; st.normal_factor = 3.2; st.factor_random = 1.6; st.object_factor = 0.0
        st.render_type = 'OBJECT'; st.instance_object = src; st.particle_size = 1.0; st.size_random = .7
        st.effector_weights.gravity = 1.0; ps.point_cache.frame_end = NF
        em.show_instancer_for_render = False; em.show_instancer_for_viewport = False

# ------------------------------------------------------------------------------------------------ 2 · efectos en su segundo
def mover_efectos():
    if SC.get('b87_montado'): return 'ya movidos'
    # simulaciones de fluido: no se renderizan (su malla está oculta) → se apagan para que no recalculen ni tumben Blender
    for o in bpy.data.objects:
        for m in o.modifiers:
            if m.type == 'FLUID': m.show_viewport = m.show_render = False
    reb = list(bpy.data.collections['SIM87'].objects)
    fa = F(TT['toque1']) - 8 * 3                       # fotograma 1 de la sim del rebote
    f20 = fa + 19 * 3
    g_reb = lambda f: fa + (f - 1) * 3 if f <= 20 else f20 + (f - 20) * 14
    retime(reb, g_reb, 3, flip_rot={'bomba_rebote'})
    clk = list(bpy.data.collections['SIMC87'].objects)
    g_clk = lambda f: F(TT['clank']) + (f - 12) * 2
    retime(clk, g_clk, 2, flip_rot={'bomba_clank'})
    hon = [o for o in bpy.data.objects if o.name.startswith('hongo')]
    d = F(TT['explota']) - 200
    retime(hon, lambda f: f + d, 1)
    SC['b87_montado'] = True
    return dict(rebote_f1=fa, clank_hit=F(TT['clank']), hongo_f0=F(TT['explota']))

def ventanas_efectos():
    c = bpy.data.collections.get('HONGO87') or bpy.data.collections.new('HONGO87')
    if c.name not in SC.collection.children: SC.collection.children.link(c)
    for o in [o for o in bpy.data.objects if o.name.startswith('hongo')]:
        if o.name not in c.objects: c.objects.link(o)
        for cc in list(o.users_collection):
            if cc != c: cc.objects.unlink(o)
    col_hide(bpy.data.collections['SIM87'], [(PL['S06_bote']['f0'], PL['S07_veras']['f1'])])
    col_hide(bpy.data.collections['SIMC87'], [(PL['S12_clank']['f0'] - 3, PL['S12_clank']['f1'] + 3)])
    col_hide(c, [(PL['S13_hongo']['f0'] - 2, PL['S13_hongo']['f1'] + 3)])

# ------------------------------------------------------------------------------------------------ 3 · barco: escora tras la explosión
def barco():
    B = bpy.data.objects.get('BARCO')
    if not B:
        B = bpy.data.objects.new('BARCO', None); E.objects.link(B)
        for o in E.objects:
            if (o.name.startswith(('bq_', 'bqd_'))) and o.parent is None: o.parent = B
    B.animation_data_clear()
    for f, rx, z in ((1, 0, 0), (F(TT['explota']), 0, 0), (F(TT['explota'] + 1.2), .05, -.8), (F(PL['S14_agua']['t0']), .09, -1.8), (NF, .14, -3.6)):
        B.rotation_euler = (rx, 0, 0); B.location = (0, 0, z); B.keyframe_insert('rotation_euler', frame=f); B.keyframe_insert('location', frame=f)
    # humo negro que sale del barco tras la explosión (copia ligera del humo del hongo, de dibujo)
    h = bpy.data.objects.get('humo_barco')
    if not h and bpy.data.objects.get('hongo87_humo'):
        src = bpy.data.objects['hongo87_humo']; h = src.copy(); h.animation_data_clear(); E.objects.link(h); h.name = 'humo_barco'
        h.parent = None; h.location = (4, 0, 8); h.scale = (.16, .16, .26)
        for cc in list(h.users_collection):
            if cc != E: cc.objects.unlink(h)
    if h:
        key_hide(h, [(PL['S13_hongo']['f1'] + 3, NF + 1)])
        for f, s in ((PL['S13_hongo']['f1'], .10), (NF, .2)):
            h.scale = (s, s, s * 1.6); h.keyframe_insert('scale', frame=f)

# ------------------------------------------------------------------------------------------------ 4 · personajes con secuencia
def mat_seq(name, first_png, corte=None):
    m = bpy.data.materials.get('seq_' + name) or bpy.data.materials.new('seq_' + name); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); bs = t.nodes.new('ShaderNodeBsdfPrincipled')
    tx = t.nodes.new('ShaderNodeTexImage'); tx.name = 'SEQ'
    img = bpy.data.images.load(first_png, check_existing=True); img.source = 'SEQUENCE'; img.alpha_mode = 'STRAIGHT'; tx.image = img; tx.extension = 'CLIP'
    iu = tx.image_user; iu.frame_start = 1; iu.frame_offset = 0; iu.frame_duration = NF; iu.use_auto_refresh = True; iu.use_cyclic = False
    bs.inputs['Roughness'].default_value = .9; bs.inputs['Specular IOR Level'].default_value = 0
    t.links.new(tx.outputs['Color'], bs.inputs['Base Color'])
    tl = t.nodes.new('ShaderNodeBsdfTranslucent'); t.links.new(tx.outputs['Color'], tl.inputs['Color'])
    # 17-12: salían grises (AgX apaga el blanco con poca luz). El dibujo emite un poco de su propio color (colores del dibujo aprobados)
    # y sigue recibiendo la luz y las sombras del escenario (no es pegatina): base + emisión 0.55, sin translúcido.
    t.links.new(tx.outputs['Color'], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = .55
    mx = t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = 0.0; t.links.new(bs.outputs[0], mx.inputs[1]); t.links.new(tl.outputs[0], mx.inputs[2])
    alpha = tx.outputs['Alpha']
    if corte is not None:          # piernas cortadas (sentados en la cabina): alfa 0 por debajo de v = corte
        uvn = t.nodes.new('ShaderNodeTexCoord'); sp = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(uvn.outputs['UV'], sp.inputs[0])
        gt = t.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = corte; t.links.new(sp.outputs['Y'], gt.inputs[0])
        mu = t.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; t.links.new(alpha, mu.inputs[0]); t.links.new(gt.outputs[0], mu.inputs[1]); alpha = mu.outputs[0]
    tr = t.nodes.new('ShaderNodeBsdfTransparent'); ma = t.nodes.new('ShaderNodeMixShader'); t.links.new(alpha, ma.inputs[0])
    t.links.new(tr.outputs[0], ma.inputs[1]); t.links.new(mx.outputs[0], ma.inputs[2]); t.links.new(ma.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'DITHERED'
    except Exception: pass
    return m

def sprite_seq(nombre, who, H, pies, parent=None, corte=None, cam=None):
    old = bpy.data.objects.get('pa_' + nombre)
    if old: bpy.data.objects.remove(old, do_unlink=True)
    k = H / 1700.0; x0, x1 = -700 * k, 700 * k; z0, z1 = -200 * k, 2400 * k      # lienzo 1400×2600, pies en (700, 2400)
    me = bpy.data.meshes.new('pa_' + nombre)
    me.from_pydata([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name='UVMap')
    for lp, c in zip(me.polygons[0].loop_indices, ((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[lp].uv = c
    files = sorted(os.listdir(os.path.join(SEQ, who)))
    me.materials.append(mat_seq(who + ('_c' if corte else ''), os.path.join(SEQ, who, files[0]), corte))
    o = bpy.data.objects.new('pa_' + nombre, me); E.objects.link(o)
    if parent: o.parent = parent
    o.location = pies
    c = o.constraints.new('LOCKED_TRACK'); c.target = cam; c.track_axis = 'TRACK_NEGATIVE_Y'; c.lock_axis = 'LOCK_Z'
    o.visible_shadow = True
    return o

def mat_sombra():
    m = bpy.data.materials.get('sombra_contacto') or bpy.data.materials.new('sombra_contacto'); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); tc = t.nodes.new('ShaderNodeTexCoord'); gr = t.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    t.links.new(tc.outputs['Generated'], gr.inputs[0])
    mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (.5, .5, 0); t.links.new(tc.outputs['Object'], mp.inputs[0]); t.links.new(mp.outputs[0], gr.inputs[0])
    cr = t.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .0; cr.color_ramp.elements[0].color = (0, 0, 0, 1); cr.color_ramp.elements[1].position = .55; cr.color_ramp.elements[1].color = (1, 1, 1, 1)
    t.links.new(gr.outputs['Fac'], cr.inputs[0])
    inv = t.nodes.new('ShaderNodeMath'); inv.operation = 'MULTIPLY'; inv.inputs[1].default_value = .55; t.links.new(cr.outputs['Color'], inv.inputs[0])
    tr = t.nodes.new('ShaderNodeBsdfTransparent'); df = t.nodes.new('ShaderNodeBsdfDiffuse'); df.inputs['Color'].default_value = (0, 0, 0, 1)
    ma = t.nodes.new('ShaderNodeMixShader'); t.links.new(inv.outputs[0], ma.inputs[0]); t.links.new(df.outputs[0], ma.inputs[1]); t.links.new(tr.outputs[0], ma.inputs[2])
    t.links.new(ma.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m

def sombra_contacto(o, r=.55):
    n = 'sc_' + o.name; old = bpy.data.objects.get(n)
    if old: bpy.data.objects.remove(old, do_unlink=True)
    me = bpy.data.meshes.new(n); me.from_pydata([(-r, -r * .6, 0), (r, -r * .6, 0), (r, r * .6, 0), (-r, r * .6, 0)], [], [(0, 1, 2, 3)])
    me.materials.append(mat_sombra()); s = bpy.data.objects.new(n, me); E.objects.link(s)
    s.location = o.matrix_world.translation + Vector((0, 0, .015)); s.visible_shadow = False
    return s

BAJA = 0.28      # 17-12: los pilotos flotaban sobre el asiento; se hunden en él (el cojín de delante tapa el corte de las piernas)
def personajes(cam):
    # pilotos sentados en la cabina (pies y cortes como b87_cupula; H = 1.25)
    pi = sprite_seq('pi', 'pi', 1.25, (-0.42, 3.85, 0.72 - BAJA), parent=A, corte=(2600 - 1800) / 2600, cam=cam)
    cp = sprite_seq('cp', 'cp', 1.25, (0.44, 3.85, 0.76 - BAJA), parent=A, corte=(2600 - 1885) / 2600, cam=cam)
    vent_av = [(PL[n]['f0'] - 3, PL[n]['f1'] + 3) for n in ('S01_gancho', 'S02_cabina', 'S03_bomba', 'S04_cabina', 'S05_suelta', 'S06_bote', 'S07_veras', 'S13_hongo', 'S15_copiloto')]
    for o in (pi, cp): key_hide(o, vent_av); key_hide(o, vent_av, 'hide_viewport')
    # capitán: en la mesa del desayuno, en la borda, en el agua
    out = {}
    for nombre, pies, vents in (('ca7_mesa', (53.6, -2.55, 10.69), [('S08_capitan',)]),
                                ('ca7_borda', (44.0, -11.9, 9.58), [('S10_bombas',), ('S11_rebotes',)]),
                                ('ca7_agua', (40.0, -20.5, -1.15), [('S14_agua',)])):
        o = sprite_seq(nombre, 'ca7', 1.8, pies, cam=cam)
        w = [(PL[v[0]]['f0'] - 3, PL[v[0]]['f1'] + 3) for v in vents]
        key_hide(o, w); key_hide(o, w, 'hide_viewport'); out[nombre] = o
        if nombre != 'ca7_agua':
            s = sombra_contacto(o); key_hide(s, w)
    return pi, cp, out

# ------------------------------------------------------------------------------------------------ 5 · cámara única
def look(p, l, roll=0.0):
    q = (Vector(l) - Vector(p)).to_track_quat('-Z', 'Y')
    if roll: q = q @ Quaternion((0, 0, 1), roll)
    return q

def rel(t, p, l):
    """p y l en coordenadas del avión en el instante t → mundo."""
    loc, rot = avion(t); M = Matrix.Translation(loc) @ rot.to_matrix().to_4x4()
    return M @ Vector(p), M @ Vector(l)

BPOS = {}
LAGO = Vector((600.0, 900.0, 0.0))       # 17-12: el lago de montaña del «Verás» (lejos del barco y de la costa)
LAGO_H = LAGO + Vector((0.0, -54.5, .5))    # en tierra: la orilla está en y = -49,8   # donde está el montañero, en la orilla
CORTES = {'S07_veras'}
PIEDRA_T_REL = 26.25; PIEDRA_FIN = 28.85     # la piedra plana: sale de la mano, 6 rebotes cada vez más cortos, se hunde
PIEDRA_TOQUES = [(26.8, 9.5), (27.45, 15.6), (28.02, 20.2), (28.5, 23.4)]   # 18-12: el usuario quiere 4 rebotes
PIEDRA_P0 = LAGO_H + Vector((.35, .4, 1.25))
def piedra_pos(t):
    p0, t_rel, toques = PIEDRA_P0, PIEDRA_T_REL, PIEDRA_TOQUES
    if t <= t_rel: return p0.copy()
    pts = [(t_rel, 0.0, p0.z)] + [(tk, d, 0.0) for tk, d in toques]
    for (ta, da, za), (tb, db, zb) in zip(pts, pts[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta); hgt = .25 if ta == t_rel else .7 * (db - da) / 8.0
            return Vector((p0.x + .05 * (da + (db - da) * u), p0.y + da + (db - da) * u, za + (zb - za) * u + 4 * hgt * u * (1 - u)))
    u = min(1, (t - toques[-1][0]) / (PIEDRA_FIN - toques[-1][0])); dl = toques[-1][1]
    return Vector((p0.x + .05 * (dl + 1.2 * u), p0.y + dl + 1.2 * u, .02 - .4 * u))
def cam_lago(t):
    """«Verás»: plano medio del montañero → baja a ras de agua y viaja junto a la piedra en cada rebote → se gira al montañero que lo celebra."""
    H = LAGO_H; v = lambda x, y, z: H + Vector((x, y, z))
    def medio(tt):
        w = max(0, min(1, (tt - 25.0) / 1.2)); return v(1.3, -5.6, 1.3).lerp(v(1.1, -5.8, 1.5), w), v(.2, .5, 2.3).lerp(v(.3, 2.0, 2.0), w), 47 + w   # 18-12: más cielo y montañas detrás
    def junto(tt):
        s = piedra_pos(min(tt, PIEDRA_FIN)); g = Vector((s.x, s.y, .22)); return g + Vector((3.0, -2.5, .7)), g + Vector((.15, -.25, .05)), 34
    s_ = piedra_pos(PIEDRA_FIN); sk = Vector((s_.x + 1.0, s_.y + 1.2, 0))
    def vuelta(tt):
        k = max(0, min(1, (tt - 29.3) / 1.7)); return sk + Vector((1.6 + .5 * k, 2.4 + .7 * k, 2.3 + .3 * k)), v(.6, 0, 1.4), 11 - 1.2 * k
    def q(pl): return pl[0], look(pl[0], pl[1]), pl[2]
    def mez(a, b, w):
        pa, qa, fa = q(a); pb, qb, fb = q(b)
        if qa.dot(qb) < 0: qb = -qb
        return pa.lerp(pb, w), qa.slerp(qb, w), fa + (fb - fa) * w
    if t <= 26.2: return q(medio(t))
    if t < 26.8:
        w = ss((t - 26.2) / .6); p, qq, fv = mez(medio(26.2), junto(t), w); return p + Vector((0, 0, 1.2 * math.sin(math.pi * w))), qq, fv   # pasa por encima de la playa
    if t <= 28.8: return q(junto(t))
    if t < 29.3: return mez(junto(t), vuelta(29.3), ss((t - 28.8) / .5))
    return q(vuelta(t))
                  # planos con corte seco a la entrada y a la salida (los 2 cortes del vídeo)
def bomba_reb_pos(f):
    SC.frame_set(f); return bpy.data.objects['bomba_rebote'].matrix_world.translation.copy()

def planos_camara():
    """devuelve {plano: [(t, p, l, fov), ...]} en coordenadas del mundo (los planos 'rel' se calculan cada fotograma)."""
    P = {}
    P['S01_gancho'] = ('rel', [(0, (-6.0, -7.0, .9), (.6, 7, .6), 46), (1, (-4.6, -4.6, 1.7), (.4, 9, .7), 46)])
    P['S02_cabina'] = ('rel', [(0, (1.35, 7.7, 3.0), (.05, 3.9, 1.75), 44), (1, (.85, 7.4, 2.85), (.05, 3.9, 1.7), 44)])
    P['S03_bomba'] = ('rel', [(0, (5.2, -3.5, -2.3), (0, 1.4, -1.8), 46), (1, (4.4, -.6, -2.2), (0, 1.8, -1.8), 46)])
    P['S04_cabina'] = ('rel', [(0, (1.7, 7.0, 2.55), (-.1, 3.9, 1.75), 40), (.5, (.9, 7.5, 2.9), (0, 3.9, 1.75), 40), (1, (.3, 7.7, 3.05), (0, 3.9, 1.8), 40)])
    P['S05_suelta'] = ('rel', [(0, (8.5, -1.0, -2.4), (0, 3.5, -1.3), 50), (1, (9.5, 5.0, -2.2), (0, 11, -2.0), 50)])
    P['S06_bote'] = ('abs', [(0, (9.5, -99, 2.2), (-.5, -82, 3.4), 44), (1, (8.0, -95, 2.8), (-.5, -76, 4.2), 44)])
    H = LAGO_H; v = lambda x, y, z: tuple(H + Vector((x, y, z)))
    # «Verás» = el montañero tira la piedra plana al lago: plano medio → la cámara sube detrás de él y sigue los rebotes
    P['S07_veras'] = ('fn', cam_lago)   # 17-12: el usuario pidió un plano de CÓMO rebota la piedra: la cámara viaja junto a ella a ras de agua
    P['S08_capitan'] = ('abs', [(0, (55.4, -10.6, 12.9), (53.6, -3.0, 11.85), 30), (1, (54.4, -10.0, 12.7), (53.6, -2.8, 11.8), 30)])
    P['S09_redes'] = ('abs', [(0, (21.5, -50.5, 1.9), (13.8, -40.8, .9), 40), (.55, (21.0, -50.0, 1.8), (15.6, -41.6, 1.2), 40), (1, (20.6, -49.4, 1.7), (17.0, -42.2, 1.3), 38)])   # barre de la red al marinero   # 17-12: cerca de la red levantada y del marinero
    P['S10_bombas'] = ('abs', [(0, (46.6, -5.8, 13.1), (36.0, -40, 2.0), 42), (1, (45.8, -6.6, 12.7), (37.0, -40, 1.4), 42)])
    t0, t1 = PL['S11_rebotes']['t0'], PL['S11_rebotes']['t1']; L = t1 - t0
    P['S11_rebotes'] = ('abs', [(0, (45.9, -6.3, 12.9), (35.8, -40, 1.2), 44), ((TT['rebote1'] - t0) / L, (45.8, -6.9, 12.7), (35.4, -40, .9), 40), ((TT['rebote3'] - t0) / L, (44.9, -7.6, 12.2), (38.6, -40, .8), 37),   # 17-12: antes casi quieta 6,8 s
                                ((TT['taza'] - .6 - t0) / L, (45.0, -8.4, 11.9), (43.0, -16.0, 9.6), 38), (1, (44.9, -8.8, 11.6), (43.6, -13.5, 10.2), 36)])
    P['S12_clank'] = ('abs', [(0, (13.5, -25.5, 2.2), (6.6, -13.0, 2.6), 40), (1, (11.0, -21.5, 3.0), (6.9, -13.0, 3.2), 38)])
    cam_h = bpy.data.objects['Camera']; fw = cam_h.matrix_world.to_3x3() @ Vector((0, 0, -1))
    P['S13_hongo'] = ('abs', [(0, (70, -330, 14), tuple(Vector((70, -330, 14)) + fw * 60), 52), (1, (64, -338, 12), tuple(Vector((64, -338, 12)) + fw * 60 + Vector((0, 0, 8))), 56)])
    P['S14_agua'] = ('abs', [(0, (42.4, -25.6, .6), (40, -20.5, .55), 38), (1, (41.4, -24.7, .75), (40, -20.5, .6), 36)])   # más cerca del capitán y su taza
    u_pull = (63.95 - PL['S15_copiloto']['t0']) / (PL['S15_copiloto']['t1'] - PL['S15_copiloto']['t0'])
    P['S15_copiloto'] = ('rel', [(0, (.75, 6.1, 2.15), (.44, 3.85, 1.75), 34), (u_pull, (.65, 5.9, 2.1), (.44, 3.85, 1.75), 34), (1, (10, 34, 7), (0, 0, 0), 48)])
    return P

def pose_plano(P, n, f):
    modo, ks = P[n]
    if modo == 'fn': p, q, fov = ks(tF(f)); return Vector(p), q, fov
    p0 = PL[n]; u = (tF(f) - p0['t0']) / max(.01, p0['t1'] - p0['t0']); u = max(0.0, min(1.0, u))
    for (ua, pa, la, fa), (ub, pb, lb, fb) in zip(ks, ks[1:]):
        if ua <= u <= ub:
            w = ss((u - ua) / max(1e-6, ub - ua)) if len(ks) > 2 else u * .5 + ss(u) * .5   # 2 claves: casi lineal (nunca se para)
            p = Vector(pa).lerp(Vector(pb), w); l = Vector(la).lerp(Vector(lb), w); fov = fa + (fb - fa) * w; break
    else:
        _, p, l, fov = ks[-1]; p, l = Vector(p), Vector(l)
    if modo == 'rel': p, l = rel(tF(f), p, l)
    if modo == 'bomba':
        c = BPOS.get(f) or BPOS.setdefault(f, bomba_reb_pos(f)); p, l = c + Vector(p), c + Vector(l)
    return Vector(p), look(p, l), fov

def animar_camara():
    cam = bpy.data.objects.get('cam87')
    if not cam:
        cam = bpy.data.objects.new('cam87', bpy.data.cameras.new('cam87')); E.objects.link(cam)
    cam.animation_data_clear(); cam.data.animation_data_clear()
    cam.data.sensor_fit = 'VERTICAL'; cam.data.clip_start = .05; cam.data.clip_end = 5000; cam.rotation_mode = 'QUATERNION'
    P = planos_camara(); orden = [p['n'] for p in PLAN['planos']]; W = 3        # barrido: 3 fotogramas a cada lado del cambio
    prevq = None
    for f in range(1, NF + 1):
        i = max(k for k, n in enumerate(orden) if PL[n]['f0'] <= f) if f >= PL[orden[0]]['f0'] else 0
        n = orden[i]
        if i + 1 < len(orden) and f > PL[orden[i + 1]]['f0'] - W - 1:
            a, b = n, orden[i + 1]; fb = PL[b]['f0']
        elif i > 0 and f < PL[n]['f0'] + W:
            a, b = orden[i - 1], n; fb = PL[n]['f0']
        else:
            a = b = None
        if a and (a in CORTES or b in CORTES): a = b = None       # corte seco
        if a:
            pa, qa, fa = pose_plano(P, a, fb - W - 1); pb, qb, fbv = pose_plano(P, b, fb + W)
            w = ss((f - (fb - W - 1)) / (2 * W + 1))
            # arco: la cámara sube un poco en mitad del barrido (no atraviesa el agua ni el casco)
            p = pa.lerp(pb, w) + Vector((0, 0, 6 * math.sin(math.pi * w) if (pa - pb).length > 20 else 0))
            if qa.dot(qb) < 0: qb = -qb
            q = qa.slerp(qb, w); fov = fa + (fbv - fa) * w
        else:
            p, q, fov = pose_plano(P, n, f)
        if prevq is not None and q.dot(prevq) < 0: q = -q
        prevq = q
        cam.location = p; cam.rotation_quaternion = q; cam.data.angle_y = math.radians(fov)
        cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f); cam.data.keyframe_insert('lens', frame=f)
    SC.camera = cam
    return cam

# ------------------------------------------------------------------------------------------------ 6 · todo
def render_cfg():
    SC.render.fps = FPS; SC.frame_start = 1; SC.frame_end = NF
    SC.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
    SC.eevee.taa_render_samples = 12            # 17-12: 24 muestras + desenfoque = 27 s/fotograma (13 h); 12 sin desenfoque = 8,7 s y se ve igual
    SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = 1080, 1920, 100
    SC.render.use_motion_blur = False
    # 18-12: COLOR VIVO de dibujo en todo el vídeo (el usuario: «colores muy secos»; AgX apagaba lo muy iluminado)
    SC.view_settings.view_transform = 'Standard'; SC.view_settings.look = 'Medium High Contrast'; SC.view_settings.exposure = -.5
    ag = bpy.data.materials.get('agua87')
    if ag:
        for n in ag.node_tree.nodes:
            if n.bl_idname == 'ShaderNodeBsdfPrincipled': n.inputs['Specular IOR Level'].default_value = .18; n.inputs['Roughness'].default_value = .12   # el mar ya no se quema de blanco
    SC.render.image_settings.file_format = 'JPEG'; SC.render.image_settings.quality = 92

def ocultar_viejos():
    # sprites y cámaras de las pruebas anteriores (b87_cupula / b87_camaras): fuera del render
    for o in bpy.data.objects:
        if o.name.startswith('pj_'): o.hide_render = o.hide_viewport = True

def cielo():
    # 17-12: el horizonte salía GRIS (azul muy pálido que AgX apaga). Degradado más azul desde el horizonte.
    nt = SC.world.node_tree
    for n in nt.nodes:
        if n.type == 'VALTORGB':
            e = n.color_ramp.elements; e[0].position = 0.0; e[0].color = (.34, .6, .98, 1); e[1].position = .32; e[1].color = (.03, .25, .86, 1)

def montar():
    r = {}
    render_cfg(); ocultar_viejos(); cielo()
    r['efectos'] = mover_efectos(); ventanas_efectos()
    animar_avion(); espuma_helices(); barco()
    cam = animar_camara()
    personajes(cam)
    exec(open(os.path.join(os.path.dirname(bpy.data.filepath), 'b87_props.py'), encoding='utf8').read(), globals()); r['props'] = props()
    SC.frame_set(1)
    return r
