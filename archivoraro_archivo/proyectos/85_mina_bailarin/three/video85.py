"""85 · «El bailarín» — VÍDEO COMPLETO SIN VOZ NI SUBTÍTULOS (13-12-2026).
Reglas del usuario: una cámara que viaja (vuelos con barrido, sin cortes) salvo 2 cortes (entrar y salir de la báscula del baño),
61–70 s, nadie quieto (capa «vivo»), movimiento copiado del vídeo del pincho (cuerpos inclinados, cabezas ladeadas, todos miran
a lo que pasa, el oficial casi se cae de la escotilla de la risa), manos = bolas de tinta, solo caras aprobadas.
Tiempos PROVISIONALES (3,3 palabras/s) hasta el MP3: con DURS="d1,…,d16" se resincroniza todo.
  python3 video85.py plan              → tiempos
  python3 video85.py full 30 > f.json  → todos los fotogramas      python3 video85.py key > k.json → 1 cada 0,5 s (revisión)"""
import json, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import efecto85 as EF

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

# ---------------- GUION v5 (17 frases; 14-12: más corto al principio, frase 16 nueva con varios tanques) ----------------
TXT = [
 "Este soldado salta con los dos pies encima de una mina antitanque.",
 "Su sargento le pega un grito: «¿Tú sabes lo que tienes debajo de las botas?»",
 "Pero él ni le mira. Solo dice: «Yo no peso lo suficiente»… y salta a la siguiente.",
 "Desde ese día, la compañía entera le llama «el bailarín».",
 "«¡Eh, bailarín! ¿Hoy toca bachata o flamenco?»",
 "Y cada mañana salta por el campo de minas… delante del enemigo.",
 "Al otro lado, el comandante de los tanques le ve con prismáticos… y se parte de risa.",
 "«¿Esas son sus minas? ¡Si están todas rotas!»",
 "Manda a sus soldados por delante. Pisan una. Nada. Pisan otra. Nada.",
 "Así que se sube a su tanque, veinte toneladas, y avanza por el mismo camino.",
 "Verás: una mina antitanque no explota con cualquiera.",
 "Es como la báscula del baño: con una pluma, la aguja ni se mueve.",
 "Necesita algo que pese de verdad… como un tanque.",
 "La cadena pisa la primera mina… y ¡BUM!",
 "El comandante sale por la escotilla tosiendo, con la gorra echando humo.",
 "Y el sargento que tanto le gritaba… se sube a la mina de al lado y salta con él.",
 "Desde entonces, cada tanque que lo intenta… ¡BUM! Y los nuestros ni se levantan de la silla."]   # v5: tanques que revientan uno a uno
WPS = 3.3
D = [max(2.0, round(len(x.split()) / WPS + .35, 2)) for x in TXT]
D[0] += .3; D[13] += .5; D[15] += .6; D[16] += .8      # gancho, BUM y remate respiran un poco más
if os.environ.get("DURS"):
    D = [float(x) for x in os.environ["DURS"].split(",")]; assert len(D) == 17
NL = len(TXT)
T0 = [sum(D[:i]) for i in range(NL)]; TOT = sum(D)
CUTS = {11, 13}                              # empieza con corte: la báscula (11) y la vuelta al campo (13)

# ---------------- el tanque ----------------
X_MINE = MINES[8][0]                         # la mina que revienta (11,5 ; 1,25): la primera que pisa la oruga
CONTACT = 1.75                               # de la torreta a la parte delantera de la oruga que apoya
T_BOOM = T0[13] + 1.75                       # «…y ¡BUM!»
if os.environ.get("BOOM1"): T_BOOM = float(os.environ["BOOM1"])   # con voz: el instante real de «¡BUM!» (frase 14)
V, ACC = 1.25, 1.5
def dist_at(u): return 0 if u <= 0 else V * (u * u / (2 * ACC) if u < ACC else u - ACC / 2)
T_GO = T0[9] + .4                            # «Y el comandante avanza…»
X0_GO = X_MINE + CONTACT + dist_at(T_BOOM - T_GO)
def tank_sc(T):
    if T < T0[6] - 1: return {"x0": 70, "v": 0, "dir": -1}
    if T < T0[8]: return {"x0": 56, "v": 0, "dir": -1}
    if T < T_GO: return {"x0": X0_GO, "v": 0, "dir": -1, "dy": .015 * abs(math.sin(T * 41)) * ss(T_GO - .7, T_GO - .2, T), "tilt": .01 * math.sin(T * 37) * ss(T_GO - .7, T_GO - .2, T)}
    if T < T_BOOM: return {"x0": X0_GO, "v": V, "t0": T_GO, "acc": ACC, "dir": -1}
    a = T - T_BOOM; xb = X_MINE + CONTACT      # v16: el tanque entero salta 2,6 m con el morro arriba, cae de golpe, rebota y se queda torcido
    u = min(1, a / T_AIRE); dy = 2.6 * 4 * u * (1 - u) ** 1.0 if a < T_AIRE else .22 * math.exp(-5 * (a - T_AIRE)) * abs(math.sin((a - T_AIRE) * 11))
    k = math.sin(math.pi * min(1, u * 1.02)); post = max(0, a - T_AIRE)
    return {"x0": xb, "v": 0, "dir": -1, "dy": dy, "tilt": -.42 * k * (a < T_AIRE) - .035 * ss(T_AIRE - .1, T_AIRE, a) + .07 * math.exp(-4 * post) * math.sin(post * 15) * (post > 0),
            "roll": -.20 * k * (a < T_AIRE) + .03 * ss(T_AIRE - .1, T_AIRE, a)}
T_AIRE = 1.18
# --- v4 (13-12-2026, el usuario: «el tanque grande hazlo mejor, más animado, mira los vídeos»): como en la referencia @segmentzero,
# la torreta vigila y luego apunta al bailarín, el cañón cabecea con inercia, faros encendidos, el tanque se mece con la risa y los
# golpes del comandante, acelerón con humo negro y morro levantado, arena de las cadenas, y en el BUM la torreta salta y el cañón cae.
D6_ORIG = 6.41
def tau6(T):   # (v8, con voz) tiempo interno de las frases 7–8 con la frase 7 comprimida a su duración real: las mismas acciones, sin saltos en T0[7]
    k = D6_ORIG / D[6]
    return (T - T0[6]) * k if T < T0[7] else D6_ORIG + (T - T0[7])
def tank_anim(T, s):
    s = dict(s); tau = tau6(T); tur = 0.0; gun = 0.0; dy = s.get("dy", 0); tilt = s.get("tilt", 0); rec = 0.0
    s["faro"] = 1.0
    if T < T0[8]:
        tur = .22 * math.sin(tau * .55) - .1                       # la torreta vigila despacio de un lado a otro
        gun = .035 * math.sin(tau * .8 + 1)
        if 2.3 < tau < 4.2: x = tau - 2.3; sw = math.sin(x * 9); dy += .006 * abs(sw); tilt += .004 * sw      # se mece con la risa
        if 4.2 < tau < 4.9: x = (tau - 4.2) / .7; dy -= .02 * math.sin(math.pi * x)                       # se escurre dentro: el tanque se hunde
        if 4.9 < tau and T < T0[7]: x = tau - 4.9; h = abs(math.sin(x * 7)) ** 8; dy += .012 * h; tilt -= .008 * h; gun += .03 * h   # golpes en la torreta
        if T >= T0[7]:
            x = T - T0[7]
            if 1.7 < x < 3.3: b = abs(math.sin((x - 1.7) * 6)) ** 3; dy -= .018 * b; tilt += .005 * b                       # sus botes hunden la suspensión
        s["exk"] = .35
    elif T < T_GO:
        tur = -.1 + .1 * ss(T0[8], T0[8] + 1.5, T); gun = .02 * math.sin(T * 1.3)
        s["exk"] = .35 + 2.6 * ss(T_GO - .8, T_GO - .3, T)                                       # acelera en parado: humo negro
        k = ss(T_GO - .8, T_GO - .3, T); tilt += .012 * k; gun += .05 * k
    elif T < T_BOOM:
        u = T - T_GO; d = dist_at(u)
        tur = .0 + .12 * ss(.5, 2.5, u) * math.sin(u * .4)                                         # la torreta apunta al frente con calma
        gun = .03 * math.sin(d * 2.3 - .8) + .02 * math.sin(d * 4.7) - .04 * math.exp(-u * 2) * math.sin(u * 9)   # cabecea con los baches
        tilt += .045 * math.sin(math.pi * min(1, u / 1.1)) * (1 if u < 1.1 else 0) + .012 * math.sin(d * 2.3) + .006 * math.sin(d * 5.1 + 1)
        dy += .02 * abs(math.sin(d * 2.3))
        s["exk"] = 2.2 * math.exp(-u * .8) + .8
        s["sand"] = min(1, u / 1.0)
    else:
        a = T - T_BOOM
        j = 4 * 1.5 * (a / 1.30) * (1 - a / 1.30) if a < 1.30 else .10 * math.exp(-5 * (a - 1.3)) * abs(math.sin((a - 1.3) * 12))   # la torreta se despega y cae torcida
        s["turY"] = j; tur = .75 * math.sin(math.pi * min(1, a / 1.3)) + .30 * ss(0, 1.3, a); gun = -.16 * ss(1.1, 1.35, a) + .30 * math.sin(math.pi * min(1, a / 1.3)) + .06 * math.exp(-2.5 * max(0, a - 1.3)) * math.sin(a * 18)
        s["faro"] = max(0, 1 - a * 3) + (.6 if 1.2 < a < 1.3 or 1.5 < a < 1.55 else 0)          # los faros se apagan… y parpadean
        s["exk"] = .0
    s["tur"] = round(tur, 4); s["gun"] = round(gun, 4); s["dy"] = round(dy, 4); s["tilt"] = round(tilt, 4)
    return s
def tank_x(T):
    s = tank_sc(T)
    return s["x0"] - (dist_at(T - s.get("t0", 0)) if s["v"] else 0)

# ---------------- personajes por frase · v2 «A CADA RATO PASA ALGO DISTINTO» (13-12-2026) ----------------
# El usuario: «es muy soso, añade más animaciones, que no se repitan; en los vídeos que te pasé a cada rato pasa algo distinto».
# Lista de momentos (2–4 por frase, ninguno igual): ver movimiento85.md · «v2 momentos».
BL0, BL1, BL2, BL3 = MINES[0], MINES[1], MINES[2], MINES[3]
SX = [-9.15, 4.35]; SK = [-5.25, -.25]; GD = [-5.62, .73]; LETRERO = [-6.47, 1.22]   # v16: el grupo cabe grande en el encuadre vertical (antes a 3–6 m unos de otros)
HH = {"bl": 1.94, "sx": 1.84, "sk": 1.82, "gd": 1.74, "ce": 1.82, "ea": 1.86, "eb": 1.78, "co": 1.76, "ca": 1.78, "cb": 1.78, "cn": 1.8, "rd": 1.82}
HATK = 1.19                                   # la gorra (pivote) está a 1,19·H sobre los pies
FX = []                                       # efectos fijos [tipo, x, y|None, z, t0, escala, dir, dy]
def fx(*a): FX.append(list(a))

# --- saltos variados (nunca el mismo dos veces seguidas): (t0, dur, tipo, altura)
def salto_seq(c, T, seq, idle="rodillas"):
    c = dict(c)
    for (t0, dur, kind, amp) in seq:
        if t0 - .18 <= T < t0:   # anticipación: se agacha y echa los brazos atrás
            x = (T - t0 + .18) / .18; c["legIK"] = {"hip": [0, 110 * math.sin(math.pi * x * .5)], "L": [-30, 0], "R": [30, 0], "kneeOut": .6}; c["squash"] = .07 * x
            c["pose"] = P2([200, 300], [200, 300]); c["lean"] = c.get("lean", 0) + 6 * x; return c
        if t0 <= T < t0 + dur:
            u = (T - t0) / dur; s = math.sin(math.pi * u); c["air"] = amp * s; c["squash"] = -.05 * s
            if kind == "normal": c["legIK"] = mix_leg(JUMP_LAND, JUMP_AIR, s); c["pose"] = P2([300, -470 + 60 * s], [300, -470 + 60 * s])
            elif kind == "encogido": c["legIK"] = {"hip": [0, -20], "L": [-30, -260 * s], "R": [30, -260 * s], "kneeOut": .9}; c["pose"] = P2([200, -60], [200, -60])
            elif kind == "estrella": c["legIK"] = {"hip": [0, -10], "L": [-200 * s, -40 * s], "R": [200 * s, -40 * s], "kneeOut": .1}; c["pose"] = P2([420, -330], [420, -330])
            elif kind == "spagat": c["legIK"] = {"hip": [0, -10], "L": [-300 * s, -150 * s], "R": [300 * s, -150 * s], "kneeOut": .05}; c["pose"] = P2([440, -120], [440, -120])
            elif kind == "giro": c["legIK"] = mix_leg(JUMP_LAND, JUMP_AIR, s); c["pose"] = P2([150, -480], [150, -480]); c["flip"] = (int(u * 4) % 2 == 1) != bool(c.get("flip"))
            return c
        if t0 + dur <= T < t0 + dur + .35:   # caída: aplastamiento y rodillas
            x = (T - t0 - dur) / .35; c["squash"] = .1 * math.exp(-x * 4) * math.cos(x * 8); c["legIK"] = {"hip": [0, 90 * (1 - x)], "L": [-30, 0], "R": [30, 0], "kneeOut": .6}
            c["pose"] = P2([360, -200 - 200 * x], [360, -200 - 200 * x]); return c
    c["legIK"] = {"hip": [0, 20 + 15 * math.sin(T * 6)], "L": [-28, 0], "R": [28, 0], "kneeOut": .45}
    return c
