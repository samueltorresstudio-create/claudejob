"""88 · EL ARPISTA — VÍDEO v2 (tras la v1 RECHAZADA el 17-12-2026: «no me gusta nada»). Voz: audio/voz88_recortada.mp3 (64,9 s).
Qué cambia respecto a la v1 (cada punto es una queja del usuario):
 1. Carrera de verdad: los pies se colocan EN EL MUNDO (comp88 `runW`): el pie de apoyo queda clavado en el suelo, el cuerpo avanza lo mismo
    que la zancada, vuelo con bote, brazos y fusil acompasados con las piernas. Nada de alternar dos posturas.
 2. Los 25 disparos salen de la MANIVELA: una vuelta = 25 tiros. Cada atacante de la fila de delante es el blanco de SU cañón y cae cuando le
    llega SU bala (disparo + vuelo); trazadoras del cañón a él; todo en el mismo plano (tabla + fila).
 3. Sin teletransportes: el arpista está siempre sobre la pasarela de cajas detrás de la tabla y ANDA de un sitio a otro.
 4. Clavado en 3D: los cañones (obj3 `canon3`) saltan del cajón, entran en su hueco y él los clava con el MARTILLO en la mano (golpe → vibra).
    La tabla se va llenando. Luego los tuerce uno a uno (abanico) andando a lo largo de la tabla.
 5. Algo nuevo cada ≤ 2 s (lista MOMENTOS; `python3 video88.py huecos`).
 6. Cámara: 3 tramos (2 CORTES: capitán y «Verás»); dentro de cada tramo una curva Catmull-Rom continua y lenta, sin barridos ni desenfoques.
 7. Risa con cuerpo: se echan atrás, golpes cortos de hombros («ja-ja-ja» con pausas), mano a la barriga, uno le señala, otro toca un arpa.
 8. La manivela 3D (`manivela3`) gira de verdad y las manos del arpista siguen la bola (comp88 `reach`).
  python3 video88.py frames > WS/frames88.json · key N · rango A B · words · plan · huecos"""
import json, math, sys, os, copy, random, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()): import planos88 as Q
WORDS = json.load(open(os.path.join(HERE, '../audio/words88.json')))
FPS = 30
def tw(li, w, n=0, fin=False):
    xs = [x for x in WORDS if x[3] == li and w.lower() in x[2].lower()]; x = xs[n]; return x[1] if fin else x[0]
def t0(li): return min(x[0] for x in WORDS if x[3] == li)
def t1(li): return max(x[1] for x in WORDS if x[3] == li)
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(a, b, x): t = cl((x - a) / (b - a)) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def lin(a, b, x): return cl((x - a) / (b - a)) if b != a else float(x >= a)
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def add(a, b, k=1.): return [x + y * k for x, y in zip(a, b)]
def N(t, sd=0.): return .5 * math.sin(t * 1.7 + sd) + .3 * math.sin(t * 2.9 + sd * 1.3) + .2 * math.sin(t * 4.3 + sd * 2.1)
def stepf(keys, t):
    v = keys[0][1]
    for k, x in keys:
        if t >= k: v = x
    return v
AX, AY, AZ = Q.AX, Q.AY, Q.AZ
END = WORDS[-1][1]; TOT = 66.0
CUT1 = round(t0(5) - .06, 3)
CUT2 = round(tw(9, "Verás") - .05, 3)
CORTES = [CUT1, CUT2]

# ================= LA TABLA =================
SP = .09; BL = 1.35
def fan(i): return -.5 + 1.0 * i / 24
def p0(i): return [AX + (i - 12) * SP, AY, AZ + .4]
def dvec(a, tilt=0.): return [math.sin(a) * math.cos(tilt), math.sin(tilt), -math.cos(a) * math.cos(tilt)]
def muzzle(i, a=None): a = fan(i) if a is None else a; return add(p0(i), dvec(a), BL + .01)
def breech(i): return [p0(i)[0], AY + .02, p0(i)[2] + .17]
CAJON = [-0.6, 2 * Q.CJ, .35]                                           # cajón abierto encima de la pasarela, a la izquierda del arpista
def en_cajon(i): r, c = divmod(i, 5); return [CAJON[0] + .6, CAJON[1] + .06 + .055 * r, CAJON[2] - .16 + .08 * c]
TL = [.45 + .52 * i for i in range(6)] + [4.55 + (10.9 - 4.55) * k / 18 for k in range(19)]
TH = [x + .17 for x in TL]
T_MAN0, T_MAN1 = tw(0, "pone") - .05, tw(0, "manivela") + .45
T_PALM = tw(3, "Carga") + .02
TB = [T_PALM + .12 + .042 * i for i in range(25)]
T_TW0, T_TW1 = tw(3, "tuerce") - .1, tw(3, "lado") + .25
XA0, XA1 = p0(0)[0] - .3, 2.85
def x_tw(t): return XA0 + (XA1 - XA0) * lin(T_TW0, T_TW1, t)
TT = [T_TW0 + (T_TW1 - T_TW0) * ((p0(i)[0] - .3) - XA0) / (XA1 - XA0) + .02 for i in range(25)]
T_GOLPE = tw(1, "golpea") + .12
T_TIEMB = tw(11, "tiembla") - .25
T_GIRA = tw(13, "Gira"); T_RUGE = tw(13, "ruge")
TA0 = T_GIRA + .2; TA1 = T_RUGE - .1; TB1 = TA1 + 1.35
def theta(t):
    if t < TA0: return 0.
    if t < TA1: u = (t - TA0) / (TA1 - TA0); return .5 * math.pi * u ** 3.5
    w0 = 3.5 * .5 * math.pi / (TA1 - TA0); a = 2 * (2 * math.pi - w0 * (TB1 - TA1)) / (TB1 - TA1) ** 2
    if t < TB1: x = t - TA1; return .5 * math.pi + w0 * x + .5 * a * x * x
    w1 = w0 + a * (TB1 - TA1); x = min(t - TB1, w1 / 11.5); return 2.5 * math.pi + w1 * x - .5 * 11.5 * x * x
def t_theta(th):
    lo, hi = TA1, TB1 + .6
    for _ in range(50):
        m = (lo + hi) / 2
        if theta(m) < th: lo = m
        else: hi = m
    return (lo + hi) / 2
TF = [t_theta(.5 * math.pi + 2 * math.pi * (i + .3) / 25) for i in range(25)]
T_G0, T_G1 = TF[0], TF[-1]
T_OTRA = tw(15, "otra") + .15
def theta_total(t): return theta(t) + (.55 * math.pi * ss(T_OTRA, T_OTRA + 1.0, t) if t > T_OTRA else 0)
HUB = [3.45, 2.25, 0.02]; RCR = .32
def ball(th): return [HUB[0] + RCR * math.sin(th), HUB[1] - RCR * math.cos(th), HUB[2] + .33]

