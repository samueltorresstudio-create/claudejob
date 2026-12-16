# b87_hongo.py — HONGO de fuego realista (el usuario, 15-12-2026: «la seta no me gusta, muchos círculos apilados; totalmente realista»).
# Volumen de verdad: miles de «bolas de humo» (puntos con radio) repartidas en tallo, sombrero que se enrolla, anillo de condensación y
# oleada en la base → Geometry Nodes «Points to Volume» → Principled Volume con ruido (coliflor) y fuego por dentro (cuerpo negro).
# Parámetro t (0..1): crecimiento del hongo para animarlo (t=1 → hongo completo). Blender coords: z arriba. Centro en (CX, CY).
import bpy, math, random
from mathutils import Vector

def build(t=1.0, CX=0.0, CY=8.0, H=165.0, seed=87, name='hongo87'):
    E = bpy.data.collections['E87']
    old = bpy.data.objects.get(name)
    if old: bpy.data.objects.remove(old, do_unlink=True)
    random.seed(seed)
    pts, rad, heat = [], [], []
    def add(p, r, h): pts.append(p); rad.append(r); heat.append(h)
    top = H * (.35 + .65 * t)                 # altura del centro del sombrero
    capR = 52 * (.4 + .6 * t)                 # radio del sombrero (anillo)
    tube = 26 * (.5 + .5 * t)                 # grosor del anillo del sombrero
    # TALLO: columna que se ensancha arriba, con bolas grandes y pequeñas (turbulencia)
    for i in range(3600):
        u = random.random() ** .9; z = u * top * .92
        R = 10 + 5 * u + 22 * max(0, u - .82) * 5
        a = random.uniform(0, 2 * math.pi); rr = R * math.sqrt(random.random())
        add((CX + rr * math.cos(a), CY + rr * math.sin(a), z), random.uniform(4, 9) * (1 + .3 * u), .95 - .3 * u)
    # SOMBRERO: toro que se enrolla (los puntos giran alrededor del anillo), más denso y caliente por dentro
    for i in range(9000):
        a = random.uniform(0, 2 * math.pi); b = random.uniform(0, 2 * math.pi)
        r = tube * math.sqrt(random.random())
        x = (capR + r * math.cos(b)) * math.cos(a); y = (capR + r * math.cos(b)) * math.sin(a); z = top + r * math.sin(b) * .8
        add((CX + x, CY + y, z), random.uniform(4.5, 10), (.3 if (r > .8 * tube and math.sin(b) > .2) else .95 - .3 * r / tube))
    # cúpula que cierra el sombrero por arriba
    for i in range(2600):
        a = random.uniform(0, 2 * math.pi); rr = (capR + tube * .3) * math.sqrt(random.random())
        z = top + tube * .55 + 18 * (1 - (rr / (capR + tube)) ** 2) * t + random.uniform(-6, 6)
        add((CX + rr * math.cos(a), CY + rr * math.sin(a), z), random.uniform(5, 11), .3 if z > top + tube * .55 + 10 * t else .8)
    # ANILLO DE CONDENSACIÓN alrededor del tallo (blanco, fino)
    if False:
        for i in range(1600):
            a = random.uniform(0, 2 * math.pi); R = capR * .78 + random.uniform(-3, 3)
            add((CX + R * math.cos(a), CY + R * math.sin(a), top * .55 + random.uniform(-3, 3)), random.uniform(2.5, 4.5), -1.0)   # -1 = vapor blanco
    # OLEADA DE LA BASE: rosco bajo y ancho de vapor y humo sobre el agua
    for i in range(3200):
        a = random.uniform(0, 2 * math.pi); R = (25 + 100 * t) * (.55 + .45 * math.sqrt(random.random()))
        add((CX + R * math.cos(a), CY + R * math.sin(a), random.uniform(0, 14 + 10 * t)), random.uniform(5, 11), -.6 if random.random() < .25 else (.7 if R < 60 else .4))
    # tres objetos (humo, fuego, vapor), cada uno con SUS puntos y un nodo sencillo puntos → volumen (sin filtros en los nodos:
    # en Blender 5.3 «Join Geometry» de volúmenes y los filtros por atributo daban volúmenes vacíos o sin tallo)
    groups = {'humo': [k for k in range(len(pts)) if -.3 < heat[k] <= .55], 'fuego': [k for k in range(len(pts)) if heat[k] > .55],
              'vapor': [k for k in range(len(pts)) if heat[k] < -.3]}
    mats = {'humo': mat_humo(), 'fuego': mat_fuego(), 'vapor': mat_vapor()}
    obs = []
    for part, idx in groups.items():
        nm = name + '_' + part
        old = bpy.data.objects.get(nm)
        if old: bpy.data.objects.remove(old, do_unlink=True)
        me = bpy.data.meshes.new(nm); me.from_pydata([pts[k] for k in idx], [], [])
        ar = me.attributes.new('rad', 'FLOAT', 'POINT'); ar.data.foreach_set('value', [rad[k] * (.8 if part == 'fuego' else 1) for k in idx])
        ob = bpy.data.objects.new(nm, me); E.objects.link(ob)
        mod = ob.modifiers.new('vol', 'NODES'); mod.node_group = gn_points_volume(mats[part])   # el volumen NUEVO no hereda el material del objeto
        obs.append(ob)
    lt = bpy.data.objects.get(name + '_luz')
    if lt is None:
        ld = bpy.data.lights.new(name + '_luz', 'POINT'); lt = bpy.data.objects.new(name + '_luz', ld); E.objects.link(lt)
    lt.location = (CX, CY, top * .8); lt.data.color = (1, .55, .2); lt.data.energy = 1.5e7 * t; lt.data.shadow_soft_size = 40
    return obs

