# b87_rebote_dibujo.py — salpicadura del REBOTE hecha A MANO, estilo dibujo animado (16-12-2026), igual que b87_clank_dibujo.py.
# Sustituye la sim de Mantaflow de b87_rebote_sim.py (lenta e inestable). La bomba (vacío 'bomba_rebote' de b87_rebote_sim.py)
# toca el agua en HIT y sale despedida hacia +y. El agua hace:
#  - cortina en V: dos alas blancas de metabolas que se abren a los lados detrás de la bomba, suben y se derrumban
#  - pico central: chorro que sigue a la bomba un instante al despegar (como si el agua tirase de ella)
#  - gotas: partículas blancas que saltan hacia arriba y hacia delante y caen
#  - dos anillos de onda que se abren en el agua
# Uso: exec(b87_rebote_sim.py) solo si no existe 'bomba_rebote'; luego exec de este archivo.
import bpy, bmesh, math, random
from mathutils import Vector
HIT = 9; WATER = -0.05
col = bpy.data.collections['SIM87']; col.hide_render = False      # la colección estaba apagada para render desde la sim vieja
random.seed(8709)

g = {}
exec(open(bpy.path.abspath('//b87_clank_dibujo.py'), encoding='utf-8').read().split('def build():')[0]
     .replace("col = bpy.data.collections['SIMC87']", "col = bpy.data.collections['SIM87']"), g)
kill, blanco, metabolas, key_el = g['kill'], g['blanco'], g['metabolas'], g['key_el']

def anillo(name, c, keys, r=(.07, .025)):
    kill(name)
    bm = bmesh.new(); bmesh.ops.create_circle(bm, segments=64, radius=1); am = bpy.data.meshes.new(name); bm.to_mesh(am); bm.free()
    o = bpy.data.objects.new(name, am); col.objects.link(o)
    o.modifiers.new('grosor', 'SKIN')
    for v in am.skin_vertices[0].data: v.radius = r
    o.modifiers.new('suave', 'SUBSURF').levels = 1
    am.materials.append(blanco()); o.location = c
    for f, s in keys:
        o.scale = (s * .75, s, 1); o.keyframe_insert('scale', frame=f)
    f0, f1 = keys[0][0], keys[-1][0]
    for f, hid in ((f0, True), (f0 + 1, False), (f1, True)):
        o.hide_render = hid; o.keyframe_insert('hide_render', frame=f)
    return o

def build():
    sc = bpy.context.scene; piv = bpy.data.objects['bomba_rebote']
    for n in ('dominio_rebote',):
        o = bpy.data.objects.get(n)
        if o: o.hide_render = True; o.hide_viewport = True
    sc.frame_set(HIT); P = piv.matrix_world.translation.copy(); P.z = WATER
    # --- cortina en V: columnas de bolas a cada lado; las de detrás (y menor) se abren más y suben más
    o, mb = metabolas('cortina_rebote')
    for s in (-1, 1):
        for k in range(16):
            t = k / 15                                   # 0 = junto a la bomba, 1 = cola de la V
            y = P.y + .6 - 2.6 * t + random.uniform(-.1, .1)
            x = s * (.55 + 1.5 * t + random.uniform(-.1, .1))
            top = 1.3 + 1.5 * math.sin(math.pi * min(1, .25 + t)) + random.uniform(-.2, .2)
            out = s * (.5 + .6 * t)                      # el ala se inclina hacia fuera al subir
            r0 = .5 + random.uniform(-.05, .1); d = random.uniform(0, .6)   # bolas gordas y juntas: ala maciza, no un collar de perlas
            for q in (.25, .5, .75, 1.0):
                mb.elements.new(); i = len(mb.elements) - 1; rq = r0 * (1.1 if q < 1 else .9)
                for f, h, r, dx in ((HIT - 1, 0, 0, 0), (HIT, .3 * q, rq * .7, 0), (HIT + 2 + d, top * .7 * q, rq, .5),
                                    (HIT + 4 + d, top * q, rq * .85, 1), (HIT + 7 + d, top * .8 * q, rq * .85, 1.4),
                                    (HIT + 11, .4 * q, rq * .8, 1.6), (HIT + 15, 0, 0, 1.6)):
                    key_el(o, i, f, Vector((P.x + x + out * dx * q, y, max(WATER + h, WATER + .05))), r)
    # --- pico central que sigue a la bomba al despegar y se rompe
    o2, mb2 = metabolas('pico_rebote')
    for j in range(6):
        mb2.elements.new(); i = len(mb2.elements) - 1; q = j / 5
        for f, dz, dy, r in ((HIT - 1, 0, 0, 0), (HIT + 1, .4 + .9 * q, .4 + .5 * q, .45 - .2 * q), (HIT + 3, .6 + 1.8 * q, .7 + 1.2 * q, .38 - .2 * q),
                             (HIT + 6, .3 + 1.2 * q, .8 + 1.5 * q, .3 - .15 * q), (HIT + 9, 0, .9, 0)):
            key_el(o2, i, f, Vector((P.x, P.y + dy, WATER + .05 + dz)), max(r, 0))
    # --- gotas
    kill('emisor_gotas_rebote')
    me = bpy.data.meshes.new('emisor_gotas_rebote'); me.from_pydata([(-1.2, -1.2, 0), (1.2, -1.2, 0), (1.2, .6, 0), (-1.2, .6, 0)], [], [(0, 1, 2, 3)])
    em = bpy.data.objects.new('emisor_gotas_rebote', me); col.objects.link(em); em.location = P + Vector((0, 0, .1))
    em.rotation_euler = (math.radians(15), 0, 0)          # normal hacia arriba y un poco hacia delante (hacia donde va la bomba)
    ps = em.modifiers.new('gotas', 'PARTICLE_SYSTEM'); st = ps.particle_system.settings
    em.show_instancer_for_render = False; st.count = 160; st.frame_start = HIT; st.frame_end = HIT + 2; st.lifetime = 30
    st.normal_factor = 7; st.factor_random = 3; st.emit_from = 'FACE'; st.use_rotations = False
    gt = bpy.data.objects.get('gota_toon')
    if not gt:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); gm = bpy.data.meshes.new('gota_toon'); bm.to_mesh(gm); bm.free()
        for p in gm.polygons: p.use_smooth = True
        gm.materials.append(blanco()); gt = bpy.data.objects.new('gota_toon', gm); col.objects.link(gt); gt.location = (0, -300, -50); gt.hide_render = True
    st.render_type = 'OBJECT'; st.instance_object = gt; st.particle_size = .13; st.size_random = .7
    # --- anillos
    anillo('anillo_rebote', P + Vector((0, 0, .03)), ((HIT - 1, .01), (HIT, .7), (HIT + 4, 2.4), (HIT + 9, 3.8), (HIT + 14, 4.6)))
    anillo('anillo_rebote2', P + Vector((0, -.4, .03)), ((HIT + 2, .01), (HIT + 3, .4), (HIT + 8, 1.8), (HIT + 15, 3.0)), r=(.045, .02))
    sc.frame_set(1)
    return True

result = {'ok': build()}
