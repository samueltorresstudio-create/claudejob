# b87_estilo_animado.py — ESTILO «ANIMADO» tipo @RicksClips3000 (el usuario, 15-12-2026: «realista pero sin llegar al extremo, con un toque
# animado»). Se ejecuta DESPUÉS de b87_materiales.py y sustituye su acabado fotorrealista:
#  · render 3D de verdad (reflejos, sombras suaves, brillo de pintura), pero colores LIMPIOS y SATURADOS;
#  · NADA de suciedad: sin óxido, sin chapas marcadas, sin desgaste; superficies lisas con un brillo tipo barniz (coat);
#  · cielo azul intenso con nubes de dibujo, agua turquesa, verdes vivos, nieve limpia; AgX «Punchy» + bloom.
import bpy, math

def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c) + (1,)

def clean(name, col, rough=.4, metal=0., coat=.0, emit=None, transm=0., alpha=None, col2=None, scale=None):
    """material liso: un color (o dos tonos muy suaves con ruido grande si col2) + brillo de barniz."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); out.location = (500, 0)
    bs = t.nodes.new('ShaderNodeBsdfPrincipled'); bs.location = (200, 0); t.links.new(bs.outputs[0], out.inputs[0])
    bs.inputs['Base Color'].default_value = hexc(col); bs.inputs['Roughness'].default_value = rough; bs.inputs['Metallic'].default_value = metal
    if coat: bs.inputs['Coat Weight'].default_value = coat; bs.inputs['Coat Roughness'].default_value = .08
    if emit: bs.inputs['Emission Color'].default_value = hexc(emit[0]); bs.inputs['Emission Strength'].default_value = emit[1]
    if transm: bs.inputs['Transmission Weight'].default_value = transm; bs.inputs['IOR'].default_value = 1.45
    if alpha is not None: bs.inputs['Alpha'].default_value = alpha
    if col2:
        tc = t.nodes.new('ShaderNodeTexCoord'); tc.location = (-700, 0)
        nz = t.nodes.new('ShaderNodeTexNoise'); nz.location = (-500, 0); nz.inputs['Scale'].default_value = scale or 1.; nz.inputs['Detail'].default_value = 2
        t.links.new(tc.outputs['Object'], nz.inputs['Vector'])
        cr = t.nodes.new('ShaderNodeValToRGB'); cr.location = (-250, 0)
        cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = .35, .65
        cr.color_ramp.elements[0].color, cr.color_ramp.elements[1].color = hexc(col), hexc(col2)
        t.links.new(nz.outputs['Fac'], cr.inputs[0]); t.links.new(cr.outputs[0], bs.inputs['Base Color'])
    return m, t, bs

# ---------- AVIÓN: verde oliva vivo y arena con manchas de borde nítido, panza azul cielo, barniz
def camo(name, c1, c2, belly=False):
    m, t, bs = clean(name, c1, rough=.35, coat=.5)
    if belly: return
    tc = t.nodes.new('ShaderNodeTexCoord'); tc.location = (-900, 0)
    mp = t.nodes.new('ShaderNodeMapping'); mp.location = (-750, 0); mp.inputs['Scale'].default_value = (.25, .25, .25); t.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    nz = t.nodes.new('ShaderNodeTexNoise'); nz.location = (-550, 0); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 1.; nz.inputs['Distortion'].default_value = .5
    t.links.new(mp.outputs[0], nz.inputs['Vector'])
    cr = t.nodes.new('ShaderNodeValToRGB'); cr.location = (-300, 0); cr.color_ramp.interpolation = 'CONSTANT'
    cr.color_ramp.elements[0].color = hexc(c1); cr.color_ramp.elements[1].position = .5; cr.color_ramp.elements[1].color = hexc(c2)
    t.links.new(nz.outputs['Fac'], cr.inputs[0]); t.links.new(cr.outputs[0], bs.inputs['Base Color'])
camo('av_camo', '#5f7a2e', '#9c8048'); clean('av_bajo', '#9cc4dc', .35, coat=.5)
clean('av_vidrio', '#e8f6ff', .0, transm=1.0); clean('av_marco', '#4e6626', .35, coat=.4)
clean('av_metal', '#b8c0c8', .25, .9); clean('av_negro', '#202024', .35); clean('av_helice', '#1c1c20', .3, coat=.3)
clean('av_punta', '#ffd21e', .3, coat=.5); clean('av_spinner', '#e8302a', .25, coat=.6)       # buje rojo: color de cómic
clean('av_escape', '#6e4a3a', .5, .6); clean('av_interior', '#3e4a30', .6); clean('av_asiento', '#8a4a26', .45)
clean('av_panel', '#25282e', .4); clean('av_rueda', '#18181a', .7)
# ---------- BOMBA: verde oliva brillante con franja amarilla (lectura del giro)
clean('bomba', '#55702e', .3, coat=.6); clean('bomba_aro', '#c8ccd0', .25, .9)
# ---------- ACORAZADO: gris azulado limpio y luminoso, cubierta de teca naranja, rojo vivo bajo la flotación
clean('bq_casco', '#7f8c9a', .35, coat=.3); clean('bq_gris', '#9aa6b2', .35, coat=.3); clean('bq_gris2', '#b4bec8', .35, coat=.3)
clean('bq_rojo', '#c8322a', .4); clean('bq_negro', '#24272c', .4); clean('bq_oscuro', '#4a5560', .35, .2); clean('bq_canon', '#5e6a76', .3, .4)
clean('bq_ventana', '#1a2c3e', .05, coat=1.); clean('bq_bote', '#f4efe2', .4); clean('bq_lona', '#d2b26a', .7)
clean('bq_madera', '#b06a34', .5); clean('bq_mantel', '#ffffff', .6); clean('bq_blanco', '#ffffff', .3)
clean('bq_cadena', '#3e3e42', .35, .8); clean('bq_luz', '#fff6c8', .2, emit=('#ffe8a0', 4))
m, t, bs = clean('bq_cubierta', '#c88a4e', .5)
tc = t.nodes.new('ShaderNodeTexCoord'); tc.location = (-900, 0)
br = t.nodes.new('ShaderNodeTexBrick'); br.location = (-500, 0); br.inputs['Scale'].default_value = .5; br.inputs['Mortar Size'].default_value = .01
br.inputs['Brick Width'].default_value = 6; br.inputs['Row Height'].default_value = .18; br.offset = .37
br.inputs['Color1'].default_value = hexc('#d0925a'); br.inputs['Color2'].default_value = hexc('#c08048'); br.inputs['Mortar'].default_value = hexc('#7a4a2a')
t.links.new(tc.outputs['Object'], br.inputs['Vector']); t.links.new(br.outputs['Color'], bs.inputs['Base Color'])
for n, c in (('bqd_bronce', '#e0a840'), ('bqd_salvavidas', '#ffffff'), ('bqd_salvavidas_r', '#f0362c'), ('bqd_balsa', '#ffc838'),
             ('bqd_camo_oscuro', '#5a6878'), ('bqd_camo_claro', '#c4d0da'), ('bqd_flag_rojo', '#f0362c'), ('bqd_flag_amar', '#ffd21e'),
             ('bqd_flag_azul', '#2a64d8'), ('bqd_flag_bl', '#ffffff'), ('bqd_hidro', '#9aa8b4'), ('bqd_lona_verde', '#6a7a40')):
    if bpy.data.materials.get(n): clean(n, c, .4, .8 if n == 'bqd_bronce' else 0, coat=.3)
clean('red_boya', '#ff7a1e', .35, coat=.5); clean('red_boya2', '#26282e', .4); clean('red_cable', '#3e3a36', .5)
# ---------- PAISAJE: verdes vivos, roca gris cálida, nieve blanca limpia, casas de colores
clean('roca', '#8a8478', .8, col2='#a49c8e', scale=.05); clean('roca2', '#5e584e', .8)
clean('hierba', '#4e9a2e', .8, col2='#78b83a', scale=.03); clean('nieve', '#f4f8ff', .45)
clean('pino', '#1e6a32', .7, col2='#2e8a3e', scale=2); clean('pino2', '#2a7a36', .7, col2='#3e9a46', scale=2); clean('tronco', '#6a4428', .8)
clean('casa1', '#d23a2a', .55); clean('casa2', '#f0b03a', .55); clean('casa3', '#f6f0e0', .55)
clean('tejado', '#3e4652', .6); clean('tejado2', '#6a4a3a', .6); clean('muelle', '#8a6038', .7)
clean('faro', '#e8302a', .4, coat=.4); clean('faro2', '#ffffff', .4, coat=.4)
clean('bat_saco', '#c8b080', .8); clean('bat_canon', '#56604a', .4, .5); clean('vela', '#fff4dc', .7)

# ---------- AGUA: turquesa saturado, reflejos limpios, olas suaves (sin espuma sucia)
m = bpy.data.materials.get('agua87')
if m:
    t = m.node_tree
    for n in t.nodes:
        if n.type == 'BSDF_PRINCIPLED': bs = n
        if n.type == 'MIX': mixn = n
    mixn.inputs[6].default_value = hexc('#0e6e8a'); mixn.inputs[7].default_value = hexc('#bfe8f0')
    bs.inputs['Roughness'].default_value = .06; bs.inputs['Coat Weight'].default_value = 0
    bumps = [n for n in t.nodes if n.type == 'BUMP']
    for b, s in zip(bumps, (.6, .5, .25)): b.inputs['Strength'].default_value = s

# ---------- CIELO: azul intenso de dibujo (degradado) + nubes de cúmulo blancas y redondas (bolas fundidas, muy suaves)
sc = bpy.context.scene; w = sc.world; t = w.node_tree
for n in list(t.nodes): t.nodes.remove(n)
tc = t.nodes.new('ShaderNodeTexCoord'); tc.location = (-900, 0)
sep = t.nodes.new('ShaderNodeSeparateXYZ'); sep.location = (-700, 0); t.links.new(tc.outputs['Generated'], sep.inputs[0])
cr = t.nodes.new('ShaderNodeValToRGB'); cr.location = (-450, 0)
cr.color_ramp.elements[0].position = .5; cr.color_ramp.elements[0].color = hexc('#dff2ff')
cr.color_ramp.elements[1].position = .78; cr.color_ramp.elements[1].color = hexc('#1e7ae8')
t.links.new(sep.outputs['Z'], cr.inputs[0])
bg = t.nodes.new('ShaderNodeBackground'); bg.location = (-150, 0); bg.inputs['Strength'].default_value = 1.0; t.links.new(cr.outputs[0], bg.inputs[0])
o = t.nodes.new('ShaderNodeOutputWorld'); o.location = (100, 0); t.links.new(bg.outputs[0], o.inputs[0])
sun = bpy.data.objects['Sol']; sun.data.energy = 5.0; sun.data.angle = math.radians(4); sun.data.color = (1, .93, .80)

# nubes de dibujo: cúmulos hechos con esferas fundidas (metabolas), blancas, con sombra azulada suave
E = bpy.data.collections['E87']
for ob in [ob for ob in E.objects if ob.name.startswith('nube87')]: bpy.data.objects.remove(ob, do_unlink=True)
import random; random.seed(31)
mc, tcm, bsc = clean('nube87', '#ffffff', .9)
bsc.inputs['Subsurface Weight'].default_value = .3; bsc.inputs['Emission Color'].default_value = hexc('#eaf4ff'); bsc.inputs['Emission Strength'].default_value = .35
for k in range(12):
    mb = bpy.data.metaballs.new('nube87_%d' % k); mb.resolution = 6; mb.render_resolution = 4
    ob = bpy.data.objects.new('nube87_%d' % k, mb); E.objects.link(ob); mb.materials.append(mc)
    cx, cy, cz = random.uniform(-900, 900), random.uniform(500, 1300), random.uniform(260, 420)
    ob.location = (cx, cy, cz); s = random.uniform(.8, 1.5)
    for j in range(random.randint(6, 10)):
        e = mb.elements.new(); r = random.uniform(30, 55) * s
        e.co = (random.uniform(-110, 110) * s, random.uniform(-25, 25) * s, abs(random.gauss(0, 18)) * s); e.radius = r
    e = mb.elements.new(); e.co = (0, 0, -30 * s); e.radius = 90 * s; e.type = 'ELLIPSOID'; e.size_x, e.size_y, e.size_z = 1.6, .6, .25   # base plana

# ---------- color final: AgX Punchy, más exposición, bloom en el compositor
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Punchy'
except Exception: pass
sc.view_settings.exposure = -.3
try:
    sc.use_nodes = True
except Exception: pass
result = {'ok': True}
