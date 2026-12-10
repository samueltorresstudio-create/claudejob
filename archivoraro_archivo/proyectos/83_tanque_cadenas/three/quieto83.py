"""Nadie quieto más de 1 s (regla del usuario). Lee un frames.json y mide, por personaje, cuánto cambia su pose
(pies, inclinación, cabeza, manos, cara) en cada ventana de 1 s. Si en 1 s no hay un cambio claro → QUIETO.
Uso: python3 quieto83.py frames.json [fps]"""
import json, sys, math
S = json.load(open(sys.argv[1])); fps = float(sys.argv[2]) if len(sys.argv) > 2 else 30
def vec(c):
    v = [c["foot"][0] * 400, c["foot"][1] * 400, c.get("lean", 0) * 3]
    v += [x * 2 for x in (c.get("head") or [0, 0, 0])]
    for s in ("L", "R"):
        d = ((c.get("pose") or {}).get(s) or {}).get("d", [0, 0]); v += [d[0] * .3, d[1] * .3]
    lg = c.get("legIK") or {}; v += [x * .5 for x in (lg.get("L") or [0, 0])] + [x * .5 for x in (lg.get("R") or [0, 0])]
    return v
tr = {}
for i, s in enumerate(S):
    for c in s["chars"]: tr.setdefault(c["who"], []).append((i, vec(c), c.get("face")))
W = int(fps); bad = 0
for who, L in tr.items():
    for a in range(0, len(L) - W, max(1, W // 4)):
        seg = L[a:a + W]
        if seg[-1][0] - seg[0][0] != W - 1: continue
        span = max(max(abs(p[1][k] - seg[0][1][k]) for p in seg) for k in range(len(seg[0][1])))
        faces = len(set(p[2] for p in seg))
        if span < 25 and faces == 1:
            bad += 1; print(f"QUIETO  {who:3s}  {seg[0][0]/fps:6.2f}–{seg[-1][0]/fps:6.2f} s  (cambio máx {span:.0f})")
print("tramos quietos:", bad)
