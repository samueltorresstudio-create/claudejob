# b87_clank_sim.py — EFECTO CLANK: la bomba llega rodando sobre el agua, golpea el casco del acorazado (chispas + destello),
# rebota un palmo, cae pegada al casco y se hunde levantando agua que trepa por la chapa (Mantaflow; el borde +y del dominio es el casco).
# Casco en Blender y ≈ -12.1 cerca de x = 6 (three z = +12). La bomba avanza hacia +y. Mismo uso que b87_rebote_sim.py (REPLAY, frame_set 1..N).
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix

CACHE = r"C:\Users\PC CASA\AppData\Local\Temp\claude\s\544784292042\scratchpad\cache_clank87"
WALL = -12.15; X0 = 6.0
col = bpy.data.collections.get('SIMC87') or bpy.data.collections.new('SIMC87')
if col.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(col)
for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)

def box(name, center, size):
    me = bpy.data.meshes.new(name); x, y, z = [s / 2 for s in size]
    v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me.from_pydata(v, [], f); o = bpy.data.objects.new(name, me); o.location = center; col.objects.link(o); return o

HIT = 12   # fotograma del golpe
def traj(f):
    if f <= HIT:   # llega rodando, cada vez más cerca, con un último saltito
        y = WALL - .87 - (HIT - f) * .45; z = .45 + .5 * math.sin(min(1, (HIT - f) / 6) * math.pi)
        return Vector((X0, y, z)), -(f - 1) * .7
    u = f - HIT    # rebota un palmo hacia atrás y cae pegada al casco, se hunde
    y = WALL - .87 - .25 * math.sin(min(1, u / 6) * math.pi / 2); z = .45 + .25 * u - .05 * u * u
    # 16-12: se hunde más despacio y se queda a z -0.9 (antes llegaba a -3 y chocaba con el fondo de la caja → el agua se disparaba en f18)
    return Vector((X0, y, max(z, -0.9))), -(HIT - 1) * .7 - u * .25

piv = bpy.data.objects.new('bomba_clank', None); col.objects.link(piv)
for s in (bpy.data.objects['bomba'], bpy.data.objects['bomba_det']):
    c = bpy.data.objects.new(s.name + '_clk', s.data); col.objects.link(c); c.parent = piv
em = bpy.data.meshes.new('effc'); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=.86, radius2=.86, depth=1.7)
bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, 'Y')); bm.to_mesh(em); bm.free()
eff = bpy.data.objects.new('bomba_efector_clk', em); col.objects.link(eff); eff.parent = piv; eff.hide_render = True; eff.display_type = 'WIRE'
for f in range(1, 31):
    p, r = traj(f); piv.location = p; piv.rotation_euler = (r, 0, 0)
    piv.keyframe_insert('location', frame=f); piv.keyframe_insert('rotation_euler', frame=f)

