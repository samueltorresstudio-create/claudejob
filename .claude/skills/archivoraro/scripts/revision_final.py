#!/usr/bin/env python3
"""Revisión OBLIGATORIA antes de entregar: hojas del mp4 FINAL y entero a 3 fps.
Uso: python3 -I revision_final.py video.mp4 carpeta_salida [fps]
Saca hojas de 24 miniaturas (8x3) con el segundo encima. Ábrelas TODAS con Read
y repasa la lista de lessons.md («Revisión final obligatoria») en cada miniatura."""
import sys, os, glob, subprocess
from PIL import Image, ImageDraw
v, out = sys.argv[1], sys.argv[2]; fps = float(sys.argv[3]) if len(sys.argv) > 3 else 3
os.makedirs(out, exist_ok=True)
for f in glob.glob(os.path.join(out, 't_*.jpg')) + glob.glob(os.path.join(out, 'hoja_*.jpg')): os.remove(f)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', v, '-vf', f'fps={fps},scale=270:-1', '-q:v', '4', os.path.join(out, 't_%04d.jpg')], check=True)
fs = sorted(glob.glob(os.path.join(out, 't_*.jpg'))); w, h = Image.open(fs[0]).size; n = 24
for s in range(0, len(fs), n):
    c = Image.new('RGB', (8 * w, 3 * (h + 16)), 'white'); d = ImageDraw.Draw(c)
    for i, f in enumerate(fs[s:s + n]):
        x, y = (i % 8) * w, (i // 8) * (h + 16); c.paste(Image.open(f), (x, y + 16)); d.text((x + 4, y + 2), f'{(s + i) / fps:.2f}s', fill='black')
    c.save(os.path.join(out, f'hoja_{s // n:02d}.jpg'), quality=85)
for f in fs: os.remove(f)
print(len(glob.glob(os.path.join(out, 'hoja_*.jpg'))), 'hojas en', out)
