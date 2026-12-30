# b87_camaras.py — cámaras de los PLANOS REALES del 87 con los personajes dentro del mundo (16-12-2026).
# Una cámara por plano (cam87_<plano>) con movimiento propio: clave en f0 (p0→l0) y en f1 (p1→l1), nunca quieta.
# montar('p05_capitan') coloca el AVION de ese plano, enseña solo los personajes de ese plano, hace que miren a su cámara
# y la pone activa en el fotograma f0. Coordenadas DE BLENDER (x, y, z), no de three.
# Rangos de fotogramas: 1-30 son las sims (rebote en y≈-88, clank en el casco x=6) y 200-290 el hongo; el resto van de 400 en adelante
# solo para colocar (la animación de verdad se hace en el montaje con la voz).
# Uso en Blender: exec de b87_agua_camara.py y b87_personajes.py antes (dan plano() y sprite()); luego exec de este y montar(...).
import bpy, math
from mathutils import Vector

E = bpy.data.collections['E87']
A = bpy.data.objects['AVION']
HONGO_AV = ((52, -262, 30), (0.12, -0.45, 3.69))            # pose del avión del plano del hongo (bocetos 07)
PIES_PI = (-0.42, 3.85, 0.72); PIES_CP = (0.44, 3.85, 0.76)  # pies de los pilotos en coords locales del AVION (b87_cupula)
CUB = 10.69                                                  # cubierta en x≈53 (mesa del desayuno en (53.6, -4))

# personajes de pie: (png, H, pies en el mundo, flip). Los pilotos son pj_pi / pj_cp de b87_cupula (sentados, piernas cortadas).
PLANOS = {
    # 1 · gancho: rasante abriendo surco, el barco al fondo; 3/4 trasero bajo, la cámara se acerca y sube con el avión
    'p01_gancho': dict(f=(400, 460), av=((0, -400, 3.0), (0, 0, 0)), fov=46,
                       p0=(-6.0, -407.0, 3.9), l0=(0.6, -393, 3.6), p1=(-4.6, -404.6, 4.7), l1=(0.4, -391, 3.7), pj=['pi', 'cp']),
    # 2 · cabina: los dos de frente (grito del copiloto, respuesta del piloto)
    'p02_cabina': dict(f=(470, 560), av=((0, -300, 3.0), (0, 0, 0)), fov=44,
                       p0=(1.35, -292.3, 6.0), l0=(0.05, -296.1, 4.75), p1=(0.85, -292.6, 5.85), l1=(0.05, -296.1, 4.7), pj=['pi', 'cp']),
    # 3 · bomba girando bajo la panza, agua a toda velocidad
    'p03_bomba': dict(f=(560, 610), av=((0, -250, 3.0), (0, 0, 0)), fov=46,
                      p0=(5.2, -253.5, 0.7), l0=(0, -248.6, 1.2), p1=(4.4, -250.6, 0.8), l1=(0, -248.2, 1.2), pj=['pi', 'cp']),
    # 4 · suelta y primer bote (sim 1-30): el avión ya ha soltado y tira hacia arriba dentro del plano (protagonismo)
    'p04_bote': dict(f=(1, 30), av=((-5.0, -68, 9.0), (0.22, 0.12, 0)), fov=44,
                     p0=(9.5, -99, 2.2), l0=(-0.5, -80, 4.2), p1=(8.0, -96, 2.8), l1=(-0.5, -78, 4.6), pj=['pi', 'cp']),
    # 5 · el capitán desayuna en cubierta, visto desde el lado del mar
    'p05_capitan': dict(f=(620, 700), av=None, fov=30,
                        p0=(55.4, -10.6, 12.9), l0=(53.6, -3.0, 11.85), p1=(54.4, -10.0, 12.7), l1=(53.6, -2.8, 11.8),
                        pie={'ca7_p05': ('ca7_reparto.png', 1.8, (53.6, -2.55, CUB), False)}),
    # 6 · rebotes sobre la red: el capitán en primer plano junto a la borda reaccionando, el mar y las boyas detrás.
    #     OJO: el barco se estrecha hacia popa (borde de la cubierta: y=-13,5 en x=40, -12,1 en x=50, -10,2 en x=56); en x>50 cerca del borde se flota.
    'p06_rebotes': dict(f=(700, 780), av=None, fov=40,
                        p0=(45.5, -6.9, 12.58), l0=(38.0, -40, 1.0), p1=(45.0, -7.4, 12.4), l1=(37.0, -40, 0.8),
                        pie={'ca7_p06': ('ca7_reparto.png', 1.8, (44.0, -11.9, 9.58), False)}),
    # 7 · ¡clank! contra el casco (sim 1-30), el marinero en el ojo de buey ya está puesto (SIMC87)
    'p07_clank': dict(f=(1, 30), av=None, fov=40,
                      p0=(13.5, -25.5, 2.2), l0=(6.6, -13.0, 2.6), p1=(11.5, -22.5, 2.8), l1=(6.8, -13.0, 3.0)),
    # 8 · hongo (200-290) con el avión huyendo delante y los pilotos en la cúpula
    'p08_hongo': dict(f=(200, 290), av=HONGO_AV, fov=52,
                      p0=(70, -330, 14), l0=None, p1=(72, -326, 15.5), l1=None, pj=['pi', 'cp']),
    # 9 · el capitán en el agua buscando su taza, el casco detrás
    'p09_agua': dict(f=(800, 870), av=None, fov=38,
                     p0=(43.2, -27.5, 0.7), l0=(40, -20.5, 1.1), p1=(41.8, -26.4, 0.9), l1=(40, -20.5, 1.1),
                     pie={'ca7_p09': ('ca7_reparto.png', 1.8, (40, -20.5, -1.15), False)}),
    # 10 · remate del copiloto, serio, primer plano en la cabina
    'p10_copiloto': dict(f=(870, 940), av=((0, -300, 3.0), (0, 0, 0)), fov=34,
                         p0=(0.75, -293.9, 5.15), l0=(0.44, -296.15, 4.75), p1=(0.65, -294.1, 5.1), l1=(0.44, -296.15, 4.75), pj=['pi', 'cp']),
}

