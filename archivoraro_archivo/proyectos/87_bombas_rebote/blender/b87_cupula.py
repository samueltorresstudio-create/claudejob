# b87_cupula.py — cúpula nueva de la cabina (15-12-2026). El usuario: «sigue estando bug y feo de la cúpula esa, los dos pilotos».
# La vieja (av_cabina + av_marcos) tenía arcos gruesos que cruzaban las caras y un cristal que lo empañaba todo. Esta es una burbuja limpia:
# media elipsoide por encima del hueco de la cabina, sin arcos delante de las caras (solo el aro de la base sobre el fuselaje y un arco
# detrás de las cabezas), y cristal de dibujo animado: transparente en el centro, borde claro por fresnel y dos brillos pintados.
# Lo viejo no se borra: queda oculto en render (hide_render).
import bpy, bmesh, math
from mathutils import Vector, Matrix
A = bpy.data.objects['AVION']; E = bpy.data.collections['E87']
C = Vector((0, 4.4, 1.12))      # centro de la base en coordenadas locales del AVION (hueco de la cabina)
RX, RY, RZ = 1.1, 2.05, 1.28   # semiejes: ancho, largo, alto (cabezas dentro con aire de sobra)

def kill(n):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)

def mat_cristal():
    m = bpy.data.materials.get('cupula87') or bpy.data.materials.new('cupula87'); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); tr = t.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.93, .98, 1, 1)
    em = t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (.85, .95, 1, 1); em.inputs[1].default_value = 1.4
    lw = t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .18
    rp = t.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .55; rp.color_ramp.elements[0].color = (0, 0, 0, 1)
    rp.color_ramp.elements[1].position = .95; rp.color_ramp.elements[1].color = (.75, .75, .75, 1)
    t.links.new(lw.outputs['Facing'], rp.inputs[0])
    # brillos pintados: dos bandas diagonales finas en coordenadas del objeto
    tc = t.nodes.new('ShaderNodeTexCoord'); sx = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'], sx.inputs[0])
    def banda(a, b, c0, w):
        mx = t.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = a
        t.links.new(sx.outputs['Y'], mx.inputs[0]); t.links.new(sx.outputs['Z'], mx.inputs[2])
        d = t.nodes.new('ShaderNodeMath'); d.operation = 'SUBTRACT'; d.inputs[1].default_value = c0; t.links.new(mx.outputs[0], d.inputs[0])
        ab = t.nodes.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; t.links.new(d.outputs[0], ab.inputs[0])
        lt = t.nodes.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = w; t.links.new(ab.outputs[0], lt.inputs[0])
        return lt
    b1 = banda(.55, 0, .78, .07); b2 = banda(.55, 0, .55, .025)
    # solo en la mitad de arriba (z > .45 del alto) y en el lado que mira al sol
    zz = t.nodes.new('ShaderNodeMath'); zz.operation = 'GREATER_THAN'; zz.inputs[1].default_value = .5; t.links.new(sx.outputs['Z'], zz.inputs[0])
    s = t.nodes.new('ShaderNodeMath'); s.operation = 'ADD'; t.links.new(b1.outputs[0], s.inputs[0]); t.links.new(b2.outputs[0], s.inputs[1])
    s2 = t.nodes.new('ShaderNodeMath'); s2.operation = 'MULTIPLY'; t.links.new(s.outputs[0], s2.inputs[0]); t.links.new(zz.outputs[0], s2.inputs[1])
    s3 = t.nodes.new('ShaderNodeMath'); s3.operation = 'MULTIPLY'; s3.inputs[1].default_value = .55; t.links.new(s2.outputs[0], s3.inputs[0])
    tot = t.nodes.new('ShaderNodeMath'); tot.operation = 'ADD'; tot.use_clamp = True
    t.links.new(rp.outputs['Color'], tot.inputs[0]); t.links.new(s3.outputs[0], tot.inputs[1])
    mix = t.nodes.new('ShaderNodeMixShader'); t.links.new(tot.outputs[0], mix.inputs[0]); t.links.new(tr.outputs[0], mix.inputs[1]); t.links.new(em.outputs[0], mix.inputs[2])
    t.links.new(mix.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m

def mat_marco():
    m = bpy.data.materials.get('cupula87_marco') or bpy.data.materials.new('cupula87_marco'); m.use_nodes = True
    bs = m.node_tree.nodes.get('Principled BSDF'); bs.inputs['Base Color'].default_value = (.16, .21, .07, 1); bs.inputs['Roughness'].default_value = .5
    return m

def build():
    for n in ('cupula87', 'cupula87_aro', 'cupula87_arco'): kill(n)
    for n in ('av_cabina', 'av_marcos'):
        o = bpy.data.objects.get(n)
        if o: o.hide_render = True; o.hide_viewport = True
    # burbuja: semiesfera UV escalada
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context='VERTS')
    for v in bm.verts: v.co = Vector((v.co.x * RX, v.co.y * RY, v.co.z * RZ))
    me = bpy.data.meshes.new('cupula87'); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(mat_cristal())
    o = bpy.data.objects.new('cupula87', me); E.objects.link(o); o.parent = A; o.location = C
    o.visible_shadow = False
    # aro de la base y arco trasero (detrás de las cabezas): tubos finos
    def tubo(name, pts, r):
        cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4
        sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
        for i, p in enumerate(pts): sp.points[i].co = (p[0], p[1], p[2], 1)
        ob = bpy.data.objects.new(name, cu); ob.data.materials.append(mat_marco()); E.objects.link(ob); ob.parent = A; ob.location = C
        return ob
    N = 96
    tubo('cupula87_aro', [(RX * math.cos(2 * math.pi * i / N), RY * math.sin(2 * math.pi * i / N), 0.01) for i in range(N + 1)], .045)
    yb = -RY * .62; k = math.sqrt(1 - .62 ** 2)    # arco trasero: corte de la elipsoide en y = yb (detrás de las cabezas)
    tubo('cupula87_arco', [(RX * k * math.cos(math.pi * i / 48), yb, RZ * k * math.sin(math.pi * i / 48)) for i in range(49)], .035)
    return o

