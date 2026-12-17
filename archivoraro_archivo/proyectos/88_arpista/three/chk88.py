# Comprueba en planos88.json que las cabezas no se solapen y que nadie quede cortado (estimación con la cámara de three.js)
import json, math
from encuadre88 import proyecta
H = {'dm': 1.92, 'dmT': 1.92, 'dmP': 1.92, 'sg': 1.88, 'pc': 1.80, 'fg': 1.86, 'gr': 1.86, 'tl': 1.80, 'vd': 1.82, 'ps': 1.84, 'en': 1.84}
for s in json.load(open('planos88.json')):
    cs = [c for c in s.get('chars', []) if 'who' in c]; out = []
    for c in cs:
        x, z = c['foot']; y = .15; h = H[c['who']]
        if c.get('legIK', {}).get('hip', [0, 0])[1] > 400: h *= .78
        top = proyecta(s['p'], s['l'], s['fov'], (x, y + h * 1.08, z)); bot = proyecta(s['p'], s['l'], s['fov'], (x, y, z))
        if not top or not bot: out.append((c['who'], None)); continue
        r = (bot[1] - top[1]) * .26          # radio aprox. de la cabeza en px
        out.append((c['who'], (top[0], top[1] + r, r, bot[1])))
    msg = []
    for w, v in out:
        if v is None: msg.append(f'{w}: detrás de cámara'); continue
        cx, cy, r, fy = v
        if cx - r < 0 or cx + r > 1080 or cy - r < 0: msg.append(f'{w} CORTADO ({cx:.0f},{cy:.0f})')
        if r > (200 if len(cs) > 1 else 300): msg.append(f'{w} MUY CERCA (r={r:.0f})')
    for i in range(len(out)):
        for j in range(i + 1, len(out)):
            a, b = out[i][1], out[j][1]
            if a and b and math.hypot(a[0] - b[0], a[1] - b[1]) < (a[2] + b[2]) * 1.15: msg.append(f'{out[i][0]}/{out[j][0]} SE TAPAN')
    if cs: print(s['name'], '·', ', '.join(f"{w}:{v[0]:.0f},{v[1]:.0f} r{v[2]:.0f}" for w, v in out if v), '·', '; '.join(msg) or 'ok')
