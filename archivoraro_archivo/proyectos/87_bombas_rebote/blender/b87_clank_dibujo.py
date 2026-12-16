# b87_clank_dibujo.py — salpicadura del CLANK hecha A MANO, estilo dibujo animado (16-12-2026). Sustituye a la sim de Mantaflow
# (b87_clank_sim/bake_clank): con el golpe contra el casco se volvía inestable (el agua llenaba la caja) y cada horneado eran 20 min.
# Rick's Clips usa salpicaduras blancas macizas de formas simples: eso es lo que se hace aquí.
#  - estela: bolas de espuma blanca que deja la bomba al rodar por el agua (aparecen y se encogen)
#  - lengua: masa blanca (metabolas) que trepa por el casco en el golpe y se derrumba
#  - gotas: partículas blancas que salen volando en abanico y caen con la gravedad
#  - anillo: onda blanca en el agua alrededor del golpe que se abre y se apaga
# Se ejecuta después de b87_clank_sim.py (usa el vacío 'bomba_clank') y b87_clank_toon.py (estrella, grietas, chispas, marinero).
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
HIT = 12; X0 = 6.0; WATER = -0.05
HULL_Y = lambda z: -12.56 - .22 * max(0.0, z - .75)     # superficie del casco a la altura z (se abre hacia arriba)
col = bpy.data.collections['SIMC87']
random.seed(1287)

def kill(n):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)

def blanco():
    m = bpy.data.materials.get('espuma_toon87') or bpy.data.materials.new('espuma_toon87'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (1, 1, 1, 1); b.inputs['Roughness'].default_value = .35; b.inputs['Coat Weight'].default_value = .3
    b.inputs['Emission Color'].default_value = (1, 1, 1, 1); b.inputs['Emission Strength'].default_value = .5
    return m

def agua_blanca():
    m = bpy.data.materials.get('salpica_toon87') or bpy.data.materials.new('salpica_toon87'); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); bs = t.nodes.new('ShaderNodeBsdfPrincipled')
    geo = t.nodes.new('ShaderNodeNewGeometry'); sx = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(geo.outputs['Position'], sx.inputs[0])
    rp = t.nodes.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements
    e[0].position = 0; e[0].color = (.3, .78, .88, 1); e[1].position = .7; e[1].color = (1, 1, 1, 1)
    mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0; mr.inputs['From Max'].default_value = 2.6
    t.links.new(sx.outputs['Z'], mr.inputs['Value']); t.links.new(mr.outputs['Result'], rp.inputs[0])
    t.links.new(rp.outputs['Color'], bs.inputs['Base Color']); t.links.new(rp.outputs['Color'], bs.inputs['Emission Color'])
    bs.inputs['Emission Strength'].default_value = .35; bs.inputs['Roughness'].default_value = .2; bs.inputs['Coat Weight'].default_value = .5
    t.links.new(bs.outputs[0], out.inputs[0]); return m

def metabolas(name):
    kill(name); old = bpy.data.metaballs.get(name)
    if old: bpy.data.metaballs.remove(old)      # datos nuevos: las curvas de animación viejas se colaban en las bolas nuevas
    mb = bpy.data.metaballs.new(name)
    mb.elements.clear(); mb.resolution = .08; mb.render_resolution = .05; mb.threshold = .6
    o = bpy.data.objects.new(name, mb); col.objects.link(o); mb.materials.clear(); mb.materials.append(agua_blanca()); return o, mb

def key_el(o, i, f, co, r):
    # las metabolas no se animan bien en el propio elemento: se anima su radio y posición por fcurves del objeto de datos
    el = o.data.elements[i]; el.co = co; el.radius = r
    o.data.keyframe_insert(f'elements[{i}].co', frame=f); o.data.keyframe_insert(f'elements[{i}].radius', frame=f)

