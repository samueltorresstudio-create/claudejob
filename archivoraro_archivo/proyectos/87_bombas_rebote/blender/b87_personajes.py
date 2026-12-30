# b87_personajes.py — personajes 2D (PNG transparentes de sprites87.js, el mismo dibujo pjT) metidos en la escena de Blender como planos
# que miran a la cámara (en vertical), con la luz de la escena (para que no parezcan pegados) y su sombra. En la cabina van DENTRO de la cúpula
# y detrás del cristal: así no se pueden salir del avión (fallo del boceto 03 v1).
# sprite(nombre, png, H, foot, parent=None, flip=False): foot = punto de los pies en coords de Blender (locales del padre si hay padre).
# El PNG mide 1400×2300 unidades del dibujo con los pies en (700, 2100); 1700 unidades = altura H del personaje.
import bpy, os

SP = r"C:\Users\PC CASA\AppData\Local\Temp\claude\s\544784292042\scratchpad\sprites87"
E = bpy.data.collections['E87']

def sprite_mat(name, png):
    m = bpy.data.materials.get('spr_' + name) or bpy.data.materials.new('spr_' + name); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); bs = t.nodes.new('ShaderNodeBsdfPrincipled')
    tx = t.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(os.path.join(SP, png), check_existing=True); tx.extension = 'CLIP'
    tx.image.alpha_mode = 'STRAIGHT'
    t.links.new(tx.outputs['Color'], bs.inputs['Base Color']); t.links.new(tx.outputs['Alpha'], bs.inputs['Alpha'])
    # SIN luz propia (regla 15-12: con emisión .55 parecían pegatinas): los ilumina solo la luz de la escena y se tiñen de su color.
    # Translucidez leve para que un sol a contraluz no los deje negros (el plano es fino como papel).
    bs.inputs['Roughness'].default_value = .9; bs.inputs['Specular IOR Level'].default_value = 0
    bs.inputs['Subsurface Weight'].default_value = 0; bs.inputs['Coat Weight'].default_value = 0
    tl = t.nodes.new('ShaderNodeBsdfTranslucent'); t.links.new(tx.outputs['Color'], tl.inputs['Color'])
    mx = t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .22; t.links.new(bs.outputs[0], mx.inputs[1]); t.links.new(tl.outputs[0], mx.inputs[2])
    tr = t.nodes.new('ShaderNodeBsdfTransparent'); ma = t.nodes.new('ShaderNodeMixShader'); t.links.new(tx.outputs['Alpha'], ma.inputs[0])
    t.links.new(tr.outputs[0], ma.inputs[1]); t.links.new(mx.outputs[0], ma.inputs[2]); t.links.new(ma.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'DITHERED'
    except Exception: pass
    return m

def sprite(name, png, H, foot, parent=None, flip=False, cam=None):
    old = bpy.data.objects.get('pj_' + name)
    if old: bpy.data.objects.remove(old, do_unlink=True)
    k = H / 1700.0; w, h = 1400 * k, 2300 * k
    x0, x1 = -700 * k, 700 * k; z0, z1 = -(2300 - 2100) * k, 2100 * k      # pies en el origen del objeto
    me = bpy.data.meshes.new('pj_' + name)
    me.from_pydata([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name='UVMap')
    for lp, c in zip(me.polygons[0].loop_indices, ((1, 0), (0, 0), (0, 1), (1, 1)) if flip else ((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[lp].uv = c
    me.materials.append(sprite_mat(name, png))
    o = bpy.data.objects.new('pj_' + name, me); E.objects.link(o)
    if parent: o.parent = parent
    o.location = foot
    c = o.constraints.new('LOCKED_TRACK'); c.target = cam or bpy.context.scene.camera; c.track_axis = 'TRACK_NEGATIVE_Y'; c.lock_axis = 'LOCK_Z'
    o.visible_shadow = True
    return o
result = {'ok': True}
