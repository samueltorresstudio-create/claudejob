# Hoja: referencia (arriba) vs calco (abajo) para caras_ref9.json
import sys, json, re, cv2, numpy as np
sys.path.insert(0, '.'); D = sys.argv[1]
src = open('trace_ref9.py').read(); F = eval(re.search(r'F = (\{.*?\n\})', src, re.S).group(1))
C = json.load(open('caras_ref9.json')); tiles = []; N = 320
for n, (t, cx, cy, r, lo, hi) in F.items():
    im = cv2.imread(f'{D}/f_{t}.png'); pad = cv2.copyMakeBorder(im, 400, 400, 400, 400, cv2.BORDER_REPLICATE)
    s = int(1.15 * r); ref = cv2.resize(pad[int(cy) - s + 400:int(cy) + s + 400, int(cx) - s + 400:int(cx) + s + 400], (N, N))
    Z = N / (2 * 1.15 * 375); m = np.zeros((N, N), np.uint8)
    for sp in re.findall(r'M[^Z]*Z', C[n]):
        pts = np.array([[float(a), float(b)] for a, b in re.findall(r'([\d.]+),([\d.]+)', sp)])
        pts = ((pts - [590 - 1.15 * 375, 775 - 1.15 * 375]) * Z).astype(np.int32)
        k = np.zeros_like(m); cv2.fillPoly(k, [pts], 255); m ^= k
    our = np.full((N, N, 3), 255, np.uint8); cv2.circle(our, (N // 2, N // 2), int(375 * Z), (210, 235, 245), -1); cv2.circle(our, (N // 2, N // 2), int(375 * Z), (0, 0, 0), 3)
    our[m > 0] = (20, 20, 26); cv2.putText(ref, n, (3, 18), 0, .6, (0, 0, 255), 1)
    tiles.append(np.vstack([ref, our]))
tiles += [np.full_like(tiles[0], 255)] * (14 - len(tiles))
cv2.imwrite(f'{D}/cmp9.jpg', np.vstack([np.hstack(tiles[:7]), np.hstack(tiles[7:14])]))
