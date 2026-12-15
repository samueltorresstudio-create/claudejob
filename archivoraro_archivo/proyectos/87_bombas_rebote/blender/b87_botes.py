# b87_botes.py — botes salvavidas de verdad (casco, lona con caballete, remo) en lugar de las cajas de bq_deco. Ejecutar en el Blender abierto.
import bpy, bmesh, math, os
P = r"C:\Users\PC CASA\Documents\archivo raro\archivoraro_archivo\proyectos\87_bombas_rebote\blender"
E = bpy.data.collections['E87']
old = bpy.data.objects.get('bqd_botes')
if old: bpy.data.objects.remove(old, do_unlink=True)
exec(open(os.path.join(P, 'obj_base.py'), encoding='utf-8').read())
o = Obj('bqd_botes', True); o.bev = 0
mb, ml, mm = bpy.data.materials['bq_bote'], bpy.data.materials['bq_lona'], bpy.data.materials['bq_madera']
def boat(cx, cy, cz, L=5.2, W=1.7, H=.9):
    rings = []
    for k in range(11):
        u = k / 10; x = cx - L / 2 + L * u; s = math.sin(u * math.pi) ** .6
        rings.append([(x, cy + H * .5 - H * math.sin(math.pi * j / 8) * (.35 + .65 * s), cz + W / 2 * s * math.cos(math.pi * j / 8)) for j in range(9)])
    V = [[o.bm.verts.new(p) for p in r] for r in rings]
    for a, b in zip(V[:-1], V[1:]):
        for i in range(8): o.bm.faces.new((a[i], b[i], b[i + 1], a[i + 1])).material_index = o.mi(mb)
    top = [[o.bm.verts.new((rr[0][0], rr[0][1] + .12 + .22 * math.sin(k / 10 * math.pi), cz + (rr[0][2] - cz) * 1.02)), o.bm.verts.new((rr[0][0], rr[0][1] + .3 * math.sin(k / 10 * math.pi) + .1, cz)),
            o.bm.verts.new((rr[-1][0], rr[0][1] + .12 + .22 * math.sin(k / 10 * math.pi), cz + (rr[-1][2] - cz) * 1.02))] for k, rr in enumerate(rings)]
    for a, b in zip(top[:-1], top[1:]):
        for i in range(2): o.bm.faces.new((a[i], b[i], b[i + 1], a[i + 1])).material_index = o.mi(ml)
    o.cyl((cx - L * .45, cy + .55, cz + .3), (cx + L * .45, cy + .62, cz + .3), .04, mm, seg=5)
for x in (-10, -4, 2):
    for sd in (-1, 1): boat(x, 15.0, sd * 6.4)
ob = o.finish(); E.objects.link(ob); bpy.context.scene.collection.objects.unlink(ob)
d = bpy.data.objects['bq_deco']; me = d.data; bm = bmesh.new(); bm.from_mesh(me)
idx = [i for i, m in enumerate(me.materials) if m and m.name in ('bq_bote', 'bq_lona')]
bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in idx], context='FACES_ONLY')
bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
bm.to_mesh(me); bm.free()
