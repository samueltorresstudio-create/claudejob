# hoja.py carpeta salida.jpg columnas ancho [paso] — hoja de contacto con el segundo de cada fotograma
import sys, glob, re
from PIL import Image, ImageDraw
f = sorted(glob.glob(sys.argv[1] + '/f_*.jpg')); f = f[::int(sys.argv[5]) if len(sys.argv) > 5 else 1]; c, w = int(sys.argv[3]), int(sys.argv[4]); h = w * 16 // 9; S = Image.new('RGB', (c * w, -(-len(f) // c) * h))
for i, p in enumerate(f):
    im = Image.open(p).resize((w, h)); ImageDraw.Draw(im).text((6, 4), '%.2f' % (int(re.findall(r'(\d+)\.jpg', p)[0]) / 30), fill=(255, 255, 0), stroke_width=2, stroke_fill=(0, 0, 0)); S.paste(im, (i % c * w, i // c * h))
S.save(sys.argv[2], quality=88)
