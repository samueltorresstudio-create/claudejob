# b87_materiales.py — se ejecuta DENTRO del Blender abierto (add-on MCP) después de cargar mar87.py.
# Materiales realistas (Principled + texturas procedurales), cielo físico, sol, agua del fiordo y ajustes de render Cycles.
import bpy, math

def nt(m):
    m.use_nodes = True; t = m.node_tree
    for n in list(t.nodes): t.nodes.remove(n)
    out = t.nodes.new('ShaderNodeOutputMaterial'); out.location = (600, 0)
    bs = t.nodes.new('ShaderNodeBsdfPrincipled'); bs.location = (300, 0)
    t.links.new(bs.outputs[0], out.inputs[0]); return t, bs, out

def hexc(h, a=1.0):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c) + (a,)

def tex_coord(t, kind='Object'):
    tc = t.nodes.new('ShaderNodeTexCoord'); tc.location = (-1200, 0); return tc.outputs[kind]

def noise_mix(t, bs, c1, c2, scale=4., detail=6., rough=(.6, .6), bump=0., kind='Object', ramp=(.42, .58), coord=None):
    """color = mezcla de dos tonos según ruido; rugosidad y relieve del mismo ruido."""
    co = coord or tex_coord(t, kind)
    nz = t.nodes.new('ShaderNodeTexNoise'); nz.location = (-900, 0); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = detail
    t.links.new(co, nz.inputs['Vector'])
    cr = t.nodes.new('ShaderNodeValToRGB'); cr.location = (-600, 100)
    cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = ramp
    cr.color_ramp.elements[0].color, cr.color_ramp.elements[1].color = hexc(c1), hexc(c2)
    t.links.new(nz.outputs['Fac'], cr.inputs[0]); t.links.new(cr.outputs[0], bs.inputs['Base Color'])
    mr = t.nodes.new('ShaderNodeMapRange'); mr.location = (-600, -150); mr.inputs[3].default_value, mr.inputs[4].default_value = rough
    t.links.new(nz.outputs['Fac'], mr.inputs[0]); t.links.new(mr.outputs[0], bs.inputs['Roughness'])
    if bump:
        b = t.nodes.new('ShaderNodeBump'); b.location = (0, -300); b.inputs['Strength'].default_value = bump
        t.links.new(nz.outputs['Fac'], b.inputs['Height']); t.links.new(b.outputs[0], bs.inputs['Normal'])
    return nz, cr

def simple(name, col, rough=.5, metal=0., emit=None, alpha=None, transm=0.):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); t, bs, out = nt(m)
    bs.inputs['Base Color'].default_value = hexc(col); bs.inputs['Roughness'].default_value = rough; bs.inputs['Metallic'].default_value = metal
    if emit: bs.inputs['Emission Color'].default_value = hexc(emit[0]); bs.inputs['Emission Strength'].default_value = emit[1]
    if transm: bs.inputs['Transmission Weight'].default_value = transm; bs.inputs['IOR'].default_value = 1.5
    if alpha is not None: bs.inputs['Alpha'].default_value = alpha
    return m, t, bs

