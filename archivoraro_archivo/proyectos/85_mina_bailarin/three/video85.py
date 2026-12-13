"""85 · «El bailarín» — VÍDEO COMPLETO SIN VOZ NI SUBTÍTULOS (13-12-2026).
Reglas del usuario: una cámara que viaja (vuelos con barrido, sin cortes) salvo 2 cortes (entrar y salir de la báscula del baño),
61–70 s, nadie quieto (capa «vivo»), movimiento copiado del vídeo del pincho (cuerpos inclinados, cabezas ladeadas, todos miran
a lo que pasa, el oficial casi se cae de la escotilla de la risa), manos = bolas de tinta, solo caras aprobadas.
Tiempos PROVISIONALES (3,3 palabras/s) hasta el MP3: con DURS="d1,…,d16" se resincroniza todo.
  python3 video85.py plan              → tiempos
  python3 video85.py full 30 > f.json  → todos los fotogramas      python3 video85.py key > k.json → 1 cada 0,5 s (revisión)"""
import json, math, sys, os

# ---------------- utilidades ----------------
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def spring(x):
    if x <= 0: return 0.0
    if x >= 1.4: return 1.0
    return 1 - math.exp(-5.5 * x) * math.cos(7.5 * x)
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)] if isinstance(a, list) else a + (b - a) * k
def N(x, sd): return (math.sin(x + sd * 1.7) + .6 * math.sin(x * 2.3 + sd * 3.1) + .3 * math.sin(x * 4.1 + sd * .7)) / 1.9
def cr(p0, p1, p2, p3, u): return [.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3) for a, b, c, d in zip(p0, p1, p2, p3)]
def path(keys, T):   # keys [(t, p, l, fov)] → cámara suave (Catmull-Rom), sin paradas
    if T <= keys[0][0]: return keys[0][1], keys[0][2], keys[0][3]
    if T >= keys[-1][0]: return keys[-1][1], keys[-1][2], keys[-1][3]
    i = max(j for j in range(len(keys) - 1) if keys[j][0] <= T)
    k0, k1 = keys[i], keys[i + 1]; u = ease((T - k0[0]) / (k1[0] - k0[0])) * .35 + (T - k0[0]) / (k1[0] - k0[0]) * .65
    km, k2 = keys[max(0, i - 1)], keys[min(len(keys) - 1, i + 2)]
    return cr(km[1], k0[1], k1[1], k2[1], u), cr(km[2], k0[2], k1[2], k2[2], u), k0[3] + (k1[3] - k0[3]) * ease(u)
def faces(T, seq):
    f = seq[0][1]
    for t, c in seq:
        if T >= t: f = c
    return f
HG = lambda x, z: (1.3 * ss(-12, -34, x) + 2.6 * ss(41, 52, x) * (1 - .5 * ss(64, 80, x)))   # altura aproximada del suelo (para la cámara)

# ---------------- andar con pies clavados (del 83) ----------------
STEP = 200
def walk2(dist, sgn=1, H=1.7, amp=1.0):
    s_m = STEP * H / 2000; p = dist / (2 * s_m); out = {}
    for foot, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * (u / .5); y = 0; rot = 0
        else: v = (u - .5) / .5; x = -STEP / 2 + STEP * ease(v); y = -95 * math.sin(math.pi * v) * amp; rot = 18 * math.sin(math.pi * v) * sgn
        out[foot] = [sgn * x * amp, y]; out["rot" + foot] = rot
    ph = 2 * math.pi * p * 2; bob = 18 * (1 - abs(math.cos(ph))) * amp; sway = 10 * math.sin(math.pi * 2 * p) * amp
    leg = {"hip": [sway, 26 - bob], "L": out["L"], "R": out["R"], "rotL": out["rotL"], "rotR": out["rotR"], "kneeOut": .35}
    arm = 150 * math.sin(math.pi * 2 * p) * amp
    pose = {"L": {"d": [-20 - arm * sgn * .3, 440 - abs(arm) * .25], "hand": "fist"}, "R": {"d": [-20 + arm * sgn * .3, 440 - abs(arm) * .25], "hand": "fist"}}
    return leg, pose, [0, 6 * (1 - abs(math.cos(ph))), -4 * math.sin(math.pi * 2 * p)]
def along(a, b, t0, t1, T):
    u = min(1, max(0, (T - t0) / (t1 - t0))); e = ease(u); L = math.hypot(b[0] - a[0], b[1] - a[1])
    return [a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e], L * e, 0 < u < 1
def walker(c, a, b, t0, t1, T, H=1.75):   # anda de a a b (pies clavados) entre t0 y t1
    pos, d, mov = along(a, b, t0, t1, T); c = dict(c, foot=pos, wdir=[b[0] - a[0], b[1] - a[1]])
    if mov:
        leg, pose, head = walk2(d, 1, H); c["legIK"] = leg; c.setdefault("pose", pose); c["head"] = head
    return c

