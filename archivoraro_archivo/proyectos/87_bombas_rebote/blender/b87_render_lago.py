# b87_render_lago.py — renderiza fotogramas del «Verás» (el lago) con color vivo de dibujo: Standard + contraste medio-alto.
# El resto del vídeo sigue con AgX Punchy. Uso: blender -b escena87.blend --python b87_render_lago.py -- carpeta pct f1 f2 ...  (f1-f2 = rango)
import bpy, sys, os
a = sys.argv[sys.argv.index('--') + 1:]; out, pct, fs = a[0], int(a[1]), a[2:]
sc = bpy.context.scene; v = sc.view_settings
v.view_transform = 'Standard'; v.look = 'Medium High Contrast'; v.exposure = -.4
sc.render.resolution_percentage = pct; os.makedirs(out, exist_ok=True)
lista = []
for x in fs:
    if '-' in x: i, j = map(int, x.split('-')); lista += list(range(i, j + 1))
    else: lista.append(int(x))
for f in lista:
    sc.frame_set(f); sc.render.filepath = os.path.join(out, 'f87_%04d.jpg' % f); bpy.ops.render.render(write_still=True)
