"""86 · EL DORMILÓN — CLIP DE PRUEBA DEL GANCHO (frases 1 y 2 del guion v1e), SIN CORTES, sin voz, con tiempos provisionales.
Cámara global que viaja (Catmull-Rom). Reutiliza las utilidades del 85 (walk2, life, path) y los planos 01a/01ab/02a/02b de planos86.py.
  python3 clip86.py frames 30 > frames86c.json     → fotogramas para render86.js
  python3 clip86.py words > words86c.json          → palabras con tiempos provisionales para subs85.py
Momentos:
  0.0–2.3  «Este soldado ata su fusil a un poste…»: en el escalón aprieta el último nudo a tirones (polvo de la cuerda, el fusil se sacude),
           se sacude las manos satisfecho. Al fondo el telefonista con su taza y el de la venda cavando. Cámara: acercamiento lento.
  2.3–3.7  «…y se echa a dormir»: bosteza, baja del escalón, anda hasta su caja, se sienta y se estira el gorro hasta los ojos.
  3.7–5.9  «…con un francotirador enemigo cazándolos»: la cámara se pone detrás del fusil y sigue su línea hasta la colina (golpe de zoom):
           la plancha, el cañón asoma por el agujerito y dispara (fogonazo, humo).
  5.9–6.8  vuelta a la bahía (barrido): ¡ping! la bala revienta en el saco junto a su cabeza; él ni se mueve; el telefonista se agacha.
  6.8–8.3  «Su sargento le da una patada»: el sargento llega a zancadas echando vapor, pierna atrás… patada (polvo, arco, temblor).
  8.3–11.4 «¡Nos están cazando… y tú echándote la siesta!»: le grita inclinado, con los puños y señalándole; el dormilón ni se inmuta."""
import json, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
I = json.load(open(os.path.join(HERE, '../blender/trinchera86_info.json')))
AG, POSTE = I['agujero'], I['poste']

# ---------------- utilidades (del 85) ----------------
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)] if isinstance(a, list) else a + (b - a) * k
def N(x, sd): return (math.sin(x + sd * 1.7) + .6 * math.sin(x * 2.3 + sd * 3.1) + .3 * math.sin(x * 4.1 + sd * .7)) / 1.9
def cr(p0, p1, p2, p3, u): return [.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3) for a, b, c, d in zip(p0, p1, p2, p3)]
def path(keys, T):
    if T <= keys[0][0]: return keys[0][1], keys[0][2], keys[0][3]
    if T >= keys[-1][0]: return keys[-1][1], keys[-1][2], keys[-1][3]
    i = max(j for j in range(len(keys) - 1) if keys[j][0] <= T)
    k0, k1 = keys[i], keys[i + 1]; r = (T - k0[0]) / (k1[0] - k0[0]); u = ease(r) * k0[4] + r * (1 - k0[4])
    km, k2 = keys[max(0, i - 1)], keys[min(len(keys) - 1, i + 2)]
    # la mirada se interpola como DIRECCIÓN (10 m delante de la cámara): con puntos lejanos (la colina, a 60 m) el spline se desbocaba
    def dl(k):
        d = [k[2][j] - k[1][j] for j in range(3)]; n = math.sqrt(sum(v * v for v in d)); return [k[1][j] + d[j] / n * 10 for j in range(3)]
    if len(k0) > 5 and k0[5] == 'fijo': km, k2 = k0, k1   # tramo quieto (el disparo): sin tirones del spline hacia la cámara siguiente
    P = cr(km[1], k0[1], k1[1], k2[1], u); Lp = cr(dl(km), dl(k0), dl(k1), dl(k2), u)
    Pl = [Lp[j] - cr(km[1], k0[1], k1[1], k2[1], u)[j] for j in range(3)]
    # fov en escala logarítmica (golpe de zoom uniforme)
    return P, [P[j] + Pl[j] for j in range(3)], math.exp(math.log(k0[3]) + (math.log(k1[3]) - math.log(k0[3])) * u)