# ---------------- poses (dx > 0 = hacia FUERA en los dos brazos; nada cruza la cara) ----------------
def P2(L, R, **k): return {"L": dict({"d": L, "hand": "fist"}, **k.get("l", {})), "R": dict({"d": R, "hand": "fist"}, **k.get("r", {}))}
UP = P2([300, -470], [300, -470])
REPOSO = P2([-10, 470], [-10, 470])
SENALA = P2([-10, 470], [470, -180])
RISA = {"L": {"d": [-200, 290], "hand": "fist", "front": 1, "out": "down"}, "R": {"d": [470, -160], "hand": "fist"}}
JARRAS = {"L": {"d": [-40, 280], "hand": "fist", "out": "out"}, "R": {"d": [-40, 280], "hand": "fist", "out": "out"}}
PRISB = {"L": {"d": [-10, 470], "hand": "fist"}, "R": {"d": [260, -120], "hand": "fist", "prop": "prismaticos", "ps": .9}}
MINA = .12
JUMP_LAND = {"hip": [0, 60], "L": [-22, 0], "R": [22, 0], "kneeOut": .5}
JUMP_AIR = {"hip": [0, -10], "L": [-40, -70], "R": [40, -70], "kneeOut": .7}
MINES = [(-7.4, 3.4), (-5.9, 2.7), (-4.6, 3.8), (-3.0, 2.8), (1.5, 1.25), (4.0, -1.25), (6.5, 1.25), (9.0, -1.25), (11.5, 1.25), (14.0, -.2)]

def salto(c, T, ph0=0, per=.72, amp=.42, arms=True):   # salta en el sitio con los dos pies (sobre la mina): anticipación, vuelo, caída con aplastamiento
    ph = ((T + ph0) % per) / per; c = dict(c)
    if ph < .62:
        u = ph / .62; c["air"] = amp * math.sin(math.pi * u); c["legIK"] = mix_leg(JUMP_LAND, JUMP_AIR, math.sin(math.pi * u))
        c["squash"] = -.04 * math.sin(math.pi * u)
    else:
        u = (ph - .62) / .38; c["legIK"] = JUMP_LAND; c["squash"] = .08 * math.exp(-u * 5) * math.cos(u * 9)
    if arms:
        w = math.sin((T + ph0) * 2 * math.pi / per); c["pose"] = P2([300 + 60 * w, -470 + 50 * w], [300 - 60 * w, -470 - 50 * w])
    return c
def mix_leg(a, b, k):
    return {kk: (mix(a[kk], b[kk], k) if isinstance(a[kk], list) else a[kk] + (b[kk] - a[kk]) * k) for kk in a}
def baile(c, T, sd=0):   # baile sobre la mina: alterna piernas, cadera que se mueve, brazos arriba ondeando
    c = dict(c); w = math.sin(T * 7 + sd); w2 = math.sin(T * 3.5 + sd)
    c["legIK"] = {"hip": [30 * w2, 30 + 20 * abs(w)], "L": [-30, -70 * max(0, w)], "R": [30, -70 * max(0, -w)], "kneeOut": .55}
    c["pose"] = P2([280 + 80 * w2, -460 + 60 * w], [280 - 80 * w2, -460 - 60 * w]); c["lean"] = 7 * w2; c["head"] = [10 * w2, 0, 8 * w2]
    return c
def salto_a(c, a, b, t0, dur, T, amp=.55):   # brinco de una mina a otra
    u = (T - t0) / dur
    if u <= 0: return dict(c, foot=list(a))
    if u >= 1: return dict(c, foot=list(b))
    e = ease(u); c = dict(c, foot=[a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e], air=amp * math.sin(math.pi * u),
                          legIK=mix_leg(JUMP_LAND, JUMP_AIR, math.sin(math.pi * u)), pose=UP)
    return c

# ---------------- capa «vivo» (del 83): respiración, miradas, reacciones, risa, temblor ----------------
def life(c, t, i):
    c = dict(c); sd = i * 2.3 + len(c.get("who", "")) * 1.1
    hd = list(c.get("head", [0, 0, 0])); lean = c.get("lean", 0)
    hd[0] += N(t * .9, sd) * 4; hd[1] += 3 * math.sin(t * 1.9 + sd) + N(t * .7, sd + 2) * 2; hd[2] += N(t * .8, sd + 4) * 4
    lean += N(t * .5, sd + 6) * 2.5
    lk = list(c.get("look", [0, 0])); sac = math.floor((t + sd) / 1.3); lk = [lk[0] + 3 * math.sin(sac * 12.9898 + sd), lk[1] + 2 * math.sin(sac * 78.233 + sd)]
    if c.get("sacude"):
        t0, f = c.pop("sacude"); x = t - t0 - i * .05
        if 0 <= x < 1.2: e = math.exp(-4 * x) * f; hd[0] += 9 * e * math.sin(x * 47); hd[1] += 16 * e; lean += 7 * e * math.sin(x * 31); hd[2] += 7 * e * math.sin(x * 39)
    if c.pop("risa", 0):
        b = abs(math.sin(t * 9)); hd[1] -= 10 + 8 * b; hd[2] -= 6; lean -= 3 + 2 * b
    if c.pop("habla", 0): c["talk"] = .3 + .55 * abs(math.sin(t * 11 + i))
    if "pose" in c and not c.pop("fija", 0):   # la pose del plano nunca es una pegatina: vaivén suave
        pz = {s: dict(v) for s, v in c["pose"].items()}
        for s, v in pz.items():
            if "d" in v: v["d"] = [v["d"][0] + 28 * math.sin(t * 3.1 + i + (s == "R")), v["d"][1] + 32 * math.sin(t * 2.3 + i * 2 + (s == "R"))]
        c["pose"] = pz
    c["head"] = hd; c["lean"] = lean; c["look"] = lk
    if "blink" not in c: c["blink"] = 1 if ((t + sd * 1.37) % (2.6 + (i % 3) * .7)) < .11 else 0
    return c

