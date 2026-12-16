# bake_clank.py — hornea la sim del CLANK en un Blender aparte, sin ventana (no depende del límite de tiempo del MCP ni se rompe al
# reanudar). Uso: blender.exe -b escena87.blend --python bake_clank.py -- <carpeta_cache> <ultimo_fotograma>
# Después, en el Blender abierto: dominio_clank → cache_type 'ALL' y la misma carpeta, y lee lo horneado.
import bpy, sys
args = sys.argv[sys.argv.index('--') + 1:]
cache, fin = args[0], int(args[1])
d = bpy.data.objects['dominio_clank']; ds = [m for m in d.modifiers if m.type == 'FLUID'][0].domain_settings
ds.cache_type = 'ALL'; ds.cache_directory = cache; ds.cache_frame_start = 1; ds.cache_frame_end = fin
bpy.context.scene.frame_start = 1; bpy.context.scene.frame_end = fin
with bpy.context.temp_override(object=d, active_object=d, selected_objects=[d]):
    bpy.ops.fluid.free_all()
    bpy.ops.fluid.bake_all()
print('BAKE_OK', cache, fin)