build()
result = {'ok': True}

# ---- escena de la cabina (boceto 03 v2): lo aplicado en vivo el 15-12-2026 ----
# 1) el fuselaje estaba CERRADO por encima de la cabina (12 caras a z 5.4–5.6): los pilotos salían de una chapa. Se borran esas caras
#    (copia de seguridad en la malla 'av_fuselaje_backup', fake user) para que se vea el interior.
# 2) borde de cuero oscuro fino alrededor del hueco. 3) cristal y chapa sin coat fuerte (el coat .5 empañaba todo de blanco).
# 4) pilotos sentados: sprite cortado por debajo del culo (nodo 'corte_piernas' en el material), apoyados en el asiento.
def abrir_hueco():
    import bmesh
    f = bpy.data.objects['av_fuselaje']
    if 'av_fuselaje_backup' not in bpy.data.meshes:
        b = f.data.copy(); b.name = 'av_fuselaje_backup'; b.use_fake_user = True
    mw = f.matrix_world; bm = bmesh.new(); bm.from_mesh(f.data)
    A.matrix_world.translation  # el hueco va en coords del mundo con el AVION en su sitio del plano 03
    c0 = A.matrix_world @ Vector((0, 4.4, 0))
    cand = [fa for fa in bm.faces if (((mw @ fa.calc_center_median()).x - c0.x) / .92) ** 2 + (((mw @ fa.calc_center_median()).y - c0.y) / 1.8) ** 2 < 1
            and (mw @ fa.calc_center_median()).z - A.matrix_world.translation.z > 1.0]
    bmesh.ops.delete(bm, geom=cand, context='FACES'); bm.to_mesh(f.data); bm.free(); f.data.update()
    return len(cand)

def borde():
    kill('cupula87_borde')
    cu = bpy.data.curves.new('cupula87_borde', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .03; cu.bevel_resolution = 4
    sp = cu.splines.new('POLY'); N = 96; sp.points.add(N)
    for i in range(N + 1): a = 2 * math.pi * i / N; sp.points[i].co = (.93 * math.cos(a), 1.85 * math.sin(a), 0, 1)
    mb = bpy.data.materials.get('cupula87_cuero') or bpy.data.materials.new('cupula87_cuero'); mb.use_nodes = True
    b2 = mb.node_tree.nodes['Principled BSDF']; b2.inputs['Base Color'].default_value = (.09, .04, .015, 1); b2.inputs['Roughness'].default_value = .6
    cu.materials.append(mb); ob = bpy.data.objects.new('cupula87_borde', cu); E.objects.link(ob); ob.parent = A; ob.location = (0, 4.4, 1.42)

def chapa_mate():
    for mn in ('av_camo', 'av_bajo', 'av_marco'):
        m = bpy.data.materials.get(mn)
        if not m: continue
        bs = [n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]
        bs.inputs['Coat Weight'].default_value = .15; bs.inputs['Coat Roughness'].default_value = .35; bs.inputs['Roughness'].default_value = max(.55, bs.inputs['Roughness'].default_value)

def cortar_piernas(sprite_mat, y_corte):
    t = bpy.data.materials[sprite_mat].node_tree
    if 'corte_piernas' not in t.nodes:
        tx = [x for x in t.nodes if x.type == 'TEX_IMAGE'][0]
        dst = [l.to_socket for l in t.links if l.from_socket == tx.outputs['Alpha']][0]   # alfa del material (mezcla con transparente)
        uv = t.nodes.new('ShaderNodeUVMap'); sp = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(uv.outputs[0], sp.inputs[0])
        gt = t.nodes.new('ShaderNodeMath'); gt.name = 'corte_piernas'; gt.operation = 'GREATER_THAN'; t.links.new(sp.outputs['Y'], gt.inputs[0])
        mu = t.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; t.links.new(tx.outputs['Alpha'], mu.inputs[0]); t.links.new(gt.outputs[0], mu.inputs[1])
        t.links.new(mu.outputs[0], dst)
    t.nodes['corte_piernas'].inputs[1].default_value = (2300 - y_corte) / 2300

def escena_cabina(g):
    """g: globals con plano() (b87_agua_camara.py) y sprite() (b87_personajes.py)."""
    A.location = (0, -150, 4.2); A.rotation_euler = (0, 0, 0); bpy.context.view_layer.update()
    abrir_hueco(); borde(); chapa_mate()
    bpy.context.scene.render.use_motion_blur = False
    g['plano']((1.15, 7.15, 142.4), (0.05, 5.95, 146.1), 42)
    H = 1.25
    g['sprite']('cp', 'cp_cabina.png', H, (0.44, -146.15, 5.34 - (2100 - 1585) / 1700 * H), flip=True); cortar_piernas('spr_cp', 1585)
    g['sprite']('pi', 'pi_cabina.png', H, (-0.42, -146.15, 5.36 - (2100 - 1500) / 1700 * H)); cortar_piernas('spr_pi', 1500)
