# b87_clank_toon.py — pasa el CLANK a estilo dibujo animado (Rick's Clips, análisis 15-12): se ejecuta DESPUÉS de b87_clank_sim.py.
# - Agua de la sim: turquesa limpia y opaca abajo y BLANCA MACIZA en lo que salta por encima del mar (salpicadura de dibujo), sin transparencia realista.
# - Gotas y espuma: blancas puras.
# - Chispas: trazos finos y largos amarillo-blanco (líneas de velocidad), no conos naranjas realistas.
# - Estrella de impacto blanca-amarilla en el casco (2 fotogramas) y grietas negras dibujadas que se quedan.
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
WALL = -12.15; X0 = 6.0; HIT = 12
hp = Vector((X0, WALL - .02, .45 + .3))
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
    cb.inputs['Base Color'].default_value = (1, .95, .55, 1); cb.inputs['Emission Color'].default_value = (1, .88, .35, 1); cb.inputs['Emission Strength'].default_value = 25
    st = bpy.data.objects['emisor_chispas'].particle_systems[0].settings; st.count = 90; st.size_random = .3; st.lifetime = 6
    # estrella de impacto
    kill('estrella_clank'); n = 10; pts = []
    for i in range(2 * n):
        r = 1.0 if i % 2 == 0 else .38; a = math.pi * i / n + .2
        pts.append((r * math.cos(a), 0, r * math.sin(a)))
    me = bpy.data.meshes.new('estrella_clank'); me.from_pydata([(0, 0, 0)] + pts, [], [(0, i + 1, (i + 1) % (2 * n) + 1) for i in range(2 * n)])
    ms = bpy.data.materials.get('estrella87') or bpy.data.materials.new('estrella87'); ms.use_nodes = True; b = ms.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (1, .97, .75, 1); b.inputs['Emission Color'].default_value = (1, .95, .6, 1); b.inputs['Emission Strength'].default_value = 30
    me.materials.append(ms); est = bpy.data.objects.new('estrella_clank', me); col.objects.link(est); est.location = hp - Vector((0, .03, 0))
    est.visible_shadow = False
    for f, s in ((HIT - 1, 0), (HIT, 1.5), (HIT + 1, 1.1), (HIT + 2, .4), (HIT + 3, 0)):
        est.scale = (s, s, s); est.keyframe_insert('scale', frame=f)
    # grietas negras dibujadas en el casco (se quedan): ramas en zigzag desde el punto del golpe
    kill('grietas_clank'); random.seed(87)
    cu = bpy.data.curves.new('grietas_clank', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .018; cu.bevel_resolution = 1
    for k in range(7):
        a = 2 * math.pi * k / 7 + random.uniform(-.3, .3); L = random.uniform(.5, 1.0); p = [Vector((0, 0, 0))]
        for j in range(4):
            a2 = a + random.uniform(-.5, .5); p.append(p[-1] + Vector((math.cos(a2), 0, math.sin(a2))) * L / 4)
        sp = cu.splines.new('POLY'); sp.points.add(len(p) - 1)
        for i, q in enumerate(p): sp.points[i].co = (q.x, q.y, q.z, 1)
    mg = bpy.data.materials.get('grieta87') or bpy.data.materials.new('grieta87'); mg.use_nodes = True
    mg.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.01, .01, .012, 1)
    cu.materials.append(mg); gr = bpy.data.objects.new('grietas_clank', cu); col.objects.link(gr); gr.location = hp - Vector((0, .015, 0))
    for f, s in ((HIT - 1, 0), (HIT, 1)):
        gr.scale = (s, s, s); gr.keyframe_insert('scale', frame=f)
    return dom.name

result = {'dominio': aplicar()}
