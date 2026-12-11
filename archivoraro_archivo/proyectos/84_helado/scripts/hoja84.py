# python3 hoja84.py <carpeta boc84> <salida.jpg> [claves...]  → hoja de fotos con número y nombre
import sys
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1], sys.argv[2]
ks = sys.argv[3:] or ['escenario','roca','reparto','nuevo','granja','b1','b2','b3','b4','b5','pueblo','b6']
w, h, cols = 360, 640, 4
rows = (len(ks) + cols - 1) // cols
S = Image.new('RGB', (cols * w + (cols + 1) * 12, rows * (h + 44) + 12), (24, 24, 28))
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
except Exception: F = ImageFont.load_default()
for i, k in enumerate(ks):
    im = Image.open(f'{d}/c_{k}.png').convert('RGB').resize((w, h))
    x, y = 12 + (i % cols) * (w + 12), 12 + (i // cols) * (h + 44)
    S.paste(im, (x, y + 40)); ImageDraw.Draw(S).text((x + 4, y + 6), f'{i+1}. {k}', fill=(255, 255, 255), font=F)
S.save(out, quality=88)