def canon_state(i, t):
    tl, th = TL[i], TH[i]; a = fan(i) * ss(TT[i] - .06, TT[i] + .04, t)
    if t < tl - .5: return None
    if t < tl:
        u = ss(tl - .5, tl, t); A = en_cajon(i); B = add(p0(i), [0, .18, 0])
        pos = mix(A, B, u); pos[1] += 1.1 * math.sin(math.pi * u)
        ang = (1 - u) * 5.5; d = [math.sin(ang) * .3, math.cos(ang) * .6 * (1 - u), -1]
        return dict(k="canon3", p=pos, d=d, spin=u * 3)
    if t < th:
        u = ss(tl, th, t); return dict(k="canon3", p=add(p0(i), [0, .18 * (1 - u), 0]), d=dvec(0, .05 * (1 - u)))
    def vib(tt, amp, f=38, k=7):
        x = t - tt; return amp * math.exp(-k * x) * math.sin(f * x) if x >= 0 else 0
    tilt = vib(th, .05) + vib(TT[i] + .02, .04, 44) + vib(T_GOLPE + .01 * i, .035, 31, 5)
    if T_TIEMB < t < T_TIEMB + 1.6: tilt += .008 * math.sin(t * 61 + i * 1.7) * math.sin(math.pi * (t - T_TIEMB) / 1.6)
    if T_GIRA < t < TF[i]: tilt += .006 * math.sin(t * 73 + i) * ss(T_GIRA, T_GIRA + .5, t)
    rec = 0.
    if t >= TF[i]: x = t - TF[i]; rec = .07 * math.exp(-9 * x) * min(1, x / .02); tilt += vib(TF[i], .03, 50)
    d = dvec(a, tilt); return dict(k="canon3", p=add(p0(i), d, -rec), d=d)

# ================= PASOS (pies en el mundo) =================
def gait(dist, Ls, st, lift, speed=1.):
    p = dist / (2 * Ls); out = {}; sp = cl(speed)
    for sd, off in (("L", 0.), ("R", .5)):
        u = (p + off) % 1
        if u < st: rel = Ls * st - 2 * Ls * st * (u / st); h = 0.
        else:
            v = (u - st) / (1 - st); e = v * v * (3 - 2 * v)
            rel = -Ls * st + 2 * Ls * st * e - .35 * Ls * math.sin(math.pi * v) * (1 if st < .5 else .2)
            h = lift * math.sin(math.pi * v) ** .8
        out[sd] = [round(rel * (.4 + .6 * sp), 3), round(h * sp, 3)]
    return out, p
def corre(c, pos, d, dist, v=3.6):
    c = dict(c); feet, p = gait(dist, .95, .34, .32, v / 3.6)
    ph = 2 * math.pi * p; air = .07 * max(0, math.cos(2 * ph)) ** 2
    c['foot'] = [round(pos[0], 3), round(pos[1], 3)]; c['air'] = round(air, 3)
    c['runW'] = dict(d=[round(d[0], 3), round(d[1], 3)], L=feet["L"], R=feet["R"])
    c['legIK'] = {"hip": [0, 26 + 22 * abs(math.sin(ph))], "kneeOut": .45}
    sw = math.sin(ph); pz = copy.deepcopy(c.get('pose') or Q.ASALTO)
    for s, sg in (("L", 1), ("R", -1)):
        if s in pz: pz[s]['d'] = [pz[s]['d'][0] + 30 * sw * sg, pz[s]['d'][1] - 26 * abs(sw) + 14 * sw * sg]
    if 'pr' in pz.get('R', {}): pz['R']['pr'] = pz['R']['pr'] + 7 * sw
    c['pose'] = pz; c['lean'] = 12 + 3 * math.cos(2 * ph); c['head'] = [0, 6 * abs(math.sin(ph)), 3 * sw]
    return c
def anda(c, x, z, y, dist, d=(1, 0), speed=1.):
    c = dict(c); feet, p = gait(dist, .32, .62, .11, speed)
    c['foot'] = [round(x, 3), y, round(z, 3)] if y is not None else [round(x, 3), round(z, 3)]
    c['runW'] = dict(d=list(d), L=feet["L"], R=feet["R"])
    ph = 2 * math.pi * p; c['legIK'] = dict(c.get('legIK') or {}, hip=[0, 18 + 12 * abs(math.sin(ph)) * cl(speed)], kneeOut=.4)
    c['lean'] = c.get('lean', 0) + 2 * math.sin(ph) * cl(speed); return c

# ================= CARAS con transición =================
def face_at(keys, t, morph=True):
    f0 = keys[0][1]; prev = f0; tc = -9
    for k, f in keys:
        if t >= k: prev, f0, tc = f0, f, k
    if morph and t - tc < .3 and prev != f0: return dict(face=f0, faceFrom=prev, faceU=round((t - tc) / .3, 3))
    return dict(face=f0)
def talking(t, a, b):
    if not (a <= t <= b): return 0
    on = [x for x in WORDS if x[0] - .02 <= t <= x[1]]
    return round(.35 + .6 * abs(math.sin(t * 13.5)), 2) if on else 0

# ================= PERSONAJES =================
YP = 2 * Q.CJ; ZP = .35
PASARELA = [o for x in (-1.04, -0.42, 0.6, 1.22, 1.84, 2.46, 3.08) for o in Q.cajas(x, 2, z=ZP, giro=0.)]
for k, o in enumerate(PASARELA): o['r'] = [0, .03 * math.sin(k * 2.3), 0]
XSG_BOX = 0.5; ZSG = .85
CAJA_SG = Q.cajas(XSG_BOX, 1, z=ZSG, giro=-.15)
XRIF = [4.5, 5.5, 6.5]
CAJAS_RIF = [o for x in XRIF for o in Q.cajas(x, 2, z=-.55, giro=.08)]
def MART(d, pr=0): return {"d": d, "hand": "fist", "prop": "martillo", "ps": .9, "pr": pr, "front": 1}

def ar_x(t):
    if t < TH[0]: return p0(0)[0] - .3
    if t < TH[-1] + .3:
        for i in range(24):
            if TH[i] <= t < TH[i + 1]: return p0(i)[0] - .3 + SP * ss(TH[i] + .08, TH[i + 1] - .05, t)
        return p0(24)[0] - .3
    xe = p0(24)[0] - .3
    if t < T_PALM - 1.7: return xe
    if t < T_PALM - .25: return xe + (XA0 - xe) * ss(T_PALM - 1.7, T_PALM - .3, t)
    if t < T_TW0: return XA0
    if t < T_TW1: return x_tw(t)
    return XA1
_AD = {}
def ar_dist(t):
    k = round(t * 30)
    if k not in _AD:
        prev = max([j for j in _AD if j < k], default=None)
        s0 = _AD[prev] if prev is not None else 0.; tp = prev / 30 if prev is not None else 0.
        n = max(1, int((t - tp) * 120)); xp = ar_x(tp)
        for j in range(1, n + 1):
            x = ar_x(tp + (t - tp) * j / n); s0 += abs(x - xp); xp = x
        _AD[k] = s0
    return _AD[k]