# ---------------- extras de fondo del campamento (trabajan en bucle) ----------------
def fondo(T):
    k = math.sin(T * 3.2); dig = (T * .9) % 1
    pala = {"L": {"d": [120, 330 - 120 * k], "hand": "fist", "front": 1}, "R": {"d": [260, 260 - 160 * k], "hand": "fist", "prop": "pala", "ps": .75, "front": 1}}
    out = [dict(who="ca", id="ca", foot=[-13.0, -10.2], face="k_esfuerzo", pose=pala, lean=10 + 8 * k, fija=1),
           dict(who="cn", id="cn", foot=[-14.6, -6.2], face=faces(T % 6, [(0, "k_chulo"), (3, "k_contento")]), pose=PRISB, look=[14, -4]),
           dict(who="co", id="co", foot=[-18.6, -1.6], face="k_contento", pose={"L": {"d": [-10, 470], "hand": "fist"}, "R": {"d": [380 + 60 * math.sin(T * 4), 80 + 40 * math.cos(T * 4)], "hand": "fist", "prop": "cucharon", "ps": .8, "front": 1}}, fija=1),
           dict(who="rd", id="rd", foot=[-22.4, -6.0], face="k_chulo", pose={"L": {"d": [-10, 470], "hand": "fist"}, "R": {"d": [40, -440], "hand": "fist", "out": "out"}}, head=[0, 0, 8])]
    # el del saco va y viene entre el camión y el pozo
    u = (T % 9) / 9; a, b = [-21.0, -11.6], [-14.6, -10.9]
    if u < .45: c = walker(dict(who="cb", id="cb", face="k_contento", pose={"L": {"d": [-10, 470], "hand": "fist"}, "R": {"d": [60, -200], "out": "down", "prop": "saco", "ps": 1.0, "front": 1}}), a, b, 0, .45, u, 1.78)
    elif u < .55: c = dict(who="cb", id="cb", foot=b, face="k_contento", pose=REPOSO)
    else: c = walker(dict(who="cb", id="cb", face="k_chulo"), b, a, .55, 1.0, u, 1.78)
    if "legIK" in c:   # walker usa el tiempo normalizado: el paso se recalcula con la distancia real
        pass
    out.append(c)
    return out

# ---------------- GUION v2 (16 frases) ----------------
TXT = [
 "Este soldado se pone a saltar encima de una mina… con los dos pies.",
 "Su sargento le grita desde la alambrada: «¡Bájate de ahí, que nos vas a volar a todos!»",
 "Pero él ni le mira. Salta en otra. Y en otra.",
 "Desde ese día, toda la compañía le llama «el bailarín».",
 "«Oye, bailarín, ¿me concedes este baile?»",
 "Y se pone más raro: cada mañana sale a bailar sobre las minas… delante del enemigo.",
 "Al otro lado, el comandante de los tanques le ve por los prismáticos… y casi se cae de la escotilla de la risa.",
 "«¿Esas son sus minas? ¡Si salta encima y no le pasa nada!»",
 "Así que manda a sus soldados por delante. Pisan una. Nada. Pisan otra. Nada.",
 "Y el comandante avanza con su tanque por el mismo camino.",
 "Verás: esa mina no está rota.",
 "Es como la báscula del baño: si le pones una pluma, ni se mueve.",
 "Necesita el peso de un coche… o el de un tanque.",
 "La cadena pisa la primera mina… y ¡BUM!",
 "El comandante sale por la escotilla, con la gorra humeando.",
 "Y el sargento, el que le gritaba, se sube a la mina de al lado… y se pone a bailar."]
WPS = 3.3
D = [max(2.0, round(len(x.split()) / WPS + .35, 2)) for x in TXT]
D[0] += .3; D[13] += .5; D[15] += 1.2      # gancho, BUM y remate respiran un poco más
if os.environ.get("DURS"):
    D = [float(x) for x in os.environ["DURS"].split(",")]; assert len(D) == 16
T0 = [sum(D[:i]) for i in range(16)]; TOT = sum(D)
CUTS = {11, 13}                              # empieza con corte: la báscula (11) y la vuelta al campo (13)

# ---------------- el tanque ----------------
X_MINE = MINES[8][0]                         # la mina que revienta (11,5 ; 1,25): la primera que pisa la oruga
CONTACT = 1.75                               # de la torreta a la parte delantera de la oruga que apoya
T_BOOM = T0[13] + 1.75                       # «…y ¡BUM!»
V, ACC = 1.25, 1.5
def dist_at(u): return 0 if u <= 0 else V * (u * u / (2 * ACC) if u < ACC else u - ACC / 2)
T_GO = T0[9] + .4                            # «Y el comandante avanza…»
X0_GO = X_MINE + CONTACT + dist_at(T_BOOM - T_GO)
def tank_sc(T):
    if T < T0[6] - 1: return {"x0": 70, "v": 0, "dir": -1}
    if T < T0[8]: return {"x0": 56, "v": 0, "dir": -1}
    if T < T_GO: return {"x0": X0_GO, "v": 0, "dir": -1}
    if T < T_BOOM: return {"x0": X0_GO, "v": V, "t0": T_GO, "acc": ACC, "dir": -1}
    a = T - T_BOOM; xb = X_MINE + CONTACT
    return {"x0": xb, "v": 0, "dir": -1, "dy": .45 * math.exp(-3.5 * a) * abs(math.sin(min(a, .9) * 3.5)), "tilt": -.09 * math.exp(-2 * a) * math.sin(min(a, 1.2) * 4) - .03}
