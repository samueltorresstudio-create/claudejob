# mejoras83.py — ANTES/DESPUÉS de las mejoras propuestas (09-12-2026). Mismo video83.py con planos cambiados.
#   python3 mejoras83.py > shots/mejoras.json      (cada plano sale dos veces: _antes y _despues)
import json, math, sys, copy
sys.argv = [sys.argv[0], "x"]; import video83 as V
P = {p["n"]: p for p in V.P}
def con(n, **k):
    d = copy.copy(P[n]); d.update(k); d["n"] = n + "_despues"; return d
def crawl2(u, t):   # arrastrándose de verdad: hundidos en la hierba, de frente, avanzando a tirones
    out = []
    for i, (w, x, z) in enumerate((("sg", -12.0, 3.9), ("s1", -14.0, 5.4), ("by", -15.8, 3.0), ("s2", -17.4, 5.0))):
        ph = t * 3.2 + i * 1.3; xx = x + 1.6 * u + .12 * max(0, math.sin(ph))
        out.append({"who": w, "foot": [xx, .3 - .95 + .05 * abs(math.sin(ph)), z], "face": "k_esfuerzo" if w == "sg" else "k_sorpresa", "look": [12, 3],
                    "lean": 14 + 4 * math.sin(ph), "noCast": True,
                    "pose": {"L": {"d": [260, -120 + 90 * math.sin(ph)], "hand": "fist", "front": 1}, "R": {"d": [260, -120 - 90 * math.sin(ph)], "hand": "fist", "front": 1}}})
    return out
M = [
  ("P15_mina", dict(fill=1)),
  ("P19_trinchera", dict(fill=1)),
  ("P07_bombardeo", dict(fill=1)),
  ("P03_campo_delante", dict(fill=1, p0=[-22.0, 4.2, 10.0], p1=[-21.0, 4.4, 9.4], l0=[-6.0, .6, -1.0], l1=[-5.0, .6, -1.0],
        chars=lambda u, t: [{"who": "sg", "foot": [-11.9, 4.9], "face": "k_rabia", "look": [-6, 0], "flip": True,
                              "pose": {"L": {"d": [-10, 470]}, "R": {"d": [420, -260], "hand": "open"}}},
                             {"who": "tq", "foot": [-12.8, 3.4], "face": "k_chulo", "look": [8, 0]}])),
  ("P08_arrastrandose", dict(fill=1, p0=[-15.5, 1.0, 15.5], p1=[-14.3, 1.0, 15.2], l0=[-15.3, .2, 4.2], l1=[-14.1, .2, 4.2], fov=40, chars=crawl2)),
  ("P18_camino", dict(fill=1, p0=[-9.0, 3.4, 6.5], p1=[-8.0, 3.3, 6.3], l0=[11.0, .8, -2.0], l1=[12.0, .8, -2.0])),
  ("P21_nadie", dict(fill=1, p0=[20.0, 3.2, 6.5], p1=[21.0, 3.4, 6.8], l0=[40.0, .9, -.5], l1=[40.5, .9, -.5], chars=lambda u, t: V.peloton(u, t, 36.0))),
  ("P20_manos", dict(fill=1, sc=dict(V.STOPF, spinT=None))),
]
S = []
for n, k in M:
    a = copy.copy(P[n]); a["n"] = n + "_antes"
    S += V.frames(a, V.FPS, True) + V.frames(con(n, **k), V.FPS, True)
print(json.dumps(S))
