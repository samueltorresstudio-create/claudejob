# python3 caras100.py fV.json → caras pequeñas (< 190 px de ancho), cortadas por el borde o tapadas por otra cara, por tramos de tiempo (regla del 26-12)
import json, sys, math
exec(open(__file__.replace("caras100.py", "video100.py")).read().split("# ================= ningún")[0])
def cara(c, cam):   # centro (px) y ancho de la cabeza en pantalla
    q = pyr(cam, c["foot"]); S = q[2] * HH[c["who"]] / 1700; a = math.radians((c.get("rot") or 0) + (c.get("lean") or 0)); h = c.get("head") or [0, 0, 0]; cad = c.get("legIK") or {}; hp = cad.get("hip") or [0, 0]
    X = h[0] + hp[0]; Y = 1300 + LEGS[c["who"]] - h[1] - hp[1]; return q[0] + (X * math.cos(a) + Y * math.sin(a)) * S, q[1] - (Y * math.cos(a) - X * math.sin(a)) * S, 785 * S
if __name__ == "__main__":
    F = json.load(open(sys.argv[1])); ev = {}
    for i, f in enumerate(F):
        t = i / FPS; cam = f["p"] + f["l"] + [f["fov"]]; L = []
        for c in f["chars"]:
            if c.get("svgx") or c.get("nuca") or "pose" not in c: continue
            x, y, w = cara(c, cam)
            if x < -w or x > 1080 + w or y < -w or y > 1920 + w: continue
            L.append((c, x, y, w)); z = f'{c["who"]}_{c["id"][-1]}'
            if w < 190: ev.setdefault(("peque", z), []).append((t, w))
            if x - w * .42 < 0 or x + w * .42 > 1080 or y - w * .4 < 0: ev.setdefault(("corta", z), []).append((t, x))
        for c, x, y, w in L:
            for d, X, Y, W in L:
                if d is not c and W >= w and math.hypot(x - X, y - Y) < (W * .5 + w * .22): ev.setdefault(("tapa " + d["id"], c["id"]), []).append((t, w))
    for k, v in sorted(ev.items(), key=lambda q: q[1][0][0]):
        run = [[v[0][0], v[0][0], v[0][1]]]
        for t, w in v[1:]:
            if t - run[-1][1] < .12: run[-1][1] = t; run[-1][2] = min(run[-1][2], w)
            else: run.append([t, t, w])
        print(k, [(round(a, 1), round(b, 1), round(w)) for a, b, w in run if b - a > .25])