def tank_x(T):
    s = tank_sc(T)
    return s["x0"] - (dist_at(T - s.get("t0", 0)) if s["v"] else 0)

# ---------------- personajes por frase ----------------
BL0, BL1, BL2, BL3 = MINES[0], MINES[1], MINES[2], MINES[3]
SX = [-10.8, 4.8]; SK = [-10.6, 3.6]; GD = [-11.1, 2.4]
def ours(T):   # el bailarín, el sargento, el sij y el gordito (frases 1–6)
    out = []
    # --- el bailarín
    bl = dict(who="bl", id="bl", dy=MINA, look=[-6, -4])
    if T < T0[2] + 1.0:
        bl = salto(dict(bl, foot=list(BL0)), T); bl["face"] = faces(T, [(0, "k_contento"), (1.6, "k_chulo"), (2.6, "k_contento"), (T0[1] + 1.5, "k_chulo"), (T0[1] + 3.2, "k_contento")])
    elif T < T0[2] + 1.6: bl = salto_a(dict(bl, face="k_chulo"), BL0, BL1, T0[2] + 1.0, .6, T)
    elif T < T0[2] + 2.3: bl = salto(dict(bl, foot=list(BL1), face="k_contento"), T, .3)
    elif T < T0[2] + 2.9: bl = salto_a(dict(bl, face="k_chulo"), BL1, BL2, T0[2] + 2.3, .6, T)
    elif T < T0[5] + 1.0: bl = baile(dict(bl, foot=list(BL2), face=faces(T, [(0, "k_contento"), (T0[3] + 1.2, "k_chulo"), (T0[4], "k_contento")])), T)
    elif T < T0[5] + 1.7: bl = salto_a(dict(bl, face="k_contento"), BL2, BL3, T0[5] + 1.0, .7, T)
    else: bl = baile(dict(bl, foot=list(BL3), face=faces(T, [(0, "k_chulo"), (T0[5] + 3.0, "k_contento")]), look=[12, -2]), T, 1)
    out.append(bl)
    # --- el sargento: grita desde la alambrada, se agacha, se lleva las manos arriba
    sx = dict(who="sx", id="sx", foot=list(SX), look=[14, 0])
    if T < T0[1]: sx.update(face=faces(T, [(0, "k_sorpresa"), (1.4, "k_rabia")]), pose=P2([260, -380], [260, -380]), lean=-6 + 4 * math.sin(T * 5))
    elif T < T0[2]:
        tau = T - T0[1]; jab = max(0, math.sin(tau * 8)) ** 2
        sx.update(face=faces(tau, [(0, "k_rabia"), (2.4, "k_sorpresa"), (3.0, "k_rabia")]), habla=1, lean=8 + 6 * jab, head=[0, 10, 6],
                  pose=P2([-40, 380], [470 + 80 * jab, -200 - 80 * jab]))
    elif T < T0[3]:
        tau = T - T0[2]; k = spring(tau / .4)   # se agacha y levanta los brazos cada vez que salta en otra
        sx.update(face="k_sorpresa", lean=-10 * k, legIK={"hip": [0, 90 * k], "L": [-40, 0], "R": [40, 0], "kneeOut": .7}, pose=P2([300, -440], [300, -440]), head=[0, -16 * k, -8])
    else:
        sx.update(face=faces(T, [(0, "k_rabia"), (T0[4] + .8, "k_sorpresa"), (T0[5], "k_rabia")]), pose=JARRAS, lean=-3, look=[16, 2])
    out.append(sx)
    # --- el sij y el gordito llegan andando del campamento (frase 4) y se burlan
    if T >= T0[3] - .2:
        tau = T - T0[3]
        sk = walker(dict(who="sk", id="sk", face="k_contento", look=[14, 0]), [-13.4, 0.6], SK, 0, 1.8, tau, 1.82)
        gd = walker(dict(who="gd", id="gd", face="k_contento", look=[14, 0]), [-14.2, -.2], GD, .2, 2.1, tau, 1.74)
        if tau >= 1.8:
            if T < T0[4]: sk.update(pose=SENALA, risa=1, lean=-5, habla=1)
            elif T < T0[5]:   # «¿me concedes este baile?»: reverencia de burla ofreciendo la mano
                k = spring((T - T0[4]) / .5); sk.update(face="k_chulo", habla=1, lean=14 * k, head=[0, 18 * k, 10 * k], pose=P2([-10, 470], [mix(-10, 430, k), mix(470, 120, k)]))
            else: sk.update(pose=RISA, risa=1, lean=-8, look=[14, 0])
        if tau >= 2.1: gd.update(pose=RISA, risa=1, lean=10 + 6 * abs(math.sin(T * 8)), head=[0, 22, 8], look=[-12, 0] if T < T0[4] else [14, 0])
        out += [sk, gd]
    return out