def arpista(t):
    x = ar_x(t); c = dict(who="ar", id="ar", lean=-3, look=[-10, -6])
    sp = abs(ar_x(t + .05) - ar_x(t - .05)) / .1
    c = anda(c, x, ZP, YP, ar_dist(t), (1, 0), cl(sp / .6))
    fk = [(0, "k_esfuerzo"), (TL[5] + .3, "k_chulo"), (TL[8], "k_esfuerzo"), (T_GOLPE + .4, "k_chulo"), (tw(1, "Cada"), "k_esfuerzo"),
          (tw(2, "levanta") - .2, "k_chulo"), (TH[-1] + .2, "k_contento"), (tw(2, "Que") - .3, "k_chulo"), (tw(3, "raro") - .2, "k_contento"),
          (T_PALM - .1, "k_esfuerzo"), (TB[-1] + .3, "k_chulo"), (T_TW0 + .4, "k_esfuerzo"), (T_TW1, "k_chulo"),
          (t0(10), "k_chulo"), (tw(11, "enemigo"), "k_sorpresa"), (tw(11, "arpista"), "k_esfuerzo"), (tw(12, "blanco"), "k_rabia"),
          (T_GIRA, "k_esfuerzo"), (T_G0 + .1, "k_rabia"), (T_G1 + .3, "k_chulo"), (t0(15) + .6, "k_contento"), (T_OTRA - .3, "k_chulo")]
    c.update(face_at(fk, t))
    if tw(2, "Que") <= t <= t1(2): c['talk'] = talking(t, tw(2, "Que"), t1(2))
    L = {"d": [120, -260], "hand": "fist", "front": 1}; R = MART([300, -380]); reach = {}
    if t < TH[-1] + .5:   # CLAVA: un martillazo por cañón
        i = min(24, max([k for k in range(25) if TL[k] - .5 <= t] or [0]))
        hit = TH[i]; bi = breech(i)
        if t <= hit: up = 1 - ss(hit - .32, hit, t)
        else: up = ss(0, .25, t - hit) * (.8 if i < 24 else 1)
        reach['R'] = add(bi, [-.22 + .05 * up, -.16 + .42 * up, .12 + .15 * up]); reach['L'] = add(p0(i), [-.3, -.25, .3])
        c['lean'] += 4 * (1 - up) - 2; c['head'] = [0, -6 * (1 - up), 4]
        if t > TH[-1] + .2: reach = {}; R = MART([260, -120]); L = {"d": [60, 300], "hand": "fist"}
    elif t < T_PALM + .5:   # vuelve al cajón y le da un manotazo → saltan las balas
        R = MART([200, 120], -40); L = {"d": [-40, 430], "hand": "fist"}
        if t > T_PALM - .35:
            u = ss(T_PALM - .35, T_PALM, t) - ss(T_PALM + .1, T_PALM + .45, t)
            reach['L'] = add(CAJON, [.62, .35 + .35 * (1 - u), 0])
        c['look'] = [-14, -4]
    elif t < T_TW0:
        k = lin(TB[0], TB[-1] + .3, t); c['look'] = [-16 + 30 * k, -8]; R = MART([200, 120], -40); L = {"d": [60, 320], "hand": "fist"}
    elif t < T_TW1 + .3:   # TUERCE: un toque de martillo a cada cañón al pasar
        i = max([k for k in range(25) if TT[k] - .08 <= t] or [0])
        up = .5 + .5 * math.cos(2 * math.pi * cl((t - TT[i] + .06) / .125))
        reach['R'] = add(breech(min(i + 1, 24)), [-.05 + .08 * math.sin(i), .05 + .22 * up, .1 + .12 * up])
        L = {"d": [180, -40], "hand": "fist", "front": 1}; c['head'] = [0, -4 * (1 - up), 0]
    else:   # en su puesto, junto a la manivela
        th = theta_total(t); b = ball(th)
        if t < CUT1:   # le saca brillo a la bola mientras se ríen de él
            R = MART([150, 300], -60); reach['L'] = add(b, [-.03 + .05 * math.sin(t * 7), .02 * math.cos(t * 7), .02])
            c['look'] = [-6 + 8 * ss(tw(4, "Oye"), tw(4, "Oye") + .4, t), -4]
        elif t < tw(11, "arpista") - .1:
            R = {"d": [80, 420], "hand": "fist"}; reach['L'] = add(b, [0, .03, 0])
            if tw(10, "giro") - .3 < t < tw(10, "giro") + .5: reach['L'] = add(b, [0, .03 + .06 * math.sin((t - tw(10, "giro")) * 18), 0])
        else:
            R = {"d": [200, -300], "hand": "fist", "front": 1}   # el martillo se quedó en la tabla: a la manivela va con las manos
            reach['R'] = add(b, [.02, .02, .03])
            if t > tw(12, "blanco") - .3 and t < T_G1 + .5: reach['L'] = add(b, [-.05, -.03, .03])
            if t > T_G1 + .5 and t < T_OTRA - .4: L = {"d": [220, -380], "hand": "fist"}
            if t >= T_OTRA - .4: reach['L'] = add(b, [-.05, -.03, .03])
        c['lean'] = -3 + (5 * math.sin(min(1, (t - T_GIRA) * 2) * 1.57) if T_GIRA < t < T_G1 + .3 else 0)
    c['pose'] = {"L": L, "R": R}
    if reach: c['reach'] = reach
    return c