def build():
    piv = bpy.data.objects['bomba_clank']; sc = bpy.context.scene
    dom = bpy.data.objects.get('dominio_clank')
    if dom: dom.hide_render = True; dom.hide_viewport = True
    for n in ('agua_inicial_clk', 'gota87', 'espuma87_obj'):
        o = bpy.data.objects.get(n)
        if o and n == 'agua_inicial_clk': o.hide_render = True
    # --- estela: una bola por fotograma detrás de la bomba
    o, mb = metabolas('estela_clank'); mb.materials.clear(); mb.materials.append(blanco())
    for f in range(1, HIT + 1):
        sc.frame_set(f); p = piv.matrix_world.translation.copy()
        el = mb.elements.new(); i = len(mb.elements) - 1
        c = Vector((p.x + random.uniform(-.3, .3), p.y - .3, WATER + .05))
        for ff, r in ((f - 1, 0.0), (f, .3 + random.uniform(0, .12)), (f + 2, .22), (f + 5, 0.0)):   # bolitas pequeñas que duran poco (antes se juntaban en un cojín)
            key_el(o, i, ff, c + Vector((0, -.05 * (ff - f), 0)), r)
    # --- lengua que trepa por el casco: masa ancha (15 bolas gordas en abanico) que sube pegada al casco y se derrumba,
    #     más un montículo en la base que se hincha en el golpe
    o2, mb2 = metabolas('lengua_clank')
    for k in range(22):
        u = (k - 10.5) / 10.5; x = X0 + u * 1.5 + random.uniform(-.1, .1)
        top = 3.6 * (1 - .55 * u * u) + random.uniform(-.25, .25); r0 = .5 + random.uniform(-.08, .12)
        d = random.uniform(0, 1)            # unas columnas van un pelín por detrás: el borde de arriba queda irregular
        for q in (.3, .62, 1.0):            # columna rellena desde la base hasta arriba: cortina maciza, no un arco hueco
            mb2.elements.new(); i = len(mb2.elements) - 1; rq = r0 * (1.15 if q < 1 else 1.0)
            for f, z, r in ((HIT - 1, WATER, 0.0), (HIT, .5 * q, rq * .8), (HIT + 2 + d, top * .65 * q, rq), (HIT + 4 + d, top * q, rq * .85),
                            (HIT + 6 + d, top * .85 * q, rq * .75), (HIT + 9, .6 * q, rq * .8), (HIT + 13, WATER, 0.0)):
                key_el(o2, i, f, Vector((x, HULL_Y(z) - .3, max(z, WATER + .05))), r)
    # --- gotas: partículas blancas en abanico desde el golpe
    kill('emisor_gotas_clank')
    me = bpy.data.meshes.new('emisor_gotas_clank'); me.from_pydata([(-.8, 0, 0), (.8, 0, 0), (.8, 0, .4), (-.8, 0, .4)], [], [(0, 1, 2, 3)])
    em = bpy.data.objects.new('emisor_gotas_clank', me); col.objects.link(em); em.location = (X0, HULL_Y(.3) - .25, .2)
    em.rotation_euler = (math.radians(-60), 0, 0)          # la normal mira fuera del casco y hacia arriba
    ps = em.modifiers.new('gotas', 'PARTICLE_SYSTEM'); st = ps.particle_system.settings
    em.show_instancer_for_render = False; st.count = 140; st.frame_start = HIT; st.frame_end = HIT + 2; st.lifetime = 30
    st.normal_factor = 7.5; st.factor_random = 2.5; st.emit_from = 'FACE'; st.use_rotations = False
    kill('gota_toon')
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); gm = bpy.data.meshes.new('gota_toon'); bm.to_mesh(gm); bm.free()
    for p in gm.polygons: p.use_smooth = True
    gm.materials.append(blanco()); g = bpy.data.objects.new('gota_toon', gm); col.objects.link(g); g.location = (0, -300, -50); g.hide_render = True
    st.render_type = 'OBJECT'; st.instance_object = g; st.particle_size = .14; st.size_random = .7
    # --- anillo de onda en el agua
    kill('anillo_clank')
    bm = bmesh.new(); bmesh.ops.create_circle(bm, segments=64, radius=1); am = bpy.data.meshes.new('anillo_clank'); bm.to_mesh(am); bm.free()
    cu_o = bpy.data.objects.new('anillo_clank', am); col.objects.link(cu_o)
    sk = cu_o.modifiers.new('grosor', 'SKIN')
    for v in am.skin_vertices[0].data: v.radius = (.06, .02)
    cu_o.modifiers.new('suave', 'SUBSURF').levels = 1
    am.materials.append(blanco()); cu_o.location = (X0, HULL_Y(0) - .2, WATER + .03); cu_o.scale = (1, .55, 1)
    for f, s in ((HIT - 1, .01), (HIT, .6), (HIT + 4, 2.2), (HIT + 9, 3.6), (HIT + 12, 4.2)):
        cu_o.scale = (s, s * .55, 1); cu_o.keyframe_insert('scale', frame=f)
    for f, hid in ((HIT - 1, True), (HIT, False), (HIT + 13, True)):
        cu_o.hide_render = hid; cu_o.keyframe_insert('hide_render', frame=f)
    sc.frame_set(1)
    return True

result = {'ok': build()}