def enemigos_b4(T):   # frases 7–8: el comandante en la escotilla, uno subido al tanque, otro abajo
    tau = T - T0[6]; out = []
    ce = dict(who="ce", id="ce", foot="hatch", up=1.0)
    t_risa = 3.4
    if tau < t_risa: ce.update(face=faces(tau, [(0, "k_chulo"), (1.6, "k_sorpresa"), (2.4, "k_contento")]), pose=PRISB, look=[-14, 2], lean=-2)
    elif T < T0[7]:
        x = tau - t_risa; sw = math.sin(x * 9); k = spring(x / .4)   # se parte de risa: cabeza atrás, se tambalea hacia fuera (casi se cae)
        ce.update(face="k_contento", risa=1, pose=P2([120 + 40 * sw, 430], [330 + 60 * sw, -430 - 60 * sw]), lean=-10 - 10 * k - 8 * abs(sw), head=[0, -20, -12 - 6 * sw], fija=1)
    else:
        x = T - T0[7]; jab = max(0, math.sin(x * 6)) ** 2
        ce.update(face=faces(x, [(0, "k_chulo"), (2.2, "k_contento")]), habla=1, pose=P2([120, 430], [470 + 60 * jab, -180 - 60 * jab]), lean=4, look=[-14, 0], risa=x > 2.2)
    out.append(ce)
    ea = dict(who="ea", id="ea", foot=[58.0, .9], dy=1.42, flip=True, face="k_contento", look=[-16, -6])
    eb = dict(who="eb", id="eb", foot=[54.6, 1.65], flip=True, face="k_chulo", look=[-16, -10])
    if tau > t_risa + .3: ea.update(pose=RISA, risa=1, lean=8 + 6 * abs(math.sin(T * 8)), head=[0, 16, 8]); eb.update(face="k_contento", pose=RISA, risa=1, lean=-7, head=[0, -14, -10])
    else: ea.update(pose=REPOSO, face="k_chulo"); eb.update(pose=JARRAS)
    out += [ea, eb]
    # fondo enemigo: uno carga un bidón de un lado a otro, otro vigila junto al antiaéreo
    u = (T % 8) / 8
    out.append(walker(dict(who="eb", id="eb2", face="k_chulo", pose={"L": {"d": [-10, 470], "hand": "fist"}, "R": {"d": [120, 300], "hand": "fist", "prop": "bidonP", "ps": .5, "front": 1}}),
                      [61.0, 8.0] if u < .5 else [57.5, 5.0], [57.5, 5.0] if u < .5 else [61.0, 8.0], 0, 1, (u % .5) / .5, 1.78))
    out.append(dict(who="ea", id="ea2", foot=[60.5, -2.5], face="k_chulo", pose=PRISB, look=[-14, -2]))
    return out

def soldados_b5(T):   # frase 9: pisan una (nada), pisan otra (nada); el comandante les hace señas desde el tanque
    tau = T - T0[8]; out = []
    m1, m2 = MINES[8], MINES[7]
    # ea: anda hasta la mina 8, la pisa con miedo, nada; sigue hasta la 7, nada
    if tau < 1.2: ea = walker(dict(who="ea", id="ea", face="k_sorpresa", look=[0, 10]), [14.5, 1.6], [m1[0], m1[1]], 0, 1.2, tau, 1.86)
    elif tau < 2.3:
        x = tau - 1.2; ea = dict(who="ea", id="ea", foot=list(m1), dy=MINA, face=faces(x, [(0, "k_sorpresa"), (.7, "k_contento")]), look=[0, 14] if x < .7 else [12, 0],
                                 pose=P2([380, -60], [380, -60]), legIK={"hip": [0, 70 * (1 - ss(.6, 1.0, x))], "L": [-40, 0], "R": [40, 0], "kneeOut": .6}, head=[0, 14 * (1 - ss(.6, 1, x)), 4])
    elif tau < 3.3: ea = walker(dict(who="ea", id="ea", face="k_chulo", look=[0, 10]), list(m1), [m2[0], m2[1]], 2.3, 3.3, tau, 1.86)
    else:
        x = tau - 3.3; ea = dict(who="ea", id="ea", foot=list(m2), dy=MINA, face=faces(x, [(0, "k_sorpresa"), (.6, "k_contento")]), look=[0, 14] if x < .6 else [-12, 0],
                                 pose=P2([380, -60], [380, -60]) if x < .6 else P2([260, -380], [260, -380]), legIK={"hip": [0, 70 * (1 - ss(.5, .9, x))], "L": [-40, 0], "R": [40, 0], "kneeOut": .6})
    eb = walker(dict(who="eb", id="eb", face="k_sorpresa", look=[-10, 8]), [16.2, 2.4], [12.9, 2.1], .4, 3.0, tau, 1.78)
    if tau > 3.0: eb.update(face="k_contento", pose=SENALA, look=[-12, 0])
    out += [ea, eb]
    out.append(dict(who="ce", id="ce", foot="hatch", up=1.0, face="k_chulo", pose=P2([120, 430], [470 + 60 * max(0, math.sin(tau * 5)), -160]), lean=5, look=[-14, 2], habla=1))
    return out

def avance(T):   # frases 10–11: el tanque avanza por el camino; los dos soldados se apartan y miran
    tau = T - T0[9]; out = [dict(who="ce", id="ce", foot="hatch", up=1.0, face=faces(tau, [(0, "k_chulo"), (2.6, "k_contento")]), pose=SENALA, lean=6, look=[-14, 0])]
    out.append(walker(dict(who="ea", id="ea", face="k_contento", look=[12, -2]), list(MINES[7]), [7.6, -3.6], 0, 1.6, tau, 1.86))
    out.append(walker(dict(who="eb", id="eb", face="k_chulo", look=[12, -2]), [12.9, 2.1], [10.2, -4.4], .2, 2.2, tau, 1.78))
    return out

