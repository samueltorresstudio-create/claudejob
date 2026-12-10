"""Monta el clip: aplica el polvo de la explosión que tapa la cámara (transición sin corte: «dust» de cada fotograma)
y saca el MP4 completo y el ligero _VER para el móvil.
Uso: python3 montar_clip83.py frames.json carpeta_fotogramas salida.mp4 [fps]"""
import json, sys, os, subprocess, math, random
from PIL import Image, ImageFilter, ImageChops
S = json.load(open(sys.argv[1])); D = sys.argv[2]; OUT = sys.argv[3]; fps = sys.argv[4] if len(sys.argv) > 4 else '30'
tmp = D.rstrip('/') + '_post'; os.makedirs(tmp, exist_ok=True)
random.seed(3)
def nube(w, h, k=0):   # polvo marrón con grumos que se mueve con k
    im = Image.new('L', (w // 8, h // 8), 0); px = im.load()
    for _ in range(260):
        x, y, r = random.random() * w / 8, random.random() * h / 8, 4 + random.random() * 22
        for yy in range(int(max(0, y - r)), int(min(h / 8, y + r))):
            for xx in range(int(max(0, x - r)), int(min(w / 8, x + r))):
                d = math.hypot(xx - x, yy - y) / r
                if d < 1: px[xx, yy] = min(255, px[xx, yy] + int(70 * (1 - d)))
    return im.filter(ImageFilter.GaussianBlur(3)).resize((w, h), Image.BILINEAR)
N = None
for i, s in enumerate(S):
    src = os.path.join(D, s["name"] + '.jpg'); im = Image.open(src).convert('RGB')
    a = s.get("dust", 0)
    if a > 0:
        if N is None: N = nube(*im.size)
        dx = int(i * 9) % im.size[0]; n = ImageChops.offset(N, dx, int(i * 4))
        m = n.point(lambda v: min(255, int((v / 255 * .6 + a * .9) * 255 * min(1, a * 1.6))))
        col = Image.new('RGB', im.size, (150, 118, 82)); im = Image.composite(col, im, m)
    im.save(os.path.join(tmp, f'f_{i:05d}.jpg'), quality=93)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', fps, '-i', os.path.join(tmp, 'f_%05d.jpg'), '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], check=True)
ver = OUT.replace('.mp4', '_VER.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT, '-vf', 'scale=540:960', '-c:v', 'libx264', '-crf', '28', '-preset', 'veryfast', '-movflags', '+faststart', ver], check=True)
print(OUT, ver)
