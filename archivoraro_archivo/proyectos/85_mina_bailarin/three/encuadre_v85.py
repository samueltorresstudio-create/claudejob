"""Comprueba en los fotogramas de video85 que ningún personaje quede cortado por los bordes (proyecta pies y cabeza)."""
import json, math, sys
sys.path.insert(0, '.'); import video85 as V
HH = {"sx":1.84,"gd":1.74,"co":1.76,"rd":1.82,"cb":1.78,"cn":1.8,"ce":1.82,"eb":1.78,"bl":1.8,"sk":1.82,"ca":1.8,"ea":1.8}
def proj(fr, P):
    p, l = fr["p"], fr["l"]; f = [a - b for a, b in zip(l, p)]; n = math.sqrt(sum(x*x for x in f)); f = [x/n for x in f]
    r = [-f[2], 0, f[0]]; rn = math.hypot(r[0], r[2]); r = [r[0]/rn, 0, r[2]/rn]
    u = [r[1]*f[2]-r[2]*f[1], r[2]*f[0]-r[0]*f[2], r[0]*f[1]-r[1]*f[0]]
    d = [a - b for a, b in zip(P, p)]; z = sum(a*b for a, b in zip(d, f))
    if z <= .05: return None
    th = math.tan(math.radians(fr["fov"]) / 2); x = sum(a*b for a, b in zip(d, r)) / z / (th * 1080/1920); y = sum(a*b for a, b in zip(d, u)) / z / th
    return (540 + x*540, 960 - y*960)
def hg(x, z): return V.HG(x, z)
def check(fr):
    out = []
    for c in fr["chars"]:
        if c["foot"] == "hatch": continue
        ft = c["foot"]; y0 = (ft[1] if len(ft) == 3 else hg(ft[0], ft[1]) + c.get("dy", 0) + c.get("air", 0)); X, Z = (ft[0], ft[2]) if len(ft) == 3 else (ft[0], ft[1])
        a = proj(fr, [X, y0, Z]); b = proj(fr, [X, y0 + HH.get(c["who"], 1.8) + .45, Z])
        if not a or not b: continue
        w = proj(fr, [X + .5 * (fr["p"][2] - fr["l"][2]) / (math.hypot(fr["p"][0] - fr["l"][0], fr["p"][2] - fr["l"][2]) + 1e-9), y0 + 1, Z - .5 * (fr["p"][0] - fr["l"][0]) / (math.hypot(fr["p"][0] - fr["l"][0], fr["p"][2] - fr["l"][2]) + 1e-9)])
        dx = abs(w[0] - a[0]) if w else 0; xs = [a[0] - dx, a[0] + dx, b[0] - dx, b[0] + dx]; inside = any(-60 < x < 1140 for x in xs) and (b[1] < 1920 and a[1] > 0)
        if not inside: continue
        if min(xs) < 70 or max(xs) > 1010 or b[1] < 10: out.append(f'{c["who"]}({a[0]:.0f},{b[1]:.0f})')
    return out
if __name__ == "__main__":
    fs = json.load(open(sys.argv[1]))
    for k, fr in enumerate(fs):
        bad = check(fr)
        if bad: print(f'{k*.5 if "key" in sys.argv[1] else k:6}', ' '.join(bad))