def landings(seq, pos, sc=1.0):
    for (t0, dur, kind, amp) in seq: fx("polvo", pos[0], None, pos[1], round(t0 + dur, 3), sc * (1.3 if amp > .6 else 1.0))
def puntillas(c, T, t0, dur=1.4):   # se queda a la pata coja como una bailarina (brazos abiertos, pierna atrás)
    x = (T - t0) / dur; k = ss(0, .2, x) * (1 - ss(.85, 1, x)); c = dict(c)
    c["legIK"] = {"hip": [0, 10], "L": [-10, 0], "R": [mix(28, 200, k), mix(0, -260, k)], "kneeOut": .2}; c["pose"] = P2([mix(300, 470, k), mix(-470, -60, k)], [mix(300, 470, k), mix(-470, -60, k)])
    c["lean"] = c.get("lean", 0) - 12 * k; c["head"] = [0, -10 * k, -10 * k]; return c
def piruleta(c, T, t0, dur=.8, vueltas=3):   # pirueta: se da la vuelta varias veces (cambia de lado), puntillas
    x = (T - t0) / dur; c = dict(c); c["flip"] = (int(x * vueltas * 2) % 2 == 1) != bool(c.get("flip")); c["squash"] = -.04
    c["legIK"] = {"hip": [0, -15], "L": [-10, 0], "R": [60, -200], "kneeOut": .7}; c["pose"] = P2([200, -500], [200, -500]); return c
def tumbado(c, t, t0, t1, lado=-1, sube=.4):   # v6 (el usuario: «se tira al suelo y está muy raro»): ya no gira como una tabla;
    # se cae DE CULO al suelo partiéndose de risa: piernas abiertas hacia delante, se mece hacia atrás, patalea y se agarra la barriga; se levanta en t1
    k = ss(t0, t0 + .28, t) * (1 - ss(t1, t1 + sube, t)); c = dict(c)
    if k <= 0: return c
    a = t - t0; bote = .1 * math.exp(-a * 7) * abs(math.sin(a * 18)) if a > .28 else 0
    w = math.sin(t * 12); rock = math.sin(t * 5.5)
    c["legIK"] = {"hip": [0, (300 - 180 * bote) * k], "L": [-430 * k, (-60 - 260 * max(0, w)) * k], "R": [430 * k, (-60 - 260 * max(0, -w)) * k], "kneeOut": .8, "rotL": -35 * k, "rotR": 35 * k, "fijo": 1}   # pies fuera del cuerpo para que se vean las piernas
    c["lean"] = c.get("lean", 0) * (1 - k) + (-13 + 11 * rock) * k; c["head"] = [0, (-16 + 8 * rock) * k, 6 * rock * k]
    slap = max(0, math.sin(t * 9))
    c["pose"] = P2([170, 300], [170, 300]) if int(t * 1.6) % 2 == 0 else P2([330, 420 - 60 * slap], [330, 420 - 60 * slap])   # se agarra la barriga / palmadas en el suelo
    c["risa"] = 1; c.pop("rot", None); return c
def carcajada(c, t, t0, t1, sd=0):   # v7 (el usuario: «q es ese movimiento de risa, no es nada realista»): carcajada DE PIE, como una persona real:
    # arranque echando la cabeza atrás, luego se dobla con las manos en las rodillas y los hombros temblando (rápido y pequeño),
    # cada ~1,3 s se endereza a medias y se da una palmada en el muslo; balanceo lento de lado a lado; termina recuperando el aire
    k = ss(t0, t0 + .22, t) * (1 - ss(t1, t1 + .35, t)); c = dict(c)
    if k <= 0: return c
    a = t - t0; sh = math.sin(t * 17 + sd); sway = math.sin(t * 2.6 + sd)
    burst = 1 - ss(.25, .6, a)                                   # primer golpe de risa: cabeza atrás
    cyc = ((a - .6) % 1.3) / 1.3 if a > .6 else 0; slap = math.sin(math.pi * min(1, cyc / .28)) if cyc < .28 else 0
    dob = (1 - burst) * (1 - .5 * slap)                          # cuánto se dobla
    c["legIK"] = {"hip": [10 * sway * k, (40 + 95 * dob + 8 * abs(sh)) * k], "L": [-25 * k, 0], "R": [25 * k, 0], "kneeOut": .55, "rotL": -8 * k, "rotR": 8 * k, "fijo": 1}
    c["squash"] = (.05 * dob + .025 * abs(sh)) * k
    c["lean"] = c.get("lean", 0) * (1 - k) + (5 * sway + 2 * sh) * k
    c["head"] = [6 * sway * k, ((-22 * burst) + 26 * dob + 6 * sh) * k, 5 * sway * k]
    knees = [120, 300 + 14 * sh]; belly = [260, 140]
    L = [knees[j] * dob + belly[j] * burst for j in (0, 1)] if dob + burst > 0 else belly
    R = [L[0] + (330 - L[0]) * slap * .0 + 40 * slap, L[1] - 160 * slap]
    c["pose"] = P2([round(L[0], 1), round(L[1], 1)], [round(R[0], 1), round(R[1], 1)])
    c["risa"] = 1; c["face"] = "k_contento"; c.pop("rot", None); return c
def gorra(who, base, T, t0, dur, dx=0, dz=0, up=1.0, spin=540, fin=None, hatch_up=None, did=None):
    """gorra/casco que sale volando: vuelve a la cabeza (fin=None) o cae al suelo (fin='suelo'). Devuelve el objeto o None."""
    u = (T - t0) / dur
    if u < 0: return None
    H = HH[who]; land = .05 if fin == "suelo" else H * HATK
    if u >= 1 and fin != "suelo": return None
    u = min(u, 1); arc = 4 * up * u * (1 - u); dy = H * HATK + (land - H * HATK) * u + arc
    o = dict(who=who, id=did or (who + "_gorra"), hatOf=who, rot=(spin * u if fin != "suelo" else spin * u + (0 if u < 1 else 0)), noCast=True)
    if hatch_up is not None: o.update(foot="hatch", up=hatch_up - dy, off=[dx * u, dz * u])
    else: o.update(foot=[base[0] + dx * u, base[1] + dz * u], dy=dy)
    if fin == "suelo" and u >= 1: o["rot"] = 90 + spin * 0
    return o
def gorra_viva(T, t0, dur): return t0 <= T < t0 + dur

# ===== frases 1–6: el bailarín, el sargento, el sij y el gordito =====
R0 = T0[0]; T_CAIDA = R0 + .32; SEQ0 = [(R0 + 1.62, .92, "giro", .60)]; T_CLIC = R0 + 2.54   # v17: 2 golpes: cae del cielo y salta otra vez MÁS fuerte; en «mina» la cámara está pegada a ella   # v5: 3 saltos (antes 5: «repetitivo»)
R1 = T0[1]; SEQ1 = []
R5 = T0[5]; SEQ5 = []
# v18 (el usuario: «la respuesta de que pesa poco se da muy al principio»): ahora dice «Tranquilo, sargento… a mí no me hace nada»
T_TRQ = T0[2] + 2.43; T_NAD = T0[2] + 4.10; T_SIG = T0[2] + 5.22; T_CULO = T_SIG + .15   # «tranquilo» · «a mí» · salto en «y salta» · el sargento se cae de culo
PISOT = [T_NAD + k * .34 for k in range(3)]                     # tres pisotones seguidos encima de la mina, aposta
for _t in PISOT: fx("polvo", MINES[1][0], None, MINES[1][1], round(_t + .27, 3), .8)
landings(SEQ1, BL0); landings(SEQ5, BL3)
fx("polvo", BL1[0], None, BL1[1], round(T0[2] + 1.6, 3), 1.2); fx("polvo", BL2[0], None, BL2[1], round(T_SIG + .6, 3), 1.2); fx("polvo", BL3[0], None, BL3[1], round(T0[5] + 1.7, 3), 1.2)
fx("vapor", SX[0], None, SX[1], round(T0[1] + 1.6, 3), 3.5, 1, HH["sx"] * HATK + .25); fx("vapor", SX[0], None, SX[1], round(T0[1] + 3.5, 3), 3.8, 1, HH["sx"] * HATK + .25)
fx("vapor", SX[0], None, SX[1], round(T0[3] + 1.6, 3), 3.5, 1, HH["sx"] * HATK + .25)
fx("polvo", SX[0], None, SX[1] - .1, round(T_CULO + .3, 3), .9)            # el sargento se cae de culo
fx("brillo", 56.4, None, .2, round(min(T0[5] + 3.9, T0[6] - .75), 3), 5.0, 1, 3.9)            # destello de los prismáticos enemigos a lo lejos
def PISA(T): return sum(math.exp(-(T - t) * 3) * abs(math.cos((T - t) * 16)) if T >= t else 0 for t in (T_CAIDA, T_CLIC))
def huyen(T):   # v17: los dos compañeros gritan, se tiran atrás y salen corriendo: así se entiende el peligro
    q = T - R0; o = []
    for who, a, b, t0, t1, sd in (("gd", G0A, [-2.6, -3.2], .95, 2.5, 0), ("sk", S0A, [-3.4, -4.6], 1.15, 3.1, 2)):
        c = dict(who=who, id=who, foot=list(a), face="k_sorpresa", look=[8 if who == "sk" else -8, 4], fija=1)
        if q < .32: c.update(pose=P2([420, -200 - 200 * q / .32], [420, -200 - 200 * q / .32]), lean=(8 if who == "gd" else -8) * q / .32)
        elif q < t0:   # del golpe saltan del susto
            x = (q - .32) / .45; c.update(air=.42 * math.sin(math.pi * min(1, x)), pose=P2([330, -470 + 40 * math.sin(T * 26)], [330, -470 - 40 * math.sin(T * 26)]), lean=(9 if who == "gd" else -9), legIK={"hip": [0, 0], "L": [-70, -120 * math.sin(math.pi * min(1, x))], "R": [70, -120 * math.sin(math.pi * min(1, x))], "kneeOut": .8})
        else:
            c = walker(dict(who=who, id=who, face="k_sorpresa", look=[10, 0]), a, b, R0 + t0, R0 + t1, T, HH[who]); c.update(pose=P2([260, -470 + 70 * math.sin(T * 22 + sd)], [260, -470 - 70 * math.sin(T * 22 + sd)]), lean=8)
        o.append(c)
    return o
