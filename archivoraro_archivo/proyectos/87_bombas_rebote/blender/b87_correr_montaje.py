# b87_correr_montaje.py — ejecuta el montaje maestro SIN interfaz (la conexión MCP se cuelga con trabajos largos).
# Uso: blender -b escena87_pre_montaje.blend --python b87_correr_montaje.py -- <carpeta_seq> <carpeta_json>
# Guarda el resultado en escena87.blend (la copia limpia sigue en escena87_pre_montaje.blend).
import bpy, sys, os, time
args = sys.argv[sys.argv.index('--') + 1:]
AQUI = os.path.dirname(bpy.data.filepath)
g = {'SEQ': args[0], 'J': args[1]}
t = time.time()
exec(open(os.path.join(AQUI, 'b87_montaje.py'), encoding='utf8').read(), g)
r = g['montar']()
print('MONTAJE OK', r, round(time.time() - t, 1), 's')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(AQUI, 'escena87.blend'))
print('GUARDADO')