def mix_leg(a, b, k): return {kk: (mix(a[kk], b[kk], k) if isinstance(a[kk], list) else (a[kk] + (b[kk] - a[kk]) * k if isinstance(a[kk], (int, float)) else (b[kk] if k > .5 else a[kk]))) for kk in set(a) | set(b) if kk in a and kk in b}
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
def route(pts, t0, t1, T):   # anda por una polilínea; devuelve (pos, distancia recorrida, se mueve)
    Ls = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]; tot = sum(Ls)
    u = min(1, max(0, (T - t0) / (t1 - t0))); d = tot * (u * .7 + ease(u) * .3)
    for a, b, L in zip(pts, pts[1:], Ls):
        if d <= L or b is pts[-1]: k = min(1, d / L) if L else 1; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k], d, 0 < u < 1
        d -= L
def life(c, t, i):
    c = dict(c); sd = i * 2.3 + len(c.get("who", "")) * 1.1
    hd = list(c.get("head", [0, 0, 0])); lean = c.get("lean", 0)
    hd[0] += N(t * .9, sd) * 4; hd[1] += 3 * math.sin(t * 1.9 + sd) + N(t * .7, sd + 2) * 2; hd[2] += N(t * .8, sd + 4) * 4
    lean += N(t * .5, sd + 6) * 2.5
    lk = list(c.get("look", [0, 0])); sac = math.floor((t + sd) / 1.3); lk = [lk[0] + 3 * math.sin(sac * 12.9898 + sd), lk[1] + 2 * math.sin(sac * 78.233 + sd)]
    if c.get("sacude"):
        t0, f = c.pop("sacude"); x = t - t0
        if 0 <= x < 1.2: e = math.exp(-4 * x) * f; hd[0] += 9 * e * math.sin(x * 47); hd[1] += 16 * e; lean += 7 * e * math.sin(x * 31); hd[2] += 7 * e * math.sin(x * 39)
    else: c.pop("sacude", None)
    if c.pop("habla", 0): c["talk"] = .3 + .55 * abs(math.sin(t * 11 + i))
    if "pose" in c and not c.pop("fija", 0):
        pz = {s: dict(v) for s, v in c["pose"].items()}
        for s, v in pz.items():
            if "d" in v: v["d"] = [v["d"][0] + 22 * math.sin(t * 3.1 + i + (s == "R")), v["d"][1] + 26 * math.sin(t * 2.3 + i * 2 + (s == "R"))]
        c["pose"] = pz
    c["head"] = hd; c["lean"] = lean; c["look"] = lk
    if "blink" not in c: c["blink"] = 1 if ((t + sd * 1.37) % (2.6 + (i % 3) * .7)) < .11 else 0
    return c

# ---------------- poses (de planos86.py) ----------------
QUIETO = {"L": {"d": [-10, 470]}, "R": {"d": [-10, 470]}}
NUDO = {"L": {"d": [60, -430], "hand": "fist", "front": 1}, "R": {"d": [140, -470], "hand": "fist", "front": 1}}
TIRON = {"L": {"d": [-40, -300], "hand": "fist", "front": 1}, "R": {"d": [20, -330], "hand": "fist", "front": 1}}       # tira del nudo hacia sí
MANOS = {"L": {"d": [160, 120], "hand": "fist", "front": 1}, "R": {"d": [200, 100], "hand": "fist", "front": 1}}         # se sacude las manos
REACH = {"L": {"d": [430, -380], "hand": "fist"}, "R": {"d": [330, -400], "hand": "fist", "front": 1}}
ANT = {"L": {"d": [400, -330], "hand": "fist"}, "R": {"d": [380, -320], "hand": "fist", "front": 1}}
TIRA2 = {"L": {"d": [260, -170], "hand": "fist", "front": 1}, "R": {"d": [170, -190], "hand": "fist", "front": 1}}   # las dos manos juntas delante del pecho, tirando
BOSTEZO = {"L": {"d": [330, -420], "hand": "fist"}, "R": {"d": [330, -420], "hand": "fist"}}                             # se estira
GORRO = {"L": {"d": [120, -380], "hand": "fist", "front": 1}, "R": {"d": [120, -380], "hand": "fist", "front": 1}}
DORMIDO = {"L": {"d": [-60, 470]}, "R": {"d": [-60, 470]}}
PUNOS = {"L": {"d": [260, 120], "hand": "fist"}, "R": {"d": [260, 120], "hand": "fist"}}
SENALA_ABAJO = {"L": {"d": [200, 300], "hand": "fist"}, "R": {"d": [450, 160], "hand": "fist"}}
GRITA = {"L": {"d": [300, 60], "hand": "fist"}, "R": {"d": [380, -120], "hand": "fist"}}
TAZA = {"L": {"d": [-10, 470]}, "R": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}}
CUBRE = {"L": {"d": [120, -380], "hand": "fist", "front": 1}, "R": {"d": [120, -380], "hand": "fist", "front": 1}}
PALA = lambda k: {"L": {"d": [120, 330 - 120 * k], "front": 1}, "R": {"d": [260, 260 - 160 * k], "hand": "fist", "prop": "pala", "ps": .75, "front": 1}}
SIENTA = {"hip": [0, 600], "L": [-200, 0], "R": [200, 0], "kneeOut": .5}
DE_PIE = {"hip": [0, 0], "L": [-30, 0], "R": [30, 0], "kneeOut": .35}
PATADA_PREP = {"hip": [0, 20], "L": [0, 0], "R": [-90, -150], "knee": "R"}
PATADA = {"hip": [0, 0], "L": [0, 0], "R": [140, -200], "knee": "R"}
AGACHA = {"hip": [0, 80], "L": [-60, 0], "R": [60, 0], "kneeOut": .7}