SIN_BOMBA = {'p04_bote', 'p08_hongo', 'p10_copiloto'}

def _look(cam, p, l):
    P, L = Vector(p), Vector(l); cam.location = P
    cam.rotation_euler = (L - P).to_track_quat('-Z', 'Y').to_euler()

def camara(nombre):
    d = PLANOS[nombre]; n = 'cam87_' + nombre
    cam = bpy.data.objects.get(n)
    if not cam:
        cam = bpy.data.objects.new(n, bpy.data.cameras.new(n)); E.objects.link(cam)
    cam.data.sensor_fit = 'VERTICAL'; cam.data.angle_y = math.radians(d['fov']); cam.data.clip_start = .05; cam.data.clip_end = 5000
    cam.animation_data_clear()
    f0, f1 = d['f']
    if d['l0'] is None:                       # plano del hongo: se conserva la orientación de la cámara de los bocetos
        base = bpy.data.objects['Camera'].rotation_euler.copy()
        for f, p in ((f0, d['p0']), (f1, d['p1'])):
            cam.location = p; cam.rotation_euler = base
            cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    else:
        for f, p, l in ((f0, d['p0'], d['l0']), (f1, d['p1'], d['l1'])):
            _look(cam, p, l); cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    return cam

def _pilotos(cam):
    for k, pies in (('pi', PIES_PI), ('cp', PIES_CP)):
        o = bpy.data.objects['pj_' + k]
        if o.parent is not A:
            o.parent = A; o.matrix_parent_inverse.identity()
        o.location = pies
        for c in o.constraints:
            if c.type == 'LOCKED_TRACK': c.target = cam

def _pie(clave, png, H, pies, flip, cam, sprite):
    o = bpy.data.objects.get('pj_' + clave)
    if not o:
        o = sprite(clave, png, H, pies, flip=flip, cam=cam)
    o.location = pies
    for c in o.constraints:
        if c.type == 'LOCKED_TRACK': c.target = cam
    return o

def montar(nombre, sprite=None):
    d = PLANOS[nombre]; cam = camara(nombre)
    if d.get('av'):
        A.location, A.rotation_euler = d['av'][0], d['av'][1]
    A.hide_render = A.hide_viewport = False
    visibles = set()
    if d.get('pj'):
        _pilotos(cam); visibles |= {'pj_pi', 'pj_cp'}
    for clave, (png, H, pies, flip) in d.get('pie', {}).items():
        _pie(clave, png, H, pies, flip, cam, sprite); visibles.add('pj_' + clave)
    for o in bpy.data.objects:
        if o.name.startswith('pj_'):
            o.hide_render = o.hide_viewport = o.name not in visibles
    # Cada objeto guarda en '_hr87' si estaba oculto de origen (dominios de las sims, agua inicial, objetos de partículas, destello
    # y rayas del hongo, av_cabina/av_marcos viejos): montar() solo oculta de más, nunca enseña lo que estaba oculto.
    def ver(o, si):
        if '_hr87' not in o: o['_hr87'] = o.hide_render
        o.hide_render = bool(o['_hr87']) or not si
    con_avion = bool(d.get('av'))                # el avión no sale en los planos del barco
    for o in [A] + list(A.children_recursive):
        if o.name.startswith('pj_'): continue
        ver(o, con_avion and not (nombre in SIN_BOMBA and o.name in ('bomba', 'bomba_det')))   # SIN_BOMBA: ya la ha soltado
    # efectos: cada uno solo en su plano (si no, el hongo crecido y las metabolas de las sims salen en los demás)
    efectos = {'hongo': nombre == 'p08_hongo', 'SIM87': nombre == 'p04_bote', 'SIMC87': nombre == 'p07_clank'}
    for o in bpy.data.objects:
        if o.name.startswith('hongo'): ver(o, efectos['hongo'])
    for c in ('SIM87', 'SIMC87'):
        for o in bpy.data.collections[c].objects: ver(o, efectos[c])
    s = bpy.context.scene; s.camera = cam; s.frame_set(d['f'][0])
    return cam

def montar_todo(sprite):
    for n in PLANOS: camara(n)
    return list(PLANOS)

result = {'ok': True, 'planos': list(PLANOS)}
