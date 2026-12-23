# 90 · tanques ligeros para three.js: salen de los del 83 (los nuestros) y del 85 (el cazador), sin su cañón (el cañón lo hace campo90.js, que lo pinta,
# lo levanta y lo «borra»), con menos triángulos y agrupados en: casco · torreta · rueda · motriz · tensora · rodillo.
#   python3 tanques90.py   → tanques90.glb
import bpy, os, sys
from mathutils import Vector
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/../../'
bpy.ops.wm.read_factory_settings(use_empty=True)
def carga(f, pre):
    a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); n = [o for o in bpy.data.objects if o not in a]
    d = {}
    for o in n: d[o.name.split('.')[0]] = o
    return d
def sel(L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active = L[0]
def aplica(o): sel([o]); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
def dec(o, r):
    n0 = len(o.data.polygons); sel([o]); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0008); bpy.ops.object.mode_set(mode='OBJECT')
    if r < 1: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = r; bpy.ops.object.modifier_apply(modifier='d')
    print('   ', o.name, n0, '→', len(o.data.polygons))
def fuera(o, cond):
    """borra las piezas sueltas (islas) cuya caja cumple cond(min,max)"""
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0008); bm.verts.ensure_lookup_table(); vis = set(); K = []
    for v in bm.verts:
        if v in vis: continue
        st = [v]; isla = []; vis.add(v)
        while st:
            q = st.pop(); isla.append(q)
            for e in q.link_edges:
                w = e.other_vert(q)
                if w not in vis: vis.add(w); st.append(w)
        mn = Vector([min(q.co[i] for q in isla) for i in range(3)]); mx = Vector([max(q.co[i] for q in isla) for i in range(3)])
        if cond(mn, mx): K += isla
    print('    quita', len(K), 'vértices de', o.name); bmesh.ops.delete(bm, geom=K, context='VERTS'); bm.to_mesh(o.data); bm.free()
def junta(L, nom):
    for o in L: aplica(o)
    sel(L); bpy.ops.object.join(); o = bpy.context.active_object; o.name = nom; return o
out = []
for f, pre, no in ((P + '83_tanque_cadenas/blender/crab83.glb', 'A', ('rotor', 'brazos', 'carga', 'antena')), (P + '85_mina_bailarin/blender/tanque85.glb', 'B', ('canon', 'antena'))):
    d = carga(f, pre); print(pre, sorted(d))
    for k in no:
        if k in d: bpy.data.objects.remove(d.pop(k))
    td = d['torreta_det']; aplica(td)                                # en Blender: x adelante, z arriba, y = -z de three
    if pre == 'A': fuera(td, lambda a, b: b.x > 1.32 and a.x > .6)
    for nom, src in (('rueda', 'rueda_L_0'), ('motriz', 'motriz_L'), ('tensora', 'tensora_L'), ('rodillo', 'rodillo_L_0')):
        o = d[src]; o.location = (0, 0, 0); aplica(o); dec(o, .22 if nom != 'rodillo' else .08); o.name = pre + '_' + nom; out.append(o)
    for k in list(d):
        if k.split('_')[0] in ('rueda', 'motriz', 'tensora', 'rodillo') and d[k] not in out: bpy.data.objects.remove(d.pop(k))
    if pre == 'A':                                                    # remaches que en el 83 tapaban los brazos: aquí flotaban por delante del morro
        for k in ('casco',): aplica(d[k]); fuera(d[k], lambda a, b: (b - a).length < .12 and b.x > 1.35 and a.z > 1.5)
    if pre == 'A':                                                    # fuera la estrella del costado: no se dicen bandos
        for k in ('casco', 'casco_det', 'bogies', 'suspension'):
            if k in d: aplica(d[k]); fuera(d[k], lambda a, b: b.y - a.y < .02 and .4 < b.x - a.x < .8 and abs((a.x + b.x) / 2 + .55) < .12 and abs((a.z + b.z) / 2 - 1.45) < .12)
    cas = junta([d[k] for k in ('casco', 'casco_det', 'bogies', 'suspension') if k in d], pre + '_casco'); dec(cas, .5 if pre == 'A' else .22); out.append(cas)
    tor = junta([d['torreta'], d['torreta_det']], pre + '_torreta'); dec(tor, .8 if pre == 'A' else .35); out.append(tor)
sel(out); bpy.ops.export_scene.gltf(filepath=H + '/tanques90.glb', export_format='GLB', use_selection=True, export_texcoords=False, export_yup=True)
print('ok', os.path.getsize(H + '/tanques90.glb') // 1024, 'KB')