def sargento(t):
    c = dict(who="sg", id="sg", look=[-14, 4])
    BRZ = {"L": {"d": [-20, 430], "hand": "fist"}, "R": {"d": [-20, 430], "hand": "fist"}}
    if t < CUT1:
        t_ar0, t_ar1 = t0(1) - .9, t0(1) + .3
        if t < t_ar0: return None
        if t < t_ar1:
            u = lin(t_ar0, t_ar1, t); x = -2.6 + (XSG_BOX + 2.6) * u
            c = anda(c, x, ZSG, None, (x + 2.6), (1, 0), 1.); c['pose'] = BRZ; c.update(face_at([(0, "k_rabia")], t)); return c
        hop = ss(t_ar1, t_ar1 + .3, t); y = Q.CJ * hop + .18 * math.sin(math.pi * hop); x = XSG_BOX
        tdown = tw(3, "raro") - .1
        if t > tdown:
            u = lin(tdown, tdown + .35, t); y = Q.CJ * (1 - u) + .12 * math.sin(math.pi * u); x = XSG_BOX - .25 * u
            if t > tdown + .35:
                w = t - tdown - .35; x = XSG_BOX - .25 - 1.5 * w
                if x < -4.0: return None
                c = anda(c, x, ZSG, None, 1.5 * w, (-1, 0), 1.); c.update(face_at([(0, "k_rabia")], t)); c['head'] = [0, 0, 10 * math.sin(t * 6)]; c['pose'] = BRZ
                return c
        c['foot'] = [round(x, 3), round(y, 3), ZSG]
        tg = T_GOLPE
        if t < tg - .3: pose = BRZ
        elif t < tg + .25:
            u = ss(tg - .3, tg, t); pose = {"L": {"d": [200, 100], "hand": "fist"}, "R": {"d": [300, -460], "hand": "fist", "front": 1}}
            c['reach'] = {"R": add([0.78, 2.5, -.15], [0, .45 * (1 - u), .2 * (1 - u)])}; c['lean'] = -6 + 14 * u
        elif t < t1(1):
            ph = t - tw(1, "Cada")
            pose = Q.PUNOS if (ph % 1.6) < .9 else {"L": {"d": [200, 220], "hand": "fist"}, "R": {"d": [470, -200], "hand": "fist"}}
            c['lean'] = 8 + 4 * math.sin(t * 2.2); c['head'] = [0, 10 + 4 * math.sin(t * 5), 6]
        else:
            pose = {"L": {"d": [-150, -40], "hand": "fist", "front": 1}, "R": {"d": [-150, -10], "hand": "fist", "front": 1}}
            c['lean'] = 4; c['head'] = [0, 0, -8 + 3 * math.sin(t * 3)]
        c['pose'] = pose
        c.update(face_at([(0, "k_rabia"), (t1(1) + .2, "k_esfuerzo"), (tw(2, "Que"), "k_sorpresa"), (tw(2, "corriendo") + .3, "k_rabia")], t))
        if tw(1, "Cada") <= t <= t1(1): c['talk'] = talking(t, tw(1, "Cada"), t1(1))
        return c
    if t < CUT2: return None
    xs = 2.2; tf = TF[0] + .05
    if t < tf:
        c['foot'] = [xs, YP, ZP]
        pose = {"L": {"d": [60, -300], "hand": "fist", "front": 1}, "R": {"d": [-40, 430], "hand": "fist"}}
        if t < tw(11, "Los"): pose = {"L": {"d": [-150, -40], "hand": "fist", "front": 1}, "R": {"d": [-150, -10], "hand": "fist", "front": 1}}
        if T_GIRA - .2 < t: pose = {"L": {"d": [300, -470], "hand": "fist"}, "R": {"d": [300, -470], "hand": "fist"}}
        c['pose'] = pose; c['head'] = [0, 3 * math.sin(t * 9) if t > T_TIEMB else 0, 6]
        c.update(face_at([(0, "k_rabia"), (tw(11, "enemigo"), "k_sorpresa"), (tw(12, "Espera"), "k_esfuerzo"), (T_GIRA, "k_sorpresa")], t))
        return c
    u = ss(tf, tf + .55, t); x = xs - .15 * u; z = ZP + .55 * u
    y = YP * (1 - u) + .45 * math.sin(math.pi * u)
    c['foot'] = [round(x, 3), round(max(0, y), 3), round(z, 3)]
    if t > tf + .08: c['skin'] = ['#9a948a', '#8a8278', '#7a7268', '#625a50']   # cara negra de humo
    c['noHat'] = t > tf + .05
    if u < 1:
        c['rot'] = -40 * math.sin(math.pi * u); c['pose'] = Q.VUELA; c['legIK'] = Q.TROPIEZO; c.update(face_at([(0, "k_sorpresa")], t, False)); return c
    c['legIK'] = Q.SENTADO; c['look'] = [-8, -10]
    w = t - (tf + .55); tsup = tw(15, "suplica") - .1
    if t < t0(15) + .9:
        c['pose'] = {"L": {"d": [200, 260], "hand": "fist"}, "R": {"d": [200, 260], "hand": "fist"}}; c['head'] = [0, 0, 10 * math.sin(w * 5) * math.exp(-w * .6)]
        c.update(face_at([(0, "k_sorpresa")], t))
    elif t < tsup:
        c['pose'] = {"L": {"d": [200, 260], "hand": "fist"}, "R": {"d": [40, -300], "hand": "fist", "front": 1}}; c['head'] = [0, 8 * abs(math.sin(t * 9)), 0]
        c.update(face_at([(0, "k_esfuerzo")], t))
    else:
        c['pose'] = {"L": {"d": [40, -200], "hand": "fist", "front": 1}, "R": {"d": [40, -200], "hand": "fist", "front": 1}}
        c['head'] = [0, 10, 8 + 4 * math.sin(t * 2)]; c['lean'] = 8 + 3 * math.sin(t * 3)
        c.update(face_at([(0, "k_sorpresa"), (tw(15, "toca"), "k_contento")], t)); c['talk'] = talking(t, tw(15, "Arpista"), t1(15))
    return c

def jaja(t, sd):
    """golpes de risa: ráfagas de ~0,5 s («ja-ja-ja») con pausas — nunca un seno continuo"""
    ph = (t + sd) % 1.15; env = ss(0, .08, ph) * (1 - ss(.45, .6, ph)); return env * (1 if int(ph * 9) % 2 == 0 else -.4)
def risas(t):
    if t < tw(3, "lado") or t > CUT1: return []
    ts = t0(4) - .3; out = []
    a = ss(ts, ts + .4, t); j = jaja(t, 0)
    gr = dict(who="gr", id="gr", foot=[-2.7, .1], lean=-10 * a + 3 * j, head=[0, -14 * a + 6 * j, -6], look=[12, -6])
    sl = (t * 1.6) % 1 < .25
    gr['pose'] = {"L": {"d": [-60, 250 + 14 * j], "hand": "fist", "front": 1}, "R": {"d": [140, 330 if sl else 250 + 12 * j], "hand": "fist"}}
    gr.update(face_at([(0, "k_chulo"), (ts, "k_contento")], t)); out.append(gr)
    bo = dict(who="bo", id="bo", foot=[-2.15, .72], look=[14, -4])
    if t < tw(4, "Oye") - .3:
        bo['pose'] = {"L": {"d": [-20, 420], "hand": "fist"}, "R": {"d": [470, -180], "hand": "fist"}}; bo['lean'] = -4 + 2 * jaja(t, .4)
    else:
        q = (t - tw(4, "Oye")) * 2 * math.pi * 2.6
        bo['pose'] = {"L": {"d": [140, -120 + 45 * math.sin(q)], "hand": "fist", "front": 1}, "R": {"d": [230, -60 + 45 * math.sin(q + 2.2)], "hand": "fist", "front": 1}}
        bo['lean'] = 6 + 3 * math.sin(q * .5); bo['head'] = [0, 6, 10]
    bo.update(face_at([(0, "k_contento"), (tw(4, "Oye") - .3, "k_chulo"), (tw(4, "algo"), "k_contento")], t))
    bo['talk'] = talking(t, tw(4, "Oye"), t1(4)); out.append(bo)
    a2 = ss(ts + .5, ts + .9, t); j2 = jaja(t, .55)
    fg = dict(who="fg", id="fg", foot=[-3.3, -.45], lean=-8 * a2 + 3 * j2 + 10 * ss(tw(4, "algo"), tw(4, "algo") + .4, t), head=[0, -10 * a2 + 5 * j2, 4], look=[12, -8])
    fg['pose'] = {"L": {"d": [40, 260 + 12 * j2], "hand": "fist", "front": 1}, "R": {"d": [470, -200 + 10 * j2], "hand": "fist"}}
    if t > tw(4, "algo"): fg['pose'] = {"L": {"d": [70, 340], "hand": "fist", "front": 1}, "R": {"d": [70, 340], "hand": "fist", "front": 1}}; fg['legIK'] = Q.LEG_RODILLAS
    fg.update(face_at([(0, "k_contento")], t)); out.append(fg)
    return out

def tfire_rif(t):
    if CUT1 <= t < CUT2: return [tw(6, "fusil") + .1, tw(6, "fusil") + .35, tw(6, "trinchera")]
    if t >= CUT2: return [tw(11, "fusiles") + .05, tw(11, "disparan") + .05, tw(11, "disparan") + .3]
    return []