# ---------- AVIÓN: camuflaje verde/tierra de la RAF (manchas grandes), panza gris, remaches y paneles
def camo(name, belly=False):
    m = bpy.data.materials.get(name); t, bs, out = nt(m)
    co = tex_coord(t, 'Object')
    if belly:
        noise_mix(t, bs, '#9ea5a6', '#b4babb', scale=3, rough=(.45, .6), coord=co)
    else:
        mp = t.nodes.new('ShaderNodeMapping'); mp.location = (-1050, 0); mp.inputs['Scale'].default_value = (.35, .35, .35)
        t.links.new(co, mp.inputs['Vector'])
        nz = t.nodes.new('ShaderNodeTexNoise'); nz.location = (-850, 0); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 1.5; nz.inputs['Distortion'].default_value = .6
        t.links.new(mp.outputs[0], nz.inputs['Vector'])
        cr = t.nodes.new('ShaderNodeValToRGB'); cr.location = (-600, 100); cr.color_ramp.interpolation = 'CONSTANT'
        cr.color_ramp.elements[0].color = hexc('#4b5536'); cr.color_ramp.elements[1].position = .5; cr.color_ramp.elements[1].color = hexc('#6e5f3e')
        t.links.new(nz.outputs['Fac'], cr.inputs[0])
        # suciedad / desgaste
        nz2 = t.nodes.new('ShaderNodeTexNoise'); nz2.location = (-850, -300); nz2.inputs['Scale'].default_value = 40; nz2.inputs['Detail'].default_value = 8
        t.links.new(co, nz2.inputs['Vector'])
        mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.location = (-300, 100)
        mx.inputs['Factor'].default_value = .25
        t.links.new(cr.outputs[0], mx.inputs[6]); t.links.new(nz2.outputs['Color'], mx.inputs[7]); t.links.new(mx.outputs[2], bs.inputs['Base Color'])
        bs.inputs['Roughness'].default_value = .55
    # paneles y remaches: líneas de un patrón de ladrillos usadas como relieve
    br = t.nodes.new('ShaderNodeTexBrick'); br.location = (-600, -500)
    br.inputs['Scale'].default_value = 1.2; br.inputs['Mortar Size'].default_value = .006; br.offset = .5
    br.inputs['Color1'].default_value = (1, 1, 1, 1); br.inputs['Color2'].default_value = (1, 1, 1, 1); br.inputs['Mortar'].default_value = (0, 0, 0, 1)
    t.links.new(co, br.inputs['Vector'])
    b = t.nodes.new('ShaderNodeBump'); b.location = (0, -400); b.inputs['Strength'].default_value = .25; b.inputs['Distance'].default_value = .02
    t.links.new(br.outputs['Fac'], b.inputs['Height']); t.links.new(b.outputs[0], bs.inputs['Normal'])
camo('av_camo'); camo('av_bajo', belly=True)
m, t, bs = simple('av_vidrio', '#cfe6f0', rough=.02, transm=1.0); bs.inputs['IOR'].default_value = 1.45
simple('av_marco', '#4b5536', .5); simple('av_metal', '#7c8288', .35, .9); simple('av_negro', '#1c1c1f', .5)
simple('av_helice', '#18181a', .4); simple('av_punta', '#f0be2a', .45); simple('av_spinner', '#2a2c2e', .3, .6)
simple('av_escape', '#5a3a2a', .7, .6); simple('av_interior', '#3a4030', .7); simple('av_asiento', '#5a3a26', .6)
simple('av_panel', '#202226', .5); simple('av_rueda', '#141414', .8)

# ---------- BOMBA: acero pintado oliva, arañazos que dejan ver el metal
m = bpy.data.materials['bomba']; t, bs, out = nt(m)
noise_mix(t, bs, '#3e4632', '#5a6248', scale=8, rough=(.35, .7), bump=.15, ramp=(.3, .75))
simple('bomba_aro', '#55585a', .3, .9)