G0A = [-7.12, 2.05]; S0A = [-8.75, 2.82]
def ours(T):
    out = huyen(T) if T < T0[1] + .1 else []; tau1 = T - T0[1]; tau2 = T - T0[2]; tau3 = T - T0[3]; tau4 = T - T0[4]; tau5 = T - T0[5]
    # --- el bailarín
    bl = dict(who="bl", id="bl", dy=MINA, foot=list(BL0), look=[-6, -4])
    if T < T0[1]:
        bl = salto_seq(bl, T, SEQ0); bl["face"] = faces(T, [(0, "k_contento"), (2.9, "k_chulo")])
        if T < T_CAIDA:   # v16 GANCHO: cae del cielo con los dos pies encima de la mina
            u = (T - R0) / .32; f = math.sin(T * 40); bl.update(air=.50 * (1 - u ** 1.9) if u < 1 else 0, squash=-.10, face="k_contento", legIK={"hip": [0, -20], "L": [-26, -170 * (1 - u)], "R": [26, -170 * (1 - u)], "kneeOut": .75, "fijo": 1}, pose=P2([300 + 40 * f, -470], [300 - 40 * f, -470]), fija=1)
        elif T < T_CAIDA + .55:
            x = (T - T_CAIDA) / .55; bl.update(squash=.20 * math.exp(-x * 4) * math.cos(x * 10), legIK={"hip": [0, 190 * (1 - x) ** 2], "L": [-26, 0], "R": [26, 0], "kneeOut": .9}, pose=P2([mix(440, 300, x), mix(60, -300, x)], [mix(440, 300, x), mix(60, -300, x)]), face="k_contento" if x > .3 else "k_sorpresa")
        if T >= R0 + 2.95: k = ss(2.95, 3.2, T - R0); bl.update(pose=JARRAS, face="k_chulo", lean=-6 * k, head=[0, -10 * k, -8 * k], look=[0, -6])
        if "legIK" in bl: j = dict(bl["legIK"]); w = 34 * (1 - ss(3.0, 3.3, T - R0)); j["L"] = [j["L"][0] + w, j["L"][1]]; j["R"] = [j["R"][0] - w, j["R"][1]]; bl["legIK"] = j   # los dos pies juntos, encima de la tapa
        bl["dy"] = MINA - .05 * PISA(T)   # la tapa de la mina se hunde con él encima
        if False and 3.3 < T - R0 <= 4.45: k = ss(3.3, 3.6, T - R0); bl.update(pose=JARRAS, face="k_chulo", lean=-6 * k, head=[0, -10 * k, -8 * k], look=[0, -6])   # se planta en jarras, chulo
        if T > R0 + 4.45: bl.update(pose=P2([240, 260], [240, 260]), face="k_chulo", look=[0, 14], head=[0, 12, 8], lean=6)   # «…con los dos pies»: se señala los pies
    elif T < T0[2]:
        if tau1 < 1.0: bl.update(face="k_chulo", look=[16, -8], head=[0, -14, -12], lean=-6, pose=JARRAS)   # ni caso
        elif tau1 < 2.5: bl = puntillas(bl, T, R1 + 1.0, 1.5); bl["face"] = "k_chulo"; bl["look"] = [16, -6]          # ni caso: a la pata coja, nariz arriba
        elif tau1 < 3.4: bl = piruleta(bl, T, R1 + 2.6, .8, 3); bl["face"] = "k_contento"
        else:   # se sienta encima de la mina como en un taburete, cruzado de brazos (v5: menos saltos)
            k = ss(3.4, 3.9, tau1); bl.update(face="k_chulo", legIK={"hip": [0, 330 * k], "L": [-130 * k, 0], "R": [130 * k, 0], "kneeOut": 1.0}, pose=P2([mix(-10, 160, k), mix(470, 330, k)], [mix(-10, 160, k), mix(470, 330, k)]), lean=-4 * k, look=[16, -6], head=[0, -10 * k, -8 * k])
    elif T < T0[3]:
        if tau2 < 1.0: k = 1 - ss(.0, .55, tau2); bl.update(face="k_chulo", look=[16, -8], head=[0, -14, -12], lean=-6, pose=P2([-40, 280], [-40, 280], l={"out": "out"}, r={"out": "out"}), legIK={"hip": [0, 330 * k], "L": [-130 * k, 0], "R": [130 * k, 0], "kneeOut": 1.0})   # se levanta despacio, en jarras, ni le mira
        elif tau2 < 1.6: bl = salto_a(dict(bl, face="k_contento"), BL0, BL1, T0[2] + 1.0, .6, T, .6); bl["legIK"] = {"hip": [0, -10], "L": [-280 * math.sin(math.pi * (tau2 - 1) / .6), -140], "R": [280 * math.sin(math.pi * (tau2 - 1) / .6), -140], "kneeOut": .05}
        elif T < T_TRQ: bl = dict(bl, foot=list(BL1), face="k_chulo", pose=P2([440, -300], [440, -300]), lean=-8, legIK={"hip": [0, 30], "L": [-60, 0], "R": [60, 0], "kneeOut": .4})   # ¡tachán!
        elif T < T_NAD:   # «Tranquilo, sargento»: le calma con la mano, abajo y arriba
            k = ss(0, .22, T - T_TRQ); w = math.sin((T - T_TRQ) * 9); bl = dict(bl, foot=list(BL1), face="k_chulo", habla=1, pose=P2([mix(440, 470, k), mix(-300, -120 + 110 * w, k)], [mix(440, -40, k), mix(-300, 280, k)], r={"out": "out"}), lean=mix(-8, -5, k), head=[-6 * k, 5 * w * k, -6 * k], look=[-14, 6], legIK={"hip": [0, 30 * (1 - k)], "L": [-60, 0], "R": [60, 0], "kneeOut": .4})
        elif T < PISOT[-1] + .34:   # «a mí no me hace nada»: pisotea la mina aposta
            x = ((T - T_NAD) % .34) / .34; u = min(1, x / .8); air = .34 * math.sin(math.pi * u); q = max(0, (x - .8) / .2)
            bl = dict(bl, foot=list(BL1), face="k_contento", habla=1, air=air, squash=-.05 * math.sin(math.pi * u) + .10 * math.sin(math.pi * q), legIK={"hip": [0, 40 * math.sin(math.pi * q)], "L": [-30, -150 * math.sin(math.pi * u)], "R": [30, -150 * math.sin(math.pi * u)], "kneeOut": .8}, pose=P2([330, mix(-160, -400, math.sin(math.pi * u))], [330, mix(-160, -400, math.sin(math.pi * u))]), look=[-8, 10], dy=MINA - .05 * math.sin(math.pi * q))
        elif T < T_SIG: bl = dict(bl, foot=list(BL1), face="k_chulo", look=[14, 0], pose=JARRAS, lean=5, legIK={"hip": [0, 60 * ss(-.12, 0, T - T_SIG)], "L": [-40, 0], "R": [40, 0], "kneeOut": .5})
        elif T < T_SIG + .6: bl = salto_a(dict(bl, face="k_contento"), BL1, BL2, T_SIG, .6, T, .5); x = (T - T_SIG) / .6; bl["legIK"] = {"hip": [0, -20], "L": [-30, -240 * math.sin(math.pi * x)], "R": [30, -240 * math.sin(math.pi * x)], "kneeOut": .9}
        elif T < T_SIG + 1.4: bl = puntillas(dict(bl, foot=list(BL2)), T, T_SIG + .6, .8); bl["face"] = "k_chulo"
        else: bl = baile(dict(bl, foot=list(BL2), face="k_contento"), T)
    elif T < T0[5] + 1.0:
        bl = baile(dict(bl, foot=list(BL2), face=faces(T, [(0, "k_contento"), (T0[3] + 1.2, "k_chulo"), (T0[4], "k_contento")])), T)
        if 1.6 < tau3 < 2.7 and T < T0[4]:   # reverencia a la compañía
            k = ss(1.6, 1.9, tau3) * (1 - ss(2.4, 2.7, tau3)); bl.update(lean=16 * k, head=[0, 22 * k, 6 * k], pose=P2([mix(280, 380, k), mix(-460, 160, k)], [mix(280, -20, k), mix(-460, 440, k)]), face="k_chulo")
        if T0[4] + .6 < T < T0[4] + 1.5: bl = piruleta(bl, T, T0[4] + .6, .9, 4); bl["face"] = "k_contento"
    elif T < T0[5] + 1.7: bl = salto_a(dict(bl, face="k_contento"), BL2, BL3, T0[5] + 1.0, .7, T); bl["flip"] = (T - T0[5] - 1.0) > .35
    else:
        bl = dict(bl, foot=list(BL3))
        if tau5 < 2.2: bl.update(face="k_contento", look=[16, -4], pose=P2([-10, 470], [470, -300 + 120 * math.sin(T * 10)]), lean=-5)   # saluda al enemigo
        elif tau5 < 3.6:   # reverencia de bailarín al enemigo (v5: en vez de más saltos)
            k = ss(2.2, 2.6, tau5) * (1 - ss(3.2, 3.6, tau5)); bl.update(face="k_chulo", lean=24 * k, head=[0, 26 * k, 4], look=[16, 6], pose=P2([mix(-10, 300, k), mix(470, -300, k)], [mix(-10, 200, k), mix(470, 250, k)]), legIK={"hip": [0, 40 * k], "L": [-30, 0], "R": [120 * k, -20 * k], "kneeOut": .5})
        else: bl = baile(dict(bl, face="k_chulo", look=[12, -2]), T, 1); bl["pose"] = P2([-40, 280], [420, -420 + 80 * math.sin(T * 8)], l={"out": "out"})   # salsa: mano en la cadera
    out.append(bl)
    # --- el sargento: llega corriendo, frena, grita (vapor), se le cae el quepis, se cae de culo, se levanta furioso
    sx = dict(who="sx", id="sx", foot=list(SX), look=[14, 0])
    if T < T0[1] - .1:
        sx = walker(dict(sx, face="k_sorpresa"), [-14.6, 6.4], SX, R0 + 1.75, T0[1] - .12, T, 1.84) if T >= R0 + 1.75 else dict(sx, foot=[-14.6, 6.4], face="k_sorpresa")
        if R0 + 1.75 <= T < T0[1] - .12: sx.update(lean=6, face="k_rabia", pose=P2([160, 160 + 90 * math.sin(T * 9)], [160, 160 - 90 * math.sin(T * 9)]))   # corre (v2: menos inclinado, el usuario: «se mueve raro»)
    elif T < T0[2]:
        t = tau1 + .1; jab = .5 + .5 * math.sin(t * 5)   # v2: puño que se agita suave (antes golpes secos de 8 rad/s + balanceo de ±6°)
        if t < .4: sx.update(face="k_sorpresa", lean=-6 * (1 - ease(t / .4)), legIK={"hip": [0, 60], "L": [-80, 0], "R": [60, 0], "kneeOut": .5}, pose=P2([300, -100], [300, -100]))   # frena derrapando
        else: sx.update(face=faces(t, [(0, "k_rabia"), (2.0, "k_sorpresa"), (3.0, "k_rabia")]), habla=1, lean=3 + 1.5 * jab, head=[0, 6 + 4 * jab, 4], pose=P2([-40, 380], [430 + 40 * jab, -220 - 50 * jab]))
        if 2.0 <= t < 2.95: sx["noHat"] = True; sx["pose"] = P2([200, -440], [200, -440])
    elif T < T0[3]:
        k = spring(tau2 / .4)
        if tau2 < 1.6: sx.update(face="k_sorpresa", lean=-10 * k, legIK={"hip": [0, 90 * k], "L": [-40, 0], "R": [40, 0], "kneeOut": .7}, pose=P2([300, -440], [300, -440]), head=[0, -16 * k, -8])
        elif tau2 < 2.4: sx.update(face="k_sorpresa", air=.3 * math.sin(math.pi * min(1, (tau2 - 1.6) / .45)), pose=P2([420, -380], [420, -380]))   # bote del susto
        elif T < T_NAD: sx.update(face="k_sorpresa", lean=-6, head=[0, -8, -6], pose=P2([300, -440 + 30 * math.sin(T * 9)], [300, -440 - 30 * math.sin(T * 9)]), legIK={"hip": [0, 60], "L": [-40, 0], "R": [40, 0], "kneeOut": .7})   # manos a la cabeza
        elif T < T_CULO:   # a cada pisotón, bote del susto
            x = ((T - T_NAD - .27) % .34) / .34 if T > T_NAD + .27 and T < PISOT[-1] + .6 else 0; sx.update(face="k_sorpresa", air=.13 * math.sin(math.pi * x), lean=-9, head=[0, -12, -8], pose=P2([420, -380], [420, -380]), legIK={"hip": [0, 70 * (1 - math.sin(math.pi * x))], "L": [-40, 0], "R": [40, 0], "kneeOut": .7})
        else: sx = tumbado(dict(sx, face="k_sorpresa"), T, T_CULO, T0[3] + .7)
    else:
        sx.update(face=faces(T, [(0, "k_rabia"), (T0[4] + .8, "k_sorpresa"), (T0[5], "k_rabia")]), pose=JARRAS, lean=-3, look=[16, 2])
        sx = tumbado(sx, T, T_CULO, T0[3] + .7)
        if T0[4] - .3 < T < T0[4] + 1.4: sx.update(face="k_sorpresa", lean=-8, head=[0, -10, -10])
    out.append(sx)
    h = gorra("sx", SX, T, T0[1] + 1.9, 1.05, dx=-.25, dz=.1, up=.9, spin=560)
    if h: out.append(h)
    if T0[4] + 1.6 < T < T0[5] + 1.2 and False: pass
    # --- el sij y el gordito llegan andando y se burlan; el gordito se cae de la risa
    if T >= T0[3] - .2:
        sk = walker(dict(who="sk", id="sk", face="k_contento", look=[-14, 0]), [-3.9, -3.4], SK, .1, 1.5, tau3, 1.82); sk["flip"] = True
        gd = walker(dict(who="gd", id="gd", face="k_contento", look=[-14, 0]), [-3.4, -2.6], GD, .0, 1.15, tau3, 1.74)
        if tau3 >= 1.8:
            if T < T0[4]: sk.update(pose=SENALA, risa=1, lean=-5, habla=1)
            elif T < T0[5]:
                k = spring(tau4 / .5); sk.update(face="k_chulo", habla=1, lean=14 * k, head=[0, 18 * k, 10 * k], pose=P2([-10, 470], [mix(-10, 430, k), mix(470, 120, k)]))
            else: sk.update(pose=P2([200, 120 + 60 * math.sin(T * 14)], [200, 120 - 60 * math.sin(T * 14)]), face="k_contento", look=[-14, 0])   # aplaude
        if 1.15 <= tau3 and T < T0[4] + .6:   # pinta «EL BAILARÍN» en el letrero con la brocha
            b = math.sin(T * 13); gd.update(face="k_esfuerzo" if tau3 < 2.4 else "k_contento", look=[-14, -4], lean=-8, head=[0, 8, -10],
                                            pose=P2([380 + 50 * b, -430 + 50 * math.cos(T * 9)], [-10, 470], l={"prop": "pincel", "ps": .8}), fija=1)
        elif tau3 >= 2.1:
            gd.update(pose=RISA, risa=1, lean=10 + 6 * abs(math.sin(T * 8)), head=[0, 22, 8], look=[-14, 0])
            gd = carcajada(gd, T, T0[4] + .8, T0[5] + 1.0)
        out += [sk, gd]
    return out

