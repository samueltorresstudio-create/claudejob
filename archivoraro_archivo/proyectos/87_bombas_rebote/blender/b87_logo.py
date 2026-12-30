# b87_logo.py — logo del canal como INSIGNIA DE ESCUADRILLA pintada en el avión (al usuario le gustó verlo en el 87 v1; ahora mejor hecho):
# costados del fuselaje detrás de la cabina, alas por arriba y deriva. Calcomanías que se pegan a la chapa (shrinkwrap) con pintura algo gastada.
import bpy, bmesh, math, os
from mathutils import Vector
P = r"C:\Users\PC CASA\Documents\archivo raro\archivoraro_archivo\proyectos\87_bombas_rebote\blender"
E = bpy.data.collections['E87']; AV = bpy.data.objects['AVION']
for o in [o for o in E.objects if o.name.startswith('logo87_')]: bpy.data.objects.remove(o, do_unlink=True)

img = bpy.data.images.load(os.path.join(P, 'logo87_insignia.png'), check_existing=True)
m = bpy.data.materials.get('logo87') or bpy.data.materials.new('logo87'); m.use_nodes = True; t = m.node_tree
for n in list(t.nodes): t.nodes.remove(n)
out = t.nodes.new('ShaderNodeOutputMaterial'); out.location = (700, 0)
bs = t.nodes.new('ShaderNodeBsdfPrincipled'); bs.location = (400, 0); bs.inputs['Roughness'].default_value = .5
tx = t.nodes.new('ShaderNodeTexImage'); tx.image = img; tx.location = (-400, 0); tx.extension = 'CLIP'
uv = t.nodes.new('ShaderNodeUVMap'); uv.location = (-650, 0); t.links.new(uv.outputs[0], tx.inputs[0])
# desgaste: ruido fino que «come» un poco la pintura en los bordes de los paneles
nz = t.nodes.new('ShaderNodeTexNoise'); nz.location = (-400, -300); nz.inputs['Scale'].default_value = 60; nz.inputs['Detail'].default_value = 10
cr = t.nodes.new('ShaderNodeValToRGB'); cr.location = (-150, -300); cr.color_ramp.elements[0].position = .28; cr.color_ramp.elements[1].position = .34
t.links.new(nz.outputs['Fac'], cr.inputs[0])
mul = t.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.location = (150, -200)
t.links.new(tx.outputs['Alpha'], mul.inputs[0]); t.links.new(cr.outputs[0], mul.inputs[1])
t.links.new(tx.outputs['Color'], bs.inputs['Base Color']); t.links.new(mul.outputs[0], bs.inputs['Alpha'])
t.links.new(bs.outputs[0], out.inputs[0])

def decal(name, center, normal, up, size, target):
    """disco cuadrado (UV 0..1) en Blender coords, mirando hacia normal, pegado a target con shrinkwrap."""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); n = 16
    c, nv, uv_ = Vector(center), Vector(normal).normalized(), Vector(up).normalized()
    rt = uv_.cross(nv).normalized(); uv_ = nv.cross(rt).normalized()
    vs = {}
    for j in range(n + 1):
        for i in range(n + 1):
            u, v = i / n, j / n; vs[i, j] = bm.verts.new(c + rt * (u - .5) * size + uv_ * (v - .5) * size + nv * .05)
    lay = bm.loops.layers.uv.new('UVMap')
    for j in range(n):
        for i in range(n):
            f = bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
            for lp, (a, b) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): lp[lay].uv = (a / n, b / n)
    bm.to_mesh(me); bm.free(); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); E.objects.link(o)
    sw = o.modifiers.new('pegar', 'SHRINKWRAP'); sw.target = target; sw.wrap_method = 'PROJECT'; sw.use_negative_direction = True; sw.use_positive_direction = True
    sw.offset = .012
    # coordenadas locales del avión (AVION en el origen al crearlas) → emparentar conservando
    o.parent = AV; o.matrix_parent_inverse = AV.matrix_world.inverted()
    return o

fus, alaL, alaR, cola = (bpy.data.objects[n] for n in ('av_fuselaje', 'av_alaL', 'av_alaR', 'av_cola'))
loc0 = AV.location.copy(); AV.location = (0, 0, 0); bpy.context.view_layer.update()
# Blender: x lado, y = -z_three (morro hacia +y), z arriba. Fuselaje: detrás de la cabina (z_three ≈ +0.6 → y ≈ -0.6), centro alto ≈ 0.15
for sd in (-1, 1):
    decal('logo87_fus' + ('L' if sd < 0 else 'R'), (sd * 1.15, -.7, .15), (sd, 0, 0), (0, 0, 1), 1.45, fus)
    decal('logo87_ala' + ('L' if sd < 0 else 'R'), (sd * 7.6, .9, .6), (0, 0, 1), (0, 1, 0), 2.3, alaL if sd < 0 else alaR)
for sd in (-1, 1):
    decal('logo87_cola' + ('L' if sd < 0 else 'R'), (sd * .4, -6.9, 1.9), (sd, 0, 0), (0, 0, 1), 1.15, cola)
AV.location = loc0
result = {'ok': True}