# ---------- ACORAZADO: gris naval con chapas, óxido en las juntas, línea de flotación
def acero_naval(name, base='#7d848b', base2='#6c737a', rust=True, scale_plate=.18):
    m = bpy.data.materials.get(name); t, bs, out = nt(m); co = tex_coord(t, 'Object')
    nz, cr = noise_mix(t, bs, base2, base, scale=1.2, rough=(.45, .75), coord=co)
    br = t.nodes.new('ShaderNodeTexBrick'); br.location = (-600, -500); br.inputs['Scale'].default_value = scale_plate
    br.inputs['Mortar Size'].default_value = .01; br.inputs['Color1'].default_value = (1, 1, 1, 1); br.inputs['Color2'].default_value = (.93, .93, .93, 1); br.inputs['Mortar'].default_value = (0, 0, 0, 1)
    t.links.new(co, br.inputs['Vector'])
    b = t.nodes.new('ShaderNodeBump'); b.location = (0, -400); b.inputs['Strength'].default_value = .35; b.inputs['Distance'].default_value = .05
    t.links.new(br.outputs['Fac'], b.inputs['Height']); t.links.new(b.outputs[0], bs.inputs['Normal'])
    if rust:   # chorretones de óxido verticales: ruido estirado en z
        mp = t.nodes.new('ShaderNodeMapping'); mp.location = (-1000, -800); mp.inputs['Scale'].default_value = (1.5, 1.5, .08); t.links.new(co, mp.inputs['Vector'])
        n2 = t.nodes.new('ShaderNodeTexNoise'); n2.location = (-800, -800); n2.inputs['Scale'].default_value = 6; n2.inputs['Detail'].default_value = 4; t.links.new(mp.outputs[0], n2.inputs['Vector'])
        r2 = t.nodes.new('ShaderNodeValToRGB'); r2.location = (-550, -800); r2.color_ramp.elements[0].position = .6; r2.color_ramp.elements[1].position = .75
        t.links.new(n2.outputs['Fac'], r2.inputs[0])
        mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.location = (-150, 150)
        mx.inputs[7].default_value = hexc('#6a4430')
        t.links.new(r2.outputs[0], mx.inputs['Factor']); t.links.new(cr.outputs[0], mx.inputs[6])
        mul = t.nodes.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.location = (50, 150); mul.inputs['Factor'].default_value = 1
        t.links.new(mx.outputs[2], mul.inputs[6]); t.links.new(br.outputs['Color'], mul.inputs[7]); t.links.new(mul.outputs[2], bs.inputs['Base Color'])