def gn_points_volume(mat):
    nm = 'GN_vol_' + mat.name
    ng = bpy.data.node_groups.get(nm)
    if ng: return ng
    ng = bpy.data.node_groups.new(nm, 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N, L = ng.nodes.new, ng.links.new
    gi = N('NodeGroupInput'); go = N('NodeGroupOutput')
    m2p = N('GeometryNodeMeshToPoints'); ra = N('GeometryNodeInputNamedAttribute'); ra.data_type = 'FLOAT'; ra.inputs['Name'].default_value = 'rad'
    p2v = N('GeometryNodePointsToVolume'); p2v.inputs['Resolution Mode'].default_value = 'Size'; p2v.inputs['Voxel Size'].default_value = 2.2
    L(gi.outputs[0], m2p.inputs['Mesh']); L(ra.outputs[0], m2p.inputs['Radius']); L(m2p.outputs[0], p2v.inputs['Points']); L(ra.outputs[0], p2v.inputs['Radius'])
    sm = N('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = mat
    L(p2v.outputs[0], sm.inputs['Geometry']); L(sm.outputs[0], go.inputs[0])
    return ng

def _vol_mat(name):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); out.location = (700, 0)
    pv = t.nodes.new('ShaderNodeVolumePrincipled'); pv.location = (400, 0); t.links.new(pv.outputs[0], out.inputs['Volume'])
    tc = t.nodes.new('ShaderNodeTexCoord'); tc.location = (-900, 0)
    nz = t.nodes.new('ShaderNodeTexNoise'); nz.location = (-650, 0); nz.inputs['Scale'].default_value = .06; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = .62
    t.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    at = t.nodes.new('ShaderNodeAttribute'); at.attribute_type = 'GEOMETRY'; at.attribute_name = 'density'; at.location = (-650, 300)
    mr = t.nodes.new('ShaderNodeMapRange'); mr.location = (-400, 0); mr.inputs[1].default_value = .44; mr.inputs[2].default_value = .58
    t.links.new(nz.outputs['Fac'], mr.inputs[0])
    mu = t.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.location = (-150, 150)
    t.links.new(at.outputs['Fac'], mu.inputs[0]); t.links.new(mr.outputs[0], mu.inputs[1])
    return m, t, pv, mu, tc

def mat_humo():
    m, t, pv, mu, tc = _vol_mat('hongo87_humo')
    k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = .35; t.links.new(mu.outputs[0], k.inputs[0]); t.links.new(k.outputs[0], pv.inputs['Density'])
    # color: marrón tostado arriba, gris carbón en el tallo (según altura)
    sep = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'], sep.inputs[0])
    mrz = t.nodes.new('ShaderNodeMapRange'); mrz.inputs[1].default_value = 40; mrz.inputs[2].default_value = 240; t.links.new(sep.outputs['Z'], mrz.inputs[0])
    cr = t.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (.30, .14, .06, 1); cr.color_ramp.elements[1].color = (.20, .08, .03, 1)
    t.links.new(mrz.outputs[0], cr.inputs[0]); t.links.new(cr.outputs[0], pv.inputs['Color'])
    pv.inputs['Anisotropy'].default_value = .3
    return m

def mat_fuego():
    # estilo Rick's Clips: fuego OPACO que brilla por fuera (si no, la luz se acumula en 100 m y sale lavado/blanco);
    # color por zonas con un segundo ruido: huecos rojo oscuro, bolitas naranjas, crestas amarillas
    m, t, pv, mu, tc = _vol_mat('hongo87_fuego')
    k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = 2.0; t.links.new(mu.outputs[0], k.inputs[0]); t.links.new(k.outputs[0], pv.inputs['Density'])
    pv.inputs['Color'].default_value = (.05, .02, .01, 1); pv.inputs['Blackbody Intensity'].default_value = 0
    n2 = t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = .075; n2.inputs['Detail'].default_value = 6; n2.inputs['Roughness'].default_value = .55
    t.links.new(tc.outputs['Object'], n2.inputs['Vector'])
    cr = t.nodes.new('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    el[0].position = .36; el[0].color = (.25, .015, 0, 1); el[1].position = .62; el[1].color = (1, .55, .08, 1)
    e = el.new(.48); e.color = (1, .22, .01, 1); e = el.new(.72); e.color = (1, .85, .35, 1)
    t.links.new(n2.outputs['Fac'], cr.inputs[0]); t.links.new(cr.outputs[0], pv.inputs['Emission Color'])
    es = t.nodes.new('ShaderNodeMath'); es.operation = 'MULTIPLY'; es.inputs[1].default_value = 2.2   # × densidad: sin brillo fuera del humo
    t.links.new(mu.outputs[0], es.inputs[0]); t.links.new(es.outputs[0], pv.inputs['Emission Strength'])
    return m

def mat_vapor():
    m, t, pv, mu, tc = _vol_mat('hongo87_vapor')
    k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = .12; t.links.new(mu.outputs[0], k.inputs[0]); t.links.new(k.outputs[0], pv.inputs['Density'])
    pv.inputs['Color'].default_value = (1, 1, 1, 1)   # sin emisión: en Principled Volume la emisión NO va multiplicada por la densidad (ilumina toda la caja)
    return m

if __name__ != 'lib': ob = build(1.0, CX=0.0, CY=-14.0)
result = {'obs': [o.name for o in ob]} if __name__ != 'lib' else {}

# plano 07 (15/16-12-2026): cámara plano((70,14,330),(10,95,0),52) y el avión huyendo POR DELANTE del hongo (enseña la panza al ladearse).
# En pantalla queda en (0.36, 0.49) a ~72 m. La cúpula vieja (av_cabina, av_marcos) va oculta: se usa cupula87.
def avion_plano07():
    import math
    A = bpy.data.objects['AVION']; A.location = (52, -262, 30); A.rotation_euler = (0.12, -0.45, math.pi + 0.55); A.hide_render = False
    for o in A.children: o.hide_render = o.name in ('av_cabina', 'av_marcos')
