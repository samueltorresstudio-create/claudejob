"""83 · CLIP DE PRUEBA (8 s) con las reglas nuevas del usuario (09-12-2026):
gancho visual en el 1.er segundo, cámara que viaja sin cortes, andar con los pies CLAVADOS (walk2),
nadie quieto más de 1 s, cara distinta cada 1–1,5 s, lo que dice la voz se ve.
Uso:  python3 clip83.py [fps] [key]  > frames.json      (key = solo unos fotogramas para revisar)
"""
import json, math, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import video83 as V

FPS = int(sys.argv[1]) if len(sys.argv) > 1 else 30
TOT = 8.0
TH = 2.25          # fin del gancho (transición con polvo que tapa la cámara)

def cr(p0, p1, p2, p3, u):   # Catmull-Rom
    return [.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3) for a, b, c, d in zip(p0, p1, p2, p3)]
def path(keys, T):   # keys: [(t, pos, look, fov)] → cámara suave, sin paradas ni cortes
    if T <= keys[0][0]: return keys[0][1:]
    if T >= keys[-1][0]: return keys[-1][1:]
    i = max(j for j in range(len(keys) - 1) if keys[j][0] <= T)
    k0, k1 = keys[i], keys[i + 1]; u = (T - k0[0]) / (k1[0] - k0[0])
    km, k2 = keys[max(0, i - 1)], keys[min(len(keys) - 1, i + 2)]
    return [cr(km[j], k0[j], k1[j], k2[j], u) for j in (1, 2)] + [k0[3] + (k1[3] - k0[3]) * V.ease(u)]

# ---------- ANDAR con pies clavados ----------
# El pie que apoya se queda FIJO en el mundo mientras el cuerpo avanza; el otro va por el aire al siguiente paso.
# dist = metros recorridos (el paso depende de lo andado, no del tiempo → nunca patina). sgn = +1 si avanza hacia la x+ del dibujo.
STEP = 200                      # largo del paso en unidades del dibujo (cuerpo de 2000)
def walk2(dist, sgn=1, H=1.7, amp=1.0):
    s_m = STEP * H / 2000; p = dist / (2 * s_m)          # ciclos (2 pasos por ciclo)
    out = {}
    for foot, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * (u / .5); y = 0; rot = 0                       # apoyo: retrocede respecto al cuerpo = quieto en el suelo
        else:
            v = (u - .5) / .5; x = -STEP / 2 + STEP * V.ease(v); y = -95 * math.sin(math.pi * v) * amp   # vuelo: adelanta y levanta
            rot = 18 * math.sin(math.pi * v) * sgn
        out[foot] = [sgn * x * amp, y]; out["rot" + foot] = rot
    ph = 2 * math.pi * p * 2
    bob = 18 * (1 - abs(math.cos(ph / 2 * 2))) * amp           # el cuerpo baja en el doble apoyo y sube a mitad del paso
    sway = 10 * math.sin(math.pi * 2 * p) * amp                 # el peso va al pie que apoya
    leg = {"hip": [sway, 26 - bob], "L": out["L"], "R": out["R"], "rotL": out["rotL"], "rotR": out["rotR"], "kneeOut": .35}
    arm = 150 * math.sin(math.pi * 2 * p) * amp                 # brazos al contrario que las piernas
    pose = {"L": {"d": [-20 - arm * sgn * .3, 440 - abs(arm) * .25], "hand": "fist"}, "R": {"d": [-20 + arm * sgn * .3, 440 - abs(arm) * .25], "hand": "fist"}}
    head = [0, 6 * (1 - abs(math.cos(ph))), -4 * math.sin(math.pi * 2 * p)]
    return leg, pose, head

def along(a, b, t0, t1, T):   # posición de a→b entre t0 y t1 con arranque y frenada; devuelve (pos, metros andados)
    u = min(1, max(0, (T - t0) / (t1 - t0))); e = V.ease(u)
    L = math.hypot(b[0] - a[0], b[1] - a[1]); return [a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e], L * e

def faces(T, seq):   # seq: [(t, cara)] → cara vigente (cambios de golpe, como la referencia)
    f = seq[0][1]
    for t, c in seq:
        if T >= t: f = c
    return f