# ---------------- tiempos (provisionales, ≈3 palabras/s) ----------------
WORDS = [(0.00, .22, "Este", 0), (.25, .65, "soldado", 0), (.72, .92, "ata", 0), (.95, 1.07, "su", 0), (1.10, 1.42, "fusil", 0), (1.45, 1.52, "a", 0),
         (1.55, 1.67, "un", 0), (1.70, 2.15, "poste…", 0), (2.45, 2.53, "y", 0), (2.55, 2.67, "se", 0), (2.70, 2.92, "echa", 0), (2.95, 3.02, "a", 0),
         (3.05, 3.50, "dormir,", 0), (3.70, 3.86, "con", 0), (3.90, 4.02, "un", 0), (4.05, 4.75, "francotirador", 0), (4.80, 5.25, "enemigo", 0),
         (5.30, 6.00, "cazándolos.", 0),
         (6.85, 6.97, "Su", 1), (7.00, 7.45, "sargento", 1), (7.48, 7.58, "le", 1), (7.60, 7.72, "da", 1), (7.75, 7.90, "una", 1), (7.93, 8.35, "patada:", 1),
         (8.55, 8.75, "«¡Nos", 1), (8.78, 9.05, "están", 1), (9.08, 9.60, "cazando…", 1), (9.85, 9.93, "y", 1), (9.96, 10.10, "tú", 1),
         (10.13, 10.60, "echándote", 1), (10.63, 10.73, "la", 1), (10.76, 11.25, "siesta!»", 1)]
TOT = 11.9
T_ATA0, VUELTA, NV = .05, .22, 5   # da 5 vueltas de cuerda al poste (una cada .22 s)
T_ANT, T_NUDO = T_ATA0 + VUELTA * NV, 1.38   # anticipación y TIRÓN que aprieta el nudo
T_TIRON = (T_NUDO,)
DM_ATA = [0.92, -0.5]                       # en el escalón, al lado del poste (la cámara le ve desde atrás, mirando a la colina)
HAND_ATA = [1.77, 2.45, -0.62]                # dónde cae su mano estirada (calibrado con bocetos)
HAND_TIRA = [1.06, 2.22, -0.6]               # su mano al tirar (calibrado)
CABO_R, CABO_Y = .14, 2.5
T_BAJA, T_SIENTA, T_GORRO = 2.35, 3.15, 3.35
T_ASOMA, T_DISP = 5.0, 5.45    # cañón por el agujerito / disparo
T_PING = 6.45                  # la bala en el saco junto a su cabeza
T_SG0, T_SG1 = 6.75, 7.75      # el sargento llega
T_PREP, T_GOLPE = 7.75, 8.08   # patada

