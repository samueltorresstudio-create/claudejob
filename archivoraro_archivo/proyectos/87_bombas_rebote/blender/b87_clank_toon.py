# b87_clank_toon.py — pasa el CLANK a estilo dibujo animado (Rick's Clips, análisis 15-12): se ejecuta DESPUÉS de b87_clank_sim.py.
# - Agua de la sim: turquesa limpia y opaca abajo y BLANCA MACIZA en lo que salta por encima del mar (salpicadura de dibujo), sin transparencia realista.
# - Gotas y espuma: blancas puras.
# - Chispas: trazos finos y largos amarillo-blanco (líneas de velocidad), no conos naranjas realistas.
# - Estrella de impacto blanca-amarilla en el casco (2 fotogramas) y grietas negras dibujadas que se quedan.
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
WALL = -12.15; X0 = 6.0; HIT = 12
hp = Vector((X0, WALL - .02, .45 + .3))
# el casco REAL está más fuera que la pared de la sim (y ≈ -12.56 a z .75, se abre hacia arriba): estrella, grietas y chispas van en su
# superficie, inclinadas como el casco (-0.22 rad en x). La estrella va un poco por DELANTE (dibujo animado: tapa el golpe, no se esconde).
HULL = Vector((X0, -12.6, 1.0)); TILT = (-0.22, 0, 0)
col = bpy.data.collections['SIMC87']

def kill(n):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)

def agua_toon():
    m = bpy.data.materials.get('agua_toon87') or bpy.data.materials.new('agua_toon87'); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); bs = t.nodes.new('ShaderNodeBsdfPrincipled')
    geo = t.nodes.new('ShaderNodeNewGeometry'); sx = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(geo.outputs['Position'], sx.inputs[0])
    mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .08; mr.inputs['From Max'].default_value = .32
    t.links.new(sx.outputs['Z'], mr.inputs['Value'])
    rp = t.nodes.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements
    e[0].position = 0; e[0].color = (.02, .42, .55, 1); e[1].position = .5; e[1].color = (1, 1, 1, 1)
    rp.color_ramp.interpolation = 'CONSTANT'   # corte limpio: o mar o espuma blanca, como dibujado
    t.links.new(mr.outputs['Result'], rp.inputs[0]); t.links.new(rp.outputs['Color'], bs.inputs['Base Color'])
    # la espuma blanca brilla un poco para que sea blanco puro también en sombra
    t.links.new(mr.outputs['Result'], bs.inputs['Emission Strength']); t.links.new(rp.outputs['Color'], bs.inputs['Emission Color'])
    bs.inputs['Roughness'].default_value = .25; bs.inputs['Coat Weight'].default_value = .4
    t.links.new(bs.outputs[0], out.inputs[0]); return m

def blanco(name):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (1, 1, 1, 1); b.inputs['Roughness'].default_value = .4
    b.inputs['Transmission Weight'].default_value = 0; b.inputs['Alpha'].default_value = 1
    b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = .6
    return m

