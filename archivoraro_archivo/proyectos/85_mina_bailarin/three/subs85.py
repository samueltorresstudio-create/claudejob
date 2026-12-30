# subs85.py — subtítulos BLANCOS palabra a palabra (mismo estilo que el 84: Inter Black, borde oscuro, mayúsculas, trozos de 1–2 palabras,
# línea base y=1460) pintados encima de los fotogramas ya renderizados. Uso: python3 subs85.py words85.json carpeta_in carpeta_out [fps]
import sys, os, json, re, unicodedata
from PIL import Image, ImageDraw, ImageFont
W = json.load(open(sys.argv[1])); IN, OUT = sys.argv[2], sys.argv[3]; FPS = float(sys.argv[4]) if len(sys.argv) > 4 else 30
os.makedirs(OUT, exist_ok=True)
nrm = lambda s: re.sub(r'[^a-z0-9ñ]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
CH = []; cur = []
def flush():
    global cur
    if cur: CH.append([cur[0][0], cur[-1][1], re.sub(r'[,.:;…]+$', '', ' '.join(w[2] for w in cur).replace('«', '').replace('»', '')).upper()]); cur = []
for i, w in enumerate(W):
    nx = W[i + 1] if i + 1 < len(W) else None
    if cur and len(' '.join(x[2] for x in cur) + ' ' + w[2]) > 17: flush()
    cur.append(w); txt = ' '.join(x[2] for x in cur); corta = len(nrm(w[2])) <= 3 and not re.search(r'[,.:…?!»]$', w[2])
    if (not nx or nx[3] != w[3] or re.search(r'[.:…?!»]$', w[2]) or (w[2].endswith(',') and not txt.startswith('«'))
            or (not corta and (len(cur) >= 2 or len(nrm(w[2])) >= 9)) or (nx and len(nrm(nx[2])) >= 9 and not corta) or len(cur) >= 3): flush()
def sub(t):
    r = ''
    for i, c in enumerate(CH):
        nx = CH[i + 1] if i + 1 < len(CH) else None
        if t >= c[0] - .04 and (not nx or t < nx[0] - .04):
            r = '' if ((nx and nx[0] - c[1] > .7 and t > c[1] + .35) or (not nx and t > c[1] + .5)) else c[2]
    return r
FONT = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; fonts = {}
def font(n):
    if n not in fonts: fonts[n] = ImageFont.truetype(FONT, n)
    return fonts[n]
fs = sorted(f for f in os.listdir(IN) if re.match(r'f_\d+\.jpg$', f))
for k, f in enumerate(fs):
    t = int(f[2:-4]) / FPS; s = sub(t); im = Image.open(os.path.join(IN, f)).convert('RGB')
    if s:
        n = min(112, int(960 / (len(s) * .68))); d = ImageDraw.Draw(im); F = font(n)
        d.text((540, 1460), s, font=F, fill=(255, 255, 255), anchor='ms', stroke_width=13, stroke_fill=(26, 18, 16))
    im.save(os.path.join(OUT, f), quality=92)
json.dump(CH, open(os.path.join(OUT, '..', 'subs85_trozos.json'), 'w'), ensure_ascii=False)
print('subs', len(CH), 'trozos,', len(fs), 'fotogramas')