def bum(T):   # frases 14–15: la oruga pisa la mina → ¡BUM! el comandante sale disparado y la gorra humea
    out = []; a = T - T_BOOM
    ce = dict(who="ce", id="ce", foot="hatch")
    if a < 0: ce.update(up=1.0, face="k_chulo", pose=SENALA, lean=6, look=[-14, 0])
    else:
        pop = .85 * math.exp(-2.2 * a) * abs(math.sin(min(a, 1.3) * 2.4)); up = 1.0 - (.75 if a > .15 else 5 * a * .75) + pop * 0
        ce.update(up=max(.25, up), air=pop, face="k_sorpresa", pose=P2([330, -420], [330, -420]) if a < 1.6 else P2([200, 120], [200, 120]),
                  lean=-12 * math.exp(-a) + 6 * math.sin(a * 3) * math.exp(-a * .5), head=[8 * math.sin(a * 5), -10, 12 * math.sin(a * 3.3)], sacude=[T_BOOM, 1.4], fija=1)
    out.append(ce)
    for k, (w, p) in enumerate((("ea", [7.6, -3.6]), ("eb", [10.2, -4.4]))):
        c = dict(who=w, id=w, foot=p, face="k_contento" if a < 0 else "k_sorpresa", look=[12, -2], sacude=[T_BOOM, 1.2])
        if a > 0: c.update(pose=P2([260, -400], [260, -400]), lean=-10, head=[0, -12, 6])
        out.append(c)
    return out

def final(T):   # frase 16: el sargento va a la mina de al lado y baila; el bailarín le mira contento; el sij y el gordito se parten
    tau = T - T0[15]; out = []
    sx = walker(dict(who="sx", id="sx", face="k_chulo", look=[12, 0]), [-10.6, 4.2], list(BL0), .2, 2.2, tau, 1.84)
    if tau >= 2.2: sx = salto(dict(sx, foot=list(BL0), dy=MINA, face=faces(tau, [(0, "k_chulo"), (4.0, "k_contento")])), T) if tau < 4.0 else baile(dict(sx, foot=list(BL0), dy=MINA, face="k_contento"), T)
    out.append(sx)
    bl = dict(who="bl", id="bl", foot=list(BL1), dy=MINA, face=faces(tau, [(0, "k_sorpresa"), (2.6, "k_contento")]), look=[-14, 0], pose=REPOSO if tau < 2.6 else P2([260, -380], [260, -380]))
    if tau > 4.0: bl = baile(dict(bl), T, 2)
    out.append(bl)
    out.append(dict(who="sk", id="sk", foot=[-11.4, 1.0], face="k_contento", pose=RISA, risa=1, lean=-8, look=[14, 0]))
    out.append(dict(who="gd", id="gd", foot=[-11.9, -.4], face=faces(tau, [(0, "k_sorpresa"), (2.4, "k_contento")]), pose=RISA, risa=1, lean=10, head=[0, 20, 8], look=[14, 0]))
    return out

# ---------------- cámara por frase (coordenadas del mundo) ----------------
def C(t, p, l, f=42): return (t, p, l, f)
def fit(pts, az, ch=1.9, fov=42, k=.78, top=2.3, look_h=1.15, extra=0):
    """Cámara que encuadra a todos los pts [(x,z) o (x,z,alto)] mirando en la dirección az (grados, en el plano x-z):
    nadie cortado por los bordes (k = fracción del ancho útil), y la cabeza (top m) dentro por arriba."""
    a = math.radians(az); v = [math.cos(a), math.sin(a)]; r = [-v[1], v[0]]
    tH = math.tan(math.radians(fov) / 2) * 1080 / 1920; tV = math.tan(math.radians(fov) / 2)
    P = [(q[0], q[1], q[2] if len(q) > 2 else top) for q in pts]
    c = [sum(q[0] for q in P) / len(P), sum(q[1] for q in P) / len(P)]
    for _ in range(4):
        lat = [(q[0] - c[0]) * r[0] + (q[1] - c[1]) * r[1] for q in P]; dep = [(q[0] - c[0]) * v[0] + (q[1] - c[1]) * v[1] for q in P]
        dist = max(max((abs(la) + .55) / (tH * k) - de for la, de in zip(lat, dep)), max(q[2] / (tV * 1.25) - de for q, de in zip(P, dep))) + extra
        mid = (max(la / (dist + de) for la, de in zip(lat, dep)) + min(la / (dist + de) for la, de in zip(lat, dep))) / 2 * dist
        c = [c[0] + r[0] * mid * .8, c[1] + r[1] * mid * .8]
    lat = [(q[0] - c[0]) * r[0] + (q[1] - c[1]) * r[1] for q in P]; dep = [(q[0] - c[0]) * v[0] + (q[1] - c[1]) * v[1] for q in P]
    dist = max(max((abs(la) + .55) / (tH * k) - de for la, de in zip(lat, dep)), max(q[2] / (tV * 1.25) - de for q, de in zip(P, dep)), 2.5 - min(dep)) + extra
    g = HG(*c)
    return [c[0] - v[0] * dist, g + ch, c[1] - v[1] * dist], [c[0], g + look_h, c[1]], fov