# ---------------- cámara ----------------
dv = [AG[k] - POSTE[k] for k in range(3)]; L = math.sqrt(sum(v * v for v in dv)); dv = [v / L for v in dv]
SCOPE = [0.45, 3.2, -2.6]                                  # cámara del plano 01ab (delante del parapeto)
BEHIND = [POSTE[0] - dv[0] * 2.5 - .12, POSTE[1] + .9, POSTE[2] - dv[2] * 2.5]   # se ve el fusil atado al poste apuntando a la colina   # detrás del fusil, un poco por encima
AGL = [AG[0], AG[1] - .1, AG[2]]
DMBOX = [0.8, 1.84]
# (t, p, l, fov, ease)  ease: 1 = suave, 0 = velocidad constante
CAM = [
    (0.0, [-0.2, 3.25, 2.3], [1.3, 2.15, -0.6], 40, 1),         # desde atrás mirando a la colina: el poste, el fusil y él al lado
    (1.3, [-0.15, 3.2, 2.2], [1.22, 2.15, -0.6], 40, 1),        # acercamiento muy lento mientras da vueltas
    (2.1, [-0.35, 3.3, 2.3], [1.05, 2.05, -0.5], 41, .6),       # tras el tirón: se abre un poco para que no se salga al echarse atrás
    (2.75, [-2.6, 4.7, 1.2], [0.9, 1.9, 0.9], 36, .6),          # sube por encima de las paredes y gira hacia la bahía
    (3.4, [-7.4, 3.85, -0.30], [1.00, 1.75, 1.40], 32, .6),     # le sigue hasta la caja (bahía)
    (4.15, BEHIND, [AG[0], AG[1] - 14.0, AG[2]], 36, .5),        # detrás del fusil: se ve la línea hasta la colina
    (4.75, SCOPE, AGL, 4.6, 1, 'fijo'),                                 # golpe de zoom siguiendo la línea
    (5.75, [SCOPE[0] + .03, SCOPE[1] + .01, SCOPE[2]], AGL, 4.0, 1),   # el cañón asoma y dispara
    (6.05, [-5.0, 5.6, -1.2], [1.0, 2.2, 1.2], 28, .2),         # barrido de vuelta por encima del parapeto
    (6.55, [-8.6, 4.75, -0.70], [1.05, 2.30, 1.15], 32, 1),     # bahía: ¡ping!
    (8.1, [-8.4, 4.60, -0.55], [1.05, 2.30, 1.15], 32, 1),      # patada
    (TOT, [-7.3, 4.10, -0.35], [1.0, 2.10, 1.30], 30, 1)]       # acercamiento lento mientras grita

def camera(T):
    p, l, fov = path(CAM, T)
    if T_GOLPE <= T < T_GOLPE + .5:   # temblor en la patada
        e = math.exp(-(T - T_GOLPE) * 9); p = [p[0], p[1] + .05 * e * math.sin(T * 70), p[2] + .05 * e * math.sin(T * 53)]
    return p, l, fov