acero_naval('bq_casco', '#6f777e', '#5f676e'); acero_naval('bq_gris', '#868d94', '#767d84', scale_plate=.3)
acero_naval('bq_gris2', '#959ba1', '#868c92', rust=False, scale_plate=.5)
simple('bq_rojo', '#7a2a22', .7); simple('bq_negro', '#202226', .6); simple('bq_oscuro', '#3c4248', .5, .3); simple('bq_canon', '#4e545a', .35, .6)
m, t, bs = simple('bq_ventana', '#14202a', .05); bs.inputs['Specular IOR Level'].default_value = .8
simple('bq_bote', '#e4ddca', .6); simple('bq_lona', '#a8986a', .9); simple('bq_mantel', '#f4f0e6', .8); simple('bq_blanco', '#f6f4ee', .3)
simple('bq_cadena', '#3a3a3c', .4, .8); simple('bq_luz', '#fff4c0', .2, emit=('#ffe8a0', 3))
m = bpy.data.materials['bq_madera']; t, bs, out = nt(m); noise_mix(t, bs, '#6e4426', '#9a6a40', scale=12, rough=(.5, .7))
# cubierta de tablones de teca
m = bpy.data.materials['bq_cubierta']; t, bs, out = nt(m); co = tex_coord(t, 'Object')
br = t.nodes.new('ShaderNodeTexBrick'); br.location = (-700, 0); br.inputs['Scale'].default_value = .5; br.inputs['Mortar Size'].default_value = .012
br.inputs['Brick Width'].default_value = 6; br.inputs['Row Height'].default_value = .18; br.offset = .37
br.inputs['Color1'].default_value = hexc('#a77d52'); br.inputs['Color2'].default_value = hexc('#8c6640'); br.inputs['Mortar'].default_value = hexc('#2a2018')
t.links.new(co, br.inputs['Vector']); t.links.new(br.outputs['Color'], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = .75
b = t.nodes.new('ShaderNodeBump'); b.location = (0, -300); b.inputs['Strength'].default_value = .4; t.links.new(br.outputs['Fac'], b.inputs['Height']); t.links.new(b.outputs[0], bs.inputs['Normal'])

simple('red_boya', '#d8662a', .5); simple('red_boya2', '#26282c', .5); simple('red_cable', '#3a3632', .7, .4)

# ---------- PAISAJE
m = bpy.data.materials['roca']; t, bs, out = nt(m); noise_mix(t, bs, '#5a5650', '#8a847a', scale=.08, detail=10, rough=(.7, .95), bump=.6)
m = bpy.data.materials['roca2']; t, bs, out = nt(m); noise_mix(t, bs, '#3e3a34', '#6a6258', scale=.2, detail=10, rough=(.6, .9), bump=.6)
m = bpy.data.materials['hierba']; t, bs, out = nt(m); noise_mix(t, bs, '#2e4a22', '#5a6e34', scale=.05, detail=8, rough=(.8, 1), bump=.3)
m = bpy.data.materials['nieve']; t, bs, out = nt(m); noise_mix(t, bs, '#d8e0e8', '#ffffff', scale=.04, detail=6, rough=(.35, .6), bump=.2)
for n, c1, c2 in (('pino', '#18301c', '#2a4a2a'), ('pino2', '#20381e', '#36502e')):
    m = bpy.data.materials[n]; t, bs, out = nt(m); noise_mix(t, bs, c1, c2, scale=3, detail=4, rough=(.8, 1), bump=.8)
simple('tronco', '#4a3424', .9)
for n, c1, c2 in (('casa1', '#7a2a1e', '#8e3424'), ('casa2', '#b0803a', '#c4924a'), ('casa3', '#e8e0cc', '#f4eedc')):
    m = bpy.data.materials[n]; t, bs, out = nt(m); noise_mix(t, bs, c1, c2, scale=2, rough=(.7, .9))
simple('tejado', '#34363a', .8); simple('tejado2', '#4a3c32', .85); simple('muelle', '#6a4c30', .9)
simple('faro', '#b82a24', .5); simple('faro2', '#f0ece2', .5)
m = bpy.data.materials['bat_saco']; t, bs, out = nt(m); noise_mix(t, bs, '#8a7a56', '#a8966c', scale=6, rough=(.9, 1), bump=.5)
simple('bat_canon', '#464a40', .5, .5); simple('vela', '#f0e8d0', .8)

# ---------- MUNDO: cielo físico (Nishita/Multiple scattering), sol bajo de mañana
sc = bpy.context.scene
w = sc.world or bpy.data.worlds.new('W87'); sc.world = w; w.use_nodes = True; t = w.node_tree
for n in list(t.nodes): t.nodes.remove(n)
sky = t.nodes.new('ShaderNodeTexSky'); sky.location = (-400, 0)
try: sky.sky_type = 'MULTIPLE_SCATTERING'
except Exception: sky.sky_type = 'NISHITA'
sky.sun_elevation = math.radians(28); sky.sun_rotation = math.radians(150); sky.altitude = 50; sky.air_density = 1.0; sky.aerosol_density = 1.6
bg = t.nodes.new('ShaderNodeBackground'); bg.location = (-100, 0); bg.inputs['Strength'].default_value = .25
o = t.nodes.new('ShaderNodeOutputWorld'); o.location = (150, 0)
t.links.new(sky.outputs[0], bg.inputs[0]); t.links.new(bg.outputs[0], o.inputs[0])
sun = bpy.data.objects.get('Sol')
if not sun:
    ld = bpy.data.lights.new('Sol', 'SUN'); sun = bpy.data.objects.new('Sol', ld); bpy.data.collections['E87'].objects.link(sun)
sun.data.energy = 4.0; sun.data.angle = math.radians(1.5); sun.data.color = (1, .95, .86)
sun.rotation_euler = (math.radians(90 - 28), 0, math.radians(150 + 180 - 180))

# ---------- render
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 96; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8; sc.cycles.transmission_bounces = 8; sc.cycles.volume_bounces = 1
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.film_transparent = False
result = 'ok'
