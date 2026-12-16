# b87_hongo_toon.py — HONGO estilo DIBUJO ANIMADO (Rick's Clips), 16-12-2026. El usuario: «lo quiero más animado, que sea de
# animación, no un vídeo realista». Usa los MISMOS puntos que b87_hongo.py (forma del hongo), pero en vez de volumen de humo:
#   puntos → volumen → MALLA lisa (bultos redondos tipo coliflor de dibujo) → material TOON (2-3 tonos planos, sin degradado realista)
#   - fuego: amarillo / naranja / rojo por zonas, con brillo propio
#   - humo: marrón-ocre plano
#   - vapor de la base: blanco
# Encima, lo que hace Rick en sus explosiones:
#   - destello: bola blanca-amarilla que llena la pantalla un instante (hongo_destello, se anima con su escala)
#   - rayas de chispa: líneas rectas amarillas que salen disparadas desde la base (hongo_rayas)
# Uso: exec de b87_hongo.py con __name__='lib' (lo hace este archivo) y luego toon(); o simplemente exec de este archivo.
import bpy, bmesh, math, random
from mathutils import Vector

B = bpy.path.abspath('//')
_g = {'__name__': 'lib'}
exec(open(B + 'b87_hongo.py', encoding='utf-8').read(), _g)

def gn_toon(mat, voxel=2.6):
    nm = 'GN_toon_' + mat.name
    ng = bpy.data.node_groups.get(nm)
    if ng: bpy.data.node_groups.remove(ng)
    ng = bpy.data.node_groups.new(nm, 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N, L = ng.nodes.new, ng.links.new
    gi = N('NodeGroupInput'); go = N('NodeGroupOutput')
    m2p = N('GeometryNodeMeshToPoints'); ra = N('GeometryNodeInputNamedAttribute'); ra.data_type = 'FLOAT'; ra.inputs['Name'].default_value = 'rad'
    p2v = N('GeometryNodePointsToVolume'); p2v.inputs['Resolution Mode'].default_value = 'Size'; p2v.inputs['Voxel Size'].default_value = voxel
    L(gi.outputs[0], m2p.inputs['Mesh']); L(ra.outputs[0], m2p.inputs['Radius']); L(m2p.outputs[0], p2v.inputs['Points']); L(ra.outputs[0], p2v.inputs['Radius'])
    v2m = N('GeometryNodeVolumeToMesh'); v2m.inputs['Threshold'].default_value = .5
    L(p2v.outputs[0], v2m.inputs['Volume'])
    ss = N('GeometryNodeSetShadeSmooth'); L(v2m.outputs[0], ss.inputs['Geometry'])
    sm = N('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = mat
    L(ss.outputs[0], sm.inputs['Geometry']); L(sm.outputs[0], go.inputs[0])
    return ng

def _toon(name, colores, emision=0.0, escala=.035):
    # Toon BSDF (Cycles) da sombra de corte limpio; el color sale de un ruido grande con rampa CONSTANTE (manchas planas, de dibujo)
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    N, L = t.nodes.new, t.links.new
    out = N('ShaderNodeOutputMaterial'); tc = N('ShaderNodeTexCoord')
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = escala; nz.inputs['Detail'].default_value = 2; nz.inputs['Roughness'].default_value = .4
    L(tc.outputs['Object'], nz.inputs['Vector'])
    cr = N('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; el = cr.color_ramp.elements
    el[0].position = 0; el[0].color = colores[0]; el[1].position = colores[1][0]; el[1].color = colores[1][1]
    for p, c in colores[2:]:
        e = el.new(p); e.color = c
    L(nz.outputs['Fac'], cr.inputs[0])
    toon = N('ShaderNodeBsdfToon'); toon.component = 'DIFFUSE'; toon.inputs['Size'].default_value = .62; toon.inputs['Smooth'].default_value = .06
    L(cr.outputs[0], toon.inputs['Color'])
    if emision:
        em = N('ShaderNodeEmission'); L(cr.outputs[0], em.inputs['Color']); em.inputs['Strength'].default_value = emision
        ad = N('ShaderNodeAddShader'); L(toon.outputs[0], ad.inputs[0]); L(em.outputs[0], ad.inputs[1]); L(ad.outputs[0], out.inputs[0])
    else:
        L(toon.outputs[0], out.inputs[0])
    return m

def mat_fuego_toon():
    return _toon('hongo87_fuego_toon', [(.85, .16, .01, 1), (.45, (1, .38, .02, 1)), (.6, (1, .66, .05, 1)), (.33, (.55, .06, .01, 1))], emision=.55)   # saturado: con más brillo salía crema

def mat_humo_toon():
    return _toon('hongo87_humo_toon', [(.36, .19, .08, 1), (.55, (.52, .3, .13, 1))], emision=.08, escala=.012)   # 2 tonos y manchas grandes (con 3 parecía camuflaje)

def mat_vapor_toon():
    return _toon('hongo87_vapor_toon', [(.86, .9, .95, 1), (.5, (1, 1, 1, 1))], emision=.25)

def rayas(C, n=46, seed=8787):
    # líneas rectas amarillas (como Rick): conos muy finos y largos que salen de la base en todas direcciones, hacia arriba
    random.seed(seed); nm = 'hongo_rayas'
    o = bpy.data.objects.get(nm)
    if o: bpy.data.objects.remove(o, do_unlink=True)
    bm = bmesh.new()
    for i in range(n):
        a = random.uniform(0, 2 * math.pi); el = math.radians(random.uniform(8, 70)); L = random.uniform(60, 150); r0 = random.uniform(1.6, 3.2)   # finas se perdían en la neblina
        d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
        s = C + d * random.uniform(15, 40)
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=r0, radius2=0, depth=L)
        rot = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        bmesh.ops.transform(bm, verts=g['verts'], matrix=rot)
        bmesh.ops.translate(bm, verts=g['verts'], vec=s + d * L / 2)
    me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free()
    m = bpy.data.materials.get('rayas_hongo87') or bpy.data.materials.new('rayas_hongo87'); m.use_nodes = True; t = m.node_tree
    for k in list(t.nodes): t.nodes.remove(k)
    em = t.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (1, .62, .02, 1); em.inputs['Strength'].default_value = 2.2
    out = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(em.outputs[0], out.inputs[0])
    me.materials.append(m); o = bpy.data.objects.new(nm, me); bpy.data.collections['E87'].objects.link(o)
    return o

def destello(C, R=120):
    nm = 'hongo_destello'
    o = bpy.data.objects.get(nm)
    if o: bpy.data.objects.remove(o, do_unlink=True)
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1); me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    m = bpy.data.materials.get('destello_hongo87') or bpy.data.materials.new('destello_hongo87'); m.use_nodes = True; t = m.node_tree
    for k in list(t.nodes): t.nodes.remove(k)
    em = t.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (1, .95, .7, 1); em.inputs['Strength'].default_value = 12
    out = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(em.outputs[0], out.inputs[0])
    me.materials.append(m); o = bpy.data.objects.new(nm, me); bpy.data.collections['E87'].objects.link(o)
    o.location = C; o.scale = (R, R, R); o.hide_render = True        # se enciende y anima en el montaje del plano (escala 0 → R → 0 en 4 fotogramas)
    return o

def toon(CX=0.0, CY=-14.0, t=1.0):
    obs = _g['build'](t, CX=CX, CY=CY)
    mats = {'humo': mat_humo_toon(), 'fuego': mat_fuego_toon(), 'vapor': mat_vapor_toon()}
    for ob in obs:
        part = ob.name.split('_')[-1]
        ob.modifiers['vol'].node_group = gn_toon(mats[part], 2.6 if part != 'vapor' else 3.0)
        ob.hide_render = False
    lt = bpy.data.objects.get('hongo87_luz')
    if lt: lt.hide_render = False; lt.data.energy = 6e6 * t
    C = Vector((CX, CY, 0))
    return obs, rayas(C), destello(C + Vector((0, 0, 40))), C

def anim(F0=200, C=Vector((0.0, -14.0, 0.0))):
    # animación del plano 07 a partir del fotograma F0 (los fotogramas 1-30 son del clank/rebote):
    #   F0..F0+3  destello blanco-amarillo que crece hasta tapar la pantalla y se apaga
    #   F0+1..    el hongo NACE de la base (vacío hongo_raiz en C: escala 0 → sube rápido, el sombrero se abre) y sigue hinchándose despacio
    #   F0+2..    rayas amarillas salen disparadas (escala desde C) y se apagan en F0+16
    sc = bpy.context.scene; E = bpy.data.collections['E87']
    def vacio(nm):
        o = bpy.data.objects.get(nm)
        if o is None: o = bpy.data.objects.new(nm, None); E.objects.link(o)
        o.animation_data_clear(); o.location = C; o.scale = (1, 1, 1); return o
    def hijo(o, p):
        mw = o.matrix_world.copy(); o.parent = p; o.matrix_parent_inverse = p.matrix_world.inverted(); o.matrix_world = mw
    raiz = vacio('hongo_raiz'); bpy.context.view_layer.update()
    for nm in ('hongo87_humo', 'hongo87_fuego', 'hongo87_vapor', 'hongo87_luz'):
        o = bpy.data.objects.get(nm)
        if o: o.parent = None; hijo(o, raiz)
    for f, s in ((F0, (.02, .02, .02)), (F0 + 3, (.25, .25, .45)), (F0 + 8, (.6, .6, .85)), (F0 + 18, (.88, .88, .98)), (F0 + 40, (1, 1, 1)), (F0 + 90, (1.08, 1.08, 1.04))):
        raiz.scale = s; raiz.keyframe_insert('scale', frame=f)
    rv = vacio('hongo_rayas_raiz'); bpy.context.view_layer.update()
    ry = bpy.data.objects['hongo_rayas']; ry.parent = None; hijo(ry, rv)
    for f, s in ((F0 + 1, .01), (F0 + 4, 1.0), (F0 + 10, 1.35), (F0 + 16, 1.5)):
        rv.scale = (s, s, s); rv.keyframe_insert('scale', frame=f)
    for f, h in ((F0, True), (F0 + 2, False), (F0 + 16, True)):
        ry.hide_render = h; ry.keyframe_insert('hide_render', frame=f)
    d = bpy.data.objects['hongo_destello']; d.animation_data_clear()
    for f, R, h in ((F0 - 1, 1, True), (F0, 10, False), (F0 + 2, 160, False), (F0 + 4, 110, False), (F0 + 6, 1, True)):
        d.scale = (R, R, R); d.hide_render = h; d.keyframe_insert('scale', frame=f); d.keyframe_insert('hide_render', frame=f)
    lt = bpy.data.objects.get('hongo87_luz')
    if lt:
        lt.data.animation_data_clear()
        for f, e in ((F0, 0), (F0 + 2, 3e7), (F0 + 8, 8e6), (F0 + 40, 6e6)):
            lt.data.energy = e; lt.data.keyframe_insert('energy', frame=f)
    if sc.frame_end < F0 + 90: sc.frame_end = F0 + 90
    return True

if __name__ != 'lib':
    toon()
    result = {'ok': True}