def F(t, pts, az, **kw): p, l, f = fit(pts, az, **kw); return (t, p, l, f)
def cam_seg(i, tau):
    d = D[i]
    if i == 0: return path([F(0, [(-7.4, 3.4, 2.9)], -128, ch=1.3, fov=40, extra=2.2), F(d, [(-7.4, 3.4, 2.9)], -122, ch=1.45, fov=38, extra=.4)], tau)
    if i == 1: return path([F(0, [(-7.4, 3.4, 2.8), (-10.8, 4.8)], -150, ch=1.8), F(d, [(-7.4, 3.4, 2.8), (-10.8, 4.8)], -140, ch=1.9, fov=40)], tau)
    if i == 2: return path([F(0, [(-7.4, 3.4, 2.8), (-10.8, 4.8), (-5.9, 2.7)], -150, ch=1.8, fov=42, k=.82), F(d, [(-4.6, 3.8, 2.8), (-10.8, 4.8), (-5.9, 2.7)], -158, ch=1.8, fov=42, k=.82)], tau)
    if i == 3: return path([F(0, [(-4.6, 3.8, 2.6), (-10.8, 4.8), (-12.4, 1.6)], -163, ch=2.0, fov=42, k=.85), F(d, [(-4.6, 3.8, 2.6), (-10.8, 4.8), (-10.6, 3.6), (-11.1, 2.4)], -168, ch=1.9, fov=42, k=.85)], tau)
    if i == 4: return path([F(0, [(-4.6, 3.8, 2.6), (-10.6, 3.6), (-11.1, 2.4)], -172, ch=1.7, fov=40, k=.85), F(d, [(-4.6, 3.8, 2.6), (-10.6, 3.6), (-11.1, 2.4)], -176, ch=1.6, fov=38, k=.85)], tau)
    if i == 5: return path([C(0, [-12.6, 2.3, 7.2], [-3.0, 1.3, 2.8], 44), C(d * .7, [-11.0, 3.0, 7.6], [-1, 1.2, 2.5], 44), C(d, [-9.0, 5.0, 7.0], [20, 1.5, 0], 46)], tau)
    if i == 6: return path([C(0, [47.6, 4.0, 9.6], [56.2, 4.3, .8], 38), C(d, [49.4, 3.8, 9.8], [56.8, 4.4, .6], 37)], tau)
    if i == 7: return path([C(0, [49.4, 3.8, 9.8], [56.8, 4.4, .6], 37), C(d, [50.6, 3.7, 9.6], [57.0, 4.3, .4], 36)], tau)
    if i == 8: return path([C(0, [6.0, 1.35, 5.6], [12.6, 1.25, 1.2], 42), C(d, [5.0, 1.25, 4.8], [10.4, 1.2, .2], 42)], tau)
    if i == 9: return path([C(0, [10.5, 1.1, 3.6], [30, 1.6, .9], 30), C(d, [11.0, .9, 3.0], [27, 1.5, 1.0], 28)], tau)
    if i == 10: return path([C(0, [9.0, .45, 1.9], [13, .5, 1.25], 34), C(d, [9.8, .32, 1.6], [12.6, .25, 1.25], 32)], tau)
    if i in (11, 12):   # báscula del baño (decorado aparte, corte 1)
        O = [-300, BANO_Y, 300]; tt = tau + (D[11] if i == 12 else 0); dd = D[11] + D[12]
        ks = [C(0, [-.9, .85, 1.25], [0, .22, 0], 44), C(2.4, [-.48, .4, .62], [0, .08, -.05], 42), C(D[11] + .4, [-.4, .62, .5], [0, .05, -.08], 42), C(dd, [-.46, .68, .56], [0, .05, -.08], 42)]
        p, l, f = path(ks, tt); return [O[0] + p[0], O[1] + p[1], O[2] + p[2]], [O[0] + l[0], O[1] + l[1], O[2] + l[2]], f
    if i == 13: return path([C(0, [7.8, .9, 5.6], [12.8, 1.2, 1.0], 44), C(d, [7.4, 1.1, 6.2], [12.6, 1.6, .6], 46)], tau)
    if i == 14: return path([C(0, [7.4, 1.1, 6.2], [12.6, 1.6, .6], 46), C(d, [9.0, 2.0, 6.4], [13.2, 2.6, .2], 40)], tau)
    if i == 15: return path([F(0, [(-10.6, 4.2), (-5.9, 2.7, 2.6), (-11.4, 1.0), (-11.9, -.4)], -112, ch=2.3, fov=42), F(d * .5, [(-7.4, 3.4, 2.8), (-5.9, 2.7, 2.9), (-11.4, 1.0), (-11.9, -.4)], -118, ch=2.0, fov=41, k=.7), F(d, [(-7.4, 3.4, 2.9), (-5.9, 2.7, 2.9), (-11.4, 1.0)], -124, ch=1.8, fov=40, k=.66)], tau)
BANO_Y = 23.04688
FL = 1.25                     # vuelo de cámara entre frases (sin corte)
def seg_chars(i, T):
    if i <= 5: return ours(T) + fondo(T)
    if i <= 7: return enemigos_b4(T)
    if i == 8: return soldados_b5(T)
    if i <= 10: return avance(T)
    if i <= 12: return []
    if i <= 14: return bum(T)
    return final(T) + fondo(T)
