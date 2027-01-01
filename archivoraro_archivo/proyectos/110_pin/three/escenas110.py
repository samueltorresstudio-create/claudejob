import copy
# escenas110.py — (lo carga video110.py) LA BASE COMÚN. Las escenas están en tres archivos:
#   escenas110_a.py = frases 1-5 (0 s a T_AB) → FA (lista de funciones f(t, s)) y PLA (planos de cámara) · escenas110_b.py = frases 6-10 (T_AB a T_BC) · escenas110_c.py = frases 11-18 (T_BC al final). Los dos cortes están DENTRO de la parte C
# Todos los tiempos salen de la voz real (tw(frase, palabra), ini(frase), ult(frase)).
O = lambda k, s=1, r=0, **x: dict(k=k + "110", s=s, r=r, **x)
lerp = lambda a, b, k: a + (b - a) * k
def gente(s, id, foot, G, t, **k): e = ejes(CAM)[5]; s.ch.append(dict(who="grupo", id=id, foot=r3(P3(foot)), t=round(t, 3), eje=r3([e[0], e[2]]), zBias=.3, mTono=.22, gente=[dict(who=w, p=[a, 0, b], **(x[0] if x else {})) for w, a, b, *x in G], **k))      # varios vecinos de una pasada: modo cola, anda, anima o quieto
def ob(id, k, foot, H, rot=0, pivot=(0, 0), **o): ex = {q: o.pop(q) for q in ("zBias", "noCast", "libre", "op") if q in o}; return dict(ob2=dict(k=k + "110", **o), foot=r3(P3(foot)), H=round(H, 4), rot=round(rot, 2), pivot=list(pivot), somP=0, **dict(dict(id="o_" + id, zBias=.3, noCast=True), **ex))
def hunde(lg, h):      # andando y todavía agachado: la cadera baja con los pies en su sitio (si no, se ponía de pie en un fotograma)
    lg = dict(lg or ago(0)); hp = lg.get("hip") or [0, 0]; lg["hip"] = [hp[0], round(max(hp[1], h), 1)]; return lg
def encima(s, c, q="LR", zb=.6, av=.10, cod=None):      # esos brazos, en otra copia: por delante (o por detrás) de lo que sujetan
    for l in q: d = copy.deepcopy(c); d.update(id=c["id"] + "_" + l, zBias=zb, soloB=l, noContacto=1, sinSil=1, somP=0); F_ = ejes(CAM)[1]; ft = P3(d["foot"]); d["foot"] = r3([ft[0] - av * F_[0], ft[1], ft[2] - av * F_[2]]); d.update(dict(desdeC=cod) if cod else {}); s.ch.append(d)
    if not cod: c["sinB"] = q      # cod: delante solo del codo a la mano; el brazo entero queda detrás de lo que abraza
def va(who, t, K, A=150, B=110, cru=1): f, d, v, vx = camino(t, K); lg, w, b, k = anda(who, d, v, vx, A, B, cru); return f, (lg if k > .08 else None), w, k
def ago(h, le=0, sep=60): return dict(hip=[0, round(h, 1)], L=[-sep, 0], R=[sep, 0], rotL=-8, rotR=8, kneeOut=.75)
def vaiv(t, a, b, F, d=.55, i=0): n = max(1, int(round((b - a) / d))); return [(a + (b - a) * j / n, F[(j + i) % len(F)]) for j in range(n)]
def punta(q, r, s=.74, who="pr", L=402, pie=None):      # la herramienta toca q con la punta: dónde va la mano (r = giro del dibujo en grados)
    _, _, R_, U_, _, _ = ejes(CAM); l = L * s * MD[who][0] / 1700 * (pr(CAM, q)[2] / pr(CAM, [pie[0], 1.2, pie[-1]])[2] if pie else 1); a = rad(r); return anca([q[j] - l * (-math.sin(a) * R_[j] - math.cos(a) * U_[j]) for j in range(3)])
NADA = dict(k="nada")
fot = lambda x: round(x * FPS) / FPS
T_C1 = fot(ini(15) - .12)      # corte 1: de la calle de noche al pasado, delante de la mansión
T_C2 = fot(ini(17) - .12)      # corte 2: de la nevera a la calle otra vez
T_AB = fot(ini(6) - .12)       # aquí NO hay corte: la parte A acaba en la vista VISTA_AB y la B empieza en la misma
T_BC = fot(ini(11) - .12)      # tampoco: VISTA_BC
CORTES = [T_C1, T_C2]          # ni uno más
T_ESP0, T_ESP1 = fot(ini(12) - .10), ult(14) + .25      # clip del momento especial
# vistas de empalme (las de los bocetos G3 y G7): la que acaba y la que empieza tienen que ser ESTA, con la cámara casi parada
VISTA_AB = V8((16.0, 1.15, 11.6), (11.45, 2.10, 7.2), 45); VISTA_BC = V8((.2, 2.75, 27.6), (.2, 3.1, 6), 63)
FA, PLA, FB, PLB, FC, PLC = [], [], [], [], [], []
for _f in ("escenas110_a.py", "escenas110_b.py", "escenas110_c.py"):
    if os.path.exists(os.path.join(AQUI, _f)): exec(open(os.path.join(AQUI, _f)).read())
_z = V8((1.9, 2.4, 25.6), (1.62, 5.05, 0), 50)      # plano de relleno mientras una parte no está hecha
if not PLA: PLA = [(0, 0, lambda t: _z, {})]
if not PLB: PLB = [(T_AB, 0, lambda t: _z, {})]
if not PLC: PLC = [(T_BC, 0, lambda t: _z, {})]
parte = lambda t: (FA, PLA) if t < T_AB - 1e-6 else (FB, PLB) if t < T_BC - 1e-6 else (FC, PLC)
def estado(i):
    global CAM, NT
    class S: pass
    s = S(); s.i = i; s.t = t = i / FPS; s.ch = []; s.ob = []; s.fx = []; s.bg = []; s.ex = {}; NT = t; F_, PL_ = parte(t); v = list(camara(t, PL_)); m = .010; v = [v[0] + m * N(t * .8, 2), v[1] + m * .7 * N(t * .9, 5)] + v[2:]; CAM = v; s.cam = v
          # solE siempre a mano; s.ex = claves del escenario (camion, barrera, conos, patrulla, carga…)
    for f in F_: f(t, s)
    return dict(name=f"{i:05d}", t=round(t, 4), p=r3(v[:3]), l=r3(v[3:6]), fov=round(v[6], 3), roll=round(v[7], 3), chars=s.ch, obj3=s.ob, fx=s.fx, bgfx=s.bg, _cam=v, **s.ex)
cam_t = lambda t: camara(max(0, min(t, TOT - .01)), parte(t)[1])
def todos(): F = muelles([estado(i) for i in range(NF)]); [f.pop("_cam") for f in F]; return F
