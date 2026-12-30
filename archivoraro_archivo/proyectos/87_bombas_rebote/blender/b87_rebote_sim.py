# b87_rebote_sim.py — EFECTO BOTE con líquido simulado (Mantaflow FLIP) en el Blender abierto (el usuario: «mucho más realista, como agua de verdad»).
# La bomba (copia de 'bomba' + 'bomba_det') llega rasante girando hacia atrás, toca el agua, levanta una lámina en V y gotas (spray), y sale rebotando.
# Lugar: punto de rebote del plano 05 (three (0, 0, 85) → Blender (0, -85, 0)); la bomba avanza hacia +y (hacia el barco).
# Uso: exec de este archivo (prepara todo) y luego avanzar fotogramas uno a uno (caché REPLAY): sc.frame_set(f) para f = 1..N.
import bpy, math, os
from mathutils import Vector

C0 = Vector((0, -85, 0))
CACHE = r"C:\Users\PC CASA\AppData\Local\Temp\claude\s\544784292042\scratchpad\cache_rebote87"
col = bpy.data.collections.get('SIM87') or bpy.data.collections.new('SIM87')
if col.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(col)
for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)

def box(name, center, size):
    me = bpy.data.meshes.new(name); x, y, z = [s / 2 for s in size]
    v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me.from_pydata(v, [], f); o = bpy.data.objects.new(name, me); o.location = center; col.objects.link(o); return o

# ---- trayectoria de la bomba (fotograma → posición, giro): rasante, toca en f=9, rebota y sube
FR = list(range(1, 31))
def traj(f):
    # 25 m/s hacia delante; cae rápido (≈13 m/s hacia abajo) para levantar una columna alta; se hunde un poco y sale despedida
    y = -95 + (f - 1) * .85
    if f <= 9: z = -.05 + (9 - f) * .42
    else: z = -.05 + (f - 9) * .40 - (f - 9) ** 2 * .008
    return Vector((0, y, z))

# ---- bomba visible (copia de la del avión) y efector de colisión (cilindro simple)
src = [bpy.data.objects['bomba'], bpy.data.objects['bomba_det']]
piv = bpy.data.objects.new('bomba_rebote', None); col.objects.link(piv)
for s in src:
    c = bpy.data.objects.new(s.name + '_reb', s.data); col.objects.link(c); c.parent = piv; c.location = (0, 0, 0)
eff_me = bpy.data.meshes.new('eff'); import bmesh
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=.86, radius2=.86, depth=1.7)
bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=__import__('mathutils').Matrix.Rotation(math.pi / 2, 3, 'Y'))
bm.to_mesh(eff_me); bm.free()
eff = bpy.data.objects.new('bomba_efector', eff_me); col.objects.link(eff); eff.parent = piv; eff.hide_render = True; eff.display_type = 'WIRE'
for f in FR:
    piv.location = traj(f); piv.rotation_euler = (-(f - 1) * .9, 0, 0)        # giro hacia atrás (backspin) alrededor de x
    piv.keyframe_insert('location', frame=f); piv.keyframe_insert('rotation_euler', frame=f)
for fc in piv.animation_data.action.fcurves if hasattr(piv.animation_data.action, 'fcurves') else []:
    for k in fc.keyframe_points: k.interpolation = 'LINEAR'