# dominio: x 0..12, y de -24 al casco, z -2.5..8.5 ; borde del casco (+y) y fondo con colisión, el resto abierto
dom = box('dominio_clank', Vector((X0, (WALL - 12) / 2 + WALL / 2 - WALL / 2, 3.0)), (12, 12, 11)); dom.location.y = WALL - 6; dom.display_type = 'WIRE'
liq = box('agua_inicial_clk', Vector((X0, WALL - 6, -1.25)), (12.2, 12.2, 2.5)); liq.hide_render = True; liq.display_type = 'WIRE'
md = dom.modifiers.new('Fluid', 'FLUID'); md.fluid_type = 'DOMAIN'; d = md.domain_settings
d.domain_type = 'LIQUID'; d.resolution_max = 150; d.use_mesh = True
d.use_spray_particles = True; d.use_foam_particles = True; d.use_bubble_particles = False
d.cache_type = 'REPLAY'; d.cache_directory = CACHE; d.cache_frame_start = 1; d.cache_frame_end = 30
d.use_collision_border_front = False; d.use_collision_border_back = True      # +y = casco
d.use_collision_border_left = d.use_collision_border_right = False; d.use_collision_border_top = False; d.use_collision_border_bottom = True
d.sndparticle_sampling_wavecrest = 400; d.sndparticle_potential_min_wavecrest = .5; d.sndparticle_potential_max_wavecrest = 6
d.sndparticle_sampling_trappedair = 60; d.sndparticle_life_min = 20; d.sndparticle_life_max = 50; d.sndparticle_potential_min_energy = .2
mf = liq.modifiers.new('Fluid', 'FLUID'); mf.fluid_type = 'FLOW'; mf.flow_settings.flow_type = 'LIQUID'; mf.flow_settings.flow_behavior = 'GEOMETRY'
me_ = eff.modifiers.new('Fluid', 'FLUID'); me_.fluid_type = 'EFFECTOR'; me_.effector_settings.effector_type = 'COLLISION'; me_.effector_settings.subframes = 4
dom.data.materials.append(bpy.data.materials['agua_sim87'])
for p in dom.particle_systems:
    st = p.settings; st.render_type = 'OBJECT'; st.size_random = .7
    if p.name in ('Liquid', 'Bubbles'): st.render_type = 'NONE'
    elif p.name == 'Foam': st.instance_object = bpy.data.objects['espuma87_obj']; st.particle_size = .022
    else: st.instance_object = bpy.data.objects['gota87']; st.particle_size = .028

# CHISPAS en el punto del golpe: emisor de un solo fotograma, chispas alargadas que miran a su velocidad, caen con la gravedad
hp = Vector((X0, WALL - .02, .45 + .3))
sme = bpy.data.meshes.new('emisor_chispas'); sme.from_pydata([(-.3, 0, -.3), (.3, 0, -.3), (.3, 0, .3), (-.3, 0, .3)], [], [(0, 1, 2, 3)])
se = bpy.data.objects.new('emisor_chispas', sme); col.objects.link(se); se.location = hp; se.rotation_euler = (0, 0, 0)
ps = se.modifiers.new('chispas', 'PARTICLE_SYSTEM'); st = ps.particle_system.settings
se.show_instancer_for_render = False; st.count = 420; st.frame_start = HIT; st.frame_end = HIT + 1; st.lifetime = 14; st.lifetime_random = .6
st.normal_factor = 9.0; st.factor_random = 7.0; st.emit_from = 'FACE'   # la normal del emisor mira a -y (fuera del casco)
st.render_type = 'OBJECT'; st.particle_size = .05; st.size_random = .6
st.use_rotations = True; st.rotation_mode = 'VEL'; st.use_rotation_instance = True
sk = bpy.data.meshes.new('chispa'); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=.25, radius2=.05, depth=6)
bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, 'Y')); bm.to_mesh(sk); bm.free()
ch = bpy.data.objects.new('chispa', sk); col.objects.link(ch); ch.location = (0, -300, -50); ch.hide_render = True
cm = bpy.data.materials.get('chispa87') or bpy.data.materials.new('chispa87'); cm.use_nodes = True; cb = cm.node_tree.nodes['Principled BSDF']
cb.inputs['Base Color'].default_value = (1, .6, .15, 1); cb.inputs['Emission Color'].default_value = (1, .55, .12, 1); cb.inputs['Emission Strength'].default_value = 40
sk.materials.append(cm); st.instance_object = ch
# destello del golpe (luz que sube y baja en 4 fotogramas)
ld = bpy.data.lights.new('destello_clank', 'POINT'); lo = bpy.data.objects.new('destello_clank', ld); col.objects.link(lo); lo.location = hp - Vector((0, .6, 0))
ld.color = (1, .7, .35); ld.shadow_soft_size = .3
for f, e in ((HIT - 1, 0), (HIT, 60000), (HIT + 1, 25000), (HIT + 3, 4000), (HIT + 5, 0)):
    ld.energy = e; ld.keyframe_insert('energy', frame=f)
result = {'ok': True}
