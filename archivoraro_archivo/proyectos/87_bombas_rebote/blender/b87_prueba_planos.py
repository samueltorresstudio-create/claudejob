# b87_prueba_planos.py — renderiza fotogramas sueltos del montaje para revisarlos (sin interfaz).
# Uso: blender -b escena87.blend --python b87_prueba_planos.py -- <plan87.json> <carpeta_salida> [pct] [u ...]
#   u = punto de cada plano a renderizar (0..1), por defecto 0.5. Archivos: <plano>_<u>_f<fotograma>.jpg
import bpy, sys, os, json
a = sys.argv[sys.argv.index('--') + 1:]
plan = json.load(open(a[0], encoding='utf8')); out = a[1]; pct = int(a[2]) if len(a) > 2 else 50
us = [float(x) for x in a[3:]] or [.5]
os.makedirs(out, exist_ok=True)
sc = bpy.context.scene; sc.render.resolution_percentage = pct; sc.eevee.taa_render_samples = 12
for p in plan['planos']:
    for u in us:
        f = int(round(p['f0'] + (p['f1'] - p['f0']) * u))
        sc.frame_set(f); sc.render.filepath = os.path.join(out, '%s_%02d_f%04d.jpg' % (p['n'], int(u * 100), f))
        bpy.ops.render.render(write_still=True); print('HECHO', p['n'], f, flush=True)
