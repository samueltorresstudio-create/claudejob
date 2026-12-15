# b87_bomba_fix.py — los aros de los extremos de la bomba salían como ASAS de olla (el toro de obj_base con axis='X' no gira alrededor de x).
# Se borran y se ponen bien: aro de refuerzo alrededor del eje de giro (x) en cada tapa + tapa plana con tornillos. Blender coords (eje de giro = x).
import bpy, bmesh, math
from mathutils import Matrix, Vector
ob = bpy.data.objects['bomba']; me = ob.data
bm = bmesh.new(); bm.from_mesh(me)
ia = [i for i, m in enumerate(me.materials) if m and m.name == 'bomba_aro']
if ia:
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in ia], context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    k = ia[0]
else:
    me.materials.append(bpy.data.materials['bomba_aro']); k = len(me.materials) - 1
def ring_x(x, R, r, seg=32, sides=8):
    vs = []
    for i in range(seg):
        a = i / seg * 2 * math.pi; ring = []
        for j in range(sides):
            b = j / sides * 2 * math.pi
            rr = R + r * math.cos(b); ring.append(bm.verts.new((x + r * math.sin(b), rr * math.cos(a), rr * math.sin(a))))
        vs.append(ring)
    for i in range(seg):
        for j in range(sides):
            f = bm.faces.new((vs[i][j], vs[(i + 1) % seg][j], vs[(i + 1) % seg][(j + 1) % sides], vs[i][(j + 1) % sides])); f.material_index = k; f.smooth = True
for x in (-.8, .8):
    ring_x(x, .74, .07)
    for i in range(8):     # tornillos de la tapa
        a = i / 8 * 2 * math.pi
        r = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.045)
        bmesh.ops.translate(bm, verts=r['verts'], vec=(x * 1.02, .5 * math.cos(a), .5 * math.sin(a)))
        for v in r['verts']:
            for f in v.link_faces: f.material_index = k
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(me); bm.free()
result = {'ok': True}