# ===== frases 7–8: el comandante se parte de risa, se escurre por la escotilla y vuelve; los suyos se ríen, uno se cae al suelo =====
fx("escape", 56 + 2.7, None, .55, round(T0[6] + .3, 3), .7, 1, 1.4)             # el tanque parado echa humo al ralentí
def enemigos_b4(T):
    tau = tau6(T); out = []
    ce = dict(who="ce", id="ce", foot="hatch", up=1.0)
    if tau < 1.6: ce.update(face=faces(tau, [(0, "k_chulo"), (.9, "k_chulo")]), pose=PRISB, look=[-14, 2], lean=-2 - 6 * ss(.3, .8, tau), head=[0, 8 * ss(.3, .8, tau), 0])
    elif tau < 2.3: ce.update(face="k_sorpresa", pose=P2([-10, 470], [260, 140], r={"prop": "prismaticos", "ps": .9}), lean=-6, head=[0, -16, -4], look=[-16, 0])   # baja los prismáticos: ¿qué?
    elif tau < 4.2:
        x = tau - 2.3; sw = math.sin(x * 9); k = spring(x / .4)
        ce.update(face="k_contento", risa=1, pose=P2([120 + 40 * sw, 430], [330 + 60 * sw, -430 - 60 * sw]), lean=-8 - 12 * k - 8 * abs(sw), head=[0, -20, -12 - 6 * sw], fija=1)
    elif tau < 4.9:   # se escurre por la escotilla de la risa (brazos arriba, casi desaparece)
        x = (tau - 4.2) / .7; ce.update(face="k_sorpresa", up=1.0 + .8 * math.sin(math.pi * x) * (1 if x < .5 else 1), pose=P2([300, -480], [300, -480]), lean=6, fija=1)
        if x > .5: ce["up"] = 1.0 + .8 * (1 - spring((x - .5) * 2 / .7))
    elif T < T0[7]:   # vuelve a salir y aporrea la torreta de la risa
        x = tau - 4.9; hit = abs(math.sin(x * 7)); ce.update(face="k_contento", risa=1, pose=P2([120, 430], [380, 160 + 240 * hit]), lean=12 * hit, head=[0, 14 * hit, 8], squash=.04 * hit, fija=1)
    else:
        x = T - T0[7]
        if 1.7 < x < 3.3:   # «¡si salta encima!»: imita al bailarín dando botes en la escotilla
            b = abs(math.sin((x - 1.7) * 6)); ce.update(face="k_contento", up=1.0 - .22 * b, pose=P2([300, -470 + 80 * b], [300, -470 + 80 * b]), lean=-4, risa=1)
        else:
            jab = max(0, math.sin(x * 6)) ** 2
            ce.update(face=faces(x, [(0, "k_chulo"), (3.3, "k_contento")]), habla=1, pose=P2([120, 430], [470 + 60 * jab, -180 - 60 * jab]), lean=4, look=[-14, 0], risa=x > 3.3)
    out.append(ce)
    ea = dict(who="ea", id="ea", foot=[58.0, .9], dy=1.80,   # v14: dy 1.42→1.80, tenía los pies metidos en la carrocería
          flip=True, face="k_contento", look=[-16, -6])
    eb = dict(who="eb", id="eb", foot=[54.6, 2.5],   # v14: z 1.65→2.5, las ruedas le tapaban las piernas (medio dentro del tanque)
          flip=True, face="k_chulo", look=[-16, -10])
    if tau < 2.6: ea.update(pose=REPOSO, face="k_chulo", look=[10, -8]); eb.update(pose=JARRAS)
    elif tau < 4.2: ea.update(pose=RISA, risa=1, lean=8 + 6 * abs(math.sin(T * 8)), head=[0, 16, 8]); eb.update(face="k_contento", pose=RISA, risa=1, lean=-7, head=[0, -14, -10])
    elif tau < 4.9: ea.update(face="k_sorpresa", pose=P2([440, -100], [440, -100]), lean=14, head=[0, 10, 0], look=[10, 8]); eb.update(face="k_sorpresa", pose=P2([300, -440], [300, -440]))
    elif T < T0[7]: ea.update(pose=P2([300, 200 + 200 * abs(math.sin(T * 9))], [300, 200 + 200 * abs(math.cos(T * 9))]), risa=1, lean=22, head=[0, 20, 8]); eb.update(face="k_contento", pose=RISA)   # se da palmadas en las rodillas
    else:
        x = T - T0[7]; ea = baile(dict(ea, face="k_contento", look=[-12, 0]), T, 3)   # imita el baile encima del tanque
        eb.update(face="k_contento", pose=P2([150, 160 + 70 * math.sin(T * 14)], [150, 160 - 70 * math.sin(T * 14)]), look=[-12, -6])   # aplaude
    eb = carcajada(eb, T, T0[6] + min(5.0, D[6] * .72), T0[7] + .4, sd=1.3)
    out += [ea, eb]
    u = (T % 8) / 8
    out.append(walker(dict(who="eb", id="eb2", face="k_chulo", pose={"L": {"d": [-10, 470], "hand": "fist"}, "R": {"d": [120, 300], "hand": "fist", "prop": "bidonP", "ps": .5, "front": 1}}),
                      [61.0, 8.0] if u < .5 else [57.5, 5.0], [57.5, 5.0] if u < .5 else [61.0, 8.0], 0, 1, (u % .5) / .5, 1.78))
    # v14: fuera ea2 (detrás del tanque solo se le veía el casco asomando por la torreta, como una cabeza metida dentro)
    if False: out.append(dict(who="ea", id="ea2", foot=[60.5, -2.5], face="k_chulo", pose=PRISB, look=[-14, -2]))
    return out

# ===== frase 9: pisan una (nada, de puntillas y con los ojos como platos), pisan otra (nada), el otro lo celebra =====
fx("arena", MINES[8][0], None, MINES[8][1], round(T0[8] + 1.2, 3), 1.0); fx("arena", MINES[7][0], None, MINES[7][1], round(T0[8] + 3.3, 3), 1.0)
fx("polvo", 10.5, None, .35, round(T0[8] + 4.35, 3), .8)
def soldados_b5(T):
    tau = (T - T0[8]) * 3.84 / D[8]; out = []   # v17: al ritmo de la voz («Pisan una… nada… pisan otra… nada»)
    m1, m2 = MINES[8], MINES[7]
    if tau < 1.2: ea = walker(dict(who="ea", id="ea", face="k_sorpresa", look=[0, 10]), [14.5, 1.6], [m1[0], m1[1]], 0, 1.2, tau, 1.86); ea["lean"] = 10   # de puntillas, encogido
    elif tau < 2.3:
        x = tau - 1.2; ea = dict(who="ea", id="ea", foot=list(m1), dy=MINA, face=faces(x, [(0, "k_sorpresa"), (.7, "k_contento")]), look=[0, 14] if x < .7 else [12, 0],
                                 pose=P2([380, -60], [380, -60]) if x < .7 else P2([400, -440], [400, -440]), legIK={"hip": [0, 70 * (1 - ss(.6, 1.0, x))], "L": [-40, 0], "R": [40, 0], "kneeOut": .6}, head=[0, 14 * (1 - ss(.6, 1, x)), 4],
                                 air=.25 * math.sin(math.pi * min(1, max(0, (x - .75) / .4))))
    elif tau < 3.3: ea = walker(dict(who="ea", id="ea", face="k_chulo", look=[0, 10]), list(m1), [m2[0], m2[1]], 2.3, 3.3, tau, 1.86)
    else:
        x = tau - 3.3; ea = dict(who="ea", id="ea", foot=list(m2), dy=MINA, face=faces(x, [(0, "k_sorpresa"), (.6, "k_contento")]), look=[0, 14] if x < .6 else [-12, 0],
                                 pose=P2([380, -60], [380, -60]) if x < .6 else P2([260, -380], [260, -380]), legIK={"hip": [0, 70 * (1 - ss(.5, .9, x))], "L": [-40, 0], "R": [40, 0], "kneeOut": .6})
        if x > .6: ea = baile(ea, T, 5); ea["face"] = "k_contento"
    eb = walker(dict(who="eb", id="eb", face="k_sorpresa", look=[-10, 8]), [16.2, 2.6], [10.5, .35], .6, 3.5, tau, 1.78)
    if tau > 3.5: eb.update(face="k_contento", pose=SENALA, look=[-12, 0])
    if tau > 4.0: eb.update(air=.35 * math.sin(math.pi * min(1, (tau - 4.0) / .35)), pose=UP)   # bote de alegría
    out += [ea, eb]
    return out

# ===== frases 10–11: el motor ruge (humo negro, tirón), los suyos le vitorean al pasar; la arena tiembla sobre la mina =====
fx("escape", X0_GO + 2.7, None, .55, round(T_GO - .25, 3), 1.3, 1, 1.4); fx("escape", X0_GO + 2.7, None, -.55, round(T_GO + .45, 3), 1.0, 1, 1.4)
for _k in range(7): fx("arena", MINES[8][0], None, MINES[8][1], round(T0[10] + .1 + _k * .3, 3), .6 + _k * .12)
T_SUBE = .95
def avance(T):
    tau = T - T0[9]; out = []
    jab = max(0, math.sin(tau * 6)) ** 2
    out.append(dict(who="ce", id="ce", foot="hatch", up=1.0, face=faces(tau, [(0, "k_chulo"), (1.4, "k_contento"), (2.8, "k_chulo")]), pose=P2([120, 430], [470 + 60 * jab, -280 - 60 * jab]) if tau > .6 else P2([300, -460], [300, -460]), lean=6, look=[-14, 0], habla=1))
    if tau < T_SUBE + .5:   # «se sube a su tanque»: cae del cielo de cabeza dentro de la escotilla
        c = out[-1]; u = (tau - T_SUBE + .55) / .55; f = math.sin(T * 30); x = tau - T_SUBE
        if u < 1: c.update(air=17 * (1 - max(0, u) ** 1.6), rot=-540 * (1 - max(0, u)), pivot=[595, 1250], pose=P2([330 + 60 * f, -440], [330 - 60 * f, -440]), face="k_contento", fija=1, noCast=True, habla=0)
        else: c.update(up=1.0 + .75 * math.exp(-x * 7) * math.cos(x * 16), squash=.10 * math.exp(-x * 8), pose=P2([300, -460], [300, -460]))
    w = math.sin(T * 9)
    out.append(dict(who="ea", id="ea", foot=[22.0, 3.35], face=faces(tau, [(0, "k_contento"), (1.8, "k_sorpresa"), (2.6, "k_contento")]), look=[12, -2], pose=P2([200, -470 + 60 * w], [380, -300 - 60 * w]), lean=-6, head=[0, -10, -6]))
    return out

# ===== frases 12–13: el baño (personajes a escala: el bailarín deja caer la pluma; el sargento suelta el coche) =====
BO = [-300.0, 23.04688, 300.0]
SX_MANO = [360, 400]          # brazo del sargento hacia la báscula (la mano coincide con window.__CARH de desierto85.js)
BT = .80   # v17: el tanque de juguete cae cuando la voz dice «como un tanque»
def bano(T):
    i = 11 if T < T0[12] else 12; tau = T - T0[11]; out = []
    y = 23.04688
    bl = dict(who="bl", id="bl", foot=[BO[0] + .0, y, BO[2] - .92], look=[8, 10])
    if tau < .5: bl.update(face="k_chulo", pose=P2([-10, 470], [330, -40]), head=[0, 10, 4])
    elif tau < 3.2: bl.update(face=faces(tau, [(0, "k_contento"), (1.8, "k_chulo")]), pose=P2([-10, 470], [330, 40]), head=[0, 14, 4], look=[0, 14])
    else: bl.update(face=faces(tau, [(0, "k_chulo"), (D[11] + .6 + BT, "k_sorpresa"), (D[11] + 2.2 + BT, "k_contento")]), pose=P2([-40, 280], [-40, 280], l={"out": "out"}, r={"out": "out"}) if tau < D[11] + .6 + BT else UP, look=[4, 12])
    out.append(bl)
    sx = dict(who="sx", id="sx", foot=[BO[0] + .74, y, BO[2] - 1.0], look=[-8, 10], face=faces(tau, [(0, "k_chulo"), (D[11] + .6 + BT, "k_sorpresa"), (D[11] + 1.8 + BT, "k_contento")]),
              pose=P2([-10, 470], SX_MANO) if tau < D[11] + .75 + BT else P2([300, -440], [300, -440]))
    if tau > 1.5: out.append(sx)
    h = gorra("bl", [bl["foot"][0], bl["foot"][2]], T, T0[11] + D[11] + .6 + BT, .9, dx=-.25, up=.5, spin=360)
    if h: h["foot"] = [h["foot"][0], y + h.pop("dy"), h["foot"][1]]; out.append(h); bl["noHat"] = True
    return out