def tiradores(t):
    tf = tfire_rif(t); out = []
    if not tf: return out
    for k, (w, x) in enumerate(zip(("bo", "fg", "gr"), XRIF)):
        c = dict(who=w, id="t" + w, foot=[x, YP, -.55], look=[-6, -10]); x0 = t - tf[k]
        pose = copy.deepcopy(Q.BAYONETA); lean = 6
        if x0 < 0: pose['R']['pr'] = 170 + 4 * N(t, k)
        elif x0 < .25: lean = 6 - 12 * math.exp(-x0 * 14)
        else:
            pose = copy.deepcopy(Q.RECARGA); pose['L']['d'] = [-40 + 60 * math.sin(x0 * 9), -40]
            if CUT1 <= t < CUT2 and x0 > .5: c['legIK'] = Q.AGACHA
        c['pose'] = pose; c['lean'] = lean; c.update(face_at([(0, "k_esfuerzo"), (tf[k], "k_rabia")], t)); out.append(c)
    return out

G09D = [dict(c, legIK=Q.AGACHA, pose=Q.ASALTO if k % 2 else Q.BAYONETA, face="k_chulo" if k % 3 else "k_rabia", lean=14) for k, c in enumerate(Q.enjambre(22, -74, -65, x0=-12, x1=14, seed=7, pref="c"))]
def capitan(t):
    if not (CUT1 <= t < CUT2): return []
    c = dict(who="ca", id="ca", foot=[1.0, Q.CAPY, -61.4], look=[-8, 8], H=1.9)
    PR = {"d": [-90, -560], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}
    PRb = {"d": [120, 300], "hand": "fist", "prop": "prismaticos", "ps": .9}
    TZ_lo = {"d": [-30, 300], "hand": "fist", "prop": "taza", "ps": .55}
    TZ_up = {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}
    keys = [(0, {"L": TZ_lo, "R": PR}), (tw(5, "capitán") + .3, {"L": TZ_lo, "R": PRb}), (tw(5, "café") - .2, {"L": TZ_up, "R": PRb}),
            (tw(5, "calculado") - .1, {"L": TZ_lo, "R": {"d": [40, -440], "hand": "fist"}}), (tw(6, "Cada") - .1, {"L": TZ_lo, "R": PR}),
            (tw(6, "cuando") - .1, {"L": TZ_lo, "R": {"d": [470, -160], "hand": "fist"}}), (tw(6, "correr") - .05, {"L": TZ_lo, "R": {"d": [330, -440], "hand": "fist"}}),
            (tw(7, "Es"), {"L": {"d": [60, 230], "hand": "fist", "front": 1, "prop": "taza", "ps": .55}, "R": {"d": [140, 300], "hand": "fist"}}),
            (tw(8, "cuenta"), {"L": TZ_up, "R": {"d": [40, 420], "hand": "fist"}})]
    c['pose'] = copy.deepcopy(stepf(keys, t))
    c.update(face_at([(0, "k_chulo"), (tw(5, "café") - .2, "k_contento"), (tw(5, "calculado"), "k_chulo"), (tw(6, "correr") - .2, "k_rabia"),
                      (tw(7, "Es"), "k_contento"), (tw(8, "Y"), "k_chulo")], t))
    if tw(7, "Es") <= t < tw(8, "Y"):
        j = jaja(t, 0); c['lean'] = -9 + 3 * j; c['head'] = [0, -12 + 6 * j, -6]
    else: c['lean'] = 2 * N(t, 3); c['head'] = [0, 0, 5 * N(t * .8, 1)]
    out = [c]
    for k, e in enumerate(G09D):
        e = dict(e); e['head'] = [0, 4 * math.sin(t * 1.3 + k), 6 * math.sin(t * .7 + k * 2)]
        if tw(6, "cuando") < t < tw(7, "Es"): e['lean'] = 14 + 6 * ss(tw(6, "cuando"), tw(6, "cuando") + .4, t)
        if tw(7, "Es") < t: e['face'] = "k_contento" if k % 2 else "k_chulo"
        out.append(e)
    return out