# ---------- CÁMARA (una sola, sin cortes) ----------
# gancho: a ras de suelo, delante del tanque que viene con las cadenas girando y la mina reventando delante;
# la cámara recula y sube mientras el polvo de la explosión la tapa → aparece el sargento junto al tanque (antes del campo).
CAM_HOOK = [(0.0, [-1.6, .95, 2.6], [-8.2, 1.9, -.2], 48), (1.2, [-1.0, 1.15, 3.2], [-7.2, 1.7, -.1], 46), (2.6, [.2, 2.2, 5.2], [-5.0, 1.0, .4], 50)]
# P02: cámara que GIRA alrededor de la pareja y siempre la encuadra (mira al centro de los dos).
# claves: (t, azimut° [0 = desde +z, negativo = hacia -x], distancia m, altura m, fov)
ORB_P02 = [(2.0, -14, 6.8, 1.4, 42), (3.8, 4, 5.0, 1.45, 40), (5.0, 8, 4.6, 1.55, 40), (6.3, -38, 5.4, 1.8, 42), (8.0, -6, 5.2, 1.6, 40)]
def cam_p02(T, chars):
    cx = sum(c["foot"][0] for c in chars) / len(chars); cz = sum(c["foot"][1] for c in chars) / len(chars)
    ks = [(k[0], [k[1], k[2], k[3]], [0, 0, 0], k[4]) for k in ORB_P02]
    (a, d, h), _, fov = path(ks, T); a = math.radians(a)
    p = [cx + math.sin(a) * d, V_HG(cx, cz) + h, cz + math.cos(a) * d]; l = [cx, V_HG(cx, cz) + 1.0, cz]
    return p, l, fov
def V_HG(x, z):   # altura del suelo (misma fórmula que hgt() de scene83.js, sin el ruido)
    ss = lambda a, b, x: 0 if (x - a) / (b - a) <= 0 else 1 if (x - a) / (b - a) >= 1 else ((x - a) / (b - a)) ** 2 * (3 - 2 * (x - a) / (b - a))
    return 2.6 * ss(-14, -36, x) + 1.5 * ss(42, 62, x)