# ===== frases 14–15 · v16 EFECTO ESPECIAL (ver efecto85.py): aviso → carga → golpe → hongo → remate =====
CM = [MINES[8][0], 0, MINES[8][1]]            # la mina pisada
CH_ = [X_MINE + 3.4, 0, -2.6]                 # el hongo nace justo detrás del tanque (así el tanque se ve saltar delante del fuego)
T_CAE = 1.95                                  # el comandante cae de cabeza en su escotilla
T_ASOMA = 2.10
_CX = X_MINE + CONTACT + .52
def bum(T):
    out = []; a = T - T_BOOM; nar = nar_bum(T)
    ce = dict(who="ce", id="ce", foot="hatch")
    if a < 0:   # confiado, señala adelante; al notar el temblor mira abajo
        x = a + 1.75; k = ss(1.0, 1.25, x)
        ce.update(up=1.0, face=faces(a, [(-9, "k_contento"), (-.62, "k_sorpresa")]), pose=P2(mix([120, 430], [380, 120], k), mix([470, -200], [380, 120], k)), lean=6 - 10 * k, head=[0, -8 + 26 * k, 4], look=[-14, 14 * k], habla=a < -.62)
    elif a < T_CAE:   # sale disparado a 9 m dando vueltas, sin gorra, y cae otra vez dentro
        u = a / T_CAE; f = math.sin(a * 21)
        ce.update(up=1.0, pivot=[595, 1250], air=.91 * (1 - ss(.85, 1.0, u)) + 7.6 * (4 * u * (1 - u)), off=[-2.3 * math.sin(math.pi * u) ** 1.2, 1.7 * math.sin(math.pi * u) ** 1.2], rot=-900 * (u * .85 + .15 * ease(u)) + 0, face="k_sorpresa",
                  pose=P2([330 + 90 * f, -420 + 60 * f], [330 - 90 * f, -420 - 60 * f]), legIK={"hip": [0, 10], "L": [-130 - 60 * f, -70 - 50 * f], "R": [130 - 60 * f, -70 + 50 * f], "kneeOut": .5, "fijo": 1}, noHat=True, fija=1, zBias=4.0, noCast=True)
        if u > .9: ce["up"] = 1.0 + 1.3 * (u - .9) / .1
    else:   # asoma tiznado, tose doblándose; la gorra le cae encima echando humo
        x = a - T_ASOMA; tos = max(0, math.sin((x - .55) * 8.2)) ** 2 * (1 - ss(1.75, 2.0, x)) if x > .55 else 0
        gol = math.exp(-max(0, x - .95) * 7) * (x > .95)
        ce.update(up=2.3 - 1.20 * ss(.0, .55, x) + .10 * gol, face=faces(x, [(-9, "k_sorpresa"), (.5, "k_esfuerzo"), (1.0, "k_sorpresa"), (1.35, "k_esfuerzo"), (1.95, "k_rabia")]),
                  pose=P2([200, 120], mix([330, 60], [150, -150], ss(.4, .7, x))) if x < 1.9 else P2([200, 120], [430, -330 + 60 * math.sin(x * 11)]), lean=-4 + 15 * tos, head=[4 * math.sin(a * 5), -10 + 34 * tos + 18 * gol, 6 * math.sin(a * 3.3)], squash=.07 * gol + .03 * tos, look=[-8, 8 - 16 * (x > 1.0) * (x < 1.4)], fija=1, habla=x > 1.95)
        if x < .95: ce["noHat"] = True
    if a > .08: ce["tint"] = "rgba(30,23,18,.52)"
    out.append(ce)
    tg = T_ASOMA + .95
    if 0 <= a < tg:   # la gorra vuela aún más alto y le cae justo en la cabeza
        u = a / tg; out.append(dict(who="ce", id="ce_gorra", hatOf="ce", foot="hatch", up=(1.0 + (2.3 - 1.20 - 1.0) * ss(.5, .9, u)) - (HH["ce"] * HATK + 4 * 9.6 * u * (1 - u)), off=[-1.2 * math.sin(math.pi * u), 1.1 * math.sin(math.pi * u)], rot=1080 * u, noCast=True, zBias=4.0, tint="rgba(30,23,18,.5)"))
    # los dos soldados que vitoreaban al paso: a uno la onda lo lanza hacia la cámara (pasa pegado), el otro rueda por la arena
    p = [9.3, -3.3]; w = math.sin(T * 9)
    if a < .05: out.append(dict(who="eb", id="eb", foot=p, face="k_contento" if a < -.6 else "k_sorpresa", look=[12, 4], pose=P2([300 + 60 * w, -460], [300 - 60 * w, -460]) if a < -.6 else P2([380, -60], [380, -60]), air=.22 * abs(math.sin(T * 7)) if a < -.6 else 0))
    elif a < 1.25:
        u = (a - .05) / 1.2; K = [[9.3, 1.0, -3.3], [7.6, 5.6, .4], [4.4, 5.9, 5.2], [2.9, 3.0, 8.5], [1.3, .8, 12.6]]; q = u * 4; j = min(3, int(q)); P = [K[max(0, j - 1)], K[j], K[j + 1], K[min(4, j + 2)]]; f = math.sin(a * 19)
        out.append(dict(who="eb", id="eb", foot=[round(v, 3) for v in cr(*P, q - j)], pivot=[595, 1300], rot=round(620 * u - 60, 1), face="k_sorpresa", noHat=True, noCast=True, fija=1, zBias=6, pose=P2([330 + 80 * f, -400], [330 - 80 * f, -400]), legIK={"hip": [0, 10], "L": [-150 - 50 * f, -60], "R": [150 - 50 * f, -60], "kneeOut": .5, "fijo": 1}, talk=.9))
        u2 = a - .05; out.append(dict(who="eb", id="eb_gorra", hatOf="eb", foot=[round(9.3 - 3.2 * u2, 3), round(2.4 + 13 * u2 - 6.2 * u2 * u2, 3), round(-3.3 + 2.4 * u2, 3)], rot=700 * u2, noCast=True, zBias=6))
    pe = [15.6, 3.7]
    if a < .06: out.append(dict(who="ea", id="ea", foot=pe, face="k_contento" if a < -.5 else "k_sorpresa", look=[-10, 4], pose=P2([200, -470 + 60 * w], [380, -300 - 60 * w]) if a < -.5 else P2([360, -40], [360, -40]), lean=-6))
    else:
        u = min(1, (a - .06) / .62); q = [pe[0] + 1.5 * u, pe[1] + 1.1 * u]
        c = dict(who="ea", id="ea", foot=q, dy=1.5 * 4 * u * (1 - u), face="k_sorpresa", noHat=True, look=[-12, -4])
        if u < 1: c.update(rot=-330 * u, pivot=[595, 1400], pose=P2([380, -300], [380, -300]), fija=1, noCast=True, zBias=1.5)
        else:
            k = 1 - .55 * ss(1.9, 2.5, a); c.update(legIK={"hip": [0, 300], "L": [-230, 0], "R": [230, 0], "kneeOut": .8, "fijo": 1}, lean=-8 * math.sin(a * 2.4), head=[5 * math.sin(a * 6), -8, 9 * math.sin(a * 5)], pose=P2([260, -330], [260, -330]) if a < 2.4 else P2([200, 330], [430, -150]))   # sentado de culo, se agarra la cabeza
        c["tint"] = "rgba(60,44,30,.30)"; out.append(c)
        h = gorra("ea", pe, T, T_BOOM + .06, 1.3, dx=-1.6, dz=.9, up=4.5, spin=900, fin="suelo")
        if h: out.append(h)
    if nar > .03:
        for c in out:
            if a < 1.0: c["tint"] = f"rgba(255,140,60,{round(.42 * nar, 3)})"
    return out
def nar_bum(T):   # cuánto baña de naranja la explosión a todo
    a = T - T_BOOM
    if a < 0: return 0
    return (.9 + .1 * math.sin(T * 60)) * math.exp(-max(0, a - .25) * 1.5) * (1 - ss(1.6, 2.4, a))
GR_BUM = EF.grietas([CM[0], 0, CM[2]], HG, n=9, L=7, sd=3, paso=(.14, .36))
def efecto_bum(T, fr):   # todo lo del efecto que no son personajes
    a = T - T_BOOM; X = []; nub = []; trz = []
    y = lambda q: [q[0], HG(q[0], q[2]), q[2]]
    if a < 0:   # aviso y carga
        trz += EF.flotan(y(CM), a, HG); k = ss(-.55, -.02, a); fr["hunde"] = [8, round(.085 * k + .004 * k * math.sin(a * 90), 4)]
        for q in range(6):   # la oruga escupe arena al avanzar
            t0 = -1.7 + q * .3; nub += EF.polvo([13.0 - .3 * q * .25, HG(13, 1.2), 1.45], a - t0, .8, q + 5, 9, .6)
        if a > -.62: X.append(dict(t="raja", L=GR_BUM, u=round(ss(-.62, .0, a), 3), w=30))
        if a > -.40: q = .5 + .5 * math.sin(a * 46); X += [dict(t="resp", p=[CM[0], .25, CM[2]], r=round(260 + 900 * ss(-.4, 0, a)), k=round(.75 * ss(-.4, 0, a), 3)), dict(t="brillo", p=[CM[0], .16, CM[2] + .30], r=round((22 + 46 * q) * (1 + 1.6 * ss(-.4, 0, a))))]
        fr["shake"] = round(.25 * ss(-1.2, 0, a) ** 2, 3); fr["nar"] = round(.35 * ss(-.3, 0, a), 3); fr["luz"] = round(16 * ss(-.4, 0, a), 2); fr["luzp"] = [CM[0] - .4, .45, CM[2] + .3]
    else:
        n = nar_bum(T); fr["nar"] = round(n, 3); fr["luz"] = round((420 + 700 * ss(.25, .6, a)) * n * math.exp(-a * .8), 1); fr["luzp"] = [round(CH_[0] - 3.5, 2), round(2.5 + 5 * min(1, a * 1.5), 2), round(CH_[2] + 4.2, 2)]
        k = ss(0, .30, a); C = [mix(CM[0], CH_[0], k), 0, mix(CM[2], CH_[2], k)]
        nub += EF.hongo(y(C), a, HG, 1.0, 8, 6.0)
        for t0, p, e in ((T_AIRE, [13.2, 0, 1.4], 3.6), (T_AIRE + .02, [13.6, 0, -1.4], 3.0), (T_AIRE + .1, [10.6, 0, .6], 2.2)): nub += EF.polvo(y(p), a - t0, e, int(p[0] * 7), 26, 1.1)   # el tanque cae a plomo
        nub += EF.polvo([17.1, HG(17.1, 4.8), 4.8], a - .68, 1.8, 4, 16, .9)
        trz += EF.lluvia(y(CM), a, HG, 85, 3, (6, 17)) + EF.flotan(y(CM), a, HG)
        if a > 4.55: nub += columna([X_MINE + CONTACT + 1.7, HG(13.5, 0) + 1.6, -.5], T, esc=round(.5 + .5 * ss(4.55, 6.4, a), 3) if a > 4.55 else .02)
        fr["tiz"] = round(ss(.0, .25, a), 3); X.append(dict(t="raja", L=GR_BUM, u=1, w=26, osc=1)) if a > .9 else None
        if a < .06: X += [dict(t="flash", a=round(.75 * (1 - a / .06), 3)), dict(t="estrella", p=[CM[0], .7, CM[2]], r=round(420 + 3000 * a), n=13, c1="#e8843a", c2="#fff0c8")]
        if .05 < a < .34: X.append(dict(t="aroX", p=[CM[0], .9, CM[2]], r=round(200 + 3000 * a), w=round(34 * (1 - a / .36)) + 4, e=.8))
        if n > .04: X.append(dict(t="resp", p=[C[0], 2 + 6 * min(1, a * 1.6), C[2]], r=1500, k=round(.52 * n, 3)))
        fr["shake"] = round(1.9 * math.exp(-a * 3.2) + (1.1 * math.exp(-(a - T_AIRE) * 5) if a > T_AIRE else 0), 3)
    trz = [q for q in trz if math.dist(q[1:4], fr["p"]) > (2.6 if a > 0 else 1.0)]   # nada tapa la cámara
    fr["nub"] = nub; fr["trz"] = trz; fr["fx2"] = [x for x in X if x]; fr["mb"] = [[8, T_BOOM, 1]]
fx("tos", _CX - .4, 3.3, -.35, round(T_BOOM + T_ASOMA + .62, 3), 1.6, -1); fx("tos", _CX - .4, 3.3, -.35, round(T_BOOM + T_ASOMA + 1.4, 3), 1.8, -1)

