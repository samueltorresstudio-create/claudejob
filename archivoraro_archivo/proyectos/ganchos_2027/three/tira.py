#!/usr/bin/env python3
# tira.py CARPETA SALIDA.jpg [desde hasta paso columnas ancho] — hoja con los fotogramas ya hechos de un clip
import sys, os
from PIL import Image, ImageDraw
d, o = sys.argv[1:3]; a, b, p, c, w = (list(map(int, sys.argv[3:])) + [0, 116, 6, 10, 200][len(sys.argv) - 3:]); h = w * 16 // 9; L = [i for i in range(a, b + 1, p) if os.path.exists(f'{d}/f_{i:06d}.jpg')]
S = Image.new('RGB', (c * w, -(-len(L) // c) * h)); D = ImageDraw.Draw(S)
for k, i in enumerate(L): x, y = k % c * w, k // c * h; S.paste(Image.open(f'{d}/f_{i:06d}.jpg').resize((w - 3, h - 3)), (x, y)); D.text((x + 5, y + 4), f'{i / 30:.2f}', fill='red')
S.save(o, quality=86)