def chars_p02(T, t):
    # sargento entra andando (pies clavados), agarra al del tanque del cuello y lo zarandea, señala el campo,
    # el del tanque ni le mira y vuelve a apretar el tornillo. Caras distintas cada ~1 s.
    out = []
    sg_pos, d = along([-13.2, 3.1], [-11.82, 2.75], TH, 3.55, T)
    walking = TH <= T < 3.55
    sg = {"who": "sg", "foot": sg_pos, "look": [14, 0], "armW": 40,
          "face": faces(T, [(0, "k_rabia"), (4.9, "k_sorpresa"), (5.4, "k_rabia"), (6.9, "k_sorpresa"), (7.4, "k_rabia")])}
    if walking:
        leg, pose, head = walk2(d, sgn=1); sg.update({"legIK": leg, "pose": pose, "head": head, "lean": -5})
    elif T < 4.9:   # lo agarra del cuello y lo zarandea
        k = V.spring((T - 3.55) / .3); sh = math.sin(T * 17) * min(1, (T - 3.55) * 3)
        sg.update({"lean": -8 + 12 * sh, "talk": .6 + .4 * abs(math.sin(T * 9)), "head": [14 * sh, 0, 10 * sh],
                   "pose": {"R": {"d": V.mix([-20, 440], [430 + 60 * sh, -60 + 70 * sh], k), "hand": "fist", "front": 1, "hs": 1.7}, "L": {"d": V.mix([-20, 440], [230, -260 + 40 * sh], k), "hand": "fist", "front": 1, "hs": 1.7}}})
    elif T < 6.9:   # señala el campo de minas con el brazo estirado, gritando
        k = V.spring((T - 4.9) / .3); sh = math.sin(T * 11); jab = max(0, math.sin((T - 4.9) * 9.5)) ** 2
        sg.update({"lean": 4 + 8 * jab, "talk": .5 + .5 * abs(math.sin(T * 10)), "look": V.mix([-14, 0], [-20, -2], k), "head": [3 * sh, 0, -6],
                   "pose": {"L": {"d": [-60, 380 + 20 * sh], "hand": "fist"}, "R": {"d": V.mix([430, -60], [560 + 110 * jab, -380 - 60 * jab], k), "hand": "open", "front": 1, "hs": 1.7}}})
    else:           # se lleva las manos a la cabeza: no le hace ni caso
        k = V.spring((T - 6.9) / .35); sh = math.sin(T * 7)
        sg.update({"lean": -3, "talk": .3, "head": [0, -6 * k, 8 * sh],
                   "pose": {"L": {"d": V.mix([-60, 380], [180, -560], k), "hand": "open", "front": 1, "hs": 1.7}, "R": {"d": V.mix([640, -420], [180, -560], k), "hand": "open", "front": 1, "hs": 1.7}}})
    # el del tanque: apretando el tornillo (esfuerzo) → le agarran (sorpresa) → chulo, ni le mira → vuelve al tornillo
    tq = {"who": "tq", "foot": [-11.0, 2.25], "look": [-16, 6], "armW": 40}
    if T < 3.55:
        w = math.sin(T * 9); tq.update({"face": "k_esfuerzo", "lean": 6 + 9 * w, "head": [6 * w, 0, 8 * w],
                                         "pose": {"L": {"d": [-260, 60], "hand": "fist"}, "R": {"d": [-300 + 90 * w, -40 + 110 * w], "hand": "fist", "prop": "llave", "front": 1}}})
    elif T < 4.9:
        sh = math.sin(T * 17) * min(1, (T - 3.55) * 3)
        tq.update({"face": faces(T, [(0, "k_sorpresa"), (4.3, "k_chulo")]), "foot": [-11.0 + .05 * sh, 2.25], "head": [8 * sh, -6, 6 * sh], "lean": 6 * sh,
                   "pose": {"L": {"d": [-40, 420 + 20 * sh], "hand": "open"}, "R": {"d": [-40, 420], "hand": "open"}}})
    elif T < 6.4:   # ni levanta la vista
        tq.update({"face": faces(T, [(0, "k_chulo"), (5.7, "k_contento")]), "look": [-18, 10], "head": [0, 4, -4 + 3 * math.sin(T * 3)],
                   "pose": {"L": {"d": [-260, 60], "hand": "fist"}, "R": {"d": [-120, 160], "hand": "fist", "prop": "llave"}}})
    else:           # vuelve a apretar el tornillo
        w = math.sin(T * 9); tq.update({"face": faces(T, [(0, "k_esfuerzo"), (7.3, "k_chulo")]), "lean": 6 + 9 * w, "head": [6 * w, 0, 8 * w],
                                         "pose": {"L": {"d": [-260, 60], "hand": "fist"}, "R": {"d": [-300 + 90 * w, -40 + 110 * w], "hand": "fist", "prop": "llave", "front": 1}}})
    return [tq, sg]

def frame(T):
    if T < TH:   # GANCHO: el tanque avanza por el campo con las cadenas girando y revientan minas delante
        t = 6.0 + T; sc = V.DRIVE; p, l, fov = path(CAM_HOOK, T); chars = []
        dust = max(0, (T - (TH - .45)) / .45)
    else:
        t = 1.0 + (T - TH); sc = V.STILL; chars = chars_p02(T, t); p, l, fov = cam_p02(T, chars)
        dust = max(0, 1 - (T - TH) / .5)
    sh = .06 * math.exp(-max(0, T - .35) * 3) * math.sin(T * 60) if T < TH else 0   # temblor de la explosión
    p = [p[0], p[1] + sh, p[2] + sh * .7]
    s = {"name": f"C_{round(T * FPS):05d}", "t": t, "sc": sc, "sun": [.55, .42, .72], "fov": fov, "p": p, "l": l, "hand": .02, "fill": .6,
         "chars": [V.life(c, t, i) for i, c in enumerate(chars)], "dust": round(dust, 3)}
    return s

if __name__ == "__main__":
    n = int(TOT * FPS)
    ks = range(n) if not (len(sys.argv) > 2 and sys.argv[2] == "key") else [int(x * FPS) for x in (0, .5, 1, 1.5, 2.0, 2.4, 3.0, 3.8, 4.4, 5.3, 6.2, 7.0, 7.7)]
    print(json.dumps([frame(k / FPS) for k in ks]))