# ================= ATACANTES =================
VR = 3.5; FLY = 45.
random.seed(88)
CAIDA = Q.CAIDAS
FRONT = []
for i in range(25):
    a = fan(i); m = muzzle(i); D = 8.0 + random.uniform(-.8, .8) + abs(i - 12) * .04
    hit = add(m, dvec(a), D); th = TF[i] + (D + 1.3) / FLY
    FRONT.append(dict(i=i, a=a, hit=[hit[0], hit[2]], th=th, v=VR * random.uniform(.92, 1.08), ts=tw(11, "enemigo") - .1 + random.uniform(0, .5),
                      who=("e1", "e2", "e3")[i % 3], id=f"f{i}", pose=(Q.ASALTO, Q.BAYONETA, Q.ALTO)[(i * 2) % 3], cae=CAIDA[(i * 3 + i // 4) % 7], sd=random.random() * 6, D=D))
SECOND = []
for k in range(14):
    SECOND.append(dict(x=-4.5 + 11.5 * (k + random.random() * .6) / 14, z=AZ - 11.2 - random.uniform(0, 3.5), v=VR * random.uniform(.85, 1.0),
                       who=("e2", "e3", "e1")[k % 3], id=f"s{k}", pose=(Q.BAYONETA, Q.ALTO, Q.ASALTO)[k % 3], cae=CAIDA[(k * 5 + 2) % 7], sd=random.random() * 6, k=k))
T_CAE = t0(14)
for k, s in enumerate(sorted(SECOND, key=lambda s: s['x'])): s['tf'] = T_CAE + .05 + 1.9 * k / 13 + random.uniform(-.06, .06)
def stop_z(s): return AZ - 9.6 - (s['x'] % 1.3)
T_RUN = tw(11, "enemigo") - .1
def kepi(who, idd, n, x, pos):
    y = 1.9 + 4.0 * x - 4.9 * x * x
    return dict(hatOf=who, id="h" + idd, foot=[round(pos[0] + .6 * x, 3), round(pos[1] + .5 * x, 3)], air=round(max(.05, y), 3),
                rot=round((60 + n * 37 + 600 * x) % 360 if y > .1 else 85, 1), noCast=True)
def ataque(t):
    if t < tw(11, "Los") - .3: return []
    out = []
    for e in FRONT:
        dx, dz = math.sin(e['a']), -math.cos(e['a'])
        if t < e['th']:
            back = e['v'] * (e['th'] - t); pos = [e['hit'][0] + dx * back, e['hit'][1] + dz * back]
            c = dict(who=e['who'], id=e['id'], pose=e['pose'], look=[-6, 0])
            if t < e['ts']: c.update(foot=[round(pos[0], 3), round(pos[1], 3)], legIK=Q.AGACHA, lean=16, face="k_rabia")
            else:
                run = t - e['ts']; c = corre(c, pos, [-dx, -dz], 50 - back + e['sd'], e['v'])
                if run < .25: c['air'] = round(c['air'] + .25 * math.sin(math.pi * run / .25), 3)
                c.update(face_at([(0, "k_rabia"), (e['ts'] + .5 + (e['i'] % 3) * .3, ("k_rabia", "k_esfuerzo", "k_rabia")[e['i'] % 3]),
                                  (T_GIRA + .2, "k_sorpresa" if e['i'] % 2 else "k_rabia")], t, e['who'] != 'e3'))
            out.append(c)
        else:
            x = t - e['th']; u = ss(0, .45, x); cd = e['cae']; pos = [e['hit'][0] + dx * .9 * u, e['hit'][1] + dz * .9 * u]
            c = dict(who=e['who'], id=e['id'], foot=[round(pos[0], 3), round(pos[1], 3)], face="k_sorpresa", pose=cd['pose'], legIK=cd['legIK'],
                     rot=round(cd['rot'] * u, 1), lean=cd.get('lean', 0), air=round(cd.get('air', 0) * math.sin(math.pi * u) + .25 * math.sin(math.pi * min(1, x / .3)) * (1 - u), 3))
            if x > .15: c['noHat'] = True
            out.append(c)
            if .15 < x < 1.3 and e['i'] % 2 == 0: out.append(kepi(e['who'], e['id'], e['i'], x - .15, pos))
    for s in SECOND:
        if t < T_RUN + .3: continue
        zs = stop_z(s)
        if t < s['tf']:
            z = min(zs, s['z'] + s['v'] * (t - T_RUN - .3))
            c = corre(dict(who=s['who'], id=s['id'], pose=s['pose'], look=[-6, 0]), [s['x'], z], [0, 1], z - s['z'] + s['sd'], s['v'] if z < zs else .4)
            c['face'] = "k_sorpresa" if t > T_G0 + .3 else "k_rabia"
            out.append(c)
        else:
            x = t - s['tf']; u = ss(0, .5, x); cd = CAIDA[1] if s['k'] % 2 == 0 else s['cae']; z = zs + .7 * u
            c = dict(who=s['who'], id=s['id'], foot=[s['x'], round(z, 3)], face="k_sorpresa", pose=cd['pose'], legIK=cd['legIK'], rot=round(cd['rot'] * u, 1),
                     lean=cd.get('lean', 0), air=round(.2 * math.sin(math.pi * u), 3))
            if x > .15: c['noHat'] = True
            out.append(c)
            if .15 < x < 1.3 and s['k'] % 2: out.append(kepi(s['who'], s['id'], s['k'], x - .15, [s['x'], z]))
    return out

# ================= OBJETOS 3D =================
HIDE = Q.HIDE + ["arpa_canones", "arpa_manivela"]
def objetos(t):
    o3 = [dict(k="cajon3", p=CAJON, r=[0, math.pi / 2, 0])]
    for i in range(25):
        if t < TL[i] - .5: o3.append(dict(k="canon3", p=en_cajon(i), d=[-1, 0, 0], spin=i))
    for i in range(25):
        s = canon_state(i, t)
        if s: o3.append(s)
    if t >= T_MAN0:
        u = ss(T_MAN0, T_MAN1, t)
        o3.append(dict(k="manivela3", p=add(HUB, [0, 0, .5 * (1 - u)]), r=[0, 0, 0], a=round(-6 * math.pi * (1 - u) + theta_total(t), 4)))
    for i in range(25):
        if TB[i] <= t < TB[i] + .34:
            u = (t - TB[i]) / .34; pos = mix(add(CAJON, [.3, .3, 0]), breech(i), u); pos[1] += .7 * math.sin(math.pi * u)
            o3.append(dict(k="bala", p=pos, r=[u * 9, 0, 1.57 - u * 2]))
    return o3 + PASARELA + CAJA_SG + CAJAS_RIF

# ================= FX =================
def efectos(t):
    fx = []
    for i in range(25):
        if 0 <= t - TH[i] < .12: fx += [dict(t="chispa", p=breech(i), r=30), dict(t="vibra", p=add(p0(i), [0, .1, -.4]), r=24)]
        if 0 <= t - TL[i] < .1: fx.append(dict(t="polvo", p=add(p0(i), [0, -.05, -.2]), r=22, col="230,215,180"))
        if 0 <= t - TT[i] < .1: fx.append(dict(t="chispa", p=add(breech(i), [0, .05, 0]), r=18))
        if 0 <= t - TB[i] - .34 < .08: fx.append(dict(t="brillo", p=breech(i), r=16))
    if T_MAN0 < t < T_MAN1: fx.append(dict(t="arco", p=HUB, r=70, a0=t * 9, a1=t * 9 + 2.2, a=.8))
    if 0 <= t - T_GOLPE < .4: fx += [dict(t="polvo", p=[0.8, 2.45, -.2], r=40, col="200,185,150"), dict(t="chispa", p=[0.78, 2.5, -.15], r=34)]
    if tw(2, "Pero") < t < tw(3, "raro"): fx.append(dict(t="vapor", p=[XSG_BOX, Q.CJ + 2.0, ZSG], r=34 + 6 * math.sin(t * 3)))
    if 0 <= t - T_PALM < .25: fx.append(dict(t="polvo", p=add(CAJON, [.6, .3, 0]), r=30, col="235,220,180"))
    for k, tf in enumerate(tfire_rif(t)):
        x = t - tf; mz = [XRIF[k] - .2, 2.55, -1.05]
        if 0 <= x < .09: fx += [dict(t="brillo", p=mz, r=46), dict(t="chispa", p=mz, r=36)]
        if 0 <= x < 1.6: fx.append(dict(t="humoD", p=mz, ang=-1.7, r=26 + 18 * x, n=4, sp=.3 + .3 * x, rise=.5))
    if T_TIEMB < t < T_TIEMB + 1.6:
        for k in range(5):
            ph = (t * 3 + k * .37) % 1; fx.append(dict(t="polvo", p=[.6 + .8 * k, 2.25 + .15 * ph, -1.0], r=16 + 10 * ph, col="215,195,150"))
    if T_GIRA < t < TF[0]: fx += [dict(t="temblor", p=[AX, AY, AZ], r=60), dict(t="polvo", p=[AX - 1.0, AY - .15, AZ + .3], r=22, col="220,205,170")]
    if tw(11, "arpista") < t < T_GIRA: fx.append(dict(t="gota", p=[ar_x(t) + .12, YP + 1.62 - .22 * ((t * .9) % 1), ZP + .1], r=16))
    for e in FRONT:
        tf = TF[e['i']]; x = t - tf; fl = e['th'] - tf
        if -.01 <= x < fl + .03:
            m = muzzle(e['i']); h = [e['hit'][0], 1.15, e['hit'][1]]; u = cl(x / fl)
            fx.append(dict(t="traz", a3=mix(m, h, u), b3=mix(m, h, max(0, u - .55)), w=10, al=1))
        if 0 <= t - e['th'] < .14: fx.append(dict(t="chispa", p=[e['hit'][0], 1.2, e['hit'][1]], r=60))
    for s in SECOND:
        if 0 <= t - s['tf'] < .3: fx.append(dict(t="polvo", p=[s['x'], .2, stop_z(s) + .6], r=40, col="200,180,140"))
    if T_G1 < t and t >= CUT2: fx.append(dict(t="humoD", p=[AX, AY + .1, AZ - 1.0], ang=-1.6, r=46, n=6, sp=.4, rise=.5))
    tc = t0(15) + 1.4
    if tc < t < tc + 1.2: fx.append(dict(t="humoD", p=[2.0, 1.0, .95], ang=-1.4, r=22 + 14 * (t - tc), n=4, sp=.3, rise=.6))
    return fx

def fogonazos(t):
    """fogonazos 3D de cada cañón con SU reloj (piezas de planos88.fogon)"""
    o3 = []; fx = []
    for i in range(25):
        x = t - TF[i]
        if x < 0 or x > 1.6: continue
        a = int(x * 25); d = dvec(fan(i)); m = muzzle(i)
        at = lambda k: [m[0] + d[0] * k, m[1] + (.03 * k * k if k > .5 else 0), m[2] + d[2] * k]
        if a <= 3: o3.append(dict(k="fogon3", p=at(.02), d=d, spin=i * 1.3, s=[1.3, .8, .45, .2][a]))
        if a == 0: fx += [dict(t="brillo", p=at(.15), r=58), dict(t="aro3", p=at(.32), n=d, r=.16, w=6)]
        if 1 <= a <= 8: o3.append(dict(k="anillo3", p=at(.25 + .16 * a), d=d, s=.5 + .2 * a, o=max(.2, .85 - .08 * a)))
        if a >= 2: o3.append(dict(k="humo3", p=[at(.3)[0], AY + .12 + .05 * a, at(.3)[2]], s=.25 + .04 * min(a, 14), o=max(.15, .7 - .03 * a)))
        if 1 <= a <= 8: br = add(p0(i), d, -.2); o3.append(dict(k="casq", p=[br[0] + .3 * x, br[1] + .1 + 1.8 * x - 4.9 * x * x, br[2] + .9 * x], r=[a * 1.1, i, a * .7]))
    last = max([i for i in range(25) if TF[i] <= t] or [-1]); fl = 0; fp = None
    if last >= 0 and t - TF[last] < .08: fl = 4.0 * (1 - (t - TF[last]) / .08); fp = muzzle(last)
    return o3, fx, fl, fp

# ================= CÁMARA: 3 tramos, curva continua en cada uno =================
CX, CZ = Q.CX, Q.CZ
CY = Q.CAPY
KA = [
    (0.0, [1.9, 5.0, 3.0], [0.8, 2.4, -0.6], 46),
    (2.4, [2.1, 5.0, 3.1], [1.0, 2.4, -0.6], 46),
    (4.3, [4.0, 5.2, 4.2], [2.2, 2.2, -0.4], 52),
    (5.8, [3.0, 5.0, 3.9], [1.3, 2.2, -0.4], 50),
    (7.4, [2.6, 5.0, 3.7], [1.3, 2.2, -0.4], 50),
    (9.4, [2.6, 5.0, 3.6], [1.5, 2.2, -0.4], 50),
    (11.4, [3.2, 5.0, 3.0], [2.2, 2.4, -0.6], 46),
    (13.4, [3.1, 5.0, 3.1], [2.1, 2.4, -0.6], 46),
    (15.4, [0.9, 4.5, 5.2], [0.7, 2.1, -0.5], 46),
    (17.6, [1.5, 4.5, 5.2], [1.5, 2.2, -0.6], 46),
    (19.6, [2.6, 4.3, 4.8], [2.3, 2.1, -0.4], 44),
    (20.9, [-0.6, 4.6, 2.6], [-0.8, 1.5, 0.1], 48),
    (22.2, [-7.2, 1.9, 0.6], [-0.5, 1.5, 0.0], 44),
    (24.4, [-6.9, 1.9, 0.6], [-0.4, 1.5, 0.0], 42),
]
KB = [
    (CUT1, [-2.0, CY + 1.2, -53.0], [1.1, CY + 1.15, -62], 24),
    (26.6, [-1.2, CY + 1.25, -54.2], [1.1, CY + 1.1, -62], 22),
    (28.4, [-2.5, CY + 1.6, -55.0], [1.0, CY + 1.1, -61.5], 28),
    (29.6, [1.4, CY + 1.8, -60.6], [5.0, 2.6, -0.5], 9),
    (31.0, [1.4, CY + 1.8, -60.6], [5.4, 2.55, -0.5], 5.5),
    (32.2, [-1.0, CY + 1.5, -55.5], [1.1, CY + 1.0, -61.5], 30),
    (34.4, [-0.6, CY + 1.6, -52.5], [1.0, CY + 1.0, -60], 30),
    (CUT2, [-0.4, CY + 1.25, -54.6], [1.0, CY + 1.15, -62], 22),
]
KC = [
    (CUT2, [CX + .05, 1.05, CZ + 1.0], [CX + .2, 2.2, CZ - 2.2], 50),
    (41.9, [CX + .12, 1.08, CZ + .95], [CX + .25, 2.2, CZ - 2.2], 50),
    (43.2, [0.4, 4.2, 3.6], [1.6, 2.4, -1.4], 44),
    (45.0, [2.4, 4.2, 4.2], [2.8, 2.2, -0.5], 42),
    (46.6, [4.8, 4.5, 5.4], [5.3, 2.1, -0.8], 50),
    (48.2, [3.6, 4.6, 2.6], [2.4, 2.0, -26.0], 46),
    (49.6, [2.6, 4.6, 3.2], [2.2, 2.4, -8.0], 50),
    (50.9, [3.4, 4.1, 3.9], [2.6, 2.3, -2.0], 40),
    (52.4, [3.3, 4.3, 3.6], [2.4, 2.5, -4.0], 36),
    (53.6, [3.0, 4.5, 3.0], [2.2, 2.9, -6.5], 22),
    (54.9, [3.6, 4.1, 3.8], [3.0, 2.1, -1.5], 38),
    (56.2, [2.9, 4.5, 3.7], [2.2, 1.9, -8.0], 60),
    (57.7, [2.8, 4.6, 3.9], [2.2, 1.8, -8.0], 62),
    (59.4, [3.2, 10.5, 8.0], [2.0, 0.8, -11.5], 64),
    (60.6, [-0.8, 5.0, 1.3], [2.0, 1.0, 0.6], 54),
    (61.8, [-3.0, 1.8, 0.95], [2.2, 1.0, 0.8], 44),
    (64.0, [-2.8, 1.75, 0.95], [2.2, 1.1, 0.75], 42),
    (66.0, [-2.7, 1.75, 0.95], [2.25, 1.15, 0.75], 41),
]
def catmull(keys, t):
    """Hermite con tangentes Catmull-Rom NO uniformes en el tiempo: velocidad continua, sin frenar en cada punto"""
    ts = [k[0] for k in keys]
    if t <= ts[0]: i, u = 0, 0.
    elif t >= ts[-1]: i, u = len(keys) - 2, 1.
    else: i = max(j for j in range(len(ts) - 1) if ts[j] <= t); u = (t - ts[i]) / (ts[i + 1] - ts[i])
    V = lambda k: list(k[1]) + list(k[2]) + [k[3]]
    b, c = V(keys[i]), V(keys[i + 1]); tb, tc = ts[i], ts[i + 1]
    if i > 0: a, ta = V(keys[i - 1]), ts[i - 1]
    else: a, ta = [2 * x - y for x, y in zip(b, c)], tb - (tc - tb)
    if i + 2 < len(keys): d, td = V(keys[i + 2]), ts[i + 2]
    else: d, td = [2 * x - y for x, y in zip(c, b)], tc + (tc - tb)
    m1 = [(c[q] - a[q]) / (tc - ta) for q in range(7)]; m2 = [(d[q] - b[q]) / (td - tb) for q in range(7)]
    h = tc - tb; u2, u3 = u * u, u * u * u
    h00, h10, h01, h11 = 2 * u3 - 3 * u2 + 1, u3 - 2 * u2 + u, -2 * u3 + 3 * u2, u3 - u2
    r = [h00 * b[q] + h10 * h * m1[q] + h01 * c[q] + h11 * h * m2[q] for q in range(7)]
    return r[0:3], r[3:6], r[6]
SH = [(T_GOLPE, .04), (T_TIEMB, .03), (T_TIEMB + .5, .03), (T_TIEMB + 1.0, .025), (TF[0] + .05, .04)] + [(TF[i], .02) for i in range(0, 25, 2)]
def camara(t):
    keys = KA if t < CUT1 else KB if t < CUT2 else KC
    p, l, f = catmull(keys, t)
    sd = 0 if t < CUT1 else 5 if t < CUT2 else 9; hh = .012 if f > 15 else .002
    p = [p[0] + hh * N(t * .6, sd), p[1] + hh * N(t * .5, sd + 1), p[2] + hh * N(t * .4, sd + 2)]
    a = sum(amp * math.exp(-(t - tt) * 7) for tt, amp in SH if 0 <= t - tt < .6)
    if t >= CUT2 and TF[0] <= t <= TF[-1] + .2: a += .012
    if a:
        dx = a * math.sin(t * 31 + 1); dy = a * math.cos(t * 23); p = [p[0] + dx, p[1] + dy, p[2]]; l = [l[0] + dx * .5, l[1] + dy * .5, l[2]]
    return p, l, f

def life(c, t, k):
    if c.get('hatOf'): return c
    c = dict(c); sd = (sum(map(ord, c.get('id', c['who']))) % 17) * .7 + k
    if abs(c.get('rot', 0)) < 30 and 'runW' not in c:
        c['lean'] = c.get('lean', 0) + 1.4 * N(t * .7, sd); hd = list(c.get('head') or [0, 0, 0]); hd[2] += 3 * N(t * .6, sd + 3); c['head'] = hd
    if c.get('look'):
        sac = math.floor((t + sd) / 1.4); c['look'] = [c['look'][0] + 3 * math.sin(sac * 12.99 + sd), c['look'][1] + 2 * math.sin(sac * 78.2 + sd)]
    return c

def state(t):
    p, l, f = camara(t)
    s = dict(name="v2", p=p, l=l, fov=f, hide=list(HIDE), t=t); chars = []; o3 = []; fx = []
    if t < CUT1:
        chars = [arpista(t)] + [c for c in [sargento(t)] if c] + risas(t); o3 = objetos(t); fx = efectos(t)
        if t < TH[-1] + .2: s['hide'].append("arpa_cuerdas")
    elif t < CUT2:
        chars = capitan(t) + tiradores(t); o3 = objetos(t); fx = efectos(t)
    else:
        if t < 43.0:
            a = 1 - ss(41.95, 42.6, t); k = -5 + 30 * ss(tw(9, "pasar"), tw(9, "dientes", fin=True), t)
            if a > 0: fx.append(dict(t="peineD", k=round(k, 2), z=1 + .12 * lin(CUT2, 42.6, t), a=round(a * ss(CUT2, CUT2 + .25, t), 3)))
            o3 += [Q.CAJA] + Q.ATREZO; s['flash'], s['flashP'] = 1.6 * a, [CX + .35, 1.5, CZ + .7]
        chars += [arpista(t)] + [c for c in [sargento(t)] if c] + tiradores(t) + ataque(t)
        o3 += objetos(t); fx += efectos(t)
        fo, ff, fl, fp = fogonazos(t); o3 += fo; fx += ff
        if fl: s['flash'], s['flashP'] = fl, fp
        if tw(10, "veinticinco") - .1 < t < tw(10, "dientes") + .6:
            k = lin(tw(10, "veinticinco") - .1, tw(10, "dientes") + .6, t) * 26 - .5
            fx += [dict(t="brillo", p=muzzle(i), r=26 * max(0, 1 - abs(i - k) / 1.5)) for i in range(25) if abs(i - k) < 1.5]
    s['chars'] = [life(c, t, k) for k, c in enumerate(chars)]; s['obj3'] = o3; s['fx'] = fx; s['t_'] = round(t, 3)
    return s

MOMENTOS = sorted([0, *TL[:6], T_MAN0, T_MAN1, t0(1) - .9, T_GOLPE, tw(1, "Cada"), tw(1, "montando"), *TL[6::3], tw(2, "levanta"), TH[-1], tw(2, "Que"),
    tw(3, "raro"), T_PALM, TB[12], T_TW0, TT[8], TT[16], T_TW1, t0(4) - .3, tw(4, "Oye"), tw(4, "algo"), 22.0,
    CUT1, tw(5, "capitán") + .3, tw(5, "café") - .2, tw(5, "calculado"), 29.0, tw(6, "fusil") + .1, tw(6, "trinchera"), tw(6, "cuando"), tw(6, "correr"),
    tw(7, "Es"), tw(7, "fácil"), tw(8, "cuenta"), 36.0,
    CUT2, tw(9, "pasar"), 39.3, 40.6, 41.95, 43.2, tw(10, "veinticinco"), tw(10, "giro"), tw(11, "fusiles"), T_RUN, T_TIEMB, tw(11, "arpista"),
    51.6, tw(12, "verles"), tw(12, "blanco"), T_GIRA, TA0, T_G0, TF[12], T_G1, T_CAE, 59.0, t0(15), t0(15) + 1.4, tw(15, "suplica"), tw(15, "Arpista"), T_OTRA, TOT])

if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'plan'
    if m == 'plan':
        print('TOT', TOT, 'cortes', CORTES); print('clavado TL', [round(x, 2) for x in TL]); print('tiros', round(T_G0, 2), '→', round(T_G1, 2))
        print('caídas fila 1', [round(e['th'], 2) for e in FRONT]); print('dominó', round(min(s['tf'] for s in SECOND), 2), round(max(s['tf'] for s in SECOND), 2))
    elif m == 'huecos':
        g = [(b - a, a) for a, b in zip(MOMENTOS, MOMENTOS[1:])]; print('hueco máximo %.2f s en %.2f' % max(g)); print([f'{a:.1f}+{d:.1f}' for d, a in g if d > 2.0])
    elif m in ('frames', 'key', 'rango', 'lista'):
        if m == 'frames': ts = [k / FPS for k in range(int(TOT * FPS))]
        elif m == 'key': st = 1 / float(sys.argv[2] if len(sys.argv) > 2 else 2); ts = [k * st for k in range(int(TOT / st))]
        elif m == 'lista': ts = [float(x) for x in sys.argv[2].split(',')]
        else: a, b = float(sys.argv[2]), float(sys.argv[3]); ts = [k / FPS for k in range(int(round(a * FPS)), int(round(b * FPS)))]
        out = []
        for t in ts: s = state(t); s['idx'] = round(t * FPS); out.append(s)
        json.dump(out, sys.stdout, separators=(',', ':'))
    elif m == 'words': json.dump(WORDS, sys.stdout, ensure_ascii=False)