# ===== frase 16: el sargento llega, mira a los lados, tantea la mina con el pie, se sube y baila; todos se le unen; se le vuela el quepis =====
R15 = T0[15]
SEQ15 = [(R15 + 3.55, .55, "normal", .45), (R15 + 4.2, .6, "encogido", .55)]
S15 = [BL2[0], BL2[1]]; SA = [S15[0] - .15, S15[1] + .33]   # v16: «la mina de al lado» (BL2); SA = donde se para a tantearla
landings(SEQ15, S15)
fx("arena", S15[0], None, S15[1], round(R15 + 2.95, 3), 1.0); fx("arena", S15[0], None, S15[1], round(R15 + 3.25, 3), 1.0)
def final(T):
    tau = T - R15; out = []
    sx = walker(dict(who="sx", id="sx", face="k_chulo", look=[12, 0]), [-8.6, 6.3], SA, .15, 2.1, tau, 1.84)
    if 2.1 <= tau < 2.9:   # mira a un lado y a otro (que nadie le vea)
        lk = -16 if tau < 2.55 else 16; sx.update(face="k_chulo", look=[lk, 0], head=[0, 0, lk * .6], lean=lk * .2, pose=P2([-10, 470], [-10, 470]))
    elif 2.9 <= tau < 3.55:   # tantea la mina con la punta del pie
        tap = abs(math.sin((tau - 2.9) * 9.7)); sx.update(face="k_sorpresa", foot=list(SA), legIK={"hip": [0, 30], "L": [-20, 0], "R": [160, -90 * tap], "kneeOut": .3}, pose=P2([300, -60], [300, -60]), lean=-8, look=[10, 14])
    elif 3.55 <= tau < 4.85: sx = salto_seq(dict(sx, foot=mix(SA, S15, ss(3.6, 4.0, tau)), dy=MINA * ss(3.6, 4.0, tau)), T, SEQ15); sx["face"] = "k_sorpresa" if tau < 4.2 else "k_contento"
    elif tau >= 4.85: sx = baile(dict(sx, foot=list(S15), dy=MINA, face="k_contento"), T)
    if tau > 5.9: sx["noHat"] = True
    out.append(sx)
    h = gorra("sx", S15, T, R15 + 5.9, 1.0, dx=.7, dz=.4, up=1.2, spin=500, fin="suelo")
    if h: out.append(h)
    bl = dict(who="bl", id="bl", foot=list(BL1), dy=MINA, face=faces(tau, [(0, "k_contento"), (1.2, "k_sorpresa"), (2.6, "k_contento")]), look=[14, 0], pose=REPOSO if tau < 2.6 else P2([260, -380], [260, -380]))
    if tau < 1.2 or tau > 4.0: bl = baile(dict(bl), T, 2)
    if 5.6 < tau < 6.4: bl = piruleta(bl, T, R15 + 5.6, .8, 3); bl["face"] = "k_contento"
    out.append(bl)
    return out


# ===== frase 17 (v5, 14-12-2026, el usuario: «una toma con varios tanques que van explotando uno a uno, mientras los otros están
# riéndose sentados tan tranquilos»): 4 tanques avanzan y revientan uno a uno al fondo; en primer plano tres de los nuestros sentados
# en cajas de munición bajo una sombrilla, DE ESPALDAS a los tanques (de cara a cámara), se ríen; el sargento y el bailarín bailan al fondo.
R16 = T0[16]
XT = [(-3.5, 17.5, .9, 2.6), (3.3, 21.0, 2.1, 2.4), (-.5, 33.5, 3.2, 2.7), (-4.9, 36.0, 4.4, 2.5)]   # v7: más cerca (revientan a ~14 m de los sentados) y dentro del encuadre   # (z, x al empezar, BUM relativo, velocidad)
if os.environ.get("BOOM2"):   # con voz: el primer tanque revienta en el «¡BUM!» de la frase 17 (los demás se corren igual)
    _d = float(os.environ["BOOM2"]) - R16 - XT[1][2]; XT = [(z, x0, tb + _d, v) for (z, x0, tb, v) in XT]
def xt16(T):
    tau = T - R16; xt = []; booms = []
    for j, (z, x0, tb, v) in enumerate(XT):
        u = min(tau, tb) + 1.5; x = x0 - v * u
        a = tau - tb; burn = 1 if a >= .05 else 0
        dy = .0; tilt = .006 * math.sin(T * 23 + j); turY = 0; roll = 0
        if a >= 0:
            dy = 4 * 1.7 * (a / .85) * (1 - a / .85) if a < .85 else .14 * abs(math.sin((a - .85) * 9)) * math.exp(-(a - .85) * 4)
            tilt = -.34 * math.sin(math.pi * min(1, a / .85)) + .03
            turY = 4 * 1.7 * (a / 1.1) * (1 - a / 1.1) if a < 1.1 else 0
            roll = .05 * (1 if j % 2 else -1) * min(1, a * 3)
        xt.append([round(x, 3), z, math.pi + (.06 if j % 2 else -.05), round(dy, 4), round(tilt, 4), burn, round(turY, 4), round(roll, 4), round(v * u, 3)])
        if a >= -.05: booms.append([round(x0 - v * (tb + 1.5) - 2.4, 3), z + .9, round(R16 + tb, 3), 1.35, 1])
    return xt, booms
SEAT = {"cn": (-.5, .0), "gd": (-1.25, -.98), "sk": (-1.25, 1.02)}   # v7: abajo y abiertos a los lados, dejan ver los tanques   # en el campo, delante de la alambrada; cn detrás, entre los dos
def cae16(x): return max(0, 6.5 * (1 - (x / .42) ** 2)) if x < .42 else .22 * abs(math.sin((x - .42) * 13)) * math.exp(-(x - .42) * 9)
SIT = {"hip": [0, 255], "L": [-125, 0], "R": [125, 0], "kneeOut": 1.0}
def sentados(T):
    tau = T - R16; out = []
    tbs = [R16 + q[2] for q in XT]
    last = max([tb for tb in tbs if tb <= T], default=None)
    since = T - last if last is not None else 9
    # el de los prismáticos: mira, da un respingo con cada BUM, baja los prismáticos y se ríe
    cn = dict(who="cn", id="cn", foot=list(SEAT["cn"]), legIK=dict(SIT), face="k_chulo", look=[-6, 4], pose=PRISB, lean=-4)
    if since < 1.0: cn.update(face="k_sorpresa" if since < .25 else "k_contento", risa=since >= .25, pose=RISA if since >= .25 else PRISB, sacude=[last, .9])
    # el sij: tumbado hacia atrás con las manos en la nuca, ni se inmuta; con cada BUM señala atrás con el pulgar
    sk = dict(who="sk", id="sk", foot=list(SEAT["sk"]), legIK=dict(SIT, L=[-60, 0], R=[150, -40]), face="k_chulo", look=[-12, 0], lean=-10, head=[0, -8, -6],
              pose=P2([200, -260], [200, -260]))
    if .15 < since < 1.1: sk.update(face="k_contento", pose=P2([200, -260], [470, -120]), habla=1)
    # el gordito: se parte, se da palmadas en las rodillas
    sl = abs(math.sin(T * 7))
    gd = dict(who="gd", id="gd", foot=list(SEAT["gd"]), legIK=dict(SIT), face="k_contento", risa=1, look=[8, 0], lean=12 * sl, head=[0, 16 * sl, 6],
              pose=P2([150, 300 + 120 * sl], [150, 300 + 120 * sl]))
    if since < .3: gd["sacude"] = [last, 1.0]
    if tau > D[16] - 1.3:   # final: los tres levantan los brazos sin levantarse
        k = ss(D[16] - 1.3, D[16] - 1.0, tau); w = math.sin(T * 9)
        for c in (cn, sk, gd): c.update(face="k_contento", pose=P2([200 + 40 * w, -470], [200 - 40 * w, -470]), risa=1)
    out += [cn, gd, sk]
    if tau < .6:   # v16: caen del cielo ya sentados en sus cajas (con ellas) y rebotan
        for c in (cn, sk, gd): c.update(air=cae16(tau), face="k_contento", pose=P2([300, -440], [300, -440]), squash=.12 * math.exp(-max(0, tau - .42) * 12) * (tau > .42)); c.pop("sacude", None)
    # al fondo siguen bailando
    # v7: el sargento y el bailarín ya no salen aquí (tapaban los tanques)
    return out
# extras del campamento: cuando el bailarín empieza a ser famoso (frase 4 en adelante) dejan lo que hacen y le vitorean
def fondo_v2(T):
    base = fondo(T)
    on = (T0[3] - .2 <= T < T0[5] + 2.0) or T >= R15 + 4.0
    if not on: return base
    out = []
    for k, c in enumerate(base):
        x = T - (T0[3] if T < R15 else R15 + 4.0) - k * .25
        if x < 0: out.append(c); continue
        w = math.sin(T * 9 + k)
        c = dict(c, face="k_contento", look=[14, 0], fija=1)
        c.pop("legIK", None)
        c["pose"] = P2([300 + 60 * w, -460], [300 - 60 * w, -460]) if k % 2 == 0 else P2([150, 160 + 70 * math.sin(T * 14 + k)], [150, 160 - 70 * math.sin(T * 14 + k)])
        c["air"] = .18 * abs(math.sin(T * 6 + k)) if k % 2 == 0 else 0
        out.append(c)
    return out

# ---------------- cámara por frase (coordenadas del mundo) ----------------
def C(t, p, l, f=42): return (t, p, l, f)
def fit(pts, az, ch=1.9, fov=42, k=.86, top=2.3, look_h=1.62, extra=0):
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
def BAJA(k, dy): return (k[0], k[1], [k[2][0], k[2][1] - dy, k[2][2]], k[3])   # mira un poco más abajo: lo del suelo sube y no lo tapa el subtítulo
def cam_seg(i, tau):   # v16: cámara más baja y cercana (menos arena vacía), y los viajes van hacia delante o hacia atrás, sin latigazos laterales
    d = D[i]
    if i == 0:   # v17: pegada al suelo con la mina enorme delante; en «mina» se mete hasta ella y luego sube a su cara de chulo
        U = lambda k, h: [BL0[0] + .588 * k, h, BL0[1] + .809 * k]
        return path([C(0, U(3.05, .42), [-7.4, .88, 3.4], 85), C(.5, U(2.92, .42), [-7.4, .78, 3.4], 85), C(1.62, U(3.05, .42), [-7.4, .88, 3.4], 85), C(2.16, U(3.2, .42), [-7.4, .98, 3.4], 86), C(2.54, U(1.42, .38), [-7.4, .14, 3.4], 60), C(3.0, U(1.28, .35), [-7.4, .10, 3.4], 56), F(3.4, [(-7.4, 3.4, 2.9)], -131, ch=.9, fov=46, extra=.35), F(d, [(-7.4, 3.4, 2.9)], -132, ch=1.0, fov=44, extra=.3)], tau)
    if i == 1: return path([F(0, [(-7.4, 3.4, 2.8), SX], -140, ch=1.15), F(d, [(-7.4, 3.4, 2.8), SX], -134, ch=1.05, fov=39)], tau)
    if i == 2: return path([F(0, [(-7.4, 3.4, 2.8), SX], -138, ch=1.1, fov=41), F(1.5, [(-5.7, 2.7, 2.9), SX], -142, ch=1.15, fov=42), F(2.5, [(-5.7, 2.7, 2.9), SX], -142, ch=1.12, fov=41), F(3.68, [(-5.7, 2.7, 2.8), SX], -142.5, ch=1.1, fov=40), BAJA(F(4.36, [(-5.1, 2.7, 2.5), (-7.5, 3.6, 1.9)], -143, ch=1.05, fov=41), .42), BAJA(F(5.12, [(-5.1, 2.7, 2.5), (-7.5, 3.6, 1.9)], -144, ch=1.05, fov=40), .42), F(5.92, [(-4.4, 3.8, 2.9), (-8.9, 4.3)], -147, ch=1.1, fov=42), F(d, [(-4.5, 3.8, 2.8), (-8.3, 4.2)], -149, ch=1.1, fov=42)], tau)
    if i == 3: return path([F(0, [(-4.6, 3.8, 2.6), (-5.62, .73), (-6.47, 1.22, 3.0)], -150, ch=1.2, fov=42), F(d, [(-4.6, 3.8, 2.6), GD, SK], -152, ch=1.15, fov=42, k=.8)], tau)
    if i == 4: return path([F(0, [(-4.6, 3.8, 2.6), GD, SK], -151, ch=1.1, fov=41, k=.8), F(d, [(-4.6, 3.8, 2.7), (-5.0, 1.0)], -138, ch=1.0, fov=40)], tau)
    if i == 5: return path([F(0, [(-4.6, 3.8, 2.7)], -122, ch=1.0, fov=42, extra=.9), F(1.0, [(-4.6, 3.8, 2.8)], -88, ch=1.05, fov=42, extra=1.1), F(1.75, [(-3.0, 2.8, 2.8)], -56, ch=1.15, fov=42, extra=1.1), F(2.5, [(-3.0, 2.8, 2.8)], -36, ch=1.4, fov=43, extra=1.0), C(d + .1, [-7.4, 2.9, 5.2], [16, 1.9, .5], 45)], tau)
    if i == 6: return path([C(0, [48.2, 3.5, 9.0], [56.3, 4.75, .8], 38), C(d, [50.0, 3.4, 9.2], [56.7, 4.8, .6], 37)], tau)
    if i == 7: return path([C(0, [50.0, 3.4, 9.2], [56.7, 4.8, .6], 37), C(d, [50.9, 3.3, 8.8], [56.8, 4.75, .4], 36)], tau)
    if i == 8: return path([F(0, [(14.3, 1.6), (16.0, 2.5)], -55, ch=1.1, fov=42), F(1.1, [(11.7, 1.3), (14.6, 2.0)], -57, ch=1.05, fov=42), F(2.2, [(11.3, 1.1), (13.0, 1.35)], -57, ch=1.05, fov=41), F(3.3, [(9.0, -1.25, 2.6), (10.9, .5, 2.6)], -52, ch=1.05, fov=42, k=.8), F(3.84, [(9.0, -1.25, 2.6), (10.5, .35, 2.6)], -48, ch=1.05, fov=42, k=.82)], tau * 3.84 / d)
    if i == 9: return path([C(0, [11.5, .85, 3.5], [30, 3.3, .9], 33), C(d, [12.2, .7, 3.0], [27, 2.9, 1.1], 39)], tau)
    if i == 10: return path([C(0, [9.0, .45, 1.9], [13, .72, 1.25], 36), C(d, [9.8, .30, 1.62], [12.6, .42, 1.25], 34)], tau)
    if i in (11, 12):   # báscula del baño (decorado aparte, corte 1)
        O = [-300, BANO_Y, 300]; tt = tau + (D[11] if i == 12 else 0); dd = D[11] + D[12]
        ks = [C(0, [-.32, 1.15, 1.40], [.02, 1.44, -.9], 80), C(1.0, [-.32, 1.15, 1.39], [.02, 1.38, -.8], 80), C(2.5, [-.24, .86, .62], [0, .16, -.20], 46), C(D[11] - .3, [-.24, .84, .56], [0, .12, -.18], 44),
              C(D[11] + .26, [-.12, 1.12, 1.40], [.30, 1.36, -.80], 81), C(D[11] + .78 + BT, [-.12, 1.12, 1.40], [.30, 1.30, -.75], 81), C(D[11] + 1.35 + BT, [-.24, .92, .70], [0, .12, -.16], 47), C(dd, [-.26, .86, .60], [0, .12, -.15], 45)]
        p, l, f = path(ks, tt); return [O[0] + p[0], O[1] + p[1], O[2] + p[2]], [O[0] + l[0], O[1] + l[1], O[2] + l[2]], f
    if i in (13, 14): return path(KBUM, (tau if i == 13 else tau + D[13]) - (T_BOOM - T0[13]))
    if i == 15: return path([F(0, [(-5.9, 2.7, 2.6), (-4.6, 3.8, 2.4)], -24, ch=1.15, fov=42, k=.8), F(2.4, [(-5.9, 2.7, 2.6), (-4.6, 3.8, 2.4)], -21, ch=1.0, fov=40, k=.84), F(4.3, [(-5.9, 2.7, 2.8), (-4.6, 3.8, 2.8)], -18, ch=1.0, fov=40, k=.86), F(d, [(-5.9, 2.7, 2.9), (-4.6, 3.8, 2.9)], -13, ch=1.35, fov=42, k=.8)], tau)
    if i == 16: return path([C(0, [-9.0, 3.4, .2], [14, .6, .05], 40), C(d * .6, [-8.6, 3.3, .1], [14, .7, .05], 39), C(d, [-8.2, 3.2, .05], [14, .8, .05], 38)], tau)
