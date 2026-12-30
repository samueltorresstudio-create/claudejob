# b87_agua_camara.py — agua del fiordo (lejos: plano con olas de shader; cerca: parche con modificador Ocean), avión agrupado bajo
# un vacío AVION y utilidades de cámara (plano(p, l, fov) con coordenadas three.js de planos87.json → Blender: (x, -z, y)).
import bpy, math
from mathutils import Vector

E = bpy.data.collections['E87']
def T(v): return Vector((v[0], -v[2], v[1]))   # three → blender

def water_mat(name='agua87'):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); out.location = (800, 0)
    bs = t.nodes.new('ShaderNodeBsdfPrincipled'); bs.location = (500, 0)
    bs.inputs['Base Color'].default_value = (.010, .045, .055, 1); bs.inputs['Roughness'].default_value = .035; bs.inputs['IOR'].default_value = 1.333
    bs.inputs['Specular IOR Level'].default_value = .6
    tc = t.nodes.new('ShaderNodeTexCoord'); tc.location = (-1200, 0)
    # olas: tres escalas de ruido + ondas alargadas (viento), sumadas como altura para el relieve
    hs = []
    for i, (sc, st, dist) in enumerate(((.035, 1., .6), (.22, .5, .25), (1.6, .18, .06))):
        n = t.nodes.new('ShaderNodeTexNoise'); n.location = (-900, 300 - i * 250); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 6; n.inputs['Distortion'].default_value = .3
        t.links.new(tc.outputs['Object'], n.inputs['Vector'])
        b = t.nodes.new('ShaderNodeBump'); b.location = (-300 + i * 220, -300); b.inputs['Strength'].default_value = st; b.inputs['Distance'].default_value = dist
        t.links.new(n.outputs['Fac'], b.inputs['Height'])
        if hs: t.links.new(hs[-1].outputs[0], b.inputs['Normal'])
        hs.append(b)
    t.links.new(hs[-1].outputs[0], bs.inputs['Normal'])
    # espuma fina dispersa (vetas) en las crestas: ruido muy contrastado → color blanco y más rugoso
    nf = t.nodes.new('ShaderNodeTexNoise'); nf.location = (-900, -600); nf.inputs['Scale'].default_value = .9; nf.inputs['Detail'].default_value = 12
    t.links.new(tc.outputs['Object'], nf.inputs['Vector'])
    cr = t.nodes.new('ShaderNodeValToRGB'); cr.location = (-600, -600); cr.color_ramp.elements[0].position = .72; cr.color_ramp.elements[1].position = .80
    t.links.new(nf.outputs['Fac'], cr.inputs[0])
    mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.location = (200, 200)
    mx.inputs[6].default_value = (.010, .045, .055, 1); mx.inputs[7].default_value = (.55, .62, .64, 1)
    f = t.nodes.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; f.inputs[1].default_value = .35; f.location = (0, 200)
    t.links.new(cr.outputs[0], f.inputs[0]); t.links.new(f.outputs[0], mx.inputs['Factor']); t.links.new(mx.outputs[2], bs.inputs['Base Color'])
    t.links.new(bs.outputs[0], out.inputs[0])
    return m

def make_water():
    o = bpy.data.objects.get('agua')
    if o: return o
    me = bpy.data.meshes.new('agua'); s = 1600
    me.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)])
    o = bpy.data.objects.new('agua', me); E.objects.link(o); me.materials.append(water_mat()); return o

def group_plane():
    av = bpy.data.objects.get('AVION')
    if av: return av
    av = bpy.data.objects.new('AVION', None); E.objects.link(av)
    for o in E.objects:
        if (o.name.startswith('av_') or o.name.startswith('bomba')) and o.parent is None: o.parent = av
    return av

def plano(p, l, fov=40, name='Camera'):
    cam = bpy.data.objects.get(name)
    if not cam:
        cd = bpy.data.cameras.new(name); cam = bpy.data.objects.new(name, cd); E.objects.link(cam)
    cam.data.sensor_fit = 'VERTICAL'; cam.data.angle_y = math.radians(fov); cam.data.clip_start = .05; cam.data.clip_end = 5000
    P, L = T(p), T(l); cam.location = P
    cam.rotation_euler = (L - P).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = cam; return cam

make_water(); group_plane()
result = {'ok': True}