# ---- dominio, agua inicial (flujo «geometría») y efector
dom = box('dominio_rebote', C0 + Vector((0, 1, 2.5)), (9, 22, 10)); dom.display_type = 'WIRE'
liq = box('agua_inicial', C0 + Vector((0, 1, -1.25)), (9.2, 22.2, 2.5)); liq.hide_render = True; liq.display_type = 'WIRE'
md = dom.modifiers.new('Fluid', 'FLUID'); md.fluid_type = 'DOMAIN'; d = md.domain_settings
d.domain_type = 'LIQUID'; d.resolution_max = 160; d.use_mesh = True; d.mesh_scale = 1
d.use_spray_particles = True; d.use_foam_particles = True; d.use_bubble_particles = False
d.cache_type = 'REPLAY'; d.cache_directory = CACHE; d.cache_frame_start = 1; d.cache_frame_end = 30
d.use_collision_border_front = d.use_collision_border_back = False
d.use_collision_border_left = d.use_collision_border_right = False
d.use_collision_border_top = False; d.use_collision_border_bottom = True
d.particle_radius = 1.2; d.use_adaptive_timesteps = True; d.cfl_condition = 2.0
d.sndparticle_sampling_wavecrest = 150; d.sndparticle_potential_min_wavecrest = .5; d.sndparticle_potential_max_wavecrest = 6
d.sndparticle_sampling_trappedair = 60; d.sndparticle_life_min = 20; d.sndparticle_life_max = 50; d.sndparticle_potential_min_energy = .2
mf = liq.modifiers.new('Fluid', 'FLUID'); mf.fluid_type = 'FLOW'; fl = mf.flow_settings
fl.flow_type = 'LIQUID'; fl.flow_behavior = 'GEOMETRY'; fl.flow_source = 'MESH'
me_ = eff.modifiers.new('Fluid', 'FLUID'); me_.fluid_type = 'EFFECTOR'; ef = me_.effector_settings
ef.effector_type = 'COLLISION'; ef.subframes = 4; ef.use_effector = True; ef.surface_distance = .02

# ---- material del agua simulada: transparente turquesa (estilo animado: limpio y saturado)
m = bpy.data.materials.get('agua_sim87') or bpy.data.materials.new('agua_sim87'); m.use_nodes = True; t = m.node_tree
for n in list(t.nodes): t.nodes.remove(n)
o = t.nodes.new('ShaderNodeOutputMaterial'); bs = t.nodes.new('ShaderNodeBsdfPrincipled')
bs.inputs['Base Color'].default_value = (.55, .9, .95, 1); bs.inputs['Roughness'].default_value = .02; bs.inputs['IOR'].default_value = 1.333
bs.inputs['Transmission Weight'].default_value = 1.0
va = t.nodes.new('ShaderNodeVolumeAbsorption'); va.inputs['Color'].default_value = (.35, .85, .9, 1); va.inputs['Density'].default_value = .25
t.links.new(bs.outputs[0], o.inputs['Surface']); t.links.new(va.outputs[0], o.inputs['Volume'])
dom.data.materials.append(m)
bpy.context.scene.frame_start, bpy.context.scene.frame_end = 1, 30
# gotas (spray) y espuma: blancas y grandes (estilo animado); las partículas FLIP y burbujas no se renderizan
import bmesh
def inst(name, mat, sub):
    o = bpy.data.objects.get(name)
    if o: return o
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); col.objects.link(o); o.location = (0, -200, -50); o.hide_render = True; me.materials.append(mat); return o
gm = bpy.data.materials.get('gota87') or bpy.data.materials.new('gota87'); gm.use_nodes = True; g = gm.node_tree.nodes['Principled BSDF']
g.inputs['Base Color'].default_value = (1, 1, 1, 1); g.inputs['Roughness'].default_value = .15; g.inputs['Transmission Weight'].default_value = .35; g.inputs['IOR'].default_value = 1.33
fm = bpy.data.materials.get('espuma87') or bpy.data.materials.new('espuma87'); fm.use_nodes = True; fb = fm.node_tree.nodes['Principled BSDF']
fb.inputs['Base Color'].default_value = (1, 1, 1, 1); fb.inputs['Roughness'].default_value = .6
GOTA, ESP = inst('gota87', gm, 2), inst('espuma87_obj', fm, 1)
for p in dom.particle_systems:
    st = p.settings; st.render_type = 'OBJECT'; st.size_random = .7
    if p.name in ('Liquid', 'Bubbles'): st.render_type = 'NONE'
    elif p.name == 'Foam': st.instance_object = ESP; st.particle_size = .045
    else: st.instance_object = GOTA; st.particle_size = .06
sc = bpy.context.scene; sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .5     # gotas en estela y giro de la bomba
result = {'ok': True}
