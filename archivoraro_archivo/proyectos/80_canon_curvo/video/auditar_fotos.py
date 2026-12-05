# Fotos de auditoría (una por plano): zonas negras (cámara dentro de una pared, «el fondo se queda en negro», s. 20 del 79),
# fondo liso sin detalle («añade más detalles al fondo») y hoja de contacto para revisarla a ojo.
# python3 -I auditar_fotos.py <dir> f1.png f2.png …   → líneas «NIVEL<TAB>escena<TAB>mensaje»
import sys, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

out, files = sys.argv[1], sys.argv[2:]
thumbs = []
import json
try: CUT_T = float(json.load(open(os.path.join(os.path.dirname(os.path.abspath(out)), 'events.json')))['cut'])
except Exception: CUT_T = 1e9
for f in files:
    m = re.search(r'(pl|xa|xb)(\d+)_(p\d+)_([\d.]+)\.png$', f)
    kind, n, sc, t = m.group(1), m.group(2), m.group(3), m.group(4)
    im = Image.open(f).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    lum = a @ np.array([.299, .587, .114], np.float32)
    body = lum[80:1240]                      # sin la banda del subtítulo
    # 05-12: los contornos gruesos, ojos y bigotes de los primeros planos no son «huecos»: cuenta solo bloques de 40 px casi enteros en negro
    bk = (body < 14); hh, ww = (bk.shape[0] // 40) * 40, (bk.shape[1] // 40) * 40
    negro = (bk[:hh, :ww].reshape(hh // 40, 40, ww // 40, 40).mean(axis=(1, 3)) > .95).mean()
    if float(t) >= CUT_T: negro = 0      # el corte final a negro es a propósito
    if negro > .06:
        print(f'BLOQUEA\t{sc}\tplano {n} (t {t}): {negro*100:.0f} % de la imagen en negro (¿cámara dentro de una pared o mirando al vacío?)')
    # bloques de 60 px casi lisos en la mitad de arriba (el fondo)
    top = lum[80:900]
    h, w = (top.shape[0] // 60) * 60, (top.shape[1] // 60) * 60
    blk = top[:h, :w].reshape(h // 60, 60, w // 60, 60).std(axis=(1, 3))
    liso = (blk < 2.5).mean()
    if liso > .45:
        print(f'AVISO\t{sc}\tplano {n} (t {t}): fondo liso en el {liso*100:.0f} % de la mitad de arriba (pared sin detalles)')
    if kind != 'pl': continue
    th = im.resize((270, 480))
    d = ImageDraw.Draw(th)
    d.rectangle([0, 0, 270, 34], fill=(0, 0, 0))
    d.text((6, 6), f'{n} {sc} {t}s', fill=(255, 230, 90), font=ImageFont.load_default(size=22) if hasattr(ImageFont, 'load_default') else None)
    thumbs.append(th)

if thumbs:
    cols = 8
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 270, rows * 480), (20, 20, 20))
    for i, th in enumerate(thumbs):
        sheet.paste(th, ((i % cols) * 270, (i // cols) * 480))
    sheet.save(os.path.join(out, 'hoja.jpg'), quality=82)
