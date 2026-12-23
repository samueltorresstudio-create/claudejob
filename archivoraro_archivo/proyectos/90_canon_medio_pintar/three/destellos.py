# python3 destellos.py carpeta…  → fotogramas sueltos en los que algo aparece o desaparece (distintos del de antes y del de después, que entre sí se parecen)
import sys, glob, numpy as np
from PIL import Image
for d in sys.argv[1:]:
    F = sorted(glob.glob(d + '/f_*.jpg')); A = [np.asarray(Image.open(f).convert('L').resize((108, 192)), dtype=float) for f in F]; r = []
    for i in range(1, len(A) - 1):
        x = np.minimum(abs(A[i] - A[i - 1]), abs(A[i] - A[i + 1])) - abs(A[i + 1] - A[i - 1]); r.append(((x > 25).mean() * 100, i))
    print(d, 'destellos (% de imagen, fotograma, s):', [(round(p, 1), i, round(i / 30, 2)) for p, i in sorted(r)[::-1][:6]])