# ---------------- personajes ----------------
H = {'dm': 1.92, 'dmT': 1.92, 'sg': 1.88, 'tl': 1.80, 'vd': 1.82}
def dormilon(T):
    if T < T_BAJA:   # v2 del nudo: de pie en el escalón AL LADO del poste (no delante), da vueltas de cuerda y tira
        c = dict(who="dm", foot=list(DM_ATA), face="k_esfuerzo", lean=2, zBias=.6, head=[0, -6, 6], look=[12, -8], fija=1)
        if T < T_ANT:   # da vueltas: el brazo estirado hace círculos alrededor del poste, el otro acompaña
            a = (T - T_ATA0) / VUELTA * 2 * math.pi
            c["pose"] = {"L": {"d": [430 + 55 * math.cos(a), -380 + 55 * math.sin(a)], "hand": "fist"},
                         "R": {"d": [330 + 30 * math.cos(a + 1), -400 + 30 * math.sin(a + 1)], "hand": "fist", "front": 1}}
            c["lean"] = 2 + 3 * math.sin(a)
        elif T < T_NUDO:   # anticipación: se pega al poste, agarra el cabo con las dos manos
            k = ss(T_ANT, T_NUDO, T); c["pose"] = {s: {**REACH[s], "d": mix(REACH[s]["d"], ANT[s]["d"], k)} for s in REACH}; c["lean"] = 2 + 5 * k
        elif T < 1.75:   # ¡TIRÓN!: se echa atrás con todo el cuerpo, el cabo tenso
            k = ss(T_NUDO, T_NUDO + .08, T); c["pose"] = TIRA2; c["lean"] = 7 - 13 * k + 4 * math.exp(-(T - T_NUDO) * 10) * math.sin((T - T_NUDO) * 40)
            c["head"] = [0, -14 * k, -8 * k]
            if T > T_NUDO + .25: c["face"] = "k_contento"; c["lean"] = -8 + 6 * ss(T_NUDO + .25, 1.75, T)
        else:   # satisfecho: se sacude las manos y bosteza
            c["face"] = "k_contento"; w = math.sin(T * 22)
            c["pose"] = {s: {**MANOS[s], "d": [MANOS[s]["d"][0] + 40 * w * (1 if s == "L" else -1), MANOS[s]["d"][1]]} for s in MANOS}; c["lean"] = -4; c["look"] = [-6, 4]
            if T > 2.0: c["face"] = "k_sorpresa"; c["pose"] = BOSTEZO; c["lean"] = -10; c["head"] = [0, -14, -6]; c["blink"] = 1
        return c
    if T < T_SIENTA:   # baja del escalón y va a su caja
        pos, d, mov = route([[0.82, -0.6], [1.0, 0.25], [1.0, 1.2], DMBOX], T_BAJA, T_SIENTA - .05, T)
        c = dict(who="dm", foot=pos, face="k_contento", lean=4, look=[-4, 6], blink=1)
        if mov: leg, pose, head = walk2(d, 1, H['dm'], .8); c.update(legIK=leg, pose=pose, head=head)
        return c
    # sentado
    k = ss(T_SIENTA, T_SIENTA + .25, T)
    who = "dmT" if T >= T_GORRO + .18 else "dm"
    c = dict(who=who, foot=DMBOX, face="k_contento", legIK=mix_leg(DE_PIE, SIENTA, k), lean=-8 * k, head=[0, -12 * k, -8 * k], zBias=.5,
             pose=GORRO if T_GORRO <= T < T_GORRO + .45 else DORMIDO, blink=1 if who == "dm" else 0)
    if T_SIENTA <= T < T_SIENTA + .3: c["squash"] = .07 * math.sin((T - T_SIENTA) / .3 * math.pi)
    if T >= T_GORRO + .45:   # duerme: respira hondo
        c["head"] = [0, -12 + 4 * math.sin(T * 2.2), -8]; c["fija"] = 1
    if T >= T_PING: c["sacude"] = (T_PING, .15)        # ni se inmuta (un pelín)
    if T >= T_GOLPE: c["sacude"] = (T_GOLPE, .8)       # la patada le mueve, pero sigue dormido
    return c

def sargento(T):
    if T < T_SG0: return None
    if T < T_SG1:   # llega a zancadas desde el fondo de la bahía
        pos, d, mov = route([[4.6, 1.3], [2.6, 0.6], [1.35, 0.25]], T_SG0, T_SG1, T)
        c = dict(who="sg", foot=pos, face="k_rabia", lean=8, look=[-12, 8], head=[0, 10, 4])
        if mov: leg, pose, head = walk2(d, -1, H['sg'], 1.1); c.update(legIK=leg, pose=PUNOS, head=[head[0], head[1] + 10, head[2]])
        return c
    c = dict(who="sg", foot=[1.35, 0.25], face="k_rabia", pose=PUNOS, lean=-8, head=[0, -10, -6], look=[12, 10])
    if T < T_GOLPE: c["legIK"] = mix_leg(DE_PIE, PATADA_PREP, ss(T_PREP, T_GOLPE - .05, T)); return c
    if T < T_GOLPE + .35:
        c.update(legIK=PATADA, pose=SENALA_ABAJO, lean=10, head=[0, 16, 8], look=[12, 12]); c["foot"] = [1.2, 0.5]; return c
    c["legIK"] = mix_leg(PATADA, DE_PIE, ss(T_GOLPE + .35, T_GOLPE + .6, T))
    k = ss(T_GOLPE + .4, T_GOLPE + .75, T); c["foot"] = [1.2 + .1 * k, 0.5 - .4 * k]   # da un paso atrás: las cabezas no se tapan
    if T > 8.5:   # grita
        c.update(habla=1 if T < 11.3 else 0, lean=12 + 3 * math.sin(T * 6), head=[0, 18, 8], look=[14, 12],
                 pose=GRITA if (T < 9.7 or T > 10.6) else SENALA_ABAJO)
    return c

