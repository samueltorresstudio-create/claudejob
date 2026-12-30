import bpy, sys, os
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; os.makedirs(out, exist_ok=True)
sc = bpy.context.scene; sc.render.resolution_percentage = 40; sc.eevee.taa_render_samples = 12
for f in [int(x) for x in a[1:]]:
    sc.frame_set(f); sc.render.filepath = os.path.join(out, 'f%04d.jpg' % f); bpy.ops.render.render(write_still=True)
