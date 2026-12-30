import copy
# escenas108.py — (lo carga video108.py) EL MISMO CAJERO: la base común. Las escenas están en dos archivos que se unen en el corte T_C1:
#   escenas108_a.py = frases 1-9 (0 s a T_C1) → FA (lista de funciones f(t, s)) y PLA (planos de cámara) · escenas108_b.py = frases 10-21 (T_C1 al final) → FB y PLB, que empieza en T_C1
# Todos los tiempos salen de la voz real (tw(frase, palabra), ini(frase), ult(frase)).
O = lambda k, s=1, r=0, **x: dict(k=k + "108", s=s, r=r, **x)
lerp = lambda a, b, k: a + (b - a) * k
def ob(id, k, foot, H, rot=0, pivot=(0, 0), **o): ex = {q: o.pop(q) for q in ("zBias", "noCast", "libre", "op") if q in o}; return dict(ob2=dict(k=k + "108", **o), foot=r3(P3(foot)), H=round(H, 4), rot=round(rot, 2), pivot=list(pivot), somP=0, **dict(dict(id="o_" + id, zBias=.3, noCast=True), **ex))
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
CAB = dict(la=(1.74, .57), je=(1.56, .71), vi=(1.66, .66), af=(1.70, .54), ab=(1.55, .62), pa=(1.62, .61), tr=(1.76, .59))
# ---------- sacado de boc108.py: carretilla, objetos sueltos, cadena y multitud ----------
def carro(p, ry, inc):      # carretilla 3D: dónde quedan los dos puños (local ±.27, 1,565, −.79, girando sobre el eje)
    a = rad(inc); y = .20 + 1.365 * math.cos(a) - .29 * math.sin(a); z = -.50 - 1.365 * math.sin(a) - .29 * math.cos(a); return [[p[0] + s * .27 * math.cos(ry) + z * math.sin(ry), p[1] + y, p[2] - s * .27 * math.sin(ry) + z * math.cos(ry)] for s in (1, -1)]
def suelto(id, k, foot, H, rot=0, pivot=(0, 0), zb=.3, **o): return dict(ob2=dict(k=k + '108', **o), id='o_' + id, foot=r3(P3(foot)), H=H, rot=rot, pivot=list(pivot), somP=0, zBias=zb, noCast=1)
def giraC(P, ry, rz, q):      # punto local del cajero → mundo
    x, y, z = q; a, b = x * math.cos(rz) - y * math.sin(rz), x * math.sin(rz) + y * math.cos(rz); return r3([P[0] + a * math.cos(ry) + z * math.sin(ry), P[1] + b, P[2] - a * math.sin(ry) + z * math.cos(ry)])
COLA = re.findall(r"'(\w+)'", re.search(r'const ORD = \[(.*?)\];', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'multitud108.js')).read()).group(1))      # el mismo orden que COLA108(i) de multitud108.js
for w, m in dict(h09=(1.44, 840, 880), h28=(1.43, 820, 880)).items(): MD[w] = MD0[w] = m      # medidas de los hinchas que hacen un gesto propio (CUERPO de multitud108.js)
NC = len(COLA)
def azar(i, s=0): v = math.sin(i * 12.9898 + s * 78.233) * 43758.5453; return v - math.floor(v)
def sy(z): return 0 if z < 4 or z > 10 else -.14
def grupos(C, L, n=4, **k):      # L = [(quién, x, z, {claves}), …] en orden → grupos de n seguidos como mucho y con menos de .9 m de fondo hacia la cámara (con más, el lienzo del grupo corta las botas del primero)
    r = ejes(C)[2]; q = math.hypot(r[0], r[2]); fo = lambda a: pr(C, [a[1], 0, a[2]])[2]; o = []; G = [[]]
    for a in L:
        g = G[-1]; f = [fo(b) for b in g + [a]]
        if g and (len(g) == n or max(f) - min(f) > k.get('fondo', .9) or fo(g[0]) < k.get('suelto', 0)): G.append([a])
        else: g.append(a)
    for j, g in enumerate(G):
        fx = sum(a[1] for a in g) / len(g); fz = sum(a[2] for a in g) / len(g); fy = sy(fz)
        o.append(dict(who='grupo', id=k.get('id', 'g') + str(j), foot=r3([fx, fy, fz]), modo=k.get('modo'), t=k.get('t', 1.3), eje=r3([r[0] / q, r[2] / q]), zBias=.3, mTono=.22, gente=[dict(dict(who=a[0], p=r3([a[1] - fx, sy(a[2]) - fy, a[2] - fz]), **(dict(oR=0) if a[0] == 'h01' else {})), **a[3]) for a in g]))
    return o