def fondo(T):
    out = []
    if T < T_PING + .15:
        out.append(dict(who="tl", foot=[6.0, 0.55], face="k_contento", pose=TAZA, look=[-10, 0], lean=-4))
    else:   # se agacha tapándose al oír la bala
        k = ss(T_PING + .15, T_PING + .45, T)
        out.append(dict(who="tl", foot=[6.0, 0.55], face="k_sorpresa", pose=CUBRE, legIK=mix_leg(DE_PIE, AGACHA, k), lean=10 * k, look=[-12, -6], fija=1))
    dig = math.sin(T * 3.2)
    out.append(dict(who="vd", foot=[4.5, 1.8], face="k_esfuerzo", pose=PALA(dig), lean=8 + 4 * dig, look=[-8, 6], fija=1))
    return out

def cuerda_poste(T, cam):
    # las vueltas de cuerda se dibujan aquí (el objeto del GLB se oculta) para que aparezcan una a una; solo la mitad que mira a la cámara
    p, l, fov = cam; P = POSTE
    fwd = [l[k] - p[k] for k in range(3)]; to = [P[k] - p[k] for k in range(3)]
    n = math.sqrt(sum(v * v for v in to)) * math.sqrt(sum(v * v for v in fwd))
    if fov < 12 or sum(a * b for a, b in zip(fwd, to)) / n < .55: return []
    a0 = math.atan2(p[2] - P[2], p[0] - P[0]); out = []
    nv = NV if T >= T_ANT else int((T - T_ATA0) / VUELTA) if T > T_ATA0 else 0
    r = CABO_R * (1 - .1 * ss(T_NUDO, T_NUDO + .08, T))          # el nudo se aprieta con el tirón
    for k in range(nv):
        y = CABO_Y + k * .04 * (1 - .15 * ss(T_NUDO, T_NUDO + .08, T))
        out.append(dict(t="cuerda", w=7, pts=[[P[0] + math.cos(a) * r, y, P[2] + math.sin(a) * r] for a in [a0 - math.pi / 2 + i * math.pi / 12 for i in range(13)]]))
    front = [P[0] + math.cos(a0) * r, CABO_Y + max(0, nv - 1) * .04, P[2] + math.sin(a0) * r]
    if T_ATA0 < T < T_ANT:   # el cabo da la vuelta: va del poste a su mano por delante o por detrás
        a = a0 + (T - T_ATA0) / VUELTA * 2 * math.pi; R = .32
        q = [P[0] + math.cos(a) * R, CABO_Y + nv * .04 + .02, P[2] + math.sin(a) * R]
        h = {"hand": "dm", "near": POSTE}
        pts = ([front, q, h] if math.cos(a - a0) > -.2 else [q, h])
        out.append(dict(t="cuerda", w=6, pts=pts))
    elif T_ANT <= T < 1.75:   # agarra el cabo y tira: tenso
        h = {"hand": "dm", "near": POSTE}
        out.append(dict(t="cuerda", w=6, pts=[front, h]))
    elif T >= 1.75:   # cabos atados al fusil
        out.append(dict(t="cuerda", w=5, pts=[front, [P[0] + .04, P[1] + .1, P[2] - .05]]))
    return out

