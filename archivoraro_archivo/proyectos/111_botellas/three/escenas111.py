import copy
# escenas111.py — (lo carga video111.py) LA BASE COMÚN DEL 111. Seis tramos, tres archivos:
#   escenas111_a.py = EL AVIÓN: tramo 1 (frases 1-3) → FA1/PLA1 · tramo 3 (frase 8) → FA3/PLA3 · tramo 5 (frases 12-13) → FA5/PLA5
#   escenas111_b.py = LA BASE:  tramo 2 (frases 4-7) → FB2/PLB2
#   escenas111_c.py = A OSCURAS: tramo 4 (frases 9-11, momento especial) → FC4/PLC4 · tramo 6 (frases 14-15, búnker) → FC6/PLC6
# F.. = lista de funciones f(t, s) · PL.. = planos [(inicio, dura, plano(t) → V8(...), opciones)…], el primero con dura 0
O = lambda k, s=1, r=0, **x: dict(k=k + "111", s=s, r=r, **x)
NADA = dict(k="nada"); lerp = lambda a, b, k: a + (b - a) * k
fot = lambda x: round(x * FPS) / FPS
AV = [0, 320, 0]; A1 = [13, 150, 232]      # el avión en los tramos 1 y 3 · en el tramo 5
def giro(q, r):
    x, y, z = q; a, b, c = r; x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c); x, z = x * math.cos(b) + z * math.sin(b), -x * math.sin(b) + z * math.cos(b); y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a); return [x, y, z]
def av(x, y, z, r=(0, 0, 0), A=None): q = giro((x, y, z), r); A = A or AV; return [A[i] + q[i] for i in range(3)]
def a1(x, y, z): return [A1[0] + x, A1[1] + y, A1[2] + z]
# ayudas de pantalla (C = CAM): un = punto del mundo en el píxel x,y a z metros · suelo = punto del suelo en ese píxel · giroB = giro de una botella (ang 0 boca arriba, 90 a la derecha, 180 abajo)
def un(C, x, y, z): p, f, r, u, k = ejes(C)[:5]; return [p[i] + f[i] * z + r[i] * (x - 540) * z / k - u[i] * (y - 960) * z / k for i in range(3)]
def suelo(C, x, y, h=0): q = un(C, x, y, 1); t = (h - C[1]) / (q[1] - C[1]); return [C[i] + (q[i] - C[i]) * t for i in range(3)]
def pie3(C, x, z, y=0): q = un(C, x, 960, z); return [q[0], y, q[2]]
def giroB(C, ang, inc=0):
    _, f, r, u = ejes(C)[:4]; a, b = rad(ang), rad(inc); d = [math.cos(b) * (r[i] * math.sin(a) + u[i] * math.cos(a)) - f[i] * math.sin(b) for i in range(3)]; return [math.atan2(d[2], d[1]), 0, -math.asin(max(-1, min(1, d[0])))]