def cola(C, x0, n, z=11.75, sep=.62, i0=0, esq=17.6, **k):      # sale del cajero rojo hacia +x y dobla la esquina de la bocacalle
    L = []; i = i0; x = x0; zz = z
    for j in range(n):
        while COLA[i % NC] in k.get('sin', ()): i += 1
        L.append((COLA[i % NC], x + .10 * (azar(j, 4) - .5), zz + k.get('gira', 0) * min(1, j / 6) - k.get('curva', 0) * math.sin(pi * min(1, x / esq)) + .28 * (1 if j % 2 else -1) * (.6 + .4 * azar(j, 5)) * (1 if x < esq else .4), {})); i += 1
        if x < esq: x += sep
        else: zz += sep
    return grupos(C, L, 4, modo='cola', id=k.get('id', 'q'), suelto=k.get('suelto', 0))
# ================= CORTES Y MOMENTO ESPECIAL =================
T_C1 = round((ini(10) - .10) * FPS) / FPS      # corte 1: del cajero devuelto y cargado a los ladrillos
CORTES = [T_C1]      # escenas108_b.py puede añadir UNO más (CORTES.append); el del bucle no cuenta aquí
T_ESP0, T_ESP1 = ini(11) + .1, ult(14) + .1      # clip del momento especial: del baile al vigilante en el baño
FA, PLA, FB, PLB = [], [], [], []
for _f in ("escenas108_a.py", "escenas108_b.py"):
    if os.path.exists(os.path.join(AQUI, _f)): exec(open(os.path.join(AQUI, _f)).read())
_z = V8((4.3, 1.4, 10.2), (-3.15, 2.7, 0), 62)      # plano de relleno mientras una mitad no está hecha
if not PLA: PLA = [(0, 0, lambda t: _z, {})]
if not PLB: PLB = [(T_C1, 0, lambda t: _z, {})]
def estado(i):
    global CAM, NT
    class S: pass
    s = S(); s.i = i; s.t = t = i / FPS; s.ch = []; s.ob = []; s.fx = []; s.bg = []; s.ex = {}; NT = t; A_ = t < T_C1 - 1e-6; v = list(camara(t, PLA if A_ else PLB)); m = .010; v = [v[0] + m * N(t * .8, 2), v[1] + m * .7 * N(t * .9, 5)] + v[2:]; CAM = v
    s.ex["hora"] = 17.5      # solE siempre a mano en cada escena; s.ex = claves del escenario (cajero, camion, palotes…)
    for f in (FA if A_ else FB): f(t, s)
    return dict(name=f"{i:05d}", t=round(t, 4), p=r3(v[:3]), l=r3(v[3:6]), fov=round(v[6], 3), roll=round(v[7], 3), chars=s.ch, obj3=s.ob, fx=s.fx, bgfx=s.bg, _cam=v, **s.ex)
cam_t = lambda t: camara(max(0, min(t, TOT - .01)), PLA if t < T_C1 - 1e-6 else PLB)
def todos(): F = muelles([estado(i) for i in range(NF)]); [f.pop("_cam") for f in F]; return F