def fx(T):
    cam = camera(T); f = []
    f += cuerda_poste(T, cam)
    for tt in T_TIRON:
        if 0 <= T - tt < .45: f.append(dict(t="polvo", p=[2.0, 2.62, -0.62], r=16 + 60 * (T - tt), col="230,215,180"))
        if 0 <= T - tt < .2: f.append(dict(t="temblor", p=[2.0, 2.62, -0.7], r=40))
    if T_ASOMA - .4 <= T < 5.95:
        if 0 <= T - T_DISP < .12: f.append(dict(t="disparo", p=[AG[0], AG[1] - .006, AG[2] + .25], r=70 + 260 * (T - T_DISP)))
        if T_DISP <= T: u = T - T_DISP; f.append(dict(t="humoD", p=[AG[0], AG[1], AG[2] + .3], ang=-1.9, r=22 + 30 * u, n=6, sp=.4 + u, rise=.4 + u))
    if 0 <= T - T_PING < .35: u = T - T_PING; f += [dict(t="chispa", p=[1.45, 2.05, 2.25], r=52 * (1 - u)), dict(t="polvo", p=[1.45, 2.05, 2.25], r=30 + 60 * u)]
    if T >= T_SG0 and T < 11.4:
        sg = sargento(T); y = 2.3
        if sg and (int(T * 3) % 2 == 0 or T > 8.4): f.append(dict(t="vapor", p=[sg["foot"][0], y, sg["foot"][1]], r=30 + 8 * math.sin(T * 9)))
    if 0 <= T - T_GOLPE < .3:
        u = T - T_GOLPE; f += [dict(t="polvo", p=[0.95, 0.3, 1.6], r=26 + 50 * u), dict(t="arco", p=[1.2, 0.9, 0.55], r=120, a0=-.6, a1=.9)]
    return f

def frame(T, fps):
    p, l, fov = camera(T)
    s = dict(t=round(T, 4), p=[round(v, 4) for v in p], l=[round(v, 4) for v in l], fov=round(fov, 3), mood="otono")
    narrow = fov < 12
    s["hide"] = ["cuerda"]   # «cuerda» oculta también «cuerdas_poste»: el gatillo aún no tiene cuerda (la ata en la frase 5) y las vueltas van en 2D
    if narrow:
        s["hide"] = ["fusil", "cuerdas_poste", "poste", "cuerda"]
        if T >= T_ASOMA - .3:
            s["show"] = ["ojo_canon"]; k = ss(T_ASOMA - .3, T_ASOMA + .2, T)
            s["offs"] = {"ojo_canon": [0, 0, round(.35 * (1 - k), 3)]}   # el cañón sale del agujerito
            if T >= T_DISP: rb = math.exp(-(T - T_DISP) * 12) * .12; s["offs"]["ojo_canon"][2] += round(rb, 3)   # retroceso
    for tt in T_TIRON:   # el fusil tiembla con los tirones
        if 0 <= T - tt < .3: e = math.exp(-(T - tt) * 14); s["offs"] = dict(s.get("offs", {}), fusil=[0, .015 * e * math.sin((T - tt) * 80), 0])
    # desenfoque de movimiento según lo rápido que gira/viaja la cámara (barridos de 4.15–4.75 y 5.75–6.55)
    p2, l2, f2 = camera(T + 1 / fps)
    def ang(a, b):
        da = [b[k] - a[k] for k in range(3)]; return da
    d1 = [l[k] - p[k] for k in range(3)]; d2 = [l2[k] - p2[k] for k in range(3)]
    n1, n2 = math.sqrt(sum(v * v for v in d1)), math.sqrt(sum(v * v for v in d2))
    cosv = max(-1, min(1, sum(a * b for a, b in zip(d1, d2)) / (n1 * n2))); w = math.degrees(math.acos(cosv)) * fps   # grados/s
    zoom = abs(math.log(f2 / fov)) * fps
    bl = min(.3, max(0, (w - 40) / 400) + max(0, (zoom - 1.2) / 10))
    if bl > .02: s["blur"] = round(bl, 3)
    s["chars"] = [life(c, T, i) for i, c in enumerate([dormilon(T), sargento(T)] + fondo(T)) if c]
    s["fx"] = fx(T)
    return s

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "frames"
    if mode == "frames":
        fps = float(sys.argv[2]) if len(sys.argv) > 2 else 30; n = int(TOT * fps)
        print(json.dumps([frame(i / fps, fps) for i in range(n)]))
    elif mode == "words":
        print(json.dumps([[a, b, w, ln] for a, b, w, ln in WORDS], ensure_ascii=False))
    elif mode == "key":   # 1 cada 0,5 s para revisar
        print(json.dumps([dict(frame(i * .5, 30), name=f"k{i:02d}") for i in range(int(TOT * 2))]))