def seg_of(T): return max(j for j in range(16) if T0[j] <= T or j == 0)
def raw(T):
    i = seg_of(T); tau = T - T0[i]; p, l, f = cam_seg(i, tau); chars = seg_chars(i, T)
    for j in (i + 1, i):   # vuelo entre i-1 → i (o i → i+1) salvo cortes
        if j <= 0 or j >= 16 or j in CUTS: continue
        tb = T0[j]
        if abs(T - tb) >= FL / 2: continue
        ta = tb - FL / 2; a = cam_seg(j - 1, ta - T0[j - 1]); a2 = cam_seg(j - 1, ta - T0[j - 1] - .3)
        b = cam_seg(j, FL / 2); b2 = cam_seg(j, FL / 2 + .3); u = ease((T - ta) / FL)
        far = math.dist(a[0], b[0]); arc = max(.0, min(7, .14 * far)) * math.sin(math.pi * u) if far > 4 else 0
        p = cr(a2[0], a[0], b[0], b2[0], u); p[1] += arc; l = cr(a2[1], a[1], b[1], b2[1], u); f = a[2] + (b[2] - a[2]) * u
        break
    return i, tau, p, l, f, chars
def world_t(i, tau, T):
    if i == 11: return 100 + min(tau, 3.0)
    if i == 12: tt = D[11] + tau; return 103.0 + max(0, tt - (D[11] + .7))
    return T
def frame(T, fps):
    i, tau, p, l, f, chars = raw(T); t = world_t(i, tau, T)
    _, _, p2, l2, _, _ = raw(min(TOT, T + 1 / fps))
    f1 = [a - b for a, b in zip(l, p)]; f2 = [a - b for a, b in zip(l2, p2)]
    cosang = sum(a * b for a, b in zip(f1, f2)) / (math.hypot(*f1) * math.hypot(*f2) + 1e-9)
    angv = math.degrees(math.acos(max(-1, min(1, cosang)))) * fps; mv = math.dist(p, p2) * fps
    j = seg_of(min(TOT, T + 1 / fps)); blur = 0 if (j != i and j in CUTS) else min(1, max(0, (angv - 40) / 160) + max(0, (mv - 12) / 60))
    sc = tank_sc(T) if i not in (11, 12) else {"x0": 70, "v": 0, "dir": -1}
    fr = {"name": f"V_{round(T * fps):06d}", "t": t, "sc": sc, "sun": [.35, .45, .82], "fov": f, "p": p, "l": l, "hand": .02, "blur": round(blur, 3), "hatch": None}
    if i not in (11, 12) and T >= T_BOOM - 2: fr["mb"] = [[8, T_BOOM]]
    if i in (13, 14) and T > T_BOOM + .4:   # la gorra humea: humo desde la cabeza del comandante (cúpula + altura)
        fr["humo"] = [T_BOOM + .4, 1.95 - .25]          # [t0, altura de la gorra sobre la cúpula] (scene85 pone el humo con INFO.cupola)
    cs = [life(c, t if i not in (11, 12) else T, k) for k, c in enumerate(chars)]
    for c in cs:   # ESTILO: manos = bolas de tinta (nunca «open»), manos no gigantes
        for v in (c.get("pose") or {}).values():
            if isinstance(v, dict) and v.get("hand") == "open": v["hand"] = "fist"
            if isinstance(v, dict) and v.get("hs", 1) > 1.2: v["hs"] = 1.2
    # ANDAR según el ángulo de cámara (del 83): de frente, pasos en el sitio; de lado, el paso va hacia donde avanza
    fv = [l[0] - p[0], l[2] - p[2]]; n = math.hypot(*fv) or 1; rgt = [-fv[1] / n, fv[0] / n]
    for c in cs:
        lg = c.get("legIK")
        if not lg or "rotL" not in lg: continue
        wd = c.get("wdir", [1, 0]); m = math.hypot(*wd) or 1; ff = (wd[0] / m * rgt[0] + wd[1] / m * rgt[1]) * (-1 if c.get("flip") else 1)
        a = abs(ff); sg_ = 1 if ff >= 0 else -1
        lg = dict(lg); lg["L"] = [lg["L"][0] * ff, lg["L"][1] * (1 + .35 * (1 - a))]; lg["R"] = [lg["R"][0] * ff, lg["R"][1] * (1 + .35 * (1 - a))]
        lg["rotL"] = lg.get("rotL", 0) * sg_ * a; lg["rotR"] = lg.get("rotR", 0) * sg_ * a; lg["kneeOut"] = max(lg.get("kneeOut", .35), .35 + .45 * (1 - a)); c["legIK"] = lg
    fr["chars"] = cs
    return fr

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if mode == "plan":
        for k in range(16): print(f"{T0[k]:6.2f} {D[k]:5.2f} {'CORTE' if k in CUTS else 'vuelo'}  {TXT[k][:80]}")
        print(f"TOTAL {TOT:.1f} s · BUM en {T_BOOM:.2f} s · el tanque arranca en x={X0_GO:.1f}"); sys.exit()
    fps = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    Ts = [x * .5 for x in range(int(TOT * 2))] if mode == "key" else [k / fps for k in range(int(TOT * fps))]
    if mode == "at": Ts = [float(x) for x in sys.argv[3].split(",")]
    print(json.dumps([frame(T, fps) for T in Ts]))