BANO_Y = 23.04688
KBUM = [C(-2.6, [7.9, .92, 5.1], [13.3, 2.45, .3], 53), C(-1.75, [8.3, .75, 4.7], [12.9, 2.15, .4], 54), C(-1.15, [8.7, .60, 4.5], [13.0, 1.95, .5], 55), C(-.62, [9.85, .34, 2.95], [11.9, .50, 1.05], 44), C(-.05, [10.15, .30, 2.55], [11.75, .30, 1.15], 40),
        C(.12, [8.6, .75, 4.4], [12.2, 1.5, .5], 58), C(.45, [3.6, 1.5, 9.0], [12.6, 5.0, -.6], 62), C(.90, [1.2, 1.9, 11.2], [12.8, 6.6, -.9], 62), C(1.45, [1.7, 2.1, 11.0], [12.9, 5.9, -.6], 59),
        C(2.0, [4.9, 2.6, 8.4], [13.2, 3.7, .0], 50), C(2.6, [8.3, 3.2, 5.2], [13.55, 3.75, .1], 40), C(3.4, [9.2, 3.45, 4.2], [13.65, 3.85, .1], 37), C(D[13] + D[14] - (T_BOOM - T0[13]) + .05, [9.6, 3.6, 3.6], [13.7, 3.9, .1], 36)]
FL = .9                       # vuelo de cámara entre frases (sin corte)
FLJ = {6: 1.3, 8: 1.4, 9: 1.0, 15: 1.5, 16: 1.1}; ARC = {6: 3.6, 8: 1.6, 15: 1.2, 16: .8}   # v16: los viajes largos, más despacio
def marcha(T):   # v16: los soldados enemigos que cruzan el campo en fila; los viajes de cámara pasan junto a ellos (nunca arena vacía)
    out = []; q = T - T0[6] if T < T0[7] else T - T0[8]
    for k, (x, z, w) in enumerate([(17.5 if T < T0[7] else 21.0, .6, "eb"), (22.5 if T < T0[7] else 25.0, -1.4, "ea"), (27.0, 1.0, "eb"), (34.5, .2, "ea"), (39.0, 1.7, "eb"), (43.5, -.4, "ea")]):
        c = walker(dict(who=w, id="m%d" % k, face=("k_chulo", "k_sorpresa", "k_contento")[k % 3], look=[-12, 4]), [x + 6, z], [x - 6, z], 0, 8, 4 + q, HH[w]); c["pose"] = P2([170, 150 + 60 * math.sin(T * 9 + k)], [170, 150 - 60 * math.sin(T * 9 + k)]) if k % 2 else SENALA; out.append(c)
    return out
def seg_chars(i, T):
    if (i in (5, 6) and T0[5] + 1.2 < T < T0[6] + FLJ[6] / 2 + .05) or (i in (7, 8) and abs(T - T0[8]) < FLJ[8] / 2 + .05): return seg_chars0(i, T) + marcha(T)
    return seg_chars0(i, T)
def seg_chars0(i, T):
    if i <= 5: return ours(T) + fondo_v2(T)
    if i <= 7: return enemigos_b4(T)
    if i == 8: return soldados_b5(T)
    if i <= 10: return avance(T)
    if i <= 12: return bano(T)
    if i <= 14: return bum(T)
    if i == 15: return final(T) + [c for c in bum(T) if c['id'] == 'ce']   # el comandante sigue al fondo, asomado y furioso
    return sentados(T) + [c for c in bum(T) if c['id'] == 'ce']
def seg_of(T): return max(j for j in range(NL) if T0[j] <= T or j == 0)
def raw(T):
    i = seg_of(T); tau = T - T0[i]; p, l, f = cam_seg(i, tau); chars = seg_chars(i, T)
    for j in (i + 1, i):   # vuelo entre i-1 → i (o i → i+1) salvo cortes
        if j <= 0 or j >= NL or j in CUTS or j in (12, 14): continue   # el baño (11→12) es un solo recorrido de cámara
        tb = T0[j]
        if abs(T - tb) >= FLJ.get(j, FL) / 2: continue
        ta = tb - FLJ.get(j, FL) / 2; a = cam_seg(j - 1, ta - T0[j - 1]); a2 = cam_seg(j - 1, ta - T0[j - 1] - .3)
        b = cam_seg(j, FLJ.get(j, FL) / 2); b2 = cam_seg(j, FLJ.get(j, FL) / 2 + .3); u = ease((T - ta) / FLJ.get(j, FL))
        far = math.dist(a[0], b[0]); arc = ARC.get(j, max(.0, min(3, .08 * far))) * math.sin(math.pi * u) if far > 4 else 0
        p = cr(a2[0], a[0], b[0], b2[0], u); p[1] += arc; l = cr(a2[1], a[1], b[1], b2[1], u); l[1] += arc * (.35 if j in ARC else 1.1); f = a[2] + (b[2] - a[2]) * u   # v7: la mirada sube con la cámara (antes en mitad del vuelo solo se veía arena)
        break
    return i, tau, p, l, f, chars
def world_t(i, tau, T):
    if i == 11: return 100 + min(tau, 3.0)
    if i == 12: tt = D[11] + tau; return 103.0 + max(0, tt - (D[11] + .7 + BT))
    return T

# ---------------- FLUIDEZ (13-12-2026, el usuario: «movimientos muchísimo más fluidos, más realistas») ----------------
# Nada cambia de golpe: cada personaje es la media ponderada de sus últimos fotogramas (brazos, cuerpo y cabeza ~0,27 s;
# piernas, saltos y botes ~0,1 s). Las caras cambian con transición (faceFrom/faceU). Los que andan no se suavizan en pies.
H_S = 1 / 30
def cs_at(T, i, chars, t):
    return [life(c, t if i not in (11, 12) else T, k) for k, c in enumerate(chars)]
_CACHE = {}
def _sample(Tk):
    key = round(Tk, 4)
    if key not in _CACHE:
        if len(_CACHE) > 400: _CACHE.clear()
        if Tk < 0: _CACHE[key] = None
        else:
            i, tau, p, l, f, chars = raw(Tk); _CACHE[key] = (i, {c.get("id", c["who"]): c for c in cs_at(Tk, i, chars, world_t(i, tau, Tk))})
    return _CACHE[key]
STAND = {"hip": [0, 0], "L": [-28, 0], "R": [28, 0], "kneeOut": .35, "rotL": 0, "rotR": 0}
def _avg(vals, ws):
    sw = sum(ws)
    if isinstance(vals[0], list): return [sum(v[j] * w for v, w in zip(vals, ws)) / sw for j in range(len(vals[0]))]
    return sum(v * w for v, w in zip(vals, ws)) / sw
def suave(T, i, cs):
    smp = []
    for k in range(1, 9):
        sk = _sample(T - k * H_S)
        if sk is None: break
        if sk[0] != i and (i in CUTS or sk[0] in CUTS or (i in (11, 12)) != (sk[0] in (11, 12))): break
        smp.append((k, sk[1]))
    out = []
    for c in cs:
        cid = c.get("id", c["who"])
        if c.get("hatOf") or not smp: out.append(c); continue
        hist = [(k, d[cid]) for k, d in smp if cid in d and not d[cid].get("hatOf")]
        c = dict(c); walking = "wdir" in c
        def mixf(key, default, kmax, tau):
            vs = [c.get(key, default)] ; ws = [1.0]
            for k, h in hist:
                if k > kmax: break
                v = h.get(key, default)
                if key == "rot": v = v + 360 * round((vs[0] - v) / 360)   # sin vueltas fantasma al pasar de -360 a 0
                vs.append(v); ws.append(math.exp(-k / tau))
            return _avg(vs, ws)
        for key, dfl in (("lean", 0), ("head", [0, 0, 0]), ("look", [0, 0]), ("rot", 0)):
            if key in c or any(key in h for _, h in hist): c[key] = mixf(key, dfl, 8, 3.0)
        for key, dfl in (("air", 0), ("squash", 0), ("up", c.get("up", 1.0))):
            if key in c or any(key in h for _, h in hist): c[key] = mixf(key, dfl, 3, 1.4)
        if not walking and ("legIK" in c or any("legIK" in h for _, h in hist)):
            base = dict(STAND, **(c.get("legIK") or {})); lg = {}
            for kk in ("hip", "L", "R", "kneeOut", "rotL", "rotR"):
                vs = [base[kk]]; ws = [1.0]
                for k, h in hist:
                    if k > 3: break
                    hb = dict(STAND, **(h.get("legIK") or {})); vs.append(hb[kk]); ws.append(math.exp(-k / 1.4))
                lg[kk] = _avg(vs, ws)
            if (c.get("legIK") or {}).get("fijo"): lg["fijo"] = 1
            c["legIK"] = lg
        if c.get("pose"):
            pz = {sd: dict(v) for sd, v in c["pose"].items()}
            for sd, v in pz.items():
                if "d" not in v: continue
                vs = [v["d"]]; ws = [1.0]
                for k, h in hist:
                    hv = (h.get("pose") or REPOSO).get(sd, {}); vs.append(hv.get("d", [-10, 470])); ws.append(math.exp(-k / 3.0))
                v["d"] = _avg(vs, ws)
            c["pose"] = pz
        f0 = c.get("face")
        for k, h in hist[:6]:
            if h.get("face") != f0 and h.get("face"):
                u = (k - .5) * H_S / .16
                if u < 1 and c.get("who") != "sk": c["faceFrom"] = h["face"]; c["faceU"] = round(u, 3)   # el sij (barba) cambia de cara sin transición: el morph metía un ojo en el hueco de la boca (v12)
                break
        out.append(c)
    return out