def aplicar():
    dom = bpy.data.objects.get('dominio_clank') or next(o for o in col.objects if any(md.type == 'FLUID' and md.fluid_type == 'DOMAIN' for md in o.modifiers))
    dom.data.materials.clear(); dom.data.materials.append(agua_toon())
    mb = blanco('espuma_toon87')
    for n in ('gota87', 'espuma87_obj'):
        o = bpy.data.objects.get(n)
        if o: o.data.materials.clear(); o.data.materials.append(mb)
    # chispas: trazos finos
    ch = bpy.data.objects['chispa']; sk = ch.data; bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=5, radius1=.07, radius2=.0, depth=9)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, 'Y')); bm.to_mesh(sk); bm.free()
    cb = bpy.data.materials['chispa87'].node_tree.nodes['Principled BSDF']
    cb.inputs['Base Color'].default_value = (1, .75, .1, 1); cb.inputs['Emission Color'].default_value = (1, .7, .05, 1); cb.inputs['Emission Strength'].default_value = 6
    st = bpy.data.objects['emisor_chispas'].particle_systems[0].settings; st.count = 220; st.size_random = .4; st.lifetime = 7; st.particle_size = .11; st.normal_factor = 11
    se = bpy.data.objects['emisor_chispas']; se.location = HULL - Vector((0, .3, 0)); se.rotation_euler = TILT
    lo = bpy.data.objects.get('destello_clank')
    if lo: lo.location = HULL - Vector((0, .8, 0))
    # estrella de impacto
    kill('estrella_clank'); n = 10; pts = []
    for i in range(2 * n):
        r = 1.0 if i % 2 == 0 else .38; a = math.pi * i / n + .2
        pts.append((r * math.cos(a), 0, r * math.sin(a)))
    me = bpy.data.meshes.new('estrella_clank'); me.from_pydata([(0, 0, 0)] + pts, [], [(0, i + 1, (i + 1) % (2 * n) + 1) for i in range(2 * n)])
    ms = bpy.data.materials.get('estrella87') or bpy.data.materials.new('estrella87'); ms.use_nodes = True; b = ms.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (1, .8, .15, 1); b.inputs['Emission Color'].default_value = (1, .78, .12, 1); b.inputs['Emission Strength'].default_value = 12
    me.materials.append(ms); est = bpy.data.objects.new('estrella_clank', me); col.objects.link(est); est.location = HULL - Vector((-.35, .55, -.25)); est.rotation_euler = TILT
    est.visible_shadow = False
    for f, s in ((HIT - 1, 0), (HIT, 1.9), (HIT + 1, 1.5), (HIT + 2, .6), (HIT + 3, 0)):
        est.scale = (s, s, s); est.keyframe_insert('scale', frame=f)
    # grietas negras dibujadas en el casco (se quedan): ramas en zigzag desde el punto del golpe
    kill('grietas_clank'); random.seed(87)
    cu = bpy.data.curves.new('grietas_clank', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .011; cu.bevel_resolution = 1
    for k in range(7):
        a = 2 * math.pi * k / 7 + random.uniform(-.3, .3); L = random.uniform(.5, 1.0); p = [Vector((0, 0, 0))]
        for j in range(4):
            a2 = a + random.uniform(-.5, .5); p.append(p[-1] + Vector((math.cos(a2), 0, math.sin(a2))) * L / 4)
        sp = cu.splines.new('POLY'); sp.points.add(len(p) - 1)
        for i, q in enumerate(p): sp.points[i].co = (q.x, q.y, q.z, 1)
    mg = bpy.data.materials.get('grieta87') or bpy.data.materials.new('grieta87'); mg.use_nodes = True
    mg.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.01, .01, .012, 1)
    cu.materials.append(mg); gr = bpy.data.objects.new('grietas_clank', cu); col.objects.link(gr); gr.location = HULL + Vector((.9, -.12, .75)); gr.rotation_euler = TILT   # encima de la línea de agua, a un lado de la bomba (que no parezca un arbolito en el agua)
    for f, s in ((HIT - 1, 0), (HIT, 1.3)):
        gr.scale = (s, s, s); gr.keyframe_insert('scale', frame=f)
    return dom.name

result = {'dominio': aplicar()}

# ---- PROTAGONISMO (16-12): marinero asomado a un ojo de buey del casco, encima de la bomba. Antes del golpe mira tranquilo
# (k_chulo) y en el golpe pone cara de susto (k_sorpresa). Disco del tamaño del cristal con la cabeza del sprite mapeada; fondo azul
# oscuro del interior; brillo de cristal por encima. Sprites: three/sprites87_clank.json → mr_ojobuey_*.png
def marinero_ojo_buey(SP=r"C:\Users\PC CASA\AppData\Local\Temp\claude\s\544784292042\scratchpad\sprites87"):
    import os
    C = Vector((7.2, -13.356, 4.4)); R = .19
    def mat(name, png):
        m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree
        for n in list(t.nodes): t.nodes.remove(n)
        out = t.nodes.new('ShaderNodeOutputMaterial'); bs = t.nodes.new('ShaderNodeBsdfPrincipled')
        tx = t.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(os.path.join(SP, png), check_existing=True); tx.extension = 'CLIP'
        mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = (.05, .07, .11, 1)
        t.links.new(tx.outputs['Alpha'], mx.inputs['Factor']); t.links.new(tx.outputs['Color'], mx.inputs['B'])
        t.links.new(mx.outputs['Result'], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = .08; bs.inputs['Coat Weight'].default_value = .6
        t.links.new(bs.outputs[0], out.inputs[0]); return m
    def disco(name, png):
        kill(name); bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=R)
        bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, 'X'))
        me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); uv = me.uv_layers.new(name='UVMap'); S = 300
        for p in me.polygons:
            for li in p.loop_indices:
                v = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = ((695 - v.x / R * S) / 1400, 1 - (775 - v.z / R * S) / 2300)
        me.materials.append(mat('m_' + name, png)); ob = bpy.data.objects.new(name, me); col.objects.link(ob); ob.location = C; return ob
    a = disco('ojobuey_mr_normal', 'mr_ojobuey_normal.png'); b = disco('ojobuey_mr_susto', 'mr_ojobuey_sorpresa.png')
    for ob, vis in ((a, (True, False)), (b, (False, True))):
        for f, hidden in ((HIT - 1, not vis[0]), (HIT, not vis[1])):
            ob.hide_render = hidden; ob.keyframe_insert('hide_render', frame=f)
