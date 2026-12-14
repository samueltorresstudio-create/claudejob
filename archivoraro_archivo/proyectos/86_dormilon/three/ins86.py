"""ins86.py — v9: compone el círculo de la mira (pasada desde el fusil) encima de cada fotograma.
  python3 ins86.py ins86.json carpeta_principal carpeta_mira carpeta_salida
  (ins86.json = python3 video86.py ins; los fotogramas sin círculo se copian tal cual)"""
import sys, os, json, shutil, math
from PIL import Image, ImageDraw, ImageFilter, ImageChops
INS = json.load(open(sys.argv[1])); MAIN, SCO, OUT = sys.argv[2:5]; os.makedirs(OUT, exist_ok=True)
RS = 470                      # radio del recorte en la pasada de la mira (centro de la imagen = donde apunta)
SS = 2                        # supermuestreo de las máscaras (bordes suaves)
def disk(size, cx, cy, r, blur=0):
    m = Image.new('L', (size[0] * SS, size[1] * SS), 0); ImageDraw.Draw(m).ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=255)
    m = m.resize(size, Image.LANCZOS); return m.filter(ImageFilter.GaussianBlur(blur)) if blur else m
def compone(im, sc, cx, cy, r, full):
    W, H = im.size
    if full > .01:   # todo lo de fuera se va a negro (mira a pantalla completa)
        im = Image.blend(im, Image.new('RGB', im.size, (5, 5, 5)), min(1, full))
    if r < 2: return im
    if full < .99:   # sombra del tubo sobre la escena
        sh = disk((W, H), cx + 10, cy + 16, r + 26, 18); im = Image.composite(Image.new('RGB', im.size, (0, 0, 0)), im, sh.point(lambda v: int(v * .55)))
    k = r / RS; cw = int(round(W * k)); ch = int(round(H * k))
    s2 = sc.resize((cw, ch), Image.LANCZOS)   # el centro de la pasada (540,960) cae en (cx,cy)
    lay = Image.new('RGB', im.size, (0, 0, 0)); lay.paste(s2, (int(round(cx - 540 * k)), int(round(cy - 960 * k))))
    # viñeta de lente
    vig = Image.new('L', im.size, 0); dv = ImageDraw.Draw(vig)
    for j in range(14):
        rr = r * (1 - j * .022); dv.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=int(255 * (1 - (1 - j / 13) ** 2 * .75)) if j < 13 else 255)
    vig = vig.filter(ImageFilter.GaussianBlur(max(1, r * .05)))
    lay = ImageChops.multiply(lay, Image.merge('RGB', (vig, vig, vig)))
    im = Image.composite(lay, im, disk((W, H), cx, cy, r))
    d = ImageDraw.Draw(im, 'RGBA'); s = max(.35, r / 470)
    # retícula: cruz fina, postes gruesos y puntos de milésima
    lw, lw2 = max(2, int(4 * s)), max(4, int(13 * s)); g = 26 * s; c = (12, 12, 12, 255)
    d.line([cx - r, cy, cx - g, cy], fill=c, width=lw); d.line([cx + g, cy, cx + r, cy], fill=c, width=lw)
    d.line([cx, cy - r, cx, cy - g], fill=c, width=lw); d.line([cx, cy + g, cx, cy + r], fill=c, width=lw)
    d.line([cx - r, cy, cx - r * .55, cy], fill=c, width=lw2); d.line([cx + r * .55, cy, cx + r, cy], fill=c, width=lw2); d.line([cx, cy + r * .55, cx, cy + r], fill=c, width=lw2)
    for j in (-4, -3, -2, -1, 1, 2, 3, 4):
        q = j * r * .11; e = 4.5 * s
        d.ellipse([cx + q - e, cy - e, cx + q + e, cy + e], fill=c); d.ellipse([cx - e, cy + q - e, cx + e, cy + q + e], fill=c)
    # tubo: aro oscuro con un brillo arriba a la izquierda
    t = max(10, int(26 * s)); d.ellipse([cx - r - t / 2, cy - r - t / 2, cx + r + t / 2, cy + r + t / 2], outline=(28, 28, 30, 255), width=t)
    d.arc([cx - r - t * .3, cy - r - t * .3, cx + r + t * .3, cy + r + t * .3], 200, 250, fill=(120, 120, 124, 200), width=max(2, int(5 * s)))
    d.ellipse([cx - r - t, cy - r - t, cx + r + t, cy + r + t], outline=(0, 0, 0, 255), width=max(2, int(4 * s)))
    # reflejo del cristal
    d.arc([cx - r * .82, cy - r * .82, cx + r * .82, cy + r * .82], 215, 245, fill=(255, 255, 255, 46), width=max(3, int(10 * s)))
    return im
fs = sorted(f for f in os.listdir(MAIN) if f.startswith('f_') and f.endswith('.jpg'))
for f in fs:
    i = str(int(f[2:8])); o = os.path.join(OUT, f)
    if i not in INS: shutil.copyfile(os.path.join(MAIN, f), o); continue
    cx, cy, r, full = INS[i]; sp = os.path.join(SCO, f)
    if not os.path.exists(sp): raise SystemExit(f'falta la pasada de la mira: {sp}')
    compone(Image.open(os.path.join(MAIN, f)).convert('RGB'), Image.open(sp).convert('RGB'), cx, cy, r, full).save(o, quality=93)
print('INS_OK', len(fs))