def bot(C, x, y, z, ang, inc=0, s=1): return [round(v, 4) for v in un(C, x, y, z) + giroB(C, ang, inc)] + [s]
def lunaEn(C, x, y, tam): q = un(C, x, y, 1); d = [q[i] - C[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in d)); return [round(v / n, 4) for v in d] + [tam]
def suelto(s, id, k, p, rot=0, esc=1, o={}, **x): s.ch.append(dict(dict(who='ob', id='o_' + id, ob2=dict(k=k + '111', **o), foot=r3(p), H=round(1.46 * esc, 4), rot=round(rot, 2), zBias=.3, noContacto=1, sinSil=1, somP=0, noCast=True), **x))      # objeto 2D suelto (id fijo: el mismo en todos los fotogramas)
def amb(s, **k): s.ex.update(k)      # claves del escenario: amb(s, avion=dict(p=AV), selva=1, botellas=[…], luna=…, hemiI=…). En un viaje de cámara las que cambian se interpolan con kl
MONTA = dict(hip=[0, 0], L=[-150, -60], R=[150, -60], rotL=24, rotR=-24, kneeOut=.9)      # a caballo en la bomba
TUMBA = dict(hip=[0, 0], L=[590, -900], R=[420, -810], rotL=70, rotR=78, kneeOut=.15)      # el general en la hamaca
OJ = dict(w=1)      # ojeras: pj(..., n2=dict(ex=OJ))
AIRE = dict(niebla=6, far=5000)
def va(who, t, K, A=150, B=110, cru=1): f, d, v, vx = camino(t, K); lg, w, b, k = anda(who, d, v, vx, A, B, cru); return f, (lg if k > .08 else None), w, k      # andar o correr por el suelo
def ago(h, le=0, sep=60): return dict(hip=[0, round(h, 1)], L=[-sep, 0], R=[sep, 0], rotL=-8, rotR=8, kneeOut=.75)
# ---------- tramos ----------
T_2 = fot(ini(4) - .12); T_3 = fot(ini(8) - .12); T_4 = fot(ini(9) - .12)      # empalmes SIN corte: la vista que acaba y la que empieza es la misma
T_C1 = fot(ini(12) - .12); T_C2 = fot(ini(14) - .12); CORTES = [T_C1, T_C2]      # los dos únicos cortes
T_BUM = tw(11, "BUM") if any(_n(w[2]) == "bum" and w[3] == 10 for w in WORDS) else ini(11)
T_ESP0, T_ESP1 = fot(ini(10) - .10), fot(ult(11) + .1)      # clip del momento especial
VISTA_2 = V8((.12, 1.50, 7.7), (.05, 1.86, 0), 47)      # boceto E1: la hamaca. El tramo 1 llega aquí; el 2 sale de aquí
VISTA_3 = V8((-.10, 1.40, .55), (-.02, 1.30, -6), 50)      # boceto E3: delante de la puerta. Acaba el 2, sale el 3
VISTA_4 = V8(av(.10, .34, 1.85), av(.05, .10, -2.6), 54)      # boceto E4: dentro del avión. Acaba el 3, sale el 4
FA1, PLA1, FB2, PLB2, FA3, PLA3, FC4, PLC4, FA5, PLA5, FC6, PLC6 = [[] for _ in range(12)]
for _f in ("escenas111_a.py", "escenas111_a2.py", "escenas111_b.py", "escenas111_c.py"):
    if os.path.exists(os.path.join(AQUI, _f)): exec(open(os.path.join(AQUI, _f)).read())
TRAMOS = [(0, FA1, PLA1, VISTA_4), (T_2, FB2, PLB2, VISTA_2), (T_3, FA3, PLA3, VISTA_3), (T_4, FC4, PLC4, VISTA_4), (T_C1, FA5, PLA5, VISTA_2), (T_C2, FC6, PLC6, VISTA_2)]
TRAMOS = [(a, f, p or [(a, 0, lambda t, v=v: v, {})]) for a, f, p, v in TRAMOS]      # plano de relleno mientras una parte no está hecha
parte = lambda t: [q for q in TRAMOS if q[0] <= t + 1e-6][-1][1:]
def estado(i):
    global CAM, NT
    class S: pass
    s = S(); s.i = i; s.t = t = i / FPS; s.ch = []; s.ob = []; s.fx = []; s.bg = []; s.ex = dict(hora=22); NT = t; F_, PL_ = parte(t); v = list(camara(t, PL_)); m = .010; v = [v[0] + m * N(t * .8, 2), v[1] + m * .7 * N(t * .9, 5)] + v[2:]; CAM = v; s.cam = v
    for f in F_: f(t, s)
    return dict(name=f"{i:05d}", t=round(t, 4), p=r3(v[:3]), l=r3(v[3:6]), fov=round(v[6], 3), roll=round(v[7], 3), chars=s.ch, obj3=s.ob, fx=s.fx, bgfx=s.bg, somP=0, _cam=v, **s.ex)
cam_t = lambda t: camara(max(0, min(t, TOT - .01)), parte(t)[1])
def todos(): F = muelles([estado(i) for i in range(NF)]); [f.pop("_cam") for f in F]; return F