# ---------------- EL MUNDO REACCIONA ----------------
def hatch_ang(T):   # la tapa de la escotilla siempre abierta; con el BUM da golpes y rebota
    a = T - T_BOOM
    if 0 <= a < 3: return -2.5 + .9 * math.sin(a * 14) * math.exp(-a * 2.2)
    return -2.5
def fx_vivo(T, cs, i):
    out = []
    if i in (11, 12): return out
    for c in cs:   # arena que levantan los pies al andar
        if "wdir" in c and c.get("legIK") and isinstance(c.get("foot"), list) and len(c["foot"]) == 2:
            t0 = math.floor(T / .3) * .3
            out.append(["arena", c["foot"][0], None, c["foot"][1], round(t0, 3), .8])
    for k in range(3):   # paladas de arena del que cava en el campamento
        t0 = (math.floor(T / 1.1) - k) * 1.1 + .35
        if 0 <= T - t0 < .8 and i in (0, 1, 2, 3, 4, 5): out.append(["arena", -12.6, None, -10.0, round(t0, 3), 2.2])
    return out

GR0 = EF.grietas([BL0[0], 0, BL0[1]], HG, n=10, L=6, sd=8, paso=(.10, .26))
POP = [(1, .10), (2, .22), (3, .34), (10, .30), (4, .52), (11, .46), (5, .62), (6, .72), (7, .82), (8, .92), (9, 1.0)]   # al caer él, las demás minas brotan de la arena una tras otra
MX = MINES + [(3.0, -3.6), (7.8, 3.9)]
T_LET = T0[3] + .12
def columna(C, T, n=54, h=11, esc=1.0):   # humo que sigue saliendo del tanque reventado
    o = []
    for q in range(n):
        f = (q / n + T * .10) % 1; a = q * 2.4 + f * 3; w = esc * (.25 + .9 * f); s = esc * (.38 + .95 * f) * min(1, f * 9) * (1 - ss(.72, 1, f))
        if s > .03: o.append([round(x, 3) for x in (C[0] + math.cos(a) * w + 2.2 * f * f, C[1] + h * f, C[2] + math.sin(a) * w - 1.0 * f * f, s)] + [6 if q % 4 == 0 else 5])
    return o
def extra16(T, i, fr):
    nub = fr.setdefault("nub", []); trz = fr.setdefault("trz", []); X = fr.setdefault("fx2", []); y = lambda x, z: [x, HG(x, z), z]; sh = fr.get("shake", 0)
    if i == 0:
        a = T - T_CAIDA
        fr["minas"] = [[k, round(-.42 * (1 - spring((a - t0) / .38)) if a > t0 else -.42, 3)] for k, t0 in POP if a < t0 + .7]
        for k, t0 in POP[:6]: nub += EF.polvo(y(*MX[k]), a - t0, .95, k, 14, .8); trz += EF.lluvia(y(*MX[k]), a - t0, HG, 5, k, (2.2, 4.2), .35, (3, 6, 3), clip=1) if 0 < a - t0 < 1.4 else []
        for q, tg in enumerate((T_CAIDA, T_CLIC)):   # v17: arena a ras de suelo hacia los lados (nada de bolas que tapen la mina)
            a = T - tg
            nub += EF.polvo(y(*BL0), a, 1.25, 2 + q, 22, .6, alto=.12)
            if 0 < a < 2.2: trz += EF.lluvia(y(*BL0), a, HG, 26, 4 + q, (3.0, 6.5), .42, (3, 6, 3, 3, 6), tam=.35)
            if 0 <= a < .22: X.append(dict(t="aroX", p=[BL0[0], HG(*BL0) + .12, BL0[1]], r=round(170 + 3000 * a), w=round(14 * (1 - a / .24)) + 2, e=.26))
            if a >= 0: sh += (1.5 + .5 * q) * math.exp(-a * 6)
        a = T - T_CAIDA
        fr["minas"].append([0, round(-.05 * PISA(T), 3)])
    if i == 1 and 1.0 < T - T0[1] < 4.4:   # el grito levanta la arena hacia el bailarín
        for q in range(16):
            u = (T * 1.5 + q / 16) % 1; c = [mix(SX[0], BL0[0], .18 + .72 * u), 0, mix(SX[1], BL0[1], .18 + .72 * u)]; c[1] = HG(c[0], c[2]) + .1 + .25 * u * (q % 3); nub.append([round(x, 3) for x in (c[0], c[1], c[2] + .25 * math.sin(q * 5), .11 * math.sin(math.pi * u) * (.6 + .5 * (q % 3) / 2))] + [q % 2])
    if i in (2, 3, 4, 5):   # el letrero brota de la arena girando
        x = T - T_LET
        if x > 0: fr["let"] = [round(-3.0 * (1 - spring(x / .55)), 3), round(9.42 * (1 - min(1, x / .5)) ** 2, 3)]; nub += EF.polvo(y(*LETRERO), x, 2.0, 6, 22, .9); trz += EF.lluvia(y(*LETRERO), x, HG, 12, 9, (3, 6), .4, (3, 6)) if x < 1.8 else []
    if i == 9:
        x = T - T0[9] - T_SUBE; xt = tank_x(T); nub += EF.polvo([xt - .2, HG(xt, 0) + 2.55, .1], x, 1.5, 3, 18, .7); sh += .5 * math.exp(-x * 7) if x > 0 else 0
    if i in (15, 16):
        fr["tiz"] = 1
        a = T - T_BOOM; C15 = [CH_[0], HG(CH_[0], CH_[2]), CH_[2]]
        nub += EF.hongo(C15, a, HG, 1.0, 8, 6.0); trz += EF.lluvia(y(CM[0], CM[2]), a, HG, 85, 3, (6, 17))   # el hongo se deshace y los trozos se quedan en el suelo (sin cambio brusco entre frases)
        if i == 15 or T - T0[16] < 6.4: nub += columna([X_MINE + CONTACT + 1.7, HG(13.5, 0) + 1.6, -.5], T, **({'esc': round(.5 + .5 * ss(4.55, 6.4, a), 3) if a > 4.55 else .02} if i == 15 else dict(n=40, h=9, esc=.62)))
    if i == 16:
        tau = T - R16
        for z, x0, tb, vv in XT:
            a = tau - tb; xb = x0 - vv * (tb + 1.5)
            if 0 <= a:
                nub += EF.hongo(y(xb + .6, z), a, HG, .50, int(z * 9 + 50), 3.4, .55); trz += EF.lluvia(y(xb - 1.5, z), a, HG, 22, int(z * 7 + 40), (6, 13), .7) if a < 3 else []
                if a < .30: X += [dict(t="estrella", p=[xb - 1.5, HG(xb, z) + 1.2, z], r=round((170 + 900 * a) * (1 if a < .12 else 0) + 1), n=12, c1="#e8843a", c2="#fff0c8"), dict(t="aroX", p=[xb, HG(xb, z) + 1.0, z], r=round(90 + 1500 * a), w=round(20 * (1 - a / .32)) + 3, e=.7)]
                sh += .55 * math.exp(-a * 6); fr["nar"] = max(fr.get("nar", 0), round(.55 * math.exp(-a * 3.5), 3))
        if tau < 1.6:
            fr["silY"] = round(cae16(tau), 3)
            for s_ in SEAT.values(): nub += EF.polvo(y(s_[0] + .1, s_[1]), tau - .42, 1.7, int(s_[1] * 5 + 9), 20, .9)
            sh += .7 * math.exp(-(tau - .42) * 8) if tau > .42 else 0
    fr["nub"] = [q for q in nub if math.dist(q[:3], fr["p"]) > max(1.6, 6.5 * q[3])]; fr["trz"] = [q for q in trz if math.dist(q[1:4], fr["p"]) > 1.8]   # nada tapa la cámara
    if sh > .004: fr["shake"] = round(sh, 3)
def frame(T, fps):
    i, tau, p, l, f, chars = raw(T); t = world_t(i, tau, T)
    _, _, p2, l2, _, _ = raw(min(TOT, T + 1 / fps))
    f1 = [a - b for a, b in zip(l, p)]; f2 = [a - b for a, b in zip(l2, p2)]
    cosang = sum(a * b for a, b in zip(f1, f2)) / (math.hypot(*f1) * math.hypot(*f2) + 1e-9)
    angv = math.degrees(math.acos(max(-1, min(1, cosang)))) * fps; mv = math.dist(p, p2) * fps
    j = seg_of(min(TOT, T + 1 / fps)); blur = 0 if (j != i and j in CUTS) or (i in (13, 14) and T < T0[15] - FLJ[15] / 2) else min(.2, .2 * (max(0, (angv - 60) / 160) + max(0, (mv - 25) / 90)))   # v6: tope .3 (antes 1: segundos de papilla de arena)
    sc = tank_anim(T, tank_sc(T)) if i not in (11, 12) else {"x0": 70, "v": 0, "dir": -1}
    fr = {"name": f"V_{round(T * fps):06d}", "t": t, "sc": sc, "sun": [.35, .45, .82], "fov": f, "p": p, "l": l, "hand": .02, "blur": round(blur, 3), "hatch": None}
    if i not in (11, 12) and T >= T_BOOM - 2: fr["mb"] = [[8, T_BOOM, 1]]
    if i in (13, 14): fr["rueda"] = [T_BOOM + .05]; efecto_bum(T, fr)
    fr["fx"] = [f for f in FX if f[4] - .05 <= t <= f[4] + 2.5] if i not in (11, 12) else []
    if i in (13, 14) and T > T_BOOM + T_ASOMA + .95:   # la gorra humea: humo desde la cabeza del comandante (cúpula + altura)
        fr["humo"] = [T_BOOM + T_ASOMA + .95, 1.95 - .55]          # [t0, altura de la gorra sobre la cúpula] (scene85 pone el humo con INFO.cupola)
    if i == 16:
        fr["xt"], fr["boom"] = xt16(T); fr["sillas"] = 1
    if i not in (11, 12): extra16(T, i, fr)
    fr["letrero"] = round(ss(T0[3] + 1.0, T0[4] + .3, T), 3)
    cs = suave(T, i, cs_at(T, i, chars, t))
    if i not in (11, 12): fr["hatch"] = hatch_ang(T)
    fr["fx"] = fr["fx"] + fx_vivo(T, cs, i)
    for c in cs:   # ESTILO: manos = bolas de tinta (nunca «open»), manos no gigantes
        for v in (c.get("pose") or {}).values():
            if isinstance(v, dict) and v.get("hand") == "open": v["hand"] = "fist"
            if isinstance(v, dict) and v.get("hs", 1) > 1.2: v["hs"] = 1.2
    # ANDAR según el ángulo de cámara (del 83): de frente, pasos en el sitio; de lado, el paso va hacia donde avanza
    fv = [l[0] - p[0], l[2] - p[2]]; n = math.hypot(*fv) or 1; rgt = [-fv[1] / n, fv[0] / n]
    for c in cs:
        lg = c.get("legIK")
        if not lg or "rotL" not in lg or lg.get("fijo"): continue   # fijo: sentado/caído, no es un paso
        wd = c.get("wdir", [1, 0]); m = math.hypot(*wd) or 1; ff = (wd[0] / m * rgt[0] + wd[1] / m * rgt[1]) * (-1 if c.get("flip") else 1)
        a = abs(ff); sg_ = 1 if ff >= 0 else -1
        lg = dict(lg); lg["L"] = [lg["L"][0] * ff, lg["L"][1] * (1 + .35 * (1 - a))]; lg["R"] = [lg["R"][0] * ff, lg["R"][1] * (1 + .35 * (1 - a))]
        lg["rotL"] = lg.get("rotL", 0) * sg_ * a; lg["rotR"] = lg.get("rotR", 0) * sg_ * a; lg["kneeOut"] = max(lg.get("kneeOut", .35), .35 + .45 * (1 - a)); c["legIK"] = lg
    fd = math.hypot(*f1); cs = [c for c in cs if not (c.get("hatOf") and isinstance(c.get("foot"), list) and len(c["foot"]) == 3 and sum((a - b) * q for a, b, q in zip(c["foot"], p, f1)) / fd < .75)]   # una gorra a la altura de la cámara se dibujaba gigante (fotogramas en blanco del baño)
    fr["chars"] = cs
    return fr

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if mode == "plan":
        for k in range(NL): print(f"{T0[k]:6.2f} {D[k]:5.2f} {'CORTE' if k in CUTS else 'vuelo'}  {TXT[k][:80]}")
        print(f"TOTAL {TOT:.1f} s · BUM en {T_BOOM:.2f} s · el tanque arranca en x={X0_GO:.1f}"); sys.exit()
    fps = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    Ts = [x * .5 for x in range(int(TOT * 2))] if mode == "key" else [k / fps for k in range(int(TOT * fps))]
    if mode == "at": Ts = [float(x) for x in sys.argv[3].split(",")]
    print(json.dumps([frame(T, fps) for T in Ts]))
