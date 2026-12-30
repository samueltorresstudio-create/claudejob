# python3 recorta_caras.py stv.json sv/ salida.jpg → recortes ampliados de todas las caras de los fotogramas pintados
import json, sys, os, glob
from PIL import Image, ImageDraw
exec(open(__file__.replace("recorta_caras.py", "caras100.py")).read().replace("__file__", '__file__.replace("recorta_caras.py","caras100.py")').split("if __name__")[0])
F = json.load(open(sys.argv[1])); O = {}
for f in F:
    im = Image.open(glob.glob(f'{sys.argv[2]}/*{f["name"]}*')[0])
    for c in f["chars"]:
        if c.get("svgx") or c.get("nuca") or "pose" not in c: continue
        x, y, w = cara(c, f["p"] + f["l"] + [f["fov"]]); r = w * .62
        if x < 0 or x > 1080 or y < 0 or y > 1920 or w < 60: continue
        q = im.crop([int(x - r), int(y - r * 1.05), int(x + r), int(y + r * .95)]).resize((190, 190)); ImageDraw.Draw(q).text((4, 2), f'{f["name"][1:]} {round(w)}px', fill="red"); O.setdefault(c["who"], []).append(q)
n = max(map(len, O.values())); n = min(n, 22); S = Image.new("RGB", (190 * n, 190 * sum(-(-len(v) // n) for v in O.values()))); r = 0
for w in O:
    for i, q in enumerate(O[w]): S.paste(q, (190 * (i % n), 190 * (r + i // n)))
    r += -(-len(O[w]) // n)
S.save(sys.argv[3], quality=90); print({k: len(v) for k, v in O.items()})
